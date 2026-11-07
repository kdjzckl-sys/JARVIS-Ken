"""t01 practice file + Level 1 answer key. Seeded and deterministic.

    py -3 -I episodes/t01/data/make_data.py        (run from the venture folder or anywhere)

Writes, next to this script:
    sales_q1.csv   the practice file (60 rows, made-up company "Larkspur Supply")
    sales_q1.xlsx  the same rows on one sheet named Data
    key.json       the answer key, machine-readable (used by tools/compare_l3.py)
and one level up:
    manual-key.md  the answer key a person reads

Everything is synthetic: the company, the regions' numbers and the products are made up.
The key is computed by RE-READING sales_q1.csv from disk, not from the generator's memory,
so it is the answer a viewer gets from the file they download (MEASURED).

Layout decision (see NOTES.md): the file has 5 columns, A Date, B Region, C Product, D Units,
E Revenue, so the renderer's drawn grid (letters always start at A, 6 columns max) shows the
real cell addresses. The viewer adds F Month in Level 1 Step 4.
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP = HERE.parent
SEED = 20261106

REGIONS = ["North", "South", "East", "West"]          # the order the Summary sheet lists them
MONTHS = ["2026-01", "2026-02", "2026-03"]
# name, unit price in cents, (min units, max units) for one order
PRODUCTS = [
    ("Copy paper", 4200, (5, 30)),
    ("Toner", 8900, (2, 10)),
    ("Pens", 1250, (4, 30)),
    ("Binders", 1800, (3, 25)),
    ("Desk chair", 14900, (1, 5)),
    ("Labels", 2400, (2, 20)),
    ("Stapler", 1600, (2, 15)),
]
PRICE = {p[0]: p[1] for p in PRODUCTS}
# sales orders per region per month (refunds come on top). North has the bigger accounts;
# West is the region that is adding orders every month.
ORDERS = {"North": (6, 5, 5), "South": (5, 4, 5), "East": (5, 5, 4), "West": (3, 4, 6)}
SIZE = {"North": 1.35, "South": 1.0, "East": 1.0, "West": 1.1}
# returns booked as negative units and negative revenue, the way a sales export shows them
REFUNDS = [
    ("2026-01-27", "East", "Toner", -2),
    ("2026-02-18", "North", "Desk chair", -2),
    ("2026-03-24", "South", "Copy paper", -5),
]


def business_days(month: str) -> list[dt.date]:
    y, m = map(int, month.split("-"))
    d = dt.date(y, m, 1)
    out = []
    while d.month == m:
        if d.weekday() < 5 and d != dt.date(2026, 1, 1):  # weekdays, not New Year's Day
            out.append(d)
        d += dt.timedelta(days=1)
    return out


def money(cents: int) -> str:
    sign = "-" if cents < 0 else ""
    c = abs(cents)
    return f"{sign}{c // 100}.{c % 100:02d}"


def money_c(cents: int) -> str:
    """With thousands separators, the way Excel's #,##0.00 shows it."""
    sign = "-" if cents < 0 else ""
    c = abs(cents)
    return f"{sign}{c // 100:,}.{c % 100:02d}"


def generate() -> list[dict]:
    rng = random.Random(SEED)
    rows = []
    for region in REGIONS:
        for mi, month in enumerate(MONTHS):
            days = business_days(month)
            for _ in range(ORDERS[region][mi]):
                name, price, (lo, hi) = rng.choice(PRODUCTS)
                units = max(1, round(rng.randint(lo, hi) * SIZE[region]))
                rows.append({"date": rng.choice(days), "region": region, "product": name, "units": units, "cents": units * price})
    for d, region, name, units in REFUNDS:
        rows.append({"date": dt.date.fromisoformat(d), "region": region, "product": name, "units": units, "cents": units * PRICE[name]})
    rows.sort(key=lambda r: (r["date"], REGIONS.index(r["region"]), r["product"], r["units"]))
    return rows


def write_files(rows: list[dict]) -> None:
    with open(HERE / "sales_q1.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Date", "Region", "Product", "Units", "Revenue"])
        for r in rows:
            w.writerow([r["date"].isoformat(), r["region"], r["product"], r["units"], money(r["cents"])])

    from openpyxl import Workbook
    from openpyxl.styles import Font

    wb = Workbook()
    ws = wb.active
    ws.title = "Data"
    ws.append(["Date", "Region", "Product", "Units", "Revenue"])
    for c in ws[1]:
        c.font = Font(bold=True)
    for r in rows:
        ws.append([r["date"], r["region"], r["product"], r["units"], r["cents"] / 100])
    for row in ws.iter_rows(min_row=2):
        row[0].number_format = "yyyy-mm-dd"
        row[4].number_format = "#,##0.00"
    for col, width in zip("ABCDE", (12, 10, 13, 8, 12)):
        ws.column_dimensions[col].width = width
    ws.freeze_panes = "A2"
    wb.properties.creator = "make_data.py (synthetic)"
    fixed = dt.datetime(2026, 11, 6, 0, 0, 0)
    wb.properties.created = fixed
    wb.properties.modified = fixed
    wb.save(HERE / "sales_q1.xlsx")


