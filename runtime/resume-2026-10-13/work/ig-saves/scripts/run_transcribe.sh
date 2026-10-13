#!/bin/bash
cd "$(dirname "$0")/.."
for i in 1 2 3 4; do
  f=$(powershell -NoProfile -Command "[math]::Round((Get-PSDrive C).Free/1GB,2)")
  r=$(powershell -NoProfile -Command "[int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1KB)")
  if py -I -c "import sys; sys.exit(0 if float('$f')>=2 and int('$r')>=1200 else 1)"; then
    echo "gate ok C=$f RAM=$r"
    ../../../../jarvis-voice/.venv/Scripts/python.exe -I scripts/transcribe.py data/media/andy_quiz data/media/andy_archetype data/media/aiden_d72 data/media/aiden_d78 data/media/udit_18
    rm -f data/media/*/a.wav
    echo TRANSCRIBE_DONE; exit 0
  fi
  echo "gate wait C=$f RAM=$r ($i)"; [ $i -lt 4 ] && sleep 120
done
echo TRANSCRIBE_SKIPPED_GATE
