"""Independent recompute of the pitch workbook's Scenarios/Summary from its typed inputs; dumps facts.json for the Q&A PDF."""
import sys, json
from datetime import date
import openpyxl

SCR = sys.argv[1]
F = SCR + "/out/NOC_Valuation_Pitch_2026-11-04.xlsx"
lay = json.load(open(SCR + "/out/pitch_layout.json"))
wv = openpyxl.load_workbook(F, data_only=True)
S, M, D, I, W, X = wv["Scenarios"], wv["Summary"], wv["DCF"], wv["Inputs"], wv["Street"], wv["Sensitivity"]

rf, erp, kd, tm = I["D24"].value, I["D25"].value, I["D27"].value, I["D28"].value
px0, sh, debt, cash = I["D18"].value, I["D19"].value, I["D20"].value, I["D21"].value
tg = I["D40"].value
stub = (date(2026, 12, 31) - date(2026, 11, 3)).days / 365
E = px0 * sh; we = E / (E + debt)
pnow, dps, thr = W["D30"].value, W["D31"].value, S["D13"].value


def wacc(b):
    return we * (rf + b * erp) + (1 - we) * kd * (1 - tm)


def dcf(sc, b):
    w = wacc(b); rev = 41954; pv = 0
    for i in range(11):
        r = rev * (1 + sc["g"][i]); ebit = r * sc["m"][i]
        ufcf = ebit * (1 - sc["t"][i]) + r * lay["DA"][i] - r * sc["cx"][i] - r * .0028 - (r - rev) * .05
        ebitda = ebit + r * lay["DA"][i]
        pv += ufcf * (stub if i == 0 else 1) / (1 + w) ** (stub / 2 if i == 0 else stub + i - .5)
        rev = r
    tv = ufcf * (1 + tg) / (w - tg)
    pvtv = tv / (1 + w) ** (stub + 10)
    return dict(vps=(pv + pvtv - debt + cash) / sh, xm=tv / ebitda, tvp=pvtv / (pv + pvtv), rev36=rev, ebitda36=ebitda)


betas = {"D": .75, "E": .85, "F": 1.00}
facts = {"scen": {}, "weighted": {}, "pt": {}, "tsr": {}, "rating": {}, "wacc": {}, "ke": {}}
bad = 0
for name, sc in lay["scen"].items():
    blk = lay["blocks"][name]
    facts["scen"][name] = {}
    for col, b in betas.items():
        mine = dcf(sc, b)
        xl = S[f"{col}{blk['vps']}"].value
        ok = abs(mine["vps"] - xl) < 0.005
        bad += not ok
        facts["scen"][name][str(b)] = dict(vps=xl, up=xl / pnow - 1, xm=S[f"{col}{blk['xm']}"].value, tvp=S[f"{col}{blk['tvp']}"].value)
        print(f"{name:9s} beta {b:.2f}: excel ${xl:8.2f}  python ${mine['vps']:8.2f}  {'OK' if ok else 'MISMATCH'}  exit-x {mine['xm']:.1f}  TV% {mine['tvp']:.0%}")
W8 = lay["wr"]
w = {k: S[f"D{W8[k]}"].value for k in ("bear", "base", "buy")}
for col, b in betas.items():
    ke = rf + b * erp
    wvps = w["bear"] * dcf(lay["scen"]["Bear"], b)["vps"] + w["base"] * dcf(lay["scen"]["Base"], b)["vps"] + w["buy"] * dcf(lay["scen"]["Buy case"], b)["vps"]
    pt = wvps * (1 + ke) - dps
    tsr = (pt + dps) / pnow - 1
    upv = wvps / pnow - 1
    rating = "BUY" if upv >= thr else ("SELL" if upv <= -thr else "HOLD")
    o = lay["out"]
    xl = (S[f"{col}{o['wv']}"].value, S[f"{col}{o['pt']}"].value, S[f"{col}{o['tsr']}"].value, S[f"{col}{o['rating']}"].value)
    ok = abs(xl[0] - wvps) < .005 and abs(xl[1] - pt) < .005 and abs(xl[2] - tsr) < 1e-6 and xl[3] == rating
    bad += not ok
    facts["weighted"][str(b)], facts["pt"][str(b)], facts["tsr"][str(b)], facts["rating"][str(b)] = xl
    facts["wacc"][str(b)], facts["ke"][str(b)] = wacc(b), ke
    print(f"beta {b:.2f}: weighted ${xl[0]:.2f} (py {wvps:.2f}) PT ${xl[1]:.2f} (py {pt:.2f}) TSR {xl[2]:+.2%} {xl[3]}  {'OK' if ok else 'MISMATCH'}  WACC {wacc(b):.2%}")
