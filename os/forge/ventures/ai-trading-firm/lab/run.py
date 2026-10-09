"""Strategy-book lab CLI.

  python run.py backtest      v1 backtest (7 trials, N = 7) -> results/RESULTS.md, summary.json,
                              equity_monthly.csv. This is the v1 record; v2 never writes these.
  python run.py backtest-v2   v2 backtest (10 trials, N = 10) -> results/RESULTS-v2.md,
                              summary-v2.json, equity_monthly-v2.csv
  python run.py today         current target weights -> paper/signals-<date>.json + ledger
                              (all 10 strategies once PREREGISTRATION-v2.md exists)
  python run.py mark          mark the paper book to the latest closes -> ledger
  python run.py verify        check the ledger hash chain (non-zero exit if broken)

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

PREREG_V2_NAME = "PREREGISTRATION-v2.md"

BASE_COST = 5.0
COST_GRID = [0.0, 5.0, 10.0, 25.0]
N_TRIALS = 7
N_TRIALS_V2 = 10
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
    # v2 (PREREGISTRATION-v2.md)
    "S1-U": ("2012-05-01", "Moskowitz, Ooi & Pedersen, J. Financial Economics 104(2), May 2012 (S1-LF's signal "
                           "and sizing; only the gross cap differs)"),
    "BOOK-EW": ("2022-06-01", "1/N: DeMiguel, Garlappi & Uppal, Rev. Financial Studies 22(5), 2009. As for BOOK, "
                              "the blend is post-publication only once its last component (S4, Jun 2022) is"),
    "S6": ("2019-10-01", "Cieslak, Morse & Vissing-Jorgensen, 'Stock Returns over the FOMC Cycle', J. Finance "
                         "74(5), Oct 2019; post-publication start fixed at 2019-10-01 by PREREGISTRATION-v2.md"),
}
S2_SPLITS = [("1994-2011", None, "2012-01-01"), ("2012-2015", "2012-01-01", "2016-01-01"),
             ("2016+", "2016-01-01", None)]
S6_SPLITS = [("1994-2013", None, "2014-01-01"), ("2014 to 2019-09", "2014-01-01", "2019-10-01"),
             ("2019-10+", "2019-10-01", None)]

VINTAGE_CAVEAT = {
    "S4": "Caveat: backtested on today's revised DNSI vintage (re-estimated history, source archive changed "
          "LexisNexis -> Factiva in 2021); the 5-session lag cannot fix that.",
    "S5": "Caveat: backtested on today's USEPUINDXD vintage; EPU daily counts can be revised and the lag "
          "cannot fix that.",
    "BOOK": "Caveat: contains S4 and S5, so it inherits their revised-vintage sentiment data.",
    "BOOK-EW": "Caveat: contains S4 and S5, so it inherits their revised-vintage sentiment data.",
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

# v2 rules that PREREGISTRATION-v2.md leaves open, resolved toward no leakage / higher cost / the v1
# convention. Written before any v2 backtest ran; printed in RESULTS-v2.md and the README.
INTERPRETATIONS_V2 = [
    "Data vintage: the v2 backtest runs --offline on the same cache bytes as v1 (data through 2026-10-08), so a "
    "v1 trial's re-score differs from its v1 record ONLY through N and the cross-trial variance. Refreshing "
    "would also have destroyed the bytes v1 reproduces from. The v1 trials' full-sample statistics are "
    "checked equal to results/summary.json.",
    "S1-U = s1() with cap = 1.0 in both places S1-LF uses 2.0: the month-end target is scaled down "
    "proportionally (engine.cap_gross) and the engine cuts a drifted book back to 1.0x at every close, costed. "
    "Signal, 0.40/sigma/N sizing, N counting and month-end timing are S1-LF's code path, not a copy.",
    "BOOK-EW sleeves S1-U, S3, S4, S5 at a fixed 0.25. Instrument target = sum of 0.25 x each sleeve's CURRENT "
    "target (not its drifted holding), the same re-true mechanics as v1 BOOK. It trades on its first live row, "
    "at every month-end and on any row where a sleeve trades; it drifts otherwise. 'Live once all four sleeves "
    "are live' = the first row where every sleeve has a target (2002-08-02, S4's first week-end); there is no "
    "252-day vol warm-up because nothing is estimated. Cap 1.0 at every close (it cannot bind: every sleeve "
    "is long-only and <= 1.0 gross).",
    "BOOK-EW post-publication start = 2022-06-01, the issue date of its last component (S4), mirroring v1 "
    "BOOK. The 1/N paper (2009) is older than the sleeves it blends.",
    "S6 cycle day: the weight at close i is for the NEXT session. Day -1 and day 0 are tested first, against the "
    "next scheduled meeting via the NYSE rules for the next one and two sessions. Otherwise d = the number of "
    "SPY sessions after the latest scheduled meeting on or before close i, through the next session (the "
    "meeting's own session is day 0). Past sessions come from the SPY calendar, future ones from the NYSE "
    "rules, never from the next row of data. Week bounds are inclusive: long on d in -1..3, 9..13, 19..23, "
    "29..33; every other d, including all d > 33 and days -6..-2 that fall outside 29..33 of the previous "
    "cycle, is cash.",
    "S6 calendar: fomc_meetings.json with scheduled: true and date >= 1994-02-04, the same filter as S2. "
    "Unscheduled meetings (e.g. 2019-10-04) never anchor a cycle. Before the first 1994 meeting there is no "
    "anchor, so S6 is in cash except days -1 and 0 of 1994-02-04. Live from the first 1994 session, as S2.",
    "S6 lag+1: unchanged, as for S2. Its only input is a calendar published in advance, so a data lag does "
    "not apply. The execution delay of the paper fill rule is a different thing and is listed under "
    "'What this does NOT model'.",
    "S6 subperiods: return dates before 2014-01-01 / 2014-01-01 to 2019-09-30 / from 2019-10-01. The last "
    "one is S6's post-publication window.",
    "DSR at N = 10: cross-trial variance = sample variance (n-1) of the 10 trials' full-sample daily Sharpe "
    "ratios at the 5 bps base case, the v1 method with N and the trial set widened. Each trial keeps its own "
    "sample start. The v1 verdicts at N = 7 are read from results/summary.json as written, never recomputed.",
    "Not-gate comparisons use the strategy's post-publication window and the same session set: SPY and 60/40 "
    "Sharpe over DTB3, and 'excess return over 60/40' = strategy post-publication CAGR minus 60/40 "
    "post-publication CAGR (geometric, annualized, percentage points per year).",
    "Paper book: in_paper_book = (N = 10 verdict == GO-PAPER). A strategy whose latest ledger signal line "
    "disagrees with that gets ONE book_change record (old verdict + N = 7 DSR, new verdict + N = 10 DSR). It "
    "takes effect from that strategy's next signal line; past lines are never edited. Exits are what the "
    "pre-registration names; an entry would be recorded the same way.",
    "Ledger: one 'prereg' record carrying PREREGISTRATION-v2.md's sha256 is appended after the genesis "
    "line and before any line that references the v2 hash. v2-era signal lines carry prereg_sha256 (v1, "
    "unchanged meaning) and prereg_v2_sha256. verify fails (1) on a line that references a pre-registration "
    "hash before its genesis/prereg record and on a second prereg record for one file, and returns 2 when "
    "PREREGISTRATION-v2.md is missing or no longer matches its record.",
    "today: v2 mode switches on when PREREGISTRATION-v2.md sits next to PREREGISTRATION.md. It needs "
    "results/summary-v2.json computed under the same v2 hash, and it refuses to append to a ledger that verify "
    "does not pass. An existing signals-<date>.json is never rewritten; if it lacks strategies, the full "
    "10-strategy snapshot for that date goes to signals-<date>-v2.json.",
    "trials.jsonl: the three v2 trials are logged as kind 'primary'. The seven v1 trials re-scored at N = 10 "
    "are logged as kind 'rescore' so a later count of primary trials stays at 10, not 17.",
    "equity_monthly-v2.csv = v1's columns (same rows, same values: same data) with S1-U, BOOK-EW, S6 "
    "appended. The v1 files are not touched.",
]

NOT_MODELED_V2 = [
    "Paper execution delay for the calendar strategies. The v1 fill rule (first NYSE close after the record is "
    "written) puts every forward record one session behind the backtest. For S1-S5 the lag+1 column "
    "approximates that. For S2 and S6 it does not, because a calendar has no data lag: their forward record "
    "measures the rule shifted by one session (S6 would hold days 0..4, 10..14, 20..24, 30..34; S2 would hold "
    "the day after the announcement). Fixing that is a rule change, not done here.",
    "S6 counts past trading days on the actual SPY calendar. An unannounced closure (9/11, Sandy) removes "
    "sessions from the count, which is what someone counting trading days at the time would have seen.",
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


def prereg_v2_path():
    """PREREGISTRATION-v2.md next to whatever PREREGISTRATION.md this run uses (tests repoint PREREG)."""
    return os.path.join(os.path.dirname(os.path.abspath(PREREG)), PREREG_V2_NAME)


def windows_for(name):
    post = PUB[name][0]
    if name == "S2":
        return [(lbl, a, b) for lbl, a, b in S2_SPLITS]
    if name == "S6":
        return [(lbl, a, b) for lbl, a, b in S6_SPLITS]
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


def run_all(data, names):
    """Every run a scoring pass needs: cost grid, benchmarks, lag +1, long sample."""
    by_cost = {}
    for c in COST_GRID:                                        # base case + cost grid
        by_cost[c] = run_set(data, 0, c, names)
    BWs, BRs = S.benchmarks(data, BASE_COST)
    LWs, LRs = run_set(data, 1, BASE_COST, names)              # lag +1
    XWs, XRs = run_set(data, 0, BASE_COST, ["S3-long", "S4-long"])  # synthetic 10y before IEF
    return by_cost, (BWs, BRs), (LWs, LRs), (XWs, XRs)


def score(data, names, n_trials, by_cost, bench, lagged, longs):
    """Per-trial statistics, DSR deflated across `names` (N = n_trials), verdicts, robustness.

    The v1 body of cmd_backtest, moved here unchanged so v1 (N = 7) and v2 (N = 10) share it.
    """
    if n_trials != len(names):
        raise ValueError("N = %d but %d trials were scored" % (n_trials, len(names)))
    Ws, Rs = by_cost[BASE_COST]
    BWs, BRs = bench
    LWs, LRs = lagged
    XWs, XRs = longs

    def summ(res, a=None, b=None):
        return M.summarize(data, res, d_(a), d_(b))

    out = {"strategies": {}, "benchmarks": {}, "robustness": {}}
    full = {k: summ(Rs[k]) for k in names}

    # --- deflation across the primary trials
    srs = [full[k]["sr_daily"] for k in names]
    m_ = sum(srs) / len(srs)
    var_tr = sum((x - m_) ** 2 for x in srs) / (len(srs) - 1)
    sr0 = M.expected_max_sr(var_tr, n_trials)
    for k in names:
        full[k]["dsr"] = M.deflated_sharpe(full[k]["_inf"], sr0)
    out["deflation"] = {"n_trials": n_trials, "trials": names,
                        "sr_daily_by_trial": dict(zip(names, srs)),
                        "cross_trial_variance_daily": var_tr,
                        "sr0_daily": sr0, "sr0_annualized": sr0 * M.SQRT252,
                        "method": "Bailey & Lopez de Prado (2014); sample variance of the %d daily Sharpes"
                                  % len(names)}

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
    return out


def cmd_backtest(args):
    t0 = time.time()
    data = D.load(offline=args.offline, refresh=args.refresh)
    t_load = time.time() - t0
    engine.add_synthetic_bond(data)
    names = S.PRIMARY
    by_cost, bench, lagged, longs = run_all(data, names)
    out = score(data, names, N_TRIALS, by_cost, bench, lagged, longs)
    Rs = by_cost[BASE_COST][1]
    BRs = bench[1]
    LRs = lagged[1]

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


def write_equity_csv(data, results, fname="equity_monthly.csv"):
    cols = list(results)
    starts = {k: results[k].start for k in cols}
    rows = set(i for i in range(data.n) if data.month_end[i])
    rows |= {s for s in starts.values() if s is not None}
    rows.add(data.n - 1)
    with open(os.path.join(RESULTS, fname), "w", encoding="utf-8", newline="") as f:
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


# --------------------------------------------------------------------------------------
# backtest v2 (PREREGISTRATION-v2.md): 10 trials, N = 10
# --------------------------------------------------------------------------------------

def _load_summary(fname):
    p = os.path.join(RESULTS, fname)
    if not os.path.exists(p):
        return None
    with open(p, "r", encoding="utf-8") as f:
        return json.load(f)


def _v1_record():
    """The v1 verdicts at N = 7 exactly as written in results/summary.json (never recomputed)."""
    s = _load_summary("summary.json")
    if not s:
        return {}
    n = s.get("deflation", {}).get("n_trials")
    return {k: {"label": v["verdict"]["label"], "dsr": v["full"].get("dsr"), "n_trials": n,
                "post_sharpe_5bps": v["verdict"]["inputs"].get("post_sharpe_5bps")}
            for k, v in s.get("strategies", {}).items()}


def cmd_backtest_v2(args):
    t0 = time.time()
    pv2 = prereg_v2_path()
    if not os.path.exists(pv2):
        print("%s not found next to %s; v2 is not registered" % (PREREG_V2_NAME, PREREG))
        sys.exit(1)
    data = D.load(offline=args.offline, refresh=args.refresh)
    t_load = time.time() - t0
    engine.add_synthetic_bond(data)
    names = S.ALL_V2
    by_cost, bench, lagged, longs = run_all(data, names)
    out = score(data, names, N_TRIALS_V2, by_cost, bench, lagged, longs)
    Ws, Rs = by_cost[BASE_COST]
    BRs = bench[1]
    v1 = _v1_record()
    v1_dfl = (_load_summary("summary.json") or {}).get("deflation")
    out["v1_deflation"] = ({k: v1_dfl.get(k) for k in ("n_trials", "cross_trial_variance_daily", "sr0_daily",
                                                       "sr0_annualized")} if v1_dfl else None)

    def summ(res, a=None, b=None):
        return M.summarize(data, res, d_(a), d_(b))

    for k in names:
        v = out["strategies"][k]
        post_a = PUB[k][0]
        sp, spy, sf = summ(Rs[k], post_a), summ(BRs["SPY"], post_a), summ(BRs["60/40"], post_a)
        same = (sp["first_return_date"], sp["last_return_date"], sp["n_days"]) == \
               (sf["first_return_date"], sf["last_return_date"], sf["n_days"]) == \
               (spy["first_return_date"], spy["last_return_date"], spy["n_days"])
        v["not_gates_post_publication"] = {
            "from": sp["first_return_date"], "to": sp["last_return_date"], "n_days": sp["n_days"],
            "same_session_set_as_benchmarks": same,
            "sharpe": sp["sharpe"], "cagr": sp["cagr"],
            "spy_sharpe": spy["sharpe"], "spy_cagr": spy["cagr"],
            "sixty_forty_sharpe": sf["sharpe"], "sixty_forty_cagr": sf["cagr"],
            "excess_cagr_over_60_40": sp["cagr"] - sf["cagr"],
            "avg_gross_held": sp["avg_gross_held"], "max_gross_held": sp["max_gross_held"]}
        rec = v1.get(k) if k in S.PRIMARY else None
        v["cap"] = Ws[k].cap
        v["trial_status"] = "v1 trial re-scored at N = 10" if k in S.PRIMARY else "new in v2"
        v["v1_record"] = rec
        v["verdict"]["changed_from_v1"] = bool(rec) and rec["label"] != v["verdict"]["label"]

    go = [k for k in names if out["strategies"][k]["verdict"]["label"] == "GO-PAPER"]
    v1_go = [k for k, r in v1.items() if r["label"] == "GO-PAPER"]
    out["paper_book"] = {"go_paper_at_n10": go, "v1_go_paper_at_n7": v1_go,
                         "leaves_book": [k for k in v1_go if k not in go],
                         "enters_book_from_v1": [k for k in S.PRIMARY if k in go and k not in v1_go],
                         "new_v2_in_book": [k for k in S.V2_NEW if k in go]}

    # Regression guard: the v1 trials' own statistics must equal the v1 record (same data, same code
    # path). Only N, the cross-trial variance and therefore DSR may differ.
    s1rec = _load_summary("summary.json") or {}
    drift = []
    for k in S.PRIMARY:
        old = (s1rec.get("strategies", {}).get(k) or {}).get("full") or {}
        new = out["strategies"][k]["full"]
        for fld in ("sharpe", "cagr", "max_dd", "n_days", "sr_daily"):
            if fld in old and (old[fld] is None or new[fld] is None or abs(old[fld] - new[fld]) > 1e-12):
                drift.append("%s.%s %r -> %r" % (k, fld, old[fld], new[fld]))
    out["regression_vs_v1_record"] = {"checked": bool(s1rec), "mismatches": drift}

    meta = {
        "generated_at_utc": paper.utc_now_iso(),
        "prereg_sha256": paper.sha256_file(PREREG),
        "prereg_v2_sha256": paper.sha256_file(pv2),
        "n_trials": N_TRIALS_V2,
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
        "interpretations_v2": INTERPRETATIONS_V2,
        "not_modeled": NOT_MODELED,
        "not_modeled_v2": NOT_MODELED_V2,
    }
    out = {"meta": meta, **out}
    os.makedirs(RESULTS, exist_ok=True)
    cols = {**{k: Rs[k] for k in S.PRIMARY}, **{k: BRs[k] for k in ("SPY", "60/40", "IEF")},
            **{k: Rs[k] for k in S.V2_NEW}}
    write_equity_csv(data, cols, "equity_monthly-v2.csv")
    run_id = uuid.uuid4().hex[:12]
    append_trials_v2(run_id, meta, out)
    meta["runtime_seconds"]["total"] = round(time.time() - t0, 2)
    meta["run_id"] = run_id
    with open(os.path.join(RESULTS, "summary-v2.json"), "w", encoding="utf-8") as f:
        json.dump(clean(out), f, indent=1, sort_keys=False)
    md = render_md_v2(out)
    with open(os.path.join(RESULTS, "RESULTS-v2.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(md)
    print(md.split("\n## Subperiods")[0])
    if drift:
        print("WARNING: v1 trial statistics differ from results/summary.json: %s" % "; ".join(drift[:5]))
    print("wrote results/summary-v2.json, results/RESULTS-v2.md, results/equity_monthly-v2.csv, "
          "results/trials.jsonl (run %s)" % run_id)
    print("runtime %.1fs (load %.1fs)" % (time.time() - t0, t_load))


def append_trials_v2(run_id, meta, out):
    path = os.path.join(RESULTS, "trials.jsonl")
    base = {"run_id": run_id, "ts_utc": meta["generated_at_utc"], "prereg_file": PREREG_V2_NAME,
            "prereg_sha256": meta["prereg_v2_sha256"], "base_prereg_sha256": meta["prereg_sha256"],
            "code_sha256": meta["code_sha256"], "data_last_session": meta["data_last_session"],
            "n_trials": meta["n_trials"], "preregistered": True}
    lines = []
    for k, v in out["strategies"].items():
        rec = v.get("v1_record") or {}
        lines.append({**base, "kind": "primary" if k in S.V2_NEW else "rescore", "trial": k,
                      "variant": "base (5 bps, pre-registered lags)",
                      "full_sharpe": v["full"]["sharpe"], "post_sharpe": v["post_publication"].get("sharpe"),
                      "dsr": v["full"]["dsr"], "verdict": v["verdict"]["label"],
                      "v1_verdict": rec.get("label"), "v1_dsr": rec.get("dsr")})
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


def _pp(x):
    return "n/a" if x is None else "%+.1f pp/yr" % (100.0 * x)


def _failed_gates(g):
    names = {"full_sample_dsr_gt_0.95": "full-sample DSR > 0.95", "post_publication_sharpe_gt_0.30":
             "post-publication Sharpe > 0.30", "positive_at_10bps_full_and_post": "positive at 10 bps"}
    return [names[k] for k, ok in g.items() if not ok]


def render_md_v2(out):
    """RESULTS-v2.md: verdicts at N = 10 first, changes from v1 next, then the tables.

    The tables are v1's render_md() output for the 10-trial `out`, spliced by section, so the v1
    table code is shared rather than copied.
    """
    meta = out["meta"]
    base = render_md(out).split("\n## ")
    sec = {s.split("\n", 1)[0]: s.rstrip("\n") for s in base[1:]}
    L = ["# Results: strategy book v2 (cumulative N = 10)", "", "## Verdicts at N = 10", ""]
    for k, v in out["strategies"].items():
        vi, g, ng = v["verdict"]["inputs"], v["verdict"]["gates"], v["not_gates_post_publication"]
        rec = v.get("v1_record")
        if rec:
            hist = " (v1 at N = 7: %s, DSR %s; %s)" % (rec["label"], num(rec["dsr"], 3),
                                                       "CHANGED" if v["verdict"]["changed_from_v1"] else "unchanged")
        elif k in S.PRIMARY:
            hist = " (v1 record not found)"
        else:
            hist = " (new in v2)"
        L.append("- **%s: %s**%s. post-publication Sharpe %s (gate > 0.30: %s); full-sample DSR %s at N = 10 "
                 "(gate > 0.95: %s); Sharpe at 10 bps full %s / post %s (gate > 0: %s). Post window starts %s. "
                 "Not gates, same window: SPY Sharpe %s, 60/40 Sharpe %s, excess CAGR over 60/40 %s."
                 % (k, v["verdict"]["label"], hist, num(vi["post_sharpe_5bps"]),
                    "pass" if g["post_publication_sharpe_gt_0.30"] else "FAIL",
                    num(vi["full_dsr"], 3), "pass" if g["full_sample_dsr_gt_0.95"] else "FAIL",
                    num(vi["full_sharpe_10bps"]), num(vi["post_sharpe_10bps"]),
                    "pass" if g["positive_at_10bps_full_and_post"] else "FAIL", v["publication"]["post_start"],
                    num(ng["spy_sharpe"]), num(ng["sixty_forty_sharpe"]), _pp(ng["excess_cagr_over_60_40"]))
                 + ((" " + VINTAGE_CAVEAT[k]) if k in VINTAGE_CAVEAT else ""))
    L.append("")
    L.append("## Changed from v1 (N = 7 -> N = 10)")
    L.append("")
    changed = [k for k, v in out["strategies"].items() if v["verdict"]["changed_from_v1"]]
    for k in changed:
        v = out["strategies"][k]
        rec = v["v1_record"]
        was_in, now_in = rec["label"] == "GO-PAPER", v["verdict"]["label"] == "GO-PAPER"
        book = ("Leaves the paper book: `run.py today` appends a `book_change` record to paper/ledger.jsonl; "
                "its earlier lines are not edited." if was_in and not now_in else
                "Enters the paper book: `run.py today` appends a `book_change` record." if now_in and not was_in
                else "Paper-book membership unchanged.")
        fails = _failed_gates(v["verdict"]["gates"])
        L.append("- **%s: %s -> %s.** DSR %s at N = 7 -> %s at N = 10.%s %s"
                 % (k, rec["label"], v["verdict"]["label"], num(rec["dsr"], 3), num(v["full"]["dsr"], 3),
                   (" Fails: %s." % ", ".join(fails)) if fails else "", book))
    if not changed:
        L.append("- None. Every v1 verdict holds at N = 10.")
    pb = out["paper_book"]
    L.append("")
    L.append("Paper book at N = 10 (GO-PAPER): %s. v1 paper book at N = 7: %s."
             % (", ".join(pb["go_paper_at_n10"]) or "empty", ", ".join(pb["v1_go_paper_at_n7"]) or "empty"))
    L.append("")
    L.append("Generated %s from data through **%s**. Pre-registration sha256: v1 `%s`, v2 `%s`. Code sha256 `%s`."
             % (meta["generated_at_utc"], meta["data_last_session"], meta["prereg_sha256"][:16],
                meta["prereg_v2_sha256"][:16], meta["code_sha256"][:16]))
    L.append("Base case: 5 bps one-way, pre-registered lags. Verdicts are computed by `run.py backtest-v2` with "
             "the v1 rubric at N = 10; none is set by hand. results/RESULTS.md, summary.json and "
             "equity_monthly.csv are the v1 record (N = 7) and are not rewritten.")
    rg = out.get("regression_vs_v1_record") or {}
    L.append("Regression check against the v1 record: %s."
             % ("not run (results/summary.json missing)" if not rg.get("checked") else
                "the seven v1 trials' full-sample Sharpe, CAGR, max drawdown, day count and daily Sharpe equal "
                "results/summary.json exactly; only DSR moved" if not rg.get("mismatches") else
                "MISMATCH: " + "; ".join(rg["mismatches"][:10])))
    parts = ["\n".join(L).rstrip("\n"), "## " + sec["Main table (full sample, 5 bps)"]]

    dfl = out["deflation"]
    D_ = ["## Deflation inputs (N = 10)", "",
          "Annualized full-sample Sharpe of each trial entering the cross-trial variance: %s. Cross-trial "
          "variance of daily Sharpe %.3e; SR0 = %.4f daily (%.2f annualized). At N = 7 v1 used variance %s and "
          "SR0 %s annualized."
          % (", ".join("%s %.2f" % (k, x * M.SQRT252) for k, x in dfl["sr_daily_by_trial"].items()),
             dfl["cross_trial_variance_daily"], dfl["sr0_daily"], dfl["sr0_annualized"],
             "%.3e" % out["v1_deflation"]["cross_trial_variance_daily"] if out.get("v1_deflation") else "n/a",
             num(out["v1_deflation"]["sr0_annualized"]) if out.get("v1_deflation") else "n/a")]
    parts.append("\n".join(D_))

    B = ["## Post-publication against buy-and-hold (reported, not gates)", "",
         "Same window and session set as each strategy's post-publication window. Excess = strategy CAGR minus "
         "60/40 CAGR.", "",
         "| id | from | to | days | Sharpe | SPY Sharpe | 60/40 Sharpe | CAGR | SPY CAGR | 60/40 CAGR | "
         "excess CAGR vs 60/40 |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for k, v in out["strategies"].items():
        ng = v["not_gates_post_publication"]
        B.append("| %s | %s | %s | %d | %s | %s | %s | %s | %s | %s | %s |%s" % (
            k, ng["from"], ng["to"], ng["n_days"], num(ng["sharpe"]), num(ng["spy_sharpe"]),
            num(ng["sixty_forty_sharpe"]), pct(ng["cagr"]), pct(ng["spy_cagr"]), pct(ng["sixty_forty_cagr"]),
            _pp(ng["excess_cagr_over_60_40"]),
            "" if ng["same_session_set_as_benchmarks"] else " (session sets differ)"))
    parts.append("\n".join(B))

    G = ["## Gross exposure (the two v1 flaws v2 answers)", "",
         "| id | cap | avg gross full | max gross full | avg gross post-pub | post window from | cut-backs at cap |",
         "|---|---|---|---|---|---|---|"]
    for k in ("S1-LF", "S1-U", "BOOK", "BOOK-EW"):
        v = out["strategies"].get(k)
        if not v:
            continue
        ng = v["not_gates_post_publication"]
        G.append("| %s | %s | %s | %s | %s | %s | %d |" % (
            k, num(v["cap"], 1), num(v["full"]["avg_gross_held"]), num(v["full"]["max_gross_held"]),
            num(ng["avg_gross_held"]), ng["from"], v["engine"]["forced_delever_closes"]))
    parts.append("\n".join(G))

    parts.append("## " + sec["Subperiods (pre vs post publication, 5 bps)"]
                 .replace("Subperiods (pre vs post publication, 5 bps)",
                          "Subperiods (pre vs post publication; S2 and S6 on their own splits, 5 bps)", 1))
    parts.append("## " + sec["Robustness (stress tests, not selection trials)"])
    parts.append("## " + sec["What this does NOT model"] + "\n" + "\n".join("- " + x for x in NOT_MODELED_V2))
    parts.append("## " + sec["Interpretations of ambiguous rules"]
                 .replace("Interpretations of ambiguous rules", "Interpretations of ambiguous rules (v1, carried over)", 1))
    parts.append("\n".join(["## Interpretations (v2)", ""] + ["- " + x for x in INTERPRETATIONS_V2]))
    parts.append("## " + sec["Data actually used"])
    return "\n\n".join(parts) + "\n"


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


def _v2_context():
    """None when v2 is not registered (no PREREGISTRATION-v2.md next to PREREGISTRATION.md).

    Otherwise the N = 10 verdicts from results/summary-v2.json, which must have been computed under the
    PREREGISTRATION-v2.md that exists now. Exits non-zero when that is not the case: the paper book at
    N = 10 is undefined without those verdicts.
    """
    pv2 = prereg_v2_path()
    if not os.path.exists(pv2):
        return None
    h2 = paper.sha256_file(pv2)
    s = _load_summary("summary-v2.json")
    if not s:
        print("%s is registered but results/summary-v2.json is missing: run `python run.py backtest-v2` "
              "first. Nothing written." % PREREG_V2_NAME)
        sys.exit(1)
    if s.get("meta", {}).get("prereg_v2_sha256") != h2:
        print("results/summary-v2.json was computed under %s sha256 %s, but the file now hashes to %s. "
              "Nothing written." % (PREREG_V2_NAME, s.get("meta", {}).get("prereg_v2_sha256"), h2))
        sys.exit(2)
    st = s.get("strategies", {})
    return {"path": pv2, "sha256": h2,
            "verdicts": {k: v["verdict"]["label"] for k, v in st.items()},
            "dsr": {k: v["full"].get("dsr") for k, v in st.items()},
            "gates": {k: v["verdict"].get("gates") for k, v in st.items()}}


def _book_changes(v2, names, signal_date):
    """Append one book_change record per strategy whose latest ledger signal line disagrees with its
    N = 10 paper-book membership. Idempotent: skipped when a book_change already follows that line."""
    recs = paper.read_records(LEDGER)
    last_sig, last_bc = {}, {}
    for n_, r in enumerate(recs):
        if r.get("type") == "signal":
            last_sig[r["strategy"]] = n_
        elif r.get("type") == "book_change":
            last_bc[r.get("strategy")] = n_
    v1 = _v1_record()
    out = []
    for k in names:
        if k not in last_sig:
            continue                      # never signalled: its first line carries its membership
        old = recs[last_sig[k]]
        new_in = v2["verdicts"].get(k) == "GO-PAPER"
        if bool(old.get("in_paper_book")) == new_in or last_bc.get(k, -1) > last_sig[k]:
            continue
        r1 = v1.get(k) or {}
        rec = {"type": "book_change", "strategy": k, "action": "enter" if new_in else "exit",
               "written_at_utc": paper.utc_now_iso(),
               "old": {"in_paper_book": bool(old.get("in_paper_book")), "verdict": old.get("backtest_verdict"),
                       "dsr": r1.get("dsr"), "n_trials": r1.get("n_trials"), "source": "results/summary.json",
                       "last_signal_date": old.get("signal_date")},
               "new": {"in_paper_book": new_in, "verdict": v2["verdicts"].get(k), "dsr": v2["dsr"].get(k),
                       "n_trials": N_TRIALS_V2, "source": "results/summary-v2.json",
                       "failed_gates": _failed_gates(v2["gates"].get(k) or {})},
               "effective": "from this strategy's next signal record after this line; earlier lines are "
                            "not edited",
               "decided_at_signal_date": signal_date,
               "reason": "PREREGISTRATION-v2.md: the DSR uses N = 10 for every strategy, v1 included",
               "prereg_v2_sha256": v2["sha256"]}
        out.append(paper.append(LEDGER, rec))
    return out


def cmd_today(args):
    v2 = _v2_context()
    names = S.ALL_V2 if v2 else S.PRIMARY
    data = D.load(offline=args.offline, refresh=args.refresh)
    Ws, Rs = S.build(data, lag=0, cost_bps=BASE_COST, which=names)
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
    verdicts = v2["verdicts"] if v2 else _verdicts()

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
    if v2:
        sig["prereg_v2_sha256"] = v2["sha256"]
        sig["verdict_basis"] = "N = %d, results/summary-v2.json" % N_TRIALS_V2
        print("v2 registered (%s sha256 %s): %d strategies, paper book follows the N = %d verdicts.\n"
              % (PREREG_V2_NAME, v2["sha256"][:16], len(names), N_TRIALS_V2))
    for k in names:
        W, R = Ws[k], Rs[k]
        last_reb = max((j for j in range(W.start, i + 1) if W.rebal[j]), default=None)
        entry = {"target": _round_w(W.w[i] or {}), "rebalance_on_signal_date": bool(W.rebal[i]),
                 "last_rebalance": data.dates[last_reb].isoformat() if last_reb is not None else None,
                 "held_backtest_after_close": _round_w(R.held_last), "gross_cap": W.cap,
                 "backtest_verdict": verdicts.get(k), "in_paper_book": verdicts.get(k) == "GO-PAPER",
                 "inputs_asof": clean(W.asof(i))}
        if v2:
            entry["backtest_dsr"] = v2["dsr"].get(k)
        sig["strategies"][k] = entry
        tw = ", ".join("%s %+.3f" % (s, v) for s, v in entry["target"].items()) or "100% cash"
        print("%-7s target: %s" % (k, tw))
        print("        rebalance today: %s | last rebalance %s | verdict %s | in paper book: %s"
              % ("yes" if entry["rebalance_on_signal_date"] else "no", entry["last_rebalance"],
                 entry["backtest_verdict"] or "no backtest yet", "yes" if entry["in_paper_book"] else "no"))
        print("        as of: %s" % json.dumps(entry["inputs_asof"], sort_keys=True))

    os.makedirs(PAPER, exist_ok=True)
    sig_path = os.path.join(PAPER, "signals-%s.json" % T.isoformat())
    if os.path.exists(sig_path):
        with open(sig_path, "r", encoding="utf-8") as f:
            have_sig = json.load(f).get("strategies", {})
        missing = [k for k in names if k not in have_sig]
        alt = os.path.join(PAPER, "signals-%s-v2.json" % T.isoformat())
        print("\n%s already exists for this signal date; left unchanged." % os.path.relpath(sig_path, LAB))
        if missing and not os.path.exists(alt):
            with open(alt, "w", encoding="utf-8", newline="\n") as f:
                json.dump(clean(sig), f, indent=1, sort_keys=True)
            print("it lacks %s; wrote the full %d-strategy snapshot to %s"
                  % (", ".join(missing), len(names), os.path.relpath(alt, LAB)))
    else:
        with open(sig_path, "w", encoding="utf-8", newline="\n") as f:
            json.dump(clean(sig), f, indent=1, sort_keys=True)
        print("\nwrote %s" % os.path.relpath(sig_path, LAB))

    g = paper.ensure_genesis(LEDGER, PREREG)
    if g:
        print("ledger genesis written (prereg sha256 %s)" % g["prereg_sha256"][:16])
    code, msgs = paper.verify(LEDGER, PREREG)
    if code != 0:
        print("\n".join(msgs))
        print("refusing to append to a ledger that does not verify")
        sys.exit(code)
    if v2:
        p = paper.ensure_prereg(LEDGER, v2["path"], extra={
            "adds_to_prereg_sha256": paper.sha256_file(PREREG), "cumulative_n_trials": N_TRIALS_V2,
            "new_trials": S.V2_NEW,
            "note": "Strategy book v2 joins the chain. Appended before any v2 signal line; nothing earlier "
                    "changes. From here on the paper book follows the N = 10 verdicts."})
        if p:
            print("ledger prereg record written (%s sha256 %s)" % (PREREG_V2_NAME, p["prereg_sha256"][:16]))
        for bc in _book_changes(v2, names, T.isoformat()):
            print("ledger book_change: %s %s (%s, DSR %s at N = %s -> %s, DSR %s at N = %d)"
                  % (bc["strategy"], bc["action"], bc["old"]["verdict"], num(bc["old"]["dsr"], 4),
                     bc["old"]["n_trials"], bc["new"]["verdict"], num(bc["new"]["dsr"], 4), N_TRIALS_V2))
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
        rec = {
            "type": "signal", "strategy": k, "signal_date": T.isoformat(),
            "written_at_utc": paper.utc_now_iso(), "fill_rule": sig["fill_rule"],
            "expected_fill_date": fill.isoformat(), "target": e["target"], "rebalance": rebalance,
            "gross_cap": e["gross_cap"], "backtest_verdict": e["backtest_verdict"],
            "in_paper_book": e["in_paper_book"], "prereg_sha256": sig["prereg_sha256"],
            "code_sha256": sig["code_sha256"]}
        if v2:
            rec.update({"prereg_v2_sha256": v2["sha256"], "verdict_n_trials": N_TRIALS_V2,
                        "backtest_dsr": e.get("backtest_dsr")})
        paper.append(LEDGER, rec)
        added += 1
    print("ledger: %d signal record(s) appended, %d already present for %s" % (added, len(names) - added, T))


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
    ap.add_argument("cmd", choices=["backtest", "backtest-v2", "today", "mark", "verify"])
    ap.add_argument("--offline", action="store_true", help="use lab/.cache only, never the network")
    ap.add_argument("--refresh", action="store_true", help="re-download even if the cache is fresh")
    args = ap.parse_args(argv)
    {"backtest": cmd_backtest, "backtest-v2": cmd_backtest_v2, "today": cmd_today, "mark": cmd_mark,
     "verify": cmd_verify}[args.cmd](args)


if __name__ == "__main__":
    main()
