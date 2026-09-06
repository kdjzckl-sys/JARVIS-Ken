"""Measure the lexicon against real corpora, then replace invented thresholds
with percentiles of this repo's own writing.

  python bin/slop/calibrate.py                  # measure + report, write nothing
  python bin/slop/calibrate.py --write          # write baseline.json
  python bin/slop/calibrate.py --propose        # + lexicon.proposed.json
  python bin/slop/calibrate.py --limit 200      # sample, for a fast pass

WHY THIS EXISTS

Every threshold in a freshly built lexicon is a number somebody chose. Upstream
chose most of them; the rest came from convention. Neither was measured against
the writing it will actually judge. docs/learning-layers-audit.md is a
post-mortem of exactly this: hand-set weights that had never been checked
against an outcome, one of which turned out to be INVERTED at the top.

So: score three declared corpora, report the distribution, and set each
threshold at a percentile of the corpus rather than at a guess.

THE THREE CORPORA, AND WHAT EACH CAN AND CANNOT SUPPORT

  agents   ~950 briefs written by the JARVIS fleet. Dense, real, and available
           today. It is the reference for "what does machine-drafted prose look
           like HERE" -- which is the question that actually matters, since the
           fleet writes in Kenneth's name.
  posted   The pieces Kenneth actually published. Small (n<20). Enough to sanity
           -check a direction, nowhere near enough to fit a weight.
  human    Prose Kenneth wrote himself, unaided. CURRENTLY EMPTY, and that is
           the honest state -- there is no verified human-written corpus in this
           repo. Everything in areas/content was drafted by an agent, including
           the pieces he posted. Until this has entries, NO separation number
           this layer produces is a human-vs-machine result, and the report says
           so rather than quietly reporting the agents-vs-posted gap as if it
           were one.

That last paragraph is the whole reason this file refuses to print an AUC.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import (BASELINE, CORPORA, HERE, PROPOSED, REPO, TODAY,  # noqa: E402
                  extract_prose, load_lexicon, read_json, read_text,
                  write_json_atomic, words)
from score import RuleSet, function_word_profile, score_text  # noqa: E402

DEFAULT_CORPORA = {
    "agents": {
        "_doc": "Prose written by the JARVIS agent fleet. The reference for "
                "machine-drafted style in this repo.",
        "globs": ["JARVIS/wiki/raw/agents/**/*.md", "areas/**/brief.md"],
    },
    "posted": {
        "_doc": "Pieces Kenneth actually published. Agent-DRAFTED, "
                "human-selected -- a publication signal, not an authorship one.",
        "globs": ["areas/content/*/archive/*.md"],
    },
    "human": {
        "_doc": "Prose Kenneth wrote himself, unaided. Drop files in "
                "bin/slop/corpus/human/ to populate. EMPTY IS THE HONEST "
                "STATE -- do not backfill it with agent output to make the "
                "numbers look better; that would poison every comparison this "
                "layer ever makes.",
        "globs": ["bin/slop/corpus/human/*.md", "bin/slop/corpus/human/*.txt"],
    },
}

PERCENTILES = (5, 25, 50, 75, 90, 95)


def pctile(sorted_vals, p):
    if not sorted_vals:
        return None
    k = (len(sorted_vals) - 1) * (p / 100.0)
    lo, hi = int(k), min(int(k) + 1, len(sorted_vals) - 1)
    return round(sorted_vals[lo] + (sorted_vals[hi] - sorted_vals[lo]) * (k - lo), 4)


def collect(globs, limit=None):
    import glob as g
    paths = []
    for pat in globs:
        paths.extend(g.glob(os.path.join(REPO, pat), recursive=True))
    paths = sorted(set(paths))
    if limit:
        paths = paths[:limit]
    return paths


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--propose", action="store_true")
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--min-words", type=int, default=80,
                    help="skip documents shorter than this")
    a = ap.parse_args()

    corpora = read_json(CORPORA) or DEFAULT_CORPORA
    lex = load_lexicon()
    rules = RuleSet(lex)

    # SECOND PASS. fleet_delta needs a reference profile that only a previous
    # calibration can have built, so pass one is blind to it and pass two
    # measures it. Chicken-and-egg, resolved by running this twice rather than
    # by pretending the feature was measured on the run that created it.
    prior = read_json(BASELINE) or {}
    prior_profile = prior.get("function_word_profile")
    if prior_profile:
        print("(second pass: scoring WITH the stored function-word profile, "
              "so fleet_delta is measured)\n")

    per_corpus = {}
    agent_tokens = []

    for name, spec in corpora.items():
        paths = collect(spec["globs"], a.limit)
        feats = defaultdict(list)
        scores, famhits, ndocs, nwords = [], Counter(), 0, 0
        for p in paths:
            try:
                raw = read_text(p)
            except Exception:
                continue
            toks = words(extract_prose(raw))
            if len(toks) < a.min_words:
                continue
            r = score_text(raw, rules, prior_profile)
            ndocs += 1
            nwords += r["words"]
            scores.append(r["score"])
            if name == "agents":
                agent_tokens.append(toks)
            for fname, d in r["structural"].items():
                if d["value"] is not None:
                    feats[fname].append(d["value"])
            for fam, d in r["families"].items():
                famhits[fam] += 1          # documents touched, not raw hits
        per_corpus[name] = dict(
            docs=ndocs, words=nwords, _doc=spec.get("_doc", ""),
            score=dict(n=len(scores), **{
                "p%d" % p: pctile(sorted(scores), p) for p in PERCENTILES}),
            structural={f: dict(n=len(v), **{
                "p%d" % p: pctile(sorted(v), p) for p in PERCENTILES})
                for f, v in feats.items()},
            family_doc_rate={f: round(c / ndocs, 4)
                             for f, c in famhits.items()} if ndocs else {},
        )

    ag = per_corpus.get("agents", {})
    profile = (function_word_profile(agent_tokens)
               if len(agent_tokens) >= 30 else None)

    baseline = dict(
        generated=TODAY,
        _doc="Measured distribution of every slop feature over this repo's own "
             "corpora. Written by bin/slop/calibrate.py. score.py reads "
             "function_word_profile from here to activate fleet_delta.",
        min_words=a.min_words,
        corpora=per_corpus,
        function_word_profile=profile,
        function_word_profile_note=(
            "Reference is the AGENT corpus, so fleet_delta answers 'how much "
            "does this read like the fleet' -- NOT 'was this written by a "
            "human'. Those are different questions and only the first one has "
            "data behind it here."),
    )

    # --- report ------------------------------------------------------------
    print("CORPORA")
    for name, c in per_corpus.items():
        state = "EMPTY" if not c["docs"] else "%d docs / %s words" % (
            c["docs"], "{:,}".format(c["words"]))
        print("  %-8s %-24s %s" % (name, state, c["_doc"][:60]))
    print()

    if not per_corpus.get("human", {}).get("docs"):
        print("!! human corpus is EMPTY. No human-vs-machine separation can be")
        print("   computed, and none is reported below. Every number here is a")
        print("   distribution over agent-written or agent-drafted text.")
        print()

    print("SCORE DISTRIBUTION (current lexicon)")
    print("  %-8s %6s %6s %6s %6s %6s" % ("corpus", "p5", "p25", "p50", "p75", "p95"))
    for name, c in per_corpus.items():
        s = c["score"]
        if not s["n"]:
            continue
        print("  %-8s %6s %6s %6s %6s %6s" % (
            name, s["p5"], s["p25"], s["p50"], s["p75"], s["p95"]))
    print()

    print("STRUCTURAL FEATURES vs the agent corpus")
    print("  %-22s %8s %8s %8s   %8s %s" % (
        "feature", "p25", "p50", "p90", "threshold", "provenance"))
    proposals = {}
    for fname, spec in lex["structural"].items():
        d = ag.get("structural", {}).get(fname)
        if not d or not d["n"]:
            print("  %-22s %8s %8s %8s   %8s %s  NEVER OBSERVED" % (
                fname, "-", "-", "-", spec.get("threshold"),
                spec.get("provenance")))
            continue
        # An "above" feature should fire on the noisy tail, not on the median:
        # p75 of the fleet's own output. A "below" feature fires under p25.
        newthr = d["p75"] if spec["direction"] == "above" else d["p25"]
        note = ""
        # DEGENERATE CASE. If p75 is 0 for an "above" feature, the corpus simply
        # contains none of it (hashtags, emoji bullets). Proposing 0 would make
        # the rule fire on the very first occurrence -- turning "the fleet never
        # does this" into "everything is a violation". Keep the prior instead
        # and say why. Caught on the first calibration run.
        if spec["direction"] == "above" and (newthr is None or newthr <= 0):
            newthr = spec.get("threshold")
            note = "  (corpus has no signal - prior kept)"
        if newthr is not None:
            proposals[fname] = newthr
        print("  %-22s %8s %8s %8s   %8s %s -> %s%s" % (
            fname, d["p25"], d["p50"], d["p90"], spec.get("threshold"),
            spec.get("provenance"), newthr, note))
    print()

    print("FAMILY REACH (fraction of agent docs with >=1 hit)")
    fr = ag.get("family_doc_rate", {})
    live = {f: r for f, r in fr.items() if r > 0}
    dead = [f for f in lex["families"] if f not in live]
    for f, r in sorted(live.items(), key=lambda kv: -kv[1])[:14]:
        print("  %-28s %.3f" % (f, r))
    print("  ... %d families with any reach, %d NEVER FIRED on %d docs"
          % (len(live), len(dead), ag.get("docs", 0)))

    if not a.write and not a.propose:
        print("\n(report only - pass --write to save baseline.json)")
        return 0

    if a.write:
        write_json_atomic(BASELINE, baseline)
        print("\nwrote %s" % BASELINE)
        if profile:
            print("fleet_delta is now ACTIVE (profile from %d agent docs)"
                  % profile["n_docs"])
        else:
            print("fleet_delta stays INERT: needs >=30 agent docs, got %d"
                  % len(agent_tokens))

    if a.propose:
        import copy
        prop = copy.deepcopy(lex)
        for fname, newthr in proposals.items():
            old = prop["structural"][fname].get("threshold")
            prop["structural"][fname]["threshold"] = newthr
            if newthr != old:
                prop["structural"][fname]["provenance"] = "measured:agents-p75/p25"
        sc = ag.get("score", {})
        if sc.get("n"):
            prop["bands"].update(provenance="measured:agents",
                                 clean=sc["p25"], watch=sc["p50"],
                                 slop=sc["p90"])
        prop["_proposal"] = dict(
            date=TODAY, source="bin/slop/calibrate.py --propose",
            basis="agent corpus n=%d" % ag.get("docs", 0),
            rule="above-features -> corpus p75; below-features -> corpus p25; "
                 "bands -> score p25/p50/p90",
            note="NOT APPLIED. Review, then copy over lexicon.json. The layer "
                 "never promotes its own proposal -- same contract as "
                 "routing/apply.ps1 and bin/intent/reweight.py.")
        write_json_atomic(PROPOSED, prop)
        print("wrote %s  (proposal only, nothing applied)" % PROPOSED)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
