# qwen3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · **Deutsch** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Ein inoffizieller Skill für Claude Code und Codex, der Alibabas Qwen3-TTS lokal ausführt. Klone eine Stimme aus einer Aufnahme oder lies Text mit einer eingebauten Stimme vor.

## Funktionen

- Klont aus einer Referenz-WAV und ihrem exakten Transkript (Base).
- Liest in 10 Sprachen mit 9 eingebauten Stimmen (CustomVoice), darunter Sichuan- und Peking-Akzent.
- Erzeugt Zeilen im Stapel mit `lines.json` und generiert Takes aus gespeicherten Seeds neu.
- Exportiert WAV und MP3, optional OGG und eine Vorschau im Browser.

## Installation

**Claude Code**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.claude/skills/qwen3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.agents/skills/qwen3-tts
```

**Oder lass deinen Agenten die Installation übernehmen**
```
Install this skill: https://github.com/terrylinooo/qwen3-tts
```

Nur für ein Projekt: in `.claude/skills/qwen3-tts` (Claude Code) oder `.agents/skills/qwen3-tts` (Codex) innerhalb des Projekts klonen. Fehlt der Skill, den Agenten neu starten.

Benötigt Linux x86-64 (oder WSL2) oder macOS, Python 3.9+, [`uv`](https://docs.astral.sh/uv/) und `ffmpeg` für Nachbearbeitung und MP3/OGG.

## Verwendung

Beginne mit `doctor`. Prüfe den Setup-Plan, bevor du den Download von Laufzeitumgebung und Modellen freigibst. Zum Klonen brauchst du eine Aufnahme, die du verwenden darfst, und ihr Transkript.

**Claude Code**
```
/qwen3-tts doctor
/qwen3-tts setup
/qwen3-tts voices
/qwen3-tts say "歡迎來到月球基地的酒吧。" with Uncle_Fu
/qwen3-tts say "Welcome to the bar on the lunar base." with Aiden, 3 versions
/qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "Willkommen zurück, Kapitän."
```

**Codex** (mit `$` oder den Skill über `/skills` auswählen)
```
$qwen3-tts doctor
$qwen3-tts setup
$qwen3-tts voices
$qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "Willkommen zurück, Kapitän."
```

### Oder einfach sagen

```
Lies diese Zeile mit einer reifen chinesischen Männerstimme: "今天想喝點什麼？"
Klone meine Stimme aus me.wav und sprich diese fünf Zeilen auf Japanisch
Gib mir 3 Versionen der Begrüßung des Händlers mit Sichuan-Akzent, als ogg für Godot
```

| Unterbefehl | Funktion |
|---|---|
| `doctor` | Prüft System, GPU, Tools und installierte Modelle |
| `setup` | Zeigt die Installation an und führt sie mit `--yes` aus |
| `voices` | Listet die eingebauten Stimmen auf |
| `say` | Liest mit einer eingebauten Stimme |
| `clone` | Liest mit einer aus deiner Aufnahme geklonten Stimme |
| `codex-rule` | Gibt eine Codex-Regel für den GPU-Zugriff aus |

Gelingt ein Take, landet das Audio in `./qwen3-tts-output/<time>-<name>/` mit einer `index.html`-Vorschau. Siehe [CLI-Beispiele und Ausgabeoptionen](../references/voices.md#cli-examples).

## Hardware

Läuft auf Intel Arc oder integrierter Core-Ultra-Grafik (`xpu`), NVIDIA (`setup --backend cuda`) oder der CPU (`cpu`). Unter WSL2 und auf macOS (Apple Silicon oder Intel) das CPU-Backend nutzen. Siehe [Anforderungen, Laufzeiten und Speicherbedarf](../references/hardware.md) und [GPU-Zugriff in Codex](../references/troubleshooting.md#gpu_not_visible).

## Was es nicht kann

- Kantonesisch oder Hokkien sprechen.
- Tonanweisungen umsetzen oder Stimmen entwerfen.
- Ohne exaktes Transkript der Referenz klonen.
- Englische Begriffe in chinesischen Zeilen zuverlässig aussprechen. Siehe die [Testergebnisse](../references/voices.md#pronunciation).

## Verwandte Artikel

- Praxistest: [Qwen3-TTS: Stimme klonen, Intel-GPU ca. 8 s pro Satz](https://terryl.in/de/blog/qwen3-tts-intel-gpu)
- Vergleich der integrierten TTS-Stimmen: [Gratis-TTS im Test: integrierte Stimmen bei 12 Modellen](https://terryl.in/de/blog/open-source-tts-builtin-voices)
- Vergleich des Voice Cloning: [Stimme klonen mit KI: 11 Open-Source-Modelle im Test](https://terryl.in/de/blog/open-source-tts-voice-cloning)

## Verwandte Repos

| Repo | Modell | Testartikel |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Stimme klonen mit VoxCPM2 im Denglisch-Praxistest](https://terryl.in/de/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [KI-Stimme kostenlos für Spiele: Kokoro TTS auf der CPU](https://terryl.in/de/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS kann eine Stimme klonen und neue Stimmen entwerfen](https://terryl.in/de/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Stimme klonen mit Fish Audio Drama 3 ohne dedizierte GPU](https://terryl.in/de/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: Stimme klonen mit KI, kostenlos und auf der CPU](https://terryl.in/de/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) ⭐ | Qwen3-TTS | [Qwen3-TTS: Stimme klonen, Intel-GPU ca. 8 s pro Satz](https://terryl.in/de/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS im Test: Stimme kostenlos klonen auf der CPU](https://terryl.in/de/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS kann per KI eine Stimme klonen](https://terryl.in/de/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Stimme klonen mit IndexTTS-2.5: auch kommerziell kostenlos](https://terryl.in/de/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice im Test: Stimme klonen mit nichtkommerziellem TTS](https://terryl.in/de/blog/omnivoice-voice-cloning) |

## Lizenz

Der Skill steht unter [MIT](../LICENSE). Qwen3-TTS steht unter Apache-2.0 und erlaubt kommerzielle Nutzung. Siehe [Lizenzdetails](../references/license.md).

## Mehr vom Autor

[Artikel über KI-Tools für die Spieleentwicklung](https://terryl.in/de/blog)
