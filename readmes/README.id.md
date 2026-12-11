# qwen3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · **Bahasa Indonesia**

Skill tidak resmi untuk Claude Code dan Codex yang menjalankan Qwen3-TTS dari Alibaba secara lokal. Kloning suara dari rekaman atau bacakan teks dengan suara bawaan.

## Fitur

- Kloning dari WAV referensi beserta transkrip persisnya (Base).
- Membaca dalam 10 bahasa dengan 9 suara bawaan (CustomVoice), termasuk aksen Sichuan dan Beijing.
- Membuat dialog secara batch dengan `lines.json` dan membuat ulang take dari seed yang tersimpan.
- Ekspor WAV dan MP3, dengan OGG dan pratinjau di browser sebagai opsi.

## Instalasi

**Claude Code**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.claude/skills/qwen3-tts
```

**Codex**
```
git clone https://github.com/terrylinooo/qwen3-tts ~/.agents/skills/qwen3-tts
```

**Atau minta agent Anda memasangnya**
```
Install this skill: https://github.com/terrylinooo/qwen3-tts
```

Untuk satu proyek saja, clone ke `.claude/skills/qwen3-tts` (Claude Code) atau `.agents/skills/qwen3-tts` (Codex) di dalam proyek. Jika skill tidak muncul, mulai ulang agent.

Butuh Linux x86-64 (atau WSL2) atau macOS, Python 3.9+, [`uv`](https://docs.astral.sh/uv/), dan `ffmpeg` untuk pascaproses serta MP3/OGG.

## Penggunaan

Mulai dengan `doctor`. Periksa rencana penyiapan sebelum menyetujui unduhan runtime dan model. Untuk kloning, siapkan rekaman yang boleh Anda gunakan beserta transkripnya.

**Claude Code**
```
/qwen3-tts doctor
/qwen3-tts setup
/qwen3-tts voices
/qwen3-tts say "歡迎來到月球基地的酒吧。" with Uncle_Fu
/qwen3-tts say "Welcome to the bar on the lunar base." with Aiden, 3 versions
/qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "Welcome back, captain."
```

**Codex** (gunakan `$` atau pilih skill lewat `/skills`)
```
$qwen3-tts doctor
$qwen3-tts setup
$qwen3-tts voices
$qwen3-tts clone my voice from me.wav (transcript in me.txt) and say "Welcome back, captain."
```

### Atau cukup katakan

```
Bacakan kalimat ini dengan suara pria dewasa berbahasa Mandarin: "今天想喝點什麼？"
Kloning suara saya dari me.wav dan bacakan lima dialog ini dalam bahasa Jepang
Buatkan 3 versi sapaan pemilik toko dengan aksen Sichuan, dalam ogg untuk Godot
```

| Subperintah | Fungsi |
|---|---|
| `doctor` | Memeriksa sistem, GPU, alat, dan model yang terpasang |
| `setup` | Menampilkan pratinjau instalasi dan menjalankannya dengan `--yes` |
| `voices` | Menampilkan daftar suara bawaan |
| `say` | Membaca dengan suara bawaan |
| `clone` | Membaca dengan suara hasil kloning dari rekaman Anda |
| `codex-rule` | Menampilkan aturan Codex untuk akses GPU |

Jika berhasil, audio disimpan di `./qwen3-tts-output/<time>-<name>/` bersama pratinjau `index.html`. Lihat [contoh CLI dan opsi output](../references/voices.md#cli-examples).

## Perangkat keras

Gunakan grafis terintegrasi Intel Arc atau Core Ultra (`xpu`), NVIDIA (`setup --backend cuda`), atau CPU (`cpu`). Di WSL2 dan macOS (Apple Silicon atau Intel), gunakan backend CPU. Lihat [persyaratan, waktu proses, dan penggunaan disk](../references/hardware.md) serta [akses GPU di Codex](../references/troubleshooting.md#gpu_not_visible).

## Yang tidak bisa dilakukan

- Berbicara bahasa Kanton atau Hokkien.
- Mengikuti arahan nada atau merancang suara.
- Mengkloning tanpa transkrip persis dari rekaman referensi.
- Melafalkan istilah bahasa Inggris dalam kalimat Mandarin dengan andal. Lihat [hasil pengujian](../references/voices.md#pronunciation).

## Artikel terkait

- Uji model: [Qwen3-TTS: kloning suara, GPU Intel ~8 detik per kalimat](https://terryl.in/id/blog/qwen3-tts-intel-gpu)
- Perbandingan suara bawaan TTS: [Menguji suara bawaan pada 12 model TTS sumber terbuka](https://terryl.in/id/blog/open-source-tts-builtin-voices)
- Perbandingan kloning suara: [Kloning suara AI: hasil uji 11 model TTS sumber terbuka](https://terryl.in/id/blog/open-source-tts-voice-cloning)

## Repo terkait

| Repo | Model | Artikel uji |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Kloning Suara AI Gratis dengan VoxCPM2 untuk Bahasa Jaksel](https://terryl.in/id/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Dubbing AI gratis bahasa Inggris: Kokoro TTS untuk karakter game](https://terryl.in/id/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS untuk kloning suara dan desain suara](https://terryl.in/id/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Uji Fish Audio Drama 3: Kloning Suara Campur Inggris di Laptop](https://terryl.in/id/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: kloning suara AI gratis, berjalan di CPU](https://terryl.in/id/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) ⭐ | Qwen3-TTS | [Qwen3-TTS: kloning suara, GPU Intel ~8 detik per kalimat](https://terryl.in/id/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: Kloning Suara AI Gratis, Cukup CPU Laptop](https://terryl.in/id/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS untuk kloning suara dalam dua bahasa](https://terryl.in/id/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Kloning suara IndexTTS-2.5, gratis untuk keperluan komersial](https://terryl.in/id/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Kloning suara OmniVoice 646 bahasa: TTS non-komersial](https://terryl.in/id/blog/omnivoice-voice-cloning) |

## Lisensi

Skill ini berlisensi [MIT](../LICENSE). Qwen3-TTS memakai Apache-2.0 dan mengizinkan penggunaan komersial. Lihat [detail lisensi](../references/license.md).

## Lainnya dari penulis

[Artikel tentang alat AI untuk pengembangan game](https://terryl.in/id/blog)
