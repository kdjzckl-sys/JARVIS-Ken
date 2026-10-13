"""MUSTER event study + quarterly lag test (research only, not product code). stdlib only.

Leg A (event study). Do DoD contract actions produce abnormal returns in the mapped tickers?
  Events  = ticker-days with summed DoD obligations (USAspending action_date), from
            (A1) prototype/data/actions.json (2026-04-12..07-10, the prototype window) and
            (A2) research/raw_usasp/actions_ext.json (2022Q1..2026Q3, same method, top 60/ticker-quarter).
  Day 0   = action_date (DoD posts awards >= $7.5M on defense.gov ~5pm ET that day, so the
            first full reaction is usually day +1). Non-trading day -> next trading day.
  Filters = LARGE (event-day sum >= $100M) and MATERIAL (>= 1% of FY2025 10-K revenue).
  Non-overlap within ticker: keep the largest event, drop others within +-10 trading days.
  AR      = market model vs ITA, estimated on days [-260,-21] (>=120 obs); robustness:
            market-adjusted (r_i - r_ITA) and SPY market model.
  Windows = pre [-20,-1], [-5,-1]; announce [0,0], [+1,+1], [0,+1]; drift [+2,+20];
            through-lag [0,+62]; post-lag (what a USAspending-fed product can trade, ~90
            calendar days = ~63 trading days) [+63,+83], [+63,+125].
  Stats   = n, mean, median, %>0, cross-sectional t, date-clustered t (mean by event date,
            then t across dates), placebo p (2,000 draws of random same-ticker dates).

Leg B (quarterly, exploratory; NOT the pre-registered H2 in TEST-PLAN.md, which is monthly).
  x(q)    = log(O_q / O_{q-4}) from prototype/data/proxy_obl.json (18 tickers, 2020Q1..2026Q1).
  y       = ITA-adjusted return over (b0) quarter q itself, (b1) quarter q+1 from quarter end,
            (b2) the 63 trading days starting 63 trading days after quarter end (USAspending lag).
  Metric  = mean cross-sectional Spearman IC across quarters, t-stat.

Run: py -I event_study.py
"""
import json, os, math, random, statistics as st, datetime as dt, bisect

HERE = os.path.dirname(os.path.abspath(__file__))
PROTO = os.path.join(HERE, "..", "prototype", "data")
PR = os.path.join(HERE, "raw_prices")
OUT = os.path.join(HERE, "event_study_results.json")
WINDOWS = {"pre[-20,-1]": (-20, -1), "pre[-5,-1]": (-5, -1), "AR[0]": (0, 0), "AR[+1]": (1, 1),
           "CAR[0,+1]": (0, 1), "CAR[+2,+20]": (2, 20), "CAR[0,+62]": (0, 62),
           "CAR[+63,+83]": (63, 83), "CAR[+63,+125]": (63, 125)}


def load_px(sym):
    d = json.load(open(os.path.join(PR, sym + ".json")))["chart"]["result"][0]
    ts = d["timestamp"]
    adj = d["indicators"].get("adjclose", [{}])[0].get("adjclose") or d["indicators"]["quote"][0]["close"]
    out = {}
    for t, p in zip(ts, adj):
        if p is None:
            continue
        out[dt.datetime.utcfromtimestamp(t).date()] = p
    return out


SYMS = ["LMT", "RTX", "NOC", "GD", "LHX", "HII", "BA", "LDOS", "BAH", "CACI", "SAIC", "KTOS", "AVAV",
        "PLTR", "TXT", "CW", "MRCY", "BWXT", "PSN", "AXON"]
PX = {s: load_px(s) for s in SYMS + ["ITA", "SPY"]}
DATES = sorted(set(PX["ITA"]) & set(PX["SPY"]))
IDX = {d: i for i, d in enumerate(DATES)}


def rets(sym):
    p = PX[sym]
    r = [None] * len(DATES)
    for i in range(1, len(DATES)):
        a, b = p.get(DATES[i - 1]), p.get(DATES[i])
        if a and b:
            r[i] = b / a - 1
    return r


