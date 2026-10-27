"""Build the NOC analyst DCF template (blank), or a test-filled copy.

    py build.py                                   # -> NOC_DCF_Template_v1.xlsx (blank inputs)
    py build.py --fill test_fill.json --out X.xlsx  # same workbook with inputs typed in (verification)

Column map, identical on every tab: D-F = FY2023A-FY2025A, G-K = FY2026E-FY2030E, M = Notes / Source.
Guide numbers in column M point at NOC_DCF_Source_Guide_v1.pdf.
"""
import argparse
import datetime as dt
import json

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

BLUE = Font(name="Calibri", size=11, color="0000FF")
GREEN = Font(name="Calibri", size=11, color="008000")
BLACK = Font(name="Calibri", size=11, color="000000")
BOLD = Font(name="Calibri", size=11, bold=True)
TITLE = Font(name="Calibri", size=16, bold=True)
SECTION = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
SECTION_FILL = PatternFill("solid", fgColor="1F3864")
INPUT_FILL = PatternFill("solid", fgColor="FFF2CC")
GREY = Font(color="BFBFBF")
THIN = Side(style="thin", color="BFBFBF")

HIST = ["D", "E", "F"]
PROJ = ["G", "H", "I", "J", "K"]
YEARS = {"D": "FY2023A", "E": "FY2024A", "F": "FY2025A",
         "G": "FY2026E", "H": "FY2027E", "I": "FY2028E", "J": "FY2029E", "K": "FY2030E"}
NOTES = "M"

FMT = {"mm": '#,##0;(#,##0)', "pct": '0.0%;(0.0%)', "x": '0.0"x"', "usd": '$#,##0.00',
       "date": 'yyyy-mm-dd', "shr": '#,##0.0', "yrs": '0.00'}


def header_row(ws, r):
    ws[f"B{r}"], ws[f"C{r}"] = "Line", "Units"
    for c, y in YEARS.items():
        ws[f"{c}{r}"] = y
    ws[f"{NOTES}{r}"] = "Notes / Source"
    for c in ["B", "C", *YEARS, NOTES]:
        ws[f"{c}{r}"].font = BOLD
        ws[f"{c}{r}"].border = Border(bottom=THIN)
        ws[f"{c}{r}"].alignment = Alignment(horizontal="center" if c not in ("B", NOTES) else "left")


def section(ws, r, text, last="M"):
    ws[f"B{r}"] = text
    for col in range(2, ord(last) - 63):
        cell = ws.cell(row=r, column=col)
        cell.fill = SECTION_FILL
        cell.font = SECTION


def put(ws, ref, value, kind, fmt=None):
    ws[ref] = value
    ws[ref].font = {"input": BLUE, "link": GREEN, "calc": BLACK}[kind]
    if kind == "input":
        ws[ref].fill = INPUT_FILL
    if fmt:
        ws[ref].number_format = FMT[fmt]


def widths(ws, spec):
    for col, w in spec.items():
        ws.column_dimensions[col].width = w


# ---------------------------------------------------------------- Inputs
INPUT_ROWS = {}  # key -> row, so the DCF tab references by name, never by retyped number


