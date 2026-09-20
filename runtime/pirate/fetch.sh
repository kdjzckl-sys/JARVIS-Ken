#!/bin/bash
u="$1"
f="news/$(echo "$u" | sed 's|https://www.shu.edu/||; s|/|__|g')"
[ -s "$f" ] && exit 0
curl -sL -m 25 -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/128.0 Safari/537.36" "$u" -o "$f"
