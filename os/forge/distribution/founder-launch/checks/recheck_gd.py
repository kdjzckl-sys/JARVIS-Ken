"""Fresh re-query of the General Dynamics 90-day split the Day 1 post quotes ($8.7B parent-inclusive vs
$2.8B legal-name basis), with the prototype's own method (pipeline.py: spending_by_category/recipient,
search text GENERAL DYNAMICS, legal name containing GENERAL DYNAMICS = name basis, the rest = parent basis).
Same window as the tape: 2026-04-12 to 2026-07-10. Class C, read-only.  py -I .../checks/recheck_gd.py"""
import json, os, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DOD = [{"type": "awarding", "tier": "toptier", "name": "Department of Defense"}]
f = {"time_period": [{"start_date": "2026-04-12", "end_date": "2026-07-10"}], "agencies": DOD,
     "award_type_codes": ["A", "B", "C", "D"], "recipient_search_text": ["GENERAL DYNAMICS"]}
rows, page = [], 1
while True:
    req = urllib.request.Request("https://api.usaspending.gov/api/v2/search/spending_by_category/recipient/",
                                 data=json.dumps({"filters": f, "limit": 100, "page": page}).encode(),
                                 headers={"Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(req, timeout=90))
    rows += d["results"]
    if not d.get("page_metadata", {}).get("hasNext"):
        break
    page += 1
name = sum(r["amount"] or 0 for r in rows if "GENERAL DYNAMICS" in (r["name"] or "").upper())
allb = sum(r["amount"] or 0 for r in rows)
top = sorted(((r["amount"] or 0, r["name"]) for r in rows), reverse=True)[:8]
out = {"queried": "2026-10-13", "window": ["2026-04-12", "2026-07-10"], "recipients": len(rows),
       "name_basis": round(name, 2), "all_basis": round(allb, 2), "ratio": round(allb / name, 2) if name else None,
       "top_recipients": [{"name": n, "amount": round(a, 2)} for a, n in top]}
json.dump(out, open(os.path.join(HERE, "recheck_gd.json"), "w", encoding="utf-8"), indent=1)
print(json.dumps(out, indent=1))