def build_inputs(wb):
    ws = wb.create_sheet("Inputs")
    ws["B1"] = "Inputs: the only tab you type on"
    ws["B1"].font = TITLE
    ws["B2"] = ("Type into the yellow cells (blue font). Find each number with the Guide # in column M "
                "(NOC_DCF_Source_Guide_v1.pdf). Write what you used in column M.")
    header_row(ws, 4)

    rows = [
        ("sec", "A. Historicals (10-K FY2025, filed 2026-01-27)"),
        ("rev", "Revenue (Total sales)", "$mm", "hist", "mm", "Guide A1"),
        ("ebit", "Operating income (EBIT)", "$mm", "hist", "mm", "Guide A2"),
        ("da", "Depreciation & amortization", "$mm", "hist", "mm", "Guide A3"),
        ("capex", "Capital expenditures (type as a POSITIVE number)", "$mm", "hist", "mm", "Guide A4"),
        ("sbc", "Stock-based compensation", "$mm", "hist", "mm", "Guide A5"),
        ("wc", "Change in working capital (sign as shown; negative = cash used)", "$mm", "hist", "mm", "Guide A6"),
        ("ebt", "Earnings before income taxes", "$mm", "hist", "mm", "Guide A7"),
        ("tax", "Federal and foreign income tax expense", "$mm", "hist", "mm", "Guide A8"),
        ("gap",),
        ("sec", "B. Market data (one pricing date for everything)"),
        ("valdate", "Valuation date (date of the share price below)", "date", "one", "date", "Guide B1"),
        ("fye", "End of fiscal year 2026", "date", "one", "date", "Guide B2"),
        ("price", "Share price (close on the valuation date)", "$/share", "one", "usd", "Guide B3"),
        ("shares", "Diluted shares outstanding", "mm", "one", "shr", "Guide B4"),
        ("debt", "Total debt (current portion + long-term)", "$mm", "one", "mm", "Guide B5"),
        ("cash", "Cash and cash equivalents", "$mm", "one", "mm", "Guide B6"),
        ("gap",),
        ("sec", "C. Cost of capital"),
        ("rf", "Risk-free rate (10-year Treasury)", "%", "one", "pct", "Guide C1"),
        ("erp", "Equity risk premium", "%", "one", "pct", "Guide C2"),
        ("beta", "Equity beta", "x", "one", "yrs", "Guide C3"),
        ("kd", "Pre-tax cost of debt", "%", "one", "pct", "Guide C4"),
        ("tm", "Marginal tax rate", "%", "one", "pct", "Guide C5"),
        ("gap",),
        ("sec", "D. Projection assumptions (one value per year)"),
        ("g_rev", "Revenue growth", "%", "proj", "pct", "Guide D1"),
        ("m_ebit", "EBIT margin", "% of rev", "proj", "pct", "Guide D2"),
        ("p_da", "D&A", "% of rev", "proj", "pct", "Guide D3"),
        ("p_capex", "Capex", "% of rev", "proj", "pct", "Guide D4"),
        ("p_sbc", "Stock-based compensation", "% of rev", "proj", "pct", "Guide D5"),
        ("p_wc", "Working-capital investment", "% of rev increase", "proj", "pct", "Guide D6"),
        ("t_ebit", "Tax rate on EBIT", "%", "proj", "pct", "Guide D7"),
        ("gap",),
        ("sec", "E. Terminal value"),
        ("tg", "Perpetual growth rate (after FY2030)", "%", "one", "pct", "Guide E1"),
        ("tmult", "Exit EV / EBITDA multiple (on FY2030 EBITDA)", "x", "one", "x", "Guide E2"),
    ]
    r = 5
    for row in rows:
        if row[0] == "gap":
            r += 1
            continue
        if row[0] == "sec":
            section(ws, r, row[1])
            r += 1
            continue
        key, label, unit, span, fmt, guide = row
        ws[f"B{r}"], ws[f"C{r}"], ws[f"{NOTES}{r}"] = label, unit, guide
        cols = {"hist": HIST, "proj": PROJ, "one": ["D"]}[span]
        for c in cols:
            put(ws, f"{c}{r}", None, "input", fmt)
        INPUT_ROWS[key] = r
        r += 1
    widths(ws, {"A": 2, "B": 58, "C": 16, **{c: 11 for c in YEARS}, "L": 2, NOTES: 48})
    ws.freeze_panes = "D5"
    return ws


def I(key, col="D", absolute=True):
    r = INPUT_ROWS[key]
    return f"Inputs!${col}${r}" if absolute else f"Inputs!{col}{r}"


# ---------------------------------------------------------------- DCF
DCF = {}


