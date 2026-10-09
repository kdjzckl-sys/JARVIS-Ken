"""Strategy-book lab CLI.

  python run.py backtest   full pre-registered backtest -> results/
  python run.py today      current target weights -> paper/signals-<date>.json + ledger
  python run.py mark       mark the paper book to the latest closes -> ledger
  python run.py verify     check the ledger hash chain (non-zero exit if broken)

Signals and paper records only. No broker, no orders, no keys.
"""
import argparse
import bisect
import csv
import datetime as dt
import hashlib
import json
import math
import os
import sys
import time
import uuid

import data as D
import engine
import metrics as M
import paper
import strategies as S

LAB = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(LAB, "results")
PAPER = os.path.join(LAB, "paper")
PREREG = os.path.join(LAB, "PREREGISTRATION.md")
LEDGER = os.path.join(PAPER, "ledger.jsonl")
CODE_FILES = ["data.py", "strategies.py", "engine.py", "metrics.py", "run.py", "paper.py"]

BASE_COST = 5.0
COST_GRID = [0.0, 5.0, 10.0, 25.0]
N_TRIALS = 7
DSR_GATE, POST_SR_GATE = 0.95, 0.30

# Post-publication start per trial = the journal issue date of the source paper.
PUB = {
    "S1-LS": ("2012-05-01", "Moskowitz, Ooi & Pedersen, J. Financial Economics 104(2), May 2012"),
    "S1-LF": ("2012-05-01", "Moskowitz, Ooi & Pedersen, J. Financial Economics 104(2), May 2012"),
    "S2": ("2016-01-01", "Lucca & Moench, J. Finance 70(1), Feb 2015; split 1994-2011 / 2012-2015 / 2016+ "
                         "per the pre-registration, post-publication = 2016+"),
    "S3": ("2018-02-01", "Koijen, Moskowitz, Pedersen & Vrugt, J. Financial Economics 127(2), Feb 2018 "
                         "(the later of the two sources; Asness, Moskowitz & Pedersen, J. Finance, Jun 2013)"),
    "S4": ("2022-06-01", "Shapiro, Sudhof & Wilson, 'Measuring News Sentiment', J. Econometrics 228(2), Jun 2022"),
    "S5": ("2015-01-01", "Brogaard & Detzel, Management Science 61(1), Jan 2015"),
    "BOOK": ("2022-06-01", "no source paper; the blend exists only once its last component (S4) is published"),
}
S2_SPLITS = [("1994-2011", None, "2012-01-01"), ("2012-2015", "2012-01-01", "2016-01-01"),
             ("2016+", "2016-01-01", None)]

VINTAGE_CAVEAT = {
    "S4": "Caveat: backtested on today's revised DNSI vintage (re-estimated history, source archive changed "
          "LexisNexis -> Factiva in 2021); the 5-session lag cannot fix that.",
    "S5": "Caveat: backtested on today's USEPUINDXD vintage; EPU daily counts can be revised and the lag "
          "cannot fix that.",
    "BOOK": "Caveat: contains S4 and S5, so it inherits their revised-vintage sentiment data.",
}

INTERPRETATIONS = [
    "Trading frequency: a strategy trades ONLY on its rebalance rows (S1/S3/S5/BOOK month-end, S4 week-end, "
    "S2 daily); between them holdings drift with prices. 'Monthly' is read as the papers and the "
    "'60/40 monthly rebalanced' benchmark read it. The 2.0x gross cap is enforced at every close: a drifted "
    "book above the cap is cut back and the cut is costed.",
    "Calendar: month-end, week-end and 'day before an FOMC announcement' are decided from the published NYSE "
    "holiday rules (plus closures announced in advance), never from the next row of price data. 9/11 and "
    "Sandy are not in the rules; they were not known in advance.",
    "Publication lag counted in SPY sessions: an observation dated d is usable at the close of the k-th SPY "
    "session strictly after d (k = 1 FRED/EPU, 5 DNSI). Sessions run later than weekdays around holidays, so "
    "this is never earlier than k business days.",
    "Cash and hurdle: cash earned from close t to close t+1 = DTB3 known at t (lagged 1 session) / 252, on the "
    "discount-basis quote. The same series is the Sharpe hurdle, so an all-cash book has excess return 0.",
    "S1 12-month excess return = price ratio between this month-end session and the month-end session 12 "
    "calendar months earlier, minus compounded cash over the same sessions. 'Enters after 12m of history' = "
    "the asset has a price at that earlier month-end. N = number of eligible assets, so a long/flat asset "
    "with a negative signal still counts in N. EWMA vol: recursive exponentially weighted mean/variance of "
    "daily total returns, alpha = 1/61, annualized x sqrt(252), demeaned (as in Moskowitz et al.).",
    "S1 with few eligible assets: 1994-01 to 2002-08 only SPY is eligible (N=1), so S1 is a single SPY "
    "position sized 0.40/sigma and clipped at 2.0x. That is the rule as written; nothing was changed.",
    "S2 enters at the close before a scheduled announcement day and exits at the announcement-day close "
    "(two units of turnover per event). Live from the first 1994 session. Extra lag does not change it: its "
    "only input is a calendar published months ahead.",
    "S3 'DGS10 below its own 252-day mean': the mean of the last 252 native DGS10 observations (FRED business "
    "days), compared with the same-dated DGS10 print, both after the 1-day lag.",
    "S4 'DNSI 21 business days earlier (lagged)': the lagged, session-aligned DNSI value 21 SPY sessions "
    "before the decision session. Strict '>' holds SPY; a tie holds IEF.",
    "S5 '30-day mean': mean of the 30 native calendar-day EPU observations ending on the observation date "
    "(full windows only), then lagged 1 session. '252-day 80th percentile': linear-interpolation (type 7) "
    "percentile of that lagged series over the last 252 SPY sessions including today.",
    "BOOK sleeve vol: sample stdev of each sleeve's own daily NET returns (at the run's cost level) over the "
    "252 sessions ending at the rebalance close. A sleeve that sat in cash for the whole window has near-zero "
    "vol and therefore takes almost all of BOOK's risk budget; that is the pre-registered rule and is reported, "
    "not fixed. BOOK goes live once all four sleeves have 252 returns.",
    "Post-publication start = journal issue date of the source paper (S3: the later of its two papers; BOOK: "
    "its last component's). S2 post-publication = 2016+ (first full year after the 2015 JF article; the "
    "KWG 2021 test window).",
    "Verdict 'still positive at 10 bps' = full-sample AND post-publication Sharpe both > 0 at 10 bps.",
    "DSR: N = 7 primary trials; cross-trial variance = sample variance (n-1) of the 7 daily Sharpe ratios at "
    "the 5 bps base case; skew/kurtosis are each trial's own daily excess-return moments.",
    "Lag sensitivity: +1 session on every signal input - FRED/EPU/DNSI availability, S1 prices and EWMA vol, "
    "BOOK sleeve vol. Execution timing is unchanged.",
    "Long sample: synthetic 10y returns before IEF's first traded return (2002-07-31), IEF after. Sample is "
    "still bounded by the master calendar (SPY from 1993-01-29). Modified duration = (1-(1+y/2)^-20)/y.",
    "Yahoo's bar for the current session is dropped when the download happened before 16:20 ET that day: it "
    "is an intraday price, not a close.",
]

