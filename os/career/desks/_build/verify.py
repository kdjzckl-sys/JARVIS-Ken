"""Verify the rendered guide: page count, per-page text density, chapter start pages, spot-check pages.
Run: py verify.py <pdf>
"""
import sys, re
import pypdf

pdf = sys.argv[1]
r = pypdf.PdfReader(pdf)
n = len(r.pages)
print("pages", n)
texts = [p.extract_text() or "" for p in r.pages]
marks = ["Contents", "Executive breakdown", "Primer: the vocabulary", "Convertible Bonds", "XVA: the price", "Exotics & Structured", "Rates", "Glossary", "One-page formula sheet", "Sources"]
for m in marks:
    hits = [i + 1 for i, t in enumerate(texts) if t.strip().startswith(("CHAPTER", "Chapter", m)) and m in t[:200]]
    print(f"{m!r}: pages {hits[:3]}")
short = [(i + 1, len(t)) for i, t in enumerate(texts) if len(t) < 600]
print("low-text pages (<600 chars):", short)
greek = sum(t.count("σ") for t in texts)
print("sigma glyphs extracted:", greek, "| replacement chars:", sum(t.count("�") for t in texts))
print("ILLUSTRATIVE tags:", sum(t.count("ILLUSTRATIVE") for t in texts))
for p in [int(x) for x in sys.argv[2:]]:
    t = texts[p - 1]
    print(f"\n===== SPOT CHECK page {p} (first 900 chars) =====")
    print(t[:900])
    print("..... last 300 chars .....")
    print(t[-300:])
