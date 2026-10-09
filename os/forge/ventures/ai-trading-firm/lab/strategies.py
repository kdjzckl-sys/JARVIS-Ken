"""Strategies S1-LS, S1-LF, S2, S3, S4, S5, BOOK (v1) and S1-U, BOOK-EW, S6 (v2) + benchmarks,
exactly as pre-registered in PREREGISTRATION.md and PREREGISTRATION-v2.md.

Each strategy returns a Weights object:
  w[i]      target weights {instrument: weight} decided at the close of row i, or None
            before the strategy is live. Weight w[i] earns the return of row i+1.
  rebal[i]  True if the book trades to w[i] at close i. Otherwise holdings drift.
  start     first live row.

Every signal uses only data available at close i after its publication lag.
`lag` adds extra business days of lag to EVERY signal input (lag-sensitivity run):
FRED / EPU / DNSI shift their availability by `lag` sessions; price-derived inputs
(momentum, EWMA vol, sleeve vol) are read `lag` rows earlier. Nothing is tuned here.
"""
import bisect
import datetime as dt
import math
from collections import deque

import data as D
import engine

UNIVERSE = ["SPY", "EFA", "EEM", "IEF", "TLT", "GLD", "DBC", "UUP"]
PRIMARY = ["S1-LS", "S1-LF", "S2", "S3", "S4", "S5", "BOOK"]          # v1 trials (N = 7)
V2_NEW = ["S1-U", "BOOK-EW", "S6"]                                    # v2 trials
ALL_V2 = PRIMARY + V2_NEW                                             # cumulative N = 10
BOOK_SLEEVES = ["S1-LF", "S3", "S4", "S5"]
BOOK_EW_SLEEVES = ["S1-U", "S3", "S4", "S5"]
S1_TARGET_VOL = 0.40
S1_EWMA_COM = 60
GROSS_CAP = 2.0
S1U_CAP = 1.0
BOOK_CAP = 1.0


class Weights:
    def __init__(self, name, n, cap=GROSS_CAP):
        self.name = name
        self.cap = cap
        self.w = [None] * n
        self.rebal = [False] * n
        self.start = None
        self.notes = []
        self.asof = lambda i: {}

    def set(self, i, target, rebalance):
        if target is None:
            return
        if self.start is None:
            self.start = i
        self.w[i] = {k: v for k, v in target.items() if v != 0.0}
        self.rebal[i] = bool(rebalance)


def _fmt(a):
    return None if a is None else {"obs_date": a[0].isoformat(), "value": a[1]}


# --------------------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------------------

def ewma_vol(ret, com=S1_EWMA_COM):
    """Annualized EWMA vol of daily returns, centre of mass `com` (alpha = 1/(1+com)).

    Exponentially weighted mean and variance, updated recursively with returns through
    row i only (West's incremental form). None until the asset has a return.
    """
    a = 1.0 / (1.0 + com)
    out = [None] * len(ret)
    m = v = None
    for i, r in enumerate(ret):
        if r is None:
            out[i] = None if m is None else out[i - 1]
            continue
        if m is None:
            m, v = r, 0.0
        else:
            d = r - m
            m += a * d
            v = (1.0 - a) * (v + a * d * d)
        out[i] = math.sqrt(v * 252.0)
    return out


def native_rolling_mean(obs, window):
    """Mean of the last `window` native observations, dated at the last one."""
    out, q, s = [], deque(), 0.0
    for d, v in obs:
        q.append(v)
        s += v
        if len(q) > window:
            s -= q.popleft()
        if len(q) == window:
            out.append((d, s / window))
    return out


def native_calendar_mean(obs, days):
    """Mean over the trailing `days` calendar days (inclusive). Full windows only."""
    out, q, s = [], deque(), 0.0
    for d, v in obs:
        q.append((d, v))
        s += v
        while q[0][0] <= d - dt.timedelta(days=days):
            s -= q.popleft()[1]
        if len(q) == days:
            out.append((d, s / days))
    return out


def percentile_linear(xs, p):
    """Type-7 (linear interpolation) percentile, the numpy default."""
    x = sorted(xs)
    h = (len(x) - 1) * p
    lo = int(math.floor(h))
    hi = min(lo + 1, len(x) - 1)
    return x[lo] + (h - lo) * (x[hi] - x[lo])


def sample_stdev(xs):
    n = len(xs)
    m = sum(xs) / n
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1))


