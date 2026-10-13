#!/bin/bash
# sequential: one yt-dlp at a time, account by account
cd "$(dirname "$0")/.."
while read -r h codes; do
  urls=""
  for c in $codes; do urls="$urls https://www.instagram.com/reel/$c/"; done
  echo "=== $h"
  BATCH=1 py -I scripts/igmeta.py "data/ig_${h}.jsonl" $urls
  sleep 15
done < data/grid_urls.txt
echo GRIDS_DONE
