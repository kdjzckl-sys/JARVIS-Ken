"""Extended award-action pull for the MUSTER event study (research only, not product code).

Same method as prototype/pipeline.py step 4 (spending_by_transaction, DoD awarding agency,
award types A-D, recipient_search_text = the ticker_map terms, sorted by Transaction Amount
desc), but per calendar quarter from 2022Q1 to 2026Q3 so the event study has more than the
prototype's 90-day window. Top N actions per ticker-quarter. Resumable cache.

Run: py -I pull_actions.py <out_json>
stdlib only. Every call has a timeout.
"""
import json, os, sys, time, datetime as dt, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PROTO = os.path.join(HERE, "..", "prototype")
sys.path.insert(0, PROTO)
from ticker_map import MAP  # noqa: E402

TOPN = 60
API = "https://api.usaspending.gov/api/v2/search/spending_by_transaction/"
QTRS = [(y, q) for y in range(2022, 2027) for q in range(1, 5) if (y, q) <= (2026, 3)]


def qrange(y, q):
    s = dt.date(y, 3 * q - 2, 1)
    e = dt.date(y + (q == 4), (3 * q) % 12 + 1, 1) - dt.timedelta(days=1)
    return s.isoformat(), e.isoformat()


def post(body):
    for i in range(4):
        try:
            req = urllib.request.Request(API, data=json.dumps(body).encode(),
                                         headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=90) as r:
                time.sleep(0.15)
                return json.load(r)
        except Exception:
            if i == 3:
                raise
            time.sleep(3 * (i + 1))


def classify(name, toks, rej):
    u = (name or "").upper()
    if any(r in u for r in rej):
        return "rejected"
    return "name" if any(t in u for t in toks) else "parent"


def save(cache, out):
    """Atomic write with retries. Resumed run 2026-10-13: a plain open(out, 'w') hit
    OSError 22 at MRCY, most likely a transient lock from another reader (the repo's
    auto-commit hook tracks this file). Write a temp file, then replace."""
    tmp = out + ".tmp"
    for i in range(6):
        try:
            with open(tmp, "w") as f:
                json.dump(cache, f)
            os.replace(tmp, out)
            return
        except OSError:
            if i == 5:
                raise
            time.sleep(2 * (i + 1))


def main(out):
    cache = json.load(open(out)) if os.path.exists(out) else {}
    for t, (co, terms, toks, rej) in MAP.items():
        for (y, q) in QTRS:
            k = "%s|%d-Q%d" % (t, y, q)
            if k in cache:
                continue
            s, e = qrange(y, q)
            d = post({"filters": {"time_period": [{"start_date": s, "end_date": e}],
                                  "agencies": [{"type": "awarding", "tier": "toptier", "name": "Department of Defense"}],
                                  "award_type_codes": ["A", "B", "C", "D"], "recipient_search_text": terms},
                      "fields": ["Award ID", "Recipient Name", "Transaction Amount", "Action Date", "Mod",
                                 "Awarding Sub Agency"],
                      "sort": "Transaction Amount", "order": "desc", "limit": TOPN, "page": 1})
            rows = []
            for r in d.get("results", []):
                b = classify(r.get("Recipient Name"), toks, rej)
                amt = r.get("Transaction Amount") or 0
                if b == "rejected" or amt <= 0:
                    continue
                rows.append({"ticker": t, "award_id": r.get("Award ID"), "recipient": r.get("Recipient Name"),
                             "basis": b, "action_date": r.get("Action Date"), "mod": r.get("Mod"),
                             "amount": amt, "sub_agency": r.get("Awarding Sub Agency"),
                             "gid": r.get("generated_internal_id")})
            cache[k] = rows
            save(cache, out)
        print(t, "done", flush=True)
    print("keys", len(cache), "rows", sum(len(v) for v in cache.values()))


if __name__ == "__main__":
    main(sys.argv[1])
