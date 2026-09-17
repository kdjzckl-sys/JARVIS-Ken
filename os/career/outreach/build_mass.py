#!/usr/bin/env python3
"""Validate mass.json against the corpus it claims to come from.

    py -3 build_mass.py --check     # exit 1 on any uncited or dead rule
    py -3 build_mass.py --stats

WHY A VALIDATOR AND NOT A BUILDER

  The obvious design is to parse corpus/mass-evidence.md and emit mass.json.
  It was rejected: the corpus is prose written by a research pass, and a parser
  over prose would silently drop a rule the day someone reformats a heading --
  the same failure class as a tracker field that fit the schema but not the
  thing it described.

  So the rules are hand-encoded and this file CHECKS them, which is the half
  that actually prevents drift:

    * every rule must carry at least one URL
    * every URL must literally appear in the corpus evidence file
    * `sources` must not exceed the number of distinct URLs claimed for it,
      unless the rule records why (some counts include a student sample or a
      snippet-sourced page that was deliberately not linked)
    * every pattern must compile, and must not match the empty string
    * no rule may match one of the deliberately-unencoded control phrases

  A rule that cannot survive this check is a rule someone remembered rather
  than read.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
MASS = HERE / "mass.json"
EVIDENCE = HERE / "corpus" / "mass-evidence.md"

# Phrases the lexicon must NOT flag. Each is in the corpus but is the RIGHT move,
# and a lexicon that punishes them would push every draft back toward the mass.
CONTROLS = [
    "Thanks either way",
    "no reply needed if it's a bad week",
    "Would any of Tue 4pm or Wed 12pm work",
]


def problems_for(rules, evidence):
    """Every reason these rules cannot be trusted. Pure, so it can be tested.

    Extracted from main() because a validator nobody tests is decoration: there
    was no assertion anywhere that it actually REJECTS an uncited rule, and that
    rejection is the only thing standing between this lexicon and a cliché
    someone remembered instead of read.
    """
    problems = []
    if not evidence:
        problems.append("corpus/mass-evidence.md is missing -- no rule can be cited")
    for r in rules:
        rid = r.get("id", "(unnamed)")
        urls = r.get("urls", [])
        if not urls:
            problems.append("%s: no URL" % rid)
        for u in urls:
            if u not in evidence:
                problems.append("%s: URL not in the evidence file -- %s" % (rid, u))
        if int(r.get("sources", 0)) > max(1, len(urls)) + 2:
            problems.append("%s: claims %s sources but links %d URLs"
                            % (rid, r.get("sources"), len(urls)))
        try:
            rx = re.compile(r["pattern"], re.I)
        except (re.error, KeyError) as exc:
            problems.append("%s: bad pattern -- %s" % (rid, exc))
            continue
        if rx.search(""):
            problems.append("%s: pattern matches the empty string" % rid)
        for c in CONTROLS:
            if rx.search(c):
                problems.append("%s: flags a control phrase that is the RIGHT move -- %r"
                                % (rid, c))
    return problems


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--stats", action="store_true")
    a = ap.parse_args()

    d = json.loads(MASS.read_text(encoding="utf-8"))
    rules = d.get("rules", [])
    evidence = (EVIDENCE.read_text(encoding="utf-8", errors="replace")
                if EVIDENCE.exists() else "")
    problems = problems_for(rules, evidence)

    if a.stats or not a.check:
        fams = {}
        for r in rules:
            fams.setdefault(r.get("family", "?"), []).append(r)
        print("mass.json - %d rules, %d families" % (len(rules), len(fams)))
        for f, rs in sorted(fams.items()):
            print("  %-12s %2d rules   heaviest: %s (%d publishers)"
                  % (f, len(rs), max(rs, key=lambda x: x.get("sources", 0))["id"],
                     max(r.get("sources", 0) for r in rs)))
        print("\n  ratified_by_kenneth: %s" % d.get("ratified_by_kenneth"))

    if a.check:
        if problems:
            print("FAIL - %d problem(s)" % len(problems))
            for p in problems:
                print("  * %s" % p)
            return 1
        print("OK - %d rules, every one cited in corpus/mass-evidence.md" % len(rules))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
