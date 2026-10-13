#!/bin/bash
# one download at a time; each video deleted right after analysis (breakdown.py removes v.mp4); gate on disk+RAM before each
cd "$(dirname "$0")/.."
gate() {
  for i in 1 2 3; do
    f=$(powershell -NoProfile -Command "[math]::Round((Get-PSDrive C).Free/1GB,2)")
    r=$(powershell -NoProfile -Command "[int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1KB)")
    if py -I -c "import sys; sys.exit(0 if float('$f')>=2 and int('$r')>=1200 else 1)"; then echo "gate ok C=$f RAM=$r"; return 0; fi
    echo "gate wait C=$f RAM=$r ($i/3)"; sleep 120
  done
  return 1
}
while read -r name code; do
  [ -z "$name" ] && continue
  if [ -f "data/media/$name/report.json" ]; then echo "skip $name"; continue; fi
  gate || { echo "GATE_FAIL at $name"; exit 3; }
  echo "=== $name $code"
  py -I scripts/breakdown.py "https://www.instagram.com/reel/$code/" "$name"
  rm -rf tmp/_MEI*
  sleep 8
done < data/breakdown_queue.txt
echo BREAKDOWNS_DONE
