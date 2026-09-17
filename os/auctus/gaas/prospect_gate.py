#!/usr/bin/env python3
"""Who can the Cycle Diagnostic actually be sold to? Class C.

The Diagnostic needs two things from a firm before it can return anything:
enough opportunity volume to fit a survival curve (roughly 100+ opportunities a
year), and a CRM with dates in it. This script answers the first question over
`areas/auctus/lambo/deals.json` and is explicit that it cannot answer the second.

WHAT THIS IS NOT
It is not a measurement of transaction volume. **Three** of 1,172 records
mention a transaction count. The overwhelming majority of the book carries no
size signal at all, and a gate that returned a confident tier for all of them
would be inventing the input. So the output has an UNKNOWN tier and UNKNOWN is
the biggest bucket by a long way. That is the finding, not a gap in the script.

What it does do is surface the minority that DO carry evidence, rank them, and
put the rest in a queue for the one discovery question that settles it. The
Diagnostic is cheap enough to be the qualifier; this just stops us starting with
the firms that are visibly too small.

Usage
  python prospect_gate.py                 # summary
  python prospect_gate.py --csv out.csv   # ranked shortlist
  python prospect_gate.py --tier PASS     # one tier, in full
"""
import argparse
import csv
import io
import os
import re
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import HERE, REPO, read_json, today_et

DEALS = REPO / "areas/auctus/lambo/deals.json"

# A brokerage needs roughly 10+ producing agents before 100 opportunities a year
# is a safe assumption. Stated as an assumption because that is what it is.
AGENTS_PASS = 10
HEADCOUNT_PASS = 15

RE_SEGMENT = re.compile(
    r"\b(brokerage|realtor|realty|real estate|broker|listing|mls|keller|compass|"
    r"sotheby|coldwell|corcoran|douglas elliman|re/?max|century 21|berkshire hathaway home)\b",
    re.I)

# Adjacent to real estate, and NOT this product. A lender, a title agency and an
# appraiser all have cycles, and none of them is a listing cycle -- the stage
# model would be wrong end to end. Title and settlement is a separate Auctus
# vertical entirely (see projects/keel.md), so it is excluded here rather than
# sold the wrong diagnostic.
NOT_BROKERAGE = re.compile(
    r"\b(mortgage|lender|lending|loan officer|title (agency|company|insurance)|"
    r"settlement (agent|services)|escrow (company|agency)|apprais(al|er)|"
    r"home inspection|insurance agency)\b", re.I)

# Explicit evidence the firm is too small to produce a curve.
SOLO = re.compile(r"\b(solo (agent|practitioner)|one[- ]person|single[- ]agent|"
                  r"independent agent|team of (one|two)|owner[- ]operator only)\b", re.I)

SIG = {
    "agents":       re.compile(r"(\d[\d,]*)\s*\+?\s*(?:licensed\s+)?agents?\b", re.I),
    "offices":      re.compile(r"(\d+)[\s-]*(?:office|branch|location)s?\b", re.I),
    "headcount":    re.compile(r"headcount[^.;:]{0,25}?(\d[\d,]*)", re.I),
    "transactions": re.compile(r"(\d[\d,]*)\s*(?:transactions?|closings?|sides|deals)\b", re.I),
}
MULTI_OFFICE = re.compile(r"\b(multi[- ]office|multiple offices|offices in|"
                          r"several locations|regional footprint)\b", re.I)


def _int(s):
    try:
        return int(str(s).replace(",", ""))
    except (TypeError, ValueError):
        return None


def _plausible(n):
    """Reject a captured number that is obviously not a count of people.

    The first run of this gate promoted three firms to PASS on "stated headcount
    2026" -- the regex had walked past `Headcount estimate (inference)` and
    grabbed the YEAR out of the next clause. A four-digit number in the
    1900-2100 band is a date in this corpus, not a brokerage's staff.
    """
    if n is None:
        return None
    if 1900 <= n <= 2100:
        return None
    if n > 5000:
        return None
    return n


