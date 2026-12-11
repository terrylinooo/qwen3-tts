# Hardware and backends

| Backend | Hardware | Requirements |
|---|---|---|
| `xpu` | Intel Arc A/B or Core Ultra integrated (Meteor Lake, Arrow Lake, Lunar Lake, Panther Lake) | PyTorch XPU and Intel compute runtime (Level Zero). Arch: `sudo pacman -S intel-compute-runtime`. The skill runs on Arch Linux. |
| `cuda` | NVIDIA GPU | Uses `cuda:0`. This skill requires no FlashAttention 2 setup. |
| `cpu` | x86-64 Linux | On Windows, run the agent and CPU backend in WSL2 (Ubuntu). Native Windows is unsupported. |
| `cpu` | macOS, Apple Silicon or Intel | PyTorch from PyPI. See [macOS](#macos). |

`--dtype` defaults to bfloat16 on GPU and float32 on CPU. The two sounded similar in tests, but one line lasted 5.3 s versus 6.0 s.

## macOS

Apple Silicon and Intel Macs use the `cpu` backend. Install the tools with Homebrew, then run setup.

```
brew install uv ffmpeg
python3 ~/.agents/skills/qwen3-tts/scripts/qwen3_tts.py setup
python3 ~/.agents/skills/qwen3-tts/scripts/qwen3_tts.py setup --yes
```

Setup installs the standard macOS PyTorch build from PyPI. Intel Macs get torch 2.2.2 with NumPy 1.x, the last PyTorch release for Intel Macs.

## Measured speed

0.6B clone of a 5–6 s Chinese line on a Core Ultra 5 322 laptop (Panther Lake).

| Backend | Time per line | Time per second of audio |
|---|---|---|
| CPU (6 cores, float32) | 27–29 s | ~4.4 s |
| Intel GPU (float32) | ~11 s | ~1.8 s |
| Intel GPU (bfloat16) | ~7.5 s | ~1.4 s |

Intel GPU batches averaged 8.5 s per cloned line and 9 s per built-in voice line with bfloat16. Each command loads the model once (~8 s) and the first Intel GPU line adds ~3 s of compilation. Use `--jobs` to share that overhead.

## Setup and storage

- Defaults are `--backend auto`, `--models custom,base` and `--size 0.6B`. Base and CustomVoice each take ~2.4 GB at 0.6B. `setup --size 1.7B` looks up sizes on Hugging Face. `--offline` skips size queries.
- Setup uses `uv` to create a Python 3.12 runtime and reads a test line if CustomVoice is selected. Allow several GB for XPU or CUDA PyTorch and less for CPU. Installation requires network access.
- Runtime, `state.json` and `xpu-constraints.txt` live under `~/.local/share/qwen3-tts` (`QWEN3_TTS_HOME`). CPU and CUDA share `.venv`. XPU uses `.venv-xpu`.
- Public weights use the Hugging Face cache (`~/.cache/huggingface`, overridden with `HF_HOME`). No account required.
- Generation uses the last backend installed by setup, or the detected recommendation if none is recorded. Override with `--backend cpu`, `--backend xpu` or `--backend cuda`. Use `--json` with `doctor`, `voices` or the setup plan for machine-readable output.
