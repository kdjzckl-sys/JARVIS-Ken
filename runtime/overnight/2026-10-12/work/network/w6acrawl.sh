#!/usr/bin/env bash
# Usage: bash w5bcrawl.sh URL...  : fetch homepage, follow team-ish links (depth 1), report mailto/cf/trader counts
D=C:/Users/lionelke/Downloads/JARVIS/runtime/overnight/2026-10-12/work/network/w6a
A="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
for u in "$@"; do
 (
  h=$(echo "$u" | sed -E 's#https?://##; s#/.*##; s#^www[.]##')
  f=$D/$h.home.html
  curl -skL --doh-url https://cloudflare-dns.com/dns-query -m 20 -A "$A" "$u" -o "$f"
  base=$(echo "$u" | sed -E 's#^(https?://[^/]+).*$#&#' | cut -d/ -f1-3)
  links=$(grep -oiE 'href="[^"#]*(team|people|professional|leadership|our-firm|about|staff|who-we-are|bios|trading|investment-team|our-team)[^"]*"' "$f" 2>/dev/null | sed -E 's/href="//; s/"$//' | sort -u | head -10)
  out="== $h home=$(wc -c <"$f" 2>/dev/null) trad=$(grep -oi 'trader' "$f" 2>/dev/null|wc -l) mail=$(grep -oiE 'mailto:[^"?]+' "$f" 2>/dev/null|sort -u|wc -l)"
  i=0
  for l in $links; do
    case "$l" in http*) ;; /*) l="$base$l";; *) l="$base/$l";; esac
    case "$l" in *"$h"*) ;; *) continue;; esac
    i=$((i+1)); g=$D/$h.$i.html
    curl -skL --doh-url https://cloudflare-dns.com/dns-query -m 20 -A "$A" "$l" -o "$g"
    out="$out
   $i trad=$(grep -oi 'trader' "$g"|wc -l) mail=$(grep -oiE 'mailto:[^"?]+' "$g"|sort -u|wc -l) cf=$(grep -oi cfemail "$g"|wc -l) de=$(grep -oi data-email "$g"|wc -l) at=$(grep -oiE "[a-z0-9._-]+@[a-z0-9.-]+[.](com|net)" "$g"|sort -u|wc -l) $l"
  done
  echo "$out"
 ) &
done
wait
