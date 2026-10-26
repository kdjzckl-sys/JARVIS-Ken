#!/usr/bin/env bash
# Builds one 9:16 side-by-side preview per lane from the Mixkit candidates.
# Each tile: 5s segment, 405x720 crop at a hand-picked x offset, scaled to 360x640.
set -e
cd "$(dirname "$0")"
mkdir -p previews

tile() { # id start x out
  ffmpeg -loglevel error -y -ss "$2" -t 5 -i "src/mixkit-$1-720.mp4" \
    -vf "crop=405:720:$3:0,scale=360:640,setsar=1,fps=30" -an -c:v libx264 -crf 18 -pix_fmt yuv420p "$4"
}

lane() { # out t1 t2 t3
  ffmpeg -loglevel error -y -i "$2" -i "$3" -i "$4" -filter_complex "[0][1][2]hstack=inputs=3" \
    -c:v libx264 -crf 18 -pix_fmt yuv420p "$1"
}

# R1 Hero: 588 (blocks -> burst at lens) | 8983 (golden, two runners) | 587 (runner charges lens)
tile 588 7.5 437 previews/t-588.mp4
tile 8983 13.0 330 previews/t-8983.mp4
tile 587 6.5 437 previews/t-587.mp4
lane previews/R1-hero_588_8983_587.mp4 previews/t-588.mp4 previews/t-8983.mp4 previews/t-587.mp4

# R2 Warrior: 23657 (silhouette press) | 48167 (bright full deadlift) | 47891 (grip close-up)
tile 23657 2.0 437 previews/t-23657.mp4
tile 48167 2.5 420 previews/t-48167.mp4
tile 47891 1.0 560 previews/t-47891.mp4
lane previews/R2-warrior_23657_48167_47891.mp4 previews/t-23657.mp4 previews/t-48167.mp4 previews/t-47891.mp4

# R3 Lover: 31406 (texting, hand to head) | 31405 (texting by window) | 31409 (phone + coffee)
tile 31406 3.0 140 previews/t-31406.mp4
tile 31405 2.0 280 previews/t-31405.mp4
tile 31409 0.0 437 previews/t-31409.mp4
lane previews/R3-lover_31406_31405_31409.mp4 previews/t-31406.mp4 previews/t-31405.mp4 previews/t-31409.mp4

rm -f previews/t-*.mp4
ls -la previews
