import sys, shutil, datetime as dt, copy, statistics as st
sys.path.insert(0, sys.argv[1])
from noc_model import run as _run
import openpyxl
from openpyxl.styles import Font

SRC = "C:/Users/lionelke/Downloads/JARVIS/os/career/modeling/noc-2026-10/NOC_DCF_Template_v1.xlsx"
OUT = sys.argv[1] + "/out/NOC_DCF_v1_street_2026-11-04.xlsx"
shutil.copy(SRC, OUT)
wb = openpyxl.load_workbook(OUT)
I, D, S, C = wb["Inputs"], wb["DCF"], wb["Sensitivity"], wb["Cover"]
px = 550.30
assert D["E49"].value == "=E48*Inputs!$D$41" and S["C21"].value == "=Inputs!$D$41", "template layout changed"

# ---- street-sourced projections
UBS_REV = [44135, 47210, 50758, 54938, 58817]
UBS_EBIT = [4744, 5110, 5561, 6156, 6750]
JPM_REV = [44049, 46721, 49793]
JPM_M = [.107, .108, .108]
G = [.0488, .06, round((0.066 + (50758 / 47210 - 1)) / 2, 4), round(54938 / 50758 - 1, 4), round(58817 / 54938 - 1, 4)]
M = [round(e / r, 4) for e, r in zip(UBS_EBIT, UBS_REV)]
T = [.134, .161, .160, .17, .175]
BASE = dict(g=G, m=M, t=T)
ORIG = dict(g=[.0488, .06, .07, .055, .045], m=[.107, .109, .111, .113, .114], t=[.125, .15, .16, .17, .175])


def run(**kw):
    return _run(**{**BASE, **kw})


hist = {6: [39290, 41033, 41954], 7: [2537, 4370, 4511], 8: [1338, 1370, 1472], 9: [1775, 1767, 1450],
        10: [87, 101, 119], 11: [-144, 274, -863], 12: [2346, 5016, 5068], 13: [290, 842, 886]}
for r, v in hist.items():
    for c, x in zip("DEF", v):
        I[f"{c}{r}"] = x
one = {16: dt.datetime(2026, 11, 3), 17: dt.datetime(2026, 12, 31), 18: 550.30, 19: 142.4, 20: 15197, 21: 3744,
       24: .0495, 25: .0441, 26: 1.00, 27: .0605, 28: .21, 40: .025, 41: 14.5}
for r, v in one.items():
    I[f"D{r}"] = v
proj = {31: G, 32: M, 33: [.035, .035, .036, .036, .037], 34: [.042, .045, .045, .042, .04], 35: [.0028] * 5,
        36: [.05] * 5, 37: T}
for r, v in proj.items():
    for c, x in zip("GHIJK", v):
        I[f"{c}{r}"] = x

base = run()
old_kd = run(kd=.0565)
hand = _run(**ORIG)  # hand-set assumptions, fixed formula, sourced kd
wc39 = run(wc=[.39] * 5)
t21 = run(t=[.21] * 5)
orig2930 = run(g=G[:3] + [.055, .045])

lo, hi = 0.05, 1.0
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if run(beta=mid)["vp"] > px else (lo, mid)
beta_be = (lo + hi) / 2


def be(key, lo, hi, field="vp"):
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if run(**{key: mid})[field] < px else (lo, mid)
    return (lo + hi) / 2


g_be, m_be, x_be = be("tg", 0, .06), be("dm", 0, .06), be("mult", 5, 20, "vx")
per_x = (run(mult=15.5)["vx"] - run(mult=13.5)["vx"]) / 2

