"""Search Anthropic task_penetration.csv (labor_market_impacts, Mar 2026) by keyword.
penetration = observed share of that O*NET task's usage coverage per Anthropic's file. Class C."""
import sys, csv, re
sys.stdout.reconfigure(encoding="utf-8")
path = sys.argv[1]
rows = []
with open(path, encoding="utf-8") as f:
    for r in csv.DictReader(f):
        rows.append((r["task"], float(r["penetration"])))
n = len(rows)
nz = sum(1 for _, p in rows if p > 0)
vals = sorted(p for _, p in rows)
print(f"tasks={n} nonzero={nz} ({100*nz/n:.1f}%) median={vals[n//2]:.3f} max={vals[-1]:.3f}")
print("top 30 tasks by penetration:")
for t, p in sorted(rows, key=lambda x: -x[1])[:30]:
    print(f"  {p:.3f}  {t[:150]}")
groups = sys.argv[2].split("|")
for g in groups:
    pat = re.compile(g, re.I)
    hits = sorted([(t, p) for t, p in rows if pat.search(t)], key=lambda x: -x[1])
    if not hits:
        print(f"\n[{g}] no hits")
        continue
    mean = sum(p for _, p in hits) / len(hits)
    print(f"\n[{g}] hits={len(hits)} mean_pen={mean:.3f}")
    for t, p in hits[:6]:
        print(f"  {p:.3f}  {t[:150]}")
