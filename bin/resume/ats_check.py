# -*- coding: utf-8 -*-
"""ATS verification on the PDF TEXT LAYER, plus relevance-weighted cut ordering.

The .docx looks right. The question this answers is different: what does a parser
actually read back out of the PDF, and in what order. Two documents that render
identically can parse completely differently.

    python bin/resume/ats_check.py --cv "<path.pdf>" --posting "<path.txt>"
    python bin/resume/ats_check.py --cv "<path.pdf>"            # skips keyword checks
    ... --json                                                  # machine-readable

Exit 1 if a HARD check fails (no text layer, or a contact field the parser can't see).
Keyword coverage is REPORTED, never enforced -- a missing keyword is a fact about the
posting, not an instruction to insert it. See `areas/career/ROLE-SPEC.md`: no fabrication.

Python here is C:\\Users\\lionelke\\AppData\\Local\\Python\\bin\\python.exe (the bare
`python` on PATH is the Hermes venv and has no pip).
"""

import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- identity ----
# Single source of truth: bin/resume/content.py. Never re-type the contact line
# here -- a drifted copy would "pass" against the wrong facts.
NAME = "Kenneth Lionel"
CONTACT = ""
try:
    sys.path.insert(0, HERE)
    import content as _content  # noqa: E402

    NAME = getattr(_content, "NAME", NAME)
    CONTACT = getattr(_content, "CONTACT", CONTACT)
except Exception:  # pragma: no cover - content.py is optional for a raw PDF check
    pass

EMAIL_RX = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
PHONE_RX = re.compile(r"(?:\+?1[\s.-]?)?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}")
LINKEDIN_RX = re.compile(r"linkedin\.com/in/[\w-]+", re.I)

SECTION_ORDER = []  # retired: see "document structure survives extraction" -- headers are detected, not assumed

STOP = set(
    """a an the and or but if then than that this these those of in on at to for from by with
    as is are was were be been being will would can could should may might must do does did
    have has had not no nor so such our your their his her its it we you they he she i us them
    who whom which what when where why how all any both each few more most other some only own
    same very s t just don now here there about into over under again further once during
    before after above below up down out off very also within across per via etc
    you'll we'll we're you're role position job candidate applicant apply application team
    work working works experience experiences opportunity opportunities company companies
    ability able strong excellent great good new including include includes required require
    requirements preferred plus years year full time part summer intern internship program
    please resume cv cover letter equal employer opportunity diversity inclusion benefits
    salary compensation location remote hybrid onsite office
    """.split()
)


def read_pdf_text(path):
    """Extract the text layer the way a parser sees it. pypdf first (closest to
    what a naive ATS extractor does), pypdfium2 as fallback."""
    errs = []
    try:
        from pypdf import PdfReader

        reader = PdfReader(path)
        pages = [(p.extract_text() or "") for p in reader.pages]
        if sum(len(p) for p in pages) > 0:
            return "\n".join(pages), len(pages), "pypdf"
    except Exception as e:
        errs.append("pypdf: %s" % e)
    try:
        import pypdfium2 as pdfium

        doc = pdfium.PdfDocument(path)
        pages = []
        for i in range(len(doc)):
            pages.append(doc[i].get_textpage().get_text_range() or "")
        return "\n".join(pages), len(pages), "pypdfium2"
    except Exception as e:
        errs.append("pypdfium2: %s" % e)
    raise SystemExit("Could not extract text: " + "; ".join(errs))


def tokens(text):
    """Words, with trailing punctuation stripped. Without the strip, "founders." and
    "founders" scored as two different terms and both showed up in MISSING."""
    out = []
    for w in re.findall(r"[a-z][a-z+#.\-]*", text.lower()):
        w = w.strip(".-")
        if len(w) > 2 and w not in STOP:
            out.append(w)
    return out


def fold(w):
    """Light plural fold, matching only. 'founder' in the CV should cover 'founders'
    in the posting -- reporting that as MISSING sends you editing a CV that is fine."""
    if len(w) > 4 and w.endswith("ies"):
        return w[:-3] + "y"
    if len(w) > 3 and w.endswith("es") and not w.endswith("ses"):
        return w[:-2]
    if len(w) > 3 and w.endswith("s") and not w.endswith("ss"):
        return w[:-1]
    return w


def covers(term, haystack_folded):
    """Is every word of `term` present in the folded CV text?"""
    return all(fold(w) in haystack_folded for w in term.split())


