#!/usr/bin/env bash
# ultron regate 9: the four st-autosend suites, -I -B, on one interpreter. Read-only harness.
# usage: bash suites9.sh <tag> <python exe> [extra py args]   (run from the repo root)
S="$(cd "$(dirname "$0")" && pwd)"
TAG="$1"; shift
H="$S/../ultron8/run_suite8.py"
for m in test_regate8 test_regate7 test_regate6_origin test_st_autosend; do
  t0=$(date +%s)
  "$@" -I -B "$H" . "$m" > "$S/${TAG}_${m}.log" 2>&1
  rc=$?
  echo "$TAG $m rc=$rc $(( $(date +%s) - t0 ))s :: $(grep -E '^(Ran|OK|FAILED)' "$S/${TAG}_${m}.log" | tr '\n' ' ')" >> "$S/suites9.out"
done
echo "$TAG DONE" >> "$S/suites9.out"
