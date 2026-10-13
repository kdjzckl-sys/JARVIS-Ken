#!/bin/sh
# usage: steq_probe.sh URL... ; fetches each in parallel, reports status, size, emails, people-ish links
D=C:/Users/lionelke/Downloads/JARVIS/runtime/overnight/2026-10-12/work/network/steq_dl
mkdir -p $D
i=0
for u in "$@"; do
  i=$((i+1))
  ( r=$(curl -sL -A 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36' --max-time 20 -w '%{http_code} %{url_effective}' "$u" -o $D/probe_$i.html)
    e=$(grep -oiE '[a-z0-9._-]+@[a-z0-9.-]+\.(com|net|org|edu)|data-cfemail' $D/probe_$i.html 2>/dev/null | grep -viE 'sentry|wixpress|example' | sort -u | head -12 | tr '\n' ' ')
    l=$(grep -oiE 'href="[^"]*(team|people|bio|professional|leadership|staff|our-firm|about)[^"]*"' $D/probe_$i.html 2>/dev/null | sort -u | head -8 | tr '\n' ' ')
    echo "[$i] $u -> $r | size=$(wc -c < $D/probe_$i.html 2>/dev/null) | EMAILS: $e | LINKS: $l" ) &
done
wait
