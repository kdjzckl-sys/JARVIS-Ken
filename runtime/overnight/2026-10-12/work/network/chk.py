import sys
base = "C:/Users/lionelke/Downloads/JARVIS/runtime/overnight/2026-10-12/work/network/"
kind = sys.argv[1]  # firms|names|emails
lines = open(base + "dedupe-" + kind + ".txt", encoding="utf-8", errors="replace").read().splitlines()
for k in sys.argv[2:]:
    hits = [l[:90] for l in lines if k.lower() in l.lower()]
    print(f"{k}: {len(hits)} {hits[:3]}")
