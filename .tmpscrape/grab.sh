#!/bin/sh
u="$1"; n=$(echo "$u" | md5sum | cut -c1-12)
[ -s pages/$n.html ] || curl -s --max-time 35 -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36" "$u" -o pages/$n.html
echo "$n $u" >> map.txt
