"""Deterministic workbook audit: the mechanical errors a reviewer catches first.

    py os/career/modeling/bin/audit_xlsx.py MODEL.xlsx            # report; exit 1 on any ERROR
    py os/career/modeling/bin/audit_xlsx.py MODEL.xlsx --strict   # exit 1 on any WARN too
    py os/career/modeling/bin/audit_xlsx.py MODEL.xlsx --sheet DCF --show 40

ERROR  cached #REF!/#DIV/0!/#VALUE!/#N/A/#NAME?; a "check" row that is not ~0; an external-workbook link.
WARN   a constant typed into a formula (=B5*1.03); a cell whose formula breaks the pattern of the
       cells on both sides of it; a typed number sitting between two consistent formulas (a plug);
       a row of typed inputs with nothing in the sheet's Notes/Source column.
INFO   formulas with no cached value (openpyxl-built files need an Excel recalc: recalc.ps1); hidden sheets.

It reads the file and judges mechanics only. Whether an assumption is any good is the reviewer's job.
Class C: no model, no network.
"""
import argparse
import re
import sys
from collections import defaultdict

try:
    import openpyxl
    from openpyxl.formula.tokenizer import Tokenizer
    from openpyxl.formula.translate import Translator
    from openpyxl.utils import get_column_letter
except ImportError:
    sys.exit("openpyxl missing. Run with `py`, not `python`.")

ERRORS = ("#REF!", "#DIV/0!", "#VALUE!", "#N/A", "#NAME?", "#NUM!", "#NULL!")
SAFE_CONSTANTS = {0, 1, 2, 4, 12, 100, 365, 366, 1000, 1e6, 0.5}
ARITH = {"+", "-", "*", "/", "^"}
EXT_LINK = re.compile(r"\[[^\]]*\.xl[a-z]*\]|\[\d+\]", re.I)


def is_formula(v):
    return isinstance(v, str) and v.startswith("=")


def is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def norm(f):
    return re.sub(r"\s+", "", f).upper()


def embedded_constants(formula):
    try:
        toks = Tokenizer(formula).items
    except Exception:
        return []
    hits = []
    for i, t in enumerate(toks):
        if t.type != "OPERAND" or t.subtype != "NUMBER":
            continue
        try:
            val = float(t.value)
        except ValueError:
            continue
        if val in SAFE_CONSTANTS:
            continue
        prev = toks[i - 1] if i else None
        nxt = toks[i + 1] if i + 1 < len(toks) else None
        if any(x is not None and x.type == "OPERATOR-INFIX" and x.value in ARITH for x in (prev, nxt)):
            hits.append(t.value)
    return hits


def translates(src_formula, src_coord, dst_coord, dst_formula):
    try:
        return norm(Translator(src_formula, origin=src_coord).translate_formula(dst_coord)) == norm(dst_formula)
    except Exception:
        return True  # can't tell; don't accuse


AXIS_STEP = re.compile(r"^=\$[A-Z]+\$\d+\s*[+-]\s*[\d.]+$", re.I)  # =$D$8-0.005: a sensitivity axis


def notes_column(ws):
    """A short header cell reading 'Notes', 'Source', 'Notes / Source' (not a title that mentions notes)."""
    for row in ws.iter_rows(min_row=1, max_row=12):
        for c in row:
            if isinstance(c.value, str) and len(c.value) <= 30 and re.search(r"\b(notes?|sources?)\b", c.value, re.I):
                return c.column, c.row
    return None, None


