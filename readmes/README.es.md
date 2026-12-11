# qwen3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Español** · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Un skill no oficial para Claude Code y Codex que ejecuta Qwen3-TTS de Alibaba en local. Clona una voz a partir de una grabación o lee texto con una voz integrada.

## Qué hace

- Clona a partir de un WAV de referencia y su transcripción exacta (Base).
- Lee en 10 idiomas con 9 voces integradas (CustomVoice), incluidos los acentos de Sichuan y Pekín.
- Genera líneas por lotes con `lines.json` y regenera tomas a partir de seeds guardadas.
- Exporta WAV y MP3, con OGG y una vista previa en el navegador opcionales.

## Instalación

**Claude Code**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.claude/skills/qwen3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.agents/skills/qwen3-tts
```

**O pídele a tu agente que lo instale**
```
Install this skill: https://github.com/terrylinooo/qwen3-tts
```

Para un solo proyecto, clónalo en `.claude/skills/qwen3-tts` (Claude Code) o `.agents/skills/qwen3-tts` (Codex) dentro del proyecto. Si el skill no aparece, reinicia el agente.

Requiere Linux x86-64 (o WSL2) o macOS, Python 3.9+, [`uv`](https://docs.astral.sh/uv/) y `ffmpeg` para el posprocesado y MP3/OGG.

## Uso

Empieza con `doctor`. Revisa el plan de instalación antes de aprobar la descarga del entorno y los modelos. Para clonar, aporta una grabación que tengas permiso para usar y su transcripción.

**Claude Code**
```
/qwen3-tts doctor
/qwen3-tts setup
/qwen3-tts voices
/qwen3-tts say "歡迎來到月球基地的酒吧。" with Uncle_Fu
/qwen3-tts say "Welcome to the bar on the lunar base." with Aiden, 3 versions
/qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "Bienvenido de nuevo, capitán."
```

**Codex** (usa `$` o elige el skill con `/skills`)
```
$qwen3-tts doctor
$qwen3-tts setup
$qwen3-tts voices
$qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "Bienvenido de nuevo, capitán."
```

### O simplemente pídelo

```
Lee esta frase con una voz masculina madura en chino: «今天想喝點什麼？»
Clona mi voz a partir de me.wav y di estas cinco líneas en japonés
Dame 3 versiones del saludo del tendero con acento de Sichuan, en ogg para Godot
```

| Subcomando | Qué hace |
|---|---|
| `doctor` | Revisa el sistema, la GPU, las herramientas y los modelos instalados |
| `setup` | Muestra la instalación y la ejecuta con `--yes` |
| `voices` | Lista las voces integradas |
| `say` | Lee con una voz integrada |
| `clone` | Lee con una voz clonada de tu grabación |
| `codex-rule` | Muestra una regla de Codex para acceder a la GPU |

Cuando una toma sale bien, el audio se guarda en `./qwen3-tts-output/<time>-<name>/` con una vista previa `index.html`. Consulta los [ejemplos de CLI y opciones de salida](../references/voices.md#cli-examples).

## Hardware

Usa la gráfica integrada Intel Arc o Core Ultra (`xpu`), NVIDIA (`setup --backend cuda`) o la CPU (`cpu`). En WSL2 y en macOS (Apple Silicon o Intel), usa el backend de CPU. Consulta [requisitos, tiempos y uso de disco](../references/hardware.md) y [acceso a la GPU en Codex](../references/troubleshooting.md#gpu_not_visible).

## Qué no puede hacer

- Hablar cantonés ni hokkien.
- Seguir indicaciones de tono ni diseñar voces.
- Clonar sin la transcripción exacta de la referencia.
- Pronunciar con fiabilidad términos en inglés dentro de frases en chino. Consulta los [resultados de las pruebas](../references/voices.md#pronunciation).

## Artículos relacionados

- Prueba del modelo: [Qwen3-TTS: clonar voz, ~8 s por frase en GPU Intel](https://terryl.in/es/blog/qwen3-tts-intel-gpu)
- Comparativa de voces integradas TTS: [Voces integradas a prueba: 12 modelos de texto a voz gratis](https://terryl.in/es/blog/open-source-tts-builtin-voices)
- Comparativa de clonación de voz: [Clonar voz con IA: puse a prueba 11 modelos de código abierto](https://terryl.in/es/blog/open-source-tts-voice-cloning)

## Repos relacionados

| Repo | Modelo | Artículo de prueba |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonar voz gratis con VoxCPM2: lo probé en Spanglish](https://terryl.in/es/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Generador de voz con IA gratis: Kokoro TTS para juegos](https://terryl.in/es/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: clonar voz con IA en español](https://terryl.in/es/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Probé Fish Audio Drama 3: clonar la voz sin GPU dedicada](https://terryl.in/es/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonar la voz con IA gratis, incluso en CPU](https://terryl.in/es/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) ⭐ | Qwen3-TTS | [Qwen3-TTS: clonar voz, ~8 s por frase en GPU Intel](https://terryl.in/es/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS a prueba: clonar voz gratis en un portátil](https://terryl.in/es/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS permite clonar voz con IA en dos idiomas](https://terryl.in/es/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonar voces con IA: IndexTTS 2.5, gratis para uso comercial](https://terryl.in/es/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonar voz con OmniVoice: 646 idiomas, TTS no comercial](https://terryl.in/es/blog/omnivoice-voice-cloning) |

## Licencia

El skill es [MIT](../LICENSE). Qwen3-TTS usa Apache-2.0 y permite el uso comercial. Consulta los [detalles de la licencia](../references/license.md).

## Más del autor

[Artículos sobre herramientas de IA para desarrollo de juegos](https://terryl.in/es/blog)
