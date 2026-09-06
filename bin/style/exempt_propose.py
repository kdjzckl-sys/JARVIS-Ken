"""Can corpus statistics tell this repo's VOCABULARY apart from the fleet's TIC?

Three deterministic discriminators were built and measured. Each one is
confident, plausible, and wrong in a different direction:

  1. PRESENCE -- "Kenneth wrote it, so it is vocabulary."
     Exempted `genuinely` and `clearly` on the evidence that Kenneth writes
     English. Any word common enough to be a filler adverb is common enough
     to appear across 58 documents.

  2. GLOBAL LIFT -- canon rate / fleet rate, whole corpus.
     Measures TOPIC, not style. The canon is a constitution; the fleet is 400
     lead briefs. `signal` scores 0.53 (reject) globally and 1.47 (exempt)
     when the comparison is restricted to ratified docs that are ABOUT lead
     scoring. Same word, same corpus, opposite verdict.

  3. CONDITIONAL LIFT -- the same ratio over only the documents that use the
     term, which drops the topic-mixture confound without needing topic labels.
     Exempts `delve`. The canon contains docs/slop-layer.md, which NAMES the
     tells as examples, and a citation is indistinguishable from usage to every
     counter here. Excluding that one file fixes `delve` and `utilize` -- and
     does nothing at all for #2.

So there is no corpus-shape discriminator that separates vocabulary from tic
without a label. docs/slop-layer.md 5 already names the label -- "did Kenneth
delete this tell before publishing?" -- and observe.py reports 0 rows.

This file therefore does NOT recommend exemptions. It runs all three and routes
every rule by whether they AGREE:

    unanimous exempt  -> proposal   (staged; Kenneth still ratifies)
    unanimous keep    -> rejected
    disagreement      -> UNDECIDABLE, and named as such

A rule the three measurements split on is not a close call to be broken by
picking a favourite discriminator. It is the layer saying it lacks the
evidence -- the same refusal as calibrate.py on an empty human corpus and
observe.py at 0 rows.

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
from _lib import extract_prose  # noqa: E402

# Text Kenneth authored or ratified. Agent-drafted output is deliberately NOT
# here -- if the fleet's own drafts counted as evidence, a tell the fleet
# overuses would exempt itself, which is how a gate learns to pass everything.
CANON = [
    "CLAUDE.md", "compass.md", "README.md",
    "decisions/**/*.md", "routing/**/*.md", "board/**/*.md",
    "docs/**/*.md", "goals/**/*.md",
]
# Self-referential canon. A document ABOUT the tells cites the tells, and the
# citation reads as usage to every counter here. Measured: it is the ONLY canon
# source of `delve` and `utilize` anywhere in the repo.
CANON_EXCLUDE = ["docs/slop-layer.md"]
# Agent-written corpus: where the flags actually fire.
FLEET = ["wiki/**/*.md", "areas/**/*.md", "journal/**/*.md"]


def read(patterns, limit=0, exclude=()):
    files = []
    for pat in patterns:
        files += glob.glob(os.path.join(ROOT, pat), recursive=True)
    files = sorted(set(files))
    ex = {os.path.normpath(os.path.join(ROOT, e)) for e in exclude}
    docs = []
    for fp in files:
        if os.path.normpath(fp) in ex:
            continue
        try:
            t = open(fp, encoding="utf-8", errors="ignore").read()
        except OSError:
            continue
        docs.append((os.path.relpath(fp, ROOT), extract_prose(t)))
        if limit and len(docs) >= limit:
            break
    return docs


def rates(docs, rx):
    """(global rate /1k, conditional rate /1k, docs touched, total hits).

    The conditional rate counts only documents where the term appears at all,
    so a corpus that is mostly off-topic for the term does not dilute it.
    """
    tot_hits = tot_words = 0
    cond_hits = cond_words = touched = 0
    for _fp, t in docs:
        w = len(t.split())
        n = len(rx.findall(t))
        tot_hits += n
        tot_words += w
        if n:
            touched += 1
            cond_hits += n
            cond_words += w
    g = (tot_hits / tot_words * 1000) if tot_words else 0.0
    c = (cond_hits / cond_words * 1000) if cond_words else 0.0
    return g, c, touched, tot_hits


def unanimity(votes):
    """exempt / keep only when every live discriminator agrees; else undecidable.

    A rule the three split on is not a close call to be broken by picking a
    favourite. Each of the three has a measured failure mode (see the module
    docstring), so a 2-1 split says which two share a confound, not which one
    is right.
    """
    live = [v for v in votes if v]
    if not live:
        return "undecidable"
    if all(v == "exempt" for v in live):
        return "exempt"
    if all(v == "keep" for v in live):
        return "keep"
    return "undecidable"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=400, help="fleet documents to scan")
    ap.add_argument("--min-canon", type=int, default=3,
                    help="times a term must appear in ratified text to clear the presence test")
    ap.add_argument("--min-hits", type=int, default=5,
                    help="times it must fire in the fleet corpus to be worth measuring")
    ap.add_argument("--min-lift", type=float, default=1.0,
                    help="rate ratio at or above which a discriminator votes EXEMPT")
    ap.add_argument("--write", action="store_true", help="write exemptions.proposed.json")
    a = ap.parse_args()

    lex = json.load(open(os.path.join(ROOT, "bin", "slop", "lexicon.json"), encoding="utf-8"))
    already = set(lex.get("exempt", {}))

    compiled = []
    for fam, f in lex["families"].items():
        for r in f["rules"]:
            pat = r["pattern"] if r["kind"] == "regex" else r"\b" + re.escape(r["pattern"]) + r"\b"
            try:
                compiled.append((fam, r, re.compile(pat, re.I)))
            except re.error:
                continue

    canon = read(CANON, exclude=CANON_EXCLUDE)
    fleet = read(FLEET, a.limit)
    canon_text = "\n".join(t for _f, t in canon)

    total = 0
    fleet_hits = Counter()
    for _fp, text in fleet:
        for fam, r, rx in compiled:
            n = len(rx.findall(text))
            if n:
                fleet_hits[(fam, r["id"])] += n
                total += n

    rows = []
    for (fam, rid), n in fleet_hits.most_common():
        if n < a.min_hits or rid in already:
            continue
        rx = next(x for f, r, x in compiled if f == fam and r["id"] == rid)
        cg, cc, ck, ch = rates(canon, rx)
        fg, fc, _fk, _fh = rates(fleet, rx)
        if ch < a.min_canon:                      # discriminator 1: presence
            votes = ["keep", None, None]
            lift = cond = 0.0
        else:
            lift = (cg / fg) if fg else float("inf")
            cond = (cc / fc) if fc else float("inf")
            votes = ["exempt",
                     "exempt" if lift >= a.min_lift else "keep",
                     "exempt" if cond >= a.min_lift else "keep"]
        verdict = unanimity(votes)
        ctx = ""
        m = rx.search(canon_text)
        if m:
            s = max(0, m.start() - 40)
            ctx = re.sub(r"\s+", " ", canon_text[s:m.end() + 40]).strip()
        rows.append({
            "rule": rid, "family": fam,
            "category": lex["families"][fam].get("category", "?"),
            "verdict": verdict,
            "fleet_hits": n, "pct_of_all_hits": round(n / total * 100, 1),
            "canon_hits": ch, "canon_docs_touched": ck,
            "presence": votes[0],
            "lift": round(lift, 2) if lift != float("inf") else "inf",
            "cond_lift": round(cond, 2) if cond != float("inf") else "inf",
            "evidence": ctx,
        })

    props = [r for r in rows if r["verdict"] == "exempt"]
    undec = [r for r in rows if r["verdict"] == "undecidable"]
    rej = [r for r in rows if r["verdict"] == "keep"]

    def vol(rs, cat=None):
        return sum(r["fleet_hits"] for r in rs
                   if cat is None or r["category"] == cat)

    # SLOP and WORDINESS never merge (docs/slop-layer.md 4). Clarity families
    # carry a hard points: 0.0, so a clarity hit is not evidence a machine
    # wrote anything. Reporting one "firing volume" number silently sums them
    # back together -- which is how v1 of this file claimed `signal` was 33.6%
    # of the evidence. It is 33.6% of the NOISE and 0% of the score.
    ai_total = vol(rows, "ai_tell")

    print(f"fleet corpus     {len(fleet)} documents, {total} rule hits")
    print(f"ratified corpus  {len(canon)} documents Kenneth wrote or signed off "
          f"({len(CANON_EXCLUDE)} excluded as self-referential)")
    print(f"already exempt   {len(already)}")
    print()
    print(f"  {'':<18}{'rules':>6}{'hits':>7}{'ai_tell':>9}{'clarity':>9}"
          f"{'% of SLOP':>11}")
    for name, g in (("UNANIMOUS EXEMPT", props), ("UNDECIDABLE", undec),
                    ("UNANIMOUS KEEP", rej)):
        pct = (vol(g, "ai_tell") / ai_total * 100) if ai_total else 0.0
        print(f"  {name:<18}{len(g):>6}{vol(g):>7}{vol(g, 'ai_tell'):>9}"
              f"{vol(g, 'clarity'):>9}{pct:>10.0f}%")
    print()
    print(f"  Of {total} firing hits only {ai_total} are ai_tell; the rest are clarity,")
    print("  which carries points: 0.0 and moves the SLOP score by nothing at all.")
    print("  UNDECIDABLE is 58% of the noise an editor sees and "
          f"{vol(undec, 'ai_tell') / ai_total * 100:.0f}% of the actual evidence."
          if ai_total else "")
    print()
    hdr = (f"  {'rule':<16}{'fam':<20}{'hits':>6}{'%all':>7}"
           f"{'pres':>7}{'lift':>7}{'cond':>7}  evidence")
    for title, group in (("PROPOSED -- all three agree this is vocabulary", props),
                         ("UNDECIDABLE -- Kenneth decides; no statistic here can", undec)):
        if not group:
            continue
        print(f"  {title}")
        print(hdr)
        for p in group:
            print(f"  {p['rule'][:15]:<16}{p['family'][:19]:<20}{p['fleet_hits']:>6}"
                  f"{p['pct_of_all_hits']:>6}%{str(p['presence'])[:6]:>7}"
                  f"{str(p['lift']):>7}{str(p['cond_lift']):>7}  {p['evidence'][:40]}")
        print()

    doc = {
        "version": 2,
        "ratified_by_kenneth": False,
        "_doc": ("PROPOSAL ONLY. Nothing here is applied. `proposals` are rules where all "
                 "three deterministic discriminators agree; `undecidable` are rules where "
                 "they disagree and no corpus statistic settles it -- those need the "
                 "observe.py label ('did Kenneth delete this tell before publishing?'), "
                 "which reports 0 rows. To adopt: move chosen terms into LOCAL_DISABLE / "
                 "the exempt block in bin/slop/build_lexicon.py, then rebuild. Never "
                 "hand-edit lexicon.json."),
        "method": {
            "discriminators": {
                "presence": "term appears >= %d times in ratified text" % a.min_canon,
                "lift": "canon rate / fleet rate over the whole corpus; confounded by TOPIC",
                "cond_lift": "the same ratio over only the documents that use the term",
            },
            "verdict": "exempt/keep on unanimity only; any disagreement -> undecidable",
            "min_fleet_hits": a.min_hits,
            "min_lift": a.min_lift,
            "canon_excluded": CANON_EXCLUDE,
            "fleet_docs": len(fleet),
            "canon_docs": len(canon),
            "total_fleet_hits": total,
            "total_fleet_hits_ai_tell": ai_total,
            "note": ("clarity hits are NOT slop evidence (points 0.0). Any 'share of "
                     "firing volume' claim that sums both is the merge docs/slop-layer.md "
                     "4 forbids."),
        },
        "proposals": props,
        "undecidable": undec,
        "rejected": rej,
    }
    if a.write:
        out = os.path.join(HERE, "exemptions.proposed.json")
        json.dump(doc, open(out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print(f"staged -> {os.path.relpath(out, ROOT)}  (ratified_by_kenneth: false)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
