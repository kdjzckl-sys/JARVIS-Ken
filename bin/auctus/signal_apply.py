#!/usr/bin/env python3
"""
Apply the strong-signal rule (Kenneth, 2026-11-12: "make sure for the leads there is a strong signal")
to the $10MM+ segment. Class C.

1. Writes each confirmed STRONG signal into the BMW CSV row (signal / signal_date / signal_source /
   signal_score), which the board ingest carries into the deal note and fit score.
2. Every other row gets a RESERVE note and signal_score 0.
3. --apply also parks the reserve deals in deals.json the way the board already parks leads:
   qual.disqualified = true with a reason that says how to come back (a dated signal promotes it).
   Reversible: clear the flag. Atomic write via bin/loops/gates/_atomic_json.py.

USAGE  python bin/auctus/signal_apply.py SIGNALS.json CSV [CSV ...] [--apply]
       SIGNALS.json = {"<company prefix>": {"signal","date","source","score"}}
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "bin" / "loops" / "gates"))
sys.path.insert(0, str(ROOT / "bin" / "auctus"))
from _atomic_json import write_json_atomic  # noqa: E402
from upmarket_enrich import key  # noqa: E402

TODAY = "2026-11-12"
RESERVE = (f"RESERVE {TODAY}: no strong dated buying signal found (own careers/news pages + news search). "
           "Kenneth's rule: work only leads with one. Promote when a dated signal turns up: an ops/admin "
           "hire, acquisition, new location, or leadership change.")


def main() -> int:
    a = sys.argv[1:]
    sig = json.loads(Path(a[0]).read_text(encoding="utf-8"))
    csvs = [Path(x) for x in a[1:] if not x.startswith("--")]
    apply = "--apply" in a
    strong_keys, reserve_keys = set(), set()
    for p in csvs:
        rows = list(csv.DictReader(p.open(encoding="utf-8")))
        cols = list(rows[0].keys())
        for r in rows:
            hit = next((v for k, v in sig.items() if r["company"].startswith(k)), None)
            note = r["notes"]
            for tag in ("RESERVE ", "SIGNAL CHECK "):
                if note.startswith(tag):
                    note = note.split(" || ", 1)[-1]
            if hit:
                r["signal"], r["signal_date"], r["signal_source"] = hit["signal"], hit["date"], hit["source"]
                r["signal_score"] = str(hit["score"])
                r["notes"] = f"SIGNAL CHECK {TODAY}: STRONG ({hit['date']}). || " + note
                strong_keys.add(key(r["company"]))
            else:
                r["signal_score"] = "0"
                r["notes"] = RESERVE + " || " + note
                reserve_keys.add(key(r["company"]))
        if apply:
            with p.open("w", encoding="utf-8", newline="") as f:
                w = csv.DictWriter(f, fieldnames=cols)
                w.writeheader()
                w.writerows(rows)
    print(json.dumps({"strong": len(strong_keys), "reserve": len(reserve_keys), "csv_written": apply}))
    if not apply:
        return 0
    dp = ROOT / "areas/auctus/lambo/deals.json"
    store = json.loads(dp.read_text(encoding="utf-8-sig"))
    parked = 0
    for d in store["deals"]:
        k = key(d.get("title") or "")
        if k in reserve_keys and d.get("stage") == "sourced" and "10mm" in str(d.get("source", "")):
            q = d.setdefault("qual", {})
            if not q.get("disqualified"):
                q["disqualified"] = True
                q["reason"] = f"RESERVE {TODAY}: no strong buying signal yet (Kenneth rule). Clear this flag when one is found."
                parked += 1
    write_json_atomic(str(dp), store)
    print(json.dumps({"parked_in_deals_json": parked}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
