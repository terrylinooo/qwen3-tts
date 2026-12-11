# qwen3-tts

**English** · [繁體中文](readmes/README.zh-TW.md) · [简体中文](readmes/README.zh-CN.md) · [日本語](readmes/README.ja.md) · [한국어](readmes/README.ko.md) · [Français](readmes/README.fr.md) · [Deutsch](readmes/README.de.md) · [Español](readmes/README.es.md) · [Português](readmes/README.pt-BR.md) · [Italiano](readmes/README.it.md) · [Русский](readmes/README.ru.md) · [Türkçe](readmes/README.tr.md) · [العربية](readmes/README.ar.md) · [Tiếng Việt](readmes/README.vi.md) · [Bahasa Indonesia](readmes/README.id.md)

An unofficial Claude Code and Codex skill for running Alibaba’s Qwen3-TTS locally. Clone a voice from a recording or read text with a built-in voice.

## Hands-on tests

- Hands-on test: [Qwen3-TTS Voice Cloning: Intel GPU at ~8 s per Line](https://terryl.in/en/blog/qwen3-tts-intel-gpu)
- TTS built-in voice comparison: [Free Open-Source TTS: Built-in Voices Across 12 Models](https://terryl.in/en/blog/open-source-tts-builtin-voices)
- Voice cloning comparison: [AI Voice Cloning: I Tested 11 Free, Open Source TTS Models](https://terryl.in/en/blog/open-source-tts-voice-cloning)

## What it does

- Clone from a reference WAV and its exact transcript (Base).
- Read in 10 languages with 9 built-in voices (CustomVoice), including Sichuan and Beijing accents.
- Batch lines with `lines.json` and regenerate takes from saved seeds.
- Export WAV and MP3, with optional OGG and a browser preview.

## Install

**Claude Code**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.claude/skills/qwen3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.agents/skills/qwen3-tts
```

**Or ask your agent to install it**
```
Install this skill: https://github.com/terrylinooo/qwen3-tts
```

For one project only, clone into `.claude/skills/qwen3-tts` (Claude Code) or `.agents/skills/qwen3-tts` (Codex) inside the project. Restart the agent if the skill does not show up.

Requires Linux x86-64 (or WSL2) or macOS, Python 3.9+, [`uv`](https://docs.astral.sh/uv/), and `ffmpeg` for post-processing and MP3/OGG.

## Use

Start with `doctor`. Review the setup plan before approving the runtime and model downloads. For cloning, provide a recording you have permission to use and its transcript.

**Claude Code**
```
/qwen3-tts doctor
/qwen3-tts setup
/qwen3-tts voices
/qwen3-tts say "歡迎來到月球基地的酒吧。" with Uncle_Fu
/qwen3-tts say "Welcome to the bar on the lunar base." with Aiden, 3 versions
/qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "Welcome back, captain."
```

**Codex** (use `$` or pick the skill with `/skills`)
```
$qwen3-tts doctor
$qwen3-tts setup
$qwen3-tts voices
$qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "Welcome back, captain."
```

### Or just say it

```
Read this line in a mature Chinese male voice: "今天想喝點什麼？"
Clone my voice from me.wav and say these five lines in Japanese
Give me 3 versions of the shopkeeper greeting with a Sichuan accent, as ogg for Godot
```

| Subcommand | What it does |
|---|---|
| `doctor` | Checks the system, GPU, tools and installed models |
| `setup` | Previews the install and runs it with `--yes` |
| `voices` | Lists built-in voices |
| `say` | Reads with a built-in voice |
| `clone` | Reads with a voice cloned from your recording |
| `codex-rule` | Prints a Codex rule for GPU access |

Generation saves audio under `./qwen3-tts-output/<time>-<name>/` with an `index.html` preview when a take succeeds. See [CLI examples and output options](references/voices.md#cli-examples).

## Hardware

Use Intel Arc or Core Ultra integrated graphics (`xpu`), NVIDIA (`setup --backend cuda`), or a CPU (`cpu`). Use the CPU backend in WSL2 and on macOS (Apple Silicon or Intel). See [requirements, timings and disk usage](references/hardware.md) and [GPU access in Codex](references/troubleshooting.md#gpu_not_visible).

## What it cannot do

- Speak Cantonese or Taiwanese.
- Follow tone directions or design a voice.
- Clone without the exact reference transcript.
- Reliably pronounce English terms in Chinese lines. See the [test results](references/voices.md#pronunciation).

## Related repos

| Repo | Model | Test article |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Testing VoxCPM2 Voice Cloning on Code Switching and Tech Jargon](https://terryl.in/en/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Kokoro TTS: Free Open Source TTS for Game Character Voices](https://terryl.in/en/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS Voice Cloning: All 10 English Clips Passed](https://terryl.in/en/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3: Local Voice Cloning, No Dedicated GPU](https://terryl.in/en/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: Free Open-Source AI Voice Cloning That Runs on CPU](https://terryl.in/en/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) ⭐ | Qwen3-TTS | [Qwen3-TTS Voice Cloning: Intel GPU at ~8 s per Line](https://terryl.in/en/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS Tested: Free AI Voice Cloning on a Laptop CPU](https://terryl.in/en/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS Voice Cloning Test: Free for Commercial Use](https://terryl.in/en/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS 2.5 Voice Cloning Test: Free for Commercial Use](https://terryl.in/en/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice Voice Cloning: 646 Languages, Non-Commercial TTS](https://terryl.in/en/blog/omnivoice-voice-cloning) |

## License

The skill is [MIT](LICENSE). Qwen3-TTS uses Apache-2.0 and permits commercial use. See [license details](references/license.md).

## More from the author

[Articles on AI tools for game development](https://terryl.in/en/blog)
