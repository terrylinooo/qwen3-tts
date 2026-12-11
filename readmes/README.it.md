# qwen3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · **Italiano** · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Uno skill non ufficiale per Claude Code e Codex che esegue in locale Qwen3-TTS di Alibaba. Clona una voce da una registrazione o leggi un testo con una voce integrata.

## Cosa fa

- Clona da un WAV di riferimento e dalla sua trascrizione esatta (Base).
- Legge in 10 lingue con 9 voci integrate (CustomVoice), inclusi gli accenti del Sichuan e di Pechino.
- Genera battute in batch con `lines.json` e rigenera i take dai seed salvati.
- Esporta WAV e MP3, con OGG e un'anteprima nel browser opzionali.

## Installazione

**Claude Code**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.claude/skills/qwen3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.agents/skills/qwen3-tts
```

**Oppure chiedi al tuo agente di installarlo**
```
Install this skill: https://github.com/terrylinooo/qwen3-tts
```

Per un solo progetto, clona in `.claude/skills/qwen3-tts` (Claude Code) o `.agents/skills/qwen3-tts` (Codex) all'interno del progetto. Se lo skill non compare, riavvia l'agente.

Richiede Linux x86-64 (o WSL2) o macOS, Python 3.9+, [`uv`](https://docs.astral.sh/uv/) e `ffmpeg` per la post-elaborazione e MP3/OGG.

## Utilizzo

Parti da `doctor`. Controlla il piano di installazione prima di approvare il download dell'ambiente e dei modelli. Per clonare, fornisci una registrazione che hai il permesso di usare e la sua trascrizione.

**Claude Code**
```
/qwen3-tts doctor
/qwen3-tts setup
/qwen3-tts voices
/qwen3-tts say "歡迎來到月球基地的酒吧。" with Uncle_Fu
/qwen3-tts say "Welcome to the bar on the lunar base." with Aiden, 3 versions
/qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "Bentornato, capitano."
```

**Codex** (usa `$` oppure scegli lo skill con `/skills`)
```
$qwen3-tts doctor
$qwen3-tts setup
$qwen3-tts voices
$qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "Bentornato, capitano."
```

### Oppure chiedilo a parole

```
Leggi questa battuta con una voce maschile matura in cinese: «今天想喝點什麼？»
Clona la mia voce da me.wav e leggi queste cinque battute in giapponese
Dammi 3 versioni del saluto del negoziante con accento del Sichuan, in ogg per Godot
```

| Sottocomando | Cosa fa |
|---|---|
| `doctor` | Controlla sistema, GPU, strumenti e modelli installati |
| `setup` | Mostra l'installazione e la esegue con `--yes` |
| `voices` | Elenca le voci integrate |
| `say` | Legge con una voce integrata |
| `clone` | Legge con una voce clonata dalla tua registrazione |
| `codex-rule` | Stampa una regola di Codex per l'accesso alla GPU |

Quando un take riesce, l'audio viene salvato in `./qwen3-tts-output/<time>-<name>/` con un'anteprima `index.html`. Vedi gli [esempi di CLI e le opzioni di output](../references/voices.md#cli-examples).

## Hardware

Usa la grafica integrata Intel Arc o Core Ultra (`xpu`), NVIDIA (`setup --backend cuda`) o la CPU (`cpu`). In WSL2 e su macOS (Apple Silicon o Intel) usa il backend CPU. Vedi [requisiti, tempi e spazio su disco](../references/hardware.md) e [accesso alla GPU in Codex](../references/troubleshooting.md#gpu_not_visible).

## Cosa non sa fare

- Parlare cantonese o hokkien.
- Seguire indicazioni sul tono o progettare voci.
- Clonare senza la trascrizione esatta del riferimento.
- Pronunciare in modo affidabile termini inglesi nelle battute in cinese. Vedi i [risultati dei test](../references/voices.md#pronunciation).

## Articoli correlati

- Test del modello: [Qwen3-TTS: clonare la voce, GPU Intel ~8 s a frase](https://terryl.in/it/blog/qwen3-tts-intel-gpu)
- Confronto delle voci integrate TTS: [Text to speech gratis: voci integrate di 12 modelli a confronto](https://terryl.in/it/blog/open-source-tts-builtin-voices)
- Confronto della clonazione vocale: [Voice cloning open source: 11 modelli TTS gratuiti a confronto](https://terryl.in/it/blog/open-source-tts-voice-cloning)

## Repo correlati

| Repo | Modello | Articolo di test |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonare la voce con VoxCPM2 in un italiano pieno di anglicismi](https://terryl.in/it/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Text to speech italiano gratis: Kokoro TTS per i giochi](https://terryl.in/it/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS per clonare la voce: la prova in inglese](https://terryl.in/it/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 alla prova: clonare la voce su GPU integrata](https://terryl.in/it/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonare gratis la voce con l'AI, anche su CPU](https://terryl.in/it/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) ⭐ | Qwen3-TTS | [Qwen3-TTS: clonare la voce, GPU Intel ~8 s a frase](https://terryl.in/it/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clonare la voce gratis con l'AI anche su CPU](https://terryl.in/it/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS per clonare la voce: la prova in inglese](https://terryl.in/it/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonare la voce con IndexTTS 2.5: gratis per uso commerciale](https://terryl.in/it/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonare voce con OmniVoice: 646 lingue, TTS non commerciale](https://terryl.in/it/blog/omnivoice-voice-cloning) |

## Licenza

Lo skill è [MIT](../LICENSE). Qwen3-TTS usa Apache-2.0 e consente l'uso commerciale. Vedi i [dettagli della licenza](../references/license.md).

## Altro dall'autore

[Articoli sugli strumenti di IA per lo sviluppo di videogiochi](https://terryl.in/it/blog)