def assess(deal):
    text = " ".join([deal.get("title") or "", deal.get("subtitle") or "",
                     deal.get("notes") or ""])
    found = {}
    for k, pat in SIG.items():
        raw = (_int(m.group(1)) for m in pat.finditer(text))
        vals = [v for v in (raw if k == "transactions"
                            else (_plausible(x) for x in raw)) if v is not None]
        if vals:
            found[k] = max(vals)

    # Segment off the firm's OWN name and the contact's title, not off the notes.
    # A note can say "real estate" about anybody -- the first run put a vertical
    # farming corporation in the brokerage shortlist that way. A brokerage
    # almost always carries it in the name or in the buyer's role; the handful
    # that do not (Compass, Corcoran) are named in the pattern.
    identity = " ".join([deal.get("title") or "", deal.get("subtitle") or ""])
    notes = deal.get("notes") or ""
    is_re = (bool(RE_SEGMENT.search(identity))
             or bool(re.search(r"\bbrokerage\b", notes, re.I))) \
        and not NOT_BROKERAGE.search(identity)
    ch = deal.get("channels") or {}
    reachable = bool((ch.get("phone") or "").strip() or (ch.get("email") or "").strip())

    if SOLO.search(text):
        tier, why = "FAIL", "explicit solo/single-agent signal -- no curve to fit"
    elif found.get("transactions", 0) >= 100:
        tier, why = "PASS", "stated %d transactions" % found["transactions"]
    elif found.get("agents", 0) >= AGENTS_PASS:
        tier, why = "PASS", "stated %d agents (>= %d)" % (found["agents"], AGENTS_PASS)
    elif found.get("headcount", 0) >= HEADCOUNT_PASS:
        tier, why = "PASS", "stated headcount %d (>= %d)" % (found["headcount"], HEADCOUNT_PASS)
    elif found.get("offices", 0) >= 2 or MULTI_OFFICE.search(text):
        tier, why = "LIKELY", "multi-office footprint -- volume inferred, not stated"
    elif found.get("agents") or found.get("headcount"):
        tier, why = "FAIL", ("stated size below the floor (agents=%s headcount=%s)"
                             % (found.get("agents"), found.get("headcount")))
    else:
        tier, why = "UNKNOWN", "no size signal in the record -- discovery question 2 settles it"

    # Rank: evidence strength first, then reachability, then the existing fit score.
    rank = {"PASS": 3, "LIKELY": 2, "UNKNOWN": 1, "FAIL": 0}[tier] * 1000
    rank += 100 if reachable else 0
    rank += int((deal.get("qual") or {}).get("fit") or 0)

    return {
        "id": deal.get("id"), "title": deal.get("title"),
        "contact": deal.get("subtitle"), "stage": deal.get("stage"),
        "tier": tier, "why": why, "re_segment": is_re, "reachable": reachable,
        "phone": (ch.get("phone") or "").strip(), "email": (ch.get("email") or "").strip(),
        "agents": found.get("agents"), "offices": found.get("offices"),
        "headcount": found.get("headcount"), "transactions": found.get("transactions"),
        "fit": (deal.get("qual") or {}).get("fit"), "rank": rank,
    }


def run():
    store = read_json(DEALS, default={}) or {}
    deals = store if isinstance(store, list) else store.get("deals", [])
    rows = [assess(d) for d in deals]
    re_rows = [r for r in rows if r["re_segment"]]
    re_rows.sort(key=lambda r: -r["rank"])
    return rows, re_rows


def main():
    ap = argparse.ArgumentParser(description="Cycle Diagnostic -- who can it be sold to")
    ap.add_argument("--csv", help="write the ranked RE shortlist here")
    ap.add_argument("--tier", choices=["PASS", "LIKELY", "UNKNOWN", "FAIL"])
    ap.add_argument("--limit", type=int, default=25)
    args = ap.parse_args()

    out = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    rows, re_rows = run()
    tiers = Counter(r["tier"] for r in re_rows)
    actionable = [r for r in re_rows if r["tier"] in ("PASS", "LIKELY") and r["reachable"]]

    out.write("Cycle Diagnostic volume gate -- %s\n" % today_et().isoformat())
    out.write("  %d deals in the book, %d read as real estate\n" % (len(rows), len(re_rows)))
    out.write("  tiers: %s\n" % dict(tiers))
    out.write("  actionable now (PASS/LIKELY and reachable): %d\n\n" % len(actionable))

    show = [r for r in re_rows if r["tier"] == args.tier] if args.tier else actionable
    out.write("  %-38s %-8s %-9s %s\n" % ("firm", "tier", "reach", "why"))
    for r in show[:args.limit]:
        out.write("  %-38s %-8s %-9s %s\n" % (
            (r["title"] or "")[:38], r["tier"],
            "phone" if r["phone"] else ("email" if r["email"] else "none"), r["why"]))
    if len(show) > args.limit:
        out.write("  ... %d more\n" % (len(show) - args.limit))

    unknown = tiers.get("UNKNOWN", 0)
    out.write("\n  %d of %d RE records (%.0f%%) carry NO size signal.\n"
              % (unknown, len(re_rows), 100.0 * unknown / max(len(re_rows), 1)))
    out.write("  That is the honest state of the book, not a bug in this gate. Only 3\n")
    out.write("  records in the entire store mention a transaction count. The UNKNOWN\n")
    out.write("  tier is a call queue, not a reject pile -- discovery question 2\n")
    out.write("  ('how many opportunities did you open last year') settles each one in\n")
    out.write("  one sentence, and the $2,500 Diagnostic is cheap enough to be the\n")
    out.write("  qualifier for the ones that pass it.\n")

    if args.csv:
        with io.open(args.csv, "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(re_rows[0].keys()))
            w.writeheader()
            w.writerows(re_rows)
        out.write("\n  -> %s (%d rows, ranked)\n" % (args.csv, len(re_rows)))
    out.flush()


if __name__ == "__main__":
    main()
