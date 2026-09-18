# -*- coding: utf-8 -*-
"""The resume learning layer: what the roles on the board actually ask for, and
which variant covers it.

Deterministic. No model, no keys, no network -- Class C under CLAUDE.md section 8.
Same tokenizer, plural fold, and stopword list as `ats_check.py`, so a term that
reads MISSING here reads MISSING there.

    python bin/resume/learn.py                  # the full report
    python bin/resume/learn.py --niche hf       # one niche, term by term
    python bin/resume/learn.py --json           # machine-readable

WHAT IT MEASURES

`ats_check.py` answers "does this PDF cover this one posting." That is a per-
application check and it runs after the variant is already chosen. This answers the
question one level up: given every role on the board, how many distinct AUDIENCES
are there, and is there a page built for each. A variant serving two audiences
carries the intersection of what they want, which is smaller than either.

Niche is computed here, not read from `lane:`. The board's seven lanes are hunter's
routing taxonomy and `s-and-t` is a catch-all -- it holds Citi Markets S&T, Evercore
M&A, Point72 Academy, T. Rowe equity research and Optiver quant in one bucket, which
are four different readers. Lane stays untouched; niche is a second, narrower axis
that exists only for choosing a resume.

WHAT A GAP MEANS. An uncovered term is sorted into one of two piles and the
difference is the whole point:
  PACKAGING -- the claim exists in content.py but is not on this variant. Free to
    fix; it is a composition call in make_all.py.
  EVIDENCE  -- the claim exists nowhere in content.py. NOT a resume edit. Adding it
    would be fabrication under areas/career/ROLE-SPEC.md. It is either real work
    Kenneth has to go do, or a term that is simply not his to claim.
"""
import argparse
import collections
import glob
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
ROLES = os.path.join(ROOT, "areas", "career", "roles")

sys.path.insert(0, HERE)
from ats_check import tokens, fold, covers            # one tokenizer, not two
import content as C
import make_all as M

# Ordered. First match wins, so the narrow rules come before the broad ones --
# "Houlihan Lokey Portfolio Valuation" is asset management, not banking, and it has
# to be caught before the `houlihan` -> ib rule ever sees it.
NICHE_RULES = [
    ("quant", r"quantitative|quant deve|quant resear|optiver|susquehanna|"
              r"flow traders|jane street|hudson river|tower research|virtu|"
              r"five rings|drw |citadel securities|anthelion|two sigma"),
    ("am",    r"portfolio valuation|portfolio analytics|equity research|"
              r"asset management|investment management|wealth management|t\. rowe|"
              r"pgim|churchill|nuveen|private credit|investment analyst"),
    ("hf",    r"point72|verition|bridgewater|garda|citadel|millennium|balyasny|"
              r"investment associate|investment intern|trading analyst intern|hedge"),
    ("ib",    r"investment banking|mergers|m&a|strategic advisory|moelis|"
              r"evercore group|houlihan|truist securities|corporate & investment|"
              r"corporate and investment|due diligence|deals -|nomura|stifel|"
              r"bmo capital"),
    ("st",    r"sales and trading|sales & trading|markets group|markets|equities|"
              r"fixed income|currencies|capital markets|trading|securities|macro|"
              r"federal reserve|goldman sachs|jpmorgan|morgan stanley|"
              r"deutsche bank|citi|barclays|santander|standard chartered|blackstone"),
]
NICHE_NAME = {
    "st":    "Sales & Trading / Markets",
    "ib":    "Investment Banking / M&A",
    "hf":    "Hedge Fund / Multi-Strategy",
    "am":    "Asset Management / Equity Research",
    "quant": "Quant Trading & Research",
}
FINANCE_NICHES = ["st", "ib", "hf", "am", "quant"]
# Lanes that are not a finance-resume question at all. They already have their own
# pages (AI FOUNDER, SALES) and are counted but not niched.
NON_FINANCE_LANES = set(["ai", "founder-edge", "sales"])

# Frontmatter keys whose value describes the WORK. Everything else in the block is
# board machinery. `term` and `class_years` are excluded on purpose: ROLE-SPEC
# requires them verbatim from the posting, which makes them the purest eligibility
# boilerplate in the file -- every posting says "currently enrolled", "pursuing",
# "graduating", and no resume bullet answers any of it.
FM_KEEP = ("role", "location", "score_note")
_URL = re.compile(r"https?://\S+|`[^`]*`|\[[^\]]*\]\([^)]*\)")
_QUOTED = re.compile(u"[“\"]([^”\"]{6,400})[”\"]")


