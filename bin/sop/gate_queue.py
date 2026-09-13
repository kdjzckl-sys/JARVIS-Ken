#!/usr/bin/env python3
"""The qualification gate: pull people out of the send queue who must never be pitched.

Class C. Stdlib only, no model, no keys, no network, NO SEND PATH.

WHY THIS EXISTS
---------------
`import_warm_list.py` firewalls the career network by KEYWORD -- it matches `goldman`,
`citi`, `jpmorgan`, `investment banking`, `trading`, `asset management`,
`wealth management`, `seton hall`. It catches the named brands and misses every firm
not on the list. Measured 2026-09-12 against the 548-row paste queue, that left 84
people sendable who must not be:

  * 12 licensed competitors -- rival agents and advisors at life insurers and advisory
    firms, plus one district leader at Primerica itself. The worst possible audience
    for an unlicensed invitation: they know exactly what Kenneth is not allowed to say.
  * 52 career-bet contacts -- managing directors, partners, capital-markets and
    deal-advisory seats. CLAUDE.md holds the career network as a compass-level bet.
    The trade on offer is one of those relationships against a district-leader
    override. It is not close, and a pitch cannot be un-sent.
  * 20 borderline -- students and interns who happen to hold an industry job. Peers,
    not gatekeepers. Gated fail-closed, reported separately, Kenneth's call to restore.

The keyword list did not fail to have a rule. The rule already existed in
docs/primerica-sop.md -- the list failed to enforce it.

DIRECTION IS THE WHOLE SAFETY STORY
-----------------------------------
This script only ever moves rows OUT of `linkedin_only` and INTO `review`. It never
moves anything into a send bucket, never edits `contacts`, and never deletes a row.
SOP: "Never move a review row into the send list on your own judgment." The reverse
direction is safe because the costs are asymmetric -- a false positive costs Kenneth
one contact he can restore by hand, a false negative costs a career relationship that
does not come back.

Dry-run by default. `--apply` writes, and backs the list up first.

USAGE
  python bin/sop/gate_queue.py --report
  python bin/sop/gate_queue.py --apply
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
ENC = "utf-8-sig"
LIST = REPO / "areas" / "primerica" / "warm-list.json"

# A licensed competitor: they sell what Primerica sells, or they carry a license.
COMPETITOR = re.compile(
    r"\b(life licensed|licensed (agent|rep|professional)|"
    r"financial (consultant|advisor|adviser|professional|representative)|"
    r"insurance (agent|broker|producer)|"
    r"Farmers Insurance|Equitable|Prudential|Northwestern Mutual|New York Life|"
    r"MassMutual|Guardian Life|State Farm|Allstate|Aflac|Edward Jones|Ameriprise|"
    r"Transamerica|Brighthouse|Voya|Globe Life|Lincoln Financial|Pacific Life|"
    r"WFG|World Financial|Mutual of Omaha|Thrivent|Primerica)\b", re.I)

# The career bet: S&T, IB, asset management, and the advisory firms that feed them.
# Deliberately broad on the generic finance nouns -- see the asymmetry note above.
CAREER = re.compile(
    r"\b(capital|securities|markets|investment bank\w*|investment analyst|"
    r"equity research|high yield|credit research|portfolio manager|"
    r"trading|trader|sales and trading|asset manage\w*|wealth manage\w*|"
    r"private equity|venture capital|hedge fund|M&A|mergers|acquisitions|"
    r"EY|EY-Parthenon|PwC|KPMG|Deloitte|Goldman|Morgan Stanley|JPMorgan|J\.P\. Morgan|"
    r"Citi|Barclays|UBS|Jefferies|Evercore|Lazard|Rothschild|Moelis|Houlihan|"
    r"Blackstone|BlackRock|Apollo|Carlyle|KKR|Blue Owl|BNY|BNP|SMBC|Nomura|"
    r"Wells Fargo|Bank of America|Merrill|RBC|TD Securities|Stifel|Raymond James|"
    r"Squarepoint|Shenkman|Ramirez)\b", re.I)

# A student or intern with a finance keyword is a PEER who happens to hold an industry
# job -- not a gatekeeper whose goodwill the Summer 2028 bet depends on. Gating an M&A
# intern at a no-name firm throws away exactly the recruit-shaped contact this warm
# market is strongest in, and protects nothing. But a summer analyst at a real fund is
# genuinely both, and SOP section 2 says that call is Kenneth's: "present them one by
# one and let him keep or drop each." So they land in review like everything else --
# fail-closed -- and get reported separately as the set worth restoring by hand.
STUDENT = re.compile(
    r"\b(student|intern|internship|undergrad|freshman|sophomore|incoming|"
    r"class of 20\d\d|teaching assistant|research assistant|campus|fellow|"
    r"summer analyst|summer 20\d\d)\b", re.I)

REASONS = {
    "competitor": "licensed competitor -- sells what this lane sells",
    "career": "career bet (S&T / IB / AM) -- CLAUDE.md compass-level, not a Primerica list",
    "borderline": "student/intern WITH an industry job -- a peer, not a gatekeeper. "
                  "YOUR CALL: restore any of these by hand.",
}


def blob(row: dict) -> str:
    return "{} {}".format(row.get("title") or "", row.get("company") or "").strip()


def classify(row: dict):
    b = blob(row)
    if COMPETITOR.search(b):
        return "competitor"
    if CAREER.search(b):
        return "borderline" if STUDENT.search(b) else "career"
    return None


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Pull disqualified rows out of the Primerica send queue. "
                    "Moves OUT of linkedin_only only -- never into a send bucket.")
    ap.add_argument("--apply", action="store_true",
                    help="write the change (backs up the list first). Default is dry-run.")
    ap.add_argument("--report", action="store_true", help="print every affected row")
    a = ap.parse_args(argv)

    if not LIST.exists():
        print(f"not found: {LIST}\nBuild the list first -- see /primerica step 2.",
              file=sys.stderr)
        return 1

    data = json.loads(LIST.read_text(encoding=ENC))
    queue = data.get("linkedin_only") or []
    if not queue:
        print("linkedin_only is empty. Nothing to gate.")
        return 0

    pull, keep = [], []
    for row in queue:
        why = classify(row)
        if why:
            row = dict(row)
            row["gate_reason"] = why
            row["gated_on"] = datetime.now(timezone.utc).date().isoformat()
            row["status"] = "gated"
            pull.append(row)
        else:
            keep.append(row)

    counts = Counter(r["gate_reason"] for r in pull)
    print("QUALIFICATION GATE   {}".format("APPLY" if a.apply else "DRY RUN"))
    print("   send queue in      {:>4}".format(len(queue)))
    for why in ("competitor", "career", "borderline"):
        if counts[why]:
            print("   pull {:<13} {:>4}   {}".format(why, counts[why], REASONS[why]))
    print("   send queue out     {:>4}".format(len(keep)))
    print()

    if a.report:
        for why in ("competitor", "career", "borderline"):
            rows = [r for r in pull if r["gate_reason"] == why]
            if not rows:
                continue
            print("-- {} ({}) {}".format(why.upper(), len(rows), REASONS[why]))
            for r in rows:
                print("   {:<26} | {:<40} | {}".format(
                    (r.get("name") or "")[:26],
                    (r.get("title") or "")[:40],
                    (r.get("company") or "")[:28]))
            print()

    if not pull:
        print("Nothing to pull. The queue is already clean on all three rules.")
        return 0

    if not a.apply:
        print("DRY RUN. Nothing written. Re-run with --apply to move these {} rows into "
              "`review`.".format(len(pull)))
        print("Restoring one by hand is a deliberate act and stays that way -- this "
              "script will never move a row back.")
        return 0

    backup = LIST.with_suffix(".json.pre-gate")
    shutil.copy2(LIST, backup)

    data["linkedin_only"] = keep
    data["review"] = (data.get("review") or []) + pull
    c = data.setdefault("counts", {})
    c["linkedin_only"] = len(keep)
    c["review"] = len(data["review"])
    c["gated"] = c.get("gated", 0) + len(pull)
    data["_gate"] = ("Disqualified rows moved out of linkedin_only into review by "
                     "bin/sop/gate_queue.py. A gated row NEVER sends. Moving one back "
                     "is a hand edit and a deliberate decision.")

    LIST.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n",
                    encoding="utf-8")
    print("moved {} row(s) linkedin_only -> review".format(len(pull)))
    print("   backup   {}".format(backup.name))
    print("   sendable {} -> {}".format(len(queue), len(keep)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
