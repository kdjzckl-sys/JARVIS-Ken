#!/usr/bin/env python3
"""Tests for response_meter.py against a hand-computed fixture.

Fixture: bin/auctus/fixtures/response_meter_sample.csv (fake leads).
Measured gaps (min): L-001 3, L-002 60, L-003 4, L-005 20, L-006 720, L-007 90, L-010 5.
Run: python bin/auctus/test_response_meter.py
"""
import importlib.util
import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("rm", HERE / "response_meter.py")
rm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rm)

FIX = HERE / "fixtures" / "response_meter_sample.csv"
FAILS = []


def check(label, got, want):
    ok = got == want
    print(("  ok    " if ok else "  FAIL  ") + label + ("" if ok else f"  got {got!r} want {want!r}"))
    if not ok:
        FAILS.append(label)


res = rm.measure(rm.read_csv(FIX))

print("overall")
check("measured count", res["overall"]["n"], 7)
check("median is 20 min (not the mean)", res["overall"]["median_min"], 20)
check("p90 nearest-rank", res["overall"]["p90_min"], 720)
check("% within 5 min", res["overall"]["pct_within_5"], 42.9)
check("% within 60 min (60 counts as inside)", res["overall"]["pct_within_60"], 71.4)

print("\nnothing dropped silently")
check("never touched listed", [n["lead_id"] for n in res["never_touched"]], ["L-004"])
check("negative gap flagged, not measured", [f["lead_id"] for f in res["flagged_negative_gap"]], ["L-008"])
check("negative gap size kept", res["flagged_negative_gap"][0]["gap_min"], -10.0)
check("bad timestamp rejected with line", [(r["lead_id"], r["line"]) for r in res["rejected"]], [("L-009", 10)])
check("duplicate lead flagged, first kept", [(d["lead_id"], d["line"]) for d in res["duplicates"]], [("L-003", 11)])
total = (res["overall"]["n"] + len(res["never_touched"]) + len(res["flagged_negative_gap"])
         + len(res["rejected"]) + len(res["duplicates"]))
check("every input row accounted for", total, res["rows_in"])

print("\nsplits")
check("by rep: Ana median", res["by_rep"]["Ana"]["median_min"], 20)
check("by rep: Ben median", res["by_rep"]["Ben"]["median_min"], 5)
check("blank rep becomes (none)", res["by_rep"]["(none)"]["n"], 1)
check("by source: web form n (L-001/002/006/007/010)", res["by_source"]["web form"]["n"], 5)
check("business hours median", res["business_vs_after"]["business_hours"]["median_min"], 5)
check("after hours median", res["business_vs_after"]["after_hours"]["median_min"], 405)

print("\ntime zones (ET day clock)")
check("a Z timestamp is bucketed in ET (15:00Z -> 11:00 ET)", res["by_hour_et"].get("11", {}).get("n"), 1)
check("...and not at 15:00", "15" in res["by_hour_et"], False)
check("Friday 21:00 ET stays Friday", res["by_weekday_et"].get("Fri", {}).get("n"), 1)
check("Saturday lead filed Saturday", res["by_weekday_et"].get("Sat", {}).get("n"), 1)

print("\nslowest five")
check("slowest first", [s["lead_id"] for s in res["slowest_five"]][:2], ["L-006", "L-007"])

print("\noutputs")
md = rm.to_markdown(res, "sample")
check("markdown carries the not-a-benchmark banner", "Not a benchmark" in md, True)
check("markdown headline", "**Median 20 min to first touch**" in md, True)
with tempfile.TemporaryDirectory() as d:
    rm.main([str(FIX), "--out-dir", d, "--label", "t"])
    j = json.loads((Path(d) / "response-time-t.json").read_text(encoding="utf-8"))
    check("JSON written and matches", j["overall"]["median_min"], 20)
check("deterministic on rerun", rm.measure(rm.read_csv(FIX)), res)
empty = rm.measure([])
check("empty input does not crash", empty["overall"]["n"], 0)

print("\n" + ("all green" if not FAILS else f"{len(FAILS)} FAILED"))
sys.exit(1 if FAILS else 0)
