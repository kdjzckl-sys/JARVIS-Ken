"""Diagnostics on the one exploratory hit in event_study.py (research only).
SMID MATERIAL (>=1% of FY25 revenue) events, window CAR[+63,+83] (the post-USAspending-lag window).
Checks: robustness to benchmark model, by-ticker and by-year split, leave-one-ticker-out,
calendar clustering (ticker x quarter of the window start), and the same window for primes.
Run: py -I es_diagnostics.py"""
import json, os, sys, statistics as st, math

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)  # -I drops the script dir from sys.path
import event_study as E  # noqa: E402
rev = json.load(open(os.path.join(E.PROTO, "revenue.json")))
ext_raw = json.load(open(os.path.join(HERE, "raw_usasp", "actions_ext.json")))
ext, seen = [], set()
for rows in ext_raw.values():
    for a in rows:
        k = (a.get("gid"), a.get("action_date"), a.get("mod"), a.get("amount"))
        if k not in seen:
            seen.add(k)
            ext.append(a)
evs = E.build_events(ext, rev)
SMID = {"KTOS", "AVAV", "MRCY", "PLTR", "CW", "BWXT", "PSN", "CACI", "SAIC", "BAH", "LDOS", "HII", "AXON"}
W = "CAR[+63,+83]"
out = {}


def stats(v):
    return {"n": len(v), "mean_bp": round(1e4 * st.fmean(v), 1) if v else None,
            "t": round(E.tstat(v), 2) if len(v) > 2 else None}


for label, flt in (("SMID_ge1pct", lambda e: e["ticker"] in SMID and e["rel"] and e["rel"] >= 0.01),
                   ("PRIMES_ge1pct", lambda e: e["ticker"] not in SMID and e["rel"] and e["rel"] >= 0.01)):
    sel = E.nonoverlap([e for e in evs if flt(e)])
    res = {}
    for model in ("ita_mm", "mkt_adj", "spy_mm"):
        vals = []
        for e in sel:
            c = E.car(e["ticker"], e["i0"], model)
            if c and c[W] is not None:
                vals.append((e, c[W], c["CAR[0,+1]"], c["AR[+1]"]))
        res[model] = stats([x[1] for x in vals])
        if model == "ita_mm":
            bt, by = {}, {}
            for e, x, _, _ in vals:
                bt.setdefault(e["ticker"], []).append(x)
                by.setdefault(e["date"][:4], []).append(x)
            res["by_ticker"] = {t: stats(v) for t, v in sorted(bt.items())}
            res["by_year"] = {y: stats(v) for y, v in sorted(by.items())}
            res["leave_one_ticker_out"] = {t: stats([x for e, x, _, _ in vals if e["ticker"] != t]) for t in bt}
            # calendar clustering: average within ticker x calendar quarter of the window start
            cl = {}
            for e, x, _, _ in vals:
                d = E.DATES[min(e["i0"] + 63, len(E.DATES) - 1)]
                cl.setdefault((e["ticker"], d.year, (d.month - 1) // 3), []).append(x)
            res["calendar_clustered"] = stats([st.fmean(v) for v in cl.values()])
            res["announcement_CAR01"] = stats([x[2] for x in vals if x[2] is not None])
            res["day_plus1"] = stats([x[3] for x in vals if x[3] is not None])
    out[label] = res

json.dump(out, open(os.path.join(HERE, "es_diagnostics.json"), "w"), indent=1)
for lab, r in out.items():
    print("\n==", lab)
    for m in ("ita_mm", "mkt_adj", "spy_mm"):
        print("  ", m, r[m])
    print("   calendar_clustered", r["calendar_clustered"])
    print("   by_year", r["by_year"])
    print("   by_ticker", {t: (v["n"], v["mean_bp"]) for t, v in r["by_ticker"].items()})
    lo = r["leave_one_ticker_out"]
    print("   LOO min/max mean_bp", min(v["mean_bp"] for v in lo.values()), max(v["mean_bp"] for v in lo.values()),
          "LOO min t", min(v["t"] for v in lo.values()))