R = {s: rets(s) for s in SYMS + ["ITA", "SPY"]}


def day0(d):
    i = bisect.bisect_left(DATES, d)
    return i if i < len(DATES) else None


def ols(x, y):
    mx, my = st.fmean(x), st.fmean(y)
    sxx = sum((a - mx) ** 2 for a in x)
    b = sum((a - mx) * (c - my) for a, c in zip(x, y)) / sxx if sxx else 0.0
    return my - b * mx, b


def car(sym, i0, model="ita_mm"):
    """Return dict window->CAR (None if data missing)."""
    bench = "SPY" if model == "spy_mm" else "ITA"
    est = [(R[bench][j], R[sym][j]) for j in range(i0 - 260, i0 - 20)
           if 0 < j < len(DATES) and R[sym][j] is not None and R[bench][j] is not None]
    if model == "mkt_adj":
        a, b = 0.0, 1.0
    else:
        if len(est) < 120:
            return None
        a, b = ols([e[0] for e in est], [e[1] for e in est])
    out = {}
    for w, (lo, hi) in WINDOWS.items():
        s, ok = 0.0, True
        for j in range(i0 + lo, i0 + hi + 1):
            if j <= 0 or j >= len(DATES) or R[sym][j] is None or R[bench][j] is None:
                ok = False
                break
            s += R[sym][j] - (a + b * R[bench][j])
        out[w] = s if ok else None
    return out


def tstat(v):
    if len(v) < 3:
        return float("nan")
    sd = st.stdev(v)
    return st.fmean(v) / (sd / math.sqrt(len(v))) if sd else float("nan")


def summarize(evs, model="ita_mm", placebo=True, seed=11):
    rows = []
    for e in evs:
        c = car(e["ticker"], e["i0"], model)
        if c:
            rows.append((e, c))
    res = {"n_events": len(rows)}
    for w in WINDOWS:
        v = [(e, c[w]) for e, c in rows if c[w] is not None]
        xs = [x for _, x in v]
        if len(xs) < 3:
            res[w] = {"n": len(xs)}
            continue
        bydate = {}
        for e, x in v:
            bydate.setdefault(e["i0"], []).append(x)
        dm = [st.fmean(z) for z in bydate.values()]
        res[w] = {"n": len(xs), "mean_bp": round(1e4 * st.fmean(xs), 1), "median_bp": round(1e4 * st.median(xs), 1),
                  "pct_pos": round(100 * sum(x > 0 for x in xs) / len(xs), 1), "t": round(tstat(xs), 2),
                  "n_dates": len(dm), "t_date_clustered": round(tstat(dm), 2)}
    if placebo:
        # placebo: same tickers, random dates in the sample span, away from real events (+-10d)
        rng = random.Random(seed)
        real = {}
        for e, _ in rows:
            real.setdefault(e["ticker"], set()).update(range(e["i0"] - 10, e["i0"] + 11))
        lo_i = min(e["i0"] for e, _ in rows)
        hi_i = max(e["i0"] for e, _ in rows)
        cache = {}
        means = {"AR[+1]": [], "CAR[0,+1]": [], "CAR[+2,+20]": [], "CAR[+63,+83]": [], "CAR[+63,+125]": []}
        obs = {w: res[w].get("mean_bp") for w in means}
        for _ in range(2000):
            acc = {w: [] for w in means}
            for e, _ in rows:
                for _try in range(20):
                    j = rng.randint(lo_i, hi_i)
                    if j not in real[e["ticker"]]:
                        break
                key = (e["ticker"], j)
                if key not in cache:
                    cache[key] = car(e["ticker"], j, model)
                c = cache[key]
                if c:
                    for w in means:
                        if c[w] is not None:
                            acc[w].append(c[w])
            for w in means:
                if acc[w]:
                    means[w].append(1e4 * st.fmean(acc[w]))
        for w in means:
            if obs[w] is None or not means[w]:
                continue
            # centred two-sided test: distance from the placebo mean, not from zero
            # (resumed run 2026-10-13: the first draft compared |m| to |obs|, which mis-states p
            # when non-event dates themselves drift, e.g. a momentum name)
            pm = st.fmean(means[w])
            ge = sum(abs(m - pm) >= abs(obs[w] - pm) for m in means[w])
            res[w]["placebo_p_two_sided"] = round((ge + 1) / (len(means[w]) + 1), 4)
            res[w]["placebo_mean_bp"] = round(pm, 1)
            res[w]["placebo_sd_bp"] = round(st.stdev(means[w]), 1)
    return res, rows


