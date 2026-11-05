"""Presentation workbook for the NOC pitch: Summary + 11-year Scenarios + Sources + Notes on top of the audited street model."""
import sys, copy
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter as L

SCR = sys.argv[1]
SRC = SCR + "/out/NOC_DCF_v1_street_2026-11-04.xlsx"
OUT = SCR + "/out/NOC_Valuation_Pitch_2026-11-04.xlsx"
wb = openpyxl.load_workbook(SRC)

NAVY, GREY, LIGHT, GREENF, YEL = "1F3864", "595959", "F2F2F2", "E2EFDA", "FFF2CC"
BLUE, GREENT = "0000FF", "008000"
F = lambda **k: Font(name="Arial", size=k.pop("size", 10), **k)
thin = Side(style="thin", color="BFBFBF")
BOX = Border(top=thin, bottom=thin, left=thin, right=thin)
USD, USD0, PCT, MULT, MM = '$#,##0.00;($#,##0.00);-', '$#,##0;($#,##0);-', '0.0%;(0.0%);-', '0.0"x"', '#,##0;(#,##0);-'


def put(ws, ref, v, fmt=None, font=None, fill=None, align=None, border=None):
    c = ws[ref]
    c.value = v
    if fmt: c.number_format = fmt
    c.font = font or F()
    if fill: c.fill = PatternFill("solid", fgColor=fill)
    if align: c.alignment = align
    if border: c.border = border
    return c


def inp(ws, ref, v, fmt):
    return put(ws, ref, v, fmt, F(color=BLUE), YEL)


def band(ws, row, text, c1="B", c2="G"):
    for col in range(openpyxl.utils.column_index_from_string(c1), openpyxl.utils.column_index_from_string(c2) + 1):
        ws.cell(row=row, column=col).fill = PatternFill("solid", fgColor=NAVY)
    put(ws, f"{c1}{row}", text, font=F(bold=True, color="FFFFFF"), fill=NAVY)


# ------------------------------------------------------------------ Street: market data block
W = wb["Street"]
band(W, 28, "Market data and company guidance (typed, sourced)", "B", "H")
rows_md = [
    (30, "Current share price (4 Nov 2026 close)", 525.35, USD, "Yahoo chart data, verified 2026-11-04. 3 Nov close $550.30 is the model's valuation-date price"),
    (31, "Next-12-month dividends per share", 10.07, USD, "UBS FY27E DPS, 21 Oct 2026 note"),
    (32, "FY26 adjusted EPS guidance, midpoint", 29.55, USD, "NOC guide $29.35-29.75, per Barclays 21 Oct 2026"),
    (33, "FY26 free cash flow guidance, midpoint ($mm)", 3300, MM, "NOC guide $3.1-3.5bn, per Barclays 21 Oct 2026"),
    (34, "FY27 free cash flow guidance, midpoint ($mm)", 3500, MM, "NOC guide $3.3-3.7bn, per Barclays 21 Oct 2026"),
    (35, "Backlog, end of Q3 2026 ($bn)", 109.6, '$#,##0.0', "Cestrian 20 Oct 2026 ($110bn per Deutsche Bank)"),
    (36, "Q3 2026 book-to-bill", 1.5, MULT, "Wells Fargo and Deutsche Bank, 20-21 Oct 2026"),
    (37, "52-week low", 470.06, USD, "Barclays 21 Oct 2026"),
    (38, "52-week high", 774.00, USD, "Barclays 21 Oct 2026"),
    (39, "Pension plan assets, noncurrent, FY25 ($mm)", 3167, MM, "SEC XBRL DefinedBenefitPlanAssetsForPlanBenefitsNoncurrent, 2025-12-31"),
    (40, "Pension and OPEB liabilities, noncurrent, FY25 ($mm)", 1110, MM, "SEC XBRL PensionAndOtherPostretirementDefinedBenefitPlansLiabilitiesNoncurrent, 2025-12-31"),
    (41, "Operating lease liability, FY25 ($mm)", 2188, MM, "SEC XBRL OperatingLeaseLiability, 2025-12-31 (lease cost already sits in EBIT)"),
    (42, "Share repurchases, 9M 2026 ($mm)", 68, MM, "SEC XBRL PaymentsForRepurchaseOfCommonStock, 9M to 2026-09-30 (FY25: $1,624mm)"),
]
for r, lab, v, fmt, src in rows_md:
    put(W, f"B{r}", lab)
    inp(W, f"D{r}", v, fmt)
    put(W, f"G{r}", src, font=F(color=GREY, size=9))
for r, lab, v, src in (
        (44, "Non-cash working capital, FY19 ($mm)", 115, "SEC XBRL: (AssetsCurrent - cash) - (LiabilitiesCurrent - LongTermDebtCurrent), 2019-12-31"),
        (45, "Non-cash working capital, FY25 ($mm)", -2464, "Same definition, 2025-12-31 (customer advances rose $2.24bn to $4.09bn over FY19-25)"),
        (46, "Revenue, FY19 ($mm)", 33841, "SEC XBRL Revenues, FY2019")):
    put(W, f"B{r}", lab); inp(W, f"D{r}", v, MM); put(W, f"G{r}", src, font=F(color=GREY, size=9))
put(W, "B47", "Change in working capital / change in revenue, FY19-25")
put(W, "D47", "=(D45-D44)/(Inputs!$F$6-D46)", PCT)
put(W, "G47", "Negative = growth released cash. The model assumes a 5% investment instead: conservative vs history", font=F(color=GREY, size=9))
put(W, "B43", "Net pension surplus, after 21% tax ($/share)")
put(W, "D43", "=(D39-D40)*(1-Inputs!$D$28)/Inputs!$D$19", USD)
put(W, "G43", "Excluded from the equity bridge on purpose: leaving it out is the conservative choice", font=F(color=GREY, size=9))

# ------------------------------------------------------------------ Scenarios (11-year, formula-driven)
S = wb.create_sheet("Scenarios")
YRS = [f"FY{y}E" for y in range(2026, 2037)]
COLS = [L(4 + i) for i in range(11)]  # D..N
put(S, "B1", "Scenarios: 11-year DCF, three cases x three betas", font=F(bold=True, size=14, color=NAVY))
put(S, "B2", "Blue on yellow = typed assumption (source in column P). Black = formula. Green = link to another tab. "
             "Explicit years FY26-FY36, mid-year discounting, terminal value at the end of FY36.", font=F(color=GREY, size=9))
band(S, 4, "Discount rate and market inputs", "B", "P")
for c, h in zip("DEF", ["Beta 0.75", "Beta 0.85", "Beta 1.00"]):
    put(S, f"{c}5", h, font=F(bold=True), align=Alignment(horizontal="right"))
put(S, "B6", "Equity beta"); [inp(S, f"{c}6", b, '0.00') for c, b in zip("DEF", (0.75, 0.85, 1.00))]
put(S, "P6", "0.75 = Infront Analytics NOC beta 0.62 (vs DJIA), Blume-adjusted (0.67 x raw + 0.33). 0.85 = JARVIS midpoint. "
             "1.00 = Damodaran Jan-2026 Aerospace/Defense, relevered at NOC D/E", font=F(color=GREY, size=9))
put(S, "B7", "Cost of equity (CAPM)")
put(S, "B8", "WACC (market-value weights from the DCF tab)")
for c in "DEF":
    put(S, f"{c}7", f"=Inputs!$D$24+{c}6*Inputs!$D$25", '0.00%', F(color=GREENT))
    put(S, f"{c}8", f"=DCF!$D$41*{c}7+DCF!$D$42*DCF!$D$38", '0.00%', F(color=GREENT))