def cash_growth(data):
    cg = [1.0] * data.n
    for i in range(1, data.n):
        cg[i] = cg[i - 1] * (1.0 + data.cash[i - 1])
    return cg


def _bond_ok(data, bond, i):
    if bond == "IEF_LONG":
        engine.add_synthetic_bond(data)
    return data.px[bond][i] is not None


# --------------------------------------------------------------------------------------
# S1 time-series momentum (Moskowitz, Ooi, Pedersen 2012)
# --------------------------------------------------------------------------------------

def s1(data, long_short=True, lag=0, cap=GROSS_CAP, name=None):
    """S1-LS / S1-LF (cap 2.0) and S1-U (v2: S1-LF with cap 1.0). One signal, one sizing rule;
    only the gross cap differs, applied proportionally at the rebalance and at every close."""
    name = name or ("S1-LS" if long_short else "S1-LF")
    W = Weights(name, data.n, cap=cap)
    vol = {s: ewma_vol(data.ret[s]) for s in UNIVERSE}
    cg = cash_growth(data)
    me_row = {}
    for i in range(data.n):
        if data.month_end[i]:
            me_row[(data.dates[i].year, data.dates[i].month)] = i
    cur = None
    detail = {}
    for i in range(data.n):
        rebalance = False
        if data.month_end[i]:
            d = data.dates[i]
            j = me_row.get((d.year - 1, d.month))
            if j is not None and j - lag >= 0:
                lb, jb = i - lag, j - lag
                elig = []
                for s in UNIVERSE:
                    p0, p1, sig = data.px[s][jb], data.px[s][lb], vol[s][lb]
                    if p0 is None or p1 is None or sig is None or sig <= 0:
                        continue
                    ex = (p1 / p0 - 1.0) - (cg[lb] / cg[jb] - 1.0)
                    sgn = 1 if ex > 0 else (-1 if ex < 0 else 0)
                    elig.append((s, sgn, sig, ex))
                if elig:
                    N = len(elig)
                    tw = {}
                    for s, sgn, sig, _ in elig:
                        if sgn < 0 and not long_short:
                            sgn = 0
                        if sgn:
                            tw[s] = sgn * (S1_TARGET_VOL / sig) / N
                    cur = engine.cap_gross(tw, cap)
                    rebalance = True
                    detail[i] = {"lookback_from_row": jb, "lookback_to_row": lb, "N": N,
                                 "excess_12m": {s: ex for s, _, _, ex in elig},
                                 "ewma_vol": {s: sig for s, _, sig, _ in elig}}
        if cur is not None:
            W.set(i, cur, rebalance)

    def asof(i):
        last = max((k for k in detail if k <= i), default=None)
        if last is None:
            return {}
        dd = detail[last]
        return {"rebalance_row_date": data.dates[last].isoformat(),
                "prices_through": data.dates[dd["lookback_to_row"]].isoformat(),
                "12m_window_start": data.dates[dd["lookback_from_row"]].isoformat(),
                "DTB3_through": data.aligned("DTB3", 1)[dd["lookback_to_row"]][0].isoformat(),
                "N_eligible": dd["N"],
                "excess_12m": {k: round(v, 4) for k, v in dd["excess_12m"].items()},
                "ewma_vol": {k: round(v, 4) for k, v in dd["ewma_vol"].items()}}
    W.asof = asof
    return W


# --------------------------------------------------------------------------------------
# S2 pre-FOMC drift (Lucca & Moench 2015)
# --------------------------------------------------------------------------------------

S2_START = dt.date(1994, 1, 1)


def s2(data, lag=0):
    """Long SPY from close(t-1) to close(t) when t is a scheduled announcement day.

    The only signal input is the published FOMC + NYSE calendars, both known in advance,
    so an extra day of data lag leaves S2 unchanged (`lag` is accepted and ignored).
    """
    W = Weights("S2", data.n, cap=1.0)
    fset = set(data.fomc)
    for i in range(data.n):
        if data.dates[i] < S2_START:
            continue
        nxt = D.next_session(data.dates[i])
        W.set(i, {"SPY": 1.0} if nxt in fset else {}, True)

    def asof(i):
        d = data.dates[i]
        k = bisect.bisect_right(data.fomc, d)
        return {"next_session": D.next_session(d).isoformat(),
                "next_scheduled_fomc": data.fomc[k].isoformat() if k < len(data.fomc) else None,
                "fomc_calendar": "fomc_meetings.json (scheduled: true, >= 1994-02-04)"}
    W.asof = asof
    if lag:
        W.notes.append("lag ignored: the calendar is published in advance")
    return W