def compute_key() -> dict:
    """Re-read the CSV the viewer gets and compute every Level 1 number from it."""
    with open(HERE / "sales_q1.csv", newline="", encoding="utf-8") as f:
        rd = list(csv.DictReader(f))
    header = list(rd[0].keys())
    cents = lambda s: int(round(float(s) * 100))
    regions_found = sorted({r["Region"] for r in rd})
    months_found = sorted({r["Date"][:7] for r in rd})
    table = {g: {m: 0 for m in MONTHS} for g in REGIONS}
    nrows = {g: {m: 0 for m in MONTHS} for g in REGIONS}
    for r in rd:
        table[r["Region"]][r["Date"][:7]] += cents(r["Revenue"])
        nrows[r["Region"]][r["Date"][:7]] += 1
    row_tot = {g: sum(table[g].values()) for g in REGIONS}
    col_tot = {m: sum(table[g][m] for g in REGIONS) for m in MONTHS}
    grand = sum(row_tot.values())
    control = sum(cents(r["Revenue"]) for r in rd)
    refunds = [r for r in rd if cents(r["Revenue"]) < 0]
    gross = sum(cents(r["Revenue"]) for r in rd if cents(r["Revenue"]) > 0)

    def pct(a: int, b: int) -> float:
        return round((b - a) / a * 100, 1)

    growth = {g: {"jan_feb_pct": pct(table[g]["2026-01"], table[g]["2026-02"]),
                  "feb_mar_pct": pct(table[g]["2026-02"], table[g]["2026-03"]),
                  "jan_mar_pct": pct(table[g]["2026-01"], table[g]["2026-03"]),
                  "grows_every_month": table[g]["2026-01"] < table[g]["2026-02"] < table[g]["2026-03"]} for g in REGIONS}
    leader = max(REGIONS, key=lambda g: row_tot[g])
    second = sorted(REGIONS, key=lambda g: -row_tot[g])[1]
    fastest = max(REGIONS, key=lambda g: growth[g]["jan_mar_pct"])
    return {
        "file": "sales_q1.csv", "seed": SEED, "columns": header, "rows": len(rd), "count_revenue": len(rd),
        "regions_found": regions_found, "months_found": months_found,
        "refunds": [{"date": r["Date"], "region": r["Region"], "product": r["Product"], "units": int(r["Units"]), "revenue": r["Revenue"]} for r in refunds],
        "refund_count": len(refunds), "refund_total_cents": sum(cents(r["Revenue"]) for r in refunds),
        "gross_sales_cents": gross, "control_total_cents": control,
        "table_cents": table, "rows_per_cell": nrows, "row_totals_cents": row_tot, "col_totals_cents": col_tot,
        "grand_total_cents": grand, "check_cents": grand - control,
        "growth": growth, "leader": leader, "second": second, "fastest_jan_mar": fastest,
        "pivot_row_order": sorted(REGIONS),
        "rows_per_month": {m: sum(nrows[g][m] for g in REGIONS) for m in MONTHS},
        "exact_duplicates": dupes(rd),
    }


def dupes(rd: list[dict]) -> list[dict]:
    """Rows that repeat exactly, every column the same. Not planted: whatever the seeded draw produced."""
    seen = {}
    for i, r in enumerate(rd, start=2):  # grid row numbers
        seen.setdefault(tuple(r.values()), []).append(i)
    return [{"row": dict(zip(rd[0].keys(), k)), "grid_rows": v} for k, v in seen.items() if len(v) > 1]


def assert_story(k: dict) -> None:
    """The plan asks for a takeaway with a real answer. Fail loudly if this seed does not give one."""
    rt = k["row_totals_cents"]
    problems = []
    if k["rows"] != 60: problems.append(f"rows {k['rows']} != 60")
    if k["refund_count"] != 3: problems.append("refunds != 3")
    if k["regions_found"] != sorted(REGIONS): problems.append("regions")
    if k["months_found"] != MONTHS: problems.append("months")
    if rt[k["leader"]] < 1.10 * rt[k["second"]]: problems.append("leader is not clearly ahead (10%+)")
    if not k["growth"]["West"]["grows_every_month"]: problems.append("West does not grow every month")
    if k["fastest_jan_mar"] != "West": problems.append(f"fastest grower is {k['fastest_jan_mar']}, not West")
    if k["leader"] == "West": problems.append("leader and grower are the same region")
    if k["check_cents"] != 0: problems.append("check != 0")
    if problems:
        sys.exit("seed does not give the planned story: " + "; ".join(problems))


