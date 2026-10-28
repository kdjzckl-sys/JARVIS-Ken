"""Build the SIMPLE NOC analyst DCF template (v2): one sheet, blank inputs, or a test-filled copy.

    py build_v2.py                                    # -> NOC_DCF_Template_v2.xlsx (blank inputs)
    py build_v2.py --fill test_fill.json --out X.xlsx # same sheet with inputs typed in (verification)

v1 (build.py) stays as the full version: 4 tabs, mid-year, two terminal methods, SBC.
v2 cuts to what a first-pass pitch needs: one tab, end-of-year discounting with a stub for
the rest of FY2026, perpetuity-growth terminal value, one WACC x growth grid.
Column map: D-F = FY2023A-FY2025A, G-K = FY2026E-FY2030E, L = Notes / Source.
Guide numbers in column L point at NOC_DCF_Source_Guide_v2.pdf.
"""
import argparse
import datetime as dt
import json

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

BLUE = Font(name="Calibri", size=11, color="0000FF")
BLACK = Font(name="Calibri", size=11, color="000000")
BOLD = Font(name="Calibri", size=11, bold=True)
TITLE = Font(name="Calibri", size=16, bold=True)
NOTE = Font(name="Calibri", size=10, italic=True, color="595959")
SECTION = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
SECTION_FILL = PatternFill("solid", fgColor="1F3864")
INPUT_FILL = PatternFill("solid", fgColor="FFF2CC")
OUT_FILL = PatternFill("solid", fgColor="DDEBF7")
GREY = Font(color="BFBFBF")
THIN = Side(style="thin", color="BFBFBF")

HIST = ["D", "E", "F"]
PROJ = ["G", "H", "I", "J", "K"]
ALL = HIST + PROJ
YEARS = dict(zip(ALL, ["FY2023A", "FY2024A", "FY2025A", "FY2026E", "FY2027E", "FY2028E", "FY2029E", "FY2030E"]))
NOTES = "L"
GRID = ["D", "E", "F", "G", "H"]

FMT = {"mm": '#,##0;(#,##0)', "pct": '0.0%;(0.0%)', "x": '0.00"x"', "usd": '$#,##0.00',
       "date": 'yyyy-mm-dd', "shr": '#,##0.0', "yrs": '0.00', "f": '0.000'}

ws = None
R = {}  # key -> row; every formula references by key, never by a retyped number


def put(ref, value, kind, fmt=None):
    ws[ref] = value
    ws[ref].font = BLUE if kind == "input" else BLACK
    if kind == "input":
        ws[ref].fill = INPUT_FILL
    if fmt:
        ws[ref].number_format = FMT[fmt]


def section(r, text):
    ws[f"B{r}"] = text
    for col in range(2, 13):
        ws.cell(row=r, column=col).fill = SECTION_FILL
        ws.cell(row=r, column=col).font = SECTION


def line(r, key, label, units, note=""):
    R[key] = r
    ws[f"B{r}"], ws[f"C{r}"] = label, units
    ws[f"C{r}"].alignment = Alignment(horizontal="center")
    if note:
        ws[f"{NOTES}{r}"] = note


def c(key, col="D", absolute=True):
    """Reference to the single-value cell (column D) or a period cell for a key."""
    return f"${col}${R[key]}" if absolute else f"{col}{R[key]}"


