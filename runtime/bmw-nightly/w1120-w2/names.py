import sys, json
d = json.load(sys.stdin)
seen = set()
for h in d["hits"]["hits"]:
    s = h["_source"]
    n = (s.get("display_names") or ["?"])[0]
    n = n.split("(CIK")[0].strip()
    if n not in seen:
        seen.add(n)
        print(n)
