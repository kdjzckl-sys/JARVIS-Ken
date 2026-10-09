#!/usr/bin/env bash
# Full rebuild from the reel folder: picture -> audio (two-pass loudnorm) -> mux -> verify. Media is git-ignored.
# Run ONE reel at a time: parallel headless browsers died on the 10-08 batch.
set -euo pipefail
cd "$(dirname "$0")/.."
SLUG="$(basename "$PWD" | sed 's/^2026-10-08b-//')"
FREE_GB=$(df -BG /c | awk 'NR==2{gsub("G","",$4); print $4}')
if [ "${FREE_GB:-0}" -lt 3 ]; then echo "C: has ${FREE_GB}GB free (<3GB). Stopping before render."; exit 4; fi
node build/render.mjs
python build/audio.py
ffmpeg -y -loglevel error -i out/picture.mp4 -i out/audio.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k \
  -shortest -movflags +faststart "${SLUG}_1080x1920.mp4"
ffprobe -v error -show_entries format=duration:stream=codec_type,width,height -of compact "${SLUG}_1080x1920.mp4"
ffmpeg -hide_banner -nostats -i "${SLUG}_1080x1920.mp4" -filter_complex ebur128=peak=true -f null - 2>&1 | grep -A12 Summary
