# qwen3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · **日本語** · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Alibaba の Qwen3-TTS をローカルで動かす、非公式の Claude Code / Codex 用 skill です。録音から声をクローンしたり、内蔵ボイスでテキストを読み上げたりできます。

## できること

- 参照 WAV と正確な書き起こしから声をクローン（Base）。
- 9 種類の内蔵ボイスで 10 言語を読み上げ（CustomVoice）。四川なまりと北京なまりにも対応。
- `lines.json` でセリフをまとめて生成し、保存した seed から同じテイクを再生成。
- WAV と MP3 を出力。OGG とブラウザ試聴ページもオプションで作成。

## インストール

**Claude Code**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.claude/skills/qwen3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.agents/skills/qwen3-tts
```

**エージェントにインストールを頼む**
```
Install this skill: https://github.com/terrylinooo/qwen3-tts
```

特定のプロジェクトだけで使う場合は、プロジェクト内の `.claude/skills/qwen3-tts`（Claude Code）または `.agents/skills/qwen3-tts`（Codex）に clone します。skill が表示されないときはエージェントを再起動してください。

Linux x86-64（または WSL2）か macOS、Python 3.9 以上、[`uv`](https://docs.astral.sh/uv/)、後処理と MP3/OGG 出力用の `ffmpeg` が必要です。

## 使い方

まず `doctor` を実行します。ランタイムとモデルのダウンロードを承認する前に、セットアップ計画を確認してください。クローンには、使用許可のある録音とその書き起こしを用意します。

**Claude Code**
```
/qwen3-tts doctor
/qwen3-tts setup
/qwen3-tts voices
/qwen3-tts say "歡迎來到月球基地的酒吧。" with Uncle_Fu
/qwen3-tts say "Welcome to the bar on the lunar base." with Aiden, 3 versions
/qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "おかえりなさい、艦長。"
```

**Codex**（`$` を使うか、`/skills` で skill を選択）
```
$qwen3-tts doctor
$qwen3-tts setup
$qwen3-tts voices
$qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "おかえりなさい、艦長。"
```

### 話しかけるだけでも OK

```
落ち着いた大人の中国語男性ボイスでこのセリフを読んで：「今天想喝點什麼？」
me.wav から私の声をクローンして、このセリフ 5 本を日本語で読んで
店主のあいさつを四川なまりで 3 パターン、Godot 用に ogg で出して
```

| サブコマンド | 内容 |
|---|---|
| `doctor` | システム、GPU、ツール、インストール済みモデルを確認 |
| `setup` | インストール内容をプレビューし、`--yes` で実行 |
| `voices` | 内蔵ボイスを一覧表示 |
| `say` | 内蔵ボイスで読み上げ |
| `clone` | 録音からクローンした声で読み上げ |
| `codex-rule` | Codex から GPU を使うためのルールを出力 |

生成に成功すると、音声は `./qwen3-tts-output/<time>-<name>/` に `index.html` の試聴ページと一緒に保存されます。[CLI の例と出力オプション](../references/voices.md#cli-examples)を参照してください。

## ハードウェア

Intel Arc または Core Ultra の内蔵 GPU（`xpu`）、NVIDIA（`setup --backend cuda`）、CPU（`cpu`）で動きます。WSL2 と macOS（Apple Silicon・Intel）では CPU バックエンドを使ってください。[必要環境、処理時間、ディスク使用量](../references/hardware.md)と [Codex での GPU アクセス](../references/troubleshooting.md#gpu_not_visible)を参照してください。

## できないこと

- 広東語や閩南語の発話。
- トーンの指示に従うこと、声のデザイン。
- 参照音声の正確な書き起こしなしでのクローン。
- 中国語のセリフに含まれる英単語の安定した発音。[テスト結果](../references/voices.md#pronunciation)を参照してください。

## 関連記事

- モデル実測：[Qwen3-TTSの使い方：ボイスクローン、Intel GPUで1文約8秒](https://terryl.in/ja/blog/qwen3-tts-intel-gpu)
- TTS 内蔵音声の比較：[無料でAI読み上げ：オープンソースTTS 12種の内蔵音声比較](https://terryl.in/ja/blog/open-source-tts-builtin-voices)
- 音声クローンの比較：[ボイスクローン比較：無料で使えるオープンソースTTS 11種を検証](https://terryl.in/ja/blog/open-source-tts-voice-cloning)

## 関連リポジトリ

| リポジトリ | モデル | 実測記事 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 のボイスクローンを試す：IT の横文字交じりのセリフ](https://terryl.in/ja/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [AI 読み上げを無料で商用利用：Kokoro TTS でゲームのボイス](https://terryl.in/ja/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTSのボイスクローンを日本語で試す](https://terryl.in/ja/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 レビュー：専用 GPU なしで音声クローン](https://terryl.in/ja/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3の使い方：無料AIボイスクローン、CPUだけでも動く](https://terryl.in/ja/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) ⭐ | Qwen3-TTS | [Qwen3-TTSの使い方：ボイスクローン、Intel GPUで1文約8秒](https://terryl.in/ja/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 実測：無料ボイスクローンがノート PC の CPU で動く](https://terryl.in/ja/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTSのボイスクローンを試す：中国語と英語のみ](https://terryl.in/ja/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS 2.5でボイスクローンを実測：無料で商用利用可](https://terryl.in/ja/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice ボイスクローン実測：646 言語対応の非商用 TTS](https://terryl.in/ja/blog/omnivoice-voice-cloning) |

## ライセンス

Skill は [MIT](../LICENSE) です。Qwen3-TTS は Apache-2.0 で、商用利用できます。[ライセンスの詳細](../references/license.md)を参照してください。

## 作者のほかの記事

[ゲーム開発向け AI ツールの記事](https://terryl.in/ja/blog)