def build_dcf(wb):
    ws = wb.create_sheet("DCF")
    ws["B1"] = "DCF: no typing on this tab"
    ws["B1"].font = TITLE
    ws["B2"] = "Black = formula, green = link to Inputs. It fills in as Inputs are filled; grey errors mean an input is still blank."
    header_row(ws, 4)
    r = 5

    def line(key, label, unit, fmt, cells, note=""):
        nonlocal r
        ws[f"B{r}"], ws[f"C{r}"] = label, unit
        if note:
            ws[f"{NOTES}{r}"] = note
        for c, (formula, kind) in cells.items():
            put(ws, f"{c}{r}", formula.replace("#", str(r)) if formula else formula, kind, fmt)
        DCF[key] = r
        r += 1

    def prev(c):
        return chr(ord(c) - 1)

    section(ws, r, "1. Historical ratios: use these to set section D on Inputs"); r += 1
    line("h_g", "Revenue growth", "%", "pct",
         {c: (f"={I('rev', c, False)}/{I('rev', prev(c), False)}-1", "link") for c in HIST[1:]})
    line("h_m", "EBIT margin", "%", "pct",
         {c: (f"={I('ebit', c, False)}/{I('rev', c, False)}", "link") for c in HIST})
    line("h_da", "D&A % of revenue", "%", "pct",
         {c: (f"={I('da', c, False)}/{I('rev', c, False)}", "link") for c in HIST})
    line("h_cx", "Capex % of revenue", "%", "pct",
         {c: (f"={I('capex', c, False)}/{I('rev', c, False)}", "link") for c in HIST})
    line("h_sbc", "SBC % of revenue", "%", "pct",
         {c: (f"={I('sbc', c, False)}/{I('rev', c, False)}", "link") for c in HIST})
    line("h_wc", "Working-capital investment % of revenue increase", "%", "pct",
         {c: (f"=-{I('wc', c, False)}/({I('rev', c, False)}-{I('rev', prev(c), False)})", "link") for c in HIST[1:]},
         "Positive = cash tied up as revenue grew. Swings year to year; average it.")
    line("h_t", "Effective tax rate", "%", "pct",
         {c: (f"={I('tax', c, False)}/{I('ebt', c, False)}", "link") for c in HIST})
    r += 1

    section(ws, r, "2. Unlevered free cash flow ($mm). Cash out is negative"); r += 1
    rev = r
    line("rev", "Revenue", "$mm", "mm",
         {**{c: (f"={I('rev', c, False)}", "link") for c in HIST},
          **{c: (f"={prev(c)}#*(1+{I('g_rev', c, False)})", "calc") for c in PROJ}})
    line("ebit", "EBIT", "$mm", "mm",
         {**{c: (f"={I('ebit', c, False)}", "link") for c in HIST},
          **{c: (f"={c}{rev}*{I('m_ebit', c, False)}", "calc") for c in PROJ}})
    ebit = DCF["ebit"]
    line("margin", "EBIT margin", "%", "pct", {c: (f"={c}{ebit}/{c}{rev}", "calc") for c in [*HIST, *PROJ]})
    line("taxes", "Less: taxes on EBIT", "$mm", "mm", {c: (f"=-{c}{ebit}*{I('t_ebit', c, False)}", "calc") for c in PROJ})
    line("nopat", "NOPAT", "$mm", "mm", {c: (f"={c}{ebit}+{c}{DCF['taxes']}", "calc") for c in PROJ})
    line("da", "Plus: D&A", "$mm", "mm", {c: (f"={c}{rev}*{I('p_da', c, False)}", "calc") for c in PROJ})
    line("capex", "Less: capex", "$mm", "mm", {c: (f"=-{c}{rev}*{I('p_capex', c, False)}", "calc") for c in PROJ})
    line("sbc", "Less: stock-based compensation", "$mm", "mm",
         {c: (f"=-{c}{rev}*{I('p_sbc', c, False)}", "calc") for c in PROJ},
         "SBC treated as a cash cost, so the share count is not diluted for future grants.")
    line("wc", "Less: increase in working capital", "$mm", "mm",
         {c: (f"=-({c}{rev}-{prev(c)}{rev})*{I('p_wc', c, False)}", "calc") for c in PROJ})
    line("ufcf", "Unlevered free cash flow", "$mm", "mm",
         {c: (f"={c}{DCF['nopat']}+{c}{DCF['da']}+{c}{DCF['capex']}+{c}{DCF['sbc']}+{c}{DCF['wc']}", "calc") for c in PROJ})
    line("ebitda", "EBITDA (EBIT + D&A)", "$mm", "mm",
         {**{c: (f"={c}{ebit}+{I('da', c, False)}", "link") for c in HIST},
          **{c: (f"={c}{ebit}+{c}{DCF['da']}", "calc") for c in PROJ}})
    for c in [*HIST, *PROJ]:
        ws[f"{c}{DCF['ufcf']}"].font = BOLD if c in PROJ else ws[f"{c}{DCF['ufcf']}"].font
    r += 1

    section(ws, r, "3. Discounting (mid-year convention, stub for the rest of FY2026)"); r += 1
    line("valdate", "Valuation date", "date", "date", {"D": (f"={I('valdate')}", "link")})
    line("stub", "Fraction of FY2026 still ahead of the valuation date", "years", "yrs",
         {"D": (f"=({I('fye')}-{I('valdate')})/365", "link")},
         "Only this share of FY2026 cash flow is counted; the rest is already in the balance sheet.")
    stub = f"$D${DCF['stub']}"
    line("idx", "Year index", "#", None,
         {"G": ("=0", "calc"), **{c: (f"={prev(c)}#+1", "calc") for c in PROJ[1:]}})
    idx = DCF["idx"]
    line("cf", "Cash flow counted", "$mm", "mm",
         {c: (f"={c}{DCF['ufcf']}*IF({c}{idx}=0,{stub},1)", "calc") for c in PROJ})
    line("period", "Discount period (mid-year)", "years", "yrs",
         {c: (f"=IF({c}{idx}=0,{stub}*0.5,{stub}+{c}{idx}-0.5)", "calc") for c in PROJ})
    wacc_row = r + 10  # df, pv, blank, section header, then 7 WACC lines: the assert below holds it
    line("df", "Discount factor", "x", "yrs", {c: (f"=1/(1+$D${wacc_row})^{c}{DCF['period']}", "calc") for c in PROJ})
    line("pv", "PV of cash flow", "$mm", "mm", {c: (f"={c}{DCF['cf']}*{c}{DCF['df']}", "calc") for c in PROJ})
    r += 1

    section(ws, r, "4. WACC"); r += 1
    line("ke", "Cost of equity (CAPM: rf + beta x ERP)", "%", "pct", {"D": (f"={I('rf')}+{I('beta')}*{I('erp')}", "link")})
    line("kd", "After-tax cost of debt", "%", "pct", {"D": (f"={I('kd')}*(1-{I('tm')})", "link")})
    line("eq_mv", "Market value of equity (price x diluted shares)", "$mm", "mm", {"D": (f"={I('price')}*{I('shares')}", "link")})
    line("debt_mv", "Debt", "$mm", "mm", {"D": (f"={I('debt')}", "link")})
    line("we", "Equity weight", "%", "pct", {"D": (f"=D{DCF['eq_mv']}/(D{DCF['eq_mv']}+D{DCF['debt_mv']})", "calc")})
    line("wd", "Debt weight", "%", "pct", {"D": (f"=D{DCF['debt_mv']}/(D{DCF['eq_mv']}+D{DCF['debt_mv']})", "calc")})
    line("wacc", "WACC", "%", "pct", {"D": (f"=D{DCF['we']}*D{DCF['ke']}+D{DCF['wd']}*D{DCF['kd']}", "calc")})
    assert DCF["wacc"] == wacc_row, (DCF["wacc"], wacc_row)
    ws[f"D{DCF['wacc']}"].font = BOLD
    line("chk_w", "check: weights sum to 100% (should be 0)", "", "pct", {"D": (f"=D{DCF['we']}+D{DCF['wd']}-1", "calc")})
    r += 1

    section(ws, r, "5. Valuation. D = perpetuity growth method, E = exit multiple method"); r += 1
    ws[f"D{r}"], ws[f"E{r}"] = "Perpetuity", "Exit multiple"
    ws[f"D{r}"].font = ws[f"E{r}"].font = BOLD
    r += 1
    W, K = f"$D${DCF['wacc']}", "K"
    line("fin", "FY2030 base (D: UFCF, E: EBITDA)", "$mm", "mm",
         {"D": (f"=K{DCF['ufcf']}", "calc"), "E": (f"=K{DCF['ebitda']}", "calc")})
    line("tv", "Terminal value at end of FY2030", "$mm", "mm",
         {"D": (f"=D{DCF['fin']}*(1+{I('tg')})/({W}-{I('tg')})", "link"), "E": (f"=E{DCF['fin']}*{I('tmult')}", "link")})
    line("n", "Years from valuation date to end of FY2030", "years", "yrs",
         {"D": (f"={stub}+K{idx}", "calc"), "E": (f"=D#", "calc")},
         "Terminal value is discounted from the END of FY2030, not mid-year.")
    line("pv_tv", "PV of terminal value", "$mm", "mm",
         {c: (f"={c}{DCF['tv']}/(1+{W})^{c}{DCF['n']}", "calc") for c in ("D", "E")})
    line("pv_cf", "Sum of PV of FY2026-30 cash flows", "$mm", "mm",
         {"D": (f"=SUM(G{DCF['pv']}:K{DCF['pv']})", "calc"), "E": (f"=D#", "calc")})
    line("ev", "Enterprise value", "$mm", "mm", {c: (f"={c}{DCF['pv_tv']}+{c}{DCF['pv_cf']}", "calc") for c in ("D", "E")})
    line("less_d", "Less: debt", "$mm", "mm", {c: (f"=-{I('debt')}", "link") for c in ("D", "E")})
    line("plus_c", "Plus: cash", "$mm", "mm", {c: (f"={I('cash')}", "link") for c in ("D", "E")},
         "Simple bridge: no pension deficit, leases or minority stakes. See the guide, section F.")
    line("eqv", "Equity value", "$mm", "mm",
         {c: (f"={c}{DCF['ev']}+{c}{DCF['less_d']}+{c}{DCF['plus_c']}", "calc") for c in ("D", "E")})
    line("sh", "Diluted shares", "mm", "shr", {c: (f"={I('shares')}", "link") for c in ("D", "E")})
    line("vps", "Value per share", "$/share", "usd", {c: (f"={c}{DCF['eqv']}/{c}{DCF['sh']}", "calc") for c in ("D", "E")})
    for c in ("D", "E"):
        ws[f"{c}{DCF['vps']}"].font = BOLD
    line("px", "Current share price", "$/share", "usd", {c: (f"={I('price')}", "link") for c in ("D", "E")})
    line("up", "Upside / (downside)", "%", "pct", {c: (f"={c}{DCF['vps']}/{c}{DCF['px']}-1", "calc") for c in ("D", "E")})
    line("tvpct", "Terminal value as % of EV", "%", "pct", {c: (f"={c}{DCF['pv_tv']}/{c}{DCF['ev']}", "calc") for c in ("D", "E")},
         "Over ~75% means the answer is mostly the terminal assumption. Say so in the pitch.")
    line("x_mult", "Cross-check: exit multiple implied by the perpetuity TV", "x", "x",
         {"D": (f"=D{DCF['tv']}/K{DCF['ebitda']}", "calc")},
         "Compare with peer EV/EBITDA. Far off = the two methods disagree; find out why.")
    line("x_g", "Cross-check: perpetual growth implied by the exit-multiple TV", "%", "pct",
         {"E": (f"=(E{DCF['tv']}*{W}-K{DCF['ufcf']})/(E{DCF['tv']}+K{DCF['ufcf']})", "calc")},
         "Above long-run nominal GDP (~4%) means the exit multiple is the optimistic end.")
    line("chk_g", "check: WACC above perpetual growth (should be 0)", "", None,
         {"D": (f"=IF({W}>{I('tg')},0,1)", "link")})

    widths(ws, {"A": 2, "B": 58, "C": 10, **{c: 12 for c in YEARS}, "L": 2, NOTES: 62})
    ws.freeze_panes = "D5"
    ws.conditional_formatting.add(f"D5:K{r}", FormulaRule(formula=["ISERROR(D5)"], font=GREY))
    return ws


