import sys, re

t = open(sys.argv[1], encoding="utf-8", errors="ignore").read()
# Find Schedule A blocks and print unique compact lines with titles
seen = set()
for m in re.finditer(r"Schedule A", t):
    blk = t[m.start():m.start() + 6000]
    blk = re.sub(r"\s+", " ", blk)
    key = blk[:3000]
    if key in seen:
        continue
    seen.add(key)
    print("=== Schedule A at", m.start())
    print(blk[:3500])
    if len(seen) >= 3:
        break

# Also any explicit operating / value creation phrases outside boilerplate
for pat in [r"Operating Partner", r"Value Creation", r"Portfolio Operations", r"Head of", r"Chief Operating Officer", r"Talent"]:
    hits = [mm.start() for mm in re.finditer(pat, t)]
    print(pat, len(hits))
    for h in hits[:3]:
        print("   ...", re.sub(r"\s+", " ", t[max(0, h - 200):h + 200]))
