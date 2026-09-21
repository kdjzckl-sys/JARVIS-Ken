# -*- coding: utf-8 -*-
"""Which resume variant goes with which role. Class C: no LLM, no keys, no network.

    python bin/career/cv_route.py check          # every open/unverified role: OK / MISSING / REVIEW
    python bin/career/cv_route.py check --all    # every role regardless of status
    python bin/career/cv_route.py fix            # fill cv_variant ONLY where it is blank
    python bin/career/cv_route.py prose          # packet TEXT that names a different pdf
    python bin/career/cv_route.py claims         # packet cites a bullet the page lacks
    python bin/career/cv_route.py retarget --from FINANCE   # after a TABLE change
    python bin/career/cv_route.py path FINANCE   # print the PDF path for a variant

WHY THIS EXISTS. On 2026-09-03 seven open roles had no cv_variant at all and one s-and-t
role carried AI FOUNDER. The packet names a file to attach; if that field is blank the
attach step is a guess made at the keyboard, which is how the wrong resume ships.

2026-09-18: FINANCE SPLIT INTO S&T / IB / BUYSIDE-SELLSIDE. The split is BELOW the lane, so the
lane table alone can no longer answer -- `s-and-t` held Citi Markets S&T, Evercore M&A,
Point72 Academy and T. Rowe equity research, four different readers. A NICHE is computed
from employer+title by bin/resume/learn.py (imported, never copied) and wins over the
lane default. Two verbs came with it: `retarget`, for when the TABLE changed and every
stored value went stale at once (which `fix` must never do on its own), and `prose`, for
when the packet TEXT still names the old pdf -- the failure that shipped twelve wrong
attach instructions after the 2026-09-01 merge.

THE TABLE LIVES IN areas/career/profile.yml (resume.variants), not here. One source of
truth. This tool applies it, plus ONE override that the resume README states in words:
AI FOUNDER is the variant for VC fellowships, so a pe-vc role whose title/employer reads
as a fellowship or student-partner seat (Dorm Room Fund, HOF) routes to AI FOUNDER; and a
fit-other role whose title reads as a finance/analyst/banking seat (Barclays GTB, Truist IB,
Stryker Finance) routes to FINANCE rather than the MASTER default.

`check` never edits. `fix` fills BLANK fields only and never overrides a value hunter or
Kenneth set on purpose - a divergence from the table is reported as REVIEW for a human.

Python: C:/Users/lionelke/AppData/Local/Python/bin/python.exe
"""

import argparse
import glob
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
ROLES_DIR = os.path.join(REPO, "areas", "career", "roles")
PROFILE = os.path.join(REPO, "areas", "career", "profile.yml")

sys.path.insert(0, os.path.join(REPO, "bin", "resume"))
try:
    from learn import classify as _niche, NICHE_VARIANT
except Exception:          # analysis layer absent -> fall back to the lane table
    NICHE_VARIANT = {}

    def _niche(employer, role, lane):
        return None

LIVE = ("open", "unverified")
FELLOW_RE = re.compile(r"venture|fellow|dorm room|\bvc\b|investment partner|student partner", re.I)
FINANCE_RE = re.compile(r"financ|invest|analyst|trading|trader|banking|underwrit|equity|securities|capital|treasury|markets|research", re.I)
VARIANT_RE = re.compile(r"Resume - (.+?)\.pdf$")


def read(path):
    with io.open(path, encoding="utf-8", errors="replace") as fh:
        return fh.read()


def load_table():
    """resume.directory + resume.variants from profile.yml. Tiny indentation-aware parse;
    the file is hand-written YAML with no nesting beyond two levels in this block."""
    txt = read(PROFILE)
    m = re.search(r"^resume:\n((?:[ \t]+.*\n)+)", txt, re.M)
    if not m:
        raise SystemExit("profile.yml has no `resume:` block")
    block = m.group(1)
    directory = re.search(r"^\s+directory:\s*(.+?)\s*$", block, re.M)
    variants = {}
    vm = re.search(r"^\s+variants:\n((?:[ \t]{4,}.*\n)+)", block, re.M)
    if vm:
        for line in vm.group(1).splitlines():
            km = re.match(r"^\s+([\w-]+):\s*(.+?)\s*$", line)
            if km:
                variants[km.group(1)] = km.group(2)
    if not variants or not directory:
        raise SystemExit("profile.yml resume block is missing directory or variants")
    return directory.group(1), variants


