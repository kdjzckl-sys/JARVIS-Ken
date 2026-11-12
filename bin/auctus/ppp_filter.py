#!/usr/bin/env python3
"""
$10MM+ revenue candidates near Hoboken from the SBA PPP FOIA file. Class C, deterministic, no LLM.

Why PPP: a first-draw PPP loan was 2.5x average MONTHLY payroll, so loan size is a hard,
public payroll figure (SBA FOIA, data.sba.gov dataset SBA-OCA-2022-07-001). Annual payroll =
loan x 4.8. Revenue is estimated as payroll / the sector's typical payroll share (NAICS 2-digit
multiplier below), which is an ESTIMATE, stated as one, never a reported revenue figure.

Streams the 150k+ CSV from stdin (the file is ~1M rows; C: is near full, so it is never saved).
Keeps: for-profit borrowers in North/Central NJ, NYC and Westchester, est. revenue >= MIN_REV.
Drops every demographic column (race, ethnicity, gender, veteran) -- they are not lead data.

USAGE
  curl -s https://data.sba.gov/sites/default/files/distribution/SBA-OCA-2022-07-001/public_150k_plus_240930.csv \
    | python bin/auctus/ppp_filter.py areas/auctus/upmarket/ppp-10mm.csv [--min-rev 10000000]
"""
from __future__ import annotations

import csv
import io
import re
import sys
from pathlib import Path

# revenue ~= annual payroll x multiplier (payroll share of revenue by sector, rough)
MULT = {"42": 8.0, "44": 6.0, "45": 6.0, "31": 5.0, "32": 5.0, "33": 5.0, "23": 4.0, "48": 4.0, "49": 4.0,
        "52": 3.0, "53": 3.0, "72": 3.0, "81": 3.0, "71": 3.0, "51": 3.0, "54": 2.5, "62": 2.5, "56": 2.0,
        "61": 2.0, "11": 4.0, "21": 4.0, "22": 4.0, "55": 3.0}
NOT_BUSINESS = re.compile(r"non-?profit|501\(c\)|cooperative|tribal|housing co-?op|employee stock", re.I)
NAME_SKIP = re.compile(r"\b(church|ministr|temple|synagogue|mosque|school|academy|university|college|"
                       r"hospital|diocese|parish|association|foundation|union local|board of|county of|"
                       r"city of|township|borough of)\b", re.I)
# North/Central NJ (070-079, 088-089), NYC (100-104, 110-114, 116), Westchester (105-108)
ZIP_OK = re.compile(r"^(07[0-9]|08[89]|10[0-8]|11[0-4]|116)\d{2}")
HUDSON = {"07002", "07029", "07030", "07032", "07047", "07086", "07087", "07093", "07094", "07097",
          "07302", "07303", "07304", "07305", "07306", "07307", "07308", "07310", "07311", "07399"}

KEEP = ["BorrowerName", "BorrowerAddress", "BorrowerCity", "BorrowerState", "BorrowerZip", "NAICSCode",
        "JobsReported", "CurrentApprovalAmount", "InitialApprovalAmount", "BusinessType", "FranchiseName",
        "BusinessAgeDescription", "DateApproved", "ProjectCountyName"]


def tier(z: str) -> int:
    if z in HUDSON:
        return 0
    if z.startswith(("070", "071", "074", "076")):
        return 1  # Essex / Bergen / Passaic / Union core
    if z.startswith(("100", "101", "102")):
        return 1  # Manhattan
    if z.startswith(("072", "073", "075", "077", "078", "079", "088", "089")):
        return 2
    return 3  # outer boroughs, Westchester


def main() -> int:
    out = Path(sys.argv[1])
    min_rev = float(sys.argv[sys.argv.index("--min-rev") + 1]) if "--min-rev" in sys.argv else 10_000_000
    out.parent.mkdir(parents=True, exist_ok=True)
    src = io.TextIOWrapper(sys.stdin.buffer, encoding="utf-8", errors="replace", newline="")
    rd = csv.DictReader(src)
    best: dict[tuple, dict] = {}
    n = 0
    for r in rd:
        n += 1
        if r.get("BorrowerState") not in ("NJ", "NY"):
            continue
        z = (r.get("BorrowerZip") or "")[:5]
        if not ZIP_OK.match(z):
            continue
        if (r.get("NonProfit") or "").strip().upper() == "Y" or NOT_BUSINESS.search(r.get("BusinessType") or ""):
            continue
        name = (r.get("BorrowerName") or "").strip()
        if not name or NAME_SKIP.search(name):
            continue
        try:
            loan = float(r.get("InitialApprovalAmount") or r.get("CurrentApprovalAmount") or 0)
        except ValueError:
            continue
        naics = (r.get("NAICSCode") or "").strip()
        mult = MULT.get(naics[:2], 3.0)
        payroll = loan * 4.8
        rev = payroll * mult
        if rev < min_rev:
            continue
        key = (re.sub(r"[^a-z0-9]", "", name.lower())[:40], z)
        row = {k: (r.get(k) or "").strip() for k in KEEP}
        row["BorrowerZip"] = z
        row["est_payroll"] = round(payroll)
        row["est_revenue"] = round(rev)
        row["tier"] = tier(z)
        # second-draw loans repeat the borrower; keep the larger (first-draw sizing is the payroll read)
        if key not in best or float(best[key]["est_revenue"]) < rev:
            best[key] = row
    rows = sorted(best.values(), key=lambda x: (x["tier"], -x["est_revenue"]))
    with out.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=KEEP + ["est_payroll", "est_revenue", "tier"])
        w.writeheader()
        w.writerows(rows)
    by = {}
    for x in rows:
        by[x["tier"]] = by.get(x["tier"], 0) + 1
    print({"scanned": n, "kept": len(rows), "by_tier": by})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
