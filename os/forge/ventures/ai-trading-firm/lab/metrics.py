"""Performance and inference metrics. Pure standard library.

Sharpe inference follows:
  * Lo (2002) / Mertens (2002): Var(SR) = (1 - g3*SR + (g4-1)/4*SR^2) / T, per-period SR,
    g3 = skewness, g4 = (non-excess) kurtosis of the per-period excess returns.
  * Bailey & Lopez de Prado (2012) PSR(SR*) = Phi((SR - SR*) sqrt(T-1) / sqrt(1 - g3 SR + (g4-1)/4 SR^2)).
  * Bailey & Lopez de Prado (2014) DSR = PSR(SR0), with
    SR0 = sqrt(V[SR_n]) * ((1-gamma) Phi^-1(1 - 1/N) + gamma Phi^-1(1 - 1/(N e))),
    V[SR_n] = cross-trial variance of the N trials' per-period Sharpe ratios.
All Sharpe inference runs on DAILY excess returns; annualized figures are x sqrt(252).
"""
import math

SQRT252 = math.sqrt(252.0)
EULER_GAMMA = 0.5772156649015329


# --------------------------------------------------------------------------------------
# Normal distribution
# --------------------------------------------------------------------------------------

def norm_cdf(x):
    return 0.5 * math.erfc(-x / math.sqrt(2.0))


_A = [-3.969683028665376e+01, 2.209460984245205e+02, -2.759285104469687e+02,
      1.383577518672690e+02, -3.066479806614716e+01, 2.506628277459239e+00]
_B = [-5.447609879822406e+01, 1.615858368580409e+02, -1.556989798598866e+02,
      6.680131188771972e+01, -1.328068155288572e+01]
_C = [-7.784894002430293e-03, -3.223964580411365e-01, -2.400758277161838e+00,
      -2.549732539343734e+00, 4.374664141464968e+00, 2.938163982698783e+00]
_D = [7.784695709041462e-03, 3.224671290700398e-01, 2.445134137142996e+00,
      3.754408661907416e+00]
_P_LOW = 0.02425


def norm_ppf(p):
    """Inverse normal CDF: Acklam's rational approximation + one Halley refinement."""
    if not 0.0 < p < 1.0:
        raise ValueError("p must be in (0, 1)")
    if p < _P_LOW:
        q = math.sqrt(-2.0 * math.log(p))
        x = (((((_C[0] * q + _C[1]) * q + _C[2]) * q + _C[3]) * q + _C[4]) * q + _C[5]) / \
            ((((_D[0] * q + _D[1]) * q + _D[2]) * q + _D[3]) * q + 1.0)
    elif p <= 1.0 - _P_LOW:
        q = p - 0.5
        r = q * q
        x = (((((_A[0] * r + _A[1]) * r + _A[2]) * r + _A[3]) * r + _A[4]) * r + _A[5]) * q / \
            (((((_B[0] * r + _B[1]) * r + _B[2]) * r + _B[3]) * r + _B[4]) * r + 1.0)
    else:
        q = math.sqrt(-2.0 * math.log(1.0 - p))
        x = -(((((_C[0] * q + _C[1]) * q + _C[2]) * q + _C[3]) * q + _C[4]) * q + _C[5]) / \
            ((((_D[0] * q + _D[1]) * q + _D[2]) * q + _D[3]) * q + 1.0)
    e = norm_cdf(x) - p
    u = e * math.sqrt(2.0 * math.pi) * math.exp(x * x / 2.0)
    return x - u / (1.0 + x * u / 2.0)


# --------------------------------------------------------------------------------------
# Moments
# --------------------------------------------------------------------------------------

def mean(xs):
    return sum(xs) / len(xs)


def stdev(xs):
    if len(xs) < 2:
        return float("nan")
    m = mean(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))


def skew_kurt(xs):
    """Population skewness and NON-excess kurtosis (normal = 3)."""
    n = len(xs)
    m = mean(xs)
    m2 = sum((x - m) ** 2 for x in xs) / n
    if m2 == 0:
        return 0.0, 3.0
    m3 = sum((x - m) ** 3 for x in xs) / n
    m4 = sum((x - m) ** 4 for x in xs) / n
    return m3 / m2 ** 1.5, m4 / m2 ** 2


def sharpe_inference(excess):
    """Per-period SR, its Mertens SE, PSR vs 0, plus annualized forms."""
    T = len(excess)
    sd = stdev(excess)
    if T < 3 or not sd > 0:
        return None
    sr = mean(excess) / sd
    g3, g4 = skew_kurt(excess)
    var_term = 1.0 - g3 * sr + (g4 - 1.0) / 4.0 * sr * sr
    var_term = max(var_term, 1e-12)
    se = math.sqrt(var_term / T)
    psr0 = norm_cdf(sr * math.sqrt(T - 1) / math.sqrt(var_term))
    return {"T": T, "sr_daily": sr, "skew": g3, "kurtosis": g4, "se_daily": se,
            "sharpe": sr * SQRT252, "sharpe_se": se * SQRT252, "psr_vs_0": psr0,
            "_var_term": var_term}


def expected_max_sr(var_trials, n_trials):
    """SR0 of Bailey & Lopez de Prado (2014), per-period units."""
    g = EULER_GAMMA
    return math.sqrt(var_trials) * ((1.0 - g) * norm_ppf(1.0 - 1.0 / n_trials)
                                    + g * norm_ppf(1.0 - 1.0 / (n_trials * math.e)))


def deflated_sharpe(inf, sr0):
    T = inf["T"]
    return norm_cdf((inf["sr_daily"] - sr0) * math.sqrt(T - 1) / math.sqrt(inf["_var_term"]))


