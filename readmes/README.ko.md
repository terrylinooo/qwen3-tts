# qwen3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · **한국어** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Alibaba의 Qwen3-TTS를 로컬에서 실행하는 비공식 Claude Code·Codex skill입니다. 녹음에서 목소리를 복제하거나 내장 음성으로 텍스트를 읽을 수 있습니다.

## 기능

- 참조 WAV와 정확한 대본으로 목소리 복제(Base).
- 9개 내장 음성으로 10개 언어 낭독(CustomVoice), 쓰촨 억양과 베이징 억양 포함.
- `lines.json`으로 대사 일괄 생성, 저장된 seed로 같은 테이크 재생성.
- WAV와 MP3 출력, 선택적으로 OGG와 브라우저 미리듣기 페이지 제공.

## 설치

**Claude Code**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.claude/skills/qwen3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.agents/skills/qwen3-tts
```

**에이전트에게 설치 맡기기**
```
Install this skill: https://github.com/terrylinooo/qwen3-tts
```

한 프로젝트에서만 쓰려면 프로젝트 안의 `.claude/skills/qwen3-tts`(Claude Code) 또는 `.agents/skills/qwen3-tts`(Codex)에 clone하세요. skill이 보이지 않으면 에이전트를 다시 시작하세요.

Linux x86-64(또는 WSL2) 또는 macOS, Python 3.9 이상, [`uv`](https://docs.astral.sh/uv/), 후처리와 MP3/OGG 출력용 `ffmpeg`가 필요합니다.

## 사용법

먼저 `doctor`를 실행하세요. 런타임과 모델 다운로드를 승인하기 전에 설치 계획을 확인하세요. 복제할 때는 사용 권한이 있는 녹음과 그 대본을 준비하세요.

**Claude Code**
```
/qwen3-tts doctor
/qwen3-tts setup
/qwen3-tts voices
/qwen3-tts say "歡迎來到月球基地的酒吧。" with Uncle_Fu
/qwen3-tts say "Welcome to the bar on the lunar base." with Aiden, 3 versions
/qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "돌아오신 걸 환영합니다, 함장님."
```

**Codex** (`$`를 쓰거나 `/skills`에서 skill 선택)
```
$qwen3-tts doctor
$qwen3-tts setup
$qwen3-tts voices
$qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "돌아오신 걸 환영합니다, 함장님."
```

### 그냥 말로 해도 됩니다

```
성숙한 중국어 남성 목소리로 이 대사를 읽어 줘: "今天想喝點什麼？"
me.wav로 내 목소리를 복제해서 이 대사 다섯 줄을 일본어로 읽어 줘
상점 주인 인사말을 쓰촨 억양으로 3가지 버전, Godot용 ogg로 만들어 줘
```

| 하위 명령 | 기능 |
|---|---|
| `doctor` | 시스템, GPU, 도구, 설치된 모델 점검 |
| `setup` | 설치 내용을 미리 보여 주고 `--yes`로 실행 |
| `voices` | 내장 음성 나열 |
| `say` | 내장 음성으로 낭독 |
| `clone` | 내 녹음에서 복제한 목소리로 낭독 |
| `codex-rule` | Codex의 GPU 접근용 규칙 출력 |

생성에 성공하면 오디오가 `./qwen3-tts-output/<time>-<name>/`에 `index.html` 미리듣기 페이지와 함께 저장됩니다. [CLI 예시와 출력 옵션](../references/voices.md#cli-examples)을 참고하세요.

## 하드웨어

Intel Arc 또는 Core Ultra 내장 그래픽(`xpu`), NVIDIA(`setup --backend cuda`), CPU(`cpu`)를 지원합니다. WSL2와 macOS(Apple Silicon 또는 Intel)에서는 CPU 백엔드를 쓰세요. [요구 사항, 소요 시간, 디스크 사용량](../references/hardware.md)과 [Codex에서 GPU 접근](../references/troubleshooting.md#gpu_not_visible)을 참고하세요.

## 할 수 없는 것

- 광둥어나 민난어 발화.
- 톤 지시 따르기, 음성 디자인.
- 참조 녹음의 정확한 대본 없이 복제.
- 중국어 대사 속 영어 단어를 안정적으로 발음하기. [테스트 결과](../references/voices.md#pronunciation)를 참고하세요.

## 관련 글

- 모델 실측: [Qwen3-TTS 사용법: AI 보이스 클로닝, Intel GPU 한 문장 약 8초](https://terryl.in/ko/blog/qwen3-tts-intel-gpu)
- TTS 내장 음성 비교: [무료 TTS 12종 비교: 오픈소스 모델의 내장 음성](https://terryl.in/ko/blog/open-source-tts-builtin-voices)
- 음성 클론 비교: [오픈소스 TTS 11종으로 보이스 클로닝 테스트: AI 목소리 복제 비교](https://terryl.in/ko/blog/open-source-tts-voice-cloning)

## 관련 저장소

| 저장소 | 모델 | 실측 글 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 보이스 클로닝 테스트, 판교 사투리도 읽을까?](https://terryl.in/ko/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [무료 TTS로 게임 AI 더빙: CPU로 돌리는 Kokoro TTS](https://terryl.in/ko/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS로 AI 목소리 복제: 한국어 음성 10개 중 9개 정확](https://terryl.in/ko/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 후기: 외장 그래픽 없이 AI 목소리 복제](https://terryl.in/ko/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 사용법: 무료 AI 보이스 클로닝, CPU로도 실행](https://terryl.in/ko/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) ⭐ | Qwen3-TTS | [Qwen3-TTS 사용법: AI 보이스 클로닝, Intel GPU 한 문장 약 8초](https://terryl.in/ko/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 실측: 무료 AI 목소리 복제, 노트북 CPU로 충분](https://terryl.in/ko/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS로 AI 목소리 복제: 영어 5문장 중 4문장을 정확히 읽었다](https://terryl.in/ko/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5로 AI 목소리 복제, 상업적 이용도 무료](https://terryl.in/ko/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 보이스 클로닝 실험: 646개 언어 지원 비상업용 TTS](https://terryl.in/ko/blog/omnivoice-voice-cloning) |

## 라이선스

Skill은 [MIT](../LICENSE)입니다. Qwen3-TTS는 Apache-2.0이며 상업적 이용이 가능합니다. [라이선스 상세](../references/license.md)를 참고하세요.

## 작성자의 다른 글

[게임 개발용 AI 도구 글](https://terryl.in/ko/blog)
