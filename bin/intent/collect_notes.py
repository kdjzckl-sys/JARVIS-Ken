"""Collector 1 of 3 -- mine intent signals already sitting in BMW's deal notes.

Zero network, zero tokens, zero keys. This exists because the finding that started
the intent layer was that BMW has been WRITING intent signals into a free-text
field for months and nothing has ever read them. 789 of 860 leads carry a
"Signal:" segment. Before buying a single external feed, harvest that.

Note format BMW emits (segments separated by a middot):
  <human context> | Signal: <trigger text> | src: <urls> | BMW fit 5 / signal 4 / reach 4 | <City, ST>

Two signals come out of each note:
  1. the trigger text, keyword-classified into the taxonomy (deterministic)
  2. BMW's own 0-5 "signal" sub-score, carried as a weak prior scaled to its value

DATING. A note carries no timestamp, so the observation date is the deal's
updated/created stamp -- EXCEPT where the trigger text names its own effective
date ("eff 6/11/2025", "since 1/13/2025", "live 2025-01-13"), which is used
instead. A regulatory trigger should decay from the day it took effect, not from
the day BMW happened to write it down.

Usage:
  python bin/intent/collect_notes.py            # dry run, prints the histogram
  python bin/intent/collect_notes.py --apply    # append to the signal store
"""
import argparse
import os
import re
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import append_signals, load_deals, load_taxonomy  # noqa: E402

# Keyword -> signal type. Ordered: the FIRST rule that matches inside a group
# wins, so put the specific ones above the generic ones.
RULES = [
    ("funding", r"\b(raise[sd]?|raising|funding round|seed round|series [a-e]\b|acquired by|acquisition of|acquires|merger with|recapitaliz|new capital|investment from|backed by)\b"),
    ("leadership_change", r"\b(new (coo|cto|cio|ceo|president|director of operations|head of)|appoint(s|ed|ment)|names? new|hired as (coo|cto|ceo)|promoted to (coo|cto|ceo|president)|steps down|succeed(s|ed) as|leadership (change|transition))\b"),
    ("hiring_ops", r"\b(operations (manager|coordinator|associate|director)|transaction coordinator|office manager|admin(istrative)? (assistant|coordinator)|back[- ]office|listing coordinator|deal desk)\b"),
    ("hiring_tech", r"\b(automation (lead|engineer|specialist)|ai (engineer|lead|specialist)|data (analyst|engineer)|crm (admin|manager)|systems (analyst|admin)|it manager|technolog(y|ist) (lead|manager|director))\b"),
    ("hiring_growth", r"\b(hiring spree|headcount growth|expanding the team|recruit(ing|ed) \d+|added \d+ agents?|agent count (grew|up)|now \d{2,} agents)\b"),
    ("expansion", r"\b(new office|second office|opens? (an? )?(office|location|branch)|expand(s|ing|ed)? (into|to)|new market|entered the .{0,20} market|portfolio (growth|expansion)|added \d+ (buildings|units|doors|listings))\b"),
    ("tech_install", r"\b(adopt(s|ed|ing)|implement(s|ed|ing)|rolled out|migrat(es|ed|ing) to|switch(es|ed|ing) to|deploy(s|ed)|no in-house (ai|tech)|built ?with|salesforce|hubspot|follow ?up ?boss|dotloop|skyslope|appfolio|buildium|yardi|rentmanager)\b"),
    ("regulatory", r"\b(fare[- ]act|ll ?119|local law|nar[- ]settlement|dcwp|compliance (mandate|deadline|retool)|new (rule|regulation|ordinance|law)|eff(ective)? \d|mandate|licensure|rent[- ](control|levelling|leveling|stabiliz)|good[- ]cause eviction|fincen|beneficial ownership|registration deadline)\b"),
    ("expansion", r"\b(rebrand(s|ed|ing)?|new affiliat(e|ion)|joins? .{0,24}(network|affiliate|brand)|launch(es|ed) (a|its|the) (office|brand|division|desk))\b"),
]

# Triggers BMW explicitly wrote as ABSENT, or that are firmographics wearing a
# signal label. These emit NOTHING. Scoring them would hand the same points to
# hundreds of leads, and an intent score that does not discriminate is not an
# intent score -- it is a constant added to fit.
NEGATIVE = re.compile(
    r"^\s*(name-only|no signal|no dated|none found|no trigger|unverified\b.{0,20}$)"
    r"|\bno (dated |public )?(signal|trigger)\b"
    r"|^\s*(compass|kw|keller|remax|re/max|century ?21|coldwell|howard hanna|sotheby|christie)\b.{0,30}franchise"
    r"|^\s*franchise overlay",
    re.I,
)
# One type per GROUP at most. A trigger naming two different hiring roles is one
# hiring fact, not two -- double-counting a sentence is the classic way a
# home-made intent score inflates itself.
GROUPS = {
    "funding": "event", "leadership_change": "event", "expansion": "event",
    "hiring_ops": "hiring", "hiring_tech": "hiring", "hiring_growth": "hiring",
    "tech_install": "tech", "regulatory": "reg",
}

