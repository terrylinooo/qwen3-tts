# qwen3-tts

[English](../README.md) · **繁體中文** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

非官方的 Claude Code 與 Codex skill，在本機執行阿里巴巴的 Qwen3-TTS。可以從錄音複製聲音，也可以用內建聲音朗讀文字。

## 功能

- 用參考 WAV 與逐字稿複製聲音（Base）。
- 用 9 種內建聲音朗讀 10 種語言（CustomVoice），包含四川腔與北京腔。
- 用 `lines.json` 批次產生台詞，並依儲存的 seed 重新產生同一版本。
- 匯出 WAV 與 MP3，可另外輸出 OGG，並附瀏覽器試聽頁。

## 安裝

**Claude Code**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.claude/skills/qwen3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.agents/skills/qwen3-tts
```

**或請 agent 幫你安裝**
```
Install this skill: https://github.com/terrylinooo/qwen3-tts
```

只給單一專案用的話，clone 到專案裡的 `.claude/skills/qwen3-tts`（Claude Code）或 `.agents/skills/qwen3-tts`（Codex）。看不到 skill 時，重新啟動 agent。

需要 Linux x86-64（或 WSL2）或 macOS、Python 3.9+、[`uv`](https://docs.astral.sh/uv/)，後製與輸出 MP3/OGG 需要 `ffmpeg`。

## 使用

先執行 `doctor`。同意下載執行環境與模型之前，先看過安裝計畫。複製聲音時，請提供你有權使用的錄音與它的逐字稿。

**Claude Code**
```
/qwen3-tts doctor
/qwen3-tts setup
/qwen3-tts voices
/qwen3-tts say "歡迎來到月球基地的酒吧。" with Uncle_Fu
/qwen3-tts say "Welcome to the bar on the lunar base." with Aiden, 3 versions
/qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "歡迎回來，艦長。"
```

**Codex**（用 `$`，或用 `/skills` 選擇 skill）
```
$qwen3-tts doctor
$qwen3-tts setup
$qwen3-tts voices
$qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "歡迎回來，艦長。"
```

### 或直接用說的

```
用成熟的中文男聲念這句：「今天想喝點什麼？」
用 me.wav 複製我的聲音，用日語念這五句台詞
商店老闆的招呼語用四川腔給我 3 個版本，輸出成 Godot 用的 ogg
```

| 子指令 | 功能 |
|---|---|
| `doctor` | 檢查系統、GPU、工具與已安裝的模型 |
| `setup` | 預覽安裝內容，加 `--yes` 執行安裝 |
| `voices` | 列出內建聲音 |
| `say` | 用內建聲音朗讀 |
| `clone` | 用從你的錄音複製的聲音朗讀 |
| `codex-rule` | 輸出讓 Codex 存取 GPU 的規則 |

產生成功時，音訊會存在 `./qwen3-tts-output/<time>-<name>/`，並附 `index.html` 試聽頁。請見 [CLI 範例與輸出選項](../references/voices.md#cli-examples)。

## 硬體

可用 Intel Arc 或 Core Ultra 內顯（`xpu`）、NVIDIA（`setup --backend cuda`）或 CPU（`cpu`）。WSL2 和 macOS（Apple Silicon 或 Intel）請用 CPU 後端。請見[需求、耗時與磁碟用量](../references/hardware.md)與[在 Codex 裡存取 GPU](../references/troubleshooting.md#gpu_not_visible)。

## 做不到的事

- 說粵語或台語。
- 依語氣指示表演，或設計新聲音。
- 沒有參考錄音的準確逐字稿就複製聲音。
- 穩定念出中文句子裡的英文詞。請見[測試結果](../references/voices.md#pronunciation)。

## 相關文章

- 模型實測：[Qwen3-TTS 教學：免費 AI 聲音克隆，Intel 內顯 8 秒一句](https://terryl.in/zh-tw/blog/qwen3-tts-intel-gpu)
- TTS 內建聲音比較：[免費文字轉語音推薦：12 款開源 TTS 內建聲音比較](https://terryl.in/zh-tw/blog/open-source-tts-builtin-voices)
- 聲音克隆比較：[AI 聲音克隆比較：11 款免費開源 TTS 模型實測](https://terryl.in/zh-tw/blog/open-source-tts-voice-cloning)

## 相關 repo

| Repo | 模型 | 實測文章 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 實測：3 GB 的免費 AI 聲音克隆，晶晶體也念得好](https://terryl.in/zh-tw/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [免費 AI 配音可商用：Kokoro TTS 幫遊戲角色配音](https://terryl.in/zh-tw/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS 實測：免費可商用的 AI 聲音克隆，一句話設計聲音](https://terryl.in/zh-tw/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 實測：中文晶晶體最佳表現，沒有獨立顯卡也能跑](https://terryl.in/zh-tw/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 教學：免費開源 AI 聲音克隆，CPU 也能跑](https://terryl.in/zh-tw/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) ⭐ | Qwen3-TTS | [Qwen3-TTS 教學：免費 AI 聲音克隆，Intel 內顯 8 秒一句](https://terryl.in/zh-tw/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 實測：免費 AI 聲音克隆，筆電 CPU 也能跑](https://terryl.in/zh-tw/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS 實測：智譜開源的中英文 AI 聲音克隆，可商用](https://terryl.in/zh-tw/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 實測：B 站開源 AI 聲音克隆，免費可商用](https://terryl.in/zh-tw/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 實測：600 種語言的 AI 聲音克隆，非商用 TTS](https://terryl.in/zh-tw/blog/omnivoice-voice-cloning) |

## 授權

Skill 採用 [MIT](../LICENSE)。Qwen3-TTS 採用 Apache-2.0，可商用。請見[授權說明](../references/license.md)。

## 作者的其他內容

[遊戲開發用的 AI 工具文章](https://terryl.in/zh-tw/blog)
