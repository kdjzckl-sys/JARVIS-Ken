"""Free-data proxy P1 from TEST-PLAN.md section 3. Run AFTER the plan is fixed.
x(t)   = log(sum of obligations over the 4 calendar quarters ending t / same sum a year earlier)
y(t+k) = log(quarter revenue / same quarter a year earlier), SEC XBRL 10-Q durations 80-100 days
Pooled Spearman rho at lags -1,0,+1,+2, permutation p (shuffle y within ticker, 5000, seed 7).
stdlib only. Resumable: obligations cached in data/proxy_obl.json. py -I proxy.py"""
import json, os, sys, time, math, random, hashlib, datetime as dt, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ticker_map import MAP

CACHE = os.path.join(HERE, "data", "proxy_obl.json")
UA = os.environ.get("SEC_USER_AGENT", "")
QTRS = [(y, q) for y in range(2020, 2027) for q in range(1, 5) if (y, q) <= (2026, 1)]
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}


def post(path, body):
    for i in range(4):
        try:
            req = urllib.request.Request("https://api.usaspending.gov" + path, data=json.dumps(body).encode(),
                                         headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=90) as r:
                time.sleep(0.1)
                return json.load(r)
        except Exception:
            if i == 3: raise
            time.sleep(2 * (i + 1))


def qrange(y, q):
    s = dt.date(y, 3 * q - 2, 1)
    e = (dt.date(y + (q == 4), (3 * q) % 12 + 1, 1) - dt.timedelta(days=1))
    return s.isoformat(), e.isoformat()


def obligations(t):
    co, terms, toks, rej = MAP[t]
    res = cache.setdefault(t, {})
    for (y, q) in QTRS:
        k = "%d-Q%d" % (y, q)
        if k in res: continue
        s, e = qrange(y, q)
        tot, page = 0.0, 1
        while True:
            d = post("/api/v2/search/spending_by_category/recipient/", {"filters": {
                "time_period": [{"start_date": s, "end_date": e}],
                "agencies": [{"type": "awarding", "tier": "toptier", "name": "Department of Defense"}],
                "award_type_codes": ["A", "B", "C", "D"], "recipient_search_text": terms}, "limit": 100, "page": page})
            for r in d["results"]:
                if not any(x in (r["name"] or "").upper() for x in rej):
                    tot += r["amount"] or 0
            if not d["page_metadata"]["hasNext"]: break
            page += 1
        res[k] = round(tot, 2)
    json.dump(cache, open(CACHE, "w"))


def sec(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        time.sleep(0.2)
        return json.load(r)


def qrev(cik):
    f = sec("https://data.sec.gov/api/xbrl/companyfacts/CIK%010d.json" % cik)["facts"]["us-gaap"]
    rows = {}
    for tag in ["RevenueFromContractWithCustomerExcludingAssessedTax", "Revenues", "SalesRevenueNet"]:
        for u in f.get(tag, {}).get("units", {}).get("USD", []):
            if u.get("form") != "10-Q" or "start" not in u: continue
            a, b = dt.date.fromisoformat(u["start"]), dt.date.fromisoformat(u["end"])
            if not 80 <= (b - a).days <= 100: continue
            # calendar quarter = quarter containing the period midpoint
            m = a + (b - a) / 2
            key = (m.year, (m.month - 1) // 3 + 1)
            rows.setdefault(key, u["val"])  # first tag wins per quarter
    return rows


def rank(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def spearman(a, b):
    ra, rb = rank(a), rank(b); n = len(a)
    ma, mb = sum(ra) / n, sum(rb) / n
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    den = math.sqrt(sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb))
    return num / den if den else float("nan")


def main():
    plan = open(os.path.join(HERE, "..", "TEST-PLAN.md"), "rb").read()
    tk = sec("https://www.sec.gov/files/company_tickers.json")
    cik = {v["ticker"]: v["cik_str"] for v in tk.values()}
    X, Y = {}, {}
    used, dropped = [], []
    for t in MAP:
        obligations(t)
        o = cache[t]
        vals = sorted(o.values())
        if vals[len(vals) // 2] < 5e6:
            dropped.append(t); continue
        used.append(t)
        rv = qrev(cik[t])
        ks = ["%d-Q%d" % q for q in QTRS]
        for i in range(7, len(QTRS)):  # need 8 quarters for the YoY of a trailing-4Q sum
            s1 = sum(o[ks[j]] for j in range(i - 3, i + 1)); s0 = sum(o[ks[j]] for j in range(i - 7, i - 3))
            if s1 > 0 and s0 > 0: X[(t, QTRS[i])] = math.log(s1 / s0)
        for (y, q), v in rv.items():
            p = rv.get((y - 1, q))
            if p and v > 0 and p > 0: Y[(t, (y, q))] = math.log(v / p)
        print(t, "ok", flush=True)

    def nxt(qq, k):
        i = (qq[0] * 4 + qq[1] - 1) + k
        return (i // 4, i % 4 + 1)

    out = {"plan_sha256": hashlib.sha256(plan).hexdigest(), "run": dt.datetime.now().isoformat(timespec="seconds"),
           "universe_used": used, "dropped_by_5M_rule": dropped, "lags": {}}
    rng = random.Random(7)
    for k in (-1, 0, 1, 2):
        pairs = [((t, qq), X[(t, qq)], Y[(t, nxt(qq, k))]) for (t, qq) in X if (t, nxt(qq, k)) in Y]
        xs, ys, ts = [p[1] for p in pairs], [p[2] for p in pairs], [p[0][0] for p in pairs]
        rho = spearman(xs, ys)
        idx = {}
        for i, t in enumerate(ts): idx.setdefault(t, []).append(i)
        ge = 0
        for _ in range(5000):
            yy = list(ys)
            for t, ii in idx.items():
                vals = [ys[i] for i in ii]; rng.shuffle(vals)
                for i, v in zip(ii, vals): yy[i] = v
            if abs(spearman(xs, yy)) >= abs(rho): ge += 1
        out["lags"][str(k)] = {"n": len(pairs), "rho": round(rho, 4), "perm_p_two_sided": round((ge + 1) / 5001, 4)}
        print("lag", k, out["lags"][str(k)], flush=True)
    r1, rm1 = out["lags"]["1"], out["lags"]["-1"]
    out["pass_rule"] = "rho(+1)>=0.20 and p<0.05 and rho(+1)-rho(-1)>=0.10"
    out["pass"] = bool(r1["rho"] >= 0.20 and r1["perm_p_two_sided"] < 0.05 and r1["rho"] - rm1["rho"] >= 0.10)
    json.dump(out, open(os.path.join(HERE, "data", "proxy_result.json"), "w"), indent=1)
    print("PASS" if out["pass"] else "NOT PASSED", out["pass_rule"])


if __name__ == "__main__":
    main()