# --------------------------------------------------------------------------------------
# S6 FOMC-cycle even weeks (Cieslak, Morse & Vissing-Jorgensen 2019) -- v2
# --------------------------------------------------------------------------------------

S6_START = dt.date(1994, 1, 1)
# Even weeks of FOMC cycle time, in trading days relative to the announcement (day 0).
S6_EVEN_WEEKS = ((-1, 3), (9, 13), (19, 23), (29, 33))


def s6_is_even(d):
    return d is not None and any(a <= d <= b for a, b in S6_EVEN_WEEKS)


def fomc_cycle_day(data, i, fset=None):
    """FOMC-cycle trading day d of the session AFTER row i, i.e. of the return that the
    weight set at close i earns. Returns (d, anchor_meeting) or (None, None).

    Inputs are only what is known at close i: the SPY sessions up to row i (past), the NYSE
    holiday rules for the next two sessions, and the scheduled FOMC calendar (published in
    advance). Never the next row of data.
      * day -1 / day 0 are checked first against the NEXT scheduled meeting (NYSE rules);
        day -1 takes precedence over a late day of the previous cycle.
      * otherwise d = number of SPY sessions after the latest scheduled meeting on or before
        close i, through the next session (the meeting's own session is day 0).
      * no scheduled meeting on or before close i -> (None, None).
    """
    fset = fset if fset is not None else set(data.fomc)
    t = data.dates[i]
    nxt = D.next_session(t)
    if D.next_session(nxt) in fset:
        return -1, D.next_session(nxt)
    if nxt in fset:
        return 0, nxt
    k = bisect.bisect_right(data.fomc, t) - 1
    if k < 0:
        return None, None
    m = data.fomc[k]
    j = bisect.bisect_left(data.dates, m)
    return i - j + 1, m


def s6(data, lag=0):
    """Hold SPY for the return of session d when d is in an even FOMC-cycle week, else cash.

    Weight at close i is set for the session after i. The only input is the advance-published
    FOMC + NYSE calendars, so an extra day of data lag leaves S6 unchanged (as S2).
    """
    W = Weights("S6", data.n, cap=1.0)
    fset = set(data.fomc)
    cyc = {}
    for i in range(data.n):
        if data.dates[i] < S6_START:
            continue
        d, m = fomc_cycle_day(data, i, fset)
        cyc[i] = (d, m)
        W.set(i, {"SPY": 1.0} if s6_is_even(d) else {}, True)

    def asof(i):
        d, m = cyc.get(i, (None, None))
        t = data.dates[i]
        k = bisect.bisect_right(data.fomc, t)
        return {"next_session": D.next_session(t).isoformat(),
                "cycle_day_of_next_session": d,
                "anchor_meeting": m.isoformat() if m else None,
                "even_week": s6_is_even(d),
                "next_scheduled_fomc": data.fomc[k].isoformat() if k < len(data.fomc) else None,
                "fomc_calendar": "fomc_meetings.json (scheduled: true, >= 1994-02-04)"}
    W.asof = asof
    if lag:
        W.notes.append("lag ignored: the calendar is published in advance")
    return W


# --------------------------------------------------------------------------------------
# S3 duration timing: carry + trend (Koijen et al. 2018; Asness et al. 2013)
# --------------------------------------------------------------------------------------

def s3(data, lag=0, bond="IEF"):
    name = "S3" if bond == "IEF" else "S3-long"
    W = Weights(name, data.n, cap=1.0)
    t10 = data.aligned("T10Y3M", D.LAGS["T10Y3M"] + lag)
    y10 = data.aligned("DGS10", D.LAGS["DGS10"] + lag)
    m10 = data.aligned("DGS10_MEAN252", D.LAGS["DGS10"] + lag,
                       obs=native_rolling_mean(data.native("DGS10"), 252))
    cur = None
    for i in range(data.n):
        rebalance = False
        if data.month_end[i] and _bond_ok(data, bond, i) and t10[i] and y10[i] and m10[i]:
            hold = t10[i][1] > 0 and y10[i][1] < m10[i][1]
            cur = {bond: 1.0} if hold else {}
            rebalance = True
        if cur is not None:
            W.set(i, cur, rebalance)

    def asof(i):
        return {"T10Y3M": _fmt(t10[i]), "DGS10": _fmt(y10[i]), "DGS10_mean252_native": _fmt(m10[i])}
    W.asof = asof
    return W