# ---- sensitivity block: recompute every case independently
def dcfw(sc, w, g, wcp):
    rev = 41954; pv = 0
    for i in range(11):
        r = rev * (1 + sc["g"][i]); ebit = r * sc["m"][i]
        ufcf = ebit * (1 - sc["t"][i]) + r * lay["DA"][i] - r * sc["cx"][i] - r * .0028 - (r - rev) * wcp
        pv += ufcf * (stub if i == 0 else 1) / (1 + w) ** (stub / 2 if i == 0 else stub + i - .5)
        rev = r
    tv = ufcf * (1 + g) / (w - g)
    return (pv + tv / (1 + w) ** (stub + 10) - debt + cash) / sh


def wsum(w, g, wcp=.05):
    weights = {"Bear": S[f"D{W8['bear']}"].value, "Base": S[f"D{W8['base']}"].value, "Buy case": S[f"D{W8['buy']}"].value}
    return sum(wt * dcfw(lay["scen"][n], w, g, wcp) for n, wt in weights.items())


w75 = wacc(.75)
E0 = px0 * sh; we0 = E0 / (E0 + debt)
w_oct = we0 * (.0524 + .75 * erp) + (1 - we0) * .0619 * (1 - tm)
expect = {
    "Base (should equal the weighted value above)": wsum(w75, tg),
    "WACC -50bp": wsum(w75 - .005, tg), "WACC +50bp": wsum(w75 + .005, tg),
    "Perpetual growth, low case": wsum(w75, .02), "Perpetual growth, high case": wsum(w75, .03),
    "Working capital at the alternative %": wsum(w75, tg, .39),
    "Rates as of Oct 1, 2026 (first review)": wsum(w_oct, tg),
}
facts["sens"] = {}
for lab, row in lay["sens_rows"].items():
    xl = S[f"D{row}"].value
    ok = abs(xl - expect[lab]) < .005
    bad += not ok
    facts["sens"][lab] = xl
    print(f"sens {lab[:40]:40s} excel ${xl:8.2f}  python ${expect[lab]:8.2f}  {'OK' if ok else 'MISMATCH'}")

# ---- single-stage check: perpetual growth from FY2025
u26 = D["G24"].value
facts["gordon"] = {}
for lab, row in lay["gordon_rows"].items():
    w = wacc(1.0) if lab.startswith("Beta 1.00") else wacc(.75)
    ev = u26 * stub / (1 + w) ** (stub / 2) + u26 * (1 + tg) / (w - tg) / (1 + w) ** (stub - .5)
    mine = (ev - debt + cash) / sh
    xl = D[f"E{row}"].value
    ok = abs(mine - xl) < .005
    bad += not ok
    facts["gordon"][lab] = xl
    print(f"gordon {lab:40s} excel ${xl:8.2f}  python ${mine:8.2f}  {'OK' if ok else 'MISMATCH'}")

# ---- Pitch DCF tab: the 5-year DCF the deck shows. Recomputed from the base-case FY26-30 path and the python weighted value.
P = wv["Pitch DCF"]
bs = lay["scen"]["Base"]; rev = 41954; cf, per, ufs = [], [], []
for i in range(5):
    r = rev * (1 + bs["g"][i]); ebit = r * bs["m"][i]
    u = ebit * (1 - bs["t"][i]) + r * lay["DA"][i] - r * bs["cx"][i] - r * .0028 - (r - rev) * .05
    ufs.append(u); cf.append(u * (stub if i == 0 else 1)); per.append(stub / 2 if i == 0 else stub + i - .5)
    ebitda30, u30, rev = r * (bs["m"][i] + lay["DA"][i]), u, r
