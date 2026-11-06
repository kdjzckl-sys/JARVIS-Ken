"""Engineering Bench preflight. Class C, no model.

One question before ANVIL launches the forge-eng-bench workflow: can this box take a fan-out right
now without making localhost lag? It reads the SAME numbers the rest of the fleet gates on, so it
can never disagree with them:

  free RAM  keeper.free_mb() vs bin/agents/ram-floor.json  (the floor the Agent|Workflow hook enforces)
  commit    handoff.commit_pct() vs handoff.WARN_COMMIT / DANGER_COMMIT (88 / 93)
  C: free   the pagefile is system-managed and grows INTO free disk; with ~0 free it can't (10-28)
  cockpit   GET http://127.0.0.1:3001/api/status twice: cold (may page the process back in), then warm.
            SLO: warm < 1000 ms. On 2026-11-06 it took 20-45 s cold while Windows had trimmed the
            cockpit to a 40 MB working set, and 787 ms once warm.

    py -3 -I os/forge/bench/preflight.py             # table; exit 0 GO / 3 DEGRADED / 4 HOLD
    py -3 -I os/forge/bench/preflight.py --json      # one JSON object: what ANVIL passes as args.preflight
    py -3 -I os/forge/bench/preflight.py --no-probe  # box numbers only, no HTTP

Verdicts:
  HOLD      free RAM under the floor, commit >= 93 %, or C: under 1 GB. Do not launch. (exit 4, as route.py)
  DEGRADED  the box can run it, but the cockpit misses its SLO or didn't answer. Concurrency 1, and the
            slow cockpit is itself a finding. (exit 3)
  GO        concurrency 1, 2 or 4 by headroom. (exit 0)

The hook in bin/agents/ram-floor.py gates the Workflow LAUNCH on free RAM only, and its own docstring
leaves open whether agents launched inside a running workflow pass through it. That is why this exists:
the concurrency number is enforced inside the workflow by its own limiter.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import shutil
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "keeper"))   # -I drops the script dir; keeper/handoff live here
import keeper    # noqa: E402  free_mb(), revive_mb() (reads bin/agents/ram-floor.json)
import handoff   # noqa: E402  commit_pct(), WARN_COMMIT, DANGER_COMMIT

COCKPIT_URL = "http://127.0.0.1:3001/api/status"
SLO_MS = 1000
DISK_HOLD_MB, DISK_LOW_MB, DISK_OK_MB = 1024, 3072, 5120
EXIT = {"GO": 0, "DEGRADED": 3, "HOLD": 4}


def decide(free: int, floor: int, commit: float, disk: int, warm_ms: int | None) -> tuple[str, int, list[str]]:
    """Pure: numbers in, (verdict, concurrency, reasons) out. warm_ms None = not probed, -1 = no answer."""
    reasons: list[str] = []
    if free < floor:
        reasons.append("free RAM %d MB < floor %d MB (bin/agents/ram-floor.json)" % (free, floor))
    if commit >= handoff.DANGER_COMMIT:
        reasons.append("commit %.0f%% >= %d%%: the fleet starts dying here" % (commit, handoff.DANGER_COMMIT))
    if disk < DISK_HOLD_MB:
        reasons.append("C: %d MB free < %d MB: the pagefile can't grow into it" % (disk, DISK_HOLD_MB))
    if reasons:
        return "HOLD", 0, reasons

    if free >= floor + 2000 and commit < 80 and disk >= DISK_OK_MB:
        conc = 4
    elif free >= floor + 500 and commit < 85 and disk >= DISK_LOW_MB:
        conc = 2
    else:
        conc = 1
        reasons.append("thin headroom (free %d MB, commit %.0f%%, C: %d MB): one seat at a time"
                       % (free, commit, disk))
    if commit >= handoff.WARN_COMMIT:
        reasons.append("commit >= %d%%: the catchup shepherd stops releasing missed tasks here"
                       % handoff.WARN_COMMIT)

    verdict = "GO"
    if warm_ms is not None:
        if warm_ms < 0:
            verdict, conc = "DEGRADED", 1
            reasons.append("cockpit did not answer %s" % COCKPIT_URL)
        elif warm_ms > SLO_MS:
            verdict, conc = "DEGRADED", 1
            reasons.append("cockpit warm %d ms > SLO %d ms" % (warm_ms, SLO_MS))
    return verdict, conc, reasons


def probe(url: str, timeout: float) -> dict:
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))   # never route localhost via a proxy
    t = time.perf_counter()
    try:
        with opener.open(url, timeout=timeout) as r:
            r.read()
            status = r.status
    except Exception as e:  # noqa: BLE001  any failure is "no answer", the type is the diagnosis
        return {"ms": -1, "status": 0, "error": type(e).__name__}
    return {"ms": int((time.perf_counter() - t) * 1000), "status": status}


def disk_free_mb() -> int:
    return int(shutil.disk_usage(os.environ.get("SystemDrive", "C:") + "\\").free // (1024 * 1024))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--json", action="store_true", help="print one JSON object")
    ap.add_argument("--no-probe", action="store_true", help="skip the cockpit HTTP probe")
    ap.add_argument("--url", default=COCKPIT_URL)
    ap.add_argument("--timeout", type=float, default=45.0, help="cold probe timeout, seconds")
    a = ap.parse_args()

    free, floor, commit, disk = keeper.free_mb(), keeper.revive_mb(), handoff.commit_pct(), disk_free_mb()
    cold = warm = None
    if not a.no_probe:
        cold = probe(a.url, a.timeout)
        warm = probe(a.url, 10.0)
    verdict, conc, reasons = decide(free, floor, commit, disk, None if warm is None else warm["ms"])

    out = {
        "verdict": verdict, "exit": EXIT[verdict], "concurrency": conc,
        "free_mb": free, "floor_mb": floor, "commit_pct": commit, "disk_free_mb": disk,
        "cockpit": {"url": a.url, "slo_ms": SLO_MS,
                    "cold_ms": -1 if cold is None else cold["ms"],
                    "warm_ms": -1 if warm is None else warm["ms"],
                    "probed": warm is not None},
        "reasons": reasons,
        "at": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
    }
    if a.json:
        print(json.dumps(out))
    else:
        print("ENGINEERING BENCH PREFLIGHT  %s" % out["at"])
        print("  verdict      %s  (concurrency %d, exit %d)" % (verdict, conc, out["exit"]))
        print("  free RAM     %d MB  (floor %d)" % (free, floor))
        print("  commit       %.1f%%  (warn %d, danger %d)" % (commit, handoff.WARN_COMMIT, handoff.DANGER_COMMIT))
        print("  C: free      %d MB  (hold < %d)" % (disk, DISK_HOLD_MB))
        if warm is not None:
            print("  cockpit      cold %s ms, warm %s ms  (SLO %d)" % (cold["ms"], warm["ms"], SLO_MS))
        for r in reasons:
            print("  - " + r)
    return out["exit"]


if __name__ == "__main__":
    sys.exit(main())