# --------------------------------------------------------------------------------------
# S4 news-sentiment regime (HYPOTHESIS on the SF Fed DNSI)
# --------------------------------------------------------------------------------------

def s4(data, lag=0, bond="IEF"):
    name = "S4" if bond == "IEF" else "S4-long"
    W = Weights(name, data.n, cap=1.0)
    dn = data.aligned("DNSI", D.LAGS["DNSI"] + lag)
    cur = None
    for i in range(data.n):
        rebalance = False
        if (data.week_end[i] and i >= 21 and data.px["SPY"][i] is not None and _bond_ok(data, bond, i)
                and dn[i] is not None and dn[i - 21] is not None):
            cur = {"SPY": 1.0} if dn[i][1] > dn[i - 21][1] else {bond: 1.0}
            rebalance = True
        if cur is not None:
            W.set(i, cur, rebalance)

    def asof(i):
        return {"DNSI_now": _fmt(dn[i]), "DNSI_21_sessions_earlier": _fmt(dn[i - 21]) if i >= 21 else None}
    W.asof = asof
    return W


# --------------------------------------------------------------------------------------
# S5 policy-uncertainty contrarian (Brogaard & Detzel 2015)
# --------------------------------------------------------------------------------------

def s5(data, lag=0):
    W = Weights("S5", data.n, cap=1.0)
    e30 = data.aligned("EPU_MEAN30", D.LAGS["USEPUINDXD"] + lag,
                       obs=native_calendar_mean(data.native("USEPUINDXD"), 30))
    cur = None
    p80_at = {}
    for i in range(data.n):
        rebalance = False
        if (data.month_end[i] and i >= 251 and data.px["SPY"][i] is not None
                and data.px["IEF"][i] is not None):
            win = e30[i - 251:i + 1]
            if all(a is not None for a in win):
                p80 = percentile_linear([a[1] for a in win], 0.80)
                p80_at[i] = p80
                cur = {"SPY": 1.0} if e30[i][1] > p80 else {"SPY": 0.6, "IEF": 0.4}
                rebalance = True
        if cur is not None:
            W.set(i, cur, rebalance)

    def asof(i):
        last = max((k for k in p80_at if k <= i), default=None)
        return {"EPU_mean30_now": _fmt(e30[i]),
                "EPU_mean30_at_last_rebalance": _fmt(e30[last]) if last is not None else None,
                "p80_trailing252_at_last_rebalance": p80_at.get(last),
                "last_rebalance": data.dates[last].isoformat() if last is not None else None}
    W.asof = asof
    return W


# --------------------------------------------------------------------------------------
# BOOK (v1): equal-risk blend of S1-LF, S3, S4, S5
# BOOK-EW (v2): fixed 1/N blend of S1-U, S3, S4, S5
# --------------------------------------------------------------------------------------

def book(data, sleeves, sleeve_results, lag=0, name="BOOK", sleeve_names=BOOK_SLEEVES,
         weighting="inverse_vol"):
    """Blend of four sleeves, gross cap 1.0. Instrument target = sum_k b_k * sleeve_target_k,
    re-trued whenever any sleeve trades or on the book's own month-end.

    weighting="inverse_vol" (BOOK, v1): monthly inverse-trailing-252d-vol weights. Sleeve vol =
      sample stdev of the sleeve's own daily NET returns over the 252 rows ending at close i
      (minus `lag`). Live once every sleeve has 252 returns.
    weighting="equal" (BOOK-EW, v2): b_k = 1/4 fixed. Live on the first row where every sleeve
      has a target. No input of its own, so `lag` reaches it only through its sleeves.
    """
    W = Weights(name, data.n, cap=BOOK_CAP)
    b = None
    b_at = {}
    for i in range(data.n):
        new_b = False
        if weighting == "equal":
            if b is None and all(sleeves[k].w[i] is not None for k in sleeve_names):
                b = {k: 1.0 / len(sleeve_names) for k in sleeve_names}
                b_at[i] = {"sleeve_weight": b}
                new_b = True
            elif b is not None and data.month_end[i]:
                b_at[i] = {"sleeve_weight": b}
                new_b = True
        elif data.month_end[i]:
            lb = i - lag
            sig = {}
            for k in sleeve_names:
                r = sleeve_results[k].net
                win = r[lb - 251:lb + 1] if lb - 251 >= 0 else []
                if len(win) != 252 or any(x is None for x in win):
                    sig = None
                    break
                sig[k] = max(sample_stdev(win) * math.sqrt(252.0), 1e-12)
            if sig:
                inv = {k: 1.0 / v for k, v in sig.items()}
                tot = sum(inv.values())
                b = {k: inv[k] / tot for k in sleeve_names}
                b_at[i] = {"sleeve_vol": sig, "sleeve_weight": b}
                new_b = True
        if b is None:
            continue
        comb = {}
        for k in sleeve_names:
            for s, w in (sleeves[k].w[i] or {}).items():
                comb[s] = comb.get(s, 0.0) + b[k] * w
        comb = engine.cap_gross(comb, BOOK_CAP)
        W.set(i, comb, new_b or any(sleeves[k].rebal[i] for k in sleeve_names))

    def asof(i):
        last = max((k for k in b_at if k <= i), default=None)
        if last is None:
            return {}
        if weighting == "equal":
            return {"weighting": "fixed 1/N", "live_since": data.dates[min(b_at)].isoformat(),
                    "last_month_end_retrue": data.dates[last].isoformat(),
                    "sleeve_weight": {k: round(v, 6) for k, v in b_at[last]["sleeve_weight"].items()}}
        return {"sleeve_vol_window_end": data.dates[last - lag].isoformat(),
                "sleeve_vol": {k: round(v, 6) for k, v in b_at[last]["sleeve_vol"].items()},
                "sleeve_weight": {k: round(v, 6) for k, v in b_at[last]["sleeve_weight"].items()}}
    W.asof = asof
    W.sleeve_weights = b_at
    return W


