#!/usr/bin/env bash
# REAL-athlete cut: Kenneth's footage (build/real.py) + the shared cards/end card + Bolt morph (seq_real).
# Audio = the SFX stem ONLY. The screen recording's own audio is never an input here, and there is no
# music bed: Kenneth adds the trymira_ original audio in the Instagram app (drop on 7.00s).
# Run after real.py and `VARIANT=real FREEZE_STILL=<frames_real/sprint/hold_12.png> node build/cards.mjs`.
set -euo pipefail
P="$(cd "$(dirname "$0")/.." && pwd)"
ENC=(-c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -r 30 -movflags +faststart)
mkdir -p "$P/preview"

ffmpeg -v error -y -framerate 30 -start_number 285 -i "$P/seq_real/f%04d.png" -frames:v 15 "${ENC[@]}" \
  "$P/cards/morph_freeze-to-figure_F285-299_15f_REAL-BOLT.mp4"

ffmpeg -v error -y \
  -i "$P/treated/REAL_basketball_60f_30fps.mp4" -i "$P/treated/REAL_tennis_60f_30fps.mp4" \
  -i "$P/treated/REAL_sprint_60f_30fps.mp4" -i "$P/treated/REAL_freeze_F180-209_30f.mp4" \
  -loop 1 -framerate 30 -i "$P/cards/title_chasing-greatness_overlay.png" \
  -framerate 30 -start_number 210 -i "$P/seq/f%04d.png" \
  -framerate 30 -start_number 285 -i "$P/seq_real/f%04d.png" \
  -framerate 30 -start_number 300 -i "$P/seq/f%04d.png" \
  -i "$P/audio/sfx_stem_BAKE_12s.wav" \
  -filter_complex "[0:v][1:v][2:v][3:v]concat=n=4:v=1:a=0,format=yuv420p,setsar=1[pic];\
[4:v]format=rgba,trim=end_frame=210,fade=t=out:st=6.6667:d=0.3333:alpha=1[t];\
[pic][t]overlay=0:0:shortest=1,format=yuv420p,setsar=1[a];\
[5:v]trim=end_frame=75,format=yuv420p,setsar=1[c1];[6:v]trim=end_frame=15,format=yuv420p,setsar=1[c2];\
[7:v]trim=end_frame=60,format=yuv420p,setsar=1[c3];\
[a][c1][c2][c3]concat=n=4:v=1:a=0[v]" \
  -map "[v]" -map 8:a -frames:v 360 "${ENC[@]}" -c:a aac -b:a 256k -t 12 \
  "$P/preview/REAL-athlete_cut_SFX-baked_1080x1920_30fps.mp4"
echo done