NOT_MODELED = [
    "Taxes (every rebalance here would realize gains; S2 is entirely short-term).",
    "Intraday gaps, auction slippage, market impact or partial fills beyond the flat bps-per-turnover cost.",
    "Broker cash sweep rates below T-bills, and margin rates above DTB3 + 1.50%.",
    "Margin calls and maintenance margin. The 2.0x cap is applied at closes only.",
    "Hard-to-borrow fees above 0.50%/yr, short recalls, and the rebate a large account would earn on proceeds.",
    "ETF tracking error beyond what the adjusted close already contains, fund closures, and DBC/UUP "
    "structure (futures roll, K-1 tax treatment).",
    "Survivorship: the ETF universe was chosen in 2026 with hindsight; every one of these funds survived.",
    "Real-time vintages. The DNSI and USEPUINDXD histories are TODAY'S vintage, not what was published in "
    "real time. The SF Fed index is day fixed effects re-estimated over the whole sample, and its source "
    "archive changed: the 2020 Economic Letter series was built on LexisNexis, and since April 2021 it uses "
    "24 Factiva newspapers (the workbook's own methodology sheet). EPU daily counts can also be revised. So "
    "S4, S5 and BOOK are backtested on revised sentiment data, and no publication lag can fix that. Their "
    "backtests are optimistic by an unknown amount. The FRED Treasury series are also current vintage, "
    "though they are rarely revised.",
    "Yahoo's adjusted close is rebuilt retroactively for distributions; only ratios are used, but any "
    "Yahoo data error flows straight through (none was patched).",
    "FOMC schedule as realized: a scheduled meeting moved or cancelled after the calendar was published is "
    "labelled as it finally happened.",
]


# --------------------------------------------------------------------------------------
# small utils
# --------------------------------------------------------------------------------------

def d_(s):
    return dt.date.fromisoformat(s) if s else None


def code_sha():
    h = hashlib.sha256()
    for f in CODE_FILES:
        with open(os.path.join(LAB, f), "rb") as fh:
            h.update(f.encode() + b"\0" + fh.read() + b"\0")
    return h.hexdigest()


def clean(o):
    """JSON-safe copy: drop private keys, turn NaN/inf into None, dates into ISO strings."""
    if isinstance(o, dict):
        return {str(k): clean(v) for k, v in o.items() if not str(k).startswith("_")}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if isinstance(o, float):
        return o if math.isfinite(o) else None
    if isinstance(o, (dt.date, dt.datetime)):
        return o.isoformat()
    return o


def pct(x, nd=1):
    return "n/a" if x is None else ("%.*f%%" % (nd, 100.0 * x))


def num(x, nd=2):
    return "n/a" if x is None else ("%.*f" % (nd, x))


def windows_for(name):
    post = PUB[name][0]
    if name == "S2":
        return [(lbl, a, b) for lbl, a, b in S2_SPLITS]
    return [("pre-publication", None, post), ("post-publication", post, None)]


def post_window(name):
    return (PUB[name][0], None)


def verdict(full_dsr, post_sr5, full_sr10, post_sr10):
    gates = {
        "full_sample_dsr_gt_0.95": full_dsr is not None and full_dsr > DSR_GATE,
        "post_publication_sharpe_gt_0.30": post_sr5 is not None and post_sr5 > POST_SR_GATE,
        "positive_at_10bps_full_and_post": (full_sr10 is not None and full_sr10 > 0
                                            and post_sr10 is not None and post_sr10 > 0),
    }
    if post_sr5 is None or post_sr5 <= 0:
        label = "DEAD"
    elif all(gates.values()):
        label = "GO-PAPER"
    else:
        label = "WATCH"
    return label, gates