# ---------------------------------------------------------------- Sensitivity
def build_sens(wb):
    ws = wb.create_sheet("Sensitivity")
    ws["B1"] = "Sensitivity: value per share"
    ws["B1"].font = TITLE
    ws["B2"] = "Each cell re-runs the whole DCF at that WACC and terminal assumption. Steps are editable."
    ws["B4"], ws["J4"] = "Line", "Notes / Source"
    ws["B4"].font = ws["J4"].font = BOLD
    for rr, label, val, fmt in ((5, "WACC step", 0.005, "pct"), (6, "Perpetual growth step", 0.005, "pct"),
                                (7, "Exit multiple step", 1.0, "x")):
        ws[f"B{rr}"] = label
        put(ws, f"D{rr}", val, "input", fmt)
        ws[f"J{rr}"] = "Template default; change it to widen or narrow the grid"

    W = f"DCF!$D${DCF['wacc']}"
    cf = f"DCF!$G${DCF['cf']}:$K${DCF['cf']}"
    per = f"DCF!$G${DCF['period']}:$K${DCF['period']}"
    n = f"DCF!$D${DCF['n']}"
    bridge = f"-{I('debt')}+{I('cash')}"
    steps = {"D": "-2*", "E": "-", "F": "", "G": "+", "H": "+2*"}

    def grid(top, title, rowvar, rowstep, rowfmt, tv):
        ws[f"B{top}"] = title
        ws[f"B{top}"].font = BOLD
        ws[f"C{top + 1}"] = "WACC >"
        for c, s in steps.items():
            put(ws, f"{c}{top + 1}", f"={W}" if s == "" else f"={W}{s}$D$5", "link", "pct")
        for i, s in enumerate(steps.values()):
            rr = top + 2 + i
            put(ws, f"C{rr}", f"={rowvar}" if s == "" else f"={rowvar}{s}{rowstep}", "link", rowfmt)
            for c in steps:
                w = f"{c}${top + 1}"
                put(ws, f"{c}{rr}",
                    f"=(SUMPRODUCT({cf},1/(1+{w})^{per})+{tv(w, f'$C{rr}')}/(1+{w})^{n}{bridge})/{I('shares')}",
                    "calc", "usd")
        return top + 4  # centre row

    c1 = grid(9, "Perpetuity growth method: WACC (across) x perpetual growth (down)", I("tg"), "$D$6", "pct",
              lambda w, g: f"DCF!$K${DCF['ufcf']}*(1+{g})/({w}-{g})")
    c2 = grid(17, "Exit multiple method: WACC (across) x exit EV/EBITDA (down)", I("tmult"), "$D$7", "x",
              lambda w, m: f"DCF!$K${DCF['ebitda']}*{m}")
    ws.conditional_formatting.add("C9:H23", FormulaRule(formula=["ISERROR(C9)"], font=GREY))

    ws["B25"] = "Value per share moved by 1pt of WACC (perpetuity, at default 0.5% step)"
    put(ws, "D25", f"=(D{c1}-H{c1})/2", "calc", "usd")
    ws["B26"] = "check: perpetuity grid centre equals DCF value per share (should be 0)"
    put(ws, "D26", f"=ROUND(F{c1}-DCF!D{DCF['vps']},6)", "calc", "usd")
    ws["B27"] = "check: exit-multiple grid centre equals DCF value per share (should be 0)"
    put(ws, "D27", f"=ROUND(F{c2}-DCF!E{DCF['vps']},6)", "calc", "usd")
    widths(ws, {"A": 2, "B": 66, "C": 10, "D": 11, "E": 11, "F": 11, "G": 11, "H": 11, "I": 2, "J": 50})
    return ws


