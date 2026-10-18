#!/usr/bin/env python3
"""
The ONLY write path an agent gets into the bosch sidecar. Deterministic, validating.

WHY AN AGENT DOES NOT EDIT channels.json DIRECTLY
--------------------------------------------------
Two reasons, both of which have already cost this repo a day.

1. A model writing JSON writes malformed JSON eventually, and a malformed
   sidecar does not fail loudly -- lib/enrichment.ts catches the parse error and
   returns an empty map, so every harvested number silently vanishes from the
   dial queue. That is the same shape as the deals.json BOM incident that wiped
   phone_verified, and the same shape as the ground-truth store that sat at zero
   bytes for months while everyone assumed it was working.

2. The value being written is the one thing bmw says must never be invented. A
   free-text write lets a plausible number through; a validating CLI does not.
   Every claim here is checked against the same gates the deterministic
   harvester obeys -- NANP shape, the market gate (area code local to the
   lead's state; Tri-State when unknown), no fax, no toll-free, a
   real lead id, a real source URL -- and a rejection prints WHY so the agent
   can fix the input rather than retry the same bad write.

It refuses to overwrite a number that deals.json already carries: that store is
lambo's and is human-curated, and enrichment only ever fills a genuine hole.

USAGE
  python bin/enrich/record.py --id cervelli-real-estate-property-mgmt \
      --phone "(201) 868-6300" --source https://realestatenj.com/contact/ \
      --confidence main-line --method "published on the firm's own contact page"

  python bin/enrich/record.py --id some-lead --phone "(512) 555-0100" --state TX --source https://firm.example/contact/
      (a firm outside the Tri-State: name its state, or the number is refused)
  python bin/enrich/record.py --id some-lead --skip "no local number published"
  python bin/enrich/record.py --check            # validate the sidecar, write nothing
"""
from __future__ import annotations

import argparse
import importlib.util
import re
import sys
import time
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]

_spec = importlib.util.spec_from_file_location("phones", HERE / "phones.py")
ph = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ph)

# 'verified' means a DM's direct dial that was confirmed as theirs. 'main-line'
# means the firm's published number -- a human answers and you ask for the DM.
# Nothing else routes; lib/enrichment.ts drops the rest on read.
ROUTING = ("verified", "main-line")


# Mirror of splitExtension() / normalizePhone() in
# jarvis-ui/apps/web/lib/dialer.ts. Keep the two in sync: this is the function
# that decides whether a lead counts as covered, and the TS one decides whether
# it can actually be called. If they disagree, the coverage number is fiction.
EXT_RE = re.compile(r"(?:\s*(?:,|;|#|ext\.?|extension|x)\s*)(\d{1,6})\s*$", re.I)


def dialable(raw: str) -> bool:
    base = EXT_RE.sub("", (raw or "").strip())
    d = re.sub(r"\D", "", base)
    if len(d) == 11 and d.startswith("1"):
        d = d[1:]
    return len(d) == 10


# A generated slot, not a firm. bmw emitted rows like "Hoboken Multifamily
# Owner 7", "JC Title Shop 11", "Bayonne Brokerage 4" -- a place, a category, and
# an index. Nobody can dial one, ever, because no company is named: there is
# nothing to look up. They are structurally undialable in the way the enterprise
# batch is, so they belong in the same part of the accounting rather than
# sitting in the gap making the pipeline look bigger and the coverage worse.
# The trailing "(...)" is a size descriptor bmw appends -- "JC Brokerage 7
# (10-30 agents)" -- and anchoring on end-of-string without allowing for it
# missed 34 of the 78, which is the difference between an 86% coverage figure
# and a 90% one. Strip the parenthetical, then anchor.
PLACEHOLDER = re.compile(
    r"\b(brokerage|multifamily\s+owner|title\s+shop|office|firm|lead|target|"
    r"landlord|owner|operator|agency|broker)\s+\d{1,3}\s*(?:\([^)]*\))?\s*$",
    re.I,
)


def fail(msg: str) -> int:
    print(f"REFUSED: {msg}", file=sys.stderr)
    return 2