put(S, "B9", "Fraction of FY26 after the valuation date"); put(S, "D9", "=DCF!$D$29", '0.00', F(color=GREENT))
put(S, "B10", "Perpetual growth after FY36"); put(S, "D10", "=Inputs!$D$40", '0.0%', F(color=GREENT))
put(S, "B11", "Current share price"); put(S, "D11", "=Street!$D$30", USD, F(color=GREENT))
put(S, "B12", "Next-12-month dividends per share"); put(S, "D12", "=Street!$D$31", USD, F(color=GREENT))
put(S, "B13", "Rating band: intrinsic value vs current price"); inp(S, "D13", 0.10, PCT)
put(S, "P13", "JARVIS rule: BUY if intrinsic value is 10%+ above price, SELL if 10%+ below, else HOLD. Mirrors the +/-10% bands "
              "sell-side ratings use (Wells Fargo Overweight = 10%+ TSR)", font=F(color=GREY, size=9))

HR = 15
put(S, f"B{HR}", "Line", font=F(bold=True)); put(S, f"C{HR}", "Units", font=F(bold=True)); put(S, f"P{HR}", "Notes / Source", font=F(bold=True))
for c, y in zip(COLS, YRS):
    put(S, f"{c}{HR}", y, font=F(bold=True), align=Alignment(horizontal="right"))
put(S, f"B{HR + 1}", "Year index"); put(S, f"B{HR + 2}", "Discount period (mid-year)"); put(S, f"B{HR + 3}", "Share of year's cash flow counted")
for i, c in enumerate(COLS):
    put(S, f"{c}{HR + 1}", 0 if i == 0 else f"={COLS[i - 1]}{HR + 1}+1", '0')
    put(S, f"{c}{HR + 2}", f"=IF({c}{HR + 1}=0,$D$9*0.5,$D$9+{c}{HR + 1}-0.5)", '0.00')
    put(S, f"{c}{HR + 3}", f"=IF({c}{HR + 1}=0,$D$9,1)", '0.00')


def fade(a, b, k):
    return [a + (b - a) * (i + 1) / k for i in range(k)]


G5 = [.0488, .06, .0706, .0824, .0706]; M5 = [.1075, .1082, .1096, .1121, .1148]
DA = [.035, .035, .036, .036, .037] + [.037] * 6
T5 = [.134, .161, .160, .17, .175]; CX5 = [.042, .045, .045, .042, .04]
r6 = lambda xs: [round(x, 6) for x in xs]
SCEN = {
    "Bear": dict(
        g=r6([.0488, .06, .05, .04, .035] + fade(.035, .025, 5) + [.025]),
        m=r6([.1075, .1082, .1082, .1082, .1082] + [.1082] * 6),
        cx=r6(CX5 + fade(.04, .038, 5) + [.038]), t=r6(T5 + fade(.175, .21, 5) + [.21]),
        note="Budget slows after FY27 (Barclays' view): FY28-30 growth 5.0/4.0/3.5%, fades to 2.5% by FY35. Margin flat at FY27's 10.8%. Tax rises to 21% by FY35"),
    "Base": dict(
        g=r6(G5 + fade(.0706, .025, 5) + [.025]),
        m=r6(M5 + [M5[-1] + .0015 * (i + 1) for i in range(5)] + [M5[-1] + .0015 * 5]),
        cx=r6(CX5 + fade(.04, .038, 5) + [.038]), t=r6(T5 + fade(.175, .19, 5) + [.19]),
        note="FY26-30 from the Inputs tab (guidance, JPM, UBS). FY31-35 growth fades linearly to 2.5%; margin +15bp/yr (UBS models ~+20bp/yr to FY30); capex eases to 3.8%; tax drifts to 19%"),
    "Buy case": dict(
        g=r6(G5 + [.06, .06] + fade(.06, .025, 4)),
        m=r6(M5 + [M5[-1] + .0015 * (i + 1) for i in range(6)]),
        cx=r6(CX5 + fade(.04, .038, 6)), t=r6(T5 + fade(.175, .19, 6)),
        note="As Base, but 6% growth held through FY32 (B-21 capacity +25%, Sentinel to IOC early 2030s, NATO 5% by 2035, FY27 request +28% discretionary), then fades to 2.5% by FY36"),
}
blocks = {}
frows = {}
r = HR + 5
for name, sc in SCEN.items():
    band(S, r, f"{name} case", "B", "P")
    put(S, f"P{r + 1}", sc["note"], font=F(color=GREY, size=9), align=Alignment(wrap_text=True, vertical="top"))
    rows = dict(g=r + 1, m=r + 2, da=r + 3, cx=r + 4, t=r + 5, rev=r + 6, ebit=r + 7, nopat=r + 8, dna=r + 9, cap=r + 10,
                sbc=r + 11, wc=r + 12, fcf=r + 13, ebitda=r + 14, pv1=r + 15, pv2=r + 16, pv3=r + 17)
    frows[name] = rows
    labels = [("g", "Revenue growth", "%"), ("m", "EBIT margin", "% rev"), ("da", "D&A", "% rev"), ("cx", "Capex", "% rev"),
              ("t", "Tax rate on EBIT", "%"), ("rev", "Revenue", "$mm"), ("ebit", "EBIT", "$mm"), ("nopat", "NOPAT", "$mm"),
              ("dna", "Plus: D&A", "$mm"), ("cap", "Less: capex", "$mm"), ("sbc", "Less: stock-based compensation", "$mm"),
              ("wc", "Less: increase in working capital", "$mm"), ("fcf", "Unlevered free cash flow", "$mm"),
              ("ebitda", "EBITDA", "$mm"), ("pv1", "PV of cash flow at beta 0.75", "$mm"), ("pv2", "PV of cash flow at beta 0.85", "$mm"),
              ("pv3", "PV of cash flow at beta 1.00", "$mm")]
    for k, lab, u in labels:
        put(S, f"B{rows[k]}", lab, font=F(bold=(k == "fcf")))
        put(S, f"C{rows[k]}", u, font=F(color=GREY))
    for i, c in enumerate(COLS):
        prev = "Inputs!$F$6" if i == 0 else f"{COLS[i - 1]}{rows['rev']}"
        inp(S, f"{c}{rows['g']}", sc["g"][i], PCT)
        inp(S, f"{c}{rows['m']}", sc["m"][i], '0.00%')
        inp(S, f"{c}{rows['da']}", DA[i], PCT)
        inp(S, f"{c}{rows['cx']}", sc["cx"][i], '0.00%')
        inp(S, f"{c}{rows['t']}", sc["t"][i], PCT)
        put(S, f"{c}{rows['rev']}", f"={prev}*(1+{c}{rows['g']})", MM)
        put(S, f"{c}{rows['ebit']}", f"={c}{rows['rev']}*{c}{rows['m']}", MM)
        put(S, f"{c}{rows['nopat']}", f"={c}{rows['ebit']}*(1-{c}{rows['t']})", MM)
        put(S, f"{c}{rows['dna']}", f"={c}{rows['rev']}*{c}{rows['da']}", MM)
        put(S, f"{c}{rows['cap']}", f"=-{c}{rows['rev']}*{c}{rows['cx']}", MM)
        put(S, f"{c}{rows['sbc']}", f"=-{c}{rows['rev']}*Inputs!$K$35", MM)
        put(S, f"{c}{rows['wc']}", f"=-({c}{rows['rev']}-{prev})*Inputs!$K$36", MM)
        put(S, f"{c}{rows['fcf']}", f"={c}{rows['nopat']}+{c}{rows['dna']}+{c}{rows['cap']}+{c}{rows['sbc']}+{c}{rows['wc']}", MM, F(bold=True))
        put(S, f"{c}{rows['ebitda']}", f"={c}{rows['ebit']}+{c}{rows['dna']}", MM)
        for k, wcol in (("pv1", "D"), ("pv2", "E"), ("pv3", "F")):
            put(S, f"{c}{rows[k]}", f"={c}{rows['fcf']}*{c}${HR + 3}/(1+${wcol}$8)^{c}${HR + 2}", MM)
    put(S, f"P{rows['sbc']}", "SBC at the FY30 rate on the Inputs tab (0.28% of revenue), treated as a cash cost", font=F(color=GREY, size=9))
    put(S, f"P{rows['wc']}", "Working capital at 5% of the revenue increase (Inputs tab, FY30)", font=F(color=GREY, size=9))
    # valuation table
    v = r + 19
    for c, h in zip("DEF", ["Beta 0.75", "Beta 0.85", "Beta 1.00"]):
        put(S, f"{c}{v}", h, font=F(bold=True), align=Alignment(horizontal="right"))
    vt = dict(spv=v + 1, tv=v + 2, pvtv=v + 3, ev=v + 4, debt=v + 5, cash=v + 6, eq=v + 7, vps=v + 8, up=v + 9, xm=v + 10, tvp=v + 11)
    vlab = [("spv", "Sum of PV of FY26-36 cash flows", MM), ("tv", "Terminal value at end of FY36", MM), ("pvtv", "PV of terminal value", MM),
            ("ev", "Enterprise value", MM), ("debt", "Less: debt", MM), ("cash", "Plus: cash", MM), ("eq", "Equity value", MM),
            ("vps", "Value per share", USD), ("up", "Upside vs current price", PCT), ("xm", "Implied EV/EBITDA on FY36 (terminal)", MULT),
            ("tvp", "Terminal value as % of EV", PCT)]
    for k, lab, fmt in vlab:
        put(S, f"B{vt[k]}", lab, font=F(bold=(k == "vps")))
    for c, pvk in zip("DEF", ("pv1", "pv2", "pv3")):
        put(S, f"{c}{vt['spv']}", f"=SUM(D{rows[pvk]}:N{rows[pvk]})", MM)
        put(S, f"{c}{vt['tv']}", f"=$N{rows['fcf']}*(1+$D$10)/({c}$8-$D$10)", MM)
        put(S, f"{c}{vt['pvtv']}", f"={c}{vt['tv']}/(1+{c}$8)^($D$9+$N${HR + 1})", MM)
        put(S, f"{c}{vt['ev']}", f"={c}{vt['spv']}+{c}{vt['pvtv']}", MM)
        put(S, f"{c}{vt['debt']}", "=-Inputs!$D$20", MM, F(color=GREENT))
        put(S, f"{c}{vt['cash']}", "=Inputs!$D$21", MM, F(color=GREENT))
        put(S, f"{c}{vt['eq']}", f"={c}{vt['ev']}+{c}{vt['debt']}+{c}{vt['cash']}", MM)
        put(S, f"{c}{vt['vps']}", f"={c}{vt['eq']}/Inputs!$D$19", USD, F(bold=True))
        put(S, f"{c}{vt['up']}", f"={c}{vt['vps']}/$D$11-1", PCT)
        put(S, f"{c}{vt['xm']}", f"={c}{vt['tv']}/$N{rows['ebitda']}", MULT)
        put(S, f"{c}{vt['tvp']}", f"={c}{vt['pvtv']}/{c}{vt['ev']}", PCT)
    put(S, f"P{vt['tv']}", "Terminal value is discounted from the END of FY36", font=F(color=GREY, size=9))
    put(S, f"P{vt['xm']}", "Below NOC's current ~13.5-14x: the value does not lean on multiple expansion", font=F(color=GREY, size=9))
    blocks[name] = vt
    r = v + 13

