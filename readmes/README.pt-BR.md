# qwen3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · **Português** · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Um skill não oficial para Claude Code e Codex que roda o Qwen3-TTS da Alibaba localmente. Clone uma voz a partir de uma gravação ou leia texto com uma voz integrada.

## O que faz

- Clona a partir de um WAV de referência e da transcrição exata (Base).
- Lê em 10 idiomas com 9 vozes integradas (CustomVoice), incluindo os sotaques de Sichuan e de Pequim.
- Gera falas em lote com `lines.json` e regera takes a partir de seeds salvas.
- Exporta WAV e MP3, com OGG e uma prévia no navegador opcionais.

## Instalação

**Claude Code**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.claude/skills/qwen3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.agents/skills/qwen3-tts
```

**Ou peça ao seu agente para instalar**
```
Install this skill: https://github.com/terrylinooo/qwen3-tts
```

Para um único projeto, clone em `.claude/skills/qwen3-tts` (Claude Code) ou `.agents/skills/qwen3-tts` (Codex) dentro do projeto. Se o skill não aparecer, reinicie o agente.

Requer Linux x86-64 (ou WSL2) ou macOS, Python 3.9+, [`uv`](https://docs.astral.sh/uv/) e `ffmpeg` para pós-processamento e MP3/OGG.

## Uso

Comece com `doctor`. Revise o plano de instalação antes de aprovar o download do ambiente e dos modelos. Para clonar, forneça uma gravação que você tenha permissão para usar e a transcrição dela.

**Claude Code**
```
/qwen3-tts doctor
/qwen3-tts setup
/qwen3-tts voices
/qwen3-tts say "歡迎來到月球基地的酒吧。" with Uncle_Fu
/qwen3-tts say "Welcome to the bar on the lunar base." with Aiden, 3 versions
/qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "Bem-vindo de volta, capitão."
```

**Codex** (use `$` ou escolha o skill com `/skills`)
```
$qwen3-tts doctor
$qwen3-tts setup
$qwen3-tts voices
$qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "Bem-vindo de volta, capitão."
```

### Ou é só pedir

```
Leia esta fala com uma voz masculina madura em chinês: "今天想喝點什麼？"
Clone minha voz a partir de me.wav e diga estas cinco falas em japonês
Faça 3 versões da saudação do lojista com sotaque de Sichuan, em ogg para o Godot
```

| Subcomando | O que faz |
|---|---|
| `doctor` | Verifica o sistema, a GPU, as ferramentas e os modelos instalados |
| `setup` | Mostra a instalação e a executa com `--yes` |
| `voices` | Lista as vozes integradas |
| `say` | Lê com uma voz integrada |
| `clone` | Lê com uma voz clonada da sua gravação |
| `codex-rule` | Exibe uma regra do Codex para acesso à GPU |

Quando um take dá certo, o áudio é salvo em `./qwen3-tts-output/<time>-<name>/` com uma prévia `index.html`. Veja os [exemplos de CLI e opções de saída](../references/voices.md#cli-examples).

## Hardware

Use a GPU integrada Intel Arc ou Core Ultra (`xpu`), NVIDIA (`setup --backend cuda`) ou a CPU (`cpu`). No WSL2 e no macOS (Apple Silicon ou Intel), use o backend de CPU. Veja [requisitos, tempos e uso de disco](../references/hardware.md) e [acesso à GPU no Codex](../references/troubleshooting.md#gpu_not_visible).

## O que não faz

- Falar cantonês ou hokkien.
- Seguir instruções de tom ou criar vozes.
- Clonar sem a transcrição exata da referência.
- Pronunciar com confiabilidade termos em inglês dentro de falas em chinês. Veja os [resultados dos testes](../references/voices.md#pronunciation).

## Artigos relacionados

- Teste do modelo: [Qwen3-TTS: clonagem de voz, GPU Intel ~8 s por fala](https://terryl.in/pt/blog/qwen3-tts-intel-gpu)
- Comparativo de vozes integradas TTS: [Texto em voz grátis: 12 modelos, com foco nas vozes integradas](https://terryl.in/pt/blog/open-source-tts-builtin-voices)
- Comparativo de clonagem de voz: [Testei 11 modelos open source para clonar voz com IA](https://terryl.in/pt/blog/open-source-tts-voice-cloning)

## Repos relacionados

| Repo | Modelo | Artigo de teste |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonagem de voz grátis com o VoxCPM2 em frases com anglicismos](https://terryl.in/pt/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Gerador de voz com IA grátis: Kokoro TTS dubla personagens](https://terryl.in/pt/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS na prática: clonar voz com IA](https://terryl.in/pt/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Clonagem de voz com IA no notebook: testei o Fish Audio Drama 3](https://terryl.in/pt/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonar a voz com IA grátis, até na CPU](https://terryl.in/pt/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) ⭐ | Qwen3-TTS | [Qwen3-TTS: clonagem de voz, GPU Intel ~8 s por fala](https://terryl.in/pt/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clonar voz grátis com IA na CPU do notebook](https://terryl.in/pt/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS para clonar voz com IA em chinês e inglês](https://terryl.in/pt/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonagem de voz com IndexTTS-2.5: uso comercial grátis](https://terryl.in/pt/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonar voz com o OmniVoice: 646 idiomas, TTS não comercial](https://terryl.in/pt/blog/omnivoice-voice-cloning) |

## Licença

O skill é [MIT](../LICENSE). O Qwen3-TTS usa Apache-2.0 e permite uso comercial. Veja os [detalhes da licença](../references/license.md).

## Mais do autor

[Artigos sobre ferramentas de IA para desenvolvimento de jogos](https://terryl.in/pt/blog)
