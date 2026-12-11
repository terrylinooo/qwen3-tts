---
name: qwen3-tts
description: Run Qwen3-TTS locally on Intel GPU, NVIDIA GPU, or CPU. Use for voice cloning from an authorized recording or speech in 10 languages with built-in voices, including Sichuan and Beijing accents. Handles Qwen TTS requests and /qwen3-tts or $qwen3-tts.
argument-hint: "[setup|doctor|voices|say|clone|codex-rule] <text>"
---

# Qwen3-TTS

Run `python3 <skill-dir>/scripts/qwen3_tts.py` from the user’s project. The skill directory contains this file. Pass text as a single `--text` argument via an argument array, or use a temporary file with `--text-file`. Keep raw user text out of shell commands. Use `--jobs lines.json` for batches.

## Check and set up

1. Run the read-only `doctor` before setup or generation. Explain the result if asked. If a runtime or model is missing, explain and offer setup.
2. Run `setup --backend <cpu|xpu|cuda> --models <custom,base>` without `--yes`. Use the backend recommended by `doctor`. Show the download sizes and destination paths. See [hardware and setup options](references/hardware.md).
3. After the user approves, repeat the command with `--yes`. If the sandbox blocks installation, request permission or give the user the exact command to run. Setup ends with `Ready.`.

## Map the request to the CLI

Honor explicit subcommands after `/qwen3-tts` or `$qwen3-tts`. With no task, show the [usage examples](README.md#use). For `voices`, list the voices and help the user choose. For `codex-rule`, show the printed rule and let the user decide whether to save it.

| Request | CLI |
|---|---|
| Read in a built-in voice | `say --speaker <voice>`. “Mature Chinese male” → `Uncle_Fu`, “Sichuan accent” → `Eric`, “Beijing accent” → `Dylan`, “American guy” → `Aiden`. |
| Clone my voice from me.wav | `clone --ref me.wav` with the exact transcript. |
| Read in Japanese | `--lang ja`. Pass an explicit [language code](references/voices.md#languages) for each line. |
| Three versions | `--n 3` |
| Same as before | Reuse the text and `--seed` from `manifest.json`. |
| Bigger model | `--size 1.7B`, installed separately with `setup --size 1.7B`. |
| OGG for Godot or Unity | `--formats mp3,ogg` |

## Clone and generate

Before cloning, ask for a [reference WAV](references/voices.md#reference-recording) the user has the right to use and its exact transcript (`--ref-text "…"` or `--ref-text-file ref.txt`). Confirm permission before using someone else’s voice.

On the first generation in each project, remind the user that the models and tokenizer are Apache-2.0 and allow commercial use. Voice permission is separate. [License details](references/license.md)

Use the [CLI examples and settings](references/voices.md#cli-examples) to generate. Mention relevant [pronunciation limits](references/voices.md#pronunciation) up front. Report the files, voice and preview path. If generation fails or misreads a word, see [troubleshooting](references/troubleshooting.md). Get approval before running outside the sandbox and tell the user before switching to an installed CPU backend.

## Hands-on test

[Qwen3-TTS Voice Cloning: Intel GPU at ~8 s per Line](https://terryl.in/en/blog/qwen3-tts-intel-gpu)
