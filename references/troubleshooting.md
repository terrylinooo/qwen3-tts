# Troubleshooting

## Missing runtime or model

Generation never installs. Use the [setup approval flow](../SKILL.md#check-and-set-up) with `setup --backend <b> --models <custom|base> [--size 1.7B]`. Pick the backend per run with `--backend`.

## PyTorch cannot see the Intel GPU

Install the [Intel compute runtime](hardware.md) and rerun setup, or use `--backend cpu`. Check XPU manually:

```bash
~/.local/share/qwen3-tts/.venv-xpu/bin/python -c "import torch; print(torch.xpu.is_available(), torch.xpu.get_device_name(0))"
```

Expect `True` and the device name. If installing `qwen-tts` replaced XPU torch with a CPU/CUDA build, repeat XPU setup. After plan approval, `setup --backend xpu --yes` pins torch and torchaudio in `xpu-constraints.txt`.

## GPU_NOT_VISIBLE

Codex’s Linux sandbox can hide GPU devices under `/dev`. Approve one run outside the sandbox, choose an installed CPU backend, or print a rule for this script.

```bash
python3 ~/.agents/skills/qwen3-tts/scripts/qwen3_tts.py codex-rule
```

From the skill checkout, `python3 scripts/qwen3_tts.py codex-rule` also works. Save the printed rule to `~/.codex/rules/qwen3-tts.rules` and restart Codex.

## Sandbox blocks setup

Approve network access and writes to the [runtime and model paths](hardware.md#setup-and-storage), or run the approved `setup ... --yes` command in your terminal.

## No MP3 or OGG

Install ffmpeg and generate again.

## Misread words

Check [Simplified conversion](voices.md#pronunciation) and the exact reference transcript. Try another seed, speaker, or a cloned voice for English terms.

## Batch transcription check

Use a separate Whisper environment. Installing `openai-whisper` into the XPU environment can replace `triton-xpu` with an older `triton` and cause `cannot import name 'make_tensordesc_args'`. Rerun XPU setup if that happens.

```bash
pip install faster-whisper
python -c "
from faster_whisper import WhisperModel
m = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8')
segs, _ = m.transcribe('qwen3-tts-output/<folder>/<id>-seed<seed>.wav', beam_size=5)
print(''.join(s.text for s in segs))"
```

For Chinese, compare in Simplified or pinyin and ignore punctuation. Whisper may substitute homophones or write “Claude” as “Cloud.” Check the audio before treating these as TTS errors.
