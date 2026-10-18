"""Class C re-measure for the 2026-10-15 score-lane neutral-cwd change.

Usage: py -I -B os/forge/proposals/2026-10-15-score-cwd-and-fire-guard/measure.py
Reads runtime/agent-usage.log only. Prints lane=score cost per call and per day,
split at the cutover, by source (runner = _score.ps1, autoresearch = Get-BriefScore).
No model, no network, no writes.
"""
import pathlib
import re
import statistics
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parents[4]
LEDGER = ROOT / "runtime" / "agent-usage.log"
CUTOVER = "2026-10-15T12:10:00"   # patched files landed ~12:06 ET; probes ran 12:07-12:08
BEFORE_FROM = "2026-10-08T00:00:00"

rows = defaultdict(list)
days = defaultdict(set)
for line in LEDGER.read_text(encoding="utf-8", errors="replace").splitlines():
    if "lane=score" not in line:
        continue
    ts = line[:19]
    if ts < BEFORE_FROM:
        continue
    kv = dict(re.findall(r"(\w+)=(\S+)", line))
    try:
        cost = float(kv.get("cost_usd", 0) or 0)
    except ValueError:
        continue
    if cost <= 0:
        continue
    period = "after" if ts >= CUTOVER else "before"
    src = kv.get("src", "runner")
    rows[(period, src)].append(cost)
    rows[(period, "all")].append(cost)
    days[period].add(ts[:10])

for period in ("before", "after"):
    nd = max(len(days[period]), 1)
    for src in ("all", "autoresearch", "runner"):
        v = rows.get((period, src), [])
        if not v:
            print(f"{period:6} {src:12} n=0")
            continue
        print(f"{period:6} {src:12} n={len(v):3} median=${statistics.median(v):.3f} "
              f"mean=${statistics.mean(v):.3f} total=${sum(v):6.2f} per_day=${sum(v) / nd:5.2f} days={nd}")

b = rows.get(("before", "all"), [])
a = rows.get(("after", "all"), [])
if b and a:
    mb, ma = statistics.median(b), statistics.median(a)
    print(f"median per call {mb:.3f} -> {ma:.3f}  ({(mb - ma) / mb:.0%} lower)")
    if len(a) < 30:
        print(f"NOTE: only {len(a)} post-cutover calls; wait for >=30 (about a week) before reading this.")