# ---------------------------------------------------------------- Cover
def build_cover(wb):
    ws = wb.active
    ws.title = "Cover"
    lines = [
        ("Northrop Grumman (NYSE: NOC): DCF template", TITLE),
        ("Analyst template v1. Built 2026-10-26 from the FY2025 10-K and the Q3 2026 10-Q.", None),
        ("", None),
        ("How to fill it", BOLD),
        ("1. Open NOC_DCF_Source_Guide_v1.pdf next to this file.", None),
        ("2. Inputs tab, top to bottom: every yellow cell has a Guide # in column M. Click the link in the guide, copy the number.", None),
        ("3. Write what you used in column M (e.g. 'FRED DGS10, 2026-10-27 close').", None),
        ("4. Read the historical ratios at the top of the DCF tab, then set the five years of assumptions in section D.", None),
        ("5. Check the two answers (perpetuity and exit multiple) on the DCF tab and the grids on Sensitivity.", None),
        ("6. Every row labelled 'check' must show 0. If one doesn't, something upstream is wrong.", None),
        ("", None),
        ("Conventions", BOLD),
        ("Units: $ millions, except per-share values ($) and shares (millions). Percentages as decimals: type 4.2% or 0.042.", None),
        ("Fiscal year ends December 31. A = actual, E = estimate.", None),
        ("Sign convention: in the cash-flow build, cash going out (taxes, capex, SBC, working capital) is negative.", None),
        ("Colours: blue on yellow = you type it. Black = formula. Green = link to the Inputs tab. Don't overwrite black or green cells.", None),
        ("", None),
        ("Method, kept simple on purpose", BOLD),
        ("Five projection years, FY2026E-FY2030E. Mid-year discounting. Only the part of FY2026 after the valuation date is counted.", None),
        ("Terminal value two ways: perpetuity growth and exit EV/EBITDA, each discounted from the end of FY2030.", None),
        ("WACC by CAPM, market-value weights. Equity value = EV - debt + cash.", None),
        ("Left out in v1: pension deficit, leases, minority stakes. The guide (section F) says when they'd matter.", None),
    ]
    for i, (text, font) in enumerate(lines, start=2):
        ws[f"B{i}"] = text
        if font:
            ws[f"B{i}"].font = font
    widths(ws, {"A": 2, "B": 130})


def fill(wb, data):
    ws = wb["Inputs"]
    for key, val in data.items():
        if key.startswith("_"):
            continue
        r = INPUT_ROWS[key]
        if isinstance(val, list):
            cols = HIST if len(val) == 3 else PROJ
            for c, v in zip(cols, val):
                ws[f"{c}{r}"] = v
        else:
            ws[f"D{r}"] = dt.datetime.fromisoformat(val) if isinstance(val, str) else val


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fill")
    ap.add_argument("--out", default="NOC_DCF_Template_v1.xlsx")
    a = ap.parse_args()
    wb = Workbook()
    build_cover(wb)
    build_inputs(wb)
    build_dcf(wb)
    build_sens(wb)
    if a.fill:
        fill(wb, json.load(open(a.fill, encoding="utf-8")))
    wb.save(a.out)
    print("wrote", a.out, "| rows:", {k: DCF[k] for k in ("ufcf", "wacc", "vps")})


if __name__ == "__main__":
    main()