def salient_terms(posting, top=30):
    """Terms the posting actually leans on, by frequency. Bigrams kept when they
    repeat -- 'deal sourcing' carries more than 'deal' + 'sourcing' apart."""
    toks = tokens(posting)
    uni = {}
    for w in toks:
        uni[w] = uni.get(w, 0) + 1
    bi = {}
    for a, b in zip(toks, toks[1:]):
        k = a + " " + b
        bi[k] = bi.get(k, 0) + 1
    terms = {k: v for k, v in uni.items() if v >= 1}
    terms.update({k: v * 2 for k, v in bi.items() if v >= 2})  # repeated phrase > word
    return sorted(terms.items(), key=lambda kv: (-kv[1], kv[0]))[:top]


def bullet_lines(cv_text):
    """Lines that look like resume content, not headers or the contact block."""
    out = []
    for raw in cv_text.splitlines():
        line = raw.strip().lstrip("\u2022\u25cf-*\u25aa\u2023 ").strip()
        if len(line) < 40:
            continue
        if line.isupper():
            continue
        if EMAIL_RX.search(line) or LINKEDIN_RX.search(line):
            continue
        out.append(line)
    return out


def check(cv_path, posting_path=None, top=30):
    text, npages, engine = read_pdf_text(cv_path)
    flat = re.sub(r"\s+", " ", text)
    head = flat[:600]  # contact block should land in the first chunk of the layer
    up = text.upper()

    hard, soft = [], []

    # --- HARD: is there a text layer at all -------------------------------
    hard.append(
        {
            "check": "text layer present",
            "ok": len(flat.strip()) >= 500,
            "detail": "%d chars over %d page(s) via %s" % (len(flat.strip()), npages, engine),
            "why": "under ~500 chars means the PDF is effectively an image; an ATS reads nothing",
        }
    )

    # --- HARD: contact details survive extraction -------------------------
    want_email = (EMAIL_RX.search(CONTACT).group(0) if EMAIL_RX.search(CONTACT or "") else None)
    want_li = (LINKEDIN_RX.search(CONTACT).group(0) if LINKEDIN_RX.search(CONTACT or "") else None)
    found_email = EMAIL_RX.search(flat)
    found_phone = PHONE_RX.search(flat)
    found_li = LINKEDIN_RX.search(flat)

    hard.append({"check": "name in text layer", "ok": NAME.lower() in flat.lower(),
                 "detail": NAME, "why": "the parser keys the record off the name"})
    hard.append({"check": "email in text layer", "ok": bool(found_email),
                 "detail": found_email.group(0) if found_email else "NOT FOUND",
                 "why": "no email = unroutable application"})
    hard.append({"check": "phone in text layer", "ok": bool(found_phone),
                 "detail": found_phone.group(0) if found_phone else "NOT FOUND", "why": ""})
    hard.append({"check": "linkedin in text layer", "ok": bool(found_li),
                 "detail": found_li.group(0) if found_li else "NOT FOUND", "why": ""})

    if want_email and found_email and found_email.group(0).lower() != want_email.lower():
        hard.append({"check": "email matches content.py", "ok": False,
                     "detail": "PDF has %s, content.py has %s" % (found_email.group(0), want_email),
                     "why": "the shipped file drifted from the generator"})
    if want_li and found_li and found_li.group(0).lower() != want_li.lower():
        hard.append({"check": "linkedin matches content.py", "ok": False,
                     "detail": "PDF has %s, content.py has %s" % (found_li.group(0), want_li), "why": ""})

    # --- SOFT: contact block near the top ---------------------------------
    soft.append({"check": "contact block reads first", "ok": bool(EMAIL_RX.search(head)),
                 "detail": "email %s in first 600 chars" % ("found" if EMAIL_RX.search(head) else "NOT found"),
                 "why": "contact detail buried mid-document is a two-column extraction tell"})

    # --- SOFT: document structure survives extraction ---------------------
    # Detect headers GENERICALLY (standalone all-caps lines), never by matching a
    # hardcoded list against the raw string. Two earlier versions of this check were
    # wrong: substring matching read "Business and Service Leadership Scholarship" as
    # the LEADERSHIP section, and a fixed expected order flagged Leadership-before-
    # Projects as a defect when it is simply how the resume is laid out. This check
    # cannot know the intended order -- so it reports the order and flags only
    # conditions that are defects on their own terms.
    lines = [l.strip() for l in text.splitlines()]
    headers = []
    for idx, line in enumerate(lines):
        s = line.rstrip(":")
        if 3 <= len(s) <= 60 and s == s.upper() and re.search(r"[A-Z]{3}", s) and not re.search(r"\d{4}", s):
            headers.append((s, idx))

    first_line = next((l for l in lines if l), "")
    soft.append({"check": "name reads first", "ok": NAME.lower() in first_line.lower(),
                 "detail": "first extracted line: %r" % first_line[:60],
                 "why": "if the name is not first, the text layer is scrambled relative to the page"})

    names = [h for h, _ in headers]
    soft.append({"check": "section structure intact", "ok": len(headers) >= 3 and len(names) == len(set(names)),
                 "detail": " -> ".join(names) if names else "NO section headers survived extraction",
                 "why": "under 3 headers, or a duplicate, means extraction collapsed or repeated the structure"})

    if headers and headers[-1][1] >= len(lines) - 2:
        soft.append({"check": "last section has content", "ok": False,
                     "detail": "%r is the last thing in the text layer" % names[-1],
                     "why": "the final section's body did not extract"})

    # --- keyword coverage + cut ordering ----------------------------------
    kw = None
    cuts = None
    if posting_path:
        with open(posting_path, "r", encoding="utf-8", errors="replace") as fh:
            posting = fh.read()
        terms = salient_terms(posting, top=top)
        cv_folded = set(fold(w) for w in tokens(flat))
        covered = [(t, n) for t, n in terms if covers(t, cv_folded)]
        missing = [(t, n) for t, n in terms if not covers(t, cv_folded)]
        kw = {"top": top, "covered": covered, "missing": missing,
              "coverage_pct": round(100.0 * len(covered) / max(1, len(terms)), 1)}

        # relevance-weighted cut order: lowest-scoring line is the FIRST to go
        weights = {t: n for t, n in terms}
        scored = []
        for line in bullet_lines(text):
            line_folded = set(fold(w) for w in tokens(line))
            score = sum(w for t, w in weights.items() if covers(t, line_folded))
            scored.append({"score": score, "line": line})
        cuts = sorted(scored, key=lambda d: (d["score"], -len(d["line"])))

    return {"cv": cv_path, "pages": npages, "engine": engine,
            "hard": hard, "soft": soft, "keywords": kw, "cut_order": cuts}


