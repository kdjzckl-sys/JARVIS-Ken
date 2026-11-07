"""Check the t01 recipes in real Excel (COM automation), and write data/excel_check.json.

    py -3 -I episodes/t01/tools/excel_check.py

What it does, all on COPIES in a fresh %TEMP% folder (the episode files are never opened in place, never saved):
  A. Level 1, Steps 1-9, on a fresh copy of data/sales_q1.xlsx: the filter, the sort, the control total, the TEXT
     Month column, the Summary sheet with apostrophe month headers, one SUMIFS filled right and down, totals and the
     Check cell, a PivotTable, and the L2 Step 3 spot check (filter West + 2026-03).
  B. Opens data/sales_q1_solved.xlsx and recalculates it.
  C. Opens ai-output/summary.xlsx (the Level 3 AI's workbook) and recalculates it.
  D. "What if the file changes": adds one order below the last row, or deletes one order, in B and C, and reads
     what each Check says. This is what the Level 3 map's Step 6 and Step 7 rows rest on.

Safety: it starts its OWN Excel process (DispatchEx), checks that the new process id is not one that was already
running (so it can never drive someone's open Excel), and quits / ends only that process. Nothing is saved over
the episode files. Values are read from Excel's own recalculation (.Value and the displayed .Text).

Limits (said in NOTES.md too): COM sets cells and runs Excel's own Sort / AutoFill / AutoFilter / PivotTable
methods. It does not press keys, so Ctrl+Z and the status bar itself are not exercised: the status-bar numbers are
Excel's SUM / COUNTA / COUNT / SUBTOTAL over the same cells.
"""
from __future__ import annotations

import datetime as dt
import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import pythoncom
import win32com.client
import win32process

EP = Path(__file__).resolve().parents[1]
OUT = EP / "data" / "excel_check.json"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

XL_ASC, XL_YES = 1, 1
XL_ROW, XL_COL = 1, 2
XL_SUM, XL_COUNT = -4157, -4112
XL_VISIBLE = 12


def excel_pids() -> set[int]:
    out = subprocess.run(["tasklist", "/FI", "IMAGENAME eq EXCEL.EXE", "/FO", "CSV", "/NH"], capture_output=True, text=True).stdout
    pids = set()
    for line in out.splitlines():
        parts = [p.strip('"') for p in line.split('","')]
        if len(parts) > 1 and parts[0].lower().startswith("excel"):
            pids.add(int(parts[1]))
    return pids


def vals(rng):
    v = rng.Value
    if not isinstance(v, tuple):
        return [[v]]
    return [list(r) for r in v]


def texts(ws, addr):
    r = ws.Range(addr)
    return [[r.Cells(i, j).Text for j in range(1, r.Columns.Count + 1)] for i in range(1, r.Rows.Count + 1)]


def clean(x):
    if isinstance(x, float) and x.is_integer():
        return int(x)
    if isinstance(x, float):
        return round(x, 6)
    if hasattr(x, "year") and hasattr(x, "month"):
        return f"date {x.year:04d}-{x.month:02d}-{x.day:02d}"
    return x


