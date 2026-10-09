#!/usr/bin/env python3
"""Build the persona deck the live reps run against. Class C -- no LLM, no key.

THE CLASS GATE LIVES HERE
-------------------------
CLAUDE.md sec.8: Class A -- anything carrying client/prospect PII -- never leaves
Anthropic, from any seat, for any cost or speed argument, and Class A is the
DEFAULT. `areas/auctus/lambo/deals.json` is Class A without argument: 1,172 named
firms with named decision-makers and direct numbers.

A trainer that roleplays "you're Maria at Coccia Realty, Ray's gatekeeper" would
put a real person's identity into a third-party prompt every single rep. That is
not a rule to route around; it is the reason this file exists.

So a persona is built from COHORT STATISTICS, never from a row:

    segment         re-brokerage          (n=412 in the pipeline)
    size_band       2-10 agents           (modal band for that segment)
    role            gatekeeper            (55% of real connects)
    objections      weighted by what that segment ACTUALLY said

Nothing traceable to a firm or a human survives. The output carries no name, no
company, no number, no address -- and `assert_clean()` fails the build rather
than shipping one that does. THAT is the named, specific reason the roleplay lane
is Class B eligible: its input provably contains no identity. Remove the
anonymization and the lane goes back to Class A, where it cannot run at all.

Fidelity is not lost by this. A gatekeeper who says "he's in a meeting, send me
an email" is drill-identical whether she is called Maria or nothing at all. The
name was never the part that made the rep hard.

USAGE
  python bin/trainer/personas.py                # report the deck
  python bin/trainer/personas.py --write        # write library/personas.json
"""
import argparse
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib import (GT_CALLS, OBJECTIONS, PERSONAS, TODAY, load_deals,  # noqa: E402
                  read_json, read_jsonl, scrub_is_clean, write_json_atomic)

SEGMENT_LABELS = {
    "re-brokerage": "a residential real-estate brokerage",
    "mortgage": "a mortgage lender / loan-origination shop",
    "title": "a title & settlement agency",
    "property-mgmt": "a property-management company",
    "ib-pe-vc": "a boutique investment / private-equity firm",
    "other": "a small professional-services firm",
}

# Demeanours are drawn from what the tape actually shows, not from a personality
# catalogue. Every one of these is a real pattern in the recovered notes.
DEMEANORS = [
    ("brisk-screener", "Answers in three words. Screens hard and fast. Will ask what this is regarding before you finish your first sentence.",
     "what-is-this-about"),
    ("polite-deflector", "Warm, helpful-sounding, and completely immovable. Wants to take a message or give you an email address so the call can end pleasantly.",
     "send-me-an-email"),
    ("perpetually-unavailable", "The decision-maker is never at a desk -- showing property, in a meeting, out with a client. Treats every call as a scheduling problem.",
     "in-a-meeting"),
    ("flat-no", "Cuts you off inside ten seconds. Not rude, just done. May hang up mid-sentence.",
     "not-interested-flat"),
    ("distracted-owner", "Actually the decision-maker, actually busy, doing three things while you talk. Will give you thirty seconds if you earn them.",
     "not-right-now"),
]

DIFFICULTY = {
    "brisk-screener": 3, "polite-deflector": 4, "perpetually-unavailable": 3,
    "flat-no": 5, "distracted-owner": 4,
}

_SIZE = re.compile(r"\b(\d{1,4})\s*(?:\+)?\s*(?:agents?|employees?|people|brokers?|loan officers?|LOs?)\b", re.I)


def size_band(n: int) -> str:
    if n <= 1:
        return "solo"
    if n <= 10:
        return "2-10"
    if n <= 50:
        return "11-50"
    if n <= 200:
        return "51-200"
    return "200+"


def cohort_stats():
    """Aggregate the pipeline into shape-only statistics. No row ever escapes."""
    deals = load_deals()
    seg_counts, seg_sizes = Counter(), defaultdict(Counter)
    for d in deals:
        blob = f"{d.get('title','')} {d.get('subtitle','')} {str(d.get('notes',''))[:400]}"
        seg = "other"
        for key, pat in [
            ("mortgage", r"\bmortgage\b|\blending\b|\bloan\b|\bfunding\b"),
            ("title", r"\btitle\b|\bsettlement\b|\bescrow\b"),
            ("property-mgmt", r"\bproperty manage|\bmanagement\b"),
            ("ib-pe-vc", r"\bcapital\b|\bpartners\b|\bventure\b|\bequity\b|\badvisors\b"),
            ("re-brokerage", r"\brealt|\bbroker|\breal estate\b|\bhomes\b|\bproperties\b"),
        ]:
            if re.search(pat, blob, re.I):
                seg = key
                break
        seg_counts[seg] += 1
        m = _SIZE.search(blob)
        if m:
            try:
                seg_sizes[seg][size_band(int(m.group(1)))] += 1
            except ValueError:
                pass
    return seg_counts, seg_sizes


