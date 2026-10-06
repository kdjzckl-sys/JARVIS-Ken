#!/usr/bin/env bash
# Encode the card-section clips and the FALLBACK (licensed-stock) cut of the whole 360-frame reel.
# Run after treat.py, cards.mjs and mix.py:
#   bash os/altego/reels/2026-10-05-chasing-greatness/pagani/build/assemble.sh
# Outputs in preview/: the FALLBACK cut with SFX baked (the export shape Kenneth asked for) and a
# second copy with the royalty-free bed too. Nothing here is posted by an agent.
set -euo pipefail
P="$(cd "$(dirname "$0")/.." && pwd)"
ENC=(-c:v libx264 -preset slow -crf 14 -pix_fmt yuv420p -r 30 -movflags +faststart)
mkdir -p "$P/preview"
rm -f "$P/cards/leap_F285-299_15f.mp4"   # superseded: no leap shot (Kenneth, 2026-10-05)

seq_clip () {  # $1 first frame, $2 count, $3 out
  ffmpeg -v error -y -framerate 30 -start_number "$1" -i "$P/seq/f%04d.png" -frames:v "$2" "${ENC[@]}" "$3"
}
seq_clip 210 75 "$P/cards/chase-your-own-greatness_F210-284_75f.mp4"
seq_clip 285 15 "$P/cards/morph_freeze-to-figure_F285-299_15f_STOCK-FREEZE.mp4"
seq_clip 300 60 "$P/cards/endcard_F300-359_60f.mp4"

# F0-F209: four treated clips, CHASING GREATNESS locked from F0, fading to 0 over F200-F209.
ffmpeg -v error -y \
  -i "$P/treated/basketball_60f_30fps.mp4" -i "$P/treated/tennis_60f_30fps.mp4" \
  -i "$P/treated/sprint_60f_30fps.mp4" -i "$P/treated/freeze_F180-209_30f.mp4" \
  -loop 1 -framerate 30 -i "$P/cards/title_chasing-greatness_overlay.png" \
  -filter_complex "[0:v][1:v][2:v][3:v]concat=n=4:v=1:a=0,format=yuv420p[pic];\
[4:v]format=rgba,trim=end_frame=210,fade=t=out:st=6.6667:d=0.3333:alpha=1[t];\
[pic][t]overlay=0:0:shortest=1,format=yuv420p[v]" \
  -map "[v]" -frames:v 210 "${ENC[@]}" "$P/preview/_part1.mp4"

ffmpeg -v error -y -i "$P/preview/_part1.mp4" -framerate 30 -start_number 210 -i "$P/seq/f%04d.png" \
  -filter_complex "[1:v]trim=end_frame=150,format=yuv420p,setsar=1[b];[0:v]setsar=1[a];[a][b]concat=n=2:v=1:a=0[v]" \
  -map "[v]" -frames:v 360 "${ENC[@]}" "$P/preview/_picture.mp4"

ffmpeg -v error -y -i "$P/preview/_picture.mp4" -i "$P/audio/sfx_stem_BAKE_12s.wav" -map 0:v -map 1:a \
  -c:v copy -c:a aac -b:a 256k -shortest "$P/preview/FALLBACK-stock_cut_SFX-baked_1080x1920_30fps.mp4"
ffmpeg -v error -y -i "$P/preview/_picture.mp4" -i "$P/audio/mix_FALLBACK_sfx+bed_12s.wav" -map 0:v -map 1:a \
  -c:v copy -c:a aac -b:a 256k -shortest "$P/preview/FALLBACK-stock_cut_SFX+bed_1080x1920_30fps.mp4"
rm -f "$P/preview/_part1.mp4" "$P/preview/_picture.mp4" "$P/preview/animatic_SILENT_reference_1080x1920_30fps_360f.mp4"
echo "done"
