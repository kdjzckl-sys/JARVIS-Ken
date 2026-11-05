"""Engine for the NOC Q&A prep (split from build_qa_v2.py). NOC valuation Q&A prep, rewritten around the 5-year DCF the deck shows (Kenneth, 2026-11-05). The 11-year scenarios stay as backup.
Every number comes from facts.json (written from the recalculated workbook) or from the 5-year engine below, which is asserted equal to the
workbook's Pitch DCF tab before anything is printed."""
import sys, json
from datetime import date
import pymupdf

SCR = sys.argv[1]
OUT = SCR + "/out/NOC_Valuation_QA_Prep_2026-11-04.pdf"
fx = json.load(open(SCR + "/out/facts.json"))
lay = json.load(open(SCR + "/out/pitch_layout.json"))
pv = fx["pitch"]
V = {int(k): v for k, v in pv["val"].items()}

rf, erp, kd, tm, px0, sh, debt, cash = .0495, .0441, .0605, .21, 550.30, 142.4, 15197, 3744
stub = (date(2026, 12, 31) - date(2026, 11, 3)).days / 365
N30 = stub + 4
P, G0 = fx["pnow"], V[27]


def wacc(b, price=px0, e=erp):
    E = price * sh; we = E / (E + debt)
    return we * (rf + b * e) + (1 - we) * kd * (1 - tm)


def path(wc=.05):
    bs, rev, out = lay["scen"]["Base"], 41954, []
    for i in range(5):
        r = rev * (1 + bs["g"][i]); ebit = r * bs["m"][i]
        u = ebit * (1 - bs["t"][i]) + r * lay["DA"][i] - r * bs["cx"][i] - r * .0028 - (r - rev) * wc
        out.append((u, ebit + r * lay["DA"][i])); rev = r
    return out


def v5(b=.75, w=None, g=None, wc=.05, price=px0, exit_x=None):
    w = w if w is not None else wacc(b, price)
    g = G0 if g is None else g
    pth = path(wc)
    pvs = sum(u * (stub if i == 0 else 1) / (1 + w) ** (stub / 2 if i == 0 else stub + i - .5) for i, (u, _) in enumerate(pth))
    tv = pth[-1][1] * exit_x if exit_x else pth[-1][0] * (1 + g) / (w - g)
    return (pvs + tv / (1 + w) ** N30 - debt + cash) / sh


def solve(f, lo, hi, target, rising):
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if (f(mid) < target) == rising else (lo, mid)
    return (lo + hi) / 2


w75 = wacc(.75)
WV = V[37]
assert abs(v5() - WV) < .005, (v5(), WV)
for i, wr in enumerate(pv["grid"]["wacc"]):
    for j, gg in enumerate(pv["grid"]["g"]):
        assert abs(v5(w=wr, g=gg) - pv["grid"]["v"][i][j]) < .005
alt = {k.split(" (")[0].split(",")[0]: v for k, v in pv["alt"].items()}
assert abs(v5(b=1.0) - alt["Beta 1.00"][1]) < .005 and abs(v5(b=.85) - alt["Beta 0.85"][1]) < .005
BUYV = P * 1.10
x = dict(b85=v5(b=.85), b1=v5(b=1.0), dn50=v5(w=w75 - .005), up50=v5(w=w75 + .005), gdn=v5(g=G0 - .005), gup=v5(g=G0 + .005),
         g25=v5(g=.025), wc39=v5(wc=.39), nowW=v5(price=P), erp379=v5(w=wacc(.75, e=.0379)), exit145=v5(exit_x=14.5),
         corner=v5(w=w75 + .005, g=G0 - .005), oct=alt["Rates as of 1 Oct 2026"][1])
x["bbuy"] = solve(lambda b: v5(b=b), .3, 1.3, BUYV, rising=False)
x["wbuy"] = wacc(x["bbuy"])
x["bimp"] = solve(lambda b: v5(b=b), .3, 1.5, P, rising=False)
x["wimp"] = wacc(x["bimp"])
x["gimp"] = solve(lambda g: v5(g=g), .0, .045, P, rising=True)
x["gimp1"] = solve(lambda g: v5(b=1.0, g=g), .0, .06, P, rising=True)
_we = px0 * sh / (px0 * sh + debt)
w_oct = _we * (.0524 + .75 * erp) + (1 - _we) * .0619 * (1 - tm)  # FRED 10-yr and BBB on 1 Oct 2026
assert abs(x["oct"] - v5(w=w_oct)) < .005, (x["oct"], v5(w=w_oct))
assert abs(solve(lambda g: v5(g=g), .0, .045, BUYV, rising=True) - V[46]) < 1e-6