V = "verified 2026-11-04"
B = "broker notes in Drive 'NOC Analysts Recs'"
notes = {
    6: f"Guide A1 · SEC XBRL Revenues FY23-25 ({V})",
    7: f"Guide A2 · SEC XBRL OperatingIncomeLoss ({V})",
    8: f"Guide A3 · SEC XBRL DepreciationDepletionAndAmortization ({V})",
    9: f"Guide A4 · SEC XBRL PaymentsToAcquirePropertyPlantAndEquipment ({V})",
    10: f"Guide A5 · SEC XBRL ShareBasedCompensation ({V})",
    11: "Guide A6 · NOT VERIFIED: not tagged in XBRL; check against the 10-K cash-flow statement",
    12: f"Guide A7 · = net income + income tax per SEC XBRL ({V})",
    13: f"Guide A8 · SEC XBRL IncomeTaxExpenseBenefit ({V})",
    16: "Guide B1 · one pricing date for price, risk-free rate and cost of debt",
    18: f"Guide B3 · NOC close 2026-11-03 = $550.30, Yahoo chart data ({V}). 11-04 close $525.35 not used (one-date rule)",
    19: f"Guide B4 · Q3 2026 10-Q weighted diluted shares 142.4mm, SEC XBRL ({V})",
    20: f"Guide B5 · Q3 2026 10-Q: current 764 + noncurrent 14,433, SEC XBRL ({V})",
    21: f"Guide B6 · Q3 2026 10-Q cash and equivalents, SEC XBRL ({V})",
    24: f"Guide C1 · FRED DGS10, 2026-11-03 close 4.95% ({V})",
    25: "Guide C2 · Damodaran implied ERP for 1 Nov 2026 = 4.41% (ERPbymonth.xlsx, column 'ERP (T12m with sustainable payout)'), "
        f"{V}. His plain trailing-12m version for the same date is 3.79%; 4.41% is the conservative choice",
    26: "Guide C3 · Damodaran Jan-2026 Aerospace/Defense unlevered beta (cash-corrected) 0.87, relevered at NOC D/E 19.4% "
        "and 21% tax = 1.00. NOC's own 5Y monthly beta vs SPY to Oct-2026 = -0.13 (R² 0.6%): unusable",
    27: f"Guide C4 · CHANGED 2026-11-04 from 5.65% (no source) to FRED BAMLC0A4CBBBEY BBB yield on 2026-11-03 = 6.05%. "
        f"Effect: perpetuity {base['vp'] - old_kd['vp']:+.2f}/share, exit {base['vx'] - old_kd['vx']:+.2f}/share",
    28: "Guide C5 · US federal statutory rate (10-K Note 6)",
    31: "Guide D1 · CHANGED 2026-11-04 (was 4.88/6.0/7.0/5.5/4.5%). FY26 4.88% = 2026 guide midpoint $44.0bn (range $43.75-44.25bn). "
        "FY27 6.0% = midpoint of the 5-7% guide. FY28 7.06% = avg of JPM 6.6% and UBS 7.5% (NOC says 2028 accelerates). "
        f"FY29-30 = UBS, the only broker with 2029-30; Barclays (UW) expects the budget to slow. With the old 5.5/4.5% for FY29-30: perpetuity ${orig2930['vp']:.2f}, exit ${orig2930['vx']:.2f}",
    32: "Guide D2 · CHANGED 2026-11-04 (was 10.7-11.4%). UBS 10-21 EBIT / revenue, 2026E-30E: 4,744/44,135 to 6,750/58,817, "
        "same GAAP basis as A2. JPM (adjusted) 10.7/10.8/10.8% agrees to FY28. NOC guides +10-20bp segment margin in 2027",
    33: "Guide D3 · ESTIMATE kept · matches JPM D&A of 1,550 / 1,635 / 1,793 (3.5% / 3.5% / 3.6% of JPM revenue)",
    34: "Guide D4 · ESTIMATE kept · the FY27 step-up fits the ~$400m 2027 capex increase in the UBS and DB notes; DB expects it to normalize later",
    35: "Guide D5 · ESTIMATE · in line with FY23-25 (0.2-0.3%)",
    36: "Guide D6 · ESTIMATE, reasoned (Street tab rows 44-47): on NOC's balance sheets non-cash working capital went from +$115mm (FY19) "
        "to -$2,464mm (FY25) while revenue rose $8.1bn, so growth released cash (about -32% of the revenue increase) as customer advances "
        "rose from $2.24bn to $4.09bn. We don't assume that repeats, and B-21 production is building inventory ($811mm FY21 to $1,455mm FY24), "
        f"so 5% is a small, conservative investment. The FY24-25 cash-flow average of 39% is distorted by FY25's $0.9bn revenue increase. At 39%: perpetuity ${wc39['vp']:.2f}",
    37: f"Guide D7 · CHANGED 2026-11-04: FY26-28 = JPM 10-20 tax rates 13.4% / 16.1% / 16.0% (Q3 rate was 13.4% per Wells Fargo). "
        f"FY29-30 17.0% / 17.5% kept as ESTIMATE, trending to 21%. At 21% in every year perpetuity = ${t21['vp']:.2f}",
    40: f"Guide E1 · ESTIMATE · 2.5%. At this WACC the ${px:.2f} price implies {g_be:.2%} perpetual growth",
    41: f"Guide E2 · 14.5x sits inside NOC's own range: 13.5x TTM (Cestrian 10-20), 13.6x / 13.9x FY26E (UBS / JPM), 15.5x FY25A (JPM), "
        f"under UBS's 14.9x target multiple. This is NOC's multiple, not the peer median the guide asks for. Breakeven {x_be:.1f}x; "
        f"each 1.0x = ${per_x:.0f}/share; 14.5x implies {base['impl_g']:.2%} perpetual growth",
}
for r, t in notes.items():
    I[f"M{r}"] = t