# The last residue. These survive employer_vocab() because hunter sometimes puts
# them INSIDE a quoted span, so a posting technically "said" them. They are JARVIS
# system nouns and application-portal furniture -- true words, zero resume meaning.
# Kept short and explicit on purpose: the two general-purpose hand-filters that
# preceded this both over-reached and deleted real finance vocabulary.
BOARD_STOP = set("""
 grep queue ats extro hunter compass vector requisition workday greenhouse
 handshake portal login account upload attach attached packet cv resume
 score scores scored programme programmes careers career
""".split())


def _fm(text, key):
    m = re.search(r"^" + key + r":\s*(.*)$", text, re.M)
    return m.group(1).strip().strip('"') if m else ""


def _posting_text(text):
    """Everything in the file that is ABOUT the employer, with two hard cuts.

    CUT 1 -- `## Packet` and below never enters. That section quotes Kenneth's own
    resume bullets back at him; scoring the resume against it measures the resume
    against itself, and every niche reads 90%+.
    CUT 2 -- board machinery in the frontmatter never enters. The first version of
    this file kept the whole block, and the top shared "terms" in all five niches
    came back identical: `source urls`, `date confidence`, `https`. Every role file
    carries those keys; no posting does.

    What survives is the posting's own words plus hunter's prose about the posting.
    Hunter's editorial voice (`check`, `window`, `class-year`, `seat`) is left in
    deliberately -- it is uniform across all 110 files, so the background
    subtraction in `distinctive_terms()` cancels it to near-zero lift. Filtering it
    by hand was tried first and kept missing words; subtracting it is both more
    complete and self-maintaining.
    """
    parts = text.split("---")
    fm = parts[1] if len(parts) >= 3 else ""
    body = "---".join(parts[2:]) if len(parts) >= 3 else text
    kept = []
    for k in FM_KEEP:
        m = re.search(r"^" + k + r":\s*(.*)$", fm, re.M)
        if m:
            kept.append(m.group(1))
    body = _URL.sub(" ", body.split("## Packet")[0].split("## Log")[0])
    # Two corpora out of one file. `text` is the wide one -- it includes hunter's
    # prose about the posting, which is what makes document frequency stable on a
    # niche of seven files. `voice` is the narrow one: the role title ROLE-SPEC
    # requires verbatim, plus every span the file quotes. See employer_vocab().
    role = _fm(text, "role")
    return ("\n".join(kept) + "\n" + body,
            role + "\n" + "\n".join(_QUOTED.findall(body)))


def classify(employer, role, lane):
    if lane in NON_FINANCE_LANES:
        return lane
    hay = (employer + " " + role).lower()
    for name, rx in NICHE_RULES:
        if re.search(rx, hay):
            return name
    return lane or "other"


def load_roles():
    out = []
    for path in sorted(glob.glob(os.path.join(ROLES, "*.md"))):
        t = io.open(path, encoding="utf-8", errors="replace").read()
        lane = _fm(t, "lane")
        emp, role = _fm(t, "employer"), _fm(t, "role")
        out.append(dict(
            file=os.path.basename(path), employer=emp, role=role, lane=lane,
            score=int(_fm(t, "score") or 0), cv=_fm(t, "cv_variant"),
            status=_fm(t, "status"), eligible=_fm(t, "eligible"),
            niche=classify(emp, role, lane)))
        out[-1]["text"], out[-1]["voice"] = _posting_text(t)
    return out


def employer_vocab(roles):
    """Every word an EMPLOYER used anywhere on the board -- role titles plus quoted
    spans. A candidate term must be built entirely from this vocabulary.

    This replaced two failed hand-filters. Stopwording hunter's editorial English
    (`check`, `window`, `seat`) kept missing words, and the background subtraction
    in distinctive_terms() only cancels vocabulary that is UNIFORM across the board
    -- JARVIS-repo words are not: `grep`, `greenhouse`, `extro`, `queue`, `ats`,
    `requisition` cluster in whichever niche hunter happened to write them into, so
    they survived as high-lift 'findings'. They cannot survive this, because no
    posting has ever said them."""
    v = set()
    for r in roles:
        v |= set(fold(w) for w in tokens(r["voice"]))
    return v


def doc_terms(text):
    """The set of unigrams and bigrams one role file contains. A set, not counts --
    document frequency is the unit here, so one verbose posting cannot manufacture
    a term its niche does not actually share."""
    toks = [w for w in tokens(text) if w not in BOARD_STOP]
    seen = set(toks)
    seen |= set(a + " " + b for a, b in zip(toks, toks[1:]))
    return seen


