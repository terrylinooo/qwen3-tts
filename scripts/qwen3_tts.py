#!/usr/bin/env python3
"""qwen3-tts CLI: clone a voice or use 9 built-in voices on your own computer with Alibaba's Qwen3-TTS.

Subcommands
  doctor            Read-only check: system, GPU, tools, what is installed.
  setup             Show an install plan; with --yes, install the runtime and download the models.
  voices            List the 9 built-in voices.
  say               Read text with a built-in voice (CustomVoice model).
  clone             Read text in a voice cloned from a reference recording + transcript (Base model).
  codex-rule        Print a Codex rule so the Intel GPU works inside Codex.

Only the Python standard library is used here, so it runs with any python3 >= 3.9.
The model runs inside its own virtual environment (scripts/worker.py).
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import platform
import random
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

SKILL_VERSION = "0.2.0"
SKILL_NAME = "qwen3-tts"
SKILL_DIR = Path(__file__).resolve().parent.parent
HOME = Path(os.environ.get("QWEN3_TTS_HOME") or Path.home() / ".local/share/qwen3-tts").expanduser()
STATE = HOME / "state.json"
HF_HOME = Path(os.environ.get("HF_HOME", Path.home() / ".cache/huggingface")).expanduser()
VENVS = {"cpu": HOME / ".venv", "cuda": HOME / ".venv", "xpu": HOME / ".venv-xpu"}
TORCH_INDEX = {"cpu": "https://download.pytorch.org/whl/cpu", "xpu": "https://download.pytorch.org/whl/xpu"}  # Linux only
# PyTorch's last Intel-Mac wheels are 2.2.2, built against NumPy 1.x.
MAC_INTEL_TORCH = ["torch==2.2.2", "torchaudio==2.2.2", "numpy<2"]
PKGS = ["qwen-tts", "soundfile", "opencc"]

KINDS = {"custom": "CustomVoice", "base": "Base"}  # custom = 9 built-in voices, base = voice cloning
SIZES = ["0.6B", "1.7B"]
KNOWN_GB = {("0.6B", "custom"): 2.4, ("0.6B", "base"): 2.4}
LANGS = {"zh": "Chinese", "en": "English", "ja": "Japanese", "ko": "Korean", "de": "German", "fr": "French",
         "ru": "Russian", "pt": "Portuguese", "es": "Spanish", "it": "Italian", "auto": "Auto"}
SPEAKERS = {
    "Vivian": "bright young female voice with some character (Chinese)",
    "Serena": "warm, gentle young female voice (Chinese)",
    "Uncle_Fu": "mature male voice, low and mellow (Chinese)",
    "Dylan": "young male voice, Beijing accent",
    "Eric": "lively male voice from Chengdu, slightly husky (Sichuanese)",
    "Ryan": "male voice with a strong sense of rhythm (English)",
    "Aiden": "sunny American male voice (English)",
    "Ono_Anna": "playful, light female voice (Japanese)",
    "Sohee": "warm, expressive female voice (Korean)",
}
DEFAULT_SPEAKER = {"zh": "Vivian", "en": "Ryan", "ja": "Ono_Anna", "ko": "Sohee"}


# ---------------------------------------------------------------- helpers
def say(msg: str = "") -> None:
    print(msg, flush=True)


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, text=True, **kw)


def load_state() -> dict:
    try:
        return json.loads(STATE.read_text())
    except Exception:
        return {}


def save_state(st: dict) -> None:
    HOME.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(st, indent=2))


def slugify(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return (s[:40].strip("-")) or "line"


def is_mac() -> bool:
    return platform.system() == "Darwin"


def mac_torch() -> list[str]:
    """macOS installs the default PyPI torch wheel; Intel Macs need the last x86-64 release."""
    return MAC_INTEL_TORCH if platform.machine() == "x86_64" else ["torch", "torchaudio"]


def py_for(backend: str) -> Path:
    return VENVS[backend] / "bin" / "python"


def repo_id(size: str, kind: str) -> str:
    return f"Qwen/Qwen3-TTS-12Hz-{size}-{KINDS[kind]}"


def hf_repo_size(repo: str) -> float | None:
    try:
        with urllib.request.urlopen(f"https://huggingface.co/api/models/{repo}/tree/main?recursive=true", timeout=15) as r:
            return round(sum(f.get("size", 0) for f in json.loads(r.read()) if f.get("type") == "file") / 1e9, 1)
    except Exception:
        return None


def guess_lang(text: str) -> str:
    if re.search(r"[가-힯]", text):
        return "ko"
    if re.search(r"[぀-ヿ]", text):
        return "ja"
    if re.search(r"[一-鿿]", text):
        return "zh"
    return "auto"


def audio_secs(path: Path) -> float | None:
    if not shutil.which("ffprobe"):
        return None
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)], capture_output=True)
    try:
        return round(float(r.stdout.strip()), 2)
    except ValueError:
        return None


# ---------------------------------------------------------------- doctor
def detect() -> dict:
    info: dict = {"os": platform.system(), "arch": platform.machine(), "python": platform.python_version()}
    try:
        info["ram_gb"] = round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 1e9, 1)
    except Exception:
        info["ram_gb"] = None
    if info["ram_gb"] is None and info["os"] == "Darwin":
        r = run(["sysctl", "-n", "hw.memsize"], capture_output=True)
        info["ram_gb"] = round(int(r.stdout.strip()) / 1e9, 1) if r.stdout.strip().isdigit() else None
    probe = HOME if HOME.exists() else Path.home()
    info["disk_free_gb"] = round(shutil.disk_usage(probe).free / 1e9, 1)
    info["tools"] = {t: bool(shutil.which(t)) for t in ("uv", "ffmpeg")}
    gpus = []
    if shutil.which("nvidia-smi") and run(["nvidia-smi", "-L"], capture_output=True).returncode == 0:
        gpus.append("nvidia")
    if info["os"] == "Linux":
        for v in Path("/sys/class/drm").glob("card*/device/vendor"):
            try:
                if v.read_text().strip() == "0x8086" and "intel" not in gpus:
                    gpus.append("intel")
            except OSError:
                pass
    info["gpus"] = gpus
    if info["os"] == "Windows":
        info["recommended"] = "none"
        info["why"] = "Native Windows is not supported. Install WSL2 (Ubuntu), run your agent inside Ubuntu and use this skill there."
    elif info["os"] == "Darwin":
        info["recommended"] = "cpu"
        info["why"] = (f"macOS ({'Apple Silicon' if info['arch'] == 'arm64' else 'Intel'}): the CPU backend with the "
                       "standard macOS PyTorch build. Install ffmpeg with `brew install ffmpeg`.")
    elif "nvidia" in gpus:
        info["recommended"] = "cuda"
        info["why"] = "NVIDIA GPU found: CUDA with bfloat16."
    elif "intel" in gpus and info["os"] == "Linux":
        info["recommended"] = "xpu"
        info["why"] = ("Intel GPU found (Arc or Core Ultra integrated graphics). The xpu backend clones a line in about "
                       "7.5 s with bfloat16, against 27-29 s on the CPU.")
    else:
        info["recommended"] = "cpu"
        info["why"] = "No supported GPU found. The CPU works: about 27-29 s per line on a 6-core laptop."
    return info


def installed() -> dict:
    st = load_state()
    out = {"default": st.get("default"), "backends": st.get("backends", {})}
    for b in ("cpu", "xpu"):
        out[f"{b}_runtime"] = py_for(b).exists()
    return out


def cmd_doctor(a) -> int:
    info = detect()
    inst = installed()
    if a.json:
        print(json.dumps({"skill_version": SKILL_VERSION, "home": str(HOME), "system": info, "installed": inst}, indent=2))
        return 0
    say(f"{SKILL_NAME} {SKILL_VERSION}")
    say(f"System     {info['os']} {info['arch']}, RAM {info['ram_gb']} GB, free disk {info['disk_free_gb']} GB")
    say(f"GPU        {', '.join(info['gpus']) or 'none detected'}")
    say("Tools      " + ", ".join(f"{k} {'yes' if v else 'MISSING'}" for k, v in info["tools"].items()))
    say(f"Runtime    {HOME}")
    if inst["backends"]:
        for b, ms in inst["backends"].items():
            say(f"Installed  {b}: {', '.join(ms)}" + ("  (default)" if b == inst["default"] else ""))
    else:
        say("Installed  nothing yet. Run setup.")
    say(f"Suggested  {info['recommended']}: {info['why']}")
    return 0


# ---------------------------------------------------------------- setup
def model_keys(models: list[str], size: str) -> list[str]:
    return [f"{size}-{m}" for m in models]


def plan(backend: str, models: list[str], size: str, online: bool) -> dict:
    venv = VENVS[backend]
    steps = [f"uv venv --python 3.12 {venv}"]
    if backend == "xpu":
        steps += [f"install torch + torchaudio from the PyTorch XPU index ({TORCH_INDEX['xpu']})",
                  "check that PyTorch sees the Intel GPU (needs the Intel compute runtime / Level Zero driver)",
                  f"pin that torch version in {HOME / 'xpu-constraints.txt'} so installing qwen-tts cannot replace it",
                  "install qwen-tts, soundfile, opencc against the pinned torch"]
    elif backend == "cpu" and is_mac():
        steps += [f"install {' '.join(mac_torch())} from PyPI (macOS build)", "install qwen-tts, soundfile, opencc"]
    elif backend == "cpu":
        steps += [f"install torch + torchaudio from the PyTorch CPU index ({TORCH_INDEX['cpu']})",
                  "install qwen-tts, soundfile, opencc"]
    else:
        steps += ["install torch + torchaudio from PyPI (CUDA build)", "install qwen-tts, soundfile, opencc"]
    steps.append("load each chosen model once, which downloads it into the Hugging Face cache")
    if "custom" in models:
        steps.append(f"read one test line on {backend} to check that everything works")
    downloads = [{"what": f"Python environment (PyTorch {backend.upper()}, qwen-tts)",
                  "size": "several GB" if backend in ("xpu", "cuda") else "smaller than the GPU builds"}]
    for m in models:
        repo = repo_id(size, m)
        gb = KNOWN_GB.get((size, m)) or (hf_repo_size(repo) if online else None)
        downloads.append({"what": f"{repo} ({'voice cloning' if m == 'base' else '9 built-in voices'})",
                          "size": f"~{gb} GB" if gb else "size unknown (offline)"})
    notes = ["Weights are public (Apache-2.0): no Hugging Face account needed."]
    if backend == "xpu":
        notes.append("Install the Intel compute runtime first (Arch: sudo pacman -S intel-compute-runtime).")
        notes.append("Do not install openai-whisper into this environment: its triton replaces triton-xpu.")
    if is_mac():
        notes.append("macOS: install the tools with Homebrew first: brew install uv ffmpeg")
    return {"backend": backend, "size": size, "models": models, "home": str(HOME),
            "writes": [str(HOME), str(HF_HOME)], "steps": steps, "downloads": downloads, "notes": notes}


def print_plan(p: dict) -> None:
    say(f"Setup plan  backend={p['backend']}  size={p['size']}  models={', '.join(p['models'])}")
    say("Will write to:")
    for w in p["writes"]:
        say(f"  {w}")
    say("Steps:")
    for s in p["steps"]:
        say(f"  - {s}")
    say("Downloads:")
    for d in p["downloads"]:
        say(f"  - {d['what']} ({d['size']})")
    for n in p["notes"]:
        say(f"Note: {n}")


def uv_pip(py: Path, *args: str) -> None:
    r = run(["uv", "pip", "install", "-q", "-p", str(py), *args])
    if r.returncode != 0:
        raise SystemExit("package install failed (see output above)")


def cmd_setup(a) -> int:
    info = detect()
    if info["os"] == "Windows":
        raise SystemExit(info["why"])
    backend = info["recommended"] if a.backend == "auto" else a.backend
    models = [m.strip() for m in a.models.split(",") if m.strip()]
    bad = [m for m in models if m not in KINDS]
    if bad:
        raise SystemExit(f"unknown model(s): {', '.join(bad)} (choose from custom, base)")
    if info["os"] == "Darwin" and backend != "cpu":
        raise SystemExit("On macOS use --backend cpu (xpu and cuda need Linux).")
    if backend == "xpu" and "intel" not in info["gpus"]:
        say("Warning: no Intel GPU detected; the xpu backend will probably fail.")
    p = plan(backend, models, a.size, online=not a.offline)
    if a.json and not a.yes:
        print(json.dumps(p, indent=2))
        return 0
    print_plan(p)
    if not a.yes:
        say("\nNothing was changed. Re-run with --yes to install.")
        return 0
    if not shutil.which("uv"):
        raise SystemExit("uv is required: https://docs.astral.sh/uv/")
    if not shutil.which("ffmpeg"):
        say("Warning: ffmpeg is missing. Generation will keep raw WAV files only until you install it.")
    HOME.mkdir(parents=True, exist_ok=True)
    py = py_for(backend)
    if not py.exists():
        run(["uv", "venv", "-q", "--python", "3.12", str(VENVS[backend])], check=True)
    if backend == "xpu":
        uv_pip(py, "--index-url", TORCH_INDEX["xpu"], "torch", "torchaudio")
        r = run([str(py), "-c", "import torch; assert torch.xpu.is_available(); print('XPU:', torch.xpu.get_device_name(0))"])
        if r.returncode != 0:
            raise SystemExit("PyTorch cannot see the Intel GPU. Install the Intel compute runtime "
                             "(Arch: sudo pacman -S intel-compute-runtime) and run setup again, or use --backend cpu.")
        cons = HOME / "xpu-constraints.txt"
        r = run([str(py), "-c", "import importlib.metadata as m; print('\\n'.join(f'{n}=={m.version(n)}' for n in ('torch', 'torchaudio')))"],
                capture_output=True)
        cons.write_text(r.stdout)
        uv_pip(py, "-c", str(cons), "--index-strategy", "unsafe-best-match", "--extra-index-url", TORCH_INDEX["xpu"], *PKGS)
    elif backend == "cpu" and is_mac():
        uv_pip(py, *mac_torch())
        uv_pip(py, *PKGS, *mac_torch())  # repeat the pins so qwen-tts cannot move torch or numpy
    elif backend == "cpu":
        uv_pip(py, "--index-url", TORCH_INDEX["cpu"], "torch", "torchaudio")
        uv_pip(py, *PKGS)
    else:
        uv_pip(py, "torch", "torchaudio")
        uv_pip(py, *PKGS)
    st = load_state()
    bk = st.get("backends", {})
    have = set(bk.get(backend, []))
    for m in models:
        say(f"Downloading and loading {repo_id(a.size, m)} ...")
        res = worker(backend, {"action": "load", "repo": repo_id(a.size, m), "device": backend, "takes": []})
        if not res["loaded"]:
            raise SystemExit(f"Could not load {repo_id(a.size, m)}:\n{res['error'][-1500:]}")
        have.add(f"{a.size}-{m}")
    if "custom" in models:
        say(f"Testing with one short line on {backend} ...")
        test = HOME / "selftest.wav"
        res = worker(backend, {"action": "generate", "mode": "custom", "repo": repo_id(a.size, "custom"), "device": backend,
                               "t2s": False, "takes": [{"text": "Ready.", "lang": "en", "speaker": "Ryan", "seed": 1,
                                                        "out": str(test)}]})
        if not (res["takes"] and res["takes"][0].get("ok")):
            raise SystemExit("Test generation failed" + (": use --backend cpu instead." if backend == "xpu" else ".")
                             + "\n" + res["error"][-1500:])
        test.unlink(missing_ok=True)
    bk[backend] = sorted(have)
    save_state({"default": backend, "backends": bk, "skill_version": SKILL_VERSION,
                "installed_at": dt.datetime.now().isoformat(timespec="seconds")})
    say(f"\nReady. {backend}: {', '.join(bk[backend])} (now the default backend)")
    return 0


# ---------------------------------------------------------------- voices
def cmd_voices(a) -> int:
    if a.json:
        print(json.dumps(SPEAKERS, indent=2))
        return 0
    for k, v in SPEAKERS.items():
        say(f"{k:9} {v}")
    say("\nEvery voice can read all 10 languages; each sounds best in its native language. "
        "Defaults: Chinese Vivian, English Ryan, Japanese Ono_Anna, Korean Sohee, others Ryan.")
    return 0


# ---------------------------------------------------------------- generate
GPU_HELP = ("  GPU_NOT_VISIBLE: PyTorch cannot see the GPU. If an agent sandbox runs this command, it is probably\n"
            "  hiding the GPU device: run the same command outside the sandbox, or use --backend cpu.\n"
            "  Codex users can allow it permanently: see `qwen3_tts.py codex-rule`.")


def worker(backend: str, payload: dict) -> dict:
    """Run scripts/worker.py in the runtime. Returns {"loaded": bool, "takes": [...], "error": str}."""
    env = {**os.environ, "PYTHONWARNINGS": "ignore"}
    p = subprocess.Popen([str(py_for(backend)), str(SKILL_DIR / "scripts" / "worker.py")], text=True,
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
    p.stdin.write(json.dumps(payload))
    p.stdin.close()
    out = {"loaded": False, "takes": [], "gpu_not_visible": False}
    for line in p.stdout:
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("event") == "loaded":
            out["loaded"] = True
            say(f"  {payload['repo']} loaded on {ev['device']} ({ev['dtype']}, {ev['secs']} s)")
        elif ev.get("event") == "gpu_not_visible":
            out["gpu_not_visible"] = True
            say(GPU_HELP)
        elif ev.get("event") == "done":
            t = ev["take"]
            out["takes"].append(t)
            say(f"  {Path(t['out']).stem}: {'done' if t['ok'] else 'FAILED'}"
                + (f" ({t['secs']} s for {t['audio_secs']} s of audio)" if t["ok"] else f" ({t.get('error', '')[:200]})"))
    err = p.stderr.read()
    p.wait()
    out["error"] = ("GPU_NOT_VISIBLE: " if out["gpu_not_visible"] else "") + err[-2000:]
    return out


def ff(args: list[str]) -> bool:
    return run(["ffmpeg", "-loglevel", "error", "-y", *args], capture_output=True).returncode == 0


def post(raw: Path, outdir: Path, stem: str, sr: int, a) -> dict:
    """Trim silence, 30 ms fade-out, loudness to -16 LUFS; WAV + MP3 (+ OGG). The raw output is kept."""
    files = {"raw_wav": str(raw.relative_to(outdir))}
    if not shutil.which("ffmpeg") or a.no_post:
        return files
    lufs = a.loudness if a.loudness is not None else -16
    chain = ("silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
             "silenceremove=start_periods=1:start_threshold=-45dB,afade=t=in:d=0.03,areverse,"
             f"loudnorm=I={lufs}:TP=-1.5:LRA=11")
    wav = outdir / f"{stem}.wav"
    if not ff(["-i", str(raw), "-af", chain, "-ar", str(sr), str(wav)]):
        return files
    files["wav"] = wav.name
    for fmt in a.formats:
        out = outdir / f"{stem}.{fmt}"
        codec = ["-c:a", "libmp3lame", "-b:a", "160k"] if fmt == "mp3" else ["-c:a", "libvorbis", "-q:a", "6"]
        if ff(["-i", str(wav), *codec, str(out)]):
            files[fmt] = out.name
    return files


def preview_page(outdir: Path, manifest: dict) -> None:
    rows = []
    for it in manifest["items"]:
        if not it["ok"]:
            continue
        src = it["files"].get("mp3") or it["files"].get("wav") or it["files"]["raw_wav"]
        who = it.get("speaker") or "clone"
        rows.append(f"<tr><td>{html.escape(it['id'])}</td><td>{html.escape(who)} · seed {it['seed']}</td>"
                    f"<td>{html.escape(it['text'])}</td>"
                    f"<td><audio controls preload=none src=\"{html.escape(src)}\"></audio></td></tr>")
    voice = "cloned from " + Path(manifest["reference"]).name if manifest.get("reference") else "built-in voices"
    page = (f"<!doctype html><meta charset=utf-8><title>{html.escape(manifest['name'])}</title>"
            "<style>body{font:15px system-ui;max-width:1000px;margin:2em auto;padding:0 1em}"
            "td{padding:6px 10px;vertical-align:top}th{text-align:left;padding:6px 10px}</style>"
            f"<h1>{html.escape(manifest['name'])}</h1>"
            f"<p>{html.escape(manifest['model'])} · {html.escape(voice)} · {html.escape(manifest['backend'])}"
            f" ({html.escape(manifest['dtype'])}) · {len(rows)} take(s)</p>"
            f"<table><tr><th>File</th><th>Voice</th><th>Text</th><th></th></tr>{''.join(rows)}</table>"
            "<p><small>Generated locally with Qwen3-TTS (Apache-2.0).</small></p>")
    (outdir / "index.html").write_text(page)


def read_lines(a) -> list[dict]:
    if a.jobs:
        lines = json.loads(Path(a.jobs).read_text(encoding="utf-8"))
        if not isinstance(lines, list) or not all(isinstance(j, dict) and j.get("text") for j in lines):
            raise SystemExit("--jobs must be a JSON array of objects with at least a \"text\" field")
        return lines
    text = Path(a.text_file).read_text(encoding="utf-8").strip() if a.text_file else (a.text or "").strip()
    if not text:
        raise SystemExit("Text is required (--text, --text-file or --jobs)")
    return [{"text": text}]


def cmd_generate(a) -> int:
    clone = a.cmd == "clone"
    kind = "base" if clone else "custom"
    if not 1 <= a.n <= 10:
        raise SystemExit("--n must be between 1 and 10")
    ref = ref_text = None
    if clone:
        ref = Path(a.ref).expanduser().resolve()
        if not ref.is_file():
            raise SystemExit(f"Reference recording not found: {a.ref}")
        ref_text = (Path(a.ref_text_file).read_text(encoding="utf-8") if a.ref_text_file else (a.ref_text or "")).strip()
        if not ref_text:
            raise SystemExit("Cloning needs the exact transcript of the reference (--ref-text or --ref-text-file)")
    lines = read_lines(a)
    name = slugify(a.name or (lines[0].get("id") if a.jobs else lines[0]["text"]) or "line")
    base = Path(a.out_dir or f"{SKILL_NAME}-output").resolve()
    outdir = base / f"{dt.datetime.now():%Y%m%d-%H%M%S}-{name}"
    while outdir.exists():
        outdir = outdir.with_name(outdir.name + "-x")

    seeds = [a.seed + i for i in range(a.n)] if a.seed is not None else random.sample(range(1, 2**31 - 1), a.n)
    takes = []
    for i, j in enumerate(lines, 1):
        jid = slugify(str(j.get("id") or (name if len(lines) == 1 else f"{name}-{i:02d}")))
        text = " ".join(j["text"].split())
        lang = j.get("lang") or a.lang or guess_lang(text)
        if lang not in LANGS:
            raise SystemExit(f"Unknown language '{lang}'. Use one of: {', '.join(LANGS)}")
        spk = None
        if not clone:
            spk = j.get("speaker") or a.speaker or DEFAULT_SPEAKER.get(lang, "Ryan")
            if spk not in SPEAKERS:
                raise SystemExit(f"Unknown voice: {spk}. Run `voices` to list them.")
        for s in seeds:
            stem = f"{jid}-seed{s}"
            takes.append({"id": stem, "text": text, "lang": lang, "speaker": spk, "seed": s,
                          "out": str(outdir / "raw" / f"{stem}.wav")})

    st = load_state()
    backend = a.backend or st.get("default") or detect()["recommended"]
    if backend == "none":
        raise SystemExit(detect()["why"])
    dtype = a.dtype or ("float32" if backend == "cpu" else "bfloat16")
    repo = repo_id(a.size, kind)
    payload = {"action": "generate", "mode": "clone" if clone else "custom", "repo": repo, "device": backend,
               "dtype": dtype, "ref": str(ref) if ref else None, "ref_text": ref_text, "t2s": not a.no_t2s,
               "takes": takes}

    if a.dry_run:
        say(f"Dry run: {len(takes)} take(s) with {repo} on {backend} ({dtype})"
            + (f", cloned from {ref}" if ref else "") + f" -> {outdir}")
        if ref_text:
            say(f"  reference transcript: {ref_text}")
        for t in takes:
            say(f"  {t['id']}: [{t['lang']}{', ' + t['speaker'] if t['speaker'] else ''}] {t['text']}")
        say("Nothing was generated.")
        return 0
    if not py_for(backend).exists():
        raise SystemExit(f"The {backend} runtime is not installed. Run: doctor, then setup --backend {backend}")
    if f"{a.size}-{kind}" not in st.get("backends", {}).get(backend, []):
        raise SystemExit(f"{repo} is not downloaded for {backend}. Run: setup --backend {backend} --models {kind} "
                         f"--size {a.size} (then --yes)")

    (outdir / "raw").mkdir(parents=True)
    say(f"Generating {len(takes)} take(s) with {repo} on {backend} ...")
    res = worker(backend, payload)
    if not res["loaded"] and not res["gpu_not_visible"]:
        say(res["error"][-1500:])
    by_out = {r["out"]: r for r in res["takes"]}
    items = []
    for t in takes:
        r = by_out.get(t["out"], {"ok": False, "error": res["error"][-800:]})
        it = {"id": t["id"], "text": t["text"], "text_sent": r.get("text_sent", t["text"]), "lang": t["lang"],
              "speaker": t["speaker"], "seed": t["seed"], "ok": bool(r.get("ok")), "gen_secs": r.get("secs"),
              "audio_secs": r.get("audio_secs")}
        if it["ok"]:
            it["files"] = post(Path(t["out"]), outdir, t["id"], r.get("sr", 24000), a)
        else:
            it["error"] = r.get("error", "")
        items.append(it)
    manifest = {"skill": SKILL_NAME, "skill_version": SKILL_VERSION,
                "created": dt.datetime.now().isoformat(timespec="seconds"), "name": name, "mode": a.cmd,
                "model": repo, "backend": backend, "dtype": dtype,
                "reference": str(ref) if ref else None, "reference_secs": audio_secs(ref) if ref else None,
                "reference_text": ref_text, "to_simplified": not a.no_t2s, "request": a.request or "",
                "post": {"enabled": not a.no_post and bool(shutil.which("ffmpeg")),
                         "loudness": a.loudness if a.loudness is not None else -16, "formats": a.formats},
                "items": items}
    (outdir / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
    ok = [i for i in items if i["ok"]]
    if ok:
        preview_page(outdir, manifest)
    say(f"\n{len(ok)}/{len(items)} done -> {outdir}")
    for i in ok:
        say(f"  {i['id']}: " + ", ".join(v for k, v in i["files"].items() if k != "raw_wav"))
    if ok:
        say(f"  preview: {outdir / 'index.html'}")
    if not shutil.which("ffmpeg"):
        say("  (ffmpeg not found: kept the raw WAV files only)")
    return 0 if len(ok) == len(items) else 1


# ---------------------------------------------------------------- codex rule
def cmd_codex_rule(a) -> int:
    """Print a Codex rule that lets this script run outside the sandbox (needed for the GPU). Writes nothing."""
    script = Path(__file__)
    paths = sorted({str(script.resolve()), str(script.absolute())})
    say("# Save as ~/.codex/rules/qwen3-tts.rules, then restart Codex.")
    say("# Lets Codex run the Qwen3-TTS script outside its sandbox without asking, so it can use the GPU.")
    for pth in paths:
        say("prefix_rule(")
        say(f'    pattern = ["python3", "{pth}"],')
        say('    decision = "allow",')
        say('    justification = "Qwen3-TTS needs the GPU, which the Codex sandbox hides",')
        say(")")
    return 0


# ---------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser(prog="qwen3_tts.py", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("doctor", help="read-only system check")
    d.add_argument("--json", action="store_true")

    s = sub.add_parser("setup", help="show install plan; --yes to install")
    s.add_argument("--backend", choices=["auto", "cpu", "xpu", "cuda"], default="auto")
    s.add_argument("--models", default="custom,base", help="comma list: custom (9 built-in voices), base (cloning)")
    s.add_argument("--size", choices=SIZES, default="0.6B")
    s.add_argument("--yes", action="store_true", help="actually install")
    s.add_argument("--offline", action="store_true", help="do not query Hugging Face for sizes")
    s.add_argument("--json", action="store_true")

    v = sub.add_parser("voices", help="list the 9 built-in voices")
    v.add_argument("--json", action="store_true")

    sub.add_parser("codex-rule", help="print a Codex rule so the GPU works inside Codex")

    for cmd in ("say", "clone"):
        g = sub.add_parser(cmd, help="read text with a built-in voice" if cmd == "say" else "clone a voice from a reference recording")
        g.add_argument("--text", help="the line to read")
        g.add_argument("--text-file", help="file containing the line (safer for quotes)")
        g.add_argument("--jobs", help='JSON array: [{"id", "text", "lang"?, "speaker"?}, ...]')
        if cmd == "clone":
            g.add_argument("--ref", required=True, help="reference recording: ~6 s, one speaker, quiet, wav")
            g.add_argument("--ref-text", help="exact transcript of the reference recording")
            g.add_argument("--ref-text-file", help="file with the exact transcript")
        else:
            g.add_argument("--speaker", help="built-in voice (see `voices`)")
        g.add_argument("--lang", choices=list(LANGS), help="language of the lines (default: guessed per line)")
        g.add_argument("--size", choices=SIZES, default="0.6B")
        g.add_argument("--no-t2s", action="store_true", help="do not convert Chinese text to Simplified (not recommended)")
        g.add_argument("--n", type=int, default=1, help="takes per line, each with its own seed (max 10)")
        g.add_argument("--seed", type=int, help="first seed; others count up from it")
        g.add_argument("--backend", choices=["cpu", "xpu", "cuda"])
        g.add_argument("--dtype", choices=["bfloat16", "float32"], help="default: bfloat16 on GPU, float32 on CPU")
        g.add_argument("--request", help="the user's original wording, saved in the manifest")
        g.add_argument("--name", help="short name for the folder and files")
        g.add_argument("--out-dir", help=f"parent folder (default ./{SKILL_NAME}-output)")
        g.add_argument("--formats", type=lambda x: [f for f in x.split(",") if f in ("mp3", "ogg")], default=["mp3"],
                       help="extra formats besides WAV: mp3, ogg (default mp3)")
        g.add_argument("--loudness", type=float, help="target LUFS (default -16)")
        g.add_argument("--no-post", action="store_true", help="keep raw model output only")
        g.add_argument("--dry-run", action="store_true", help="show what would be generated, change nothing")

    a = ap.parse_args()
    if a.cmd == "doctor":
        return cmd_doctor(a)
    if a.cmd == "setup":
        return cmd_setup(a)
    if a.cmd == "voices":
        return cmd_voices(a)
    if a.cmd == "codex-rule":
        return cmd_codex_rule(a)
    return cmd_generate(a)


if __name__ == "__main__":
    sys.exit(main())
