# qwen3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · **Русский** · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Неофициальный skill для Claude Code и Codex, который запускает Qwen3-TTS от Alibaba локально. Клонируйте голос по записи или озвучивайте текст встроенным голосом.

## Возможности

- Клонирование по эталонному WAV и его точной расшифровке (Base).
- Озвучка на 10 языках 9 встроенными голосами (CustomVoice), включая сычуаньский и пекинский акценты.
- Пакетная генерация реплик через `lines.json` и повтор дублей по сохранённым seed.
- Экспорт в WAV и MP3, по желанию OGG и предпросмотр в браузере.

## Установка

**Claude Code**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.claude/skills/qwen3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.agents/skills/qwen3-tts
```

**Или попросите агента установить его**
```
Install this skill: https://github.com/terrylinooo/qwen3-tts
```

Только для одного проекта клонируйте в `.claude/skills/qwen3-tts` (Claude Code) или `.agents/skills/qwen3-tts` (Codex) внутри проекта. Если skill не виден, перезапустите агента.

Нужны Linux x86-64 (или WSL2) или macOS, Python 3.9+, [`uv`](https://docs.astral.sh/uv/) и `ffmpeg` для постобработки и MP3/OGG.

## Использование

Начните с `doctor`. Перед тем как разрешить загрузку среды и моделей, просмотрите план установки. Для клонирования нужна запись, которую вы вправе использовать, и её расшифровка.

**Claude Code**
```
/qwen3-tts doctor
/qwen3-tts setup
/qwen3-tts voices
/qwen3-tts say "歡迎來到月球基地的酒吧。" with Uncle_Fu
/qwen3-tts say "Welcome to the bar on the lunar base." with Aiden, 3 versions
/qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "С возвращением, капитан."
```

**Codex** (используйте `$` или выберите skill через `/skills`)
```
$qwen3-tts doctor
$qwen3-tts setup
$qwen3-tts voices
$qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "С возвращением, капитан."
```

### Или просто скажите

```
Прочитай эту реплику зрелым мужским голосом на китайском: "今天想喝點什麼？"
Клонируй мой голос из me.wav и озвучь эти пять реплик на японском
Сделай 3 версии приветствия торговца с сычуаньским акцентом, в ogg для Godot
```

| Подкоманда | Что делает |
|---|---|
| `doctor` | Проверяет систему, GPU, инструменты и установленные модели |
| `setup` | Показывает план установки и выполняет его с `--yes` |
| `voices` | Выводит встроенные голоса |
| `say` | Озвучивает встроенным голосом |
| `clone` | Озвучивает голосом, клонированным из вашей записи |
| `codex-rule` | Выводит правило Codex для доступа к GPU |

При успешной генерации аудио сохраняется в `./qwen3-tts-output/<time>-<name>/` вместе со страницей предпросмотра `index.html`. См. [примеры CLI и параметры вывода](../references/voices.md#cli-examples).

## Оборудование

Подойдёт встроенная графика Intel Arc или Core Ultra (`xpu`), NVIDIA (`setup --backend cuda`) или CPU (`cpu`). В WSL2 и на macOS (Apple Silicon или Intel) используйте CPU-бэкенд. См. [требования, время генерации и место на диске](../references/hardware.md) и [доступ к GPU в Codex](../references/troubleshooting.md#gpu_not_visible).

## Чего не умеет

- Говорить на кантонском или хоккиен.
- Следовать указаниям по интонации и создавать новые голоса.
- Клонировать без точной расшифровки эталонной записи.
- Надёжно произносить английские термины в китайских репликах. См. [результаты тестов](../references/voices.md#pronunciation).

## Статьи по теме

- Тест модели: [Qwen3-TTS: клонирование голоса, Intel GPU ~8 с на фразу](https://terryl.in/ru/blog/qwen3-tts-intel-gpu)
- Сравнение встроенных голосов TTS: [Озвучка текста нейросетью: тест встроенных голосов 12 моделей](https://terryl.in/ru/blog/open-source-tts-builtin-voices)
- Сравнение клонирования голоса: [Клонирование голоса: сравнил 11 моделей TTS с открытым кодом](https://terryl.in/ru/blog/open-source-tts-voice-cloning)

## Связанные репозитории

| Репозиторий | Модель | Статья с тестом |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Клонирование голоса в VoxCPM2. Как звучат англицизмы и китайский](https://terryl.in/ru/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Озвучка текста нейросетью: Kokoro TTS для игр на английском](https://terryl.in/ru/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: клонирование голоса и новый голос по описанию](https://terryl.in/ru/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Клонирование голоса в Fish Audio Drama 3 на встроенной графике](https://terryl.in/ru/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: клонирование голоса нейросетью на CPU](https://terryl.in/ru/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) ⭐ | Qwen3-TTS | [Qwen3-TTS: клонирование голоса, Intel GPU ~8 с на фразу](https://terryl.in/ru/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: клонирование голоса бесплатно на CPU ноутбука](https://terryl.in/ru/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS: клонирование голоса на китайском и английском](https://terryl.in/ru/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Клонирование голоса в IndexTTS-2.5: бесплатно и для коммерции](https://terryl.in/ru/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice: клонирование голоса на 646 языках, некоммерческий TTS](https://terryl.in/ru/blog/omnivoice-voice-cloning) |

## Лицензия

Skill распространяется по [MIT](../LICENSE). Qwen3-TTS использует Apache-2.0 и разрешает коммерческое использование. См. [подробности о лицензии](../references/license.md).

## Ещё от автора

[Статьи об ИИ-инструментах для разработки игр](https://terryl.in/ru/blog)
