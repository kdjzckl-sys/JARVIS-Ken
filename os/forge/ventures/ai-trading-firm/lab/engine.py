"""Daily portfolio engine + the synthetic 10y bond.

Accounting for one strategy (PREREGISTRATION.md "Conventions"):
  * Weights set at close i earn the returns of row i+1. No same-bar execution.
  * Positions trade ONLY on the strategy's rebalance rows. Between them they drift
    with prices (a monthly strategy really is traded monthly).
  * Turnover at close i = sum |target - drifted holding|. Cost = turnover x bps, charged
    as a proportional NAV haircut that lands in row i+1's return.
  * Own cash (1 - long exposure) earns DTB3. If long exposure > 1, the borrowed dollars
    pay DTB3 + 1.50%/yr. Shorts pay 0.50%/yr borrow and their proceeds earn nothing.
  * Gross exposure is capped at the strategy's cap (2.0x Reg T by default) at EVERY
    close: a drifted book above the cap is cut back to it, and that trade is costed.
"""
import math

LEVERAGE_SPREAD = 0.015   # per year over DTB3 on borrowed dollars
SHORT_BORROW = 0.005      # per year on short notional
DAYS = 252.0


class Result:
    def __init__(self, name, n, start):
        self.name = name
        self.start = start
        self.nav = [None] * n        # NAV at close i (1.0 at start, before the first trade)
        self.net = [None] * n        # net return of row i (rows start+1 ..)
        self.excess = [None] * n     # net[i] - cash rate earned over row i
        self.turnover = [0.0] * n    # traded at close i
        self.gross_held = [0.0] * n  # gross exposure carried over row i
        self.long_held = [0.0] * n
        self.short_held = [0.0] * n
        self.forced_delever = 0
        self.missing_return_hits = 0
        self.held_last = {}          # drifted holdings after the final close's trade


def cap_gross(w, cap):
    g = sum(abs(v) for v in w.values())
    if g > cap and g > 0:
        k = cap / g
        return {s: v * k for s, v in w.items()}
    return dict(w)


def run(data, W, cost_bps=5.0):
    """Run Weights `W` (strategies.Weights) through the engine. Returns Result."""
    n, s0 = data.n, W.start
    res = Result(W.name, n, s0)
    if s0 is None:
        return res
    rets = data.ret
    cash = data.cash
    held = {}
    pending = 0.0
    res.nav[s0] = 1.0
    for i in range(s0, n):
        if i > s0:
            c = cash[i - 1]
            L = sum(v for v in held.values() if v > 0)
            S = -sum(v for v in held.values() if v < 0)
            port = 0.0
            grown = {}
            for sym, w in held.items():
                r = rets[sym][i]
                if r is None:
                    r = 0.0
                    res.missing_return_hits += 1
                port += w * r
                grown[sym] = w * (1.0 + r)
            fin = (1.0 - L) * c if L <= 1.0 else -(L - 1.0) * (c + LEVERAGE_SPREAD / DAYS)
            rg = port + fin - S * SHORT_BORROW / DAYS
            rn = (1.0 - pending) * (1.0 + rg) - 1.0
            res.net[i] = rn
            res.excess[i] = rn - c
            res.nav[i] = res.nav[i - 1] * (1.0 + rn)
            res.gross_held[i] = L + S
            res.long_held[i] = L
            res.short_held[i] = S
            if 1.0 + rg <= 0:
                raise RuntimeError("%s wiped out on %s" % (W.name, data.dates[i]))
            held = {sym: g / (1.0 + rg) for sym, g in grown.items()}
        if W.rebal[i]:
            target = dict(W.w[i] or {})
        else:
            target = dict(held)
        cap = W.cap
        if sum(abs(v) for v in target.values()) > cap + 1e-12:
            target = cap_gross(target, cap)
            if not W.rebal[i]:
                res.forced_delever += 1
        keys = set(target) | set(held)
        tau = sum(abs(target.get(k, 0.0) - held.get(k, 0.0)) for k in keys)
        res.turnover[i] = tau
        pending = tau * cost_bps / 1e4
        held = {k: v for k, v in target.items() if v != 0.0}
    res.held_last = held
    return res


# --------------------------------------------------------------------------------------
# Synthetic constant-maturity 10y bond (S3/S4 long-sample robustness only)
# --------------------------------------------------------------------------------------

def dmod_par10(y, years=10, freq=2):
    """Modified duration of a par bond (semiannual coupons) at decimal yield y."""
    if abs(y) < 1e-9:
        return float(years)
    return (1.0 - (1.0 + y / freq) ** (-freq * years)) / y


def synthetic_10y_returns(data):
    """r_t = y_{t-1}/252 - D_mod(y_{t-1}) * (y_t - y_{t-1}), y from DGS10 (decimal).

    Yields are placed on the session of their own market date (lag 0) because they are a
    realized P&L input, never a signal. A bond-market holiday on an equity session carries
    the previous yield (carry only that day; the move lands on the next yield print).
    """
    al = data.aligned("DGS10", 0)
    out = [None] * data.n
    for i in range(1, data.n):
        if al[i] is not None and al[i - 1] is not None:
            y0, y1 = al[i - 1][1] / 100.0, al[i][1] / 100.0
            out[i] = y0 / DAYS - dmod_par10(y0) * (y1 - y0)
    return out


def add_synthetic_bond(data):
    """Adds IEF_SYN (pure synthetic) and IEF_LONG (synthetic until IEF trades, then IEF)."""
    if "IEF_LONG" in data.ret:
        return
    syn = synthetic_10y_returns(data)
    ief = data.ret["IEF"]
    spliced = [ief[i] if ief[i] is not None else syn[i] for i in range(data.n)]
    yld = data.aligned("DGS10", 0)
    for key, series in (("IEF_SYN", syn), ("IEF_LONG", spliced)):
        data.ret[key] = series
        # The bond is holdable at close i once a yield print exists at i (only past data).
        px, level = [None] * data.n, None
        for i in range(data.n):
            if level is None:
                if yld[i] is not None:
                    level = 100.0
            elif series[i] is not None:
                level *= 1.0 + series[i]
            px[i] = level
        data.px[key] = px
        data.px_date[key] = [yld[i][0] if px[i] is not None else None for i in range(data.n)]
