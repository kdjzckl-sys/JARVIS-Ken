#!/usr/bin/env python3
"""
validate-leads.py — the machine gate for the bmw lead-gen loop (count + quality archetype).

Exits 0 only when leads.csv meets the quota AND every row is well-formed and deduped.
This is what makes a non-code agent loopable: "done" is a command that exits 0.

    python validate-leads.py leads.csv --min 50

Required columns: company, name, phone, role, signal, source

NOTE: this checks STRUCTURE (quota, a usable direct phone, dedupe) — not truth. bmw's "no
fabricated contacts" rule still depends on real enrichment (Firecrawl/Exa MCP, scope 3). Don't
read a green gate as "these leads are real" until that's wired; until then, loop bmw attended.
"""
import argparse, csv, re, sys

REQUIRED = ["company", "name", "phone", "role", "signal", "source"]
PHONE_RE = re.compile(r"\d[\d\-\.\(\) ]{8,}\d")   # a plausible direct line, not just a digit


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--min", type=int, default=50)
    args = ap.parse_args()

    try:
        with open(args.path, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
    except FileNotFoundError:
        print(f"FAIL: {args.path} not found", file=sys.stderr)
        sys.exit(1)

    problems, seen = [], set()
    valid = 0
    for i, r in enumerate(rows, 2):  # row 2 = first data row
        missing = [c for c in REQUIRED if not (r.get(c) or "").strip()]
        if missing:
            problems.append(f"row {i}: missing {', '.join(missing)}")
            continue
        if not PHONE_RE.search(r["phone"]):
            problems.append(f"row {i}: '{r['phone']}' is not a usable direct phone")
            continue
        key = (r["company"].strip().lower(), r["name"].strip().lower())
        if key in seen:
            problems.append(f"row {i}: duplicate of {r['name']} @ {r['company']}")
            continue
        seen.add(key)
        valid += 1

    print(f"{valid} valid / {len(rows)} rows  (need {args.min})")
    for p in problems[:15]:
        print("  - " + p, file=sys.stderr)

    # gate passes only on quota met AND zero quality problems
    sys.exit(0 if (valid >= args.min and not problems) else 1)


if __name__ == "__main__":
    main()
