#!/usr/bin/env bash
# Full rebuild from the reel folder: footage -> picture -> audio (two-pass loudnorm) -> mux -> verify. Media is git-ignored.
# Run ONE reel at a time (parallel headless browsers died on the 10-08 batch). Stops under 3 GB disk / 1200 MB RAM.
set -euo pipefail
cd "$(dirname "$0")/.."
SLUG="$(basename "$PWD" | sed 's/^2026-10-26-//')"
# 10-27: REEL_LOOK=paper|drama (else reel.json "look", else paper). The drama cut gets its own file name.
LOOK="${REEL_LOOK:-$(python -c "import json;print(json.load(open('build/reel.json',encoding='utf-8')).get('look','paper'))")}"
export REEL_LOOK="$LOOK"
if [ "$LOOK" = "drama" ]; then SLUG="${SLUG}-drama"; fi
echo "look: $LOOK"
FREE_MB_DISK=$(df -BM /c | awk 'NR==2{gsub("M","",$4); print $4}')
if [ "${FREE_MB_DISK:-0}" -lt 500 ]; then echo "C: has ${FREE_MB_DISK}MB free (<500MB). Stopping before render."; exit 4; fi
FREE_MB=$(powershell -NoProfile -c "[int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1KB)" | tr -d '[:space:]')
echo "free: C: ${FREE_MB_DISK} MB, RAM ${FREE_MB} MB"
if [ "${FREE_MB:-0}" -lt 1200 ]; then echo "RAM ${FREE_MB}MB free (<1200MB). Stopping before render."; exit 5; fi
HS=/c/Users/lionelke/AppData/Local/ms-playwright/chromium_headless_shell-1234/chrome-headless-shell-win64/chrome-headless-shell.exe
if [ -z "${CHROMIUM:-}" ] && [ -f "$HS" ]; then export CHROMIUM="$HS"; fi
bash build/footage.sh
node build/render.mjs
python build/audio.py
ffmpeg -y -loglevel error -i out/picture.mp4 -i out/audio.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k \
  -shortest -movflags +faststart "${SLUG}_1080x1920.mp4"
ffprobe -v error -show_entries format=duration:stream=codec_type,width,height -of compact "${SLUG}_1080x1920.mp4"
ffmpeg -hide_banner -nostats -i "${SLUG}_1080x1920.mp4" -filter_complex ebur128=peak=true -f null - 2>&1 | grep -A16 Summary
rm -rf out/footage
