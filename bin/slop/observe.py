"""The learning half: record what Kenneth actually CHANGED, and reweight from it.

  python bin/slop/observe.py record --draft <path> --final <path> [--note ...]
  python bin/slop/observe.py record --draft <path> --killed   # never shipped
  python bin/slop/observe.py status
  python bin/slop/observe.py propose            # writes lexicon.proposed.json
  python bin/slop/observe.py apply              # refuses unless ratified

WHY A SECOND LEARNING LAYER, WHEN THE AUDIT SAYS DO NOT BUILD ONE

docs/learning-layers-audit.md Sec.3.4 is explicit: "Don't build a third learning
layer. There are now two, both correct, both starved. A third would be starved
too. The binding constraint across the whole stack is OUTCOME DENSITY."

That is the right rule and it is the reason this file is deliberately small. The
argument for building it anyway is one thing and one thing only: the FEATURES
here are already dense. 918 agent documents exist today, and calibrate.py has
already measured every threshold against them -- which is more than either
existing layer could do on the day it was built.

The LABELS are the starved half, exactly as the audit predicts, and this file
does not pretend otherwise:

  * `status` reports n and refuses to propose below the sample gate.
  * `propose` NEVER applies itself. Same contract as routing/apply.ps1 and
    bin/intent/reweight.py -- the loop stages, Kenneth ratifies.
  * A rule with too few observations reports INSUFFICIENT and its weight is not
    touched. A lift computed on four edits is noise wearing a decimal point.

THE LABEL, AND WHY IT IS THIS ONE

The outcome is not "did the post do well" -- engagement is a different question
with a different, much longer feedback loop, and `areas/content/*/performance
.jsonl` already owns it. The outcome here is narrower and far denser:

  DID KENNETH DELETE THIS TELL BEFORE PUBLISHING?

For every rule that fired on the draft, check whether it still fires on the
final. Survived = the flag was wrong, or at least ignorable. Removed = the flag
was worth raising. That is a real label, it needs no engagement data, and it
arrives the moment he edits -- which is the only moment in this whole stack that
already happens reliably.

`--killed` records a draft that never shipped at all. Those rows count as
evidence about the DRAFT, never about individual rules, because "he threw the
whole thing away" says nothing about which specific phrase was wrong.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import (LEXICON, PERF, PROPOSED, TODAY, append_jsonl, defang,  # noqa: E402
                  extract_prose, load_lexicon, read_json, read_jsonl,
                  read_text, write_json_atomic)
from score import RuleSet, score_text  # noqa: E402

# The sample gate. Below these, a family reports INSUFFICIENT and is not
# retouched. Chosen to match bin/intent/reweight.py's MIN_RESOLVED=40 in spirit
# and lowered to 25 because one edit here labels many rules at once, where one
# deal there labels exactly one lead.
MIN_OBSERVATIONS = 25
MIN_PER_ARM = 5
# A weight never moves more than this in one proposal. An unclamped multiplier
# lets a single unusual week rewrite the lexicon permanently.
CLAMP_LO, CLAMP_HI = 0.5, 2.0


def digest(text):
    return hashlib.sha256(text.encode("utf-8", "replace")).hexdigest()[:16]


def fired_rules(raw, rules):
    """Set of (family, rule_id) that matched, plus which structural features
    fired. Position is deliberately discarded -- we are asking whether the tell
    survived the edit, not whether it moved."""
    prose = defang(extract_prose(raw))
    hits, _ = rules.scan(prose)
    out = set()
    for fam, hl in hits.items():
        for rid, _got, _pos in hl:
            out.add((fam, rid))
    return out


def cmd_record(a, lex, rules):
    draft_raw = read_text(a.draft)
    d_rules = fired_rules(draft_raw, rules)
    d_score = score_text(draft_raw, rules)

    if a.killed:
        row = dict(date=TODAY, kind="killed", draft=a.draft,
                   draft_sha=digest(draft_raw), note=a.note or "",
                   draft_score=d_score["score"], draft_words=d_score["words"],
                   n_rules_fired=len(d_rules), removed=[], survived=[])
        append_jsonl(PERF, row)
        print("recorded KILLED draft: %d rule(s) fired, score %.1f"
              % (len(d_rules), d_score["score"]))
        print("counts as evidence about the draft, not about any single rule.")
        return 0

    if not a.final:
        print("need --final <path> or --killed", file=sys.stderr)
        return 2
    final_raw = read_text(a.final)
    f_rules = fired_rules(final_raw, rules)
    f_score = score_text(final_raw, rules)

    removed = sorted(d_rules - f_rules)
    survived = sorted(d_rules & f_rules)
    added = sorted(f_rules - d_rules)

    row = dict(date=TODAY, kind="edit", draft=a.draft, final=a.final,
               draft_sha=digest(draft_raw), final_sha=digest(final_raw),
               note=a.note or "",
               draft_score=d_score["score"], final_score=f_score["score"],
               draft_words=d_score["words"], final_words=f_score["words"],
               removed=["%s::%s" % r for r in removed],
               survived=["%s::%s" % r for r in survived],
               added=["%s::%s" % r for r in added])
    append_jsonl(PERF, row)

    print("recorded EDIT  %s -> %s" % (os.path.basename(a.draft),
                                       os.path.basename(a.final)))
    print("  score   %.1f -> %.1f" % (d_score["score"], f_score["score"]))
    print("  removed %d tell(s), survived %d, newly introduced %d"
          % (len(removed), len(survived), len(added)))
    if removed:
        print("  removed: %s" % ", ".join(r[1] for r in removed[:8]))
    if survived:
        print("  survived: %s" % ", ".join(r[1] for r in survived[:8]))
    return 0


def tally(rows):
    """Per family: how often its flags were removed vs survived an edit."""
    fam = defaultdict(lambda: dict(removed=0, survived=0, docs=0))
    edits = [r for r in rows if r.get("kind") == "edit"]
    for r in edits:
        seen = set()
        for key in r.get("removed", []):
            f = key.split("::")[0]
            fam[f]["removed"] += 1
            seen.add(f)
        for key in r.get("survived", []):
            f = key.split("::")[0]
            fam[f]["survived"] += 1
            seen.add(f)
        for f in seen:
            fam[f]["docs"] += 1
    return fam, edits


def cmd_status(a, lex, rules):
    rows = read_jsonl(PERF)
    fam, edits = tally(rows)
    killed = [r for r in rows if r.get("kind") == "killed"]
    total_obs = sum(v["removed"] + v["survived"] for v in fam.values())

    print("SLOP LEARNING LAYER")
    print("  store          %s" % PERF)
    print("  rows           %d  (%d edits, %d killed drafts)"
          % (len(rows), len(edits), len(killed)))
    print("  observations   %d rule-level labels" % total_obs)
    print("  sample gate    %d observations, %d per arm"
          % (MIN_OBSERVATIONS, MIN_PER_ARM))
    print()
    if not rows:
        print("  NOTHING RECORDED YET. This layer can score today and can learn")
        print("  nothing today, and those are different states. Record an edit:")
        print("    python bin/slop/observe.py record --draft d.md --final f.md")
        return 0
    if edits:
        deltas = [r["draft_score"] - r["final_score"] for r in edits
                  if r.get("final_score") is not None]
        if deltas:
            print("  mean score drop draft->final: %.1f over %d edit(s)"
                  % (sum(deltas) / len(deltas), len(deltas)))
            print()

    print("  %-26s %8s %8s %8s  %s" % ("family", "removed", "survived",
                                       "removal", "verdict"))
    for f, v in sorted(fam.items(), key=lambda kv: -(kv[1]["removed"] + kv[1]["survived"])):
        n = v["removed"] + v["survived"]
        rate = v["removed"] / n if n else 0
        gate = (n >= MIN_OBSERVATIONS and v["removed"] >= MIN_PER_ARM
                and v["survived"] >= MIN_PER_ARM)
        print("  %-26s %8d %8d %7.0f%%  %s"
              % (f, v["removed"], v["survived"], 100 * rate,
                 "measurable" if gate else "INSUFFICIENT"))
    return 0


def cmd_propose(a, lex, rules):
    rows = read_jsonl(PERF)
    fam, edits = tally(rows)
    import copy
    prop = copy.deepcopy(lex)
    changes, skipped = [], []

    for f, v in fam.items():
        if f not in prop["families"]:
            continue
        n = v["removed"] + v["survived"]
        if n < MIN_OBSERVATIONS or v["removed"] < MIN_PER_ARM \
                or v["survived"] < MIN_PER_ARM:
            skipped.append((f, n))
            continue
        # A family whose flags Kenneth deletes is a family worth trusting;
        # one whose flags he leaves in is one that is crying wolf.
        removal = v["removed"] / n
        mult = max(CLAMP_LO, min(CLAMP_HI, 2.0 * removal))
        old = prop["families"][f]["weight"]
        new = max(1, round(old * mult))
        if new != old:
            prop["families"][f]["weight"] = new
            prop["families"][f]["weight_provenance"] = \
                "measured:edit-removal-rate n=%d" % n
            prop["families"][f]["cap"] = max(new * 3, 6)
            changes.append((f, old, new, removal, n))

    print("PROPOSAL from %d edit row(s)" % len(edits))
    if not changes:
        print("  no family clears the sample gate. Nothing proposed, and that")
        print("  is the correct output -- %d family/families are below it."
              % len(skipped))
        return 0
    for f, old, new, removal, n in changes:
        print("  %-26s %d -> %d   (removal %.0f%%, n=%d)"
              % (f, old, new, 100 * removal, n))
    prop["_proposal"] = dict(
        date=TODAY, source="bin/slop/observe.py --propose",
        basis="%d edits, %d rule-level labels" % (len(edits),
              sum(v["removed"] + v["survived"] for v in fam.values())),
        rule="weight *= clamp(2 * removal_rate, %.1f, %.1f)" % (CLAMP_LO, CLAMP_HI),
        note="NOT APPLIED. Review, then `observe.py apply` -- which refuses "
             "while lexicon.ratified_by_kenneth is false.")
    write_json_atomic(PROPOSED, prop)
    print("\nwrote %s (staged only)" % PROPOSED)
    return 0


def cmd_apply(a, lex, rules):
    prop = read_json(PROPOSED)
    if not prop:
        print("no proposal at %s" % PROPOSED, file=sys.stderr)
        return 2
    if not lex.get("ratified_by_kenneth"):
        print("REFUSED: lexicon.json has ratified_by_kenneth:false.",
              file=sys.stderr)
        print("The layer stages; Kenneth ratifies. Set the flag deliberately, "
              "then re-run.", file=sys.stderr)
        return 1
    prop["ratified_by_kenneth"] = True
    write_json_atomic(LEXICON, prop)
    print("applied proposal to %s" % LEXICON)
    return 0


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("record")
    r.add_argument("--draft", required=True)
    r.add_argument("--final")
    r.add_argument("--killed", action="store_true")
    r.add_argument("--note", default="")

    sub.add_parser("status")
    sub.add_parser("propose")
    sub.add_parser("apply")

    a = ap.parse_args()
    lex = load_lexicon()
    rules = RuleSet(lex)
    return dict(record=cmd_record, status=cmd_status,
                propose=cmd_propose, apply=cmd_apply)[a.cmd](a, lex, rules)


if __name__ == "__main__":
    raise SystemExit(main())