# --------------------------------------------------------------------------------------
# Path metrics
# --------------------------------------------------------------------------------------

def drawdown(dates, navs):
    """Max drawdown and the longest underwater spell (peak -> recovery, or -> end)."""
    peak, peak_i = navs[0], 0
    mdd, mdd_peak, mdd_trough = 0.0, 0, 0
    longest = (0, 0, 0)  # (calendar days, start idx, end idx)
    for i, v in enumerate(navs):
        if v >= peak:
            if i > peak_i + 1 or (i == peak_i + 1 and navs[i - 1] < peak):
                cal = (dates[i] - dates[peak_i]).days
                if cal > longest[0]:
                    longest = (cal, peak_i, i)
            peak, peak_i = v, i
        else:
            dd = v / peak - 1.0
            if dd < mdd:
                mdd, mdd_peak, mdd_trough = dd, peak_i, i
    if navs[-1] < peak:
        cal = (dates[-1] - dates[peak_i]).days
        if cal > longest[0]:
            longest = (cal, peak_i, len(navs) - 1)
    return {"max_dd": mdd, "max_dd_peak": dates[mdd_peak].isoformat(),
            "max_dd_trough": dates[mdd_trough].isoformat(),
            "max_dd_duration_days": longest[0],
            "max_dd_duration_sessions": longest[2] - longest[1],
            "longest_underwater_from": dates[longest[1]].isoformat(),
            "longest_underwater_to": dates[longest[2]].isoformat(),
            "recovered": not (longest[2] == len(navs) - 1 and navs[-1] < peak)}


def monthly_returns(dates, navs):
    """Calendar-month returns from a NAV path (first month measured from the base NAV)."""
    out, prev = [], navs[0]
    for i in range(1, len(navs)):
        last_in_month = i == len(navs) - 1 or (dates[i + 1].year, dates[i + 1].month) != (dates[i].year, dates[i].month)
        if last_in_month:
            out.append(("%d-%02d" % (dates[i].year, dates[i].month), navs[i] / prev - 1.0))
            prev = navs[i]
    return out


def summarize(data, res, start=None, end=None):
    """Metrics for Result `res` over return rows with start <= date < end."""
    if res.start is None:
        return None
    rows = [i for i in range(res.start + 1, data.n)
            if res.net[i] is not None and (start is None or data.dates[i] >= start)
            and (end is None or data.dates[i] < end)]
    if len(rows) < 60:
        return {"n_days": len(rows), "insufficient": True}
    base = rows[0] - 1
    dates = [data.dates[base]] + [data.dates[i] for i in rows]
    navs = [1.0]
    for i in rows:
        navs.append(navs[-1] * (1.0 + res.net[i]))
    net = [res.net[i] for i in rows]
    exc = [res.excess[i] for i in rows]
    T = len(rows)
    years = T / 252.0
    cagr = navs[-1] ** (1.0 / years) - 1.0 if navs[-1] > 0 else -1.0
    vol = stdev(net) * SQRT252
    inf = sharpe_inference(exc)
    down = [min(x, 0.0) for x in exc]
    dd_dev = math.sqrt(sum(x * x for x in down) / T)
    sortino = (mean(exc) / dd_dev) * SQRT252 if dd_dev > 0 else None
    dd = drawdown(dates, navs)
    trade_rows = [i for i in range(base, rows[-1] + 1) if i >= res.start]
    turnover = sum(res.turnover[i] for i in trade_rows if i < rows[-1])
    invested = sum(1 for i in rows if res.gross_held[i] > 1e-12) / T
    mrets = monthly_returns(dates, navs)
    spy = data.ret["SPY"]
    pairs = [(res.net[i], spy[i]) for i in rows if spy[i] is not None]
    corr = beta = None
    if len(pairs) > 20:
        xs, ys = [p[0] for p in pairs], [p[1] for p in pairs]
        mx, my = mean(xs), mean(ys)
        cov = sum((x - mx) * (y - my) for x, y in pairs) / (len(pairs) - 1)
        vx, vy = stdev(xs) ** 2, stdev(ys) ** 2
        if vx > 0 and vy > 0:
            corr = cov / math.sqrt(vx * vy)
            beta = cov / vy
    out = {
        "first_return_date": data.dates[rows[0]].isoformat(),
        "last_return_date": data.dates[rows[-1]].isoformat(),
        "n_days": T, "years": years,
        "cagr": cagr, "ann_vol": vol,
        "sharpe": inf["sharpe"] if inf else None,
        "sharpe_se": inf["sharpe_se"] if inf else None,
        "psr_vs_0": inf["psr_vs_0"] if inf else None,
        "sr_daily": inf["sr_daily"] if inf else None,
        "skew_daily_excess": inf["skew"] if inf else None,
        "kurtosis_daily_excess": inf["kurtosis"] if inf else None,
        "sortino": sortino,
        "calmar": (cagr / -dd["max_dd"]) if dd["max_dd"] < 0 else None,
        "turnover_per_year": turnover / years,
        "pct_time_invested": invested,
        "best_month": max(mrets, key=lambda x: x[1]) if mrets else None,
        "worst_month": min(mrets, key=lambda x: x[1]) if mrets else None,
        "corr_spy": corr, "beta_spy": beta,
        "avg_gross_held": mean([res.gross_held[i] for i in rows]),
        "max_gross_held": max(res.gross_held[i] for i in rows),
        "final_nav": navs[-1],
    }
    out.update(dd)
    out["_inf"] = inf
    return out
