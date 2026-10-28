#!/usr/bin/env bash
# E1 (rebuild 2026-10-28) round 2, after 674916f (prior mode + R3 FINAL copy): guest-flow (networkidle
# flake fixed) and e2e chromium. Same gating as e1-suite.sh: lock free/stale/ours + RAM floor per test.
J=/c/Users/lionelke/Downloads/JARVIS
L=$J/os/altego/rebuild-2026-10-28/heavy.lock
OUT=${TEMP:-/tmp}
wait_turn() {
  for i in $(seq 1 240); do
    if [ ! -f "$L" ] || [ $(( $(date +%s) - $(stat -c %Y "$L") )) -gt 1200 ] || grep -q '^E1 ' "$L"; then
      if python $J/bin/agents/ram-floor.py --check >/dev/null 2>&1; then echo "E1 $(date -Iseconds)" > "$L"; return 0; fi
    fi
    sleep 10
  done
  return 1
}
run() {
  name=$1; shift
  if ! wait_turn; then echo "$name: SKIPPED (no RAM/lock window in 40 min)"; return; fi
  ( cd $J && timeout 1200 "$@" ) > "$OUT/e1-$name.log" 2>&1
  code=$?
  rm -f "$L"
  echo "$name: exit $code | PASS $(grep -c '^PASS' "$OUT/e1-$name.log") FAIL $(grep -c '^FAIL' "$OUT/e1-$name.log")"
  grep -E '^FAIL|^flow|BIRTH_FIRST|REACHED|STUCK|^REVEAL|VIEW_REPORT|SAVE_GATE|ERRORS|Error' "$OUT/e1-$name.log" | head -14
}
run guest-flow2 node os/altego/beta-launch/guest-flow.mjs http://localhost:3077
run e2e-chromium-prior node os/altego/beta-launch/e2e-intake.mjs http://localhost:3077 chromium
echo SUITE2 DONE
