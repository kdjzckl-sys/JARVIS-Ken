"""Coverage: every number on every slide should appear somewhere in the Q&A (B/bn and mm spellings normalised). Prints what is missing per slide."""
import sys, re
from pptx import Presentation
import pymupdf

sys.stdout.reconfigure(encoding="utf-8")
DECK, PDF = sys.argv[1], sys.argv[2]
canon = lambda s: re.sub(r"(?<=\d)\s*(bn|B)\b", "B", s.replace(",", "").replace("‑", "-").replace("mm", ""))
qa = canon(" ".join(p.get_text() for p in pymupdf.open(PDF)).replace("\n", " "))
num = re.compile(r"[$~+-]?\d+(?:\.\d+)?(?:%|x|B)?")
skip_ctx = ("Sources", "Source:", "Note:", "Photo", "Hall Street Fund Equity Research", "logo")
title_of = lambda s: next((sh.text_frame.text.strip() for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip()), "")
total = miss_total = 0
for i, s in enumerate(Presentation(DECK).slides, 1):
    parts = [sh.text_frame.text for sh in s.shapes if sh.has_text_frame and not sh.text_frame.text.strip().startswith(skip_ctx)
             and not sh.text_frame.text.strip().isdigit()]
    parts += [c.text for sh in s.shapes if sh.has_table for r in sh.table.rows for c in r.cells]
    toks = set()
    for t in parts:
        for m in num.findall(canon(t.replace("\n", " "))):
            core = m.lstrip("~+-")
            if re.fullmatch(r"\d{4}", core) or re.fullmatch(r"\d", core):  # years and single digits (row numbers) are not facts
                continue
            toks.add(core)
    missing = sorted(t for t in toks if t not in qa)
    total += len(toks); miss_total += len(missing)
    print(f"slide {i:2d} {title_of(s)[:45]:45s} numbers {len(toks):3d}  not in Q&A: {missing or '-'}")
print(f"TOTAL: {total} slide numbers, {miss_total} not mentioned in the Q&A")