def main() -> int:
    ap = argparse.ArgumentParser(description="Validated write into the bosch sidecar")
    ap.add_argument("--id", dest="lead_id", help="lead id exactly as it appears in deals.json")
    ap.add_argument("--phone")
    ap.add_argument("--source", help="the URL the number was READ ON")
    ap.add_argument("--confidence", choices=list(ROUTING), default="main-line")
    ap.add_argument("--method", default="", help="how it was found, in a few words")
    ap.add_argument("--skip", help="record that this lead cannot be completed, and why")
    ap.add_argument("--state", help="the FIRM's US state (2 letters) when deals.json doesn't carry it; "
                    "required to record a number outside the Tri-State")
    ap.add_argument("--check", action="store_true", help="validate the sidecar, write nothing")
    ap.add_argument("--coverage", action="store_true",
                    help="how much of the pipeline is reachable by phone, end to end")
    args = ap.parse_args()

    deals = (ph.load_json(ph.DEALS, {}) or {}).get("deals", [])
    by_id = {d["id"]: d for d in deals}
    side = ph.load_json(ph.SIDECAR, {"engine": "bosch-v1", "leads": {}})
    side.setdefault("leads", {})

    if args.coverage:
        # The number Kenneth actually asked for, computed the same way the dial
        # console computes it: deals.json first, the sidecar filling holes.
        # Reported against the WORKABLE pipeline, not the raw row count -- the
        # enterprise batch and the national-brand rows are excluded from dialing
        # by design, so counting them as uncovered would understate the truth,
        # and counting them as covered would overstate it. They get their own line.
        routing = {
            lid for lid, rec in side["leads"].items()
            if ((rec.get("channels") or {}).get("phone") or {}).get("confidence") in ROUTING
        }
        # "Has a phone" is not the same as "can be dialed", and the gap between
        # the two is invisible from deals.json. lib/dialer.ts normalizePhone()
        # returns "" for anything that is not 10 digits (or 11 starting with 1),
        # and buildQueue drops an empty phone — so a lead carrying "253-3346"
        # reads as covered in the store and is silently absent from the queue.
        # Seven leads are in exactly that state. Count what the DIALER counts.
        own_ids = {d["id"] for d in deals if dialable(str((d.get("channels") or {}).get("phone") or ""))}
        malformed = [
            d for d in deals
            if str((d.get("channels") or {}).get("phone") or "").strip()
            and not dialable(str((d.get("channels") or {}).get("phone") or ""))
        ]
        # MIRROR THE DIALER'S EXCLUSIONS, NOTHING ELSE.
        #
        # The first version of this invented one. It dropped every row whose
        # TITLE matched phones.py's CORPORATE_BRANDS, on the assumption that the
        # board hides those. The board hides on `deal.segment === "corporate"`,
        # which lib/segment.ts DERIVES ON READ from an ownership rule -- a
        # different rule, applied at a different layer. The result: 37 rows left
        # the denominator, 21 of them carrying working local NJ numbers
        # (Howard Hanna Rand Hoboken 201-653-3933, Corcoran Sawyer Smith
        # 201-610-1010), and the coverage percentage went UP because real
        # dialable leads had been deleted from the count.
        #
        # That is the same failure as the extension bug this file exists to
        # catch: a Python mirror quietly disagreeing with the TypeScript truth.
        # `enterprise:` is the only exclusion buildQueue applies that does not
        # depend on derived state, so it is the only one asserted here.
        #
        # And hidden-by-default is NOT undialable. A corporate-owned office has
        # a phone and a human on it; Kenneth's rule says it is the wrong BUYER,
        # which is a targeting call, not a reachability fact. Conflating the two
        # is how a coverage number starts flattering itself.
        enterprise = [d for d in deals if str(d.get("source") or "").startswith("enterprise:")]
        workable = [d for d in deals if d not in enterprise]
        # Placeholders stay IN the denominator. They have no number and can
        # never get one, and hiding them would inflate the percentage by
        # removing the leads that are hardest to fix. Counted, then named.
        placeholders = [d for d in workable if PLACEHOLDER.search(d.get("title", ""))]
        corporate = [
            d for d in workable
            if ph.CORPORATE_BRANDS.search(f"{d.get('title','')} {d.get('subtitle','')}")
        ]
        brandless = workable
        reachable = [d for d in brandless if d["id"] in own_ids or d["id"] in routing]
        filled = [d for d in brandless if d["id"] not in own_ids and d["id"] in routing]
        pct = 100.0 * len(reachable) / len(brandless) if brandless else 0.0

        no_number = [d for d in brandless if d not in reachable]
        ph_no_number = [d for d in placeholders if d not in reachable]
        corp_reachable = [d for d in corporate if d in reachable]

        print(f"pipeline rows                     {len(deals)}")
        print(f"  enterprise batch (no channel of any kind, not dialed)"
              f" {len(enterprise)}")
        print(f"  DENOMINATOR (what the dialer can reach)"
              f"       {len(brandless)}")
        print()
        print(f"reachable by phone                {len(reachable)}  ({pct:.1f}%)")
        print(f"  a number in deals.json          {len(reachable) - len(filled)}")
        print(f"  filled in by enrichment         {len(filled)}")
        print(f"still no number                   {len(no_number)}")
        print(f"  of those, placeholder slots     {len(ph_no_number)}"
              f"   (no firm named — nothing to look up)")
        print(f"  real firms still to work        {len(no_number) - len(ph_no_number)}")
        print()
        print(f"corporate-owned brands            {len(corporate)} rows, "
              f"{len(corp_reachable)} with a number")
        print("  hidden from the default dial view by lib/segment.ts (wrong BUYER),")
        print("  but reachable — that is a targeting call, not a coverage gap.")
        if malformed:
            print()
            print(f"!! {len(malformed)} leads carry a phone value the dialer cannot use")
            print("   (not 10 digits — they read as covered and never enter the queue)")
            for d in malformed:
                print(f"     {d['title'][:40]:40} {(d.get('channels') or {}).get('phone')}")
        print()
        print("routed residual: areas/auctus/enrich/phone-gap.md")
        print("  regenerate:    python bin/enrich/discover.py --worklist")
        return 0

    if args.check:
        bad = 0
        for lid, rec in side["leads"].items():
            entry = ((rec.get("channels") or {}).get("phone") or {})
            val = entry.get("value")
            if not val:
                continue
            digits = re.sub(r"\D", "", val)
            if len(digits) != 10 or digits[:3] not in ph.US_AREA:
                print(f"  bad number on {lid}: {val}")
                bad += 1
            if entry.get("confidence") in ROUTING and not entry.get("sources"):
                print(f"  routing number with no source on {lid}")
                bad += 1
            if lid not in by_id:
                print(f"  sidecar entry for a lead not in deals.json: {lid}")
                bad += 1
        total = sum(
            1 for r in side["leads"].values()
            if ((r.get("channels") or {}).get("phone") or {}).get("confidence") in ROUTING
        )
        print(f"{len(side['leads'])} entries, {total} routing numbers, {bad} problems")
        return 1 if bad else 0

    if not args.lead_id:
        return fail("--id is required")
    if args.lead_id not in by_id:
        return fail(f"no lead '{args.lead_id}' in deals.json — check the id, do not invent one")
    lead = by_id[args.lead_id]

    entry = side["leads"].setdefault(args.lead_id, {"attempts": 0, "channels": {}})
    entry["attempts"] = int(entry.get("attempts", 0)) + 1
    entry["last_run"] = time.strftime("%Y-%m-%d")

    if args.skip:
        entry["last_miss"] = args.skip
        ph.save_sidecar(side)
        print(f"noted: {lead['title']} — {args.skip}")
        return 0

    if not args.phone:
        return fail("--phone or --skip is required")
    if not args.source:
        return fail("--source is required: a number with no page it was read on is a guess")
    parsed = urlparse(args.source)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        return fail(f"--source must be a http(s) URL, got {args.source!r}")

    # deals.json wins. Enrichment fills holes; it does not correct the human store.
    if str((lead.get("channels") or {}).get("phone") or "").strip():
        return fail(f"'{args.lead_id}' already has a phone in deals.json — nothing to fill")

    digits = re.sub(r"\D", "", args.phone)
    if digits.startswith("1") and len(digits) == 11:
        digits = digits[1:]
    if len(digits) != 10:
        return fail(f"{args.phone!r} is not a 10-digit NANP number")
    area = digits[:3]
    if area in ph.TOLL_FREE:
        return fail(
            f"{args.phone} is toll-free — that is usually the website vendor's line, not the firm's"
        )
    state = (args.state or "").strip().upper() or ph.lead_state(lead)
    if state and state not in ph.US_STATES:
        return fail(f"--state {args.state!r} is not a US state code")
    if area not in ph.allowed_codes(state):
        where = state or "the Tri-State (lead's state unknown)"
        return fail(
            f"area code {area} ({ph.US_AREA.get(area, 'not a US code')}) is not local to {where}. "
            "If the firm really is in that state, pass --state XX; otherwise the number is "
            "probably a franchise HQ or vendor line -- do not record it."
        )
    if re.search(r"\bfax\b", args.method, re.I):
        return fail("that method describes a fax line")

    fmt = f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
    entry.setdefault("channels", {})["phone"] = {
        "value": fmt,
        "confidence": args.confidence,
        "method": args.method or "found by bosch and read on the source page",
        "sources": [args.source],
        "harvested_by": "bosch via bin/enrich/record.py",
        "state": state or None,
        "market_tier": ph.market_tier(state),
    }
    entry.pop("last_miss", None)
    ph.save_sidecar(side)
    print(f"recorded: {lead['title']} -> {fmt} ({args.confidence})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
