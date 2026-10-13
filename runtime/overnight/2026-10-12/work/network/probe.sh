#!/usr/bin/env bash
# Usage: bash probe.sh PREFIX URL [URL ...]
# Fetches each URL in parallel into st-fi-raw/PREFIX_N.html and prints size, email counts, title.
D=C:/Users/lionelke/Downloads/JARVIS/runtime/overnight/2026-10-12/work/network/st-fi-raw
A="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
P=$1; shift
i=0
for u in "$@"; do
  i=$((i+1))
  (
    f=$D/${P}_$i.html
    curl -sL -m 20 -A "$A" "$u" -o "$f" 2>/dev/null
    if [ -f "$f" ]; then
      s=$(wc -c < "$f")
      m=$(grep -oiE 'mailto:[^"?]+' "$f" | sort -u | wc -l)
      c=$(grep -oiE 'cfemail|email-protection#' "$f" | wc -l)
      t=$(grep -oiE '<title>[^<]{0,60}' "$f" | head -1)
    else
      s=0; m=0; c=0; t="(no response)"
    fi
    echo "== ${P}_$i size=$s mailto=$m cf=$c $t :: $u"
  ) &
done
wait