def objection_weights_by_segment():
    """What each segment ACTUALLY said, from the mined tape.

    Falls back to the global distribution for a segment with too few observations
    -- a per-segment weighting built on two calls is a stereotype, not a finding.
    """
    calls = read_jsonl(GT_CALLS)
    glob = Counter()
    per_seg = defaultdict(Counter)
    for c in calls:
        for o in c.get("objections", []):
            glob[o] += 1
            per_seg[c.get("segment", "other")][o] += 1
    return glob, per_seg


def build():
    seg_counts, seg_sizes = cohort_stats()
    glob, per_seg = objection_weights_by_segment()
    lib = {o["id"]: o for o in (read_json(OBJECTIONS) or {}).get("objections", [])}

    personas = []
    # Only segments with real pipeline presence get a persona. Building a deck
    # for a segment he never calls is practice for a call that never happens.
    for seg, n in seg_counts.most_common(5):
        if n < 10:
            continue
        band = (seg_sizes[seg].most_common(1) or [("2-10", 0)])[0][0]
        seg_obj = per_seg.get(seg, Counter())
        # >=4 observations before a segment's own distribution is trusted.
        weights = seg_obj if sum(seg_obj.values()) >= 4 else glob
        weight_src = "segment" if sum(seg_obj.values()) >= 4 else "global-fallback"
        top = [o for o, _ in weights.most_common(4)] or ["send-me-an-email"]

        for dem, blurb, signature in DEMEANORS:
            # Deck one persona per demeanour per segment, with the signature
            # objection guaranteed present plus the segment's real top ones.
            obj = list(dict.fromkeys([signature] + top))[:4]
            personas.append({
                "id": f"{seg}__{dem}",
                "role": "decision-maker" if dem == "distracted-owner" else "gatekeeper",
                "segment": seg,
                "segment_label": SEGMENT_LABELS.get(seg, seg),
                "cohort_n": n,
                "size_band": band,
                "demeanor": dem,
                "demeanor_brief": blurb,
                "difficulty": DIFFICULTY[dem],
                "objection_profile": obj,
                "objection_weight_source": weight_src,
                "objection_notes": {o: lib.get(o, {}).get("what_it_is", "") for o in obj},
                "_anonymized": True,
                "_derived_from": "cohort statistics only -- no deal row, no name, no number",
            })

    # Designed personas (inbound free call): no tape exists yet, so they are
    # hand-built from the market corpus and marked as such. Merged here so a
    # --write regenerate never silently drops them.
    designed = PERSONAS.with_name("designed.json")
    if designed.exists():
        import json as _json
        for p in _json.loads(designed.read_text(encoding="utf-8")).get("personas", []):
            p = dict(p, _anonymized=True, _designed=True,
                     _derived_from="designed from the 2026-10-07 market corpus -- NOT mined tape")
            personas.append(p)

    deck = {
        "generated": TODAY,
        "class": "B",
        "class_reason": ("Every persona is built from cohort statistics (segment counts, modal "
                         "size band, mined objection frequencies). No prospect name, company, "
                         "phone, email or address is present or derivable. Class A material "
                         "never enters this file, so the roleplay lane that reads it does not "
                         "carry Class A data. If that ever stops being true, this deck goes "
                         "back to Class A and the open lane cannot run it."),
        "personas": personas,
    }
    return deck


def assert_clean(deck) -> list:
    """Fail the build rather than ship a persona carrying identity."""
    bad = []
    for p in deck["personas"]:
        blob = " ".join(str(v) for v in p.values() if isinstance(v, (str, int)))
        if not scrub_is_clean(blob):
            bad.append(p["id"])
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()

    deck = build()
    bad = assert_clean(deck)
    if bad:
        print(f"\n  REFUSED -- identifying data in: {', '.join(bad)}\n")
        raise SystemExit(1)

    print(f"\n  PERSONA DECK  ({len(deck['personas'])} personas, class {deck['class']})\n")
    print(f"  {'id':<40} {'role':<15} {'diff':>4}  objections")
    print("  " + "-" * 92)
    for p in deck["personas"]:
        print(f"  {p['id']:<40} {p['role']:<15} {p['difficulty']:>4}  "
              f"{', '.join(p['objection_profile'][:3])}")
    print(f"\n  anonymization: CLEAN (no name / phone / email / url in any field)")

    if a.write:
        write_json_atomic(PERSONAS, deck)
        print(f"  wrote {PERSONAS.name}\n")
    else:
        print("  (dry run -- rerun with --write)\n")


if __name__ == "__main__":
    main()
