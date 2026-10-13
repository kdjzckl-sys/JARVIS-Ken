"""Re-fetch 5 tape rows from the live API through a DIFFERENT endpoint (/api/v2/transactions/ by award)
and compare action date, mod and obligation. Writes data/spotcheck.json. py -I spotcheck.py"""
import json, os, urllib.request, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
acts = json.load(open(os.path.join(HERE, "data", "actions.json"), encoding="utf-8"))
# one row per distinct ticker, picked at different ranks: biggest, mid, and small-cap names
want, seen = [], set()
for i, a in enumerate(acts):
    if a["ticker"] not in seen and a["ticker"] in ("BA", "GD", "LMT", "PLTR", "KTOS", "SAIC", "RTX") and len(want) < 5 and i % 3 == 0 or \
            (a["ticker"] in ("PLTR", "KTOS") and a["ticker"] not in seen):
        want.append(a); seen.add(a["ticker"])
want = want[:5]
res = []
for a in want:
    gid = a["url"].rstrip("/").split("/award/")[1]
    body = json.dumps({"award_id": gid, "limit": 100, "sort": "action_date", "order": "desc"}).encode()
    req = urllib.request.Request("https://api.usaspending.gov/api/v2/transactions/", data=body,
                                 headers={"Content-Type": "application/json"})
    r = json.load(urllib.request.urlopen(req, timeout=60))
    hit = [t for t in r["results"] if t["action_date"] == a["action_date"] and str(t["modification_number"]) == str(a["mod"])]
    hit = [t for t in hit if abs(t["federal_action_obligation"] - a["amount"]) < 0.01] or hit
    ok = bool(hit) and abs(hit[0]["federal_action_obligation"] - a["amount"]) < 0.01
    page = urllib.request.urlopen("https://api.usaspending.gov/api/v2/awards/%s/" % gid, timeout=60).status
    res.append({"ticker": a["ticker"], "award_id": a["award_id"], "action_date": a["action_date"], "mod": a["mod"],
                "tape_amount": a["amount"], "live_amount": hit[0]["federal_action_obligation"] if hit else None,
                "match": ok, "award_endpoint_http": page, "link": a["url"]})
    print(res[-1])
json.dump(res, open(os.path.join(HERE, "data", "spotcheck.json"), "w"), indent=1)