def variant_name(filename):
    m = VARIANT_RE.search(filename)
    return m.group(1) if m else filename


def frontmatter(txt):
    m = re.match(r"---\r?\n(.*?)\r?\n---", txt, re.S)
    if not m:
        return {}
    fm = {}
    for line in m.group(1).splitlines():
        km = re.match(r"^([\w-]+):\s*(.*)$", line)
        if km:
            val = re.sub(r"\s+#.*$", "", km.group(2)).strip()   # drop a trailing `# comment`
            fm[km.group(1)] = val.strip('"').strip("'")
    return fm


def expected(fm, table):
    lane = fm.get("lane", "")
    blob = "%s %s" % (fm.get("employer", ""), fm.get("role", ""))
    if lane == "pe-vc" and FELLOW_RE.search(blob):
        return "AI FOUNDER", "pe-vc fellowship override (resume README: AI FOUNDER for VC fellowships)"
    # NICHE OVERRIDE (2026-09-18). FINANCE split into S&T / IB / BUYSIDE-SELLSIDE, and the
    # split is BELOW the lane: `s-and-t` alone held Citi Markets S&T, Evercore M&A,
    # Point72 Academy and T. Rowe equity research, which are four different readers.
    # The lane table cannot express that, so the niche is computed from employer +
    # title and wins over the lane default. The classifier lives in bin/resume/learn.py
    # and is imported, never copied: one router, one niche function.
    #
    # IT RUNS AFTER THE pe-vc FELLOWSHIP RULE, NOT BEFORE, and that order is load-
    # bearing. Placed first, it took HOF Capital's "Venture Capital Investment Intern"
    # to BUYSIDE-SELLSIDE on the phrase `investment intern` -- a VC fellowship getting the
    # hedge-fund page. A named, reasoned override outranks a computed default.
    nid = _niche(fm.get("employer", ""), fm.get("role", ""), lane)
    if nid and nid in NICHE_VARIANT:
        return NICHE_VARIANT[nid], "niche=%s (bin/resume/learn.py)" % nid
    if lane == "fit-other" and FINANCE_RE.search(blob):
        return "FINANCE", "fit-other finance-titled override (resume README: FINANCE for banking/analyst seats)"
    fn = table.get(lane) or table.get("default")
    why = "profile.yml resume.variants[%s]" % (lane if lane in table else "default")
    return variant_name(fn), why


def roles(all_statuses):
    out = []
    for p in sorted(glob.glob(os.path.join(ROLES_DIR, "*.md"))):
        txt = read(p)
        fm = frontmatter(txt)
        if not fm:
            continue
        if not all_statuses and fm.get("status") not in LIVE:
            continue
        out.append((p, fm, txt))
    return out


def classify(fm, table):
    cur = fm.get("cv_variant", "")
    exp, why = expected(fm, table)
    if not cur:
        return "MISSING", cur, exp, why
    if cur.upper() != exp.upper():
        return "REVIEW", cur, exp, why
    return "OK", cur, exp, why


def cmd_check(args):
    directory, table = load_table()
    counts = {"OK": 0, "MISSING": 0, "REVIEW": 0}
    print("CV ROUTE  -- table from areas/career/profile.yml, PDFs in %s\n" % directory)
    for p, fm, _ in roles(args.all):
        tag, cur, exp, why = classify(fm, table)
        counts[tag] += 1
        if tag == "OK" and not args.verbose:
            continue
        print("[%-7s] %-52s lane=%-12s has=%-10s expect=%-10s  (%s)"
              % (tag, os.path.basename(p)[:52], fm.get("lane", "?"), cur or "-", exp, why))
    missing_files = [v for v in {variant_name(f) for f in table.values()}
                     if not os.path.exists(os.path.join(directory, "Lionel, Kenneth Resume - %s.pdf" % v))]
    print("\nCV-ROUTE ok=%d missing=%d review=%d pdf_missing=%s"
          % (counts["OK"], counts["MISSING"], counts["REVIEW"], ",".join(missing_files) or "none"))
    print("REVIEW = a value set on purpose that differs from the table. Not an error; a human decides.")
    return 0


