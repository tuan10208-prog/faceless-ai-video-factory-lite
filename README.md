# Stop Paying $60–$90/Month for Faceless Video SaaS. Own the Full Python Pipeline for $49 Once.

**Self-hosted, BYOK video automation that runs on your own machine — start with this free MIT Lite CLI (100% offline [kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx) voice + timed subtitles + FFmpeg 1080×1920 render), or upgrade to the full 24-script Pro factory with a deterministic `GOLD_PASS >= 90/100` QA Gate and automated publishing.**

Built for solo creators and technical builders tired of cloud credit limits, generic templates, and spending 40+ hours debugging brittle FFmpeg scripts.

👉 **[Try Lite Free ($0, MIT) — Render Your First Video in 2 Minutes](#quick-start-0-local-run--2-minutes)**
👉 **[Get Pro Source Code ($49 Once — Lifetime v1.x Updates)](https://tuaniverse764.gumroad.com/l/faceless-ai-video-factory-pro)**

![Faceless AI Video Factory Lite Demo](assets/demo_preview.gif)

```
Text  ──►  Kokoro local voice  ──►  Timed subtitles  ──►  FFmpeg  ──►  lite_demo.mp4
```

### 1-Year Cost Comparison: Cloud Video Stack vs. Faceless Factory Pro

| Cost & Control | Cloud SaaS Stack (InVideo AI / Fliki / Pictory + ElevenLabs) | DIY Prompted Script | Faceless AI Video Factory Pro (BYOK) |
|---|---|---|---|
| **Year-1 Software Cost** | **$720 – $1,080 / year** ($60–$90/mo recurring) | $0 upfront + **40+ hrs debugging** | **$49 one-time** (you own the code) |
| **Voiceover Cost** | Monthly character/minute caps | API fees or brittle local setup | **$0** (offline Kokoro-ONNX 82M on CPU) |
| **Pre-Upload Quality Control** | Manual review required | None (uploads frozen/clipped clips) | **Automated `GOLD_PASS >= 90/100` + 7 `VETO` gates** |
| **Subtitle & Audio Mastering** | Basic templates | Manual FFmpeg tuning | **Measured `.ass` timing (`MarginV >= 260`) + EBU R128 2-pass** |
| **Long-Form & Scheduling** | Higher tier required | Build from scratch | **Included** (YT Shorts, FB Reels, 16:9 compiler, Telegram bot) |
| **Vendor Lock-In** | Account & credit limits | None | **Zero** (24 readable Python scripts + `Dockerfile`) |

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

| Capability | Lite (Free) | Pro ($49 once) |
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

👉 **[Get Faceless AI Video Factory Pro](https://tuaniverse764.gumroad.com/l/faceless-ai-video-factory-pro)** — one-time purchase, lifetime updates for v1.x.

---

## FAQ

**Is it really free?** Yes. Lite is MIT-licensed and runs fully offline.

**Do I need a GPU?** No. Kokoro runs on CPU; a 30-second clip renders in well under a minute on a modern laptop.

**Can I use the videos commercially?** The code is MIT. Check the Kokoro model license and the rules of each platform you publish on.

**Do you offer setup help?** Both Lite and Pro are built to be 100% self-serve — no 1-on-1 calls needed. Test Lite ($0, MIT) locally in 2 minutes to confirm everything runs on your hardware; Pro ships with one-click installers (`install.bat`, `setup.sh`, `Dockerfile`), `--dry-run` / `selftest_gold_pass.py` self-verification, and troubleshooting via GitHub Issues.

## License

MIT — see `LICENSE` in the repository root.