D["M49"] = ("FIXED 2026-11-04: exit TV (E49) read Inputs!D40 (2.5% growth) instead of D41 (14.5x multiple). "
            "TV was $208mm and exit value per share was $21.49")
D["M58"] = (f"Perpetuity ${base['vp']:.2f} ({base['vp'] / px - 1:+.1%}) vs exit ${base['vx']:.2f} ({base['vx'] / px - 1:+.1%}). "
            "Street price targets are on the Street tab")
S["J19"] = "FIXED 2026-11-04: rows C19:C23 read Inputs!D40 (growth) instead of D41 (multiple), so the grid showed -2.0x to 2.0x"
S["J27"] = "This check showed 0 while the exit formula was broken: the grid and the DCF read the same wrong cell"

# ---- Street tab
W = wb.create_sheet("Street")
title_f, bold_f = copy.copy(I["B1"].font), copy.copy(I["B5"].font)
in_cell = I["D18"]
W["B1"] = "Street: broker views after 3Q26 (20-21 Oct 2026)"
W["B1"].font = title_f
W["B2"] = ("Typed from the 8 " + B + " (kenneth.lionel73). Price targets are a cross-check on the DCF, not an input to it. "
           "12-month targets except JPM (Dec-27).")
hdr = ["Broker", "Rating", "Price target ($)", "vs model price", "Method", "Note date", "Notes / Source"]
for c, h in zip("BCDEFGH", hdr):
    W[f"{c}4"] = h
    W[f"{c}4"].font = copy.copy(bold_f)
rows = [
    ("UBS", "Buy", 698, "14.9x 5-8Q forward EV/EBITDAP", "2026-10-21", "UBS, 'Much more than midterms', p.1-2 (raised from $694)"),
    ("Cestrian", "Accumulate", 670, "Target range $660-680; midpoint used", "2026-10-20", "Cestrian Q3 FY12/26 update; 13.5x TTM EBITDA at $514"),
    ("Deutsche Bank", "Buy", 634, "5.5% FCF yield on 2028E normalized FCF/sh", "2026-10-21", "DB 3Q26 Wrap, p.1-2 (raised from $605)"),
    ("Wells Fargo", "Overweight", 620, "22x 2028E FCF", "2026-10-20", "Wells Fargo flash comment, Valuation and Risks"),
    ("J.P. Morgan", "Neutral", 605, "22x 2028E FCF/sh of $27+ (Dec-27 target)", "2026-10-20", "JPM '2027 Outlook Checks the Box', p.1-2"),
    ("Barclays", "Underweight", 430, "15.7x FY27E P/E ex-pension (82% of market)", "2026-10-21", "Barclays 3Q26 Results (raised from $419)"),
]
for i, (b, rt, ptv, meth, d, src) in enumerate(rows, start=5):
    W[f"B{i}"], W[f"C{i}"], W[f"F{i}"], W[f"G{i}"], W[f"H{i}"] = b, rt, meth, d, src
    W[f"D{i}"] = ptv
    W[f"D{i}"].font, W[f"D{i}"].fill, W[f"D{i}"].number_format = copy.copy(in_cell.font), copy.copy(in_cell.fill), in_cell.number_format
    W[f"E{i}"] = f"=D{i}/Inputs!$D$18-1"
    W[f"E{i}"].number_format = "0.0%"