def cmd_fix(args):
    _, table = load_table()
    fixed = 0
    for p, fm, txt in roles(args.all):
        tag, cur, exp, _ = classify(fm, table)
        if tag != "MISSING":
            continue
        line = 'cv_variant: "%s"' % exp
        if re.search(r"^cv_variant:.*$", txt, re.M):
            new = re.sub(r"^cv_variant:.*$", line, txt, count=1, flags=re.M)
        else:
            # insert after packet: (the field it travels with), else before the closing ---
            if re.search(r"^packet:.*$", txt, re.M):
                new = re.sub(r"^(packet:.*)$", r"\1\n" + line, txt, count=1, flags=re.M)
            else:
                new = re.sub(r"^---\r?\n(.*?)(\r?\n)---", lambda m: "---\n%s%s%s\n---" % (m.group(1), m.group(2), line), txt, count=1, flags=re.S)
        if new != txt:
            nl = "\r\n" if "\r\n" in txt[:200] else "\n"
            with io.open(p, "w", encoding="utf-8", newline=nl) as fh:
                fh.write(new.replace("\r\n", "\n") if nl == "\n" else new)
            fixed += 1
            print("filled %-52s -> %s" % (os.path.basename(p), exp))
    print("\nfilled %d blank cv_variant field(s). Nothing already set was touched." % fixed)
    return 0


def cmd_retarget(args):
    """Rewrite cv_variant where a TABLE CHANGE made the stored value stale.

    `fix` deliberately never touches a value that is already set, because a
    divergence is usually a human decision. That rule is right and it stays. But it
    has one blind spot: when the table itself changes, every previously-correct
    value becomes stale at once, and reporting 44 REVIEWs that all say the same
    thing is not a decision, it is a migration. This is that migration, kept as its
    own verb so nothing about `fix` gets loosened.

    Dry-run by default. `--from FINANCE` is required rather than optional: it scopes
    the rewrite to values the old table produced, so a genuinely hand-set variant on
    some other page is never swept up in it.
    """
    _, table = load_table()
    rows = []
    for p, fm, txt in roles(args.all):
        tag, cur, exp, why = classify(fm, table)
        if tag != "REVIEW" or cur.upper() != args.frm.upper():
            continue
        rows.append((os.path.basename(p), cur, exp, why))
        if not args.write:
            continue
        new = re.sub(r"^cv_variant:.*$", 'cv_variant: "%s"' % exp, txt, count=1,
                     flags=re.M)
        if new != txt:
            nl = "\r\n" if "\r\n" in txt[:200] else "\n"
            with io.open(p, "w", encoding="utf-8", newline=nl) as fh:
                fh.write(new.replace("\r\n", "\n") if nl == "\n" else new)
    for f, cur, exp, why in rows:
        print("  %-52s %-10s -> %-10s (%s)" % (f[:52], cur, exp, why))
    print("")
    print("%d role file(s) %s" % (len(rows), "retargeted" if args.write
                                  else "would change -- re-run with --write"))
    return 0


VARIANTS_KNOWN = ("MASTER", "FINANCE", "S&T", "IB", "BUYSIDE-SELLSIDE", "SALES",
                  "AI FOUNDER", "MARKETS S&T", "IB M&A")


def prose_refs(txt):
    """Variant names named in the BODY of a role file, not the frontmatter."""
    body = txt.split("\n---", 2)[-1]
    found = set(re.findall(r"Resume - ([A-Z][A-Z& ]*?)\.pdf", body))
    found |= set(m for m in re.findall(r"\bthe ([A-Z][A-Z& ]*?) PDF", body)
                 if m in VARIANTS_KNOWN)
    found |= bare_attach_refs(txt)
    return found


def bare_attach_refs(txt):
    """The BARE IMPERATIVE form: 'Attach FINANCE' -- no '.pdf', no 'the ... PDF'.

    Added 2026-09-21 because this form is invisible to both patterns above, and it is
    the one that reached the TOP OF THE QUEUE. The Churchill packet -- queue item 1,
    closing the next day -- read 'CV to attach: ...BUYSIDE-SELLSIDE.pdf' on one line and
    'Attach FINANCE' on the next. `prose` reported ZERO disagreements on that file,
    because it only ever looked for the filename form. A human reading two
    contradictory sentences picks one, and there is no reason it will be the right one.
    """
    body = txt.split("\n---", 2)[-1]
    alts = "|".join(sorted((re.escape(v) for v in VARIANTS_KNOWN), key=len, reverse=True))
    pat = r"(?i)\battach(?:ing)?\s+(?:the\s+)?(%s)\b(?!\.pdf)(?!\s+PDF)" % alts
    return set(m.upper() for m in re.findall(pat, body))


