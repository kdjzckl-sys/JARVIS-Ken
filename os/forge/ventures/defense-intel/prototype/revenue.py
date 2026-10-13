"""Last-fiscal-year revenue per ticker from SEC XBRL companyfacts (10-K, duration ~1 year).
Writes data/revenue.json with tag, period, value, accession, and filing URL for each ticker.
Needs env SEC_USER_AGENT (SEC fair-access policy). stdlib only."""
import json, os, sys, time, datetime as dt, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ticker_map import MAP

UA = os.environ.get("SEC_USER_AGENT")
if not UA:
    sys.exit("SEC_USER_AGENT not set")
TAGS = ["RevenueFromContractWithCustomerExcludingAssessedTax", "Revenues", "SalesRevenueNet",
        "RevenueFromContractWithCustomerIncludingAssessedTax", "SalesRevenueGoodsNet"]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        time.sleep(0.2)
        return json.load(r)


def main():
    tk = get("https://www.sec.gov/files/company_tickers.json")
    by = {v["ticker"]: v["cik_str"] for v in tk.values()}
    out = {}
    for t in MAP:
        cik = by.get(t)
        if not cik:
            out[t] = {"error": "ticker not in SEC company_tickers.json"}
            continue
        try:
            facts = get("https://data.sec.gov/api/xbrl/companyfacts/CIK%010d.json" % cik)["facts"]["us-gaap"]
        except Exception as e:
            out[t] = {"error": str(e)}
            continue
        best = None
        for tag in TAGS:
            for u in facts.get(tag, {}).get("units", {}).get("USD", []):
                if u.get("form") != "10-K" or "start" not in u:
                    continue
                d0, d1 = dt.date.fromisoformat(u["start"]), dt.date.fromisoformat(u["end"])
                if not 350 <= (d1 - d0).days <= 380:
                    continue
                cand = (u["end"], u["filed"], tag, u)
                # latest fiscal year across all revenue tags; on a tie the earlier tag in TAGS wins
                if best is None or cand[:2] > best[:2]:
                    best = cand
        if not best:
            out[t] = {"error": "no 10-K annual revenue found in XBRL"}
            continue
        u = best[3]
        acc = u["accn"].replace("-", "")
        out[t] = {"revenue_usd": u["val"], "fy_end": u["end"], "filed": u["filed"], "tag": best[2],
                  "accession": u["accn"], "form": u["form"], "cik": cik,
                  "url": "https://www.sec.gov/Archives/edgar/data/%d/%s/" % (cik, acc)}
        print(t, u["end"], u["val"], best[2], u["accn"])
    with open(os.path.join(HERE, "data", "revenue.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)


if __name__ == "__main__":
    main()