band(S, r, "Probability-weighted value and rating", "B", "P")
wr = dict(bear=r + 1, base=r + 2, buy=r + 3, chk=r + 4)
put(S, f"B{wr['bear']}", "Weight: Bear"); inp(S, f"D{wr['bear']}", .25, PCT)
put(S, f"B{wr['base']}", "Weight: Base"); inp(S, f"D{wr['base']}", .50, PCT)
put(S, f"B{wr['buy']}", "Weight: Buy case"); inp(S, f"D{wr['buy']}", .25, PCT)
put(S, f"P{wr['bear']}", "JARVIS judgment: base case twice as likely as either tail", font=F(color=GREY, size=9))
put(S, f"B{wr['chk']}", "check: weights sum to 100% (should be 0)"); put(S, f"D{wr['chk']}", f"=ROUND(D{wr['bear']}+D{wr['base']}+D{wr['buy']}-1,6)", PCT)
h = r + 6
for c, hh in zip("DEF", ["Beta 0.75", "Beta 0.85", "Beta 1.00"]):
    put(S, f"{c}{h}", hh, font=F(bold=True), align=Alignment(horizontal="right"))
out = dict(wv=h + 1, up=h + 2, pt=h + 3, ptup=h + 4, tsr=h + 5, rating=h + 6)
olab = [("wv", "Probability-weighted value per share", USD), ("up", "Upside vs current price", PCT),
        ("pt", "12-month price target (value x (1 + cost of equity) - next-12m dividends)", USD), ("ptup", "Upside to 12-month target", PCT),
        ("tsr", "Expected 12-month total return (incl. dividends)", PCT), ("rating", "Rating (BUY if intrinsic upside >= +10%; SELL if <= -10%; else HOLD)", None)]
for k, lab, fmt in olab:
    put(S, f"B{out[k]}", lab, font=F(bold=(k in ("pt", "rating"))))
bb, bm, bu = blocks["Bear"], blocks["Base"], blocks["Buy case"]
for c in "DEF":
    put(S, f"{c}{out['wv']}", f"=$D${wr['bear']}*{c}{bb['vps']}+$D${wr['base']}*{c}{bm['vps']}+$D${wr['buy']}*{c}{bu['vps']}", USD, F(bold=True))
    put(S, f"{c}{out['up']}", f"={c}{out['wv']}/$D$11-1", PCT)
    put(S, f"{c}{out['pt']}", f"={c}{out['wv']}*(1+{c}$7)-$D$12", USD, F(bold=True))
    put(S, f"{c}{out['ptup']}", f"={c}{out['pt']}/$D$11-1", PCT)
    put(S, f"{c}{out['tsr']}", f"=({c}{out['pt']}+$D$12)/$D$11-1", PCT)
    put(S, f"{c}{out['rating']}", f'=IF({c}{out["up"]}>=$D$13,"BUY",IF({c}{out["up"]}<=-$D$13,"SELL","HOLD"))', None, F(bold=True), align=Alignment(horizontal="right"))
# ---- sensitivity of the probability-weighted value (beta 0.75), live formulas: every case re-runs all three scenarios
sr = h + 9
band(S, sr, "Sensitivity of the probability-weighted value (beta 0.75)", "B", "P")
si = dict(shift=sr + 1, glo=sr + 2, ghi=sr + 3, wcalt=sr + 4, rf_oct=sr + 5, kd_oct=sr + 6, w_oct=sr + 7)
for k, lab, v, fmt, note in (
        ("shift", "WACC shift", 0.005, '0.00%', "+/- 50bp"),
        ("glo", "Perpetual growth, low case", 0.02, '0.0%', ""),
        ("ghi", "Perpetual growth, high case", 0.03, '0.0%', ""),
        ("wcalt", "Working-capital investment, alternative (% of revenue increase)", 0.39, '0.0%', "FY24-25 cash-flow average; see Inputs M36"),
        ("rf_oct", "10-year Treasury on Oct 1, 2026 (first-review date)", 0.0524, '0.00%', "FRED DGS10, 2026-10-01"),
        ("kd_oct", "BBB yield on Oct 1, 2026", 0.0619, '0.00%', "FRED BAMLC0A4CBBBEY, 2026-10-01")):
    put(S, f"B{si[k]}", lab); inp(S, f"D{si[k]}", v, fmt)
    if note:
        put(S, f"P{si[k]}", note, font=F(color=GREY, size=9))
