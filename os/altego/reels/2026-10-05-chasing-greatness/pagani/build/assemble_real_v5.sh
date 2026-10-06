#!/usr/bin/env bash
# REAL-athlete cut v5/v6 (V6=1: cursive title overlay + Michroma cards from cards_v6.mjs) (no alpha overlays: transparent-PNG overlays dropped 3-8 frames here on 2026-10-06):
#  1) head F0-F179 = v5 picture + white "Chasing Greatness" title
#  2) head + seq_v5 F180-F359 (opaque: slow paper dissolve over the Bolt frames, pop card, "Link in bio")
#     + v4 audio (whips) -> preview
# Rebuild: python build/real_v5.py && extract v5/frames F180-209 && FREEZE_STILL=<v5 F209 png> node build/cards_v5.mjs
#          && bash build/assemble_real_v5.sh
set -euo pipefail
P="$(cd "$(dirname "$0")/.." && pwd)"
ENC=(-c:v libx264 -preset slow -crf 12 -pix_fmt yuv420p -r 30)
# CUTS=hard: v5_hard picture (no whips/punches) + v3 Bolt-audio mix (no whooshes). F180-F359 are shared.
if [ "${CUTS:-}" = hard ]; then PIC="$P/v5_hard"; AUD="$P/audio/mix_boltaudio_12s.wav"; NAME=hardcuts
else PIC="$P/v5"; AUD="$P/audio/v4/mix_boltaudio_12s.wav"; NAME=pop; fi
TITLE="$P/cards_v3/title_chasing-greatness_italic_WHITE_overlay.png"; SEQ="$P/seq_v5"; VER=v5
if [ "${V6:-}" = 1 ]; then TITLE="$(ls "$P"/cards_v6/title_script-*_WHITE_overlay.png | head -1)"; SEQ="$P/seq_v6"; VER=v6; fi
HEAD="$PIC/head_${VER}_F000-179.mp4"
OUT="$P/preview/REAL-athlete_cut_${VER}-fullbleed_${NAME}_1080x1920_30fps.mp4"
ffmpeg -v error -y -i "$PIC/picture_F000-209.mp4" -i "$TITLE" \
  -filter_complex "[1:v]format=rgba,loop=loop=179:size=1:start=0,setpts=N/30/TB[tw];[0:v]setpts=N/30/TB[pic];\
[pic][tw]overlay=0:0:eof_action=pass,format=yuv420p,setsar=1[v]" -map "[v]" -frames:v 180 "${ENC[@]}" "$HEAD"
ffmpeg -v error -y -i "$HEAD" -framerate 30 -start_number 180 -i "$SEQ/f%04d.png" -i "$AUD" \
  -filter_complex "[0:v]setsar=1,format=yuv420p[a];[1:v]setsar=1,format=yuv420p[c];[a][c]concat=n=2:v=1:a=0[v]" \
  -map "[v]" -map 2:a -frames:v 360 "${ENC[@]}" -movflags +faststart -c:a aac -b:a 256k -t 12 "$OUT"
echo "$OUT"
