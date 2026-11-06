import json, sys
sys.stdout.reconfigure(encoding="utf-8")
res = json.load(open(sys.argv[1], encoding="utf-8"))
print("measured_at", res["measured_at"], "geo", res["geo"])
for s in res["sets"]:
    pts = s.get("points")
    print(f"== [{s['property']}] {s['timeframe']} {s['keywords']} err={None if pts else s.get('error')}")
    if not pts:
        continue
    n = len(pts)
    last, prev = pts[-52:], pts[-104:-52]
    print(f"   weeks={n} first={pts[0]['t']} last={pts[-1]['t']}")
    for i, k in enumerate(s["keywords"]):
        a = sum(p["v"][i] for p in last) / len(last)
        b = sum(p["v"][i] for p in prev) / len(prev)
        allv = [p["v"][i] for p in pts]
        pk = max(range(n), key=lambda j: allv[j])
        first52 = sum(allv[:52]) / 52
        yoy = f"{(a / b - 1) * 100:+.0f}%" if b > 0 else "n/a"
        print(f"   {k:24s} yr1avg={first52:5.1f} prior52w={b:5.1f} last52w={a:5.1f} YoY={yoy:>6s} peak={pts[pk]['t'].replace(chr(8201),' ')} latest={allv[-1]}")