W["B11"], W["D11"], W["E11"] = "Median", "=MEDIAN(D5:D10)", "=D11/Inputs!$D$18-1"
W["B12"], W["D12"], W["E12"] = "Mean", "=AVERAGE(D5:D10)", "=D12/Inputs!$D$18-1"
W["H11"] = "Bloomberg ANR (per JPM 10-20): 16 Buy / 9 Hold / 1 Sell"
W["B14"] = "This model"
W["B14"].font = copy.copy(bold_f)
W["B15"], W["D15"], W["E15"] = "DCF, perpetuity growth", "=DCF!D58", "=D15/Inputs!$D$18-1"
W["B16"], W["D16"], W["E16"] = "DCF, exit multiple", "=DCF!E58", "=D16/Inputs!$D$18-1"
W["H15"] = "No broker in the folder values NOC on a perpetuity DCF; five use forward FCF or EBITDA multiples, Barclays uses P/E"
W["H16"] = "Exit method lands inside the broker range"
for r in (11, 12, 15, 16):
    W[f"D{r}"].number_format = in_cell.number_format
    W[f"E{r}"].number_format = "0.0%"
W["B18"] = "Projection cross-check: brokers vs this model"
W["B18"].font = copy.copy(bold_f)
for c, h in zip("CDEFGH", ["FY2026E", "FY2027E", "FY2028E", "FY2029E", "FY2030E", "Notes / Source"]):
    W[f"{c}19"] = h
    W[f"{c}19"].font = copy.copy(bold_f)
xrows = [
    ("Revenue, UBS ($mm)", UBS_REV, "#,##0", "UBS 10-21 summary table"),
    ("Revenue, JPM ($mm)", JPM_REV + [None, None], "#,##0", "JPM 10-20 key metrics"),
    ("EBIT margin, UBS", [e / r for e, r in zip(UBS_EBIT, UBS_REV)], "0.0%", "UBS 10-21, EBIT / revenue"),
    ("EBIT margin, JPM (adjusted)", JPM_M + [None, None], "0.0%", "JPM 10-20"),
]
for i, (lab, vals, fmt, src) in enumerate(xrows, start=20):
    W[f"B{i}"], W[f"H{i}"] = lab, src
    for c, v in zip("CDEFG", vals):
        if v is not None:
            W[f"{c}{i}"] = v
            W[f"{c}{i}"].number_format = fmt
            W[f"{c}{i}"].font = copy.copy(in_cell.font)
for i, (lab, row, fmt) in enumerate((("Revenue, this model ($mm)", 15, "#,##0"), ("EBIT margin, this model", 17, "0.0%")), start=24):
    W[f"B{i}"] = lab
    for c, dc in zip("CDEFG", "GHIJK"):
        W[f"{c}{i}"] = f"=DCF!{dc}{row}"
        W[f"{c}{i}"].number_format = fmt
W["H24"] = "FY27 uses the 6.0% guide midpoint, so it sits under UBS's 7.0%"
for col, wdt in {"A": 2, "B": 34, "C": 13, "D": 15, "E": 13, "F": 44, "G": 12, "H": 70}.items():
    W.column_dimensions[col].width = wdt