put(S, f"B{si['w_oct']}", "WACC at Oct 1 rates (beta 0.75, same weights)")
put(S, f"D{si['w_oct']}", f"=DCF!$D$41*($D${si['rf_oct']}+$D$6*Inputs!$D$25)+DCF!$D$42*$D${si['kd_oct']}*(1-Inputs!$D$28)", '0.00%')
STUB, NIDX = "$D$9", f"$N${HR + 1}"
PER, FRAC = f"$D${HR + 2}:$N${HR + 2}", f"$D${HR + 3}:$N${HR + 3}"


def vps(name, w, g, kmult):
    fr = frows[name]
    fcf = f"($D${fr['fcf']}:$N${fr['fcf']}+$D${fr['wc']}:$N${fr['wc']}*{kmult})"
    last = f"($N${fr['fcf']}+$N${fr['wc']}*{kmult})"
    return (f"((SUMPRODUCT({fcf},{FRAC},1/(1+{w})^{PER})+{last}*(1+{g})/({w}-{g})/(1+{w})^({STUB}+{NIDX})"
            f"-Inputs!$D$20+Inputs!$D$21)/Inputs!$D$19)")


def wtd(w, g, kmult="0"):
    return (f"=$D${wr['bear']}*{vps('Bear', w, g, kmult)}+$D${wr['base']}*{vps('Base', w, g, kmult)}"
            f"+$D${wr['buy']}*{vps('Buy case', w, g, kmult)}")


sh_ = sr + 9
for c, hh in zip("BCDE", ["Case", "WACC", "Weighted value", "vs. current price"]):
    put(S, f"{c}{sh_}", hh, font=F(bold=True))
KW = f"($D${si['wcalt']}/Inputs!$K$36-1)"
cases = [
    ("Base (should equal the weighted value above)", "$D$8", "$D$10", "0"),
    ("WACC -50bp", f"($D$8-$D${si['shift']})", "$D$10", "0"),
    ("WACC +50bp", f"($D$8+$D${si['shift']})", "$D$10", "0"),
    ("Perpetual growth, low case", "$D$8", f"$D${si['glo']}", "0"),
    ("Perpetual growth, high case", "$D$8", f"$D${si['ghi']}", "0"),
    ("Working capital at the alternative %", "$D$8", "$D$10", KW),
    ("Rates as of Oct 1, 2026 (first review)", f"$D${si['w_oct']}", "$D$10", "0"),
]
sens_rows = {}
for i, (lab, w, g, k) in enumerate(cases, start=sh_ + 1):
    put(S, f"B{i}", lab)
    put(S, f"C{i}", f"={w}", '0.00%')
    put(S, f"D{i}", wtd(w, g, k), USD, F(bold=(i == sh_ + 1)))
    put(S, f"E{i}", f"=D{i}/$D$11-1", PCT)
    sens_rows[lab] = i
chk = sh_ + len(cases) + 1
put(S, f"B{chk}", "check: base case equals the weighted value (should be 0)")
put(S, f"D{chk}", f"=ROUND(D{sh_ + 1}-D{out['wv']},6)", USD)

for col, wd in {"A": 2, "B": 62, "C": 8, "P": 95}.items():
    S.column_dimensions[col].width = wd
for c in COLS:
    S.column_dimensions[c].width = 11
S.freeze_panes = "D16"

# ------------------------------------------------------------------ DCF tab: bridge from the 5-year DCF to the 11-year scenarios (live)
DC = wb["DCF"]
b0 = 67
band(DC, b0, "Bridge: 5-year DCF to the 11-year scenario value (same FY26-30 cash flows)", "B", "M")
for c, hh in zip("BCDEFG", ["Step", "WACC", "Terminal value at end-FY30 ($mm)", "Value per share", "Implied exit multiple (x FY30 EBITDA)",
                            "Implied perpetual growth"]):
    put(DC, f"{c}{b0 + 1}", hh, font=F(bold=True))
W1, W75 = "$D$43", "Scenarios!$D$8"
N_, U30, E30, G_, EXITM = "$D$50", "$K$24", "$K$25", "Inputs!$D$40", "Inputs!$D$41"
BR = "-Inputs!$D$20+Inputs!$D$21"
pv5 = lambda w: f"SUMPRODUCT($G$31:$K$31,1/(1+{w})^$G$32:$K$32)"
fb = frows["Base"]
idx = f"Scenarios!$I${HR + 1}:$N${HR + 1}"
tv30_base = (f"SUMPRODUCT(Scenarios!$I${fb['fcf']}:$N${fb['fcf']},1/(1+{W75})^({idx}-($K$30+0.5)))"
             f"+Scenarios!$D${blocks['Base']['tv']}/(1+{W75})^(Scenarios!$N${HR + 1}-$K$30)")
steps = [
    ("1. 5-year DCF as built, perpetuity growth (beta 1.00)", W1, f"{U30}*(1+{G_})/({W1}-{G_})", "Matches DCF!D58"),
    ("1. 5-year DCF as built, exit multiple (beta 1.00)", W1, f"{E30}*{EXITM}", "Matches DCF!E58"),
    ("2. Same, discount rate at beta 0.75: perpetuity growth", W75, f"{U30}*(1+{G_})/({W75}-{G_})", "Only the WACC changes"),
    ("2. Same, discount rate at beta 0.75: exit multiple", W75, f"{E30}*{EXITM}", "Only the WACC changes"),
    ("3. Terminal value = 11-year Base's FY31-36 cash flows + FY36 terminal value", W75, tv30_base, "Equals the 11-year Base scenario"),
    ("4. Add the bear (25%) and buy-case (25%) paths: probability-weighted", W75,
     f"(Scenarios!$D${out['wv']}*Inputs!$D$19+Inputs!$D$20-Inputs!$D$21-{pv5(W75)})*(1+{W75})^{N_}", "Equals the 11-year weighted value"),
]
brow = {}
for i, (lab, w, tv, note) in enumerate(steps, start=b0 + 2):
    put(DC, f"B{i}", lab, font=F(bold=i >= b0 + 6))
    put(DC, f"C{i}", f"={w}", '0.00%')
    put(DC, f"D{i}", f"={tv}", MM)
    put(DC, f"E{i}", f"=({pv5(w)}+D{i}/(1+C{i})^{N_}{BR})/Inputs!$D$19", USD, F(bold=i >= b0 + 6))
    put(DC, f"F{i}", f"=D{i}/{E30}", MULT)
    put(DC, f"G{i}", f"=(D{i}*C{i}-{U30})/(D{i}+{U30})", '0.00%')
    put(DC, f"M{i}", note, font=F(color=GREY, size=9))
    brow[i - b0 - 1] = i
c0 = b0 + 9
for j, (lab, f) in enumerate((
        ("check: step 1 perpetuity equals DCF!D58 (should be 0)", f"=ROUND(E{brow[1]}-$D$58,6)"),
        ("check: step 1 exit multiple equals DCF!E58 (should be 0)", f"=ROUND(E{brow[2]}-$E$58,6)"),
        ("check: step 3 equals the 11-year Base value (should be 0)", f"=ROUND(E{brow[5]}-Scenarios!$D${blocks['Base']['vps']},6)"),
        ("check: step 4 equals the 11-year weighted value (should be 0)", f"=ROUND(E{brow[6]}-Scenarios!$D${out['wv']},6)"))):
    put(DC, f"B{c0 + j}", lab)
    put(DC, f"E{c0 + j}", f, USD)
put(DC, f"B{c0 + 5}", "Reading it: the 11-year scenarios are equivalent to a 5-year DCF at the beta-0.75 WACC with a terminal value of the implied multiple "
                      "and growth shown in step 4. The rest of the gap to the as-built 5-year DCF is the discount rate (step 2).", font=F(color=GREY, size=9))

# ---- separate check: perpetual growth starting after FY2025 (single stage, no FY26-30 forecast)
g0 = c0 + 7
band(DC, g0, "Check: perpetual growth from FY2025 (single stage, no FY26-30 forecast)", "B", "M")
for c, hh in zip("BCDEFG", ["Case", "WACC", "Enterprise value ($mm)", "Value per share", "EV / FY26E EBITDA", "Perpetual growth"]):
    put(DC, f"{c}{g0 + 1}", hh, font=F(bold=True))
