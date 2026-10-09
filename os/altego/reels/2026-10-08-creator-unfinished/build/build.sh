#!/usr/bin/env bash
# Full rebuild from the reel folder: picture -> audio -> mux -> verify. Media is git-ignored.
set -euo pipefail
cd "$(dirname "$0")/.."
SLUG="$(basename "$PWD" | sed 's/^2026-10-08-//')"
node build/render.mjs
python build/audio.py
ffmpeg -y -loglevel error -i out/picture.mp4 -i out/audio.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k \
  -shortest -movflags +faststart "${SLUG}_1080x1920.mp4"
ffprobe -v error -show_entries format=duration:stream=codec_type,width,height -of compact "${SLUG}_1080x1920.mp4"
ffmpeg -hide_banner -nostats -i "${SLUG}_1080x1920.mp4" -filter_complex ebur128=peak=true -f null - 2>&1 | grep -A12 Summary