# ---- Cover changelog
body, bold = C["B6"].font, C["B5"].font
pts = [r[2] for r in rows]
med = st.median(pts)
lines = [
    ("Changes 2026-11-04 (audit by JARVIS, modeling lane)", bold),
    ("1. FIXED: the exit-multiple terminal value (DCF!E49) and the exit grid rows (Sensitivity!C19:C23) read Inputs!D40, "
     "the 2.5% perpetual growth rate, instead of D41, the 14.5x multiple. Exit value had been $21.49.", body),
    ("2. CHANGED: pre-tax cost of debt from 5.65% (no source) to 6.05%, the FRED ICE BofA BBB effective yield on 2026-11-03.", body),
    ("3. CHANGED: section D now uses the broker notes in Drive 'NOC Analysts Recs'. Revenue growth from NOC guidance plus JPM/UBS, "
     "EBIT margin from UBS, FY26-28 tax rate from JPM. Every row's source is in Inputs column M.", body),
    ("4. SOURCED in column M: every historical (SEC XBRL), price, shares, debt, cash, risk-free rate, beta and exit multiple. "
     "ERP sourced to Damodaran (1 Nov 2026); the 5% working-capital assumption is reasoned from FY19-25 balance sheets.", body),
    ("5. Beta kept at 1.00: it matches Damodaran's Jan-2026 Aerospace/Defense beta relevered at NOC's D/E. NOC's own "
     "regression beta (-0.13, R² 0.6%) can't be used.", body),
    (f"6. RESULT: perpetuity ${base['vp']:.2f} ({base['vp'] / px - 1:+.1%}); exit multiple ${base['vx']:.2f} "
     f"({base['vx'] / px - 1:+.1%}). WACC {base['wacc']:.2%}. The broker inputs moved the exit value by "
     f"{base['vx'] - hand['vx']:+.2f} and the perpetuity value by {base['vp'] - hand['vp']:+.2f} vs the hand-set assumptions.", bold),
    (f"7. STREET (Street tab): six brokers, median target ${med:.0f} ({med / px - 1:+.1%}), range $430 (Barclays, Underweight) "
     f"to $698 (UBS, Buy). None uses a perpetuity DCF.", body),
    (f"8. The upside case is the exit multiple. It holds at {x_be:.1f}x or above; 14.5x implies {base['impl_g']:.2%} "
     f"perpetual growth, above the ~4% the guide calls hard to defend.", body),
    (f"9. For the perpetuity method to reach ${px:.2f}, any one of: perpetual growth {g_be:.2%}; EBIT margin "
     f"+{m_be:.1%} pts every year; or beta {beta_be:.2f}. No input was changed to reach a price.", body),
]
for i, (t, f) in enumerate(lines, start=25):
    C[f"B{i}"] = t
    C[f"B{i}"].font = copy.copy(f)
C["A25"] = "x"
C["A25"].font = copy.copy(C["A5"].font)

# ---- the DCF tab's price is the valuation-date close (one-date rule); the latest close lives on the Street tab and Summary
rows = [r for r in range(1, D.max_row + 1) if D[f"B{r}"].value == "Current share price"]
assert len(rows) == 1 and D[f"B{rows[0] + 1}"].value == "Upside / (downside)", rows
D[f"B{rows[0]}"] = "Share price on the valuation date (3 Nov 2026 close)"
D[f"B{rows[0] + 1}"] = "Upside / (downside) vs the 3 Nov price"

wb.calculation.fullCalcOnLoad = True
wb.save(OUT)
print(OUT)
print("base", {k: round(v, 4) for k, v in base.items()})
print("hand", round(hand["vp"], 2), round(hand["vx"], 2), "| orig2930", round(orig2930["vp"], 2), round(orig2930["vx"], 2))
print("beta_be", round(beta_be, 3), "g_be", round(g_be, 4), "m_be", round(m_be, 4), "x_be", round(x_be, 2), "per_x", round(per_x, 2),
      "wc39", round(wc39["vp"], 2), round(wc39["vx"], 2), "t21", round(t21["vp"], 2), "median PT", med)