def main() -> None:
    res: dict = {"written_by": "tools/excel_check.py", "started": dt.datetime.now().astimezone().isoformat(timespec="seconds")}
    scratch = Path(tempfile.mkdtemp(prefix="ajs-t01-excel-"))
    files = {
        "fresh": shutil.copy(EP / "data" / "sales_q1.xlsx", scratch / "fresh_sales_q1.xlsx"),
        "sortcopy": shutil.copy(EP / "data" / "sales_q1.xlsx", scratch / "sort_sales_q1.xlsx"),
        "solved": shutil.copy(EP / "data" / "sales_q1_solved.xlsx", scratch / "sales_q1_solved.xlsx"),
        "ai": shutil.copy(EP / "ai-output" / "summary.xlsx", scratch / "summary.xlsx"),
    }
    res["scratch_dir"] = str(scratch)
    before = excel_pids()
    res["excel_pids_already_running"] = sorted(before)
    pythoncom.CoInitialize()
    app = win32com.client.DispatchEx("Excel.Application")
    _, pid = win32process.GetWindowThreadProcessId(app.Hwnd)
    res["our_excel_pid"] = pid
    if pid in before:
        # Attached to an Excel that was already open: touch nothing, quit nothing.
        res["aborted"] = "COM returned an Excel process that was already running; nothing was done"
        del app
        OUT.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
        print(res["aborted"])
        sys.exit(2)
    try:
        app.Visible = False
        app.DisplayAlerts = False
        app.ScreenUpdating = False
        res["excel_version"] = f"{app.Version} build {app.Build}"
        res["excel_os"] = app.OperatingSystem
        try:
            res["decimal_separator"] = app.International[2]  # xlDecimalSeparator (3), 0-based in the returned array
        except Exception as e:  # noqa: BLE001
            res["decimal_separator"] = f"not read: {e}"

        # ---------------- B0: the sort test (separate copy) ----------------
        wb = app.Workbooks.Open(Filename=str(files["sortcopy"]), UpdateLinks=0, ReadOnly=False, IgnoreReadOnlyRecommended=True, Notify=False, AddToMru=False)
        ws = wb.Worksheets("Data")
        orig = [tuple(clean(x) for x in r) for r in vals(ws.Range("A2:E61"))]
        ws.Range("A2:E61").Sort(ws.Range("E2"), XL_ASC)  # data rows only (the Header keyword did not reach Excel through pywin32)
        by_rev = [tuple(clean(x) for x in r) for r in vals(ws.Range("A2:E61"))]
        ws.Range("A2:E61").Sort(ws.Range("A2"), XL_ASC)
        by_date = [tuple(clean(x) for x in r) for r in vals(ws.Range("A2:E61"))]
        moved = [i + 2 for i, (a, b) in enumerate(zip(orig, by_date)) if a != b]
        res["sort"] = {
            "after_sort_revenue_smallest_first_rows_2_4": by_rev[:3],
            "negative_rows_at_top": sum(1 for r in by_rev[:3] if r[4] < 0),
            "after_sorting_date_oldest_first_rows_in_a_different_place_than_the_file": len(moved),
            "example_rows_moved": moved[:10],
            "same_set_of_rows": sorted(orig) == sorted(by_date),
        }
        wb.Close(False)

        # ---------------- A: Level 1 on a fresh copy ----------------
        wb = app.Workbooks.Open(Filename=str(files["fresh"]), UpdateLinks=0, ReadOnly=False, IgnoreReadOnlyRecommended=True, Notify=False, AddToMru=False)
        ws = wb.Worksheets("Data")
        A: dict = {}
        ws.Range("B5").AutoFilter()  # Step 2, check 1: click a cell inside the data, Data > Filter
        A["step2_filter_range"] = ws.AutoFilter.Range.Address
        A["step2_region_names"] = sorted({r[0] for r in vals(ws.Range("B2:B61"))})
        A["step2_revenue_numeric_cells"] = clean(app.WorksheetFunction.Count(ws.Range("E2:E61")))
        A["step2_revenue_text_cells"] = clean(app.WorksheetFunction.CountIf(ws.Range("E2:E61"), "*"))
        wf = app.WorksheetFunction
        A["step3_E2_E61"] = {"SUM": clean(wf.Sum(ws.Range("E2:E61"))), "COUNTA (status bar Count)": clean(wf.CountA(ws.Range("E2:E61"))),
                             "COUNT (numerical count)": clean(wf.Count(ws.Range("E2:E61")))}
        A["step3_whole_column_E"] = {"SUM": clean(wf.Sum(ws.Range("E:E"))), "COUNTA (status bar Count)": clean(wf.CountA(ws.Range("E:E")))}
        # Step 4: Month column
        ws.Range("F1").Value = "Month"
        ws.Range("F2").Formula = '=TEXT(A2,"yyyy-mm")'
        ws.Range("F2").AutoFill(ws.Range("F2:F61"), 0)
        A["step4_F2_text"], A["step4_F61_text"] = ws.Range("F2").Text, ws.Range("F61").Text
        A["step4_F2_value_type"] = type(ws.Range("F2").Value).__name__
        A["step4_month_labels"] = sorted({r[0] for r in vals(ws.Range("F2:F61"))})
        A["step4_filter_range_after_adding_F_by_COM"] = ws.AutoFilter.Range.Address
        ws.Range("F2").AutoFilter()  # toggle off (= first Ctrl+Shift+L)
        A["step4_filter_on_after_first_toggle"] = bool(ws.AutoFilterMode)
        ws.Range("F2").AutoFilter()  # toggle on (= second Ctrl+Shift+L)
        A["step4_filter_range_after_toggling_twice"] = ws.AutoFilter.Range.Address
        # L2 Step 3 spot check: filter West + 2026-03
        ws.Range("A1:F61").AutoFilter(Field=2, Criteria1="West")
        ws.Range("A1:F61").AutoFilter(Field=6, Criteria1="2026-03")
        vis = ws.Range("E2:E61").SpecialCells(XL_VISIBLE)
        A["l2_step3_spot_check_west_2026_03"] = {"visible_rows": vis.Count, "SUBTOTAL_109 (status bar Sum of visible cells)": clean(wf.Subtotal(109, ws.Range("E2:E61")))}
        ws.ShowAllData()
        # Step 5: Summary layout
        s = wb.Worksheets.Add(After=ws)
        s.Name = "Summary"
        s.Range("H1").Value = "2026-01"  # what happens without the apostrophe (scratch cell, cleared below)
        A["step5_typed_2026-01_without_apostrophe"] = {"value_type": type(s.Range("H1").Value).__name__, "shown_as": s.Range("H1").Text,
                                                       "value": clean(s.Range("H1").Value)}
        s.Range("H1").Clear()
        s.Range("A1").Value = "Region"
        for i, g in enumerate(["North", "South", "East", "West"], start=2):
            s.Range(f"A{i}").Value = g
        for c, m in zip("BCD", ["2026-01", "2026-02", "2026-03"]):
            s.Range(f"{c}1").Value = "'" + m
        A["step5_B1"] = {"value": s.Range("B1").Value, "value_type": type(s.Range("B1").Value).__name__, "prefix": s.Range("B1").PrefixCharacter}
        s.Range("E1").Value = "Total"
        s.Range("A6").Value = "Total"
        # Step 6: one SUMIFS, fill right then down
        s.Range("B2").Formula = "=SUMIFS(Data!$E:$E, Data!$B:$B, $A2, Data!$F:$F, B$1)"
        s.Range("B2").AutoFill(s.Range("B2:D2"), 0)
        s.Range("B2:D2").AutoFill(s.Range("B2:D5"), 0)
        A["step6_B2_formula_as_stored"] = s.Range("B2").Formula
        A["step6_D5_formula_after_fill"] = s.Range("D5").Formula
        A["step6_B2_D5_values"] = [[clean(x) for x in r] for r in vals(s.Range("B2:D5"))]
        A["step6_B2_shown_as"] = s.Range("B2").Text
        # Step 7: totals and the Check
        s.Range("E2").Formula = "=SUM(B2:D2)"
        s.Range("E2").AutoFill(s.Range("E2:E5"), 0)
        s.Range("B6").Formula = "=SUM(B2:B5)"
        s.Range("B6").AutoFill(s.Range("B6:E6"), 0)
        s.Range("A8").Value = "Control"
        s.Range("B8").Value = 25226
        s.Range("A9").Value = "Check"
        s.Range("B9").Formula = "=E6-B8"
        app.CalculateFull()
        A["step7_E2_E6_values"] = [clean(r[0]) for r in vals(s.Range("E2:E6"))]
        A["step7_B6_E6_values"] = [clean(x) for x in vals(s.Range("B6:E6"))[0]]
        A["step7_B9_value"], A["step7_B9_shown_as"] = clean(s.Range("B9").Value), s.Range("B9").Text
        A["step7_shown_as_unformatted"] = texts(s, "A1:E6")
        # Step 8: PivotTable on a new sheet (the UI's New Worksheet puts it at A3)
        p = wb.Worksheets.Add(After=s)
        p.Name = "Pivot"
        pc = wb.PivotCaches().Create(1, "Data!R1C1:R61C6")
        pt = pc.CreatePivotTable(p.Range("A3"), "PivotTable1")
        pt.PivotFields("Region").Orientation = XL_ROW
        pt.PivotFields("Month").Orientation = XL_COL
        df = pt.AddDataField(pt.PivotFields("Revenue"))
        app.CalculateFull()
        A["step8_values_function"] = {XL_SUM: "Sum", XL_COUNT: "Count"}.get(df.Function, df.Function)
        A["step8_values_caption"] = df.Caption
        A["step8_table_range"] = pt.TableRange1.Address
        grid = [[clean(x) for x in r] for r in vals(pt.TableRange1)]
        A["step8_pivot_grid"] = grid
        A["step8_row_label_cell"] = next((f"A{i + 3}" for i, r in enumerate(grid) if r[0] == "Row Labels"), None)
        A["step8_row_order"] = [r[0] for r in grid if r[0] in ("East", "North", "South", "West")]
        gt_row = next(r for r in grid if r[0] == "Grand Total")
        A["step8_grand_total"] = gt_row[-1]
        A["step8_pivot_shown_as"] = texts(p, pt.TableRange1.Address)
        # Step 7's last line: Ctrl+Shift+! applies the Number format with two decimals and a thousands separator
        # (Microsoft's shortcut list). COM cannot press keys, so the same format string is applied here.
        s.Range("B2:E9").NumberFormat = "#,##0.00"
        A["step7_shown_as_after_number_format"] = texts(s, "A1:E9")
        res["A_level1_fresh_copy"] = A
        wb.Close(False)

        # ---------------- B: the solved file ----------------
        wb = app.Workbooks.Open(Filename=str(files["solved"]), UpdateLinks=0, ReadOnly=False, IgnoreReadOnlyRecommended=True, Notify=False, AddToMru=False)
        app.CalculateFull()
        s, d = wb.Worksheets("Summary"), wb.Worksheets("Data")
        B = {"Data_F2_shown_as": d.Range("F2").Text, "Summary_shown_as": texts(s, "A1:E9"),
             "B2": clean(s.Range("B2").Value), "E6": clean(s.Range("E6").Value), "B9": clean(s.Range("B9").Value)}
        # D: change the file
        d.Range("A62").Value = d.Range("A61").Value
        d.Range("B62").Value, d.Range("C62").Value, d.Range("D62").Value, d.Range("E62").Value = "West", "Pens", 4, 50
        d.Range("F62").Formula = '=TEXT(A62,"yyyy-mm")'
        app.CalculateFull()
        B["after_adding_one_order_below_row_61"] = {"order": "copy of row 61's date, West, Pens, 4 units, 50.00",
                                                    "E6": clean(s.Range("E6").Value), "B9_check": clean(s.Range("B9").Value)}
        d.Rows(62).Delete()
        d.Rows(30).Delete()
        app.CalculateFull()
        B["after_deleting_data_row_30"] = {"E6": clean(s.Range("E6").Value), "B9_check": clean(s.Range("B9").Value)}
        res["B_solved_file"] = B
        wb.Close(False)

        # ---------------- C: the AI's workbook ----------------
        wb = app.Workbooks.Open(Filename=str(files["ai"]), UpdateLinks=0, ReadOnly=False, IgnoreReadOnlyRecommended=True, Notify=False, AddToMru=False)
        app.CalculateFull()
        s, d, k = wb.Worksheets("Summary"), wb.Worksheets("Data"), wb.Worksheets("Check")
        C = {"Summary_B2_formula": s.Range("B2").Formula, "Summary_shown_as": texts(s, "A1:E6"),
             "Summary_B1_value": clean(s.Range("B1").Value), "Summary_B2": clean(s.Range("B2").Value), "Summary_E6": clean(s.Range("E6").Value),
             "Check_formulas": [k.Range(f"B{i}").Formula for i in range(2, 6)], "Check_shown_as": texts(k, "A1:B5"),
             "Check_values": [clean(k.Range(f"B{i}").Value) for i in range(2, 6)], "Data_F2_shown_as": d.Range("F2").Text}
        d.Range("A62").Value = d.Range("A61").Value
        d.Range("B62").Value, d.Range("C62").Value, d.Range("D62").Value, d.Range("E62").Value = "West", "Pens", 4, 50
        d.Range("F62").Value = d.Range("F61").Value
        app.CalculateFull()
        C["after_adding_one_order_below_row_61"] = {"order": "copy of row 61's date and month, West, Pens, 4 units, 50.00",
                                                    "Summary_E6": clean(s.Range("E6").Value),
                                                    "Check_B3_sum_of_revenue": clean(k.Range("B3").Value),
                                                    "Check_B5_status": k.Range("B5").Value,
                                                    "Summary_B2_formula_now": s.Range("B2").Formula}
        d.Rows(62).Delete()
        d.Rows(30).Delete()
        app.CalculateFull()
        C["after_deleting_data_row_30"] = {"Summary_E6": clean(s.Range("E6").Value), "Check_B4_difference": clean(k.Range("B4").Value),
                                           "Check_B5_status": k.Range("B5").Value, "Summary_B2_formula_now": s.Range("B2").Formula}
        res["C_ai_workbook"] = C
        wb.Close(False)
    finally:
        try:
            app.Quit()
        except Exception as e:  # noqa: BLE001
            res["quit_error"] = str(e)
        del app
        pythoncom.CoUninitialize()
        for _ in range(20):
            if pid not in excel_pids():
                break
            time.sleep(0.5)
        if pid in excel_pids():
            subprocess.run(["taskkill", "/PID", str(pid), "/F"], capture_output=True)
            res["our_excel_killed_after_quit"] = True
        res["excel_pids_after"] = sorted(excel_pids())
        res["ended"] = dt.datetime.now().astimezone().isoformat(timespec="seconds")
        shutil.rmtree(scratch, ignore_errors=True)
        OUT.write_text(json.dumps(res, indent=2, ensure_ascii=False, default=str) + "\n", encoding="utf-8")
        print("wrote", OUT)


if __name__ == "__main__":
    main()
