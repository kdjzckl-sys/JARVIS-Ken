#!/usr/bin/env bash
# Usage: bash w6bcrawl.sh URL... : home + team-ish links depth1; counts trader, own-domain emails, mailto, cf, data-email
D=C:/Users/lionelke/Downloads/JARVIS/runtime/overnight/2026-10-12/work/network/w6b
A="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
cnt(){ g=$1; h=$2; echo "trad=$(grep -oi 'trad' "$g"|wc -l) em=$(grep -oiE "[a-z0-9._-]+@$h" "$g"|sort -u|wc -l) mt=$(grep -oiE 'mailto:[^"?]+' "$g"|sort -u|wc -l) cf=$(grep -oi 'cfemail' "$g"|wc -l) de=$(grep -oi 'data-email' "$g"|wc -l) sz=$(wc -c <"$g")"; }
for u in "$@"; do
 (
  h=$(echo "$u" | sed -E 's#https?://##; s#/.*##; s#^www[.]##')
  f=$D/$h.home.html
  curl -skL -m 20 -A "$A" "$u" -o "$f"
  base=$(echo "$u" | cut -d/ -f1-3)
  links=$(grep -oiE 'href="[^"#]*(team|people|professional|leadership|our-firm|about|staff|who-we-are|bios|trading|management|firm)[^"]*"' "$f" 2>/dev/null | sed -E 's/href="//; s/"$//' | grep -viE 'privacy|\.pdf|wp-content|login|feed|xml|\.css|\.js' | sort -u | head -9)
  out="== $h home $(cnt $f $h 2>/dev/null)"
  i=0
  for l in $links; do
    case "$l" in http*) ;; /*) l="$base$l";; *) l="$base/$l";; esac
    case "$l" in *"$h"*) ;; *) continue;; esac
    i=$((i+1)); g=$D/$h.$i.html
    curl -skL -m 20 -A "$A" "$l" -o "$g"
    out="$out
   $i $(cnt $g $h) $l"
  done
  echo "$out"
 ) &
done
wait
