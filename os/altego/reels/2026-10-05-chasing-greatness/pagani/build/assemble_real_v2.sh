#!/usr/bin/env bash
# REAL-athlete cut v2 "editorial": natural desaturated grade, true-italic title, light cards + white end card.
# Grid, holds, slots and the SFX stem are identical to v1. Audio = SFX stem ONLY (no recording audio, no bed).
# Run after real_v2.py and `FREEZE_STILL=<abs>/frames_real_v2/sprint/hold_12.png node build/cards_v2.mjs`.
set -euo pipefail
P="$(cd "$(dirname "$0")/.." && pwd)"
ENC=(-c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -r 30 -movflags +faststart)

# Title: white over the footage F0-F194; at the F195 drop to paper it flips to ink, then fades out F200-F209.
ffmpeg -v error -y \
  -i "$P/treated/REAL_v2_basketball_60f_30fps.mp4" -i "$P/treated/REAL_v2_tennis_60f_30fps.mp4" \
  -i "$P/treated/REAL_v2_sprint_60f_30fps.mp4" -i "$P/treated/REAL_v2_freeze_F180-209_30f.mp4" \
  -loop 1 -framerate 30 -i "$P/cards_v2/title_chasing-greatness_italic_WHITE_overlay.png" \
  -loop 1 -framerate 30 -i "$P/cards_v2/title_chasing-greatness_italic_INK_overlay.png" \
  -framerate 30 -start_number 210 -i "$P/seq_v2/f%04d.png" \
  -i "$P/audio/sfx_stem_BAKE_12s.wav" \
  -filter_complex "[0:v][1:v][2:v][3:v]concat=n=4:v=1:a=0,format=yuv420p,setsar=1[pic];\
[4:v]format=rgba,trim=end_frame=195,setpts=PTS-STARTPTS[tw];\
[5:v]format=rgba,trim=start_frame=195:end_frame=210,setpts=PTS-STARTPTS,fade=t=out:st=0.1667:d=0.3333:alpha=1,setpts=PTS+6.5/TB[ti];\
[pic][tw]overlay=0:0:eof_action=pass[p1];[p1][ti]overlay=0:0:eof_action=pass,format=yuv420p,setsar=1,trim=end_frame=210[a];\
[6:v]trim=end_frame=150,format=yuv420p,setsar=1[c];[a][c]concat=n=2:v=1:a=0[v]" \
  -map "[v]" -map 7:a -frames:v 360 "${ENC[@]}" -c:a aac -b:a 256k -t 12 \
  "$P/preview/REAL-athlete_cut_v2-editorial_1080x1920_30fps.mp4"

ffmpeg -v error -y -framerate 30 -start_number 285 -i "$P/seq_v2/f%04d.png" -frames:v 15 "${ENC[@]}" "$P/cards_v2/morph_bolt-to-black-figure_F285-299_15f_LIGHT.mp4"
ffmpeg -v error -y -framerate 30 -start_number 300 -i "$P/seq_v2/f%04d.png" -frames:v 60 "${ENC[@]}" "$P/cards_v2/endcard_LIGHT_F300-359_60f.mp4"
echo done
