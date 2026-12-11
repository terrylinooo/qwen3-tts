# qwen3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · **العربية** · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

skill غير رسمي لـ Claude Code وCodex يشغّل Qwen3-TTS من Alibaba محليًا. استنسخ صوتًا من تسجيل، أو اقرأ نصًا بصوت مدمج.

## ماذا يفعل

- يستنسخ الصوت من ملف WAV مرجعي ونصه المطابق (Base).
- يقرأ بـ 10 لغات بـ 9 أصوات مدمجة (CustomVoice)، منها لهجتا سيتشوان وبكين.
- يولّد الجمل دفعةً واحدة عبر `lines.json` ويعيد توليد النسخ من الـ seeds المحفوظة.
- يصدّر WAV وMP3، مع OGG ومعاينة في المتصفح اختياريًا.

## التثبيت

**Claude Code**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.claude/skills/qwen3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.agents/skills/qwen3-tts
```

**أو اطلب من الوكيل تثبيته**
```
Install this skill: https://github.com/terrylinooo/qwen3-tts
```

لمشروع واحد فقط، انسخه إلى `.claude/skills/qwen3-tts` (Claude Code) أو `.agents/skills/qwen3-tts` (Codex) داخل المشروع. إذا لم يظهر الـ skill، أعد تشغيل الوكيل.

يتطلب Linux x86-64 (أو WSL2) أو macOS وPython 3.9+ و[`uv`](https://docs.astral.sh/uv/) و`ffmpeg` للمعالجة اللاحقة وMP3/OGG.

## الاستخدام

ابدأ بـ `doctor`. راجع خطة الإعداد قبل الموافقة على تنزيل بيئة التشغيل والنماذج. للاستنساخ، قدّم تسجيلًا لديك إذن باستخدامه مع نصه.

**Claude Code**
```
/qwen3-tts doctor
/qwen3-tts setup
/qwen3-tts voices
/qwen3-tts say "歡迎來到月球基地的酒吧。" with Uncle_Fu
/qwen3-tts say "Welcome to the bar on the lunar base." with Aiden, 3 versions
/qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "Welcome back, captain."
```

**Codex** (استخدم `$` أو اختر الـ skill عبر `/skills`)
```
$qwen3-tts doctor
$qwen3-tts setup
$qwen3-tts voices
$qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "Welcome back, captain."
```

### أو قلها ببساطة

```
اقرأ هذه الجملة بصوت رجل ناضج بالصينية: "今天想喝點什麼？"
استنسخ صوتي من me.wav وقل هذه الجمل الخمس باليابانية
أعطني 3 نسخ من تحية صاحب المتجر بلهجة سيتشوان، بصيغة ogg لـ Godot
```

| الأمر الفرعي | ماذا يفعل |
|---|---|
| `doctor` | يفحص النظام ووحدة GPU والأدوات والنماذج المثبتة |
| `setup` | يعرض التثبيت ويشغّله مع `--yes` |
| `voices` | يسرد الأصوات المدمجة |
| `say` | يقرأ بصوت مدمج |
| `clone` | يقرأ بصوت مستنسخ من تسجيلك |
| `codex-rule` | يطبع قاعدة Codex للوصول إلى GPU |

عند نجاح التوليد، يُحفظ الصوت في `./qwen3-tts-output/<time>-<name>/` مع صفحة معاينة `index.html`. راجع [أمثلة CLI وخيارات المخرجات](../references/voices.md#cli-examples).

## العتاد

استخدم رسوميات Intel Arc أو Core Ultra المدمجة (`xpu`) أو NVIDIA (`setup --backend cuda`) أو CPU (`cpu`). في WSL2 وعلى macOS (Apple Silicon أو Intel) استخدم واجهة CPU الخلفية. راجع [المتطلبات والأزمنة واستخدام القرص](../references/hardware.md) و[الوصول إلى GPU في Codex](../references/troubleshooting.md#gpu_not_visible).

## ما لا يستطيع فعله

- التحدث بالكانتونية أو الهوكين.
- اتباع تعليمات النبرة أو تصميم الأصوات.
- الاستنساخ دون النص المطابق للتسجيل المرجعي.
- نطق المصطلحات الإنجليزية داخل الجمل الصينية بشكل موثوق. راجع [نتائج الاختبار](../references/voices.md#pronunciation).

## مقالات ذات صلة

- تجربة النموذج: [Qwen3-TTS: استنساخ الصوت، Intel GPU نحو 8 ثوانٍ للجملة](https://terryl.in/ar/blog/qwen3-tts-intel-gpu)
- مقارنة الأصوات المدمجة في TTS: [أصوات جاهزة: مقارنة 12 نموذجًا مفتوح المصدر لتحويل النص إلى كلام](https://terryl.in/ar/blog/open-source-tts-builtin-voices)
- مقارنة استنساخ الصوت: [استنساخ الصوت مجانًا: جرّبت 11 نموذجًا مفتوح المصدر](https://terryl.in/ar/blog/open-source-tts-voice-cloning)

## مستودعات ذات صلة

| المستودع | النموذج | مقال التجربة |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [استنساخ الصوت مجانًا مع VoxCPM2 حين أمزج العربية بالإنجليزية](https://terryl.in/ar/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [تحويل النص إلى صوت مجانًا: Kokoro TTS لدبلجة الألعاب بالإنجليزية](https://terryl.in/ar/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: استنساخ الصوت مجانًا لأغراض تجارية](https://terryl.in/ar/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [تجربة Fish Audio Drama 3: استنساخ الصوت بلا بطاقة مستقلة](https://terryl.in/ar/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: استنساخ الصوت بالذكاء الاصطناعي مجانًا على المعالج](https://terryl.in/ar/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) ⭐ | Qwen3-TTS | [Qwen3-TTS: استنساخ الصوت، Intel GPU نحو 8 ثوانٍ للجملة](https://terryl.in/ar/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [استنساخ الصوت مجانًا مع Chatterbox TTS على معالج حاسوب محمول](https://terryl.in/ar/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS لاستنساخ الصوت: اختبار النطق بالصينية والإنجليزية](https://terryl.in/ar/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 لاستنساخ الصوت: مجاني حتى للاستخدام التجاري](https://terryl.in/ar/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice لاستنساخ الصوت بـ600 لغة: TTS غير تجاري](https://terryl.in/ar/blog/omnivoice-voice-cloning) |

## الترخيص

الـ Skill مرخّص بـ [MIT](../LICENSE). يستخدم Qwen3-TTS ترخيص Apache-2.0 ويسمح بالاستخدام التجاري. راجع [تفاصيل الترخيص](../references/license.md).

## المزيد من الكاتب

[مقالات عن أدوات الذكاء الاصطناعي لتطوير الألعاب](https://terryl.in/ar/blog)
