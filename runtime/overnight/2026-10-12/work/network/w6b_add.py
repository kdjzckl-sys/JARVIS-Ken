import json, sys
p = r"C:/Users/lionelke/Downloads/JARVIS/runtime/overnight/2026-10-12/work/network/st-w6b.json"
d = json.load(open(p, encoding="utf-8"))
new = json.load(open(sys.argv[1], encoding="utf-8"))
names = {x["name"] for x in d}
for r in new:
    if r["name"] not in names:
        d.append(r)
json.dump(d, open(p, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print(len(d), [x["name"] for x in d])
