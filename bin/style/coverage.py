"""Which flags can this stack answer, weighted by how often they actually fire?

The slop layer reports rule COUNTS. That flatters it. A layer with 628 rules
where the ten loudest carry no replacement is not 93%-uncovered in any way an
editor experiences -- it is uncovered on essentially every line they read.

So this measures coverage by HIT, over the fleet's real corpus, and prints the
uncovered rules in descending order of noise. That ordered list IS the work
queue: fix the top ten and most of what an editor sees becomes actionable.

Class C. No LLM, no keys, no network.
"""
import argparse
import glob
import json
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "bin", "slop"))
from _lib import extract_prose  # noqa: E402  -- the scorer's own preprocessor

# Reuse the scorer's preprocessor rather than reimplementing it. Scanning raw
# markdown measures the tables and code fences, not the writing: on the first
# run of this file the loudest "tell" in the whole corpus was the word "signal",
# 634 hits, and the top contexts were `| signal |` and `**bmw signal:**` -- a
# column header and a field label. Measure what the scorer scores.


def load():
    lex = json.load(open(os.path.join(ROOT, "bin", "slop", "lexicon.json"), encoding="utf-8"))
    rw = json.load(open(os.path.join(HERE, "rewrites.json"), encoding="utf-8"))
    return lex, rw


def prescription_for(rule, pairs):
    """A rule is COVERED if it names a replacement, an omission, or guidance."""
    if (rule.get("hint") or "").strip():
        return "hint"
    probe = rule["pattern"]
    if rule["kind"] == "regex":
        probe = re.sub(chr(92) * 2 + "b", "", probe)
    probe = probe.strip().lower()
    p = pairs.get(probe)
    if p:
        return "replace" if p["replace"] else ("omit" if p["omit"] else "note")
    return None


def corpus(limit, roots):
    files = []
    for r in roots:
        files += glob.glob(os.path.join(ROOT, r, "**", "*.md"), recursive=True)
    files.sort()
    out = []
    for fp in files:
        try:
            t = open(fp, encoding="utf-8", errors="ignore").read()
        except OSError:
            continue
        if len(t.split()) < 80:
            continue
        out.append((fp, extract_prose(t)))
        if limit and len(out) >= limit:
            break
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=500, help="documents to scan (0 = all)")
    ap.add_argument("--roots", default="wiki,areas,journal")
    ap.add_argument("--top", type=int, default=15)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--min-coverage", type=float, default=None,
                    help="gate mode: exit 1 if hit-weighted coverage falls below this")
    a = ap.parse_args()

    lex, rw = load()
    pairs = rw["pairs"]

    compiled = []
    for fam, f in lex["families"].items():
        for r in f["rules"]:
            pat = r["pattern"] if r["kind"] == "regex" else r"\b" + re.escape(r["pattern"]) + r"\b"
            try:
                compiled.append((fam, r, re.compile(pat, re.I), prescription_for(r, pairs)))
            except re.error:
                continue

    docs = corpus(a.limit, [s.strip() for s in a.roots.split(",")])
    hits = Counter()
    covered_hits = 0
    total_hits = 0
    by_kind = Counter()
    for _fp, text in docs:
        for fam, r, rx, cov in compiled:
            n = len(rx.findall(text))
            if not n:
                continue
            total_hits += n
            hits[(fam, r["id"], cov)] += n
            if cov:
                covered_hits += n
                by_kind[cov] += n

    rules_total = len(compiled)
    rules_cov = sum(1 for _f, _r, _x, c in compiled if c)
    hit_cov = (covered_hits / total_hits * 100) if total_hits else 0.0

    if a.json:
        print(json.dumps({
            "docs": len(docs), "hits": total_hits,
            "rule_coverage_pct": round(rules_cov / rules_total * 100, 1),
            "hit_coverage_pct": round(hit_cov, 1),
            "by_kind": dict(by_kind),
            "uncovered_top": [
                {"family": f, "rule": rid, "hits": n}
                for (f, rid, c), n in hits.most_common() if not c
            ][:a.top],
        }, indent=1))
    else:
        print(f"corpus            {len(docs)} documents (>=80 words), {total_hits} rule hits")
        print(f"rule coverage     {rules_cov}/{rules_total} rules carry a prescription "
              f"({rules_cov / rules_total * 100:.0f}%)")
        print(f"HIT coverage      {hit_cov:.0f}%  <- what an editor actually experiences")
        print(f"  by kind         {dict(by_kind)}")
        print()
        print(f"loudest rules with NOTHING to say ({a.top}):")
        print(f"  {'rule':<34}{'family':<26}{'hits':>6}")
        shown = 0
        for (fam, rid, cov), n in hits.most_common():
            if cov:
                continue
            print(f"  {rid[:33]:<34}{fam[:25]:<26}{n:>6}")
            shown += 1
            if shown >= a.top:
                break

    if a.min_coverage is not None and hit_cov < a.min_coverage:
        print(f"\nGATE FAIL: hit coverage {hit_cov:.1f}% < {a.min_coverage}%", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
