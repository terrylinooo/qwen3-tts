# qwen3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · **Tiếng Việt** · [Bahasa Indonesia](README.id.md)

Skill không chính thức cho Claude Code và Codex, chạy Qwen3-TTS của Alibaba ngay trên máy. Nhân bản giọng từ bản ghi âm hoặc đọc văn bản bằng giọng có sẵn.

## Tính năng

- Nhân bản từ tệp WAV tham chiếu và bản ghi lời chính xác của nó (Base).
- Đọc 10 ngôn ngữ với 9 giọng có sẵn (CustomVoice), gồm cả giọng Tứ Xuyên và giọng Bắc Kinh.
- Tạo hàng loạt câu thoại bằng `lines.json` và tạo lại bản cũ từ seed đã lưu.
- Xuất WAV và MP3, tùy chọn thêm OGG và trang nghe thử trên trình duyệt.

## Cài đặt

**Claude Code**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.claude/skills/qwen3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.agents/skills/qwen3-tts
```

**Hoặc nhờ agent cài giúp**
```
Install this skill: https://github.com/terrylinooo/qwen3-tts
```

Chỉ dùng cho một dự án thì clone vào `.claude/skills/qwen3-tts` (Claude Code) hoặc `.agents/skills/qwen3-tts` (Codex) bên trong dự án. Nếu không thấy skill, hãy khởi động lại agent.

Cần Linux x86-64 (hoặc WSL2) hoặc macOS, Python 3.9+, [`uv`](https://docs.astral.sh/uv/) và `ffmpeg` để hậu kỳ và xuất MP3/OGG.

## Cách dùng

Bắt đầu bằng `doctor`. Xem kỹ kế hoạch cài đặt trước khi đồng ý tải môi trường chạy và mô hình. Khi nhân bản, hãy dùng bản ghi âm bạn được phép sử dụng cùng bản ghi lời của nó.

**Claude Code**
```
/qwen3-tts doctor
/qwen3-tts setup
/qwen3-tts voices
/qwen3-tts say "歡迎來到月球基地的酒吧。" with Uncle_Fu
/qwen3-tts say "Welcome to the bar on the lunar base." with Aiden, 3 versions
/qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "Welcome back, captain."
```

**Codex** (dùng `$` hoặc chọn skill bằng `/skills`)
```
$qwen3-tts doctor
$qwen3-tts setup
$qwen3-tts voices
$qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "Welcome back, captain."
```

### Hoặc cứ nói thẳng

```
Đọc câu này bằng giọng nam tiếng Trung trưởng thành: "今天想喝點什麼？"
Nhân bản giọng tôi từ me.wav và đọc năm câu thoại này bằng tiếng Nhật
Cho tôi 3 phiên bản lời chào của chủ cửa hàng bằng giọng Tứ Xuyên, xuất ogg cho Godot
```

| Lệnh con | Chức năng |
|---|---|
| `doctor` | Kiểm tra hệ thống, GPU, công cụ và các mô hình đã cài |
| `setup` | Xem trước nội dung cài đặt và chạy với `--yes` |
| `voices` | Liệt kê các giọng có sẵn |
| `say` | Đọc bằng giọng có sẵn |
| `clone` | Đọc bằng giọng nhân bản từ bản ghi âm của bạn |
| `codex-rule` | In ra quy tắc Codex để truy cập GPU |

Khi tạo thành công, âm thanh được lưu trong `./qwen3-tts-output/<time>-<name>/` kèm trang nghe thử `index.html`. Xem [ví dụ CLI và tùy chọn đầu ra](../references/voices.md#cli-examples).

## Phần cứng

Dùng đồ họa tích hợp Intel Arc hoặc Core Ultra (`xpu`), NVIDIA (`setup --backend cuda`) hoặc CPU (`cpu`). Trên WSL2 và macOS (Apple Silicon hoặc Intel), hãy dùng backend CPU. Xem [yêu cầu, thời gian chạy và dung lượng ổ đĩa](../references/hardware.md) và [truy cập GPU trong Codex](../references/troubleshooting.md#gpu_not_visible).

## Những gì không làm được

- Nói tiếng Quảng Đông hoặc tiếng Mân Nam.
- Làm theo chỉ dẫn ngữ điệu hoặc thiết kế giọng mới.
- Nhân bản khi không có bản ghi lời chính xác của âm thanh tham chiếu.
- Phát âm ổn định thuật ngữ tiếng Anh trong câu tiếng Trung. Xem [kết quả thử nghiệm](../references/voices.md#pronunciation).

## Bài viết liên quan

- Thử nghiệm mô hình: [Qwen3-TTS: nhân bản giọng nói, GPU Intel ~8 giây/câu](https://terryl.in/vi/blog/qwen3-tts-intel-gpu)
- So sánh giọng có sẵn của TTS: [12 mô hình TTS mã nguồn mở: so sánh giọng đọc có sẵn](https://terryl.in/vi/blog/open-source-tts-builtin-voices)
- So sánh nhân bản giọng nói: [Thử nhân bản giọng nói bằng AI với 11 mô hình TTS mã nguồn mở](https://terryl.in/vi/blog/open-source-tts-voice-cloning)

## Repo liên quan

| Repo | Mô hình | Bài thử nghiệm |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Thử VoxCPM2 nhân bản giọng nói miễn phí với câu chêm tiếng Anh](https://terryl.in/vi/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [AI lồng tiếng Anh miễn phí: Kokoro TTS cho nhân vật game](https://terryl.in/vi/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: thử nhân bản giọng nói trên laptop](https://terryl.in/vi/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3: nhân bản giọng nói, không cần card rời](https://terryl.in/vi/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: nhân bản giọng nói AI miễn phí, chạy trên CPU](https://terryl.in/vi/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) ⭐ | Qwen3-TTS | [Qwen3-TTS: nhân bản giọng nói, GPU Intel ~8 giây/câu](https://terryl.in/vi/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clone giọng nói AI miễn phí bằng CPU laptop](https://terryl.in/vi/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS: thử nhân bản giọng nói trên laptop](https://terryl.in/vi/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Thử IndexTTS-2.5: nhân bản giọng nói, dùng thương mại miễn phí](https://terryl.in/vi/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice: nhân bản giọng nói 646 ngôn ngữ, TTS phi thương mại](https://terryl.in/vi/blog/omnivoice-voice-cloning) |

## Giấy phép

Skill dùng giấy phép [MIT](../LICENSE). Qwen3-TTS dùng Apache-2.0 và cho phép dùng thương mại. Xem [chi tiết giấy phép](../references/license.md).

## Thêm từ tác giả

[Bài viết về công cụ AI cho phát triển game](https://terryl.in/vi/blog)
