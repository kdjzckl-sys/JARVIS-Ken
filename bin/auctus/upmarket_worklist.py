#!/usr/bin/env python3
"""
Split the $10MM+ PPP candidate file into bmw worklists. Class C.

Drops: names already in deals.json (same slug key as the board's ingest), trading/hedge/FX firms
(held so Auctus never collides with OUTCRY's S&T recruiting), and franchise units of national
chains whose tech decisions sit at the franchisor. Orders by tier (distance from Hoboken), then
puts the $10-75M estimated band first (no in-house IT department, can carry a $2.5k/mo retainer),
then larger firms.

USAGE  python bin/auctus/upmarket_worklist.py PPP.csv OUTDIR [--hint ENRICH.jsonl]
"""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "bin" / "auctus"))
from upmarket_enrich import clean_name, key, NAICS2  # noqa: E402

TRADING = re.compile(r"\b(fx|forex|trading|capital markets|securities|hedge|futures|options|brokerage services)\b", re.I)
CHAIN = re.compile(r"mcdonald|burger king|dunkin|subway|wendy|taco bell|kfc|popeyes|starbucks|7-eleven|seven eleven|"
                   r"shoprite|stop & shop|marriott|hilton|hyatt|holiday inn|courtyard|hampton inn|ihop|applebee", re.I)
COLS = ["company", "legal_name", "address", "city", "state", "zip", "industry", "naics", "jobs_2020",
        "est_revenue_m", "tier", "hint_site", "hint_phone", "hint_dm"]


def main() -> int:
    a = sys.argv[1:]
    src, outdir = Path(a[0]), Path(a[1])
    hints = {}
    if "--hint" in a:
        for line in Path(a[a.index("--hint") + 1]).read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            hints[key(r["legal_name"])] = r
    deals = json.loads((ROOT / "areas/auctus/lambo/deals.json").read_text(encoding="utf-8-sig"))["deals"]
    have = {key(d.get("title") or "") for d in deals}
    rows, seen, drop = [], set(), {"in_pipeline": 0, "trading": 0, "chain": 0}
    with src.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            k = key(r["BorrowerName"])
            if not k or k in seen:
                continue
            seen.add(k)
            if k in have:
                drop["in_pipeline"] += 1
                continue
            if TRADING.search(r["BorrowerName"]) or r["NAICSCode"].startswith("5231"):
                drop["trading"] += 1
                continue
            if CHAIN.search(r["BorrowerName"] + " " + r["FranchiseName"]):
                drop["chain"] += 1
                continue
            rev = float(r["est_revenue"])
            h = hints.get(k, {})
            rows.append({"company": clean_name(r["BorrowerName"]), "legal_name": r["BorrowerName"],
                         "address": r["BorrowerAddress"].title(), "city": r["BorrowerCity"].title(),
                         "state": r["BorrowerState"], "zip": r["BorrowerZip"],
                         "industry": NAICS2.get(r["NAICSCode"][:2], "other"), "naics": r["NAICSCode"],
                         "jobs_2020": r["JobsReported"], "est_revenue_m": round(rev / 1e6, 1), "tier": int(r["tier"]),
                         "hint_site": h.get("site", ""), "hint_phone": h.get("phone", ""),
                         "hint_dm": (h.get("dm", "") + (" (" + h.get("dm_title", "") + ")" if h.get("dm") else ""))})
    rows.sort(key=lambda x: (x["tier"], 0 if x["est_revenue_m"] <= 75 else 1, -x["est_revenue_m"]))
    outdir.mkdir(parents=True, exist_ok=True)
    groups = {"hudson": [x for x in rows if x["tier"] == 0],
              "core": [x for x in rows if x["tier"] == 1],
              "ring": [x for x in rows if x["tier"] >= 2]}
    for g, xs in groups.items():
        with (outdir / f"worklist-{g}.csv").open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=COLS)
            w.writeheader()
            w.writerows(xs)
    print(json.dumps({"kept": len(rows), **{g: len(x) for g, x in groups.items()}, "dropped": drop}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
