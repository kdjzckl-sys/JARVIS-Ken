import sys, io, contextlib
sys.argv = [sys.argv[0], sys.argv[1]]
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(sys.argv[0].replace("angle_grid.py", "angle.py")).read())

UBS_G = [44135 / 41954 - 1, 47210 / 44135 - 1, 50758 / 47210 - 1, 54938 / 50758 - 1, 58817 / 54938 - 1]
UBS_M = [.1075, .1082, .1096, .1121, .1148]
S = {
    "Bear (budget slows: FY28-30 5/4/3.5%, margin flat 10.8%, tax to 21%)": extended(g5=[.0488, .06, .05, .04, .035], m5=[.1075, .1082, .1082, .1082, .1082], m_step=0, t_end=.21),
    "Base (street FY26-30, fade to 2.5% by FY35, +15bp/yr margin)": extended(),
    "Bull (UBS growth FY26-30, +20bp/yr margin to FY35)": extended(g5=UBS_G, m5=UBS_M, m_step=.002),
}
W = {"Bear (budget slows: FY28-30 5/4/3.5%, margin flat 10.8%, tax to 21%)": .25,
     "Base (street FY26-30, fade to 2.5% by FY35, +15bp/yr margin)": .50,
     "Bull (UBS growth FY26-30, +20bp/yr margin to FY35)": .25}
betas_ = (0.75, 0.85, 1.00)
print("value per share by scenario x beta (WACC in header)")
print(" " * 70 + "".join(f"  b={b:.2f} ({wacc_for(b):.2%})" for b in betas_))
wtd = {b: 0 for b in betas_}
for k, args in S.items():
    vals = [dcf(*args, beta=b) for b in betas_]
    for b, v in zip(betas_, vals):
        wtd[b] += W[k] * v["vps"]
    print(f"{k:70s}" + "".join(f"  ${v['vps']:7.2f} ({v['vps'] / px - 1:+5.1%})" for v in vals))
    print(" " * 70 + "".join(f"   2035 EV/EBITDA {v['tv_x']:4.1f}x  " for v in vals))
print(f"{'Probability-weighted 25/50/25':70s}" + "".join(f"  ${wtd[b]:7.2f} ({wtd[b] / px - 1:+5.1%})" for b in betas_))
print(f"\nStreet-target cross-check: 22x FCF = {1 / 22:.2%} FCF yield -> cost of equity ~{1 / 22 + .025:.2%} at 2.5% growth -> CAPM beta {(1 / 22 + .025 - rf) / erp:.2f}")