def build_events(actions, rev, start=None, end=None):
    agg = {}
    for a in actions:
        if a["ticker"] not in SYMS or not a.get("action_date"):
            continue
        d = dt.date.fromisoformat(a["action_date"][:10])
        if (start and d < start) or (end and d > end):
            continue
        k = (a["ticker"], d)
        agg[k] = agg.get(k, 0.0) + float(a["amount"])
    evs = []
    for (t, d), amt in agg.items():
        i0 = day0(d)
        if i0 is None or i0 < 261:
            continue
        r = rev.get(t, {}).get("revenue_usd")
        evs.append({"ticker": t, "date": d.isoformat(), "i0": i0, "amount": amt,
                    "rel": amt / r if r else None})
    return evs


def nonoverlap(evs, gap=10):
    keep = []
    by = {}
    for e in sorted(evs, key=lambda x: -x["amount"]):
        ks = by.setdefault(e["ticker"], [])
        if all(abs(e["i0"] - k) > gap for k in ks):
            ks.append(e["i0"])
            keep.append(e)
    return keep


def spearman(a, b):
    def rk(v):
        o = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(o):
            j = i
            while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]:
                j += 1
            for k in range(i, j + 1):
                r[o[k]] = (i + j) / 2 + 1
            i = j + 1
        return r
    ra, rb = rk(a), rk(b)
    ma, mb = st.fmean(ra), st.fmean(rb)
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    den = math.sqrt(sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb))
    return num / den if den else float("nan")


def leg_a():
    rev = json.load(open(os.path.join(PROTO, "revenue.json")))
    out = {"revenue_basis": "FY2025 10-K revenue from prototype/data/revenue.json (used as a fixed scale for all years)"}
    proto = json.load(open(os.path.join(PROTO, "actions.json")))
    ext_raw = json.load(open(os.path.join(HERE, "raw_usasp", "actions_ext.json")))
    ext, seen = [], set()
    for rows in ext_raw.values():
        for a in rows:
            k = (a.get("gid"), a.get("action_date"), a.get("mod"), a.get("amount"))
            if k in seen:
                continue
            seen.add(k)
            ext.append(a)
    out["ext_actions_rows"] = len(ext)
    out["ext_tickers_present"] = sorted({a["ticker"] for a in ext})
    samples = {"A1_prototype_window": build_events(proto, rev),
               "A2_extended_2022_2026": build_events(ext, rev)}
    for name, evs in samples.items():
        out[name] = {"ticker_days": len(evs)}
        for fname, f in (("LARGE_ge_100M", lambda e: e["amount"] >= 1e8),
                         ("MATERIAL_ge_1pct_rev", lambda e: e["rel"] is not None and e["rel"] >= 0.01),
                         ("MATERIAL_ge_3pct_rev", lambda e: e["rel"] is not None and e["rel"] >= 0.03)):
            sel = nonoverlap([e for e in evs if f(e)])
            if len(sel) < 3:
                out[name][fname] = {"n_events": len(sel)}
                continue
            res, rows = summarize(sel, "ita_mm", placebo=(name.startswith("A2") or len(sel) >= 15))
            res["by_ticker_n"] = {}
            for e, _ in rows:
                res["by_ticker_n"][e["ticker"]] = res["by_ticker_n"].get(e["ticker"], 0) + 1
            # size -> reaction
            pairs = [(e["rel"], c["CAR[0,+1]"]) for e, c in rows if e["rel"] and c["CAR[0,+1]"] is not None]
            if len(pairs) > 5:
                res["spearman_relsize_vs_CAR01"] = round(spearman([p[0] for p in pairs], [p[1] for p in pairs]), 3)
            rob = {}
            for m in ("mkt_adj", "spy_mm"):
                r2, _ = summarize(sel, m, placebo=False)
                rob[m] = {w: r2[w] for w in ("CAR[0,+1]", "CAR[+2,+20]", "CAR[+63,+83]", "CAR[+63,+125]")}
            res["robustness"] = rob
            out[name][fname] = res
    # small/mid-cap concentrated names only, where one award can matter
    smid = {"KTOS", "AVAV", "MRCY", "PLTR", "CW", "BWXT", "PSN", "CACI", "SAIC", "BAH", "LDOS", "HII", "AXON"}
    sel = nonoverlap([e for e in samples["A2_extended_2022_2026"] if e["ticker"] in smid and e["rel"] and e["rel"] >= 0.01])
    if len(sel) >= 3:
        res, _ = summarize(sel, "ita_mm", placebo=True, seed=13)
        out["A2_extended_2022_2026"]["SMID_MATERIAL_ge_1pct_rev"] = res
    return out