def entry_names():
    """Employer/org name -> the set of variants whose page actually carries it.

    Built by rendering each variant to text through learn.TextResume, so it can never
    drift from what `fit.py` ships."""
    try:
        import learn as L
        import content as C
    except Exception:
        return {}
    texts = L.variant_texts()
    out = {}
    for attr in dir(C):
        if attr.startswith("_"):
            continue
        val = getattr(C, attr)
        if not isinstance(val, dict) or "left" not in val:
            continue
        name = re.split(r"\s*\|", val["left"])[0].strip()
        if len(name) < 4:
            continue
        out[name] = set(v for v, t in texts.items() if name in t)
    return out


# make_all's function names vs the pdf names they save under.
FN_TO_PDF = {"master": "MASTER", "finance": "FINANCE", "markets": "S&T",
             "banking": "IB", "buyside": "BUYSIDE-SELLSIDE", "sales": "SALES",
             "founder": "AI FOUNDER"}
BULLETS_HDR = re.compile(r"^###\s+Resume bullets.*$", re.M)


def cmd_claims(args):
    """Find packets whose 'Resume bullets' list names an entry the attached page
    does not carry.

    A KNOWN, ALREADY-REALISED DEFECT, not a hypothetical: the Churchill packet's
    2026-09-12 log records exactly this -- it listed a Seton Hall Accounts Payable
    bullet that `fit.py` had silently dropped from FINANCE to hold one page. It was
    found by hand, one packet at a time. Any drop in `make_all.py` can cause it,
    because the fitter removes blocks without telling the packets, and the failure is
    the worst-shaped one on this board: Kenneth walks into a screen citing a bullet
    the reader cannot see.

    Entry membership is computed by RENDERING each variant, so this cannot drift from
    what actually ships."""
    names = entry_names()
    if not names:
        print("could not load bin/resume -- nothing checked")
        return 1
    hits = 0
    for p, fm, txt in roles(args.all):
        cur = fm.get("cv_variant", "")
        fn = [k for k, v in FN_TO_PDF.items() if v.upper() == cur.upper()]
        if not fn:
            continue
        m = BULLETS_HDR.search(txt)
        if not m:
            continue
        section = txt[m.end():].split("\n### ")[0].split("\n## ")[0]
        # LIST ITEMS ONLY. The first run of this flagged four packets and two were
        # false: the name sat inside a `>` blockquote that ALREADY warned the bullet
        # had been dropped from the attached page. Flagging a warning as the defect it
        # warns about is how a checker gets ignored. A claim is a bullet; a blockquote
        # here is an annotation about bullets.
        claimed = "\n".join(l for l in section.splitlines()
                            if l.lstrip().startswith(("-", "*")))
        bad = sorted(n for n, carriers in names.items()
                     if n in claimed and fn[0] not in carriers)
        if not bad:
            continue
        hits += 1
        print("  %-50s cv=%-10s cites %s"
              % (os.path.basename(p)[:50], cur, "; ".join(bad)))
    print("")
    print("%d packet(s) cite a bullet the attached page does not carry." % hits)
    return 0


