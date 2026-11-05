"""Own angle on NOC: (1) defense-only betas, (2) a 10-year DCF with a fade instead of a 5-year cliff, (3) scenarios."""
import json, sys, datetime as dt
from datetime import date

D = sys.argv[1]
# ---------------- betas
def load(t):
    r = json.load(open(f"{D}/{t}_m.json"))["chart"]["result"][0]
    adj = r["indicators"]["adjclose"][0]["adjclose"]
    return {dt.datetime.utcfromtimestamp(ts).strftime("%Y-%m"): a for ts, a in zip(r["timestamp"], adj) if a}

spy = load("SPY")
betas = {}
for t in ("NOC", "LMT", "GD", "LHX", "HII"):
    p = load(t)
    ms = [m for m in sorted(set(p) & set(spy)) if m <= "2026-10"][-61:]
    a = [p[ms[i]] / p[ms[i - 1]] - 1 for i in range(1, len(ms))]
    b = [spy[ms[i]] / spy[ms[i - 1]] - 1 for i in range(1, len(ms))]
    n = len(a); ma, mb = sum(a) / n, sum(b) / n
    cov = sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (n - 1)
    var = sum((y - mb) ** 2 for y in b) / (n - 1)
    va = sum((x - ma) ** 2 for x in a) / (n - 1)
    betas[t] = (cov / var, cov ** 2 / (var * va))
print("5Y monthly betas vs SPY (Nov-21..Oct-26):")
for t, (bt, r2) in betas.items():
    print(f"  {t}: raw {bt:+.2f}  R2 {r2:.2f}  Blume {0.67 * bt + 0.33:.2f}")
peers = [betas[t][0] for t in ("LMT", "GD", "LHX", "HII", "NOC")]
avg = sum(peers) / len(peers)
print(f"  defense-prime average raw {avg:.2f}, Blume-adjusted {0.67 * avg + 0.33:.2f}")

# ---------------- DCF engine
rf, erp, kd, tm = .0495, .0441, .0605, .21
px, sh, debt, cash = 550.30, 142.4, 15197, 3744
stub = (date(2026, 12, 31) - date(2026, 11, 3)).days / 365
E = px * sh; we = E / (E + debt)


def wacc_for(beta):
    return we * (rf + beta * erp) + (1 - we) * kd * (1 - tm)


def dcf(g, m, da, cx, t, tg=.025, beta=1.0, wacc=None, wc=.05, sbc=.0028):
    w = wacc if wacc is not None else wacc_for(beta)
    rev, pv, ufcf, ebitda = 41954, 0.0, None, None
    for i in range(len(g)):
        r = rev * (1 + g[i]); ebit = r * m[i]
        ufcf = ebit * (1 - t[i]) + r * da[i] - r * cx[i] - r * sbc - (r - rev) * wc
        ebitda = ebit + r * da[i]
        pv += ufcf * (stub if i == 0 else 1) / (1 + w) ** (stub / 2 if i == 0 else stub + i - .5)
        rev = r
    n = stub + len(g) - 1
    tv = ufcf * (1 + tg) / (w - tg)
    pvtv = tv / (1 + w) ** n
    vps = (pv + pvtv - debt + cash) / sh
    return dict(vps=vps, wacc=w, tv_x=tv / ebitda, tvpct=pvtv / (pv + pvtv), rev_end=rev, ebitda_end=ebitda, ufcf_end=ufcf)


def fade(a, b, k):  # k steps from a (exclusive) to b (inclusive)
    return [a + (b - a) * (i + 1) / k for i in range(k)]


# street explicit FY26-30 (as in the workbook)
G5 = [.0488, .06, .0706, .0824, .0706]
M5 = [.1075, .1082, .1096, .1121, .1148]
DA5 = [.035, .035, .036, .036, .037]
CX5 = [.042, .045, .045, .042, .04]
T5 = [.134, .161, .160, .17, .175]

def extended(g_end=.025, m_step=.0015, cx_end=.038, t_end=.19, g5=G5, m5=M5, years=5):
    g = g5 + fade(g5[-1], g_end, years)
    m = m5 + [m5[-1] + m_step * (i + 1) for i in range(years)]
    da = DA5 + [DA5[-1]] * years
    cx = CX5 + fade(CX5[-1], cx_end, years)
    t = T5 + fade(T5[-1], t_end, years)
    return g, m, da, cx, t

scen = {}
scen["A. Street 5-yr, cliff to 2.5% (workbook)"] = dcf(G5, M5, DA5, CX5, T5)
g, m, da, cx, t = extended()
scen["B. 10-yr: growth fades 7.1%->2.5% by FY35, margin +15bp/yr"] = dcf(g, m, da, cx, t)
scen["B0. same fade, margin flat at 11.5%"] = dcf(*extended(m_step=0))
scen["B1. same fade, tax to 21% by FY35"] = dcf(*extended(t_end=.21))
# bear: Barclays-style budget slowdown, no margin expansion
gb = [.0488, .06, .05, .04, .035]; mb = [.1075, .1082, .1082, .1082, .1082]
scen["C. Bear: FY28-30 5/4/3.5%, margins flat 10.8%, fade to 2.5%"] = dcf(*extended(g5=gb, m5=mb, m_step=0, t_end=.21))
pb = 0.67 * avg + 0.33
scen[f"D. B + defense-prime Blume beta {pb:.2f}"] = dcf(g, m, da, cx, t, beta=pb)

print(f"\nWACC at beta 1.00: {wacc_for(1.0):.2%}; at {pb:.2f}: {wacc_for(pb):.2%}")
for k, r in scen.items():
    print(f"{k:62s} ${r['vps']:7.2f} ({r['vps'] / px - 1:+6.1%})  terminal EV/EBITDA {r['tv_x']:4.1f}x  TV% {r['tvpct']:.0%}")

# reverse DCF on the 10-yr shape: what WACC does the price imply?
lo, hi = .05, .12
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if dcf(g, m, da, cx, t, wacc=mid)["vps"] > px else (lo, mid)
print(f"\nPrice-implied WACC on the 10-yr shape: {lo:.2%}")
# how much beta does that imply
lo2, hi2 = 0.0, 1.5
for _ in range(60):
    mid = (lo2 + hi2) / 2
    lo2, hi2 = (mid, hi2) if dcf(g, m, da, cx, t, beta=mid)["vps"] > px else (lo2, mid)
print(f"Price-implied beta on the 10-yr shape: {lo2:.2f}")
# WACC sensitivity on B
for w in (.075, .08, .0862, .09):
    print(f"  B at WACC {w:.2%}: ${dcf(g, m, da, cx, t, wacc=w)['vps']:.2f}")
print("\nB path: g", [round(x, 4) for x in g], "\n        m", [round(x, 4) for x in m], "\n        cx", [round(x, 4) for x in cx], "\n        t", [round(x, 4) for x in t])
