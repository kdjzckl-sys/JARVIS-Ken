#!/usr/bin/env bash
D=C:/Users/lionelke/Downloads/JARVIS/runtime/overnight/2026-10-12/work/network/w5a
A="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
P=$1; shift
i=0
for u in "$@"; do
  i=$((i+1))
  (
    f=$D/${P}_$i.html
    code=$(curl -skL -m 25 -A "$A" "$u" -o "$f" -w '%{http_code}' 2>/dev/null)
    if [ -f "$f" ]; then
      s=$(wc -c < "$f")
      m=$(grep -oiE 'mailto:[^"?]+' "$f" | sort -u | wc -l)
      c=$(grep -oiE 'cfemail|email-protection#' "$f" | wc -l)
      t=$(grep -oiE '<title>[^<]{0,60}' "$f" | head -1)
    else
      s=0; m=0; c=0; t="(no response)"
    fi
    echo "== ${P}_$i code=$code size=$s mailto=$m cf=$c $t :: $u"
  ) &
done
wait