def audit_sheet(ws, wv, find):
    s = {"formulas": 0, "cached": 0, "inputs": 0}
    ncol, nrow = notes_column(ws)
    block_noted = False  # one note can cover a contiguous block of rows (a peer table, a % row under its line)
    for row in ws.iter_rows():
        if all(c.value is None for c in row):
            block_noted = False
            continue
        label = next((c.value for c in row[:4] if isinstance(c.value, str) and not is_formula(c.value)), "")
        typed_inputs, row_cells = [], []
        for c in row:
            v = c.value
            if v is None:
                continue
            row_cells.append(c)
            if is_formula(v):
                s["formulas"] += 1
                cv = wv[c.coordinate].value
                if cv is not None:
                    s["cached"] += 1
                if isinstance(cv, str) and cv.strip() in ERRORS:
                    find("ERROR", ws.title, c.coordinate, f"cached {cv}: {v[:80]}")
                if EXT_LINK.search(v):
                    find("ERROR", ws.title, c.coordinate, f"external workbook link: {v[:80]}")
                consts = [] if AXIS_STEP.match(v.strip()) else embedded_constants(v)
                if consts:
                    find("WARN", ws.title, c.coordinate, f"constant typed into formula ({', '.join(consts)}): {v[:80]}")
            elif is_num(v) and c.column != ncol:
                if isinstance(v, int) and 1990 <= v <= 2100:
                    continue  # a year header
                s["inputs"] += 1
                typed_inputs.append(c)

        # pattern breaks and plugs, left to right within the row
        cells = {c.column: c for c in row_cells}
        for col, c in cells.items():
            left, right = cells.get(col - 1), cells.get(col + 1)
            if not (left and right and is_formula(left.value) and is_formula(right.value)):
                continue
            if not translates(left.value, left.coordinate, right.coordinate, right.value):
                continue  # neighbours disagree with each other; no clear pattern to break
            if is_formula(c.value):
                if not translates(left.value, left.coordinate, c.coordinate, c.value):
                    find("WARN", ws.title, c.coordinate,
                         f"breaks the row pattern: {c.value[:60]}  (neighbours: {left.value[:40]})")
            elif is_num(c.value):
                find("WARN", ws.title, c.coordinate, f"typed {c.value} between consistent formulas (plug?)")

        # check rows must be ~0 / TRUE
        if label and re.search(r"\bcheck\b", label, re.I):
            for c in row_cells:
                cv = wv[c.coordinate].value
                if is_num(cv) and abs(cv) > 0.01:
                    find("ERROR", ws.title, c.coordinate, f"check row '{label[:40]}' = {cv:,.4g}, not 0")
                if cv is False:
                    find("ERROR", ws.title, c.coordinate, f"check row '{label[:40]}' is FALSE")

        # typed inputs need a source: in this row, or once for the contiguous block above it
        if ncol and row[0].row > nrow:
            note = ws.cell(row=row[0].row, column=ncol).value
            if note not in (None, ""):
                block_noted = True
            elif typed_inputs and not block_noted:
                cols = ",".join(get_column_letter(c.column) for c in typed_inputs[:6])
                find("WARN", ws.title, typed_inputs[0].coordinate,
                     f"typed input(s) in {cols} with no note in {get_column_letter(ncol)}{row[0].row}"
                     + (f" ('{label[:40]}')" if label else ""))
    s["notes_col"] = get_column_letter(ncol) if ncol else "-"
    return s


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xlsx")
    ap.add_argument("--sheet", action="append", help="only these sheet(s)")
    ap.add_argument("--strict", action="store_true", help="exit 1 on WARN as well")
    ap.add_argument("--show", type=int, default=15, help="findings listed per severity per sheet")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    wbf = openpyxl.load_workbook(a.xlsx, data_only=False)
    wbv = openpyxl.load_workbook(a.xlsx, data_only=True)
    findings = []

    def find(sev, sheet, cell, msg):
        findings.append((sev, sheet, cell, msg))

    print(f"# Audit: {a.xlsx}\n")
    print(f"{'Sheet':<22}{'formulas':>9}{'cached':>8}{'typed #':>9}{'notes col':>11}{'ERROR':>7}{'WARN':>6}")
    stats = {}
    for ws in wbf.worksheets:
        if a.sheet and ws.title not in a.sheet:
            continue
        if ws.sheet_state != "visible":
            find("INFO", ws.title, "-", f"sheet is {ws.sheet_state}")
        before = len(findings)
        stats[ws.title] = audit_sheet(ws, wbv[ws.title], find)
        mine = findings[before:]
        st = stats[ws.title]
        print(f"{ws.title[:21]:<22}{st['formulas']:>9}{st['cached']:>8}{st['inputs']:>9}{st['notes_col']:>11}"
              f"{sum(f[0] == 'ERROR' for f in mine):>7}{sum(f[0] == 'WARN' for f in mine):>6}")
    if getattr(wbf, "_external_links", None):
        find("ERROR", "-", "-", f"{len(wbf._external_links)} external link(s) in the workbook")

    uncached = sum(st["formulas"] - st["cached"] for st in stats.values())
    if uncached:
        find("INFO", "-", "-", f"{uncached} formula(s) have no cached value: recalc in Excel "
                               "(os/career/modeling/bin/recalc.ps1) before reading numbers or trusting checks")

    by = defaultdict(list)
    for f in findings:
        by[(f[0], f[1])].append(f)
    for sev in ("ERROR", "WARN", "INFO"):
        keys = [k for k in by if k[0] == sev]
        if not keys:
            continue
        print(f"\n## {sev}")
        for k in keys:
            rows = by[k]
            for _, sheet, cell, msg in rows[: a.show]:
                print(f"- {sheet}!{cell}: {msg}")
            if len(rows) > a.show:
                print(f"- {k[1]}: ... and {len(rows) - a.show} more")

    n_err = sum(f[0] == "ERROR" for f in findings)
    n_warn = sum(f[0] == "WARN" for f in findings)
    print(f"\n{n_err} error(s), {n_warn} warning(s).")
    sys.exit(1 if n_err or (a.strict and n_warn) else 0)


if __name__ == "__main__":
    main()