# --------------------------------------------------------------------------------------
# backtest
# --------------------------------------------------------------------------------------

def run_set(data, lag, cost, which=None):
    Ws, Rs = S.build(data, lag=lag, cost_bps=cost, which=which)
    return Ws, Rs


def cmd_backtest(args):
    t0 = time.time()
    data = D.load(offline=args.offline, refresh=args.refresh)
    t_load = time.time() - t0
    engine.add_synthetic_bond(data)
    names = S.PRIMARY

    # --- base case + cost grid (lag as pre-registered)
    by_cost = {}
    for c in COST_GRID:
        by_cost[c] = run_set(data, 0, c, names)
    Ws, Rs = by_cost[BASE_COST]
    BWs, BRs = S.benchmarks(data, BASE_COST)
    # --- lag +1
    LWs, LRs = run_set(data, 1, BASE_COST, names)
    # --- long sample (synthetic 10y before IEF)
    XWs, XRs = run_set(data, 0, BASE_COST, ["S3-long", "S4-long"])

    def summ(res, a=None, b=None):
        return M.summarize(data, res, d_(a), d_(b))

    out = {"strategies": {}, "benchmarks": {}, "robustness": {}}
    full = {k: summ(Rs[k]) for k in names}

    # --- deflation across the 7 primary trials
    srs = [full[k]["sr_daily"] for k in names]
    m_ = sum(srs) / len(srs)
    var_tr = sum((x - m_) ** 2 for x in srs) / (len(srs) - 1)
    sr0 = M.expected_max_sr(var_tr, N_TRIALS)
    for k in names:
        full[k]["dsr"] = M.deflated_sharpe(full[k]["_inf"], sr0)
    out["deflation"] = {"n_trials": N_TRIALS, "trials": names,
                        "sr_daily_by_trial": dict(zip(names, srs)),
                        "cross_trial_variance_daily": var_tr,
                        "sr0_daily": sr0, "sr0_annualized": sr0 * M.SQRT252,
                        "method": "Bailey & Lopez de Prado (2014); sample variance of the 7 daily Sharpes"}

    for k in names:
        post_a, post_b = post_window(k)
        subs = {lbl: summ(Rs[k], a, b) for lbl, a, b in windows_for(k)}
        post = summ(Rs[k], post_a, post_b)
        cost_tbl = {}
        for c in COST_GRID:
            f_ = summ(by_cost[c][1][k])
            p_ = summ(by_cost[c][1][k], post_a, post_b)
            cost_tbl[str(int(c))] = {"full_sharpe": f_["sharpe"], "post_sharpe": p_.get("sharpe"),
                                     "full_cagr": f_["cagr"], "post_cagr": p_.get("cagr")}
        lf, lp = summ(LRs[k]), summ(LRs[k], post_a, post_b)
        lag_tbl = {"full_sharpe": lf["sharpe"], "post_sharpe": lp.get("sharpe"),
                   "full_cagr": lf["cagr"], "post_cagr": lp.get("cagr"),
                   "note": "; ".join(LWs[k].notes) or None}
        label, gates = verdict(full[k]["dsr"], post.get("sharpe"),
                               cost_tbl["10"]["full_sharpe"], cost_tbl["10"]["post_sharpe"])
        bench_windows = {}
        for lbl, a, b in windows_for(k) + [("full", data.dates[Ws[k].start].isoformat(), None)]:
            bench_windows[lbl] = {bk: (lambda s: None if s is None or s.get("insufficient") else
                                       {"sharpe": s["sharpe"], "cagr": s["cagr"], "max_dd": s["max_dd"]})(summ(BRs[bk], a, b))
                                  for bk in ("SPY", "60/40")}
        out["strategies"][k] = {
            "start": data.dates[Ws[k].start].isoformat(),
            "publication": {"post_start": PUB[k][0], "source": PUB[k][1]},
            "full": full[k], "post_publication": post, "subperiods": subs,
            "cost_sensitivity": cost_tbl, "lag_plus_1": lag_tbl,
            "benchmarks_same_windows": bench_windows,
            "verdict": {"label": label, "gates": gates, "caveat": VINTAGE_CAVEAT.get(k),
                        "inputs": {"full_dsr": full[k]["dsr"], "post_sharpe_5bps": post.get("sharpe"),
                                   "full_sharpe_10bps": cost_tbl["10"]["full_sharpe"],
                                   "post_sharpe_10bps": cost_tbl["10"]["post_sharpe"]}},
            "engine": {"forced_delever_closes": Rs[k].forced_delever,
                       "missing_return_hits": Rs[k].missing_return_hits},
        }
    for bk in ("SPY", "60/40", "IEF"):
        out["benchmarks"][bk] = {"start": data.dates[BWs[bk].start].isoformat(), "full": summ(BRs[bk])}
    for xk, base_k in (("S3-long", "S3"), ("S4-long", "S4")):
        post_a = PUB[base_k][0]
        out["robustness"][xk] = {
            "start": data.dates[XWs[xk].start].isoformat(),
            "full": summ(XRs[xk]),
            "pre_ief": summ(XRs[xk], None, "2002-07-31"),
            "pre_publication": summ(XRs[xk], None, post_a),
            "post_publication": summ(XRs[xk], post_a, None),
        }
    if "BOOK" in Ws and getattr(Ws["BOOK"], "sleeve_weights", None):
        sw = Ws["BOOK"].sleeve_weights
        months = sorted(sw)
        dom = {}
        for i in months:
            top = max(sw[i]["sleeve_weight"].items(), key=lambda kv: kv[1])
            if top[1] > 0.90:
                dom[top[0]] = dom.get(top[0], 0) + 1
        out["robustness"]["BOOK_sleeve_concentration"] = {
            "rebalances": len(months),
            "months_with_one_sleeve_over_90pct": dom,
            "latest": {"date": data.dates[months[-1]].isoformat(),
                       "sleeve_weight": sw[months[-1]]["sleeve_weight"]} if months else None}

    meta = {
        "generated_at_utc": paper.utc_now_iso(),
        "prereg_sha256": paper.sha256_file(PREREG),
        "code_sha256": code_sha(),
        "data_last_session": data.dates[-1].isoformat(),
        "base_cost_bps": BASE_COST, "cost_grid_bps": COST_GRID,
        "runtime_seconds": {"load": round(t_load, 2)},
        "sources": data.info.get("sources"),
        "calendar": data.info.get("calendar"),
        "gaps": data.info.get("gaps"),
        "big_moves_gt_15pct": data.info.get("big_moves"),
        "fomc_in_sample": data.info.get("fomc_in_sample"),
        "fomc_dates_not_spy_sessions": data.info.get("fomc_dates_not_spy_sessions"),
        "interpretations": INTERPRETATIONS,
        "not_modeled": NOT_MODELED,
    }
    out = {"meta": meta, **out}
    os.makedirs(RESULTS, exist_ok=True)
    write_equity_csv(data, {**{k: Rs[k] for k in names}, **{k: BRs[k] for k in ("SPY", "60/40", "IEF")}})
    run_id = uuid.uuid4().hex[:12]
    append_trials(run_id, meta, out, LRs, by_cost, data)
    meta["runtime_seconds"]["total"] = round(time.time() - t0, 2)
    meta["run_id"] = run_id
    with open(os.path.join(RESULTS, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(clean(out), f, indent=1, sort_keys=False)
    md = render_md(out)
    with open(os.path.join(RESULTS, "RESULTS.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(md)
    print(md.split("\n## Subperiods")[0])
    print("wrote results/summary.json, results/RESULTS.md, results/equity_monthly.csv, results/trials.jsonl")
    print("runtime %.1fs (load %.1fs)" % (time.time() - t0, t_load))


def write_equity_csv(data, results):
    cols = list(results)
    starts = {k: results[k].start for k in cols}
    rows = set(i for i in range(data.n) if data.month_end[i])
    rows |= {s for s in starts.values() if s is not None}
    rows.add(data.n - 1)
    with open(os.path.join(RESULTS, "equity_monthly.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["date"] + cols)
        for i in sorted(rows):
            line = [data.dates[i].isoformat()]
            for k in cols:
                v = results[k].nav[i]
                line.append("" if v is None else "%.6f" % v)
            w.writerow(line)


def append_trials(run_id, meta, out, LRs, by_cost, data):
    path = os.path.join(RESULTS, "trials.jsonl")
    base = {"run_id": run_id, "ts_utc": meta["generated_at_utc"], "prereg_sha256": meta["prereg_sha256"],
            "code_sha256": meta["code_sha256"], "data_last_session": meta["data_last_session"],
            "preregistered": True}
    lines = []
    for k, v in out["strategies"].items():
        lines.append({**base, "kind": "primary", "trial": k, "variant": "base (5 bps, pre-registered lags)",
                      "full_sharpe": v["full"]["sharpe"], "post_sharpe": v["post_publication"].get("sharpe"),
                      "dsr": v["full"]["dsr"], "verdict": v["verdict"]["label"]})
        for c, row in v["cost_sensitivity"].items():
            if float(c) != BASE_COST:
                lines.append({**base, "kind": "robustness", "trial": k, "variant": "cost %s bps" % c,
                              "full_sharpe": row["full_sharpe"], "post_sharpe": row["post_sharpe"]})
        lines.append({**base, "kind": "robustness", "trial": k, "variant": "lag +1 session",
                      "full_sharpe": v["lag_plus_1"]["full_sharpe"], "post_sharpe": v["lag_plus_1"]["post_sharpe"]})
    for xk in ("S3-long", "S4-long"):
        r = out["robustness"][xk]
        lines.append({**base, "kind": "robustness", "trial": xk, "variant": "long sample, synthetic 10y pre-IEF",
                      "full_sharpe": r["full"]["sharpe"], "post_sharpe": r["post_publication"].get("sharpe")})
    with open(path, "a", encoding="utf-8", newline="\n") as f:
        for ln in lines:
            f.write(json.dumps(clean(ln), sort_keys=True) + "\n")


def render_md(out):
    meta = out["meta"]
    L = []
    L.append("# Results: strategy book v1")
    L.append("")
    L.append("Generated %s from data through **%s**. Pre-registration sha256 `%s`. Code sha256 `%s`."
             % (meta["generated_at_utc"], meta["data_last_session"], meta["prereg_sha256"][:16],
                meta["code_sha256"][:16]))
    L.append("Base case: 5 bps one-way, pre-registered lags. Verdicts are computed by `run.py` from the "
             "PREREGISTRATION.md rubric; none is set by hand.")
    L.append("")
    L.append("## Verdicts")
    L.append("")
    for k, v in out["strategies"].items():
        vi, g = v["verdict"]["inputs"], v["verdict"]["gates"]
        L.append("- **%s: %s.** post-publication Sharpe %s (gate > 0.30: %s); full-sample DSR %s (gate > 0.95: %s); "
                 "Sharpe at 10 bps full %s / post %s (gate > 0: %s). Post window starts %s."
                 % (k, v["verdict"]["label"], num(vi["post_sharpe_5bps"]),
                    "pass" if g["post_publication_sharpe_gt_0.30"] else "FAIL",
                    num(vi["full_dsr"], 3), "pass" if g["full_sample_dsr_gt_0.95"] else "FAIL",
                    num(vi["full_sharpe_10bps"]), num(vi["post_sharpe_10bps"]),
                    "pass" if g["positive_at_10bps_full_and_post"] else "FAIL", v["publication"]["post_start"])
                 + ((" " + VINTAGE_CAVEAT[k]) if k in VINTAGE_CAVEAT else ""))
    L.append("")
    L.append("GO-PAPER earns a slot in the forward paper book, not real money. Real money needs 6 months of "
             "forward paper record (see PREREGISTRATION.md).")
    L.append("")
    L.append("## Main table (full sample, 5 bps)")
    L.append("")
    hdr = ["id", "start", "CAGR", "vol", "Sharpe", "SE", "PSR(0)", "DSR", "Sortino", "MaxDD", "DD days",
           "Calmar", "TO/yr", "invested", "avg gross", "best mo", "worst mo", "corr SPY", "beta SPY"]
    L.append("| " + " | ".join(hdr) + " |")
    L.append("|" + "---|" * len(hdr))

    def row(name, s, start, dsr):
        return "| " + " | ".join([
            name, start, pct(s["cagr"]), pct(s["ann_vol"]), num(s["sharpe"]), num(s["sharpe_se"]),
            num(s["psr_vs_0"], 3), num(dsr, 3) if dsr is not None else "-", num(s["sortino"]), pct(s["max_dd"]),
            str(s["max_dd_duration_days"]), num(s["calmar"]), num(s["turnover_per_year"], 1),
            pct(s["pct_time_invested"], 0), num(s["avg_gross_held"]),
            "%s %s" % (s["best_month"][0], pct(s["best_month"][1])) if s["best_month"] else "n/a",
            "%s %s" % (s["worst_month"][0], pct(s["worst_month"][1])) if s["worst_month"] else "n/a",
            num(s["corr_spy"]), num(s["beta_spy"])]) + " |"
    for k, v in out["strategies"].items():
        L.append(row(k, v["full"], v["start"], v["full"]["dsr"]))
    for k, v in out["benchmarks"].items():
        L.append(row("bench " + k, v["full"], v["start"], None))
    L.append("")
    dfl = out["deflation"]
    L.append("Deflation: N = %d trials, cross-trial variance of daily Sharpe = %.3e, SR0 = %.4f daily "
             "(%.2f annualized). Sharpe SE is the Mertens/Lo non-normal standard error; PSR(0) and DSR use "
             "each trial's own skew and kurtosis. DD days = longest peak-to-recovery spell in calendar days "
             "(open spells run to the last date). 'invested' = share of days with any exposure; 'avg gross' = "
             "mean gross exposure carried overnight."
             % (dfl["n_trials"], dfl["cross_trial_variance_daily"], dfl["sr0_daily"], dfl["sr0_annualized"]))
    forced = {k: v["engine"]["forced_delever_closes"] for k, v in out["strategies"].items()
              if v["engine"]["forced_delever_closes"]}
    if forced:
        L.append("")
        L.append("Gross cap: closes where a drifted book sat above its cap and was cut back (costed, counted in "
                 "turnover): %s. S1 sizes to the 2.0x cap at most rebalances, so ordinary drift breaches it."
                 % ", ".join("%s %d" % kv for kv in forced.items()))
    L.append("")
    L.append("## Subperiods (pre vs post publication, 5 bps)")
    L.append("")
    L.append("| id | window | from | to | CAGR | vol | Sharpe | SE | MaxDD | SPY Sharpe | 60/40 Sharpe |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|")
    for k, v in out["strategies"].items():
        for lbl, s in v["subperiods"].items():
            bw = v["benchmarks_same_windows"].get(lbl, {})
            if s.get("insufficient"):
                L.append("| %s | %s | - | - | n/a (%d days) | | | | | | |" % (k, lbl, s["n_days"]))
                continue
            L.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
                k, lbl, s["first_return_date"], s["last_return_date"], pct(s["cagr"]), pct(s["ann_vol"]),
                num(s["sharpe"]), num(s["sharpe_se"]), pct(s["max_dd"]),
                num((bw.get("SPY") or {}).get("sharpe")), num((bw.get("60/40") or {}).get("sharpe"))))
    L.append("")
    L.append("Post-publication start dates and sources:")
    L.append("")
    for k, v in out["strategies"].items():
        L.append("- %s: %s. %s" % (k, v["publication"]["post_start"], v["publication"]["source"]))
    L.append("")
    L.append("## Robustness (stress tests, not selection trials)")
    L.append("")
    L.append("### Cost sensitivity (Sharpe, full / post-publication)")
    L.append("")
    L.append("| id | 0 bps | 5 bps | 10 bps | 25 bps | CAGR 0 bps | CAGR 25 bps |")
    L.append("|---|---|---|---|---|---|---|")
    for k, v in out["strategies"].items():
        c = v["cost_sensitivity"]
        L.append("| %s | %s | %s | %s | %s | %s | %s |" % (
            k, *["%s / %s" % (num(c[x]["full_sharpe"]), num(c[x]["post_sharpe"])) for x in ("0", "5", "10", "25")],
            pct(c["0"]["full_cagr"]), pct(c["25"]["full_cagr"])))
    L.append("")
    L.append("### Lag sensitivity (+1 session on every signal input, 5 bps)")
    L.append("")
    L.append("| id | Sharpe full base | Sharpe full lag+1 | Sharpe post base | Sharpe post lag+1 | CAGR base | CAGR lag+1 |")
    L.append("|---|---|---|---|---|---|---|")
    for k, v in out["strategies"].items():
        lg = v["lag_plus_1"]
        L.append("| %s | %s | %s | %s | %s | %s | %s |%s" % (
            k, num(v["full"]["sharpe"]), num(lg["full_sharpe"]), num(v["post_publication"].get("sharpe")),
            num(lg["post_sharpe"]), pct(v["full"]["cagr"]), pct(lg["full_cagr"]),
            (" " + lg["note"]) if lg.get("note") else ""))
    L.append("")
    L.append("### Long sample: synthetic constant-maturity 10y bond before IEF (5 bps)")
    L.append("")
    L.append("| id | from | full Sharpe | full CAGR | full MaxDD | pre-IEF Sharpe | pre-pub Sharpe | post-pub Sharpe |")
    L.append("|---|---|---|---|---|---|---|---|")
    for xk in ("S3-long", "S4-long"):
        r = out["robustness"][xk]
        L.append("| %s | %s | %s | %s | %s | %s | %s | %s |" % (
            xk, r["start"], num(r["full"]["sharpe"]), pct(r["full"]["cagr"]), pct(r["full"]["max_dd"]),
            num(r["pre_ief"].get("sharpe")), num(r["pre_publication"].get("sharpe")),
            num(r["post_publication"].get("sharpe"))))
    bc = out["robustness"].get("BOOK_sleeve_concentration")
    if bc:
        L.append("")
        L.append("### BOOK sleeve concentration")
        L.append("")
        L.append("Of %d monthly BOOK rebalances, months where one sleeve took > 90%% of the weight: %s. "
                 "Latest sleeve weights (%s): %s. A sleeve that sat in cash all year has ~zero trailing vol, "
                 "so inverse-vol hands it the book. This is the pre-registered rule, reported as is."
                 % (bc["rebalances"], json.dumps(bc["months_with_one_sleeve_over_90pct"]) or "none",
                    bc["latest"]["date"] if bc["latest"] else "-",
                    ", ".join("%s %.1f%%" % (a, 100 * b) for a, b in bc["latest"]["sleeve_weight"].items())
                    if bc["latest"] else "-"))
    L.append("")
    L.append("## What this does NOT model")
    L.append("")
    for x in NOT_MODELED:
        L.append("- " + x)
    L.append("")
    L.append("## Interpretations of ambiguous rules")
    L.append("")
    for x in INTERPRETATIONS:
        L.append("- " + x)
    L.append("")
    L.append("## Data actually used")
    L.append("")
    L.append("| series | first | last | obs | note |")
    L.append("|---|---|---|---|---|")
    for k, s in meta["sources"].items():
        note = []
        if s.get("partial_session_dropped"):
            note.append("dropped unfinished session %s" % s["partial_session_dropped"])
        if s.get("missing_values_skipped"):
            note.append("%d missing ('.') skipped" % s["missing_values_skipped"])
        if s.get("sheet"):
            note.append("sheet '%s', headers %s" % (s["sheet"], json.dumps(s.get("headers"))))
        if k == "FOMC":
            note.append("%d scheduled announcements >= 1994-02-04 (%d inside the price sample)"
                        % (s["scheduled_used"], meta["fomc_in_sample"] or 0))
            L.append("| FOMC | %s | %s | %s | %s |" % (s["first"], s["last"], s["scheduled_used"], "; ".join(note)))
            continue
        L.append("| %s | %s | %s | %s | %s |" % (k, s["first"], s["last"], s["n_obs"], "; ".join(note)))
    cal = meta["calendar"]
    L.append("")
    L.append("Calendar check: %d SPY sessions %s to %s. Sessions the NYSE rules expect but SPY lacks: %s. "
             "SPY sessions the rules call closed: %s. Months without exactly one month-end: %s."
             % (cal["sessions"], cal["spy_first"], cal["spy_last"],
                ", ".join(cal["rule_sessions_missing_in_spy"]) or "none",
                ", ".join(cal["spy_sessions_the_rules_call_closed"]) or "none",
                ", ".join(cal["months_without_exactly_one_month_end"]) or "none"))
    big = {k: v for k, v in (meta.get("big_moves_gt_15pct") or {}).items() if v}
    L.append("Daily moves > 15%% (kept, not patched): %s." % (json.dumps(big) if big else "none"))
    L.append("")
    return "\n".join(L)


# --------------------------------------------------------------------------------------
# today / mark / verify
# --------------------------------------------------------------------------------------

def _verdicts():
    p = os.path.join(RESULTS, "summary.json")
    if not os.path.exists(p):
        return {}
    with open(p, "r", encoding="utf-8") as f:
        s = json.load(f)
    return {k: v["verdict"]["label"] for k, v in s.get("strategies", {}).items()}


def _round_w(w):
    return {k: round(v, 6) for k, v in sorted(w.items()) if abs(v) > 1e-12}


def cmd_today(args):
    data = D.load(offline=args.offline, refresh=args.refresh)
    Ws, Rs = S.build(data, lag=0, cost_bps=BASE_COST)
    i = data.n - 1
    T = data.dates[i]
    now = dt.datetime.utcnow().replace(microsecond=0)
    fill = T
    while True:
        fill = D.next_session(fill)
        if D.session_close_utc(fill) > now:
            break
    after_fill = D.next_session(fill)
    last_done = D.utc_to_et(now).date()
    while not (D.is_scheduled_session(last_done) and D.session_close_utc(last_done) + dt.timedelta(minutes=20) <= now):
        last_done -= dt.timedelta(days=1)
    stale = T < last_done
    verdicts = _verdicts()

    inputs = {}
    srcs = data.info.get("sources", {})
    series = [(s, data.raw["yahoo"][s]) for s in D.SYMBOLS if s in data.raw["yahoo"]]
    series += [(k, data.raw["fred"][k]) for k in D.FRED_IDS if k in data.raw["fred"]]
    series.append(("DNSI", data.raw["dnsi"]))
    for k, obs in series:
        lag = D.LAGS.get(k, 0)
        if k in D.SYMBOLS:
            usable = data.px_date[k][i].isoformat() if data.px_date[k][i] else None
        else:
            a = data.aligned(k, lag)[i]
            usable = a[0].isoformat() if a else None
        s = srcs.get(k, {})
        inputs[k] = {"latest_obs": obs[-1][0].isoformat() if obs else None,
                     "usable_at_signal_close": usable, "lag_sessions": lag,
                     "fetch": s.get("status", "no-fetch (fixture)"), "fetched_at_utc": s.get("fetched_at_utc")}

    print("Signal date (last complete close): %s%s" % (T, "   WARNING: data is stale, last finished session is %s" % last_done if stale else ""))
    print("Backtest convention: weights decided at the %s close are held from that close and earn %s's return." % (T, D.next_session(T)))
    print("Paper fill rule: first NYSE close after this record is written -> %s 16:00 ET; earns returns from "
          "there to %s and on. A paper fill one close later than the backtest = the lag+1 robustness case." % (fill, after_fill))
    print("")
    print("Inputs (latest observation / usable at the %s close after lag):" % T)
    for k, v in inputs.items():
        print("  %-11s latest %s  usable %s  (lag %d, %s)" % (k, v["latest_obs"], v["usable_at_signal_close"], v["lag_sessions"], v["fetch"]))
    print("")

    sig = {"signal_date": T.isoformat(), "generated_at_utc": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
           "fill_rule": "first NYSE close after generated_at_utc", "expected_fill_date": fill.isoformat(),
           "backtest_convention": "weights earn the return of the next session after signal_date",
           "prereg_sha256": paper.sha256_file(PREREG), "code_sha256": code_sha(),
           "inputs": inputs, "strategies": {}}
    for k in S.PRIMARY:
        W, R = Ws[k], Rs[k]
        last_reb = max((j for j in range(W.start, i + 1) if W.rebal[j]), default=None)
        entry = {"target": _round_w(W.w[i] or {}), "rebalance_on_signal_date": bool(W.rebal[i]),
                 "last_rebalance": data.dates[last_reb].isoformat() if last_reb is not None else None,
                 "held_backtest_after_close": _round_w(R.held_last), "gross_cap": W.cap,
                 "backtest_verdict": verdicts.get(k), "in_paper_book": verdicts.get(k) == "GO-PAPER",
                 "inputs_asof": clean(W.asof(i))}
        sig["strategies"][k] = entry
        tw = ", ".join("%s %+.3f" % (s, v) for s, v in entry["target"].items()) or "100% cash"
        print("%-6s target: %s" % (k, tw))
        print("       rebalance today: %s | last rebalance %s | verdict %s"
              % ("yes" if entry["rebalance_on_signal_date"] else "no", entry["last_rebalance"], entry["backtest_verdict"] or "no backtest yet"))
        print("       as of: %s" % json.dumps(entry["inputs_asof"], sort_keys=True))

    os.makedirs(PAPER, exist_ok=True)
    sig_path = os.path.join(PAPER, "signals-%s.json" % T.isoformat())
    if os.path.exists(sig_path):
        print("\n%s already exists for this signal date; left unchanged." % os.path.relpath(sig_path, LAB))
    else:
        with open(sig_path, "w", encoding="utf-8", newline="\n") as f:
            json.dump(clean(sig), f, indent=1, sort_keys=True)
        print("\nwrote %s" % os.path.relpath(sig_path, LAB))

    g = paper.ensure_genesis(LEDGER, PREREG)
    if g:
        print("ledger genesis written (prereg sha256 %s)" % g["prereg_sha256"][:16])
    recs = paper.read_records(LEDGER)
    have = {(r.get("signal_date"), r.get("strategy")) for r in recs if r.get("type") == "signal"}
    last_target = {}
    for r in recs:
        if r.get("type") == "signal":
            last_target[r["strategy"]] = r["target"]
    added = 0
    for k, e in sig["strategies"].items():
        if (T.isoformat(), k) in have:
            continue
        prev = last_target.get(k)
        rebalance = e["rebalance_on_signal_date"] or prev is None or prev != e["target"]
        paper.append(LEDGER, {
            "type": "signal", "strategy": k, "signal_date": T.isoformat(),
            "written_at_utc": paper.utc_now_iso(), "fill_rule": sig["fill_rule"],
            "expected_fill_date": fill.isoformat(), "target": e["target"], "rebalance": rebalance,
            "gross_cap": e["gross_cap"], "backtest_verdict": e["backtest_verdict"],
            "in_paper_book": e["in_paper_book"], "prereg_sha256": sig["prereg_sha256"],
            "code_sha256": sig["code_sha256"]})
        added += 1
    print("ledger: %d signal record(s) appended, %d already present for %s" % (added, len(S.PRIMARY) - added, T))


def cmd_mark(args):
    code, msgs = paper.verify(LEDGER, PREREG)
    if code == 1:
        print("\n".join(msgs))
        print("refusing to mark a broken ledger")
        sys.exit(1)
    data = D.load(offline=args.offline, refresh=args.refresh)
    n = data.n
    T = data.dates[-1]
    recs = paper.read_records(LEDGER)
    if any(r.get("type") == "mark" and r.get("mark_date") == T.isoformat() for r in recs):
        print("mark for %s already in the ledger; nothing appended" % T)
        return
    closes = [D.session_close_utc(d) for d in data.dates]
    signals = [r for r in recs if r.get("type") == "signal"]
    names = []
    for r in signals:
        if r["strategy"] not in names:
            names.append(r["strategy"])
    book = {}
    for name in names:
        srecs = [r for r in signals if r["strategy"] == name]
        byrow = {}
        pending = []
        for r in srecs:
            w_at = dt.datetime.strptime(r["written_at_utc"], "%Y-%m-%dT%H:%M:%SZ")
            k = bisect.bisect_right(closes, w_at)
            if k >= n:
                pending.append(r["signal_date"])
            else:
                byrow[k] = r
        if not byrow:
            book[name] = {"status": "pending", "n_signals": len(srecs), "pending_signals": pending,
                          "expected_fill": srecs[-1].get("expected_fill_date"),
                          "in_paper_book": srecs[-1].get("in_paper_book")}
            continue
        first = min(byrow)
        W = S.Weights(name, n, cap=srecs[-1].get("gross_cap", 2.0))
        cur = None
        for i in range(first, n):
            if i in byrow:
                r = byrow[i]
                cur = r["target"]
                W.set(i, cur, r["rebalance"] or i == first)
            elif cur is not None:
                W.set(i, cur, False)
        res = engine.run(data, W, BASE_COST)
        rows = [i for i in range(first + 1, n) if res.net[i] is not None]
        navs = [1.0] + [res.nav[i] for i in rows]
        dd = M.drawdown([data.dates[first]] + [data.dates[i] for i in rows], navs) if rows else None
        inf = M.sharpe_inference([res.excess[i] for i in rows]) if len(rows) >= 20 else None
        book[name] = {"status": "live", "first_fill": data.dates[first].isoformat(), "n_signals": len(srecs),
                      "n_fills": len(byrow), "pending_signals": pending, "sessions_live": len(rows),
                      "nav": res.nav[n - 1], "return_since_first_fill": res.nav[n - 1] - 1.0,
                      "max_dd": dd["max_dd"] if dd else 0.0,
                      "sharpe": inf["sharpe"] if inf else None,
                      "held_after_close": _round_w(res.held_last),
                      "in_paper_book": srecs[-1].get("in_paper_book")}
    rec = {"type": "mark", "mark_date": T.isoformat(), "written_at_utc": paper.utc_now_iso(),
           "cost_bps": BASE_COST, "prices": "Yahoo adjusted close", "book": clean(book)}
    paper.append(LEDGER, rec)
    print("mark %s appended for %d strateg%s" % (T, len(book), "y" if len(book) == 1 else "ies"))
    for k, v in book.items():
        if v["status"] == "pending":
            print("  %-6s pending: no fill yet (expected %s)" % (k, v.get("expected_fill")))
        else:
            print("  %-6s nav %.4f since %s (%d sessions), maxDD %s" % (k, v["nav"], v["first_fill"], v["sessions_live"], pct(v["max_dd"])))


def cmd_verify(args):
    code, msgs = paper.verify(LEDGER, PREREG)
    for m in msgs:
        print(m)
    sys.exit(code)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["backtest", "today", "mark", "verify"])
    ap.add_argument("--offline", action="store_true", help="use lab/.cache only, never the network")
    ap.add_argument("--refresh", action="store_true", help="re-download even if the cache is fresh")
    args = ap.parse_args(argv)
    {"backtest": cmd_backtest, "today": cmd_today, "mark": cmd_mark, "verify": cmd_verify}[args.cmd](args)


if __name__ == "__main__":
    main()