SEP = "·"  # the middot BMW separates note segments with
SIGNAL_SEG = re.compile(r"Signal:\s*(.+?)(?=\s" + SEP + r"\s(?:src:|BMW fit)|$)", re.I | re.S)
BMW_SCORE = re.compile(r"BMW fit \d+ / signal (\d+) / reach \d+", re.I)
SRC_SEG = re.compile(SEP + r"\s*src:\s*([^" + SEP + r"]+)", re.I)

_LEAD = r"(?:eff\.?(?:ective)?|since|as of|live|starting|begins?|deadline|dated)\s+"
DATE_MDY = re.compile(r"\b" + _LEAD + r"(\d{1,2})/(\d{1,2})/(\d{4})\b", re.I)
DATE_ISO = re.compile(r"\b" + _LEAD + r"(\d{4})-(\d{2})-(\d{2})\b", re.I)
# A bare ISO date anywhere in the trigger -- BMW routinely parenthesises the
# event date, e.g. "...opened its first NJ office (2025-02-12)".
DATE_BARE = re.compile(r"\b(\d{4})-(\d{2})-(\d{2})\b")


def trigger_date(text):
    """The ISO date the trigger names for ITSELF, or None if it never says.

    None is meaningful, not a nuisance: it is the difference between "this
    happened on the 12th" and "BMW wrote this down on the 19th". The caller
    records which one it used (see the `dated` flag), because decay and surge
    must never treat a re-ingest stamp as event freshness.
    """
    m = DATE_MDY.search(text)
    if m:
        mo, dy, yr = m.groups()
        return "%s-%02d-%02d" % (yr, int(mo), int(dy))
    for rx in (DATE_ISO, DATE_BARE):
        m = rx.search(text)
        if m:
            return "-".join(m.groups()[-3:])
    return None


def classify(text):
    """Return the taxonomy types this trigger text supports (max one per group).

    Empty list means "BMW wrote prose here, but it is not a time-bound buying
    trigger" -- a scale stat, a franchise tag, or an explicit 'no signal'. Those
    are dropped, not downgraded.
    """
    if NEGATIVE.search(text):
        return []
    hits, groups_used = [], set()
    for typ, pat in RULES:
        g = GROUPS[typ]
        if g in groups_used:
            continue
        if re.search(pat, text, re.I):
            hits.append(typ)
            groups_used.add(g)
    return hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="write to the signal store")
    ap.add_argument("--rebuild", action="store_true",
                    help="drop every existing bmw-note signal first. Safe: this collector "
                         "is deterministic over deals.json, so its rows are derived data. "
                         "Signals from other sources are untouched.")
    args = ap.parse_args()

    tax = load_taxonomy()["signals"]
    deals = load_deals()["deals"]
    out, hist, fellthrough = [], Counter(), []
    undated = 0

    for d in deals:
        notes = d.get("notes") or ""
        lead = d.get("id") or ""
        if not lead:
            continue
        stamp = d.get("updated") or d.get("created") or ""
        src_m = SRC_SEG.search(notes)
        src = (src_m.group(1).strip() if src_m else "bmw-note")[:180]

        for m in SIGNAL_SEG.finditer(notes):
            trig = " ".join(m.group(1).split())[:400]
            if not trig:
                continue
            types = classify(trig)
            if not types:
                # DROPPED, not downgraded. See classify().
                fellthrough.append((lead, trig[:90]))
                continue
            event_date = trigger_date(trig)
            observed = event_date or stamp
            for t in types:
                if t not in tax:
                    continue
                hist[t] += 1
                if not event_date:
                    undated += 1
                out.append({
                    "lead_id": lead, "type": t, "source": "bmw-note", "tier": tax[t]["tier"],
                    "observed": observed, "dated": bool(event_date),
                    "evidence": trig, "provenance": src, "magnitude": 1.0,
                })

        sm = BMW_SCORE.search(notes)
        if sm:
            n = int(sm.group(1))
            if n > 0:
                hist["bmw_signal_note"] += 1
                out.append({
                    "lead_id": lead, "type": "bmw_signal_note", "source": "bmw-note",
                    "tier": tax["bmw_signal_note"]["tier"], "observed": stamp, "dated": False,
                    "evidence": "BMW signal sub-score %d/5" % n, "provenance": "bmw:master",
                    "magnitude": round(n / 5.0, 2),
                })

    print("notes miner: %d deals scanned -> %d signals" % (len(deals), len(out)))
    print("  %d carry no event date of their own -> stamped with the note's date and"
          " flagged dated=false, so surge ignores them" % undated)
    for t, n in hist.most_common():
        print("  %-20s %5d" % (t, n))
    if fellthrough:
        print("  %d trigger texts DROPPED (not a time-bound buying trigger); sample:" % len(fellthrough))
        for lead, t in fellthrough[:6]:
            print("    %s: %s" % (lead, t))

    if not args.apply:
        print("\nDRY RUN -- nothing written. Re-run with --apply.")
        return
    if args.rebuild:
        from _lib import STORE, load_signals, write_jsonl_atomic
        keep = [s for s in load_signals() if s.get("source") != "bmw-note"]
        dropped = len(load_signals()) - len(keep)
        write_jsonl_atomic(STORE, keep)
        print("rebuild: dropped %d bmw-note rows, kept %d from other sources" % (dropped, len(keep)))
    added, dupes = append_signals(out)
    print("\nwrote %d new signals (%d already in store)" % (added, dupes))


if __name__ == "__main__":
    main()
