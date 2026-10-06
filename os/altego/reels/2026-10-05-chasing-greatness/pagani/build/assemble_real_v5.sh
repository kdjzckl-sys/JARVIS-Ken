#!/usr/bin/env bash
# REAL-athlete cut v5: v5 picture (real_v5.py) + white title F0-F179 + cards_v5 handoff overlay F180-F209
# (slow paper dissolve, title white -> ink) + cards_v5 F210-F359 (pop card, "Link in bio") + v4 audio (whips).
# Usage: bash build/assemble_real_v5.sh
set -euo pipefail
P="$(cd "$(dirname "$0")/.." && pwd)"
ENC=(-c:v libx264 -preset slow -crf 12 -pix_fmt yuv420p -r 30 -movflags +faststart)
OUT="$P/preview/REAL-athlete_cut_v5-fullbleed_pop_1080x1920_30fps.mp4"
ffmpeg -v error -y \
  -i "$P/v5/picture_F000-209.mp4" \
  -loop 1 -framerate 30 -i "$P/cards_v3/title_chasing-greatness_italic_WHITE_overlay.png" \
  -framerate 30 -start_number 180 -i "$P/seq_v5/f%04d.png" \
  -framerate 30 -start_number 210 -i "$P/seq_v5/f%04d.png" \
  -i "$P/audio/v4/mix_boltaudio_12s.wav" \
  -filter_complex "[0:v]format=yuv420p,setsar=1[pic];\
[1:v]format=rgba,trim=end_frame=180,setpts=PTS-STARTPTS[tw];\
[2:v]format=rgba,trim=end_frame=30,setpts=PTS-STARTPTS+6/TB[ho];\
[pic][tw]overlay=0:0:eof_action=pass[p1];[p1][ho]overlay=0:0:eof_action=pass,format=yuv420p,setsar=1,trim=end_frame=210[a];\
[3:v]trim=end_frame=150,setpts=PTS-STARTPTS,format=yuv420p,setsar=1[c];[a][c]concat=n=2:v=1:a=0[v]" \
  -map "[v]" -map 4:a -frames:v 360 "${ENC[@]}" -c:a aac -b:a 256k -t 12 "$OUT"
echo "$OUT"