U26, STB = "$G$24", "$D$29"
gordon_rows = {}
for j, (lab, w) in enumerate((("Beta 1.00 (as-built WACC)", W1), ("Beta 0.75 (the recommendation's WACC)", W75)), start=g0 + 2):
    put(DC, f"B{j}", lab)
    put(DC, f"C{j}", f"={w}", '0.00%')
    put(DC, f"G{j}", f"={G_}", '0.0%')
    put(DC, f"D{j}", f"={U26}*{STB}/(1+C{j})^({STB}*0.5)+{U26}*(1+G{j})/(C{j}-G{j})/(1+C{j})^({STB}-0.5)", MM)
    put(DC, f"E{j}", f"=(D{j}{BR})/Inputs!$D$19", USD, F(bold=True))
    put(DC, f"F{j}", f"=D{j}/$G$25", MULT)
    gordon_rows[lab] = j
put(DC, f"B{g0 + 5}", "FY26E unlevered FCF grows at the perpetual rate from FY2027; only the part of FY26 after the valuation date is counted. "
                      "It ignores the FY27-30 ramp, so treat it as a floor-type check, not a target.", font=F(color=GREY, size=9))

# ------------------------------------------------------------------ Summary
M = wb.create_sheet("Summary", 0)
put(M, "B2", "Northrop Grumman (NYSE: NOC)", font=F(bold=True, size=20, color=NAVY))
put(M, "B3", "Equity valuation and recommendation. Model inputs as of the 3 Nov 2026 close; upside measured against the 4 Nov 2026 close. $ per share unless noted.",
    font=F(color=GREY, size=9))
band(M, 5, "Recommendation", "B", "C")
D75 = "D"  # beta 0.75 column on Scenarios
rec = [
    (6, "Rating (rule: BUY if intrinsic value >= 10% above price)", f"=Scenarios!{D75}{out['rating']}", None),
    (7, "12-month price target", f"=Scenarios!{D75}{out['pt']}", USD),
    (8, "Intrinsic value today (probability-weighted, beta 0.75)", f"=Scenarios!{D75}{out['wv']}", USD),
    (9, "Current share price (4 Nov 2026)", "=Scenarios!$D$11", USD),
    (10, "Upside to 12-month target", f"=Scenarios!{D75}{out['ptup']}", PCT),
    (11, "Expected 12-month total return (incl. dividends)", f"=Scenarios!{D75}{out['tsr']}", PCT),
    (12, "Bear-case value (beta 0.75)", f"=Scenarios!{D75}{bb['vps']}", USD),
    (13, "Downside to bear case", f"=C12/C9-1", PCT),
    (14, "Reward / risk (target upside / bear downside)", "=(C7-C9)/(C9-C12)", MULT),
]
for rr, lab, f, fmt in rec:
    put(M, f"B{rr}", lab, border=BOX)
    put(M, f"C{rr}", f, fmt, F(bold=(rr in (6, 7)), color=(GREENT if rr != 6 else "FFFFFF"), size=(12 if rr in (6, 7) else 10)),
        fill=("00703C" if rr == 6 else None), align=Alignment(horizontal="right"), border=BOX)

band(M, 16, "Key metrics", "B", "C")
km = [
    (17, "Market capitalisation ($mm)", "=C9*Inputs!$D$19", MM),
    (18, "Net debt ($mm)", "=Inputs!$D$20-Inputs!$D$21", MM),
    (19, "Enterprise value ($mm)", "=C17+C18", MM),
    (20, "EV / FY26E EBITDA (model)", "=C19/DCF!$G$25", MULT),
    (21, "P/E on FY26 EPS guidance midpoint", "=C9/Street!$D$32", MULT),
    (22, "FCF yield on FY26 guidance midpoint", "=Street!$D$33/C17", PCT),
    (23, "Dividend yield (next 12 months)", "=Scenarios!$D$12/C9", PCT),
    (24, "Backlog, Q3 2026 ($bn)", "=Street!$D$35", '$#,##0.0'),
    (25, "Backlog / FY26E revenue", "=C24*1000/DCF!$G$15", MULT),
    (26, "Price vs 52-week high", "=C9/Street!$D$38-1", PCT),
    (27, "WACC at beta 0.75 / 1.00", '=TEXT(Scenarios!$D$8,"0.00%")&" / "&TEXT(Scenarios!$F$8,"0.00%")', None),
    (28, "Broker price targets: median (6 brokers)", "=Street!$D$11", USD),
    (29, "Net pension surplus after tax, not in the bridge", "=Street!$D$43", USD),
]
for rr, lab, f, fmt in km:
    put(M, f"B{rr}", lab, border=BOX)
    put(M, f"C{rr}", f, fmt, F(color=GREENT), align=Alignment(horizontal="right"), border=BOX)

band(M, 31, "Valuation summary ($ per share)", "B", "G")
for c, hh in zip("BCDEFG", ["Method", "Low", "Mid", "High", "Mid vs price", "What sets low / mid / high"]):
    put(M, f"{c}32", hh, font=F(bold=True), border=BOX, align=Alignment(horizontal="left" if c in "BG" else "right"))
vs = [
    ("11-yr DCF scenarios, beta 0.75", f"=Scenarios!D{bb['vps']}", f"=Scenarios!D{bm['vps']}", f"=Scenarios!D{bu['vps']}", "Bear / Base / Buy case"),
    ("11-yr DCF, probability-weighted", f"=Scenarios!F{out['wv']}", f"=Scenarios!E{out['wv']}", f"=Scenarios!D{out['wv']}", "Beta 1.00 / 0.85 / 0.75"),
    ("5-yr DCF, exit multiple (beta 1.00)", "=Sensitivity!F20", "=DCF!E58", "=Sensitivity!F22", "13.5x / 14.5x / 15.5x FY30 EBITDA"),
    ("5-yr DCF, perpetuity growth (beta 1.00)", "=Sensitivity!F12", "=DCF!D58", "=Sensitivity!F14", "2.0% / 2.5% / 3.0% perpetual growth"),
    ("Broker 12-month price targets", "=MIN(Street!D5:D10)", "=Street!D11", "=MAX(Street!D5:D10)", "Barclays (UW) / median / UBS (Buy)"),
    ("52-week trading range", "=Street!D37", "=C9", "=Street!D38", "Low / current / high"),
]
for i, (lab, lo, mid, hi, basis) in enumerate(vs):
    rr = 33 + i
    put(M, f"B{rr}", lab, border=BOX)
    for c, f in zip("CDE", (lo, mid, hi)):
        put(M, f"{c}{rr}", f, USD, F(color=GREENT), align=Alignment(horizontal="right"), border=BOX)
    put(M, f"F{rr}", f"=D{rr}/$C$9-1", PCT, align=Alignment(horizontal="right"), border=BOX)
    put(M, f"G{rr}", basis, font=F(color=GREY, size=9), border=BOX)
    put(M, f"K{rr}", f"=C{rr}", USD, F(color="A6A6A6", size=8))
    put(M, f"L{rr}", f"=E{rr}-C{rr}", USD, F(color="A6A6A6", size=8))
put(M, "K32", "chart: low", font=F(color="A6A6A6", size=8)); put(M, "L32", "chart: range", font=F(color="A6A6A6", size=8))
put(M, "B39", "The 5-yr DCF rows use beta 1.00 and stop explicit growth in FY30; the 11-yr rows extend the B-21 / Sentinel ramp. Current price $525.35.",
    font=F(color=GREY, size=9))