def write_manual_key(k: dict) -> None:
    t, rt, ct = k["table_cents"], k["row_totals_cents"], k["col_totals_cents"]
    L = []
    L.append("# t01 answer key (Level 1), computed by code\n")
    L.append("**Status:** MEASURED. Written by `data/make_data.py` (seed %d), which re-reads `data/sales_q1.csv` from disk and computes every number below. Do not edit by hand; re-run the script.\n" % k["seed"])
    L.append("**Synthetic:** Larkspur Supply is a made-up office-supply wholesaler. Every row is generated.\n")
    L.append("## Step 1: the question and the columns\n")
    L.append("- Question: net revenue by region by month, Q1 2026.")
    L.append("- File columns: " + ", ".join(f"{chr(65+i)} {c}" for i, c in enumerate(k["columns"])) + ". The viewer adds **F Month** in Step 4.")
    L.append("- Add up **E Revenue**. Group by **B Region** and by month, which comes from **A Date**. Product and Units are not needed for this question.\n")
    L.append("## Step 2: check the rows\n")
    L.append(f"- Data rows: **{k['rows']}** (grid rows 2 to {k['rows'] + 1}).")
    L.append(f"- Region filter lists exactly **{len(k['regions_found'])}** names: {', '.join(k['regions_found'])}.")
    L.append(f"- Months present: {', '.join(k['months_found'])}.")
    L.append(f"- Refund rows (negative Revenue): **{k['refund_count']}**, total **{money_c(k['refund_total_cents'])}**. They stay in: the question is net revenue.")
    for r in k["refunds"]:
        L.append(f"  - {r['date']}, {r['region']}, {r['product']}, {r['units']} units, {money_c(int(round(float(r['revenue'])*100)))}")
    L.append(f"- Sorting Revenue smallest first puts these {k['refund_count']} rows at the top.")
    L.append(f"- Rows per month: " + ", ".join(f"{m}: {n}" for m, n in k["rows_per_month"].items()) + ".")
    if k["exact_duplicates"]:
        for d in k["exact_duplicates"]:
            r = d["row"]
            L.append(f"- Exact repeat (every column the same): {r['Date']}, {r['Region']}, {r['Product']}, {r['Units']} units, {r['Revenue']}, at grid rows {' and '.join(map(str, d['grid_rows']))}. "
                     "The file has no order ID, so a second identical order and a double entry look the same. Keep both and note it for whoever owns the export; every total below includes both.")
        L.append("  - Not planted: the seeded random draw produced it. It was found when the Level 3 run flagged it (`ai-run.md`), then confirmed here by code.")
    else:
        L.append("- No row repeats exactly.")
    L.append("")
    L.append("## Step 3: control total\n")
    L.append(f"- SUM of Revenue (control total): **{money_c(k['control_total_cents'])}**")
    L.append(f"- COUNT of Revenue: **{k['count_revenue']}**")
    L.append(f"- Gross sales without the refunds would be {money_c(k['gross_sales_cents'])}, which is {money_c(k['gross_sales_cents'] - k['control_total_cents'])} too high for a net-revenue question.\n")
    L.append("## Steps 5 to 7: the Summary sheet (SUMIFS), with totals and the tie-out\n")
    L.append("| | A Region | B 2026-01 | C 2026-02 | D 2026-03 | E Total |")
    L.append("|---|---|---|---|---|---|")
    for i, g in enumerate(REGIONS):
        L.append(f"| {i+2} | {g} | {money_c(t[g]['2026-01'])} | {money_c(t[g]['2026-02'])} | {money_c(t[g]['2026-03'])} | {money_c(rt[g])} |")
    L.append(f"| 6 | Total | {money_c(ct['2026-01'])} | {money_c(ct['2026-02'])} | {money_c(ct['2026-03'])} | {money_c(k['grand_total_cents'])} |")
    L.append(f"| 8 | Control | {money_c(k['control_total_cents'])} | | | |")
    L.append(f"| 9 | Check | {money_c(k['check_cents'])} | | | |\n")
    L.append("Rows per cell (how many orders each SUMIFS adds up):\n")
    L.append("| Region | 2026-01 | 2026-02 | 2026-03 |")
    L.append("|---|---|---|---|")
    for g in REGIONS:
        L.append(f"| {g} | {k['rows_per_cell'][g]['2026-01']} | {k['rows_per_cell'][g]['2026-02']} | {k['rows_per_cell'][g]['2026-03']} |")
    L.append("")
    L.append("Formulas (Summary sheet): B2 `=SUMIFS(Data!$E:$E,Data!$B:$B,$A2,Data!$F:$F,B$1)` filled to D5; E2 `=SUM(B2:D2)` filled to E5; B6 `=SUM(B2:B5)` filled to E6; B8 the control total typed in; B9 `=E6-B8`.\n")
    L.append("## Step 8: the PivotTable\n")
    L.append(f"- A PivotTable sorts row labels A to Z: {', '.join(k['pivot_row_order'])}. Same numbers as above, different row order. Compare by name, not by position.")
    L.append(f"- Pivot grand total: **{money_c(k['grand_total_cents'])}** = Summary E6.\n")
    L.append("## Step 9: the takeaway\n")
    L.append("| Region | Jan to Feb | Feb to Mar | Jan to Mar | Grows every month |")
    L.append("|---|---|---|---|---|")
    for g in REGIONS:
        gr = k["growth"][g]
        L.append(f"| {g} | {gr['jan_feb_pct']:+.1f}% | {gr['feb_mar_pct']:+.1f}% | {gr['jan_mar_pct']:+.1f}% | {'yes' if gr['grows_every_month'] else 'no'} |")
    lead, fast = k["leader"], k["fastest_jan_mar"]
    L.append("")
    L.append(f"- Q1 leader: **{lead}**, {money_c(rt[lead])} (next: {k['second']}, {money_c(rt[k['second']])}).")
    L.append(f"- Fastest growth, January to March: **{fast}**, {money_c(t[fast]['2026-01'])} to {money_c(t[fast]['2026-03'])} = {k['growth'][fast]['jan_mar_pct']:+.1f}% ((March - January) / January).")
    L.append(f"- One takeaway that passes: \"{lead} led Q1 with {money_c(rt[lead])} in net revenue, while {fast} grew fastest, from {money_c(t[fast]['2026-01'])} in January to {money_c(t[fast]['2026-03'])} in March ({k['growth'][fast]['jan_mar_pct']:+.1f}%).\"\n")
    L.append("## Spot checks used in Level 2\n")
    for g, m in (("West", "2026-03"), ("North", "2026-01")):
        L.append(f"- {g}, {m}: {k['rows_per_cell'][g][m]} rows, sum {money_c(t[g][m])} (filter Data to that region and month, select the Revenue cells, read Sum in the status bar).")
    (EP / "manual-key.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def write_solved(k: dict) -> None:
    """The Level 1 result as a workbook (Data + Month, Summary with SUMIFS, totals, Control, Check).
    openpyxl stores formulas without results; tools/check_numbers.py evaluates them. No PivotTable:
    openpyxl cannot make one (Step 8 is done in Excel)."""
    from openpyxl import load_workbook
    from openpyxl.styles import Font

    wb = load_workbook(HERE / "sales_q1.xlsx")
    ws = wb["Data"]
    n = ws.max_row
    ws["F1"] = "Month"
    ws["F1"].font = Font(bold=True)
    for r in range(2, n + 1):
        ws[f"F{r}"] = f'=TEXT(A{r},"yyyy-mm")'
    ws.column_dimensions["F"].width = 10
    s = wb.create_sheet("Summary")
    s.append(["Region"] + MONTHS + ["Total"])  # strings, so these are text cells, like typing '2026-01
    for i, g in enumerate(REGIONS, start=2):
        s.append([g] + [f"=SUMIFS(Data!$E:$E,Data!$B:$B,$A{i},Data!$F:$F,{c}$1)" for c in "BCD"] + [f"=SUM(B{i}:D{i})"])
    s.append(["Total"] + [f"=SUM({c}2:{c}5)" for c in "BCDE"])
    s["A8"], s["B8"] = "Control", k["control_total_cents"] / 100
    s["A9"], s["B9"] = "Check", "=E6-B8"
    for c in list(s[1]) + list(s[6]):
        c.font = Font(bold=True)
    for row in s.iter_rows(min_row=2, max_row=9, min_col=2, max_col=5):
        for c in row:
            c.number_format = "#,##0.00"
    wb.properties.creator = "make_data.py (synthetic, Level 1 answer)"
    wb.save(HERE / "sales_q1_solved.xlsx")


def main() -> None:
    rows = generate()
    write_files(rows)
    k = compute_key()
    assert_story(k)
    write_solved(k)
    (HERE / "key.json").write_text(json.dumps(k, indent=2) + "\n", encoding="utf-8")
    write_manual_key(k)
    print(f"ok: {k['rows']} rows, control {money_c(k['control_total_cents'])}, leader {k['leader']}, fastest {k['fastest_jan_mar']} {k['growth']['West']['jan_mar_pct']:+.1f}%")


if __name__ == "__main__":
    main()