# --------------------------------------------------------------------------------------
# Benchmarks
# --------------------------------------------------------------------------------------

def buy_and_hold(data, sym):
    W = Weights(sym, data.n, cap=1.0)
    for i in range(data.n):
        if data.px[sym][i] is not None:
            W.set(i, {sym: 1.0}, W.start is None)
    return W


def sixty_forty(data):
    W = Weights("60/40", data.n, cap=1.0)
    for i in range(data.n):
        if data.px["SPY"][i] is not None and data.px["IEF"][i] is not None:
            W.set(i, {"SPY": 0.6, "IEF": 0.4}, W.start is None or data.month_end[i])
    return W


# --------------------------------------------------------------------------------------
# Build everything
# --------------------------------------------------------------------------------------

def build(data, lag=0, cost_bps=5.0, which=None, long_sample=False):
    """Return {name: Weights} and {name: Result}. BOOK needs its sleeves' net returns."""
    which = list(which or PRIMARY)
    need = set(which)
    if "BOOK" in need:
        need |= set(BOOK_SLEEVES)
    if "BOOK-EW" in need:
        need |= set(BOOK_EW_SLEEVES)
    fns = {"S1-LS": lambda: s1(data, True, lag), "S1-LF": lambda: s1(data, False, lag),
           "S2": lambda: s2(data, lag), "S3": lambda: s3(data, lag), "S4": lambda: s4(data, lag),
           "S5": lambda: s5(data, lag),
           "S3-long": lambda: s3(data, lag, bond="IEF_LONG"),
           "S4-long": lambda: s4(data, lag, bond="IEF_LONG"),
           "S1-U": lambda: s1(data, False, lag, cap=S1U_CAP, name="S1-U"),
           "S6": lambda: s6(data, lag)}
    Ws, Rs = {}, {}
    for k in [x for x in fns if x in need]:
        Ws[k] = fns[k]()
        Rs[k] = engine.run(data, Ws[k], cost_bps)
    if "BOOK" in need:
        Ws["BOOK"] = book(data, {k: Ws[k] for k in BOOK_SLEEVES}, {k: Rs[k] for k in BOOK_SLEEVES}, lag)
        Rs["BOOK"] = engine.run(data, Ws["BOOK"], cost_bps)
    if "BOOK-EW" in need:
        Ws["BOOK-EW"] = book(data, {k: Ws[k] for k in BOOK_EW_SLEEVES}, {k: Rs[k] for k in BOOK_EW_SLEEVES},
                             lag, name="BOOK-EW", sleeve_names=BOOK_EW_SLEEVES, weighting="equal")
        Rs["BOOK-EW"] = engine.run(data, Ws["BOOK-EW"], cost_bps)
    return Ws, Rs


def benchmarks(data, cost_bps=5.0):
    Ws = {"SPY": buy_and_hold(data, "SPY"), "60/40": sixty_forty(data), "IEF": buy_and_hold(data, "IEF")}
    return Ws, {k: engine.run(data, w, cost_bps) for k, w in Ws.items()}
