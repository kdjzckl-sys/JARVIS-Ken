#!/usr/bin/env bash
# E1 (rebuild 2026-10-28): remaining browser regressions against the local E1 server (:3077),
# one at a time. Before each test: wait (max ~40 min) until the heavy lock is free or stale
# (>20 min) AND RAM clears the floor, then hold the lock only while that test runs.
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
  ( cd $J && timeout 900 "$@" ) > "$OUT/e1-$name.log" 2>&1
  code=$?
  rm -f "$L"
  echo "$name: exit $code | PASS $(grep -c '^PASS' "$OUT/e1-$name.log") FAIL $(grep -c '^FAIL' "$OUT/e1-$name.log")"
  grep -E '^FAIL|PIXEL-IDENTITY|passed|failed' "$OUT/e1-$name.log" | head -12
}
run guest-flow node os/altego/beta-launch/guest-flow.mjs http://localhost:3077
run shared-device node os/altego/beta-launch/shared-device.mjs http://localhost:3077
run card-pixel node os/altego/beta-launch/card-pixel-identity.mjs http://localhost:3077
echo SUITE DONE
