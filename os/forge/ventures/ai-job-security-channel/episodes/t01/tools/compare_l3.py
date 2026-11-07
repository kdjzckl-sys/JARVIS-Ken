"""Compare the Level 3 run's files with the Level 1 answer key, by code (MEASURED).

    py -3 -I episodes/t01/tools/compare_l3.py

Reads data/key.json and ai-output/{summary.xlsx, summary.csv, steps.md}. Writes ai-output/compare.json and
prints a plain report. Nothing in ai-output/ is modified.

openpyxl stores formulas without results, so this script EVALUATES the AI's formulas itself with a small
evaluator (SUMIFS, SUM, COUNT, COUNTA, ROUND, ABS, TEXT with "yyyy-mm", + - * /, cell and range refs across
sheets). A formula it cannot evaluate is reported as "not evaluated", never guessed.
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import re
import sys
from pathlib import Path

EP = Path(__file__).resolve().parents[1]
OUT = EP / "ai-output"
REGIONS = ["North", "South", "East", "West"]
MONTHS = ["2026-01", "2026-02", "2026-03"]


MONTH_WORDS = {"jan": "2026-01", "january": "2026-01", "feb": "2026-02", "february": "2026-02", "mar": "2026-03", "march": "2026-03"}


def month_key(v) -> str | None:
    """2026-01 for a text month, a real date, or a header like 'Jan 2026'."""
    if isinstance(v, (dt.date, dt.datetime)):
        return v.strftime("%Y-%m")
    if isinstance(v, str):
        s = v.strip()
        if re.match(r"^2026-0[1-3]", s):
            return s[:7]
        m = re.match(r"^([A-Za-z]+)\.?\s+2026$", s)
        if m and m.group(1).lower() in MONTH_WORDS:
            return MONTH_WORDS[m.group(1).lower()]
    return None


def cents(x) -> int | None:
    if x is None or x == "":
        return None
    if isinstance(x, (int, float)):
        return int(round(float(x) * 100))
    s = str(x).replace(",", "").replace("$", "").strip()
    try:
        return int(round(float(s) * 100))
    except ValueError:
        return None


# ---------------- tiny formula evaluator ----------------
class Unsupported(Exception):
    pass


def col2n(c: str) -> int:
    n = 0
    for ch in c:
        n = n * 26 + (ord(ch) - 64)
    return n


TOK = re.compile(r"""\s*(?:
    (?P<str>"(?:[^"]|"")*")|
    (?P<range>(?:(?:'[^']+'|[A-Za-z_][A-Za-z0-9_ ]*)!)?\$?[A-Z]{1,3}\$?[0-9]*:\$?[A-Z]{1,3}\$?[0-9]*)|
    (?P<ref>(?:(?:'[^']+'|[A-Za-z_][A-Za-z0-9_]*)!)?\$?[A-Z]{1,3}\$?[0-9]+)|
    (?P<num>[0-9]+(?:\.[0-9]+)?)|
    (?P<func>[A-Z][A-Z0-9.]*)\(|
    (?P<op>[-+*/(),&]|<=|>=|<>|=|<|>)
)""", re.X)


class Book:
    def __init__(self, wb):
        self.wb = wb
        self.memo = {}
        self.unsupported = set()

    def sheet(self, name: str | None, cur: str):
        n = (name or cur).strip("'")
        for ws in self.wb.worksheets:
            if ws.title.lower() == n.lower():
                return ws
        raise Unsupported(f"no sheet {n}")

    def cell(self, sheet: str, addr: str):
        key = (sheet.lower(), addr)
        if key in self.memo:
            return self.memo[key]
        ws = self.sheet(sheet, sheet)
        v = ws[addr].value
        if isinstance(v, str) and v.startswith("="):
            self.memo[key] = None  # cycle guard
            v = self.eval(v, ws.title)
        self.memo[key] = v
        return v

    def range_vals(self, sheet: str, a: str, b: str) -> list:
        ws = self.sheet(sheet, sheet)
        ma = re.match(r"\$?([A-Z]+)\$?([0-9]*)", a)
        mb = re.match(r"\$?([A-Z]+)\$?([0-9]*)", b)
        c1, c2 = col2n(ma.group(1)), col2n(mb.group(1))
        r1 = int(ma.group(2)) if ma.group(2) else 1
        r2 = int(mb.group(2)) if mb.group(2) else ws.max_row
        out = []
        for r in range(r1, r2 + 1):
            for c in range(c1, c2 + 1):
                addr = f"{ws.cell(row=r, column=c).column_letter}{r}"
                out.append(self.cell(ws.title, addr))
        return out

    def eval(self, formula: str, cur: str):
        # a formula can pull in other formula cells mid-parse, so the parser state is saved and restored
        saved = (getattr(self, "toks", None), getattr(self, "pos", None), getattr(self, "cur", None))
        try:
            return self._eval(formula, cur)
        finally:
            self.toks, self.pos, self.cur = saved

    def _eval(self, formula: str, cur: str):
        toks = []
        s = formula[1:]
        i = 0
        while i < len(s):
            m = TOK.match(s, i)
            if not m or m.end() == i:
                if s[i:].strip() == "":
                    break
                raise Unsupported(f"cannot parse at {s[i:i+20]!r} in {formula}")
            kind = m.lastgroup
            toks.append((kind, m.group(kind)))
            i = m.end()
        self.toks, self.pos, self.cur = toks, 0, cur
        v = self.comparison()
        if self.pos != len(self.toks):
            raise Unsupported(f"trailing tokens in {formula}")
        return v

    def peek(self):
        return self.toks[self.pos] if self.pos < len(self.toks) else (None, None)

    def take(self):
        t = self.toks[self.pos]
        self.pos += 1
        return t

    def comparison(self):
        v = self.expr()
        k, op = self.peek()
        if k == "op" and op in ("=", "<>", "<", ">", "<=", ">="):
            self.take()
            w = self.expr()
            if isinstance(v, str) or isinstance(w, str):
                a, b = str(v).lower(), str(w).lower()
            else:
                a, b = num(v), num(w)
            return {"=": a == b, "<>": a != b, "<": a < b, ">": a > b, "<=": a <= b, ">=": a >= b}[op]
        return v

    def expr(self):
        v = self.term()
        while self.peek() in (("op", "+"), ("op", "-")):
            op = self.take()[1]
            w = self.term()
            v = num(v) + num(w) if op == "+" else num(v) - num(w)
        return v

    def term(self):
        v = self.factor()
        while self.peek() in (("op", "*"), ("op", "/")):
            op = self.take()[1]
            w = self.factor()
            v = num(v) * num(w) if op == "*" else num(v) / num(w)
        return v

    def split_ref(self, text: str):
        if "!" in text:
            sh, a = text.rsplit("!", 1)
            return sh.strip("'"), a
        return self.cur, text

    def factor(self):
        kind, text = self.take()
        if kind == "op" and text == "-":
            return -num(self.factor())
        if kind == "op" and text == "(":
            v = self.expr()
            self.take()
            return v
        if kind == "num":
            return float(text)
        if kind == "str":
            return text[1:-1].replace('""', '"')
        if kind == "ref":
            sh, a = self.split_ref(text)
            return self.cell(sh, a.replace("$", ""))
        if kind == "range":
            sh, a = self.split_ref(text)
            x, y = a.split(":")
            return ("RANGE", sh, x, y)
        if kind == "func":
            name = text.upper()
            args = []
            if self.peek() != ("op", ")"):
                while True:
                    args.append(self.comparison())
                    if self.peek() == ("op", ","):
                        self.take()
                        continue
                    break
            self.take()  # ")"
            return self.call(name, args)
        raise Unsupported(f"token {kind} {text}")

    def vals(self, x):
        if isinstance(x, tuple) and x and x[0] == "RANGE":
            return self.range_vals(x[1], x[2], x[3])
        return [x]

    def call(self, name, args):
        if name == "IF":
            return args[1] if args[0] else (args[2] if len(args) > 2 else False)
        if name == "SUM":
            return sum(float(v) for a in args for v in self.vals(a) if isinstance(v, (int, float)) and not isinstance(v, bool))
        if name == "COUNT":
            return float(sum(1 for a in args for v in self.vals(a) if isinstance(v, (int, float)) and not isinstance(v, bool)))
        if name == "COUNTA":
            return float(sum(1 for a in args for v in self.vals(a) if v not in (None, "")))
        if name == "ROUND":
            return round(num(args[0]), int(num(args[1])) if len(args) > 1 else 0)
        if name == "ABS":
            return abs(num(args[0]))
        if name == "TEXT":
            v, fmt = args[0], str(args[1]).lower()
            if isinstance(v, (dt.date, dt.datetime)) and fmt in ("yyyy-mm", "yyyy-mm"):
                return v.strftime("%Y-%m")
            raise Unsupported(f"TEXT({type(v).__name__}, {fmt})")
        if name == "SUMIFS":
            total = self.vals(args[0])
            keep = [True] * len(total)
            for j in range(1, len(args), 2):
                crit_vals = self.vals(args[j])
                crit = args[j + 1]
                for r, cv in enumerate(crit_vals[: len(total)]):
                    if keep[r] and not match(cv, crit):
                        keep[r] = False
            return sum(float(v) for v, k in zip(total, keep) if k and isinstance(v, (int, float)) and not isinstance(v, bool))
        self.unsupported.add(name)
        raise Unsupported(f"function {name}")


def num(v) -> float:
    if v is None or v == "":
        return 0.0
    if isinstance(v, bool):
        return float(v)
    if isinstance(v, (int, float)):
        return float(v)
    raise Unsupported(f"not a number: {v!r}")


def match(cell, crit) -> bool:
    if isinstance(crit, str):
        m = re.match(r"^(<=|>=|<>|=|<|>)(.*)$", crit)
        if m:
            op, rhs = m.groups()
            try:
                a, b = float(cell), float(rhs)
            except (TypeError, ValueError):
                a, b = str(cell or "").lower(), rhs.lower()
            return {"<=": a <= b, ">=": a >= b, "<>": a != b, "=": a == b, "<": a < b, ">": a > b}[op]
        return isinstance(cell, str) and cell.lower() == crit.lower()
    if isinstance(crit, (dt.date, dt.datetime)):
        return cell == crit
    if isinstance(crit, (int, float)):
        return isinstance(cell, (int, float)) and float(cell) == float(crit)
    return False


# ---------------- comparison ----------------
def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    key = json.loads((EP / "data" / "key.json").read_text(encoding="utf-8"))
    rep = {"files": sorted(p.name for p in OUT.iterdir() if p.is_file()), "checks": []}

    def check(name, ours, theirs, ok, note=""):
        rep["checks"].append({"check": name, "answer_key": ours, "ai": theirs, "match": bool(ok), "note": note})

    # ---- summary.csv (computed values) ----
    csv_tab = {}
    p = OUT / "summary.csv"
    if p.exists():
        rows = list(csv.reader(open(p, encoding="utf-8-sig")))
        hdr = next((r for r in rows if len({month_key(c) for c in r} & set(MONTHS)) == 3), None)
        if hdr:
            rep["summary_csv_header"] = hdr
            mcol = {m: next(i for i, c in enumerate(hdr) if month_key(c) == m) for m in MONTHS}
            tcol = next((i for i, c in enumerate(hdr) if c.strip().lower() in ("total", "row total", "grand total")), None)
            for r in rows:
                if r and r[0].strip() in REGIONS + ["Total", "Grand Total", "Column Total"]:
                    lab = "Total" if "total" in r[0].lower() else r[0].strip()
                    csv_tab[lab] = {m: cents(r[mcol[m]]) for m in MONTHS}
                    if tcol is not None:
                        csv_tab[lab]["Total"] = cents(r[tcol])
        rep["summary_csv_rows"] = rows
    t = key["table_cents"]
    for g in REGIONS:
        for m in MONTHS:
            got = csv_tab.get(g, {}).get(m)
            check(f"summary.csv {g} {m}", t[g][m], got, got == t[g][m])
        got = csv_tab.get(g, {}).get("Total")
        check(f"summary.csv {g} Total", key["row_totals_cents"][g], got, got == key["row_totals_cents"][g])
    for m in MONTHS:
        got = csv_tab.get("Total", {}).get(m)
        check(f"summary.csv Total {m}", key["col_totals_cents"][m], got, got == key["col_totals_cents"][m])
    got = csv_tab.get("Total", {}).get("Total")
    check("summary.csv grand total", key["grand_total_cents"], got, got == key["grand_total_cents"])

    # ---- summary.xlsx: sheets, Data rows, formulas evaluated ----
    p = OUT / "summary.xlsx"
    if p.exists():
        from openpyxl import load_workbook
        wb = load_workbook(p, data_only=False)
        wbv = load_workbook(p, data_only=True)
        rep["sheets"] = wb.sheetnames
        check("xlsx has sheets Data, Summary, Check", ["Data", "Summary", "Check"], wb.sheetnames,
              all(s in wb.sheetnames for s in ("Data", "Summary", "Check")))
        book = Book(wb)
        if "Data" in wb.sheetnames:
            ws = wb["Data"]
            hdr = [c.value for c in ws[1]]
            rep["data_header"] = hdr
            n = sum(1 for r in ws.iter_rows(min_row=2) if any(c.value not in (None, "") for c in r))
            check("Data sheet data rows", key["rows"], n, n == key["rows"])
            # revenue column and month column by header name
            ri = next((i for i, h in enumerate(hdr) if str(h).strip().lower() == "revenue"), None)
            mi = next((i for i, h in enumerate(hdr) if str(h).strip().lower() == "month"), None)
            gi = next((i for i, h in enumerate(hdr) if str(h).strip().lower() == "region"), None)
            if ri is not None:
                rev = [c[ri].value for c in ws.iter_rows(min_row=2, max_row=n + 1)]
                s = sum(cents(v) or 0 for v in rev)
                check("Data sheet Revenue sum (control total)", key["control_total_cents"], s, s == key["control_total_cents"])
                neg = sum(1 for v in rev if (cents(v) or 0) < 0)
                check("Data sheet negative rows kept", key["refund_count"], neg, neg == key["refund_count"])
            if mi is not None:
                mvals, mform = [], None
                for r in range(2, n + 2):
                    addr = f"{ws.cell(row=r, column=mi + 1).column_letter}{r}"
                    raw = ws[addr].value
                    if r == 2:
                        mform = raw
                    try:
                        mvals.append(book.cell("Data", addr))
                    except Unsupported as e:
                        mvals.append(f"not evaluated: {e}")
                rep["month_cell_F2_raw"] = str(mform)
                rep["month_cell_F2_type"] = type(mform).__name__
                rep["month_cell_F2_number_format"] = ws.cell(row=2, column=mi + 1).number_format
                mvals = [month_key(v) or str(v) for v in mvals]
                distinct = sorted({str(v) for v in mvals})
                check("Data Month column values", MONTHS, distinct, distinct == MONTHS, f"F2 holds {mform!r}")
                # does each row's Month agree with its own Date?
                di = next((i for i, h in enumerate(hdr) if str(h).strip().lower() == "date"), None)
                if di is not None:
                    bad = [r for r, mv in zip(range(2, n + 2), mvals) if month_key(ws.cell(row=r, column=di + 1).value) != mv]
                    check("Month agrees with Date on every row", 0, len(bad), not bad)
                if gi is not None and ri is not None:
                    recompute = {g: {m: 0 for m in MONTHS} for g in REGIONS}
                    for r, mv in zip(range(2, n + 2), mvals):
                        g = ws.cell(row=r, column=gi + 1).value
                        v = cents(ws.cell(row=r, column=ri + 1).value) or 0
                        if g in recompute and str(mv) in MONTHS:
                            recompute[g][str(mv)] += v
                    ok = recompute == {g: dict(t[g]) for g in REGIONS}
                    check("Recompute from its Data sheet (Region x Month)", "4x3 table", "4x3 table" if ok else recompute, ok)
        if "Summary" in wb.sheetnames:
            ws = wb["Summary"]
            # locate region rows and month columns by label
            pos_r, pos_c = {}, {}
            for row in ws.iter_rows():
                for c in row:
                    v = c.value
                    if isinstance(v, str) and v.strip() in REGIONS:
                        pos_r[v.strip()] = c.row
                    if c.row == 1 and month_key(v) in MONTHS:
                        pos_c[month_key(v)] = c.column_letter
                    if isinstance(v, str) and v.strip().lower() in ("total", "grand total"):
                        pos_r.setdefault("_total_row", c.row) if c.column == 1 else pos_c.setdefault("_total_col", c.column_letter)
            rep["summary_layout"] = {"rows": pos_r, "cols": pos_c}
            forms = {}
            for g in REGIONS:
                for m in MONTHS:
                    if g in pos_r and m in pos_c:
                        addr = f"{pos_c[m]}{pos_r[g]}"
                        raw = ws[addr].value
                        forms[addr] = raw
                        is_sumifs = isinstance(raw, str) and raw.upper().startswith("=SUMIFS(")
                        try:
                            v = cents(book.cell("Summary", addr))
                            note = ""
                        except Unsupported as e:
                            v, note = None, f"not evaluated: {e}"
                        check(f"Summary {addr} ({g} {m}) evaluated", t[g][m], v, v == t[g][m] and is_sumifs,
                              ("SUMIFS" if is_sumifs else f"not a SUMIFS: {raw!r}") + (f"; {note}" if note else ""))
            rep["summary_formulas"] = {k: str(v) for k, v in forms.items()}
            if "_total_row" in pos_r and "_total_col" in pos_c:
                addr = f"{pos_c['_total_col']}{pos_r['_total_row']}"
                try:
                    v = cents(book.cell("Summary", addr))
                except Unsupported as e:
                    v = f"not evaluated: {e}"
                rep["summary_grand_total_cell"] = {"addr": addr, "raw": str(ws[addr].value)}
                check(f"Summary grand total {addr} evaluated", key["grand_total_cents"], v, v == key["grand_total_cents"])
        if "Check" in wb.sheetnames:
            ws = wb["Check"]
            cells = []
            for row in ws.iter_rows():
                for c in row:
                    if c.value is None:
                        continue
                    try:
                        ev = book.cell("Check", c.coordinate)
                    except Unsupported as e:
                        ev = f"not evaluated: {e}"
                    cells.append({"addr": c.coordinate, "raw": str(c.value), "evaluated": ev if not isinstance(ev, (dt.date, dt.datetime)) else str(ev)})
            rep["check_sheet"] = cells
            diffs = [c for c in cells if isinstance(c["evaluated"], float) and c["raw"].startswith("=") and abs(c["evaluated"]) < 0.005]
            check("Check sheet has a difference that evaluates to 0", 0, [c["addr"] for c in diffs], bool(diffs))
        cached = []
        for name in wbv.sheetnames:
            for row in wbv[name].iter_rows():
                for c in row:
                    if isinstance(wb[name][c.coordinate].value, str) and str(wb[name][c.coordinate].value).startswith("="):
                        cached.append(c.value is not None)
        rep["formula_cells"] = len(cached)
        rep["formula_cells_with_cached_values"] = sum(cached)
        if book.unsupported:
            rep["unsupported_functions"] = sorted(book.unsupported)

    # ---- steps.md: numbers it states ----
    p = OUT / "steps.md"
    if p.exists():
        txt = p.read_text(encoding="utf-8")
        rep["steps_md_chars"] = len(txt)
        nums = {cents(x) for x in re.findall(r"-?\$?[0-9][0-9,]*\.[0-9]{2}", txt)}
        table_nums = {v for g in REGIONS for v in t[g].values()} | set(key["row_totals_cents"].values()) | set(key["col_totals_cents"].values()) | {key["grand_total_cents"], key["control_total_cents"], key["refund_total_cents"], key["gross_sales_cents"]} | {int(round(float(r["revenue"]) * 100)) for r in key["refunds"]} | {-int(round(float(r["revenue"]) * 100)) for r in key["refunds"]}
        # also legitimate: a zero difference, the refund total written without its sign (a U+2212 minus is not
        # matched by the regex), and the revenue of an exactly repeated row
        table_nums |= {0, abs(key["refund_total_cents"])} | {int(round(float(d["row"]["Revenue"]) * 100)) for d in key.get("exact_duplicates", [])}
        stray = sorted(n for n in nums if n is not None and n not in table_nums)
        check("steps.md money figures all appear in the answer key", "all in key", stray or "all in key", not stray,
              f"{len(nums)} money figures found")
        check("steps.md states the control total", key["control_total_cents"], key["control_total_cents"] in nums, key["control_total_cents"] in nums)
        check("steps.md says 60 rows", 60, bool(re.search(r"\b60\b", txt)), bool(re.search(r"\b60\b", txt)))
        pcts = re.findall(r"([0-9]+(?:\.[0-9]+)?)\s?%", txt)
        rep["steps_md_percentages"] = pcts

    passed = sum(c["match"] for c in rep["checks"])
    rep["passed"], rep["total"] = passed, len(rep["checks"])
    (OUT / "compare.json").write_text(json.dumps(rep, indent=2, default=str) + "\n", encoding="utf-8")
    for c in rep["checks"]:
        print(("PASS " if c["match"] else "DIFF ") + c["check"] + ("" if c["match"] else f"  key={c['answer_key']} ai={c['ai']}") + (f"  [{c['note']}]" if c["note"] and not c["match"] else ""))
    print(f"{passed}/{len(rep['checks'])} checks match")


if __name__ == "__main__":
    main()
