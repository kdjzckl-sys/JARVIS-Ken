#!/bin/sh
# Usage: sh grab.sh name url [name url ...]  -> saves raw/<name>.html, prints status + interesting links
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
D="$(dirname "$0")/raw"
mkdir -p "$D"
while [ $# -ge 2 ]; do
  n="$1"; u="$2"; shift 2
  code=$(curl -sL -m 25 -A "$UA" -o "$D/$n.html" -w '%{http_code}' "$u")
  sz=$(wc -c < "$D/$n.html")
  echo "### $n $code $sz $u"
  grep -oi 'href="[^"]*\(team\|people\|professional\|transaction\|deal\|news\|press\|tombstone\|about\|contact\|leadership\)[^"]*"' "$D/$n.html" | sort -u | head -25
  grep -o 'tel:[^"]*' "$D/$n.html" | sort -u | head -3
done
