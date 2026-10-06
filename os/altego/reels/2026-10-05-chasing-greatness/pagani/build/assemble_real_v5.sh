#!/usr/bin/env bash
# REAL-athlete cut v5, two passes (a one-pass graph with a -loop 1 still deadlocked on 2026-10-06):
#  1) head F0-F209 = v5 picture + white title (F0-F179) + cards_v5 handoff overlay (F180-F209: slow paper
#     dissolve, title white -> ink)
#  2) head + cards_v5 F210-F359 (pop card, "Link in bio") + v4 audio (whips) -> preview
# Usage: bash build/assemble_real_v5.sh
set -euo pipefail
P="$(cd "$(dirname "$0")/.." && pwd)"
ENC=(-c:v libx264 -preset slow -crf 12 -pix_fmt yuv420p -r 30)
HEAD="$P/v5/head_F000-209.mp4"
OUT="$P/preview/REAL-athlete_cut_v5-fullbleed_pop_1080x1920_30fps.mp4"
ffmpeg -v error -y -i "$P/v5/picture_F000-209.mp4" -i "$P/cards_v3/title_chasing-greatness_italic_WHITE_overlay.png" \
  -framerate 30 -start_number 180 -i "$P/seq_v5_handoff/f%04d.png" -filter_complex \
  "[1:v]format=rgba,loop=loop=179:size=1:start=0,setpts=N/30/TB[tw];[2:v]trim=end_frame=30,setpts=N/30/TB,format=rgba,tpad=start=180:color=0x00000000,setpts=N/30/TB[ho];[0:v]setpts=N/30/TB[pic];[pic][tw]overlay=0:0:eof_action=pass[p1];[p1][ho]overlay=0:0:eof_action=pass,format=yuv420p,setsar=1[v]"   -map "[v]" -frames:v 210 "${ENC[@]}" "$HEAD"
ffmpeg -v error -y -i "$HEAD" -framerate 30 -start_number 210 -i "$P/seq_v5/f%04d.png" -i "$P/audio/v4/mix_boltaudio_12s.wav" \
  -filter_complex "[0:v]setsar=1,format=yuv420p[a];[1:v]setsar=1,format=yuv420p[c];[a][c]concat=n=2:v=1:a=0[v]" \
  -map "[v]" -map 2:a -frames:v 360 "${ENC[@]}" -movflags +faststart -c:a aac -b:a 256k -t 12 "$OUT"
echo "$OUT"
