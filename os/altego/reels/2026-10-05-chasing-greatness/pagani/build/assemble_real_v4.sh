#!/usr/bin/env bash
# REAL-athlete cut v3: real-time natural-colour footage (real_v3.py) + v3 cards (cards_v3.mjs) + SFX stem only.
# Usage: bash build/assemble_real_v4.sh   (v4 picture + v3 fullbleed cards + v4 Bolt-audio mix with whips)
set -euo pipefail
V=fullbleed
P="$(cd "$(dirname "$0")/.." && pwd)"
ENC=(-c:v libx264 -preset slow -crf 12 -pix_fmt yuv420p -r 30 -movflags +faststart)
ffmpeg -v error -y \
  -i "$P/v4/picture_F000-209.mp4" \
  -loop 1 -framerate 30 -i "$P/cards_v3/title_chasing-greatness_italic_WHITE_overlay.png" \
  -loop 1 -framerate 30 -i "$P/cards_v3/title_chasing-greatness_italic_INK_overlay.png" \
  -framerate 30 -start_number 210 -i "$P/v3_$V/seq/f%04d.png" \
  -i "$P/audio/v4/mix_boltaudio_12s.wav" \
  -filter_complex "[0:v]format=yuv420p,setsar=1[pic];\
[1:v]format=rgba,trim=end_frame=195,setpts=PTS-STARTPTS[tw];\
[2:v]format=rgba,trim=start_frame=195:end_frame=210,setpts=PTS-STARTPTS,fade=t=out:st=0.1667:d=0.3333:alpha=1,setpts=PTS+6.5/TB[ti];\
[pic][tw]overlay=0:0:eof_action=pass[p1];[p1][ti]overlay=0:0:eof_action=pass,format=yuv420p,setsar=1,trim=end_frame=210[a];\
[3:v]trim=end_frame=150,format=yuv420p,setsar=1[c];[a][c]concat=n=2:v=1:a=0[v]" \
  -map "[v]" -map 4:a -frames:v 360 "${ENC[@]}" -c:a aac -b:a 256k -t 12 \
  "$P/preview/REAL-athlete_cut_v4-fullbleed_whips_1080x1920_30fps.mp4"
echo "preview/REAL-athlete_cut_v4-fullbleed_whips_1080x1920_30fps.mp4"