ch = BarChart()
ch.type, ch.grouping, ch.overlap = "bar", "stacked", 100
ch.title = "Valuation range vs current price ($525)"
ch.add_data(Reference(M, min_col=11, min_row=32, max_row=38), titles_from_data=True)
ch.add_data(Reference(M, min_col=12, min_row=32, max_row=38), titles_from_data=True)
ch.set_categories(Reference(M, min_col=2, min_row=33, max_row=38))
ch.series[0].graphicalProperties.noFill = True
ch.series[0].graphicalProperties.line.noFill = True
ch.series[1].graphicalProperties.solidFill = NAVY
ch.series[1].graphicalProperties.line.solidFill = NAVY
ch.legend = None
ch.x_axis.scaling.orientation = "maxMin"
ch.y_axis.scaling.min, ch.y_axis.scaling.max, ch.y_axis.majorUnit = 300, 800, 50
ch.y_axis.numFmt = '$#,##0'
ch.y_axis.majorGridlines = None
ch.x_axis.delete = False
ch.y_axis.delete = False
ch.height, ch.width = 9, 24
M.add_chart(ch, "B41")

band(M, 5, "Thesis", "I", "I")
text = [
    (6, "1. Cheaper, not weaker. The stock is 32% below its 52-week high while NOC raised 2026 EBIT/EPS guidance and DB, UBS and Barclays all raised estimates or targets in October."),
    (7, "2. Growth lasts longer than 2030. B-21 capacity +25% (Feb-2026 deal, $4.5bn reconciliation funds, new Palmdale line), Sentinel heading to Milestone B and IOC in the early 2030s, NATO 5% of GDP by 2035."),
    (8, "3. The market already prices NOC at a below-market cost of capital. Street targets at 22x FCF imply ~7% cost of equity; we use 8.3% (beta 0.75)."),
    (9, "4. No multiple expansion needed: every scenario's implied terminal EV/EBITDA (10.9-11.7x) sits below today's ~13.5x."),
    (11, "Catalysts (next 12 months)"),
    (12, "FY27 defense appropriations and the $350bn reconciliation request after the midterms (Dec 2026 or slipping into 2027)."),
    (13, "Sentinel Milestone B (targeted end-2026) and first flight (2027). B-21 entry into service (2027)."),
    (14, "Q4 2026 results (Jan 2027): FY27 guide reaffirmed at 5-7% and first read on 2028 acceleration."),
    (16, "Risks and kill conditions (exit the position if any of these happen)"),
    (17, "FY27 defense appropriations enacted below FY26, or a continuing resolution through most of 2027."),
    (18, "A new B-21 or Sentinel charge above $500mm (fixed-price development risk; 2023 B-21 charge was $1.56bn)."),
    (19, "2028 growth guidance that does not accelerate above the 2027 range of 5-7%."),
    (20, "Price below the bear-case value (about $461), or a reviewer-proof argument that beta should be 1.00 (weighted value then about $485)."),
    (22, "What the rating depends on"),
    (23, "Beta. At 0.75 intrinsic value is ~12% above the price (BUY). At 0.85 it is ~4% above (HOLD); at Damodaran's 1.00 it is ~7% below (HOLD).Defend 0.75 as NOC's published beta, Blume-adjusted, and note it is above the ~0.5 the Street's own targets imply."),
]
for rr, t in text:
    hdr = rr in (11, 16, 22)
    put(M, f"I{rr}", t, font=F(bold=hdr, color=(NAVY if hdr else "000000")), align=Alignment(wrap_text=True, vertical="top"))
for col, wd in {"A": 2, "B": 50, "C": 15, "D": 13, "E": 13, "F": 13, "G": 40, "H": 3, "I": 95, "J": 2, "K": 10, "L": 10}.items():
    M.column_dimensions[col].width = wd

# ------------------------------------------------------------------ Sources
R = wb.create_sheet("Sources")
put(R, "B1", "Sources", font=F(bold=True, size=14, color=NAVY))
for c, hh in zip("BCD", ["Source", "Used for", "Location"]):
    put(R, f"{c}3", hh, font=F(bold=True, color="FFFFFF"), fill=NAVY)
src = [
    ("SEC EDGAR XBRL company facts (NOC, CIK 1133421)", "Historicals FY23-25, Q3-26 cash, debt, shares; pension, leases, buybacks", "https://data.sec.gov/api/xbrl/companyfacts/CIK0001133421.json"),
    ("NOC Form 10-Q, Q3 2026", "Q3 balance sheet; B-21 and restricted-program sales drivers", "https://www.sec.gov/Archives/edgar/data/0001133421/000113342126000038/noc-20260930.htm"),
    ("FRED DGS10 (10-year Treasury)", "Risk-free rate 4.95% on 2026-11-03", "https://fred.stlouisfed.org/series/DGS10"),
    ("FRED BAMLC0A4CBBBEY (ICE BofA BBB effective yield)", "Pre-tax cost of debt 6.05% on 2026-11-03", "https://fred.stlouisfed.org/series/BAMLC0A4CBBBEY"),
    ("Yahoo Finance chart data", "NOC closes (3 and 4 Nov 2026); 5Y monthly betas for NOC, LMT, GD, LHX, HII vs SPY", "https://finance.yahoo.com/quote/NOC/"),
    ("Damodaran, Betas by Sector (US), Jan 2026", "Aerospace/Defense unlevered beta 0.87 (cash-corrected) -> 1.00 relevered", "https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/Betas.html"),
    ("Infront Analytics, NOC beta", "Raw beta 0.62 vs DJIA -> 0.75 Blume-adjusted", "https://infrontanalytics.com/fe-en/30113NU/Northrop-Grumman-Corporation/Beta"),
    ("UBS, 'Much more than midterms', 21 Oct 2026", "FY26-30 revenue and EBIT; PT $698 (14.9x EV/EBITDAP); EV/EBITDA", "Google Drive: NOC Analysts Recs (kenneth.lionel73)"),
    ("J.P. Morgan, '2027 Outlook Checks the Box', 20 Oct 2026", "FY26-28 revenue, margin, D&A, tax; PT $605 (22x 2028 FCF)", "Google Drive: NOC Analysts Recs"),
    ("Deutsche Bank, '3Q26 Wrap', 21 Oct 2026", "PT $634 (5.5% FCF yield 2028E); 2030 FCF bull case; capex step-up", "Google Drive: NOC Analysts Recs"),
    ("Wells Fargo, 'Q3 Ahead', 20 Oct 2026", "PT $620 (22x 2028 FCF); 2027 guide 5-7%; Q3 tax rate", "Google Drive: NOC Analysts Recs"),
    ("Barclays, '3Q26 Results' and 'First Take', 21 Oct 2026", "PT $430 (15.7x FY27E P/E ex-pension); 2026-27 guidance; 52-week range", "Google Drive: NOC Analysts Recs"),
    ("Cestrian Capital Research, Q3 update, 20 Oct 2026", "Target $660-680; backlog $109.6bn; 13.5x TTM EBITDA", "Google Drive: NOC Analysts Recs"),
    ("DoW FY2027 Budget Request (Comptroller)", "FY27 topline request ~$1.5T incl. $350bn mandatory", "https://comptroller.war.gov/Portals/45/Documents/defbudget/FY2027/FY2027_Budget_Request.pdf"),
    ("DoW FY2027 Mandatory Funding Overview", "Golden Dome ~$17.5bn, mostly via reconciliation", "https://comptroller.war.gov/Portals/45/Documents/defbudget/FY2027/DoW_FY2027_Mandatory_Funding_Overview.pdf"),
    ("White House defense fact sheet, Apr 2026", "Discretionary request +28%", "https://www.whitehouse.gov/wp-content/uploads/2026/04/rebuilding-our-military-fact-sheet.pdf"),
    ("Defense Acquisition newsletter", "FY27 appropriations and reconciliation deferred past the midterms", "https://defenseacquisition.substack.com/p/fy26-defense-budget-topline-taking"),
    ("Defense One, Feb 2026", "Air Force-Northrop deal to expand B-21 production capacity", "https://www.defenseone.com/business/2026/02/air-force-reaches-deal-northrop-expand-b-21-production/411624/"),
    ("Breaking Defense, Apr 2026", "Northrop to invest $2.5bn to hasten B-21 production", "https://breakingdefense.com/2026/04/northrop-to-invest-2-5b-to-hasten-b-21-production/"),
    ("The Aviationist, 13 Oct 2026", "New B-21 final assembly line at Palmdale", "https://theaviationist.com/2026/10/13/new-b-21-raider-final-assembly-line/"),
    ("Air Force Times, 22 Sep 2026", "Sentinel vertical stack; 2027 flight testing", "https://www.airforcetimes.com/industry/techwatch/2026/09/22/sentinel-icbm-achieves-vertical-stacking-ahead-of-2027-initial-flight-testing/"),
    ("Air & Space Forces Magazine", "Sentinel first launch 2027, operational early 2030s; B-21 2027 entry into service", "https://www.airandspaceforces.com/sentinel-icbm-to-have-first-launch-in-2027-go-operational-by-early-2030s/"),
    ("Brussels Times", "NATO 5% of GDP by 2035 commitment", "https://brusselstimes.com/2233264/nato-affirms-ambitious-goal-to-boost-defence-spending-before-eu-committee"),
    ("Damodaran, Implied ERP by month (ERPbymonth.xlsx)", "ERP 4.41% = 1 Nov 2026, 'ERP (T12m with sustainable payout)'; plain T12m is 3.79%", "https://pages.stern.nyu.edu/~adamodar/pc/implprem/ERPbymonth.xlsx"),
]
for i, (a, b, c) in enumerate(src, start=4):
    put(R, f"B{i}", a, border=BOX); put(R, f"C{i}", b, border=BOX, font=F(color=GREY))
    cl = put(R, f"D{i}", c, border=BOX, font=F(color="0563C1", underline="single" if c.startswith("http") else None))
    if c.startswith("http"):
        cl.hyperlink = c
