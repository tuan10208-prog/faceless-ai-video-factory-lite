#!/usr/bin/env python3
"""
Faceless AI Video Factory - Lite Demo (free & open source)

Text -> natural local voice (kokoro-onnx, 100% offline, no API key)
     -> timed subtitles
     -> vertical 1080x1920 MP4 rendered with FFmpeg.

Quick start:
    pip install -r requirements.txt
    python demo_tts_ffmpeg.py --text "What if the Moon disappeared tonight?"

The first run downloads the open kokoro model files (~340 MB) into ./models
unless they already exist (or KOKORO_MODEL_DIR points to an existing folder).

Want the full pipeline (trend scouting, AI script writing, AI visuals, QA Gate,
auto-publishing, Telegram reports, one-click installers)? See README.md -> Pro.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.request
import wave
from pathlib import Path

HERE = Path(__file__).resolve().parent

MODEL_FILES = {
    "kokoro-v1.0.onnx": "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx",
    "voices-v1.0.bin": "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin",
}

DEFAULT_TEXT = (
    "What if the Moon disappeared tonight? "
    "Within hours, ocean tides would shrink to a fraction of their size. "
    "Nights would turn darker than anything humans have ever seen. "
    "And over thousands of years, Earth's tilt could start to wobble, reshaping our seasons. "
    "Would life adapt, or would everything change? Tell us in the comments."
)

BG_COLORS = ["0x0f172a", "0x111827", "0x1e1b4b", "0x052e16", "0x3b0764"]


def log(msg: str) -> None:
    print(f"[lite-demo] {msg}", flush=True)


def find_ffmpeg() -> str:
    candidate = os.environ.get("FFMPEG_BIN", "").strip() or shutil.which("ffmpeg")
    if not candidate:
        raise SystemExit(
            "FFmpeg not found. Install it (Windows: `winget install Gyan.FFmpeg`, "
            "macOS: `brew install ffmpeg`, Linux: `sudo apt install ffmpeg`) or set FFMPEG_BIN."
        )
    return candidate


def resolve_model_dir(cli_value: str | None) -> Path:
    raw = (cli_value or os.environ.get("KOKORO_MODEL_DIR", "")).strip()
    p = Path(os.path.expanduser(raw)) if raw else HERE / "models"
    return p if p.is_absolute() else (HERE / p).resolve()


def ensure_models(model_dir: Path, allow_download: bool) -> tuple[Path, Path]:
    model_dir.mkdir(parents=True, exist_ok=True)
    for name, url in MODEL_FILES.items():
        target = model_dir / name
        if target.is_file() and target.stat().st_size > 0:
            continue
        if not allow_download:
            raise SystemExit(f"Missing model file {target} (run without --no-download to fetch it).")
        log(f"Downloading {name} (one-time) ...")
        tmp = target.with_suffix(target.suffix + ".part")
        with urllib.request.urlopen(url, timeout=60) as resp, open(tmp, "wb") as fh:
            shutil.copyfileobj(resp, fh, length=1024 * 1024)
        tmp.replace(target)
    return model_dir / "kokoro-v1.0.onnx", model_dir / "voices-v1.0.bin"


def split_sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[.!?])\s+", " ".join(text.split()))
    return [p.strip() for p in parts if p.strip()]


def synthesize(sentences: list[str], model_path: Path, voices_path: Path, voice: str, speed: float):
    try:
        import numpy as np
        from kokoro_onnx import Kokoro
    except ImportError as exc:
        raise SystemExit("Missing dependency. Run: pip install -r requirements.txt") from exc

    kokoro = Kokoro(str(model_path), str(voices_path))
    chunks = []
    cues: list[tuple[float, float, str]] = []
    sample_rate = 24000
    cursor = 0.0
    pause_sec = 0.18
    for sentence in sentences:
        samples, sample_rate = kokoro.create(sentence, voice=voice, speed=speed, lang="en-us")
        samples = np.asarray(samples, dtype=np.float32)
        dur = len(samples) / float(sample_rate)
        cues.append((cursor, cursor + dur, sentence))
        chunks.append(samples)
        chunks.append(np.zeros(int(pause_sec * sample_rate), dtype=np.float32))
        cursor += dur + pause_sec
    audio = np.concatenate(chunks) if chunks else np.zeros(sample_rate, dtype=np.float32)
    return audio, sample_rate, cues


def write_wav(path: Path, audio, sample_rate: int) -> None:
    import numpy as np

    pcm = (np.clip(audio, -1.0, 1.0) * 32767.0).astype("<i2")
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(pcm.tobytes())


def _srt_time(sec: float) -> str:
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def write_srt(path: Path, cues: list[tuple[float, float, str]]) -> None:
    lines = []
    for i, (start, end, text) in enumerate(cues, start=1):
        lines += [str(i), f"{_srt_time(start)} --> {_srt_time(end)}", text, ""]
    path.write_text("\n".join(lines), encoding="utf-8")


def render_video(ffmpeg: str, work_dir: Path, wav_name: str, srt_name: str, out_path: Path,
                 duration: float, image: Path | None, bg_color: str) -> None:
    w, h = 1080, 1920
    if image:
        visual_in = ["-loop", "1", "-i", str(image)]
        base = f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},zoompan=z='min(zoom+0.0006,1.15)':d=1:s={w}x{h}:fps=30"
    else:
        visual_in = ["-f", "lavfi", "-i", f"color=c={bg_color}:s={w}x{h}:r=30"]
        base = "format=yuv420p"
    style = "FontName=Arial,FontSize=14,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Alignment=2,MarginV=90"
    common = ["-i", wav_name, "-t", f"{duration:.2f}", "-c:v", "libx264", "-preset", "veryfast",
              "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart"]

    burn = [ffmpeg, "-y", "-hide_banner", "-loglevel", "error", *visual_in, *common[:2],
            "-vf", f"{base},subtitles={srt_name}:force_style='{style}'", *common[2:], str(out_path)]
    proc = subprocess.run(burn, cwd=str(work_dir), capture_output=True, text=True)
    if proc.returncode == 0:
        return
    log("Burned-in subtitles unavailable on this FFmpeg build; embedding a soft subtitle track instead.")
    soft = [ffmpeg, "-y", "-hide_banner", "-loglevel", "error", *visual_in, "-i", wav_name, "-i", srt_name,
            "-map", "0:v", "-map", "1:a", "-map", "2:s", "-vf", base, "-t", f"{duration:.2f}",
            "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
            "-c:s", "mov_text", "-shortest", "-movflags", "+faststart", str(out_path)]
    proc2 = subprocess.run(soft, cwd=str(work_dir), capture_output=True, text=True)
    if proc2.returncode != 0:
        raise SystemExit(f"FFmpeg failed:\n{proc.stderr.strip()}\n{proc2.stderr.strip()}")


def main() -> int:
    ap = argparse.ArgumentParser(description="Faceless AI Video Factory - Lite: text to narrated vertical MP4.")
    ap.add_argument("--text", default=DEFAULT_TEXT, help="Narration text (English).")
    ap.add_argument("--text-file", help="Read narration text from a UTF-8 file instead.")
    ap.add_argument("--voice", default=os.environ.get("KOKORO_VOICE", "am_fenrir"), help="Kokoro voice id (e.g. am_fenrir, af_heart).")
    ap.add_argument("--speed", type=float, default=float(os.environ.get("KOKORO_SPEED", "1.05")))
    ap.add_argument("--image", help="Optional background image (slow Ken Burns zoom).")
    ap.add_argument("--bg-color", default=BG_COLORS[0], help="Background color when no image is given.")
    ap.add_argument("--model-dir", help="Folder with kokoro-v1.0.onnx and voices-v1.0.bin (default ./models).")
    ap.add_argument("--no-download", action="store_true", help="Fail instead of downloading missing models.")
    ap.add_argument("--out", default=str(HERE / "output" / "lite_demo.mp4"), help="Output MP4 path.")
    args = ap.parse_args()

    t0 = time.time()
    text = Path(args.text_file).read_text(encoding="utf-8") if args.text_file else args.text
    sentences = split_sentences(text)
    if not sentences:
        raise SystemExit("Narration text is empty.")

    ffmpeg = find_ffmpeg()
    model_path, voices_path = ensure_models(resolve_model_dir(args.model_dir), not args.no_download)

    out_path = Path(args.out).expanduser().resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    work_dir = out_path.parent
    stem = out_path.stem
    wav_name, srt_name = f"{stem}_voice.wav", f"{stem}_subs.srt"

    log(f"Synthesizing {len(sentences)} sentence(s) with voice '{args.voice}' ...")
    audio, sr, cues = synthesize(sentences, model_path, voices_path, args.voice, args.speed)
    write_wav(work_dir / wav_name, audio, sr)
    write_srt(work_dir / srt_name, cues)
    duration = len(audio) / float(sr)

    image = Path(args.image).expanduser().resolve() if args.image else None
    log(f"Rendering {duration:.1f}s vertical video with FFmpeg ...")
    render_video(ffmpeg, work_dir, wav_name, srt_name, out_path, duration, image, args.bg_color)

    size = out_path.stat().st_size if out_path.exists() else 0
    if size <= 0:
        raise SystemExit("Render finished but the output file is empty.")
    log(f"DONE -> {out_path.name} | {size / 1024:.1f} KB | {duration:.1f}s | {time.time() - t0:.1f}s total")
    print(f"OUTPUT_MP4={out_path}")
    print(f"OUTPUT_BYTES={size}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
