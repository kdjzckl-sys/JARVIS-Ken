#!/usr/bin/env bash
# Usage: bash w6bdeep.sh URL... : home -> team pages -> person pages; prints pages with trader word, plus own-domain emails
D=C:/Users/lionelke/Downloads/JARVIS/runtime/overnight/2026-10-12/work/network/w7a
mkdir -p $D
A="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
GEN='^(info|contact|clientservice|clientservices|marketing|careers|hr|compliance|ir|trading|operations|ops|admin|sales|name|user)@'
for u in "$@"; do
 (
  h=$(echo "$u" | sed -E 's#https?://##; s#/.*##; s#^www[.]##')
  base=$(echo "$u" | cut -d/ -f1-3)
  f=$D/$h.home.html; curl -skL -m 20 -A "$A" "$u" -o "$f"
  abs(){ while read l; do case "$l" in http*) echo "$l";; /*) echo "$base$l";; *) echo "$base/$l";; esac; done | grep -F "$h" | sort -u; }
  teams=$( (echo "$u"; grep -oiE 'href="[^"#]*(team|people|professional|leadership|staff|who-we-are|bios|our-firm|about|advisors|meet)[^"]*"' "$f" | sed -E 's/href="//; s/"$//' | grep -viE 'privacy|\.pdf|wp-content|login|\.css|\.js' | abs) | sort -u | head -6)
  i=0; tot=0; hits=""
  for t in $teams; do
    i=$((i+1)); g=$D/$h.t$i.html; if [ "$t" = "$u" ]; then cp "$f" "$g"; else curl -skL -m 20 -A "$A" "$t" -o "$g"; fi
    e=$(grep -oiE "[a-z0-9._-]+@$h" "$g" | grep -viE "$GEN" | sort -u | wc -l)
    cf=$(grep -oi 'cfemail' "$g" | wc -l)
    nt=$(grep -oi 'trader' "$g" | wc -l)
    if [ $nt -gt 0 ] || [ $e -gt 0 ] || [ $cf -gt 0 ]; then hits="$hits
   T$i trad=$nt em=$e cf=$cf $t"; fi
    for p in $(grep -oiE 'href="[^"#?]*/(team|people|our-team|our-people|professionals|bio|bios|staff|leadership|team-members|person)/[a-z0-9-]+/?"' "$g" | sed -E 's/href="//; s/"$//' | abs | head -30); do
      tot=$((tot+1)); pf=$D/$h.p$tot.html; curl -skL -m 15 -A "$A" "$p" -o "$pf"
      tr=$(grep -oiE 'trader|head of trading|trading desk' "$pf" | wc -l)
      pe=$(grep -oiE "[a-z0-9._-]+@$h" "$pf" | grep -viE "$GEN" | sort -u | paste -sd' ')
      pc=$(grep -oi 'cfemail' "$pf" | wc -l)
      if [ $tr -gt 0 ]; then hits="$hits
   P trad=$tr em=[$pe] cf=$pc $p"; fi
    done
  done
  echo "== $h teams=$i persons=$tot$hits"
 ) &
done
wait