def render(r):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    fail = [c for c in r["hard"] if not c["ok"]]
    print("ATS TEXT-LAYER CHECK  --  %s" % os.path.basename(r["cv"]))
    print("%d page(s), extracted with %s" % (r["pages"], r["engine"]))
    print()
    print("HARD CHECKS")
    for c in r["hard"]:
        print("  [%s] %-28s %s" % ("PASS" if c["ok"] else "FAIL", c["check"], c["detail"]))
        if not c["ok"] and c["why"]:
            print("         ^ %s" % c["why"])
    print()
    print("SOFT CHECKS")
    for c in r["soft"]:
        print("  [%s] %-28s %s" % ("ok" if c["ok"] else "WARN", c["check"], c["detail"]))
        if not c["ok"] and c["why"]:
            print("         ^ %s" % c["why"])

    if r["keywords"]:
        k = r["keywords"]
        print()
        print("KEYWORD COVERAGE vs POSTING  --  %.1f%% of the top %d terms" % (k["coverage_pct"], k["top"]))
        print("  covered: " + ", ".join(t for t, _ in k["covered"]) or "  covered: none")
        print("  MISSING: " + (", ".join(t for t, _ in k["missing"]) or "none"))
        print()
        print("  A missing term is a REPORT, not an instruction. Add it only if Kenneth has")
        print("  actually done the thing. Never stuff an unsupported keyword -- ROLE-SPEC.md.")

    if r["cut_order"]:
        print()
        n0 = sum(1 for d in r["cut_order"] if d["score"] == 0)
        print("CUT ORDER  --  lowest relevance first (cut from the top of this list)")
        print("  %d content lines scored; %d carry NO posting-relevant term." % (len(r["cut_order"]), n0))
        for d in r["cut_order"][:8]:
            print("  %4d  %s" % (d["score"], d["line"][:96] + ("..." if len(d["line"]) > 96 else "")))

    print()
    if fail:
        print("RESULT: %d HARD CHECK(S) FAILED -- do not submit this PDF." % len(fail))
    else:
        print("RESULT: hard checks pass. Soft warnings above are judgement calls.")
    return 1 if fail else 0


def main():
    ap = argparse.ArgumentParser(description="ATS text-layer verification for a resume PDF.")
    ap.add_argument("--cv", required=True, help="path to the resume PDF")
    ap.add_argument("--posting", help="path to a .txt of the full job posting")
    ap.add_argument("--top", type=int, default=30, help="how many salient posting terms to score")
    ap.add_argument("--json", action="store_true", help="emit JSON instead of a report")
    a = ap.parse_args()

    if not os.path.exists(a.cv):
        raise SystemExit("no such file: %s" % a.cv)
    r = check(a.cv, a.posting, a.top)
    if a.json:
        print(json.dumps(r, indent=2))
        return 1 if any(not c["ok"] for c in r["hard"]) else 0
    return render(r)


if __name__ == "__main__":
    sys.exit(main())