def shares_by_niche(by):
    """term -> {niche: share of that niche's role files containing it}, plus the
    background share across every finance role on the board, under "_all"."""
    out = {}
    allrs = [r for nid in FINANCE_NICHES for r in by.get(nid, [])]
    for nid in FINANCE_NICHES + ["_all"]:
        rs = allrs if nid == "_all" else by.get(nid, [])
        if not rs:
            continue
        df = collections.Counter()
        for r in rs:
            df.update(doc_terms(r["text"]))
        n = float(len(rs))
        for t, c in df.items():
            out.setdefault(t, {})[nid] = c / n
    return out


# A term is worth building a page around only if this audience asks for it more
# than the board as a whole does. `financial`, `analysis`, `research` sit near 1.0
# in all five niches and separate nothing.
DISTINCT_FLOOR = 0.30      # at least 30% of this niche's role files use it
DISTINCT_LIFT = 0.12       # and at least 12 points above the board background


def distinctive_terms(nid, shares, vocab, top=30):
    """What this audience asks for that the board as a whole does not.

    Lift against the BACKGROUND, not against the single next-highest niche. The
    pairwise version was tried and S&T came back with ZERO distinctive terms:
    `trading` and `markets` also appear in the hedge-fund and quant postings, so
    the pairwise margin vanished even though both sit far above the board average.
    Background subtraction keeps a term two related niches share and both need.
    """
    keep = []
    for t, per in shares.items():
        if not all(fold(w) in vocab for w in t.split()):
            continue
        s = per.get(nid, 0.0)
        if s < DISTINCT_FLOOR:
            continue
        lift = s - per.get("_all", 0.0)
        if lift < DISTINCT_LIFT:
            continue
        # A bigram no more distinctive than its own words adds nothing.
        if " " in t:
            parts = t.split()
            if max(shares.get(w, {}).get(nid, 0.0) for w in parts) > s + 1e-9:
                continue
        keep.append((t, lift))
    keep.sort(key=lambda kv: (-kv[1], kv[0]))
    return keep[:top]


class TextResume(object):
    """Stands in for build_resume.Resume so a variant composes to text without
    writing a .docx. make_all._r() resolves Resume from module globals at call
    time, so swapping M.Resume is enough."""

    def __init__(self, **kw):
        self.parts = []

    def header(self, name, contact):
        self.parts += [name, contact]

    def section(self, title):
        self.parts.append(title)

    def entry(self, left, right, subtitle=None):
        self.parts += [left, right or "", subtitle or ""]

    def line(self, text, bold=False, italic=False, lead=None):
        self.parts += [lead or "", text]

    def bullets(self, items):
        self.parts += list(items)

    def bullets_lead(self, pairs):
        self.parts += [a + " " + b for a, b in pairs]

    def save(self, path):
        return "\n".join(self.parts)


def variant_texts():
    real = M.Resume
    M.Resume = TextResume
    try:
        return dict((k, fn()) for k, fn in M.VARIANTS.items())
    finally:
        M.Resume = real


def content_corpus():
    """Every string that exists in content.py, shipped on a variant or not. This is
    the line between a PACKAGING gap and an EVIDENCE gap."""
    out = []

    def walk(v):
        if isinstance(v, str):
            out.append(v)
        elif isinstance(v, dict):
            for x in v.values():
                walk(x)
        elif isinstance(v, (list, tuple)):
            for x in v:
                walk(x)

    for name in dir(C):
        if not name.startswith("_"):
            walk(getattr(C, name))
    return "\n".join(out)


def folded(text):
    return set(fold(w) for w in tokens(text))


def coverage(terms, hay):
    tot = sum(w for _, w in terms) or 1.0
    hit = [(t, w) for t, w in terms if covers(t, hay)]
    miss = [(t, w) for t, w in terms if not covers(t, hay)]
    return 100.0 * sum(w for _, w in hit) / tot, hit, miss


