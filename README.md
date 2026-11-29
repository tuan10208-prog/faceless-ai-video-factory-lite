# Faceless AI Video Factory — Lite (Free & Open Source)

**Turn any text into a narrated, subtitled vertical video (1080×1920) in one command.**
100% local voice with [kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx) — no API key, no subscription, no cloud.

![Faceless AI Video Factory Lite Demo](assets/demo_preview.gif)

```
Text  ──►  Kokoro local voice  ──►  Timed subtitles  ──►  FFmpeg  ──►  lite_demo.mp4
```

> ⭐ If this saves you time, please star the repo — it helps other creators find it.

---

## Features

- 🎙️ **Natural offline narration** — Kokoro 82M ONNX voices (US/UK, male/female), runs on CPU.
- 💬 **Auto-timed subtitles** — sentence-level timing measured from the real audio, burned into the video.
- 🎬 **Vertical Shorts / Reels / TikTok format** — 1080×1920, H.264 + AAC, `faststart` for instant playback.
- 🖼️ **Optional background image** with a smooth Ken Burns zoom.
- 🔒 **Private by design** — nothing leaves your machine.

## Requirements

- Python 3.10+
- FFmpeg on your `PATH`
  - Windows: `winget install Gyan.FFmpeg`
  - macOS: `brew install ffmpeg`
  - Ubuntu/Debian: `sudo apt install ffmpeg`

## Quick Start ($0 Local Run — 2 minutes)

**Windows (PowerShell):**
```powershell
git clone https://github.com/tuan10208-prog/faceless-ai-video-factory-lite.git
cd faceless-ai-video-factory-lite
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python demo_tts_ffmpeg.py --text "What if the Moon disappeared tonight?"
```

**macOS / Linux:**
```bash
git clone https://github.com/tuan10208-prog/faceless-ai-video-factory-lite.git
cd faceless-ai-video-factory-lite
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python demo_tts_ffmpeg.py --text "What if the Moon disappeared tonight?"
```

The first run downloads the open Kokoro model files (~340 MB) into `./models`.
Your video is saved to `output/lite_demo.mp4`.

### Options

| Flag | Description | Default |
|---|---|---|
| `--text` | Narration text | Built-in sample |
| `--text-file` | Read narration from a UTF-8 text file | — |
| `--voice` | Kokoro voice id (`am_fenrir`, `af_heart`, `bm_george`, …) | `am_fenrir` |
| `--speed` | Speech speed | `1.05` |
| `--image` | Background image (Ken Burns zoom) | Solid color |
| `--bg-color` | Background color (hex) | `0x0f172a` |
| `--model-dir` | Folder containing the Kokoro model files | `./models` |
| `--no-download` | Fail instead of downloading missing models | off |
| `--out` | Output MP4 path | `output/lite_demo.mp4` |

Environment overrides: `KOKORO_MODEL_DIR`, `KOKORO_VOICE`, `KOKORO_SPEED`, `FFMPEG_BIN`.

---

## 🚀 Upgrade to Faceless AI Video Factory **Pro**

Lite gives you voice + subtitles + render. **Pro automates the entire faceless channel:**

| Capability | Lite (Free) | Pro ($49–$99) |
|---|:---:|:---:|
| Local Kokoro voice + subtitles + FFmpeg render | ✅ | ✅ |
| Viral trend scouting | — | ✅ |
| AI script writing (Gemini, BYOK) | — | ✅ |
| AI image/video scene generation + media router | — | ✅ |
| Automated QA Gate (GOLD_PASS ≥ 90/100, veto rules, auto-QC) | — | ✅ |
| Studio audio mastering, SFX & B-roll pipeline | — | ✅ |
| Auto-publish & scheduling (YouTube / Facebook Reels) | — | ✅ |
| Long-form compilation builder | — | ✅ |
| Telegram bot reports & remote control | — | ✅ |
| One-click installers (`install.bat`, `setup.sh`, `Dockerfile`) | — | ✅ |
| 24 production scripts, autonomous daily runner | — | ✅ |

👉 **[Get Faceless AI Video Factory Pro](https://gumroad.com/l/YOUR_PRODUCT_LINK)** — one-time purchase, lifetime updates for v1.x.

<!-- Replace https://gumroad.com/l/YOUR_PRODUCT_LINK with live product URL when storefront goes live -->

---

## FAQ

**Is it really free?** Yes. Lite is MIT-licensed and runs fully offline.

**Do I need a GPU?** No. Kokoro runs on CPU; a 30-second clip renders in well under a minute on a modern laptop.

**Can I use the videos commercially?** The code is MIT. Check the Kokoro model license and the rules of each platform you publish on.

**Do you offer setup help?** Lite and Pro are self-hosted source code. Please use the README and GitHub Issues — no 1-on-1 setup support is provided.

## License

MIT — see `LICENSE` in the repository root.
