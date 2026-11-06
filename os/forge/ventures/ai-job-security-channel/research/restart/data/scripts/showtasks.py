"""Print the O*NET task statements each skill regex matched, with Anthropic penetration. Class C."""
import sys, csv, re, runpy
sys.stdout.reconfigure(encoding="utf-8")
task_csv, skills_py = sys.argv[1:3]
src = open(skills_py, encoding="utf-8").read()
start = src.index("SKILLS = [")
end = src.index("]\n\nTOTAL_OPENINGS_K")
ns = {}
exec(src[start:end + 1], ns)
tasks = [(r["task"], float(r["penetration"])) for r in csv.DictReader(open(task_csv, encoding="utf-8"))]
only = set(sys.argv[3].split(",")) if len(sys.argv) > 3 else None
for sid, name, socs, rx, ext, b, t in ns["SKILLS"]:
    if only and sid not in only:
        continue
    pat = re.compile(rx, re.I)
    hits = sorted([(tx, p) for tx, p in tasks if pat.search(tx)], key=lambda x: -x[1])
    print(f"== {sid} {name}")
    for tx, p in hits[:8]:
        print(f"   {p:.3f}  {tx[:160]}")
