#!/usr/bin/env bash
# Full rebuild from the reel folder: picture -> audio (two-pass loudnorm) -> mux -> verify. Media is git-ignored.
# Run ONE reel at a time: parallel headless browsers died on the 10-08 batch.
# 10-14: also stops if free RAM is under 1200 MB (the box runs low; a BAM encode may be running).
set -euo pipefail
cd "$(dirname "$0")/.."
SLUG="$(basename "$PWD" | sed 's/^2026-10-14-//')"
FREE_GB=$(df -BG /c | awk 'NR==2{gsub("G","",$4); print $4}')
if [ "${FREE_GB:-0}" -lt 3 ]; then echo "C: has ${FREE_GB}GB free (<3GB). Stopping before render."; exit 4; fi
FREE_MB=$(powershell -NoProfile -c "[int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1KB)" | tr -d '[:space:]')
echo "free: C: ${FREE_GB} GB, RAM ${FREE_MB} MB"
if [ "${FREE_MB:-0}" -lt 1200 ]; then echo "RAM ${FREE_MB}MB free (<1200MB). Stopping before render."; exit 5; fi
HS=/c/Users/lionelke/AppData/Local/ms-playwright/chromium_headless_shell-1234/chrome-headless-shell-win64/chrome-headless-shell.exe
if [ -z "${CHROMIUM:-}" ] && [ -f "$HS" ]; then export CHROMIUM="$HS"; fi
node build/render.mjs
python build/audio.py
ffmpeg -y -loglevel error -i out/picture.mp4 -i out/audio.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k \
  -shortest -movflags +faststart "${SLUG}_1080x1920.mp4"
ffprobe -v error -show_entries format=duration:stream=codec_type,width,height -of compact "${SLUG}_1080x1920.mp4"
ffmpeg -hide_banner -nostats -i "${SLUG}_1080x1920.mp4" -filter_complex ebur128=peak=true -f null - 2>&1 | grep -A12 Summary
