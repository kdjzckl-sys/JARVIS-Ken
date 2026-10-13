"""Independent recompute of two ticker totals: sum every transaction row (spending_by_transaction)
instead of the recipient-category aggregate the pipeline used. Writes data/recompute.json."""
import json, os, datetime as dt, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
meta = json.load(open(os.path.join(HERE, "data", "meta.json")))
tick = json.load(open(os.path.join(HERE, "data", "tickers.json")))
asof = meta["as_of"]
start90 = meta["window_start"]["90"]
terms = {"PLTR": ["PALANTIR"], "KTOS": ["KRATOS"], "SAIC": ["SCIENCE APPLICATIONS INTERNATIONAL"]}
out = {}
for t, tm in terms.items():
    s, page = 0.0, 1
    while True:
        body = json.dumps({"filters": {"time_period": [{"start_date": start90, "end_date": asof}],
                                       "agencies": [{"type": "awarding", "tier": "toptier", "name": "Department of Defense"}],
                                       "award_type_codes": ["A", "B", "C", "D"], "recipient_search_text": tm},
                           "fields": ["Transaction Amount"], "sort": "Transaction Amount", "order": "desc",
                           "limit": 100, "page": page}).encode()
        r = json.load(urllib.request.urlopen(urllib.request.Request(
            "https://api.usaspending.gov/api/v2/search/spending_by_transaction/", data=body,
            headers={"Content-Type": "application/json"}), timeout=90))
        s += sum(x["Transaction Amount"] or 0 for x in r["results"])
        if not r["page_metadata"]["hasNext"]:
            break
        page += 1
    out[t] = {"tape_90d_all_basis": tick[t]["all_basis"]["90"], "recomputed_sum_of_transactions": round(s, 2),
              "diff": round(s - tick[t]["all_basis"]["90"], 2)}
    print(t, out[t])
json.dump(out, open(os.path.join(HERE, "data", "recompute.json"), "w"), indent=1)
