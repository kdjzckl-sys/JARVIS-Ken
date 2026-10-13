"""Fresh first-party re-check of every number the 14-day plan uses that is not already in
distribution/2026-10-13/VERIFY.md. Class C, stdlib only, read-only network.

  py -I os/forge/distribution/founder-launch/checks/recheck.py

1. USAspending /api/v2/transactions/ for each award row a post quotes (date, mod, amount, description).
2. Aggregates (GD name vs parent basis, data lag) recomputed from the prototype's cached pull.
3. SEC companyfacts for the one revenue figure a post divides by (AVAV FY ended 2026-04-30).
4. CISA KEV JSON: entries with dateAdded in 2025, and distinct vendors.
Writes checks/recheck.json next to this file.
"""
import json, os, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", ".."))
DATA = os.path.join(ROOT, "os", "forge", "ventures", "defense-intel", "prototype", "data")
UA = os.environ.get("SEC_USER_AGENT", "")

ROWS = [  # (label, generated award id, action_date, mod, amount quoted)
    ("GD-BIW", "CONT_AWD_N0002423C2305_9700_-NONE-_-NONE-", "2026-05-06", "P00022", 1514091399.0),
    ("HII", "CONT_AWD_N0002423C2307_9700_-NONE-_-NONE-", "2026-05-06", "P00026", 1324960459.0),
    ("LMT", "CONT_AWD_W31P4Q25F0080_9700_W31P4Q23D0003_9700", "2026-05-29", "P00006", 1169654209.0),
    ("BA", "CONT_AWD_N0001924C0025_9700_-NONE-_-NONE-", "2026-05-27", "PZ0001", 3025924314.0),
    ("NOC", None, "2026-06-16", "P00022", 438315691.84),
    ("AVAV", None, "2026-06-03", "0", 117306231.51),
    ("SAIC", None, "2026-05-21", "P00019", 110347582.80),
    ("PLTR-6", None, "2026-05-07", "P00006", 102695260.27),
    ("PLTR-7", None, "2026-06-30", "P00007", 91973927.85),
]
AWARD = {"NOC": "SPRPA119FE31N", "AVAV": "W58RGZ26F0334", "SAIC": "N0002422C6419",
         "PLTR-6": "W9128Z26FA001", "PLTR-7": "W9128Z26FA001"}


def post(url, body):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=60))


def get(url, ua=None):
    req = urllib.request.Request(url, headers={"User-Agent": ua or "Mozilla/5.0 (founder-launch recheck)"})
    return json.load(urllib.request.urlopen(req, timeout=90))


acts = json.load(open(os.path.join(DATA, "actions.json"), encoding="utf-8"))
out = {"rows": [], "aggregates": {}, "sec": {}, "kev": {}}

for label, gid, date, mod, amt in ROWS:
    if gid is None:
        aid = AWARD[label]
        cand = [a for a in acts if a["award_id"] == aid and a["action_date"] == date]
        gid = cand[0]["url"].rstrip("/").split("/award/")[1] if cand else None
    rec = {"label": label, "award": gid, "date": date, "mod": mod, "quoted": amt}
    try:
        r = post("https://api.usaspending.gov/api/v2/transactions/",
                 {"award_id": gid, "limit": 100, "sort": "action_date", "order": "desc"})
        same = [t for t in r["results"] if t["action_date"] == date and str(t["modification_number"]) == mod]
        rec["live_lines"] = [{"amount": t["federal_action_obligation"], "desc": (t.get("description") or "")[:160]} for t in same]
        rec["match"] = any(abs(t["federal_action_obligation"] - amt) < 0.01 for t in same)
    except Exception as e:  # report, never guess
        rec["error"] = str(e)[:200]
        rec["match"] = False
    out["rows"].append(rec)
    print(label, rec.get("match"), [l["amount"] for l in rec.get("live_lines", [])])

meta = json.load(open(os.path.join(DATA, "meta.json"), encoding="utf-8"))
tick = json.load(open(os.path.join(DATA, "tickers.json"), encoding="utf-8"))
# recompute GD 90d from the action rows themselves, not from tickers.json
start = meta["window_start"]["90"]
gd = [a for a in acts if a["ticker"] == "GD" and start <= a["action_date"] <= meta["as_of"]]
out["aggregates"] = {
    "as_of": meta["as_of"], "window_start_90": start,
    "GD_90_name_basis_tickers_json": tick["GD"]["name_basis"]["90"],
    "GD_90_all_basis_tickers_json": tick["GD"]["all_basis"]["90"],
    "GD_90_rows_in_actions_json": len(gd),
    "newest_action_per_ticker": meta["newest_action_per_ticker"],
    "dod_total_90": meta["dod_total_obligated"]["90"],
    "mapped_incl_parent_90": meta["mapped_incl_parent"]["90"],
}

if UA:
    f = get("https://data.sec.gov/api/xbrl/companyfacts/CIK0001368622.json", UA)
    vals = f["facts"]["us-gaap"].get("RevenueFromContractWithCustomerExcludingAssessedTax", {}).get("units", {}).get("USD", [])
    fy = [v for v in vals if v.get("end") == "2026-04-30" and v.get("form") == "10-K" and v.get("fp") == "FY"]
    out["sec"]["AVAV_FY2026_revenue"] = sorted({v["val"] for v in fy})
    print("AVAV", out["sec"]["AVAV_FY2026_revenue"])
else:
    out["sec"]["error"] = "SEC_USER_AGENT unset; not fetched"

kev = get("https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json")
y = [v for v in kev["vulnerabilities"] if v.get("dateAdded", "").startswith("2025-")]
out["kev"] = {"catalogVersion": kev.get("catalogVersion"), "dateReleased": kev.get("dateReleased"),
              "added_2025": len(y), "vendors_2025": len({v["vendorProject"].strip().lower() for v in y})}
print("KEV", out["kev"])
json.dump(out, open(os.path.join(HERE, "recheck.json"), "w", encoding="utf-8"), indent=1)
print("wrote", os.path.join(HERE, "recheck.json"))
