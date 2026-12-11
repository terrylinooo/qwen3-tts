# qwen3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · **Türkçe** · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Alibaba'nın Qwen3-TTS modelini yerelde çalıştıran, resmi olmayan bir Claude Code ve Codex skill'i. Bir kayıttan ses klonlayın ya da metni yerleşik bir sesle okutun.

## Neler yapar

- Referans WAV ve birebir dökümünden ses klonlar (Base).
- 9 yerleşik sesle 10 dilde okur (CustomVoice), Sichuan ve Pekin aksanları dahil.
- `lines.json` ile toplu satır üretir, kayıtlı seed'lerden aynı çekimi yeniden üretir.
- WAV ve MP3 çıktısı verir, isteğe bağlı OGG ve tarayıcı önizlemesi sunar.

## Kurulum

**Claude Code**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.claude/skills/qwen3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.agents/skills/qwen3-tts
```

**Ya da kurulumu ajanınıza bırakın**
```
Install this skill: https://github.com/terrylinooo/qwen3-tts
```

Yalnızca tek bir proje için, proje içindeki `.claude/skills/qwen3-tts` (Claude Code) ya da `.agents/skills/qwen3-tts` (Codex) klasörüne klonlayın. Skill görünmüyorsa ajanı yeniden başlatın.

Linux x86-64 (ya da WSL2) veya macOS, Python 3.9+, [`uv`](https://docs.astral.sh/uv/) ve son işleme ile MP3/OGG için `ffmpeg` gerekir.

## Kullanım

`doctor` ile başlayın. Çalışma ortamı ve model indirmelerini onaylamadan önce kurulum planını inceleyin. Klonlama için kullanma izniniz olan bir kayıt ve dökümünü verin.

**Claude Code**
```
/qwen3-tts doctor
/qwen3-tts setup
/qwen3-tts voices
/qwen3-tts say "歡迎來到月球基地的酒吧。" with Uncle_Fu
/qwen3-tts say "Welcome to the bar on the lunar base." with Aiden, 3 versions
/qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "Welcome back, captain."
```

**Codex** (`$` kullanın ya da skill'i `/skills` ile seçin)
```
$qwen3-tts doctor
$qwen3-tts setup
$qwen3-tts voices
$qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "Welcome back, captain."
```

### Ya da sadece söyleyin

```
Bu repliği olgun bir Çince erkek sesiyle oku: "今天想喝點什麼？"
me.wav'dan sesimi klonla ve bu beş repliği Japonca söyle
Dükkân sahibinin selamlamasından Sichuan aksanıyla 3 versiyon yap, Godot için ogg olarak
```

| Alt komut | Ne yapar |
|---|---|
| `doctor` | Sistemi, GPU'yu, araçları ve kurulu modelleri kontrol eder |
| `setup` | Kurulumu önizler ve `--yes` ile çalıştırır |
| `voices` | Yerleşik sesleri listeler |
| `say` | Yerleşik bir sesle okur |
| `clone` | Kaydınızdan klonlanan sesle okur |
| `codex-rule` | Codex'in GPU erişimi için bir kural yazdırır |

Bir çekim başarılı olduğunda ses, `index.html` önizlemesiyle birlikte `./qwen3-tts-output/<time>-<name>/` altına kaydedilir. [CLI örnekleri ve çıktı seçeneklerine](../references/voices.md#cli-examples) bakın.

## Donanım

Intel Arc ya da Core Ultra tümleşik grafik (`xpu`), NVIDIA (`setup --backend cuda`) ya da CPU (`cpu`) kullanın. WSL2'de ve macOS'te (Apple Silicon ya da Intel) CPU arka ucunu kullanın. [Gereksinimler, süreler ve disk kullanımı](../references/hardware.md) ile [Codex'te GPU erişimi](../references/troubleshooting.md#gpu_not_visible) bölümlerine bakın.

## Yapamadıkları

- Kantonca ya da Hokkien konuşma.
- Ton talimatlarına uyma ya da ses tasarlama.
- Referansın birebir dökümü olmadan klonlama.
- Çince repliklerdeki İngilizce terimleri güvenilir biçimde telaffuz etme. [Test sonuçlarına](../references/voices.md#pronunciation) bakın.

## İlgili yazılar

- Model testi: [Qwen3-TTS ses klonlama: Intel GPU ile cümle başına ~8 sn](https://terryl.in/tr/blog/qwen3-tts-intel-gpu)
- TTS yerleşik ses karşılaştırması: [Ücretsiz metin seslendirme: 12 açık kaynak TTS’de yerleşik ses](https://terryl.in/tr/blog/open-source-tts-builtin-voices)
- Ses klonlama karşılaştırması: [11 açık kaynaklı modelle ses klonlama: Türkçe ve İngilizce testi](https://terryl.in/tr/blog/open-source-tts-voice-cloning)

## İlgili depolar

| Depo | Model | Test yazısı |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Ses klonlama testinde VoxCPM2 plaza dilini okuyabiliyor mu?](https://terryl.in/tr/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Ücretsiz yapay zeka seslendirme: Kokoro TTS ile oyun sesi](https://terryl.in/tr/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS ile ses klonlama ve tek cümleyle ses tasarımı](https://terryl.in/tr/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 ile harici GPU olmadan ses klonlama](https://terryl.in/tr/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: ücretsiz yapay zekâ ile ses klonlama, CPU'da bile](https://terryl.in/tr/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) ⭐ | Qwen3-TTS | [Qwen3-TTS ses klonlama: Intel GPU ile cümle başına ~8 sn](https://terryl.in/tr/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS ile ücretsiz ses klonlama: dizüstü CPU yeterli](https://terryl.in/tr/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS ile ses klonlama: İngilizce test sonuçları](https://terryl.in/tr/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 ile ses klonlama: ticari kullanım da ücretsiz](https://terryl.in/tr/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice ile 600 dilde ses klonlama: ticari olmayan TTS](https://terryl.in/tr/blog/omnivoice-voice-cloning) |

## Lisans

Skill [MIT](../LICENSE) lisanslıdır. Qwen3-TTS, Apache-2.0 kullanır ve ticari kullanıma izin verir. [Lisans ayrıntılarına](../references/license.md) bakın.

## Yazarın diğer içerikleri

[Oyun geliştirme için yapay zekâ araçları yazıları](https://terryl.in/tr/blog)