def build():
    global ws
    wb = Workbook()
    ws = wb.active
    ws.title = "DCF"
    ws.sheet_view.showGridLines = False

    ws["B1"] = "Northrop Grumman (NYSE: NOC): simple DCF"
    ws["B1"].font = TITLE
    ws["B2"] = ("Type only in the yellow cells (blue font). Each one has a guide # in column L: look it up in "
                "NOC_DCF_Source_Guide_v2.pdf, click the link, copy the number, and write the source + date in column L.")
    ws["B3"] = ("$ millions except per-share ($) and shares (mm). Percentages: type 4.2% or 0.042. Fiscal year = calendar year. "
                "Black = formula, don't type over it. In the cash-flow build, cash going out is negative. Every 'check' row must show 0.")
    for r in (2, 3):
        ws[f"B{r}"].font = NOTE

    r = 5
    ws[f"B{r}"], ws[f"C{r}"] = "Line", "Units"
    for col, y in YEARS.items():
        ws[f"{col}{r}"] = y
    ws[f"{NOTES}{r}"] = "Notes / Source"
    for col in ["B", "C", *ALL, NOTES]:
        ws[f"{col}{r}"].font = BOLD
        ws[f"{col}{r}"].border = Border(bottom=THIN)
        ws[f"{col}{r}"].alignment = Alignment(horizontal="left" if col in ("B", NOTES) else "center")

    # 1. History -------------------------------------------------------------------------------
    section(6, "1. History: type from the FY2025 10-K (it shows all three years)")
    hist = [("rev", "Revenue (Total sales)", "A1"),
            ("ebit", "Operating income (EBIT)", "A2"),
            ("da", "Depreciation & amortization", "A3"),
            ("capex", "Capital expenditures (type as a POSITIVE number)", "A4"),
            ("dwc", "Change in working capital (signs as printed; negative = cash used)", "A5")]
    for i, (key, label, gid) in enumerate(hist):
        row = 7 + i
        line(row, key, label, "$mm", f"Guide {gid}")
        for col in HIST:
            put(f"{col}{row}", None, "input", "mm")

    # 2. Assumptions ---------------------------------------------------------------------------
    section(13, "2. Assumptions: history on the left is calculated for you; type your forecast on the right")
    asm = [("g", "Revenue growth", "%", "D1"),
           ("m", "EBIT margin", "% of rev", "D2"),
           ("dap", "D&A", "% of rev", "D3"),
           ("cxp", "Capex", "% of rev", "D4"),
           ("wcp", "Working-capital investment", "% of rev increase", "D5")]
    for i, (key, label, units, gid) in enumerate(asm):
        line(14 + i, key, label, units, f"Guide {gid}")
    for k, col in enumerate(HIST):
        prev = HIST[k - 1] if k else None
        if prev:
            put(f"{col}{R['g']}", f"={col}{R['rev']}/{prev}{R['rev']}-1", "calc", "pct")
            put(f"{col}{R['wcp']}", f"=-{col}{R['dwc']}/({col}{R['rev']}-{prev}{R['rev']})", "calc", "pct")
        put(f"{col}{R['m']}", f"={col}{R['ebit']}/{col}{R['rev']}", "calc", "pct")
        put(f"{col}{R['dap']}", f"={col}{R['da']}/{col}{R['rev']}", "calc", "pct")
        put(f"{col}{R['cxp']}", f"={col}{R['capex']}/{col}{R['rev']}", "calc", "pct")
    for key in ("g", "m", "dap", "cxp", "wcp"):
        for col in PROJ:
            put(f"{col}{R[key]}", None, "input", "pct")

    # 4. Market data and cost of capital (built first so section 3 can reference it) -------------
    section(36, "4. Market data and cost of capital: type in column D, all on one date")
    mkt = [("vdate", "Valuation date (date of the share price)", "date", "B1", "date"),
           ("fyend", "Fiscal year 2026 ends", "date", "B2", "date"),
           ("frac", "Share of FY2026 still ahead of the valuation date", "years", "", "yrs"),
           ("px", "Share price (close on the valuation date)", "$/share", "B3", "usd"),
           ("sh", "Diluted shares outstanding", "mm", "B4", "shr"),
           ("debt", "Total debt (current portion + long-term)", "$mm", "B5", "mm"),
           ("cash", "Cash and cash equivalents", "$mm", "B6", "mm"),
           ("rf", "Risk-free rate (10-year Treasury)", "%", "C1", "pct"),
           ("erp", "Equity risk premium", "%", "C2", "pct"),
           ("beta", "Equity beta", "x", "C3", "x"),
           ("kd", "Pre-tax cost of debt", "%", "C4", "pct"),
           ("tax", "Tax rate (on EBIT and on the debt tax shield)", "%", "C5", "pct"),
           ("tg", "Terminal growth rate (after FY2030)", "%", "E1", "pct")]
    for i, (key, label, units, gid, fmt) in enumerate(mkt):
        line(37 + i, key, label, units, f"Guide {gid}" if gid else "")
        put(f"D{37 + i}", None, "input", fmt)
    put(f"D{R['fyend']}", dt.date(2026, 12, 31), "input", "date")
    ws[f"{NOTES}{R['fyend']}"] = "Guide B2. Pre-filled: NOC's fiscal year is the calendar year (10-K cover)."
    put(f"D{R['frac']}", f"=({c('fyend')}-{c('vdate')})/365", "calc", "yrs")
    ws[f"{NOTES}{R['frac']}"] = "Only this share of FY2026 cash flow is counted; the rest is already in the cash balance."

    # 3. Free cash flow ------------------------------------------------------------------------
    section(20, "3. Unlevered free cash flow ($mm): no typing")
    fcf = [("frev", "Revenue", "$mm"), ("febit", "EBIT", "$mm"), ("ftax", "Less: tax on EBIT", "$mm"),
           ("nopat", "NOPAT", "$mm"), ("fda", "Plus: D&A", "$mm"), ("fcx", "Less: capex", "$mm"),
           ("fwc", "Less: working-capital investment", "$mm"), ("ufcf", "Unlevered free cash flow", "$mm"),
           ("cnt", "Cash flow still to come (FY2026: only the part after the valuation date)", "$mm"),
           ("per", "Years from valuation date to end of fiscal year", "years"),
           ("df", "Discount factor", "x"), ("pv", "Present value", "$mm")]
    for i, (key, label, units) in enumerate(fcf):
        line(21 + i, key, label, units)
    for col in HIST:
        put(f"{col}{R['frev']}", f"={col}{R['rev']}", "calc", "mm")
        put(f"{col}{R['febit']}", f"={col}{R['ebit']}", "calc", "mm")
    for k, col in enumerate(PROJ):
        prev = (HIST + PROJ)[ALL.index(col) - 1]
        put(f"{col}{R['frev']}", f"={prev}{R['frev']}*(1+{col}{R['g']})", "calc", "mm")
        put(f"{col}{R['febit']}", f"={col}{R['frev']}*{col}{R['m']}", "calc", "mm")
        put(f"{col}{R['ftax']}", f"=-{col}{R['febit']}*{c('tax')}", "calc", "mm")
        put(f"{col}{R['nopat']}", f"={col}{R['febit']}+{col}{R['ftax']}", "calc", "mm")
        put(f"{col}{R['fda']}", f"={col}{R['frev']}*{col}{R['dap']}", "calc", "mm")
        put(f"{col}{R['fcx']}", f"=-{col}{R['frev']}*{col}{R['cxp']}", "calc", "mm")
        put(f"{col}{R['fwc']}", f"=-({col}{R['frev']}-{prev}{R['frev']})*{col}{R['wcp']}", "calc", "mm")
        put(f"{col}{R['ufcf']}", f"={col}{R['nopat']}+{col}{R['fda']}+{col}{R['fcx']}+{col}{R['fwc']}", "calc", "mm")
        if k == 0:
            put(f"{col}{R['cnt']}", f"={col}{R['ufcf']}*{c('frac')}", "calc", "mm")
            put(f"{col}{R['per']}", f"={c('frac')}", "calc", "yrs")
        else:
            put(f"{col}{R['cnt']}", f"={col}{R['ufcf']}", "calc", "mm")
            put(f"{col}{R['per']}", f"={prev}{R['per']}+1", "calc", "yrs")
        put(f"{col}{R['pv']}", f"={col}{R['cnt']}*{col}{R['df']}", "calc", "mm")
    ws[f"{NOTES}{R['per']}"] = "End-of-year discounting: each year's cash is treated as arriving on Dec 31."
    for col in ALL:
        ws[f"{col}{R['ufcf']}"].font = BOLD
        ws[f"{col}{R['ufcf']}"].border = Border(top=THIN)

    # 5. WACC ----------------------------------------------------------------------------------
    section(51, "5. WACC: no typing")
    wacc = [("ke", "Cost of equity (CAPM: risk-free + beta x ERP)", "%", f"={c('rf')}+{c('beta')}*{c('erp')}", "pct"),
            ("kdat", "After-tax cost of debt", "%", f"={c('kd')}*(1-{c('tax')})", "pct"),
            ("mve", "Market value of equity (price x diluted shares)", "$mm", f"={c('px')}*{c('sh')}", "mm"),
            ("we", "Equity weight", "%", None, "pct"),
            ("wd", "Debt weight", "%", None, "pct"),
            ("wacc", "WACC", "%", None, "pct")]
    for i, (key, label, units, f, fmt) in enumerate(wacc):
        line(52 + i, key, label, units)
    for key, label, units, f, fmt in wacc:
        if f:
            put(f"D{R[key]}", f, "calc", fmt)
    put(f"D{R['we']}", f"={c('mve')}/({c('mve')}+{c('debt')})", "calc", "pct")
    put(f"D{R['wd']}", f"={c('debt')}/({c('mve')}+{c('debt')})", "calc", "pct")
    put(f"D{R['wacc']}", f"={c('we')}*{c('ke')}+{c('wd')}*{c('kdat')}", "calc", "pct")
    ws[f"B{R['wacc']}"].font = BOLD
    for col in PROJ:  # discount factors now that the WACC row exists
        put(f"{col}{R['df']}", f"=1/(1+{c('wacc')})^{col}{R['per']}", "calc", "f")

    # 6. Value per share -----------------------------------------------------------------------
    section(59, "6. Value per share: no typing")
    R.update({k: 60 + i for i, k in enumerate(["spv", "tv", "pvtv", "ev"])})
    val = [("spv", "Sum of PV of FY2026-FY2030 cash flows", "$mm", f"=SUM(G{R['pv']}:K{R['pv']})", "mm"),
           ("tv", "Terminal value at end of FY2030 (perpetuity growth)", "$mm",
            f"=K{R['ufcf']}*(1+{c('tg')})/({c('wacc')}-{c('tg')})", "mm"),
           ("pvtv", "PV of terminal value", "$mm", f"={c('tv')}*$K${R['df']}", "mm"),
           ("ev", "Enterprise value", "$mm", None, "mm"),
           ("ldebt", "Less: total debt", "$mm", f"=-{c('debt')}", "mm"),
           ("pcash", "Plus: cash", "$mm", f"={c('cash')}", "mm"),
           ("eqv", "Equity value", "$mm", None, "mm"),
           ("vps", "Value per share", "$/share", None, "usd"),
           ("cpx", "Current share price", "$/share", f"={c('px')}", "usd"),
           ("up", "Upside / (downside)", "%", None, "pct"),
           ("tvpct", "Terminal value as % of enterprise value", "%", None, "pct"),
           ("chk1", "check: WACC above terminal growth (should be 0)", "", f"=IF({c('wacc')}>{c('tg')},0,1)", None)]
    for i, (key, label, units, f, fmt) in enumerate(val):
        line(60 + i, key, label, units)
    for key, label, units, f, fmt in val:
        if f:
            put(f"D{R[key]}", f, "calc", fmt)
    put(f"D{R['ev']}", f"={c('spv')}+{c('pvtv')}", "calc", "mm")
    put(f"D{R['eqv']}", f"={c('ev')}+{c('ldebt')}+{c('pcash')}", "calc", "mm")
    put(f"D{R['vps']}", f"={c('eqv')}/{c('sh')}", "calc", "usd")
    put(f"D{R['up']}", f"={c('vps')}/{c('cpx')}-1", "calc", "pct")
    put(f"D{R['tvpct']}", f"={c('pvtv')}/{c('ev')}", "calc", "pct")
    ws[f"{NOTES}{R['tvpct']}"] = "Over ~75% means the answer is mostly the terminal assumption. Say so in the pitch."
    ws[f"{NOTES}{R['ldebt']}"] = "Simple bridge: no pension deficit, leases or minority stakes (guide, section F)."
    for key in ("ev", "eqv", "vps", "up"):
        ws[f"B{R[key]}"].font = BOLD
        ws[f"D{R[key]}"].font = BOLD
    ws[f"D{R['vps']}"].fill = OUT_FILL

    # 7. Sensitivity ---------------------------------------------------------------------------
    section(73, "7. Sensitivity: value per share at WACC (across) x terminal growth (down)")
    line(74, "ws", "WACC step", "%", "Template default; change it to widen or narrow the grid")
    line(75, "gs", "Terminal growth step", "%", "Template default; change it to widen or narrow the grid")
    put("D74", 0.005, "input", "pct")
    put("D75", 0.005, "input", "pct")
    ws["C77"] = "growth \\ WACC"
    ws["C77"].font = BOLD
    for j, col in enumerate(GRID):
        put(f"{col}77", f"={c('wacc')}{'+' if j >= 2 else '-'}{abs(j - 2)}*{c('ws')}" if j != 2 else f"={c('wacc')}",
            "calc", "pct")
        ws[f"{col}77"].font = BOLD
    for i in range(5):
        row = 78 + i
        put(f"C{row}", f"={c('tg')}{'+' if i >= 2 else '-'}{abs(i - 2)}*{c('gs')}" if i != 2 else f"={c('tg')}",
            "calc", "pct")
        ws[f"C{row}"].font = BOLD
        for col in GRID:
            w, g = f"{col}$77", f"$C{row}"
            put(f"{col}{row}",
                f"=(SUMPRODUCT($G${R['cnt']}:$K${R['cnt']},1/(1+{w})^$G${R['per']}:$K${R['per']})"
                f"+$K${R['ufcf']}*(1+{g})/({w}-{g})/(1+{w})^$K${R['per']}"
                f"-{c('debt')}+{c('cash')})/{c('sh')}", "calc", "usd")
    ws["F80"].fill = OUT_FILL
    line(84, "chk2", "check: grid centre equals value per share (should be 0)", "")
    put("D84", f"=ROUND(F80-{c('vps')},6)", "calc")
    line(85, "pt", "Value per share moved by 1pt of WACC", "$/share")
    put("D85", f"=(D80-H80)/(4*{c('ws')})/100", "calc", "usd")

    # cosmetics ----------------------------------------------------------------------------------
    for col, w in {"A": 2, "B": 60, "C": 15, NOTES: 70, **{x: 12 for x in ALL}}.items():
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "D6"
    ws.conditional_formatting.add("C6:K85", FormulaRule(formula=["ISERROR(C6)"], font=GREY))
    ws.print_area = "B1:L85"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToHeight = 0
    return wb


def fill(wb, path):
    """Type test inputs into the yellow cells. JSON: {"key": value | [5 or 3 values]}."""
    data = json.loads(open(path, encoding="utf-8").read())
    for key, v in data.items():
        if isinstance(v, list):
            cols = HIST if len(v) == 3 else PROJ
            for col, x in zip(cols, v):
                ws[f"{col}{R[key]}"] = x
        else:
            ws[f"D{R[key]}"] = dt.date.fromisoformat(v) if isinstance(v, str) else v


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--fill")
    ap.add_argument("--out", default="NOC_DCF_Template_v2.xlsx")
    a = ap.parse_args()
    book = build()
    if a.fill:
        fill(book, a.fill)
    book.save(a.out)
    print("wrote", a.out)