N30 = stub + 4
pvw = lambda w: sum(c / (1 + w) ** p for c, p in zip(cf, per))
w75, wv75 = wacc(.75), facts["weighted"]["0.75"]
pv5 = pvw(w75)
tv30 = (wv75 * sh + debt - cash - pv5) * (1 + w75) ** N30
g_star = (tv30 * w75 - u30) / (tv30 + u30)
gv = lambda w, g: (pvw(w) + u30 * (1 + g) / (w - g) / (1 + w) ** N30 - debt + cash) / sh
ke75 = rf + .75 * erp
pt5 = wv75 * (1 + ke75) - dps
tv_be = (pnow * (1 + thr) * sh + debt - cash - pv5) * (1 + w75) ** N30
mine = {"D25": pv5, "D26": tv30, "D27": g_star, "D28": tv30 / ebitda30, "D30": tv30 / (1 + w75) ** N30, "D31": pv5 + tv30 / (1 + w75) ** N30,
        "D37": wv75, "D41": pt5, "D45": wv75 / (1 + thr), "D46": (tv_be * w75 - u30) / (tv_be + u30), "I16": u30, "I8": ebitda30}
for k, lab in zip(("E50", "E51", "E52"), ("b85", "b100", "oct")):
    mine[k] = gv({"b85": wacc(.85), "b100": wacc(1.0), "oct": w_oct}[lab], g_star)
for r, w in zip((57, 58, 59), (w75 - .005, w75, w75 + .005)):
    for c, g in zip("EFG", (g_star - .005, g_star, g_star + .005)):
        mine[f"{c}{r}"] = gv(w, g)
pbad = 0
for k, v in mine.items():
    xl = P[k].value
    ok = abs(xl - v) < (1e-6 if abs(v) < 1 else .005)
    pbad += not ok
    if not ok:
        print(f"pitch {k}: excel {xl} python {v} MISMATCH")
pbad += P["D44"].value != ("BUY" if wv75 / pnow - 1 >= thr else "HOLD")
bad += pbad
print(f"pitch DCF: {len(mine) + 1} cells checked, mismatches {pbad}; value ${P['D37'].value:.2f} TV ${P['D26'].value:,.0f} = {P['D28'].value:.2f}x / {P['D27'].value:.2%}, "
      f"beta1.00 ${P['E51'].value:.2f}, Oct-1 ${P['E52'].value:.2f}, breakeven g {P['D46'].value:.2%}")
facts["pitch"] = {"rows": {f"{c}{r}": P[f"{c}{r}"].value for r in range(6, 21) for c in "DEFGHI" if P[f"{c}{r}"].value is not None},
                  "val": {r: P[f"D{r}"].value for r in range(23, 47)},
                  "alt": {P[f"B{r}"].value: [P[f"D{r}"].value, P[f"E{r}"].value, P[f"F{r}"].value] for r in (50, 51, 52)},
                  "grid": {"wacc": [P[f"D{r}"].value for r in (57, 58, 59)], "g": [P[f"{c}56"].value for c in "EFG"],
                           "v": [[P[f"{c}{r}"].value for c in "EFG"] for r in (57, 58, 59)]},
                  "checks": [P[f"D{r}"].value for r in range(61, 66)]}

summ = {M[f"B{r}"].value: M[f"C{r}"].value for r in range(6, 30) if M[f"B{r}"].value}
vt = {M[f"B{r}"].value: [M[f"{c}{r}"].value for c in "CDEF"] for r in range(33, 39)}
facts["summary"], facts["valtable"] = summ, vt
facts["dcf5"] = dict(perp=D["D58"].value, exit=D["E58"].value, wacc=D["D43"].value, impl_g=D["E63"].value, impl_x=D["D62"].value,
                     tvp_p=D["D61"].value, tvp_x=D["E61"].value, per_wacc_pt=X["D25"].value,
                     perp_g2=X["F12"].value, perp_g3=X["F14"].value, exit135=X["F20"].value, exit155=X["F22"].value,
                     perp_w_lo=X["E13"].value, perp_w_hi=X["G13"].value, exit_w_lo=X["E21"].value, exit_w_hi=X["G21"].value)
facts["street"] = {W[f"B{r}"].value: W[f"D{r}"].value for r in list(range(5, 13)) + list(range(30, 44)) if W[f"B{r}"].value}
facts["pnow"], facts["px0"], facts["dps"] = pnow, px0, dps
for k, v in summ.items():
    print(f"  {k}: {v}")
for k, v in vt.items():
    print(f"  {k}: " + ", ".join(f"{x:.2f}" if isinstance(x, (int, float)) else str(x) for x in v))
json.dump(facts, open(SCR + "/out/facts.json", "w"), indent=1, default=str)
print("MISMATCHES:", bad)
