# Models, voices and generation

[Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) uses the 12 Hz speech tokenizer.

| Model | Sizes | Use |
|---|---|---|
| Base | 0.6B, 1.7B | `clone` |
| CustomVoice | 0.6B, 1.7B | `say` |
| VoiceDesign | 1.7B | Voice design, outside this skill |

Generation defaults to `--size 0.6B`. The upstream 1.7B CustomVoice and VoiceDesign models support tone directions. This CLI exposes neither tone directions nor VoiceDesign.

## Languages

`--lang` accepts `zh en ja ko de fr ru pt es it auto` (Chinese, English, Japanese, Korean, German, French, Russian, Portuguese, Spanish, Italian, or automatic). By default the script detects Korean, Japanese or Chinese script per line and uses `auto` otherwise.

## Built-in voices

All voices support the 10 languages and sound best in their native language. Accent presets come from the built-in voices.

| `--speaker` | Voice |
|---|---|
| Vivian | Bright young woman, Chinese (default) |
| Serena | Gentle young woman, Chinese |
| Uncle_Fu | Mature man, low and mellow, Chinese |
| Dylan | Young man, Beijing accent |
| Eric | Lively man, Chengdu accent |
| Ryan | Rhythmic man, English (default for English and languages without a default) |
| Aiden | Upbeat American man |
| Ono_Anna | Playful woman, Japanese (default) |
| Sohee | Expressive woman, Korean (default) |

## Reference recording

Use `--ref` with a quiet, single-speaker WAV free of music and background noise. The tests used about 6 s. Upstream supports 3 s. Supply the exact words with `--ref-text` or `--ref-text-file`.

## CLI examples

```bash
python3 <skill-dir>/scripts/qwen3_tts.py say --text "<line>" --lang <code> --speaker <voice> --request "<user's words>" --name <short-name> [--n 3]
python3 <skill-dir>/scripts/qwen3_tts.py clone --ref <recording> --ref-text-file <transcript.txt> --text "<line>" --lang <code> --name <short-name> [--n 3]
python3 <skill-dir>/scripts/qwen3_tts.py clone --ref <recording> --ref-text-file <transcript.txt> --jobs lines.json --name <short-name>
```

In these templates, replace angle-bracket placeholders and omit brackets around optional arguments. `lines.json` takes a JSON array with `text` required and `id`, `lang` and `speaker` optional. Per-line settings override command flags. `speaker` applies to `say`.

```json
[{"id": "bar-zh-01", "text": "...", "lang": "zh"}, {"id": "bar-ja-01", "text": "...", "lang": "ja", "speaker": "Ono_Anna"}]
```

Additional skill prompts:

```text
$qwen3-tts say "歡迎來到月球基地的酒吧。" with Uncle_Fu
/qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "Welcome back, captain.", 3 versions
$qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "Welcome back, captain.", 3 versions
```

- `--n` takes per line defaults to 1 and accepts 1–10. Seeds are random by default. `--seed` sets the first seed and later takes count up from it.
- `--dry-run` previews the takes and destination. `--out-dir` changes the output parent (`./qwen3-tts-output/`). `--name` sets the folder suffix and default file ID.
- Each take is named `<id>-seed<seed>`. Raw WAVs stay in `raw/`. `manifest.json` records original and model input text, voice or reference and transcript, seeds, model, backend, dtype, timings and any `--request`. `index.html` previews successful takes.
- Post-processing trims silence, adds a 30 ms fade-out and normalizes to −16 LUFS (`--loudness`). WAV and MP3 are the default. Choose MP3 and/or OGG with `--formats`. `--no-post` or missing ffmpeg leaves only raw WAV audio.

## Pronunciation

- OpenCC `tw2s` converts Chinese lines and reference transcripts to Simplified. Leave it on unless you need `--no-t2s`. In tests, Traditional input turned 帶著 into 擦着 and the 調 in 調一杯 into 淘, and misread 設計得, 自動 and 調小. Conversion fixed those examples.
- Of 20 mixed Chinese-English lines, 8 were fully correct in Traditional and 13 in Simplified. Three.js, TypeScript and Midjourney were misread, “log” became “Lock,” and “cold start” became “code start.”
- Vivian misread “Claude Code” and “CLI.” Ryan said “Clot” for “Claude.” The cloned voice read those lines correctly.
- Plain native sentences mostly worked. Other errors included Italian fixato → fissato, Spanish el agente → la gente, and Korean bug → 바그.
