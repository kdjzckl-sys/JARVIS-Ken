"""Muster tape pipeline. stdlib only. Run: py -I pipeline.py

Pulls DoD contract obligations (award types A-D: contracts, POs, delivery orders, BPA calls)
from the USAspending public API (no key), maps recipients to tickers with ticker_map.py,
and writes data/*.json. Every call has a timeout. Nothing is guessed: recipients that do not
match a ticker are counted as unmapped.
"""
import json, os, sys, time, datetime as dt, statistics, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ticker_map import MAP

API = "https://api.usaspending.gov"
DATA = os.path.join(HERE, "data")
os.makedirs(DATA, exist_ok=True)
AWARD_TYPES = ["A", "B", "C", "D"]
DOD = [{"type": "awarding", "tier": "toptier", "name": "Department of Defense"}]
CALLS = 0


def post(path, body, tries=4):
    global CALLS
    for i in range(tries):
        try:
            req = urllib.request.Request(API + path, data=json.dumps(body).encode(),
                                         headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=90) as r:
                CALLS += 1
                time.sleep(0.15)
                return json.load(r)
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            if i == tries - 1:
                raise
            time.sleep(2 * (i + 1))


def filt(start, end, terms=None):
    f = {"time_period": [{"start_date": start, "end_date": end}], "agencies": DOD,
         "award_type_codes": AWARD_TYPES}
    if terms:
        f["recipient_search_text"] = terms
    return f


def recipients(start, end, terms):
    out, page = [], 1
    while True:
        d = post("/api/v2/search/spending_by_category/recipient/",
                 {"filters": filt(start, end, terms), "limit": 100, "page": page})
        out += d["results"]
        if not d.get("page_metadata", {}).get("hasNext"):
            return out
        page += 1


def classify(name, tokens, reject):
    u = (name or "").upper()
    if any(r in u for r in reject):
        return "rejected"
    return "name" if any(t in u for t in tokens) else "parent"


def main():
    today = dt.date.today()
    # 1. as-of date: median of each ticker's newest action date (DoD data posts ~90 days late)
    newest = {}
    for t, (co, terms, toks, rej) in MAP.items():
        d = post("/api/v2/search/spending_by_transaction/",
                 {"filters": filt((today - dt.timedelta(days=200)).isoformat(), today.isoformat(), terms),
                  "fields": ["Action Date"], "sort": "Action Date", "order": "desc", "limit": 5, "page": 1})
        ds = [r["Action Date"] for r in d["results"]]
        if ds:
            newest[t] = ds[0]
    asof = dt.date.fromisoformat(sorted(newest.values())[len(newest) // 2])
    print("newest action date per ticker:", newest)
    print("AS-OF (median):", asof)

    wins = {7: 7, 30: 30, 90: 90}
    start = {k: (asof - dt.timedelta(days=v - 1)).isoformat() for k, v in wins.items()}
    end = asof.isoformat()

    # 2. obligations by ticker and window, with per-recipient audit rows
    tick, audit = {}, []
    for t, (co, terms, toks, rej) in MAP.items():
        row = {"ticker": t, "company": co, "name_basis": {}, "all_basis": {}, "rejected": {}}
        for k in wins:
            rs = recipients(start[k], end, terms)
            nm = pr = rj = 0.0
            for r in rs:
                amt = r["amount"] or 0.0
                b = classify(r["name"], toks, rej)
                if b == "name": nm += amt
                elif b == "parent": pr += amt
                else: rj += amt
                if k == 90:
                    audit.append({"ticker": t, "recipient": r["name"], "uei": r.get("uei"),
                                  "obligated_90d": round(amt, 2), "basis": b,
                                  "source": "USAspending recipient legal name" if b == "name" else
                                  ("USAspending parent-recipient field (not checked against 10-K Ex.21)" if b == "parent"
                                   else "joint venture / ambiguous: left unmapped")})
            row["name_basis"][k] = round(nm, 2)
            row["all_basis"][k] = round(nm + pr, 2)
            row["rejected"][k] = round(rj, 2)
        tick[t] = row
        print(t, row["name_basis"], row["all_basis"])

    # 3. DoD totals per window (for the unmapped share)
    totals = {}
    for k in wins:
        d = post("/api/v2/search/spending_by_category/awarding_agency/",
                 {"filters": filt(start[k], end), "limit": 10, "page": 1})
        totals[k] = round(sum(r["amount"] for r in d["results"] if "DEFENSE" in (r["name"] or "").upper()), 2)
    # top unmapped recipients over 90d (counted, never guessed)
    mapped_names = {a["recipient"] for a in audit if a["basis"] in ("name", "parent")}
    top = post("/api/v2/search/spending_by_category/recipient/",
               {"filters": filt(start[90], end), "limit": 100, "page": 1})["results"]
    unm = [{"recipient": r["name"], "obligated_90d": round(r["amount"], 2)} for r in top
           if r["name"] not in mapped_names]

    # 4. transactions (actions): top by amount per ticker over 90d, and 30d
    acts = {}
    for t, (co, terms, toks, rej) in MAP.items():
        for k in (90, 30):
            d = post("/api/v2/search/spending_by_transaction/",
                     {"filters": filt(start[k], end, terms),
                      "fields": ["Award ID", "Recipient Name", "Transaction Amount", "Action Date", "Mod",
                                 "Award Type", "Transaction Description", "Awarding Sub Agency"],
                      "sort": "Transaction Amount", "order": "desc", "limit": 100, "page": 1})
            for r in d["results"]:
                b = classify(r["Recipient Name"], toks, rej)
                if b == "rejected" or (r["Transaction Amount"] or 0) <= 0:
                    continue
                key = (r["generated_internal_id"], r["Action Date"], r["Mod"], r["Transaction Amount"])
                acts[key] = {"ticker": t, "award_id": r["Award ID"], "recipient": r["Recipient Name"],
                             "basis": b, "action_date": r["Action Date"], "mod": r["Mod"],
                             "amount": r["Transaction Amount"], "sub_agency": r.get("Awarding Sub Agency"),
                             "description": (r.get("Transaction Description") or "")[:160],
                             "url": "https://www.usaspending.gov/award/%s/" % r["generated_internal_id"]}
    actions = sorted(acts.values(), key=lambda x: -x["amount"])

    meta = {"generated": dt.datetime.now().isoformat(timespec="seconds"), "as_of": end,
            "windows_days": list(wins), "window_start": start, "api_calls": CALLS,
            "award_types": "A,B,C,D (definitive contracts, purchase orders, delivery orders, BPA calls); "
                           "IDV parents, grants, OTAs not in this pull",
            "dod_total_obligated": totals,
            "mapped_name_basis": {k: round(sum(v["name_basis"][k] for v in tick.values()), 2) for k in wins},
            "mapped_incl_parent": {k: round(sum(v["all_basis"][k] for v in tick.values()), 2) for k in wins},
            "unmapped_top_recipients_90d": len(unm),
            "newest_action_per_ticker": newest,
            "lag_note": "USAspending posts DoD contract data about 90 days late; as_of is the median newest action date."}
    for name, obj in (("tickers", tick), ("recipients", audit), ("actions", actions),
                      ("unmapped", unm), ("meta", meta)):
        with open(os.path.join(DATA, name + ".json"), "w", encoding="utf-8") as f:
            json.dump(obj, f, indent=1)
    print("done; calls:", CALLS, "actions:", len(actions))


if __name__ == "__main__":
    main()