def leg_b():
    obl = json.load(open(os.path.join(PROTO, "proxy_obl.json")))
    qs = [(y, q) for y in range(2020, 2027) for q in range(1, 5) if (y, q) <= (2026, 1)]

    def qend(y, q):
        return dt.date(y + (q == 4), (3 * q) % 12 + 1, 1) - dt.timedelta(days=1)

    def adjret(sym, i_from, i_to):
        s = 0.0
        for j in range(i_from + 1, i_to + 1):
            if j >= len(DATES) or R[sym][j] is None or R["ITA"][j] is None:
                return None
            s += R[sym][j] - R["ITA"][j]
        return s

    res = {"universe": sorted(obl), "note": "exploratory quarterly design; the pre-registered H2 is monthly and is NOT run here"}
    for leg in ("b0_same_quarter", "b1_next_quarter_from_qend", "b2_63d_after_63d_lag"):
        ics = []
        for k in range(4, len(qs)):
            y, q = qs[k]
            xs, ys = [], []
            for t in obl:
                o1, o0 = obl[t].get("%d-Q%d" % qs[k]), obl[t].get("%d-Q%d" % qs[k - 4])
                if not o1 or not o0 or o1 <= 0 or o0 <= 0:
                    continue
                vals = sorted(obl[t].values())
                if vals[len(vals) // 2] < 5e6:
                    continue
                e_i = day0(qend(y, q))
                if e_i is None:
                    continue
                if leg == "b0_same_quarter":
                    s_i = day0(qend(*qs[k - 1]))
                    r = adjret(t, s_i, e_i) if s_i is not None else None
                elif leg == "b1_next_quarter_from_qend":
                    r = adjret(t, e_i, e_i + 63)
                else:
                    r = adjret(t, e_i + 63, e_i + 126)
                if r is None:
                    continue
                xs.append(math.log(o1 / o0))
                ys.append(r)
            if len(xs) >= 8:
                ics.append(("%d-Q%d" % (y, q), round(spearman(xs, ys), 3), len(xs)))
        v = [i[1] for i in ics]
        res[leg] = {"quarters": len(v), "mean_IC": round(st.fmean(v), 3) if v else None,
                    "t": round(tstat(v), 2) if len(v) > 2 else None,
                    "pct_quarters_IC_pos": round(100 * sum(i > 0 for i in v) / len(v), 1) if v else None,
                    "by_quarter": ics}
    return res


if __name__ == "__main__":
    out = {"run": dt.datetime.now().isoformat(timespec="seconds"), "price_source": "Yahoo Finance chart API, adjusted close, pulled 2026-10-13",
           "price_span": [DATES[0].isoformat(), DATES[-1].isoformat()], "windows": WINDOWS}
    out["leg_a"] = leg_a()
    out["leg_b"] = leg_b()
    json.dump(out, open(OUT, "w"), indent=1, default=str)
    print(json.dumps(out, indent=1, default=str)[:20000])