def cmd_prose(args):
    """Find and fix role files whose PACKET TEXT names a different resume than
    `cv_variant:` does.

    THIS IS THE RECURRING FAILURE ON THIS BOARD, not a hypothetical. The 2026-09-01
    merge moved two variants and left twelve files still telling Kenneth to attach
    the old ones; it was caught days later by grepping for the name. The frontmatter
    field is what a tool reads, but the packet prose is what a HUMAN reads at the
    keyboard at 2am, and when the two disagree the human wins and the wrong PDF
    ships. So the check runs every time, not when someone remembers to grep.
    """
    _, table = load_table()
    hits = 0
    for p, fm, txt in roles(args.all):
        cur = fm.get("cv_variant", "")
        if not cur:
            continue
        stale = sorted(r for r in prose_refs(txt) if r.upper() != cur.upper())
        if not stale:
            continue
        hits += 1
        print("  %-52s cv=%-10s prose names %s"
              % (os.path.basename(p)[:52], cur, ", ".join(stale)))
        if not args.write:
            continue
        new = txt
        bare = bare_attach_refs(txt) - {cur.upper()}
        if bare:
            # DELIBERATELY NOT AUTO-REWRITTEN. The bare form lives inside a reasoning
            # sentence ("Attach FINANCE and not AI FOUNDER because...") and a blind
            # substitution turns it into a contradiction that still reads as fluent
            # prose -- which is worse than leaving it, because it stops being visible.
            # Report it; a human rewrites the argument.
            print("      ^ bare 'Attach %s' -- NOT auto-fixed, rewrite the sentence"
                  % ", ".join(sorted(bare)))
        for old in stale:
            new = new.replace("Resume - %s.pdf" % old, "Resume - %s.pdf" % cur)
            new = new.replace("the %s PDF" % old, "the %s PDF" % cur)
        if new != txt:
            nl = "\r\n" if "\r\n" in txt[:200] else "\n"
            with io.open(p, "w", encoding="utf-8", newline=nl) as fh:
                fh.write(new.replace("\r\n", "\n") if nl == "\n" else new)
    print("")
    print("%d role file(s) %s" % (hits, "rewritten" if args.write
                                  else "disagree with their own frontmatter"
                                       " -- re-run with --write"))
    return 0


def cmd_ats(args):
    """Find role files whose `ats:` verdict was MEASURED ON A DIFFERENT PDF than
    `cv_variant:` now names.

    Added 2026-09-21. `prose` checks what the packet TELLS Kenneth to attach. Nothing
    checked whether the GATE had ever been run on the file he actually attaches -- and
    after `cv_route.py fix` re-points `cv_variant`, the stored `ats:` line keeps the old
    verdict and keeps reading 'pass'. Nine open roles were in that state when this was
    written, TWO OF THEM IN THE LIVE QUEUE, including the item closing the next day.

    'ATS: PASS' in a packet is a claim about a specific PDF. When the PDF changes
    underneath it, the claim is no longer about anything.
    """
    _, table = load_table()
    hits = 0
    for p, fm, _txt in roles(args.all):
        cur = (fm.get("cv_variant") or "").strip().upper()
        ats = fm.get("ats") or ""
        if not cur or not ats:
            continue
        named = set()
        for v in VARIANTS_KNOWN:
            if re.search(r"(?<![A-Za-z])%s(?![A-Za-z])" % re.escape(v), ats, re.I):
                named.add(v.upper())
        if named and cur not in named:
            hits += 1
            print("  %-52s cv=%-11s ATS was measured on %s"
                  % (os.path.basename(p)[:52], cur, ", ".join(sorted(named))))
    print("")
    if hits:
        print("%d role file(s) carry an ATS verdict for a PDF they no longer attach." % hits)
        print("Re-run bin/resume/ats_check.py against the CURRENT variant before the")
        print("packet ships. A hard-check failure BLOCKS the packet (hunter.md).")
    else:
        print("0 role file(s) -- every stored ATS verdict names the attached variant.")
    return 1 if hits else 0


def cmd_path(args):
    directory, table = load_table()
    want = args.variant.upper()
    path = os.path.join(directory, "Lionel, Kenneth Resume - %s.pdf" % want)
    print(path)
    print("exists" if os.path.exists(path) else "MISSING ON DISK")
    return 0 if os.path.exists(path) else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check"); c.add_argument("--all", action="store_true"); c.add_argument("-v", "--verbose", action="store_true"); c.set_defaults(fn=cmd_check)
    f = sub.add_parser("fix"); f.add_argument("--all", action="store_true"); f.set_defaults(fn=cmd_fix)
    cl = sub.add_parser("claims"); cl.add_argument("--all", action="store_true")
    cl.set_defaults(fn=cmd_claims)
    pr = sub.add_parser("prose"); pr.add_argument("--write", action="store_true")
    pr.add_argument("--all", action="store_true"); pr.set_defaults(fn=cmd_prose)
    t = sub.add_parser("retarget"); t.add_argument("--from", dest="frm", required=True)
    t.add_argument("--write", action="store_true"); t.add_argument("--all", action="store_true")
    t.set_defaults(fn=cmd_retarget)
    at = sub.add_parser("ats"); at.add_argument("--all", action="store_true")
    at.set_defaults(fn=cmd_ats)
    p = sub.add_parser("path"); p.add_argument("variant"); p.set_defaults(fn=cmd_path)
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
