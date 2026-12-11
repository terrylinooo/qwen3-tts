# qwen3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Français** · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Un skill non officiel pour Claude Code et Codex qui fait tourner Qwen3-TTS d'Alibaba en local. Clonez une voix à partir d'un enregistrement ou lisez un texte avec une voix intégrée.

## Fonctionnalités

- Clonage à partir d'un WAV de référence et de sa transcription exacte (Base).
- Lecture en 10 langues avec 9 voix intégrées (CustomVoice), dont les accents du Sichuan et de Pékin.
- Génération par lots avec `lines.json` et régénération des prises à partir des seeds enregistrées.
- Export en WAV et MP3, avec OGG et une page d'écoute dans le navigateur en option.

## Installation

**Claude Code**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.claude/skills/qwen3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.agents/skills/qwen3-tts
```

**Ou demandez à votre agent de l'installer**
```
Install this skill: https://github.com/terrylinooo/qwen3-tts
```

Pour un seul projet, clonez dans `.claude/skills/qwen3-tts` (Claude Code) ou `.agents/skills/qwen3-tts` (Codex) à l'intérieur du projet. Si le skill n'apparaît pas, redémarrez l'agent.

Nécessite Linux x86-64 (ou WSL2) ou macOS, Python 3.9+, [`uv`](https://docs.astral.sh/uv/) et `ffmpeg` pour le post-traitement et l'export MP3/OGG.

## Utilisation

Commencez par `doctor`. Relisez le plan d'installation avant d'accepter le téléchargement de l'environnement et des modèles. Pour le clonage, fournissez un enregistrement que vous avez le droit d'utiliser et sa transcription.

**Claude Code**
```
/qwen3-tts doctor
/qwen3-tts setup
/qwen3-tts voices
/qwen3-tts say "歡迎來到月球基地的酒吧。" with Uncle_Fu
/qwen3-tts say "Welcome to the bar on the lunar base." with Aiden, 3 versions
/qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "Bon retour, capitaine."
```

**Codex** (utilisez `$` ou choisissez le skill avec `/skills`)
```
$qwen3-tts doctor
$qwen3-tts setup
$qwen3-tts voices
$qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "Bon retour, capitaine."
```

### Ou demandez-le simplement

```
Lis cette réplique avec une voix d'homme mûr en chinois : « 今天想喝點什麼？ »
Clone ma voix à partir de me.wav et lis ces cinq répliques en japonais
Donne-moi 3 versions du salut du marchand avec l'accent du Sichuan, en ogg pour Godot
```

| Sous-commande | Rôle |
|---|---|
| `doctor` | Vérifie le système, le GPU, les outils et les modèles installés |
| `setup` | Affiche l'installation prévue et la lance avec `--yes` |
| `voices` | Liste les voix intégrées |
| `say` | Lit avec une voix intégrée |
| `clone` | Lit avec une voix clonée depuis votre enregistrement |
| `codex-rule` | Affiche une règle Codex pour l'accès au GPU |

Quand une prise réussit, l'audio est enregistré dans `./qwen3-tts-output/<time>-<name>/` avec une page d'écoute `index.html`. Voir les [exemples de CLI et options de sortie](../references/voices.md#cli-examples).

## Matériel

Utilisez un GPU intégré Intel Arc ou Core Ultra (`xpu`), NVIDIA (`setup --backend cuda`) ou le CPU (`cpu`). Sous WSL2 et sur macOS (Apple Silicon ou Intel), utilisez le backend CPU. Voir [configuration requise, temps et espace disque](../references/hardware.md) et [l'accès au GPU dans Codex](../references/troubleshooting.md#gpu_not_visible).

## Limites

- Ne parle ni cantonais ni hokkien.
- Ne suit pas les indications de ton et ne conçoit pas de voix.
- Ne clone pas sans la transcription exacte de la référence.
- Prononce mal, par moments, les termes anglais dans les répliques en chinois. Voir les [résultats des tests](../references/voices.md#pronunciation).

## Articles liés

- Test du modèle: [Qwen3-TTS : clonage de voix, ~8 s/phrase sur GPU Intel](https://terryl.in/fr/blog/qwen3-tts-intel-gpu)
- Comparatif des voix intégrées TTS: [Synthèse vocale gratuite : les voix intégrées de 12 modèles](https://terryl.in/fr/blog/open-source-tts-builtin-voices)
- Comparatif du clonage vocal: [Clonage de voix en local avec 11 modèles open source gratuits](https://terryl.in/fr/blog/open-source-tts-voice-cloning)

## Dépôts liés

| Dépôt | Modèle | Article de test |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [J’ai testé le clonage de voix gratuit de VoxCPM2 en franglais](https://terryl.in/fr/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Voix IA gratuite pour vos jeux : Kokoro TTS, open source](https://terryl.in/fr/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS à l’essai : le clonage de voix en français](https://terryl.in/fr/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 : clonage de voix sans GPU dédié](https://terryl.in/fr/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 : clonage de voix IA gratuit, même sur CPU](https://terryl.in/fr/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) ⭐ | Qwen3-TTS | [Qwen3-TTS : clonage de voix, ~8 s/phrase sur GPU Intel](https://terryl.in/fr/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS testé : clonage de voix IA gratuit sur CPU](https://terryl.in/fr/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS à l’essai : le clonage de voix](https://terryl.in/fr/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonage vocal avec IndexTTS 2.5 : usage commercial gratuit](https://terryl.in/fr/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonage de voix OmniVoice : 646 langues, TTS non commercial](https://terryl.in/fr/blog/omnivoice-voice-cloning) |

## Licence

Le skill est sous [MIT](../LICENSE). Qwen3-TTS est sous Apache-2.0 et autorise l'usage commercial. Voir les [détails de la licence](../references/license.md).

## Du même auteur

[Articles sur les outils d'IA pour le développement de jeux](https://terryl.in/fr/blog)
