import json, sys, os
base = "C:/Users/lionelke/Downloads/JARVIS/runtime/overnight/2026-10-12/work/network/"
out = base + "st-eq.json"
new = json.load(open(sys.argv[1], encoding="utf-8"))
cur = json.load(open(out, encoding="utf-8")) if os.path.exists(out) else []
names = {p["name"] for p in cur}
for p in (new if isinstance(new, list) else [new]):
    p.setdefault("retrieved", "2026-10-12")
    if p["name"] not in names:
        cur.append(p)
json.dump(cur, open(out, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print(len(cur), [p["name"] for p in cur])
