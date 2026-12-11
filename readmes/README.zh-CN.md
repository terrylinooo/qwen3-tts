# qwen3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · **简体中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

非官方的 Claude Code 和 Codex skill，在本地运行阿里巴巴的 Qwen3-TTS。可以从录音克隆声音，也可以用内置音色朗读文本。

## 功能

- 用参考 WAV 和逐字稿克隆声音（Base）。
- 用 9 种内置音色朗读 10 种语言（CustomVoice），包括四川话和北京话口音。
- 用 `lines.json` 批量生成台词，并根据保存的 seed 重新生成同一版本。
- 导出 WAV 和 MP3，可选 OGG，并附带浏览器试听页。

## 安装

**Claude Code**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.claude/skills/qwen3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.agents/skills/qwen3-tts
```

**或者让 agent 帮你安装**
```
Install this skill: https://github.com/terrylinooo/qwen3-tts
```

只给单个项目用的话，clone 到项目里的 `.claude/skills/qwen3-tts`（Claude Code）或 `.agents/skills/qwen3-tts`（Codex）。看不到 skill 时，重启 agent。

需要 Linux x86-64（或 WSL2）或 macOS、Python 3.9+、[`uv`](https://docs.astral.sh/uv/)，后期处理和导出 MP3/OGG 需要 `ffmpeg`。

## 使用

先运行 `doctor`。同意下载运行环境和模型之前，先看一遍安装计划。克隆声音时，请提供你有权使用的录音及其逐字稿。

**Claude Code**
```
/qwen3-tts doctor
/qwen3-tts setup
/qwen3-tts voices
/qwen3-tts say "欢迎来到月球基地的酒吧。" with Uncle_Fu
/qwen3-tts say "Welcome to the bar on the lunar base." with Aiden, 3 versions
/qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "欢迎回来，舰长。"
```

**Codex**（用 `$`，或用 `/skills` 选择 skill）
```
$qwen3-tts doctor
$qwen3-tts setup
$qwen3-tts voices
$qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "欢迎回来，舰长。"
```

### 或者直接说

```
用成熟的中文男声读这句：“今天想喝点什么？”
用 me.wav 克隆我的声音，用日语读这五句台词
店主的招呼语用四川话口音给我 3 个版本，导出成 Godot 用的 ogg
```

| 子命令 | 功能 |
|---|---|
| `doctor` | 检查系统、GPU、工具和已安装的模型 |
| `setup` | 预览安装内容，加 `--yes` 执行安装 |
| `voices` | 列出内置音色 |
| `say` | 用内置音色朗读 |
| `clone` | 用从你的录音克隆的声音朗读 |
| `codex-rule` | 输出让 Codex 访问 GPU 的规则 |

生成成功时，音频保存在 `./qwen3-tts-output/<time>-<name>/`，并附带 `index.html` 试听页。参见 [CLI 示例和输出选项](../references/voices.md#cli-examples)。

## 硬件

可用 Intel Arc 或 Core Ultra 核显（`xpu`）、NVIDIA（`setup --backend cuda`）或 CPU（`cpu`）。WSL2 和 macOS（Apple Silicon 或 Intel）请用 CPU 后端。参见[需求、耗时和磁盘占用](../references/hardware.md)以及[在 Codex 中访问 GPU](../references/troubleshooting.md#gpu_not_visible)。

## 做不到的事

- 说粤语或闽南语。
- 按语气指示表演，或设计新音色。
- 没有参考录音的准确逐字稿就克隆声音。
- 稳定读出中文句子里的英文词。参见[测试结果](../references/voices.md#pronunciation)。

## 相关文章

- 模型实测：[Qwen3-TTS 教程：免费 AI 声音克隆，Intel 核显一句约 8 秒](https://terryl.in/zh-cn/blog/qwen3-tts-intel-gpu)
- TTS 内置声音比较：[免费文字转语音：12 款开源 TTS 内置音色对比](https://terryl.in/zh-cn/blog/open-source-tts-builtin-voices)
- 声音克隆比较：[AI 声音克隆实测：11 款开源 TTS 的声音相似度和错字率](https://terryl.in/zh-cn/blog/open-source-tts-voice-cloning)

## 相关 repo

| Repo | 模型 | 实测文章 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 实测：3 GB 的免费 AI 声音克隆，中英夹杂也念得好](https://terryl.in/zh-cn/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [免费 AI 配音，可商用：Kokoro TTS 为游戏角色配音](https://terryl.in/zh-cn/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS 实测：免费可商用的 AI声音克隆](https://terryl.in/zh-cn/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 实测：中英夹杂声音克隆，没有独显也能跑](https://terryl.in/zh-cn/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 教程：免费开源 AI 声音克隆，CPU 也能跑](https://terryl.in/zh-cn/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) ⭐ | Qwen3-TTS | [Qwen3-TTS 教程：免费 AI 声音克隆，Intel 核显一句约 8 秒](https://terryl.in/zh-cn/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 实测：免费 AI 声音克隆，笔记本 CPU 也能跑](https://terryl.in/zh-cn/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS 实测：智谱开源 AI声音克隆，免费可商用](https://terryl.in/zh-cn/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 实测：B 站开源 AI 声音克隆，免费可商用](https://terryl.in/zh-cn/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 实测：支持 646 种语言的声音克隆，非商用 TTS](https://terryl.in/zh-cn/blog/omnivoice-voice-cloning) |

## 许可证

Skill 采用 [MIT](../LICENSE)。Qwen3-TTS 采用 Apache-2.0，可商用。参见[许可证说明](../references/license.md)。

## 作者的更多内容

[游戏开发用的 AI 工具文章](https://terryl.in/zh-cn/blog)
