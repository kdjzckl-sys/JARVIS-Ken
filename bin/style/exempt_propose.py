"""Find flagged words that are actually this repo's OWN vocabulary.

The discriminator is deterministic and needs no model:

    A word that appears in the documents Kenneth WROTE AND RATIFIED --
    CLAUDE.md, compass.md, decisions/, routing/, board/, docs/ -- is
    vocabulary. It is not evidence a machine wrote a sentence.

`signal`, `drift`, `north-star` and `lands` are not hedges in this repo. They
are a lead-scoring noun, a section heading in CLAUDE.md 5, a defined routing
term, and the verb Kenneth uses for a shipped thing. A style layer that flags
them is measuring the subject matter.

Output is a PROPOSAL. It is never applied. Same contract as
routing/apply.ps1 and bin/slop/calibrate.py --propose: the layer stages,
Kenneth ratifies.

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
# Agent-written corpus: where the flags actually fire.
FLEET = ["wiki/**/*.md", "areas/**/*.md", "journal/**/*.md"]


def read(patterns, limit=0):
    files = []
    for pat in patterns:
        files += glob.glob(os.path.join(ROOT, pat), recursive=True)
    files = sorted(set(files))
    docs = []
    for fp in files:
        try:
            t = open(fp, encoding="utf-8", errors="ignore").read()
        except OSError:
            continue
        docs.append((os.path.relpath(fp, ROOT), extract_prose(t)))
        if limit and len(docs) >= limit:
            break
    return docs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=400, help="fleet documents to scan")
    ap.add_argument("--min-canon", type=int, default=3,
                    help="times a term must appear in ratified text to count as vocabulary")
    ap.add_argument("--min-hits", type=int, default=5,
                    help="times it must fire in the fleet corpus to be worth proposing")
    ap.add_argument("--min-lift", type=float, default=1.0,
                    help="canon rate / fleet rate; >1 means Kenneth uses it MORE than the fleet does")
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

    canon = read(CANON)
    fleet = read(FLEET, a.limit)
    canon_text = "\n".join(t for _f, t in canon)

    # Rates, never raw counts. The canon is ~58 documents and the fleet sample
    # is 400 -- comparing raw counts would call every ordinary English word
    # "fleet inflation" purely because the fleet corpus is bigger.
    canon_words = max(1, len(canon_text.split()))
    fleet_words = max(1, sum(len(t.split()) for _f, t in fleet))

    hits = Counter()
    canon_hits = Counter()
    canon_where = {}
    contexts = {}
    total = 0
    for _fp, text in fleet:
        for fam, r, rx in compiled:
            n = len(rx.findall(text))
            if n:
                hits[(fam, r["id"])] += n
                total += n

    for fam, r, rx in compiled:
        key = (fam, r["id"])
        if hits[key] < a.min_hits:
            continue
        c = len(rx.findall(canon_text))
        canon_hits[key] = c
        if c:
            where = [fp for fp, t in canon if rx.search(t)][:4]
            canon_where[key] = where
            m = rx.search(canon_text)
            if m:
                s = max(0, m.start() - 40)
                contexts[key] = re.sub(r"\s+", " ", canon_text[s:m.end() + 40]).strip()

    props, rejected = [], []
    for key, n in hits.most_common():
        if n < a.min_hits or canon_hits.get(key, 0) < a.min_canon:
            continue
        fam, rid = key
        if rid in already:
            continue
        # LIFT is the discriminator that presence alone is not.
        #   lift = (rate in Kenneth's ratified text) / (rate in agent drafts)
        # A term he DEFINES is denser in his own constitution than in the
        # fleet's output: lift > 1, vocabulary, exempt it. A term the fleet
        # INFLATES is denser in the drafts: lift < 1, that is the tell, keep
        # flagging it. Presence alone cannot tell these apart -- it exempted
        # "genuinely" and "clearly" on the evidence that Kenneth writes English.
        lift = (canon_hits[key] / canon_words) / (n / fleet_words)
        if lift < a.min_lift:
            rejected.append((rid, fam, n, round(lift, 2)))
            continue
        props.append({
            "rule": rid,
            "family": fam,
            "lift": round(lift, 2),
            "fleet_hits": n,
            "pct_of_all_hits": round(n / total * 100, 1),
            "canon_hits": canon_hits[key],
            "canon_files": canon_where.get(key, []),
            "evidence": contexts.get(key, ""),
        })

    covered = sum(p["fleet_hits"] for p in props)
    print(f"fleet corpus     {len(fleet)} documents, {total} rule hits")
    print(f"ratified corpus  {len(canon)} documents Kenneth wrote or signed off")
    print(f"PROPOSED         {len(props)} exemptions, covering {covered} hits "
          f"({covered / total * 100:.0f}% of all firing volume)")
    print(f"already exempt   {len(already)}")
    print()
    print(f"  {'rule':<16}{'fam':<22}{'hits':>6}{'%all':>7}{'lift':>7}  evidence")
    for p in props:
        print(f"  {p['rule'][:15]:<16}{p['family'][:21]:<22}{p['fleet_hits']:>6}"
              f"{p['pct_of_all_hits']:>6}%{p['lift']:>7}  {p['evidence'][:56]}")
    print()
    print("  REJECTED - in the canon, but the fleet uses it MORE than Kenneth does.")
    print("  These are the real tells: he writes the word, the drafts lean on it.")
    print(f"  {'rule':<16}{'fam':<22}{'hits':>6}{'lift':>7}")
    for rid, fam, n, lift in sorted(rejected, key=lambda x: -x[2])[:12]:
        print(f"  {rid[:15]:<16}{fam[:21]:<22}{n:>6}{lift:>7}")

    doc = {
        "version": 1,
        "ratified_by_kenneth": False,
        "_doc": ("PROPOSAL ONLY. Nothing here is applied. To adopt: move the chosen "
                 "terms into LOCAL_DISABLE / the exempt block in "
                 "bin/slop/build_lexicon.py, then rebuild. Never hand-edit lexicon.json."),
        "method": {
            "discriminator": "term appears >= %d times in ratified text (CLAUDE.md, compass, decisions/, routing/, board/, docs/, goals/)" % a.min_canon,
            "min_fleet_hits": a.min_hits,
            "min_lift": a.min_lift,
            "lift": "canon rate / fleet rate; >1 = Kenneth's vocabulary, <1 = fleet inflation",
            "canon_words": canon_words,
            "fleet_words": fleet_words,
            "fleet_docs": len(fleet),
            "canon_docs": len(canon),
            "total_fleet_hits": total,
        },
        "proposals": props,
        "rejected_low_lift": [
            {"rule": r, "family": f, "fleet_hits": n, "lift": l} for r, f, n, l in rejected
        ],
    }
    if a.write:
        out = os.path.join(HERE, "exemptions.proposed.json")
        json.dump(doc, open(out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print(f"\nstaged -> {os.path.relpath(out, ROOT)}  (ratified_by_kenneth: false)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
