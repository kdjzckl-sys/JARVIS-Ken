"""Dedupe check: python -I w3chk.py term1 term2 ... -> hits in names/firms/emails + st-fi/st-eq."""
import sys

D = "C:/Users/lionelke/Downloads/JARVIS/runtime/overnight/2026-10-12/work/network/"
files = ["dedupe-names.txt", "dedupe-firms.txt", "dedupe-emails.txt", "st-fi.json", "st-eq.json", "steq_new.json"]
texts = {}
for f in files:
    try:
        texts[f] = open(D + f, encoding="utf-8", errors="replace").read().splitlines()
    except OSError:
        texts[f] = []
for term in sys.argv[1:]:
    hits = []
    for f, lines in texts.items():
        for ln in lines:
            if term.lower() in ln.lower():
                hits.append(f + ": " + ln.strip()[:110])
    print(term, "->", "CLEAR" if not hits else "")
    for h in hits[:4]:
        print("   ", h)
