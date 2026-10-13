#!/bin/sh
# Usage: sh w3probe.sh URL [URL...] -> saves each page to w3/, prints size, emails (incl. CF-decoded), and team/bio-ish links
W='C:/Users/lionelke/Downloads/JARVIS/runtime/overnight/2026-10-12/work/network/w3'
N='C:/Users/lionelke/Downloads/JARVIS/runtime/overnight/2026-10-12/work/network'
mkdir -p "$W"
for u in "$@"; do
  f="$W/$(printf '%s' "$u" | md5sum | cut -c1-10).html"
  curl -sL -m 25 -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64)" "$u" -o "$f"
  echo "=== $u -> $f ($(wc -c < "$f") bytes)"
  python -I "$N/html2txt.py" "$f" "" 0 | head -3 | cut -c1-1500
  grep -oiE 'href="[^"]*(team|people|staff|bio|professional|contact|about|leader|trading|capital-markets|fixed-income|sales)[^"]*"' "$f" | sort -u | head -25
done
