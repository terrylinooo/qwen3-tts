"""Runs inside the Qwen3-TTS virtual environment. Loads one model once, then generates every take.

stdin : {"action": "generate" | "load", "mode": "custom" | "clone", "repo": "Qwen/Qwen3-TTS-12Hz-0.6B-Base",
         "device": "xpu|cpu|cuda", "dtype": "bfloat16", "ref": "/abs/ref.wav", "ref_text": "...", "t2s": true,
         "takes": [{"text": "...", "lang": "zh", "speaker": "Vivian" | null, "seed": 1, "out": "/abs/path.wav"}, ...]}
stdout: one JSON event per line: {"event": "loaded", ...} / {"event": "done", "take": {...}} / {"event": "gpu_not_visible"}
"""
import json
import sys
import time
import warnings

warnings.filterwarnings("ignore")

LANGS = {"zh": "Chinese", "en": "English", "ja": "Japanese", "ko": "Korean", "de": "German", "fr": "French",
         "ru": "Russian", "pt": "Portuguese", "es": "Spanish", "it": "Italian", "auto": "Auto"}


def emit(ev):
    print(json.dumps(ev, ensure_ascii=False), flush=True)


def main():
    req = json.load(sys.stdin)
    import numpy as np
    import soundfile as sf
    import torch
    from qwen_tts import Qwen3TTSModel

    device = req.get("device") or "cpu"
    if (device == "xpu" and not (hasattr(torch, "xpu") and torch.xpu.is_available())) or \
            (device == "cuda" and not torch.cuda.is_available()):
        emit({"event": "gpu_not_visible"})
        sys.exit(3)
    dtype_name = req.get("dtype") or ("float32" if device == "cpu" else "bfloat16")
    t0 = time.time()
    m = Qwen3TTSModel.from_pretrained(req["repo"], device_map=device, dtype=getattr(torch, dtype_name))
    emit({"event": "loaded", "device": device, "dtype": dtype_name, "secs": round(time.time() - t0, 1)})
    if req.get("action") == "load":
        return

    # Chinese lines (and the transcript) must be Simplified: Traditional input misreads common words.
    t2s = None
    if req.get("t2s", True):
        import opencc
        t2s = opencc.OpenCC("tw2s").convert
    ref_text = t2s(req["ref_text"]) if t2s and req.get("ref_text") else req.get("ref_text")

    for take in req["takes"]:
        t = time.time()
        try:
            text = t2s(take["text"]) if t2s and take["lang"] == "zh" else take["text"]
            torch.manual_seed(take["seed"])
            if req["mode"] == "clone":
                w, sr = m.generate_voice_clone(text=text, language=LANGS[take["lang"]], ref_audio=req["ref"],
                                               ref_text=ref_text, x_vector_only_mode=False)
            else:
                w, sr = m.generate_custom_voice(text=text, speaker=take["speaker"], language=LANGS[take["lang"]])
            w = np.asarray(w[0])
            sf.write(take["out"], w, sr)
            emit({"event": "done", "take": {**take, "ok": True, "text_sent": text, "sr": sr,
                                            "secs": round(time.time() - t, 2), "audio_secs": round(len(w) / sr, 2)}})
        except Exception as e:  # report and continue with the next take
            emit({"event": "done", "take": {**take, "ok": False, "error": f"{type(e).__name__}: {e}"}})


if __name__ == "__main__":
    main()