def build_report(roles, vtext, corpus):
    by = collections.defaultdict(list)
    for r in roles:
        by[r["niche"]].append(r)
    vfold = dict((v, folded(t)) for v, t in vtext.items())
    shares = shares_by_niche(by)
    vocab = employer_vocab(roles)
    report = {"roles": len(roles), "niches": collections.OrderedDict()}
    for nid in FINANCE_NICHES:
        rs = by.get(nid, [])
        if not rs:
            continue
        n = len(rs)
        terms = distinctive_terms(nid, shares, vocab)
        cov = dict((v, coverage(terms, f)[0]) for v, f in vfold.items())
        best = max(cov, key=lambda k: cov[k])
        _, _, miss = coverage(terms, vfold[best])
        pack = [t for t, _ in miss if covers(t, corpus)]
        evid = [t for t, _ in miss if not covers(t, corpus)]
        report["niches"][nid] = dict(
            name=NICHE_NAME[nid], roles=n,
            open_roles=sum(1 for r in rs if r["status"] == "open"),
            mean_score=round(sum(r["score"] for r in rs) / float(n), 1),
            assigned=collections.Counter(
                r["cv"] or "(none)" for r in rs).most_common(),
            coverage=dict((k, round(v, 1)) for k, v in cov.items()),
            best=best, terms=[t for t, _ in terms],
            packaging_gaps=pack[:16], evidence_gaps=evid[:16],
            examples=[r["employer"] + " - " + r["role"][:46]
                      for r in sorted(rs, key=lambda r: -r["score"])[:5]])
    return report, by, shares, vocab


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--niche", help="one niche id (st ib hf am quant)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    roles = load_roles()
    vtext = variant_texts()
    corpus = folded(content_corpus())
    report, by, shares, vocab = build_report(roles, vtext, corpus)

    if a.json:
        print(json.dumps(report, indent=1))
        return 0

    if a.niche:
        nid = a.niche
        rs = by.get(nid, [])
        if not rs:
            print("no roles in niche %r" % nid)
            return 1
        terms = distinctive_terms(nid, shares, vocab)
        vfold = dict((v, folded(t)) for v, t in vtext.items())
        print("%s  --  %d roles\n" % (NICHE_NAME.get(nid, nid), len(rs)))
        for r in sorted(rs, key=lambda r: -r["score"]):
            print("  %-4d %-11s %-32s %s" % (r["score"], r["cv"] or "-",
                                             r["employer"][:32], r["role"][:42]))
        print("\n  %-26s %-6s %s" % ("DISTINCTIVE TERM", "LIFT",
                                     "  ".join("%-9s" % v[:9] for v in vtext)))
        for t, w in terms:
            marks = []
            for v in vtext:
                marks.append("%-9s" % ("yes" if covers(t, vfold[v]) else
                                       ("pkg" if covers(t, corpus) else "--")))
            print("  %-26s %-6s %s" % (t[:26], "+%.2f" % w, "  ".join(marks)))
        print("\n  yes = on that page   pkg = in content.py, off that page   "
              "-- = no evidence anywhere")
        return 0

    print("RESUME LEARNING LAYER  --  %d roles on the board\n" % len(roles))
    print("%-6s %-36s %-6s %-6s %s" % ("NICHE", "AUDIENCE", "ROLES", "OPEN",
                                       "ASSIGNED TODAY"))
    for nid, d in report["niches"].items():
        print("%-6s %-36s %-6d %-6d %s" % (
            nid, d["name"], d["roles"], d["open_roles"],
            ", ".join("%s x%d" % (k, v) for k, v in d["assigned"])))
    other = dict((k, len(v)) for k, v in by.items() if k not in FINANCE_NICHES)
    print("\nnot a finance-resume question: " +
          ", ".join("%s x%d" % kv for kv in sorted(other.items())))

    vs = list(vtext)
    print("\n\nVARIANT COVERAGE OF EACH NICHE'S DISTINCTIVE LANGUAGE"
          "  (lift-weighted %)\n")
    print("%-6s %-36s %-6s %s" % ("NICHE", "AUDIENCE", "TERMS",
                                  "  ".join("%-9s" % v for v in vs)))
    for nid, d in report["niches"].items():
        row = "  ".join("%-9s" % ("%.0f%s" % (d["coverage"][v],
                        " *" if v == d["best"] else "")) for v in vs)
        print("%-6s %-36s %-6d %s" % (nid, d["name"], len(d["terms"]), row))
    print("\n* = best-covering variant today.")

    print("\n\nWHAT THE BEST VARIANT STILL MISSES, PER NICHE\n")
    for nid, d in report["niches"].items():
        print("%s  (%d roles, best = %s at %.0f%%)" % (
            d["name"], d["roles"], d["best"], d["coverage"][d["best"]]))
        print("  asks for: " + ", ".join(d["terms"][:14]))
        print("  PACKAGING (in content.py, off this page -- free to fix):")
        print("    " + (", ".join(d["packaging_gaps"]) or "none"))
        print("  EVIDENCE  (nowhere in content.py -- NOT a resume edit):")
        print("    " + (", ".join(d["evidence_gaps"]) or "none"))
        print("")
    return 0


if __name__ == "__main__":
    sys.exit(main())
