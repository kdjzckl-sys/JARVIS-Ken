"""Collector 4 of 4 -- turn actual inbound replies into tier-1 intent signals.

Zero network, zero tokens, zero keys.

WHY THIS EXISTS. `docs/learning-layers-audit.md` (2026-08-25) called this the
highest-value single change in the stack: `inbound_reply` is weighted 20 -- the
highest in the table, and described in signals.json as "the only signal that is
not an inference" -- and it had never once fired. `seam_check.py` reports five
DEAD seams holding 45% of the scorer's declared weight; this closes the biggest
one. The layer was 100% tier-3 inference until this ran.

THE SOURCE, AND WHY IT IS THE RIGHT ONE.
`areas/auctus/lambo/log.csv` is the append-only activity ledger. A reply lands
there as a stage-change row with `to_stage == replied`, dated, first-party, and
immutable. It is the ONLY durable record of a reply in the system:
`deals.json.stage` is a mutable current-state column that gets moved on -- both
known replies (Stanton 2026-06-12, Coldwell Banker Hoboken 2026-06-20) have
since been advanced or reverted out of `replied`, so reading the deal store
would find zero. Read the ledger, never the column.

WHAT THIS DELIBERATELY DOES NOT COLLECT.

1. STAGE ADVANCEMENT. `to_stage` in (meeting, proposal, won) is NOT emitted.
   That is precisely the LABEL `reweight.py` scores against. Feeding it back as
   a feature is label leakage -- the model would "learn" that leads which
   advanced are leads which advanced, and report a spectacular lift. This is the
   single most important line in this file.

2. OUTBOUND CALL CONNECTS. `/dial` dispositions (connected, callback,
   voicemail, gatekeeper, no-answer, not-interested) record whether Kenneth
   reached someone, not whether they volunteered a response. A connect is reach;
   a reply is intent. Whether `connected`/`callback` deserve their own tier-1
   type is a real question -- it is deferred past 2026-09-12, because the audit
   warns that a mid-flight taxonomy change invalidates the `regulatory` arm
   split that produces the system's first measured lift number.

3. FREE-TEXT NOTES. No keyword-sniffing for "replied"/"got back". A tier-1
   signal that is really a regex over prose is a tier-3 signal wearing a badge.

An unresolvable company name is SKIPPED and reported, never guessed into a
lead_id -- a signal filed against the wrong lead is worse than a missing one.

Usage:
  python bin/intent/collect_replies.py            # dry run, prints what it found
  python bin/intent/collect_replies.py --apply    # append to the signal store
"""
import argparse
import csv
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import DEALS, REPO, append_signals, load_deals, slugify  # noqa: E402

LOG = os.path.join(REPO, "areas", "auctus", "lambo", "log.csv")

# The one to_stage value that means "the lead answered".
REPLY_STAGE = "replied"

# Stages that are the LEARNER'S LABEL, not a feature. Listed explicitly so the
# exclusion is visible in review rather than implied by the absence of code.
LABEL_STAGES = {"meeting", "proposal", "won", "lost"}


def load_lead_index():
    """slug -> lead_id, built from the deal store. Two ways in: the deal's own id
    (already a slug) and a slug of its title, because log.csv records the display
    name and deals.json records both."""
    deals = load_deals()["deals"]
    idx = {}
    for d in deals:
        did = d.get("id")
        if not did:
            continue
        idx.setdefault(did, did)
        idx.setdefault(slugify(d.get("title") or ""), did)
    idx.pop("", None)
    return idx


def read_log():
    if not os.path.exists(LOG):
        sys.exit(f"intent: no activity log at {LOG}")
    with open(LOG, "r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def collect(rows, idx):
    sigs, unresolved, skipped_labels = [], [], Counter()
    for r in rows:
        to_stage = (r.get("to_stage") or "").strip().lower()
        if to_stage in LABEL_STAGES:
            skipped_labels[to_stage] += 1
            continue
        if to_stage != REPLY_STAGE:
            continue
        company = (r.get("company") or "").strip()
        lead_id = idx.get(slugify(company))
        if not lead_id:
            unresolved.append(company)
            continue
        frm = (r.get("from_stage") or "").strip() or "?"
        note = (r.get("notes") or "").strip()
        sigs.append({
            "lead_id": lead_id,
            "type": "inbound_reply",
            "source": "lambo-log",
            "tier": 1,
            "observed": (r.get("date") or "").strip()[:10],
            "dated": True,
            # Evidence is the ledger fact itself, not prose. It is also half the
            # idempotency key, so it must be stable across re-runs.
            "evidence": f"stage-change {frm} -> replied (lambo activity log)",
            "provenance": (r.get("source") or "").strip() or "lambo:log.csv",
            "magnitude": 1.0,
        })
    return sigs, unresolved, skipped_labels


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="append to the signal store")
    args = ap.parse_args()

    rows = read_log()
    idx = load_lead_index()
    sigs, unresolved, skipped = collect(rows, idx)

    print(f"log rows: {len(rows)}  |  deals indexed: {len(set(idx.values()))}")
    print(f"inbound_reply signals found: {len(sigs)}")
    for s in sigs:
        print(f"  {s['observed']}  {s['lead_id']:<38} {s['evidence']}")
    if skipped:
        tot = sum(skipped.values())
        print(f"\nnot collected -- {tot} stage-advance row(s) are the LEARNER'S LABEL, "
              f"never a feature: {dict(skipped)}")
    if unresolved:
        print(f"\nunresolved compan(ies) -- skipped, never guessed: {sorted(set(unresolved))}")

    if not args.apply:
        print("\nDRY RUN. Re-run with --apply to append.")
        return

    added, dupes = append_signals(sigs)
    print(f"\nappended {added} new, {dupes} already present.")


if __name__ == "__main__":
    main()
