import sys, io, contextlib
here = sys.argv[0].replace("angle_buy.py", "")
sys.argv = [sys.argv[0], sys.argv[1]]
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(here + "angle.py").read())

PX_NOW = 525.35  # 2026-11-04 close
DIV = 0.018      # dividend yield (Barclays 1.83%, UBS 1.8% FY26E)


def path(g5, hold_to=2032, hold_g=.06, fade_to=2036, m_step=.0015, t_end=.19, cx_end=.038):
    g = list(g5)
    yrs_hold = hold_to - 2030
    g += [hold_g] * yrs_hold
    k = fade_to - hold_to
    g += fade(hold_g, .025, k)
    n_ext = len(g) - 5
    m = M5 + [M5[-1] + m_step * (i + 1) for i in range(n_ext)]
    da = DA5 + [DA5[-1]] * n_ext
    cx = CX5 + fade(CX5[-1], cx_end, n_ext)
    t = T5 + fade(T5[-1], t_end, n_ext)
    return g, m, da, cx, t


cases = {
    "Base (fade to 2.5% by FY35)": extended(),
    "Buy case: 6% held FY31-32 (B-21 +25%, Sentinel, NATO 5%), fade to 2.5% by FY36": path(G5),
    "Bear (budget slows, margins flat, tax to 21%)": extended(g5=[.0488, .06, .05, .04, .035], m5=[.1075, .1082, .1082, .1082, .1082], m_step=0, t_end=.21),
}
print(f"{'':78s}{'b=0.75 (Infront, Blume)':>26s}{'b=0.85':>22s}{'b=1.00 (Damodaran)':>24s}")
res = {}
for k, a in cases.items():
    row = []
    for b in (0.75, 0.85, 1.0):
        r = dcf(*a, beta=b)
        res[(k, b)] = r
        row.append(f"${r['vps']:7.2f} ({r['vps'] / PX_NOW - 1:+5.1%}) {r['tv_x']:4.1f}x")
    print(f"{k:78s}" + "".join(f"{x:>24s}" for x in row))
for b in (0.75, 0.85, 1.0):
    w = .25 * res[(list(cases)[2], b)]["vps"] + .50 * res[(list(cases)[0], b)]["vps"] + .25 * res[(list(cases)[1], b)]["vps"]
    print(f"  25 bear / 50 base / 25 buy-case at b={b:.2f}: ${w:.2f} ({w / PX_NOW - 1:+.1%}) + {DIV:.1%} dividend = TSR {w / PX_NOW - 1 + DIV:+.1%}")
buy = res[(list(cases)[1], 0.75)]
print(f"\nBuy case at b=0.75: WACC {buy['wacc']:.2%}, value ${buy['vps']:.2f}, upside {buy['vps'] / PX_NOW - 1:+.1%}, TSR {buy['vps'] / PX_NOW - 1 + DIV:+.1%}, "
      f"FY36 revenue ${buy['rev_end']:,.0f}mm, terminal EV/EBITDA {buy['tv_x']:.1f}x, TV {buy['tvpct']:.0%} of EV")
g, m, da, cx, t = path(G5)
print("buy path g", [round(x, 4) for x in g])
print("         m", [round(x, 4) for x in m])
print(f"revenue CAGR FY25-36 {(buy['rev_end'] / 41954) ** (1 / 11) - 1:.2%}")
# bear at the buy-case discount rate, for the risk/reward line
bear = res[(list(cases)[2], 0.75)]
print(f"Bear at b=0.75: ${bear['vps']:.2f} ({bear['vps'] / PX_NOW - 1:+.1%})  -> upside/downside ratio {(buy['vps'] - PX_NOW) / (PX_NOW - bear['vps']):.1f}x")