for col, wd in {"A": 2, "B": 52, "C": 70, "D": 95}.items():
    R.column_dimensions[col].width = wd

# ------------------------------------------------------------------ Notes (was Cover)
N = wb["Cover"]
N.title = "Notes"
old = [N[f"B{i}"].value for i in range(25, 35)]
for row in N.iter_rows(min_row=1, max_row=60, max_col=3):
    for c in row:
        c.value = None
put(N, "B2", "Model notes", font=F(bold=True, size=14, color=NAVY))
notes = [
    ("Tabs", True),
    ("Summary: rating, price target, key metrics, valuation range and thesis. Formulas only; every number traces to another tab.", False),
    ("Inputs: every typed number (blue on yellow) with its source in column M. DCF: the 5-year model. Scenarios: the 11-year scenario DCF at three betas.", False),
    ("Sensitivity: WACC x growth and WACC x exit-multiple grids. Street: broker targets, estimates and market data. Sources: every source with a link.", False),
    ("Conventions", True),
    ("$ millions except per-share values ($) and shares (millions). Percentages stored as decimals. Fiscal year ends 31 December.", False),
    ("Blue on yellow = typed input. Black = formula. Green = link to another tab. Cash out is negative in the cash-flow build.", False),
    ("Mid-year discounting; only the part of FY26 after the 3 Nov 2026 valuation date is counted; terminal value discounted from the end of the last explicit year.", False),
    ("Equity bridge = EV - debt + cash. Pension surplus (~$11/share after tax) and leases are left out; leaving the pension out is conservative.", False),
    ("Change log", True),
] + [(t, i == 0) for i, t in enumerate(old) if t] + [
    ("10. ADDED 2026-11-04: Summary, Scenarios (11-year DCF, three cases x three betas), Sources, and a market-data block on the Street tab.", False),
    ("11. Rating is rule-based on the Scenarios tab: BUY if intrinsic value at beta 0.75 is 10%+ above the current price, SELL if 10%+ below. "
     "The 12-month target (value rolled forward at the cost of equity, less dividends) is for reference.", False),
]
for i, (t, b) in enumerate(notes, start=4):
    put(N, f"B{i}", t, font=F(bold=b, color=(NAVY if b else "000000")))
N.column_dimensions["B"].width = 160

I_ = wb["Inputs"]
I_["B2"] = "Every typed number is blue on yellow; its source and any change made on 2026-11-04 is in column M."

# ------------------------------------------------------------------ Pitch DCF: the 5-year DCF the deck shows (beta 0.75), all live
P5 = wb.create_sheet("Pitch DCF")
put(P5, "B2", "Pitch DCF: the 5-year DCF in the deck (beta 0.75 WACC)", font=F(bold=True, size=14, color=NAVY))
put(P5, "B3", "Same FY26-30 cash flows as the DCF tab, discounted at the beta-0.75 WACC. Terminal value = the value at end-FY30 of our FY31-36 bear / base / buy "
              "scenarios (DCF tab bridge, step 4), shown as perpetual growth and as an exit multiple. Black = formula, green = link.", font=F(color=GREY, size=9))
for c, h in zip("BCDEFGHI", ["Line", "Units", "FY2025A", "FY2026E", "FY2027E", "FY2028E", "FY2029E", "FY2030E"]):
    put(P5, f"{c}5", h, font=F(bold=True, color="FFFFFF"), fill=NAVY, align=Alignment(horizontal="left" if c in "BC" else "right"))
put(P5, "K5", "Notes / Source", font=F(bold=True))
SRCOL = dict(zip("DEFGHI", "FGHIJK"))
prev = dict(zip("EFGHI", "DEFGH"))
P5L = [(6, "Revenue", "$mm", 15, MM, True), (7, "Revenue growth", "%", None, PCT, False), (8, "EBITDA", "$mm", 25, MM, True),
       (9, "EBIT", "$mm", 16, MM, True), (10, "EBIT margin", "%", None, PCT, True), (11, "Less: taxes on EBIT", "$mm", 18, MM, False),
       (12, "Plus: D&A", "$mm", 20, MM, False), (13, "Less: capex", "$mm", 21, MM, False), (14, "Less: stock-based compensation", "$mm", 22, MM, False),
       (15, "Less: increase in working capital", "$mm", 23, MM, False), (16, "Unlevered free cash flow", "$mm", None, MM, False),
       (17, "Cash flow counted (FY26: only the part after 3 Nov)", "$mm", 31, MM, False), (18, "Discount period (mid-year)", "years", 32, '0.000', False),
       (19, "Discount factor at the WACC (row 24)", "x", None, '0.000', False), (20, "PV of cash flow", "$mm", None, MM, False)]
for r, lab, u, drow, fmt, fy25 in P5L:
    put(P5, f"B{r}", lab, font=F(bold=r in (16, 20)))
    put(P5, f"C{r}", u, font=F(color=GREY))
    for c in "DEFGHI":
        if c == "D" and not fy25:
            continue
        if drow:
            f, fo = f"=DCF!{SRCOL[c]}{drow}", F(color=GREENT)
        else:
            f = {7: f"={c}6/{prev.get(c, 'D')}6-1", 10: f"={c}9/{c}6", 16: f"={c}9+{c}11+{c}12+{c}13+{c}14+{c}15",
                 19: f"=1/(1+$D$24)^{c}18", 20: f"={c}17*{c}19"}[r]
            fo = F(bold=r in (16, 20))
        put(P5, f"{c}{r}", f, fmt, fo)