S = fx["scen"]; d5 = fx["dcf5"]; st = fx["street"]
sv = lambda n: S[n]["0.75"]["vps"]
up = lambda v: v / P - 1
m = lambda v: f"${v:,.2f}"
m0 = lambda v: f"${v:,.0f}"
bn = lambda v: f"${v / 1000:,.1f}bn"
pc = lambda v, d=1: f"{v * 100:+.{d}f}%"
p = lambda v, d=1: f"{v * 100:.{d}f}%"
KE75 = rf + .75 * erp
N = dict(
    P=m(P), WV=m(WV), WVup=pc(up(WV)), PT=m(V[41]), PTup=pc(V[42]), TSR=pc(V[43]), thr=m(V[45]), gbe=p(V[46], 2),
    tvbn=bn(V[26]), m30=f"{V[28]:.1f}x", g0=p(G0, 2), tvp=p(V[32], 0), evbn=bn(V[31]), eqbn=bn(V[35]), pv5=bn(V[25]),
    wacc75=p(w75, 2), wacc85=p(wacc(.85), 2), wacc1=p(wacc(1.0), 2), ke75=p(KE75, 2),
    W85=m(x["b85"]), W85up=pc(up(x["b85"])), W1=m(x["b1"]), W1up=pc(up(x["b1"])),
    dn50=m(x["dn50"]), dn50u=pc(up(x["dn50"])), up50=m(x["up50"]), up50u=pc(up(x["up50"])),
    gdn=m(x["gdn"]), gdnu=pc(up(x["gdn"])), gup=m(x["gup"]), gupu=pc(up(x["gup"])), gdnr=p(G0 - .005, 2), gupr=p(G0 + .005, 2),
    g25=m(x["g25"]), g25u=pc(up(x["g25"])), wc39=m(x["wc39"]), wc39u=pc(up(x["wc39"])), nowW=m(x["nowW"]), erp379=m(x["erp379"]),
    wc39f=m(fx["sens"]["Working capital at the alternative %"]), wc39fu=pc(up(fx["sens"]["Working capital at the alternative %"])),
    ex145=m(x["exit145"]), ex145u=pc(up(x["exit145"])), corner=m(x["corner"]), corneru=pc(up(x["corner"])), wmax=p(w75 + .005, 2),
    oct=m0(x["oct"]), octd=f"${WV - x['oct']:.0f}", cush=f"{(x['wbuy'] - w75) * 1e4:.0f}", spare=f"${WV - BUYV:.0f}",
    bbuy=f"{x['bbuy']:.2f}", wbuy=p(x["wbuy"], 2), bimp=f"{x['bimp']:.2f}", wimp=p(x["wimp"], 2), gimp=p(x["gimp"], 2), gimp1=p(x["gimp1"], 2),
    bear=m(sv("Bear")), bearup=pc(up(sv("Bear"))), base=m(sv("Base")), buy=m(sv("Buy case")),
    perp=m(d5["perp"]), perpup=pc(up(d5["perp"])), exit=m(d5["exit"]), exitup=pc(up(d5["exit"])), implg=p(d5["impl_g"], 2), implx=f"{d5['impl_x']:.1f}x",
    med=m0(st["Median"]), pens=m(st["Net pension surplus, after 21% tax ($/share)"]),
    evx=f"{fx['summary']['EV / FY26E EBITDA (model)']:.1f}x", pe=f"{fx['summary']['P/E on FY26 EPS guidance midpoint']:.1f}x",
    fcfy=p(fx["summary"]["FCF yield on FY26 guidance midpoint"]), dy=p(fx["summary"]["Dividend yield (next 12 months)"]),
    bl=f"{fx['summary']['Backlog / FY26E revenue']:.1f}x", hi52=pc(fx["summary"]["Price vs 52-week high"], 0).lstrip("-"),
    mcap=bn(fx["summary"]["Market capitalisation ($mm)"]), mev=bn(fx["summary"]["Enterprise value ($mm)"]),
)
