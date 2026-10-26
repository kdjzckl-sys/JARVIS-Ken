#!/usr/bin/env bash
# Cuts the hook footage from the Mixkit source named in build/reel.json into out/footage/f0001.jpg.. at 1080x1920, 30fps.
# Run from the reel folder. 195 frames = 6.5s (the hook segment in scene.mjs).
set -euo pipefail
cd "$(dirname "$0")/.."
read -r SRC SS CROP < <(python -c "import json;r=json.load(open('build/reel.json',encoding='utf-8'));print(r['src'],r['ss'],r['crop'])")
rm -rf out/footage && mkdir -p out/footage
ffmpeg -y -loglevel error -ss "$SS" -i "$SRC" -frames:v 195 \
  -vf "crop=$CROP,scale=1080:1920:flags=lanczos,setsar=1,fps=30" -q:v 2 out/footage/f%04d.jpg
echo "footage: $(ls out/footage | wc -l) frames from $SRC @ $SS"