band(P5, 22, "Valuation (beta 0.75)", "B", "I")
T_BE = "((D38*(1+Scenarios!$D$13)*D36-D33-D34-D25)*(1+D24)^D29)"
P5V = [(23, "Cost of equity (CAPM, beta 0.75)", "=Scenarios!$D$7", '0.00%', GREENT),
       (24, "WACC (beta 0.75, market-value weights)", "=Scenarios!$D$8", '0.00%', GREENT),
       (25, "Sum of PV of FY2026-30 cash flows", "=SUM(E20:I20)", MM, None),
       (26, "Terminal value at end-FY2030 (value of the FY31-36 scenarios)", "=DCF!$D$74", MM, GREENT),
       (27, "  = perpetual growth after FY2030", "=(D26*D24-I16)/(D26+I16)", '0.00%', None),
       (28, "  = exit multiple of FY2030 EBITDA", "=D26/I8", '0.00"x"', None),
       (29, "Years from valuation date to end-FY2030", "=DCF!$D$50", '0.000', GREENT),
       (30, "PV of terminal value", "=D26/(1+D24)^D29", MM, None),
       (31, "Enterprise value", "=D25+D30", MM, None),
       (32, "Terminal value as % of EV", "=D30/D31", PCT, None),
       (33, "Less: debt (30 Sep 2026)", "=-Inputs!$D$20", MM, GREENT),
       (34, "Plus: cash (30 Sep 2026)", "=Inputs!$D$21", MM, GREENT),
       (35, "Equity value", "=D31+D33+D34", MM, None),
       (36, "Diluted shares (mm)", "=Inputs!$D$19", '0.0', GREENT),
       (37, "Value per share", "=D35/D36", USD, None),
       (38, "Current share price (4 Nov 2026)", "=Street!$D$30", USD, GREENT),
       (39, "Upside / (downside)", "=D37/D38-1", PCT, None),
       (40, "Next-12-month dividends per share", "=Street!$D$31", USD, GREENT),
       (41, "12-month price target (value x (1 + cost of equity) - dividends)", "=D37*(1+D23)-D40", USD, None),
       (42, "Upside to target", "=D41/D38-1", PCT, None),
       (43, "Expected 12-month total return (incl. dividends)", "=(D41+D40)/D38-1", PCT, None),
       (44, "Rating (BUY if value is 10%+ above price)", '=IF(D39>=Scenarios!$D$13,"BUY",IF(D39<=-Scenarios!$D$13,"SELL","HOLD"))', None, None),
       (45, "Price above which the rating becomes HOLD", "=D37/(1+Scenarios!$D$13)", USD, None),
       (46, "Perpetual growth at which value is exactly 10% above price", f"=({T_BE}*D24-I16)/({T_BE}+I16)", '0.00%', None)]
for r, lab, f, fmt, col in P5V:
    put(P5, f"B{r}", lab, font=F(bold=r in (31, 35, 37, 41, 44)))
    put(P5, f"D{r}", f, fmt, F(bold=r in (31, 35, 37, 41, 44), color=col or "000000"))
gval = lambda w: f"(SUMPRODUCT($E$17:$I$17,1/(1+{w})^$E$18:$I$18)+$I$16*(1+$D$27)/({w}-$D$27)/(1+{w})^$D$29+$D$33+$D$34)/$D$36"
band(P5, 48, "Value at other discount rates (terminal growth held at row 27)", "B", "I")
for c, h in zip("BDEF", ["Case", "WACC", "Value per share", "Upside"]):
    put(P5, f"{c}49", h, font=F(bold=True))
P5ALT = {}
for r, (lab, w) in enumerate((("Beta 0.85", "Scenarios!$E$8"), ("Beta 1.00 (Damodaran industry beta)", "Scenarios!$F$8"),
                               ("Rates as of 1 Oct 2026 (first review), beta 0.75", f"Scenarios!$D${si['w_oct']}")), start=50):
    put(P5, f"B{r}", lab)
    put(P5, f"D{r}", f"={w}", '0.00%', F(color=GREENT))
    put(P5, f"E{r}", f"={gval(f'D{r}')}", USD)
    put(P5, f"F{r}", f"=E{r}/$D$38-1", PCT)
    P5ALT[lab] = r
band(P5, 54, "Sensitivity: value per share, WACC (rows) x perpetual growth after FY2030 (columns); base case in the centre", "B", "I")
put(P5, "B55", "Step for both axes"); inp(P5, "D55", 0.005, '0.00%')
put(P5, "K55", "JARVIS choice: +/-50bp on WACC and on terminal growth", font=F(color=GREY, size=9))
put(P5, "B56", "WACC  \\  perpetual growth", font=F(bold=True))
for c, f in zip("EFG", ("=$D$27-$D$55", "=$D$27", "=$D$27+$D$55")):
    put(P5, f"{c}56", f, '0.00%', F(bold=True))
for r, f in zip((57, 58, 59), ("=$D$24-$D$55", "=$D$24", "=$D$24+$D$55")):
    put(P5, f"D{r}", f, '0.00%', F(bold=True))
    for c in "EFG":
        put(P5, f"{c}{r}", f"=(SUMPRODUCT($E$17:$I$17,1/(1+$D{r})^$E$18:$I$18)+$I$16*(1+{c}$56)/($D{r}-{c}$56)/(1+$D{r})^$D$29+$D$33+$D$34)/$D$36", USD)
for j, (lab, f) in enumerate((("check: value equals the DCF-tab bridge, step 4 (should be 0)", "=ROUND(D37-DCF!$E$74,6)"),
                              ("check: value equals the Summary intrinsic value (should be 0)", "=ROUND(D37-Summary!$C$8,6)"),
                              ("check: target equals the Summary target (should be 0)", "=ROUND(D41-Summary!$C$7,6)"),
                              ("check: free cash flow equals the DCF tab (should be 0)", "=ROUND(SUM(E16:I16)-SUM(DCF!$G$24:$K$24),6)"),
                              ("check: grid centre equals the value (should be 0)", "=ROUND(F58-D37,6)")), start=61):
    put(P5, f"B{j}", lab)
    put(P5, f"D{j}", f, USD)
for col, wd in {"A": 2, "B": 62, "C": 8, "D": 13, "E": 13, "F": 13, "G": 13, "H": 13, "I": 13, "K": 50}.items():
    P5.column_dimensions[col].width = wd
PITCH = {"alt": P5ALT, "grid_rows": [57, 58, 59], "grid_cols": ["E", "F", "G"]}
notes.append(("12. ADDED 2026-11-05: Pitch DCF tab, the 5-year DCF the deck shows. Beta-0.75 WACC; terminal value = value at end-FY30 of the FY31-36 "
              "scenarios (= 12.5x FY30 EBITDA, 3.05% perpetual growth). Equals the Summary value by construction (check rows 61-65).", False))
put(N, f"B{4 + len(notes) - 1}", notes[-1][0])

# ------------------------------------------------------------------ order, fonts, view
order = ["Summary", "Pitch DCF", "Inputs", "DCF", "Scenarios", "Sensitivity", "Street", "Sources", "Notes"]
wb._sheets = [wb[n] for n in order]
tabs = {"Summary": NAVY, "Pitch DCF": NAVY, "Inputs": "BF8F00", "DCF": "2F5597", "Scenarios": "2F5597", "Sensitivity": "2F5597", "Street": "548235", "Sources": "7F7F7F", "Notes": "7F7F7F"}
for ws in wb.worksheets:
    ws.sheet_properties.tabColor = tabs[ws.title]
    ws.sheet_view.showGridLines = False
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    for row in ws.iter_rows():
        for c in row:
            if c.value is not None and c.font.name != "Arial":
                f = c.font
                c.font = Font(name="Arial", size=f.size, bold=f.bold, italic=f.italic, underline=f.underline, color=f.color)
wb.active = 0
wb.calculation.fullCalcOnLoad = True
wb.save(OUT)
import json
json.dump({"blocks": blocks, "out": out, "wr": wr, "HR": HR, "sens_rows": sens_rows, "gordon_rows": gordon_rows, "pitch": PITCH, "scen": {k: {kk: vv for kk, vv in v.items() if kk != "note"} for k, v in SCEN.items()}, "DA": DA},
          open(SCR + "/out/pitch_layout.json", "w"), indent=1)
print(OUT)
