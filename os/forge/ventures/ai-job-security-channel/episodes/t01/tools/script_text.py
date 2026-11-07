"""Writes episodes/t01/script.md. Called by tools/build_scenes.py, which passes the same VO and scenes it wrote to
scenes.json, so the script and the scenes cannot disagree. The viewer-facing step text (exact formulas and clicks,
which the VO deliberately does not read aloud) lives here."""
from __future__ import annotations

import json
import re
from pathlib import Path

# The same request our Trends pull made (research/restart/data/learning-and-format/trends_raw_set2.json, set 2):
# geo US, YouTube search, today 5-y, the four terms together, so they share one 0-100 scale.
TRENDS_URL = ("https://trends.google.com/trends/explore?date=today%205-y&geo=US&gprop=youtube"
              "&q=pivot%20table,copilot%20excel,excel%20ai,chatgpt%20excel")
SSB_URL = "https://techcommunity.microsoft.com/blog/excelblog/building-agent-mode-in-excel/4457320"
YT_DESC_LIMIT = 5000  # YouTube's description limit, in characters

L1_TEXT = {
    1: [
        "Write the question down: **net revenue by region by month, Q1 2026.**",
        "Add up **E Revenue**. Group by **B Region**, and by month, which you will make from **A Date**.",
        "C Product and D Units are not needed for this question.",
    ],
    2: [
        "Click any cell inside the data, then turn on filters: Data > Filter (or Ctrl+Shift+L). Open the **Region** filter arrow: exactly 4 names, East, North, South, West.",
        "Revenue should be right-aligned. Right-aligned means Excel reads numbers; a left-aligned number is text and SUM skips it.",
        "Look for rows that repeat exactly. The file is sorted by date, so a repeat sits right under its twin: **rows 12 and 13**, 2026-01-19, East, Desk chair, 3, 447.00. There is no order ID, so you cannot tell a second order from a double entry. Keep both and write a note to ask whoever owns the export.",
        "Click the **Revenue** filter arrow and choose Sort Smallest to Largest. **3 negative rows** come to the top (refunds, -686.00 in total). They stay in: net revenue is sales minus refunds.",
        "Press **Ctrl+Z** (Mac: Cmd+Z) to undo the sort, so the rows are back in the file's order and match the screen from Step 3 on. Sorting Date oldest to newest is not the same thing: orders from the same day can change places (in our Excel test, 21 of the 60 rows ended up somewhere else).",
    ],
    3: [
        "Click E2, then Ctrl+Shift+Down (Mac: Cmd+Shift+Down) to select E2:E61.",
        "Read the status bar: **Sum 25,226.00, Count 60.** Write both down.",
        "Select from E2, not the whole column: the status bar's Count counts every non-empty cell, so the header would make it 61. Sum is the same either way.",
        "Formula version, in any empty cell: `=SUM(E:E)` and `=COUNT(E:E)`.",
    ],
    4: [
        "F1: `Month`. F2: `=TEXT(A2,\"yyyy-mm\")`. Double-click the fill handle (the small square at the cell's bottom-right corner) to fill down to row 61.",
        "You see 2026-01, 2026-02, 2026-03.",
        "Turn the filter off and on again so it covers the new column: Data > Filter twice (or Ctrl+Shift+L twice), with a cell inside the data selected. The filter now runs A1:F61 and Month has its own arrow (the L2 Step 3 spot check uses it).",
        "If your Excel is not in English, the date letters in TEXT may be local ones; check the TEXT help page in your language.",
    ],
    5: [
        "New sheet, named **Summary**. A1: `Region`. A2:A5: North, South, East, West.",
        "B1:D1: `'2026-01`, `'2026-02`, `'2026-03`. The apostrophe tells Excel to store each one as text, the same as the Month column. (In our Excel test, 2026-01 typed without it also stayed text, while Jan 2026 or 1/2026 became dates. The apostrophe makes sure.)",
        "E1: `Total`. A6: `Total`.",
    ],
    6: [
        "B2: `=SUMIFS(Data!$E:$E, Data!$B:$B, $A2, Data!$F:$F, B$1)`.",
        "Read it as: add up Revenue where Region matches this row's region and Month matches this column's month.",
        "`$A2`: the column stays A as you fill right; the row moves as you fill down. `B$1`: the row stays 1 as you fill down; the column moves as you fill right. The `$E:$E`, `$B:$B`, `$F:$F` ranges never move, and because they are whole columns, an order added below row 61 is counted too.",
        "Fill right to D2, then down to D5. B2 shows **2524** for now (Step 7 formats it as 2,524.00).",
    ],
    7: [
        "E2: `=SUM(B2:D2)`, filled down to E5. B6: `=SUM(B2:B5)`, filled right to E6. E6 = **25226**.",
        "A8: `Control`. B8: type your control total, `25226`. A9: `Check`. B9: `=E6-B8`. It must read **0**.",
        "Not 0? Step 2 finds text numbers or missing rows; Step 4 finds month labels that do not match. Because B8 is typed, not a formula, the Check also moves off 0 if rows are added or deleted later (Excel test: one order added gives 50.00; one row deleted gives -432.00).",
        "Select B2:E9 and press **Ctrl+Shift+1** (Microsoft lists it as Ctrl+Shift+!): the Number format with two decimals and a thousands separator. B2 now reads 2,524.00, E6 25,226.00 and B9 0.00, as on screen.",
    ],
    8: [
        "Click any cell in Data. Insert > PivotTable > New Worksheet > OK.",
        "Drag Region to Rows, Month to Columns, Revenue to Values. Values must say **Sum of Revenue** (if it says Count: Value Field Settings > Sum).",
        "Grand total **25,226.00** = Summary E6. Rows sort A to Z (East, North, South, West), so compare by name, not by position. The pivot starts at A3 of the new sheet, with Row Labels in A4.",
    ],
    9: [
        "Leader: look down Summary column E. **North, 9,224.50.**",
        "Fastest growth, January to March: (March - January) / January. West: (2,312.50 - 1,128.00) / 1,128.00 = **+105.0%**. East also grew every month, but +23.6%.",
        "Sentence: \"North led Q1 with 9,224.50 in net revenue, while West grew fastest, up 105% from January to March.\"",
    ],
}

L2_TEXT = {
    1: ("L1 Steps 1-2", "l2-1", [
        "Lay its checklist next to L1 Step 2, then run each check yourself on all 60 rows.",
        "Its point about \"net\": every sample row is Units x a list price, so it suspects Revenue is gross and tells you to check how refunds show up. Sorting Revenue on the full file shows 3 negative rows: the refunds, so the column's sum is already net of them (Ctrl+Z afterwards, as in L1 Step 2).",
        "Keep an extra check only if it applies to your file. Its duplicates check applies: it finds the rows 12-13 repeat. Its price check (Revenue / Units = list price) also holds on this file.",
    ]),
    2: ("L1 Step 3", None, [
        "No AI. Get the control total yourself: Sum 25,226.00, Count 60. Everything after this is checked against it, so it is never outsourced.",
    ]),
    3: ("L1 Steps 4-6", "l2-3", [
        "Type the formula yourself; do not paste it.",
        "Say each part out loud: what it adds up, where it looks, what it matches.",
        "Fill it right and down.",
        "Spot-check one cell: filter Data to West (Region arrow) and 2026-03 (Month arrow, there since L1 Step 4), select the Revenue cells, read Sum in the status bar: 2,312.50 = Summary D5 (Excel test: 6 rows visible, 2,312.50). Then clear the filters (Data > Clear).",
        "Its tip that Excel sometimes turns 2026-01 into a date: in our Excel test it stayed text (L1 Step 5). The apostrophe is still the safe habit, so keep it.",
    ]),
    4: ("L1 Step 8", "l2-4", [
        "Follow the clicks yourself.",
        "Compare the pivot's grand total with your control total (L1 Step 7): both 25,226.00. If they differ, stop and find out why before going on.",
    ]),
    5: ("L1 Steps 7 and 9", "l2-5", [
        "It found no total off. Your Check cell decides, not the chat.",
        "Find each number it quoted in your table: all are there (MEASURED, `ai-run.md`).",
        "Redo any % yourself: West +105.0%.",
        "One word is loose: \"its March figure overtook East's 1,430.00\". Your table shows West passed East in February (1,470.00 vs 1,346.50). Say what the table shows.",
        "Rewrite the takeaway you pick in your own words.",
    ]),
}

MAP = [
    ("Named Revenue as the column it added up; Units not used", "steps.md step 4", 1, "steps.md names Revenue", "match"),
    ("60 rows, 4 regions with no spelling variants; 20 / 19 / 21 rows by month", "steps.md steps 1-2", 2, "its counts = your Step 2 notes", "match (key: 60, 4, 20/19/21)"),
    ("Found the 3 refunds (-686.00), kept them; found the Jan 19 repeat, kept both rows, asked whether to drop one", "steps.md 5 and 11; transcript call 2 (sort, then `uniq -d`)", 2, "refund count and the repeated row = yours", "match"),
    ("Control total 25,226.00", "steps.md step 6", 3, "equals yours to the cent", "match"),
    ("Month column from Date, stored as real dates (1st of month) shown as yyyy-mm", "steps.md step 3; Data!F", 4, "Data F2 shows 2026-01; every row's month agrees with its date", "match, 60/60 rows; a different route (date, not text)"),
    ("Summary: regions A to Z by 3 months, headers shown as Jan 2026", "Summary sheet", 5, "same regions and months; compare by name", "match"),
    ("A SUMIFS in each cell, over fixed ranges that stop at row 61 (`$E$2:$E$61`, `$B$2:$B$61`, `$F$2:$F$61`), not whole columns", "Summary B2:D5", 6, "click its B2 (East, January: its regions run A to Z): sums E where B matches A2 and F matches B1; the ranges end at row 61", "12/12 cells match the key in Excel. But an order added in row 62 is left out: its total stays 25,226.00 (Excel test)"),
    ("Total row and column; Check sheet compares the grand total with a live `SUM(Data!E2:E61)` of the same rows, not with a typed control total", "Check sheet", 7, "Check B3 is a formula over the same rows, not your typed 25,226.00; B4 = 0, B5 = OK", "OK in Excel today. It still says OK after an order is added in row 62 or a row is deleted; your Level 1 B9 shows 50.00 and -432.00 (Excel test)"),
    ("Recomputed the whole table a second way in code (exact decimals), its stand-in for the PivotTable", "steps.md step 9; build_summary.py", 8, "summary.csv vs your PivotTable, cell by cell", "20/20 numbers match"),
    ("Takeaway: February strongest at 9,878.50; North biggest at 9,224.50, \"about 37%\"", "steps.md, last line", 9, "both numbers are in your table; North's share recomputed = 36.6%", "holds"),
]

MAP_SHORT = [  # one short line per MAP row, for the description (5,000-character limit)
    "added up Revenue",
    "60 rows, 4 regions",
    "kept 3 refunds, asked about the repeat",
    "control total 25,226.00",
    "Month from Date, as real dates",
    "regions A to Z",
    "SUMIFS per cell, ranges stop at row 61",
    "Check vs a live sum, not a typed total",
    "re-added the table in code",
    "takeaway with numbers",
]
assert len(MAP_SHORT) == len(MAP)

SOURCES = [
    ("TRENDS", f"Google Trends, YouTube search, US, past 5 years, weekly, all four terms in one request: {TRENDS_URL} . Last 52 weeks vs the 52 before: 'copilot excel' 7.2 -> 10.8 (+50%), 'pivot table' 55.0 -> 37.3 (-32%); 37.3 / 10.8 = 3.45, shown as 3.5x. In the same pull 'chatgpt excel' fell 1.8 -> 0.9 (-49%), which is why the VO says Copilot, not \"AI help\". Trends samples its data and 'today 5-y' moves with the date, so a re-pull can differ slightly. Our pull: `research/restart/data/learning-and-format/trends_raw_set2.json` -> `trends_sum2.txt`", "MEASURED (pulled 2026-11-06T17:57)"),
    ("XL", "Excel 16.0 build 20527 for Windows, driven by `tools/excel_check.py` on copies of the practice, solved and AI workbooks -> `data/excel_check.json`: L1 Steps 2-8, the L2 Step 3 spot check, the AI's Summary and Check sheets, the sort-back test, the 2026-01 typing test, and the add-one-order / delete-one-row tests. COM automation: it sets cells and runs Excel's own Sort, AutoFill, AutoFilter and PivotTable; it does not press keys, so Ctrl+Z and the status bar itself are not exercised (their numbers are Excel's SUM, COUNTA and SUBTOTAL over the same cells)", "MEASURED 2026-11-06"),
    ("MSKEY", "Microsoft Support, \"Keyboard shortcuts in Excel\": Ctrl+Shift+! \"Apply the Number format with two decimal places, thousands separator, and minus sign (-) for negative values\"; Ctrl+Z \"Undo recent action\". https://support.microsoft.com/en-us/office/keyboard-shortcuts-in-excel-1798d9d5-842a-42b8-9c99-9b7213f0040f", "FETCHED 2026-11-06"),
    ("MSFILT", "Microsoft Support, \"Filter data in a range or table\": \"Select any cell within the range.\" before Data > Filter. https://support.microsoft.com/en-us/office/filter-data-in-a-range-or-table-01832226-31b5-4568-8806-38c37dcc180e", "FETCHED 2026-11-06"),
    ("SSB", "Microsoft Excel blog, \"Building Agent Mode in Excel\", 2025-09-29 (updated 2025-10-23): \"We evaluated Agent Mode on the complete set of 912 SpreadsheetBench instructions and obtained an accuracy rate of 57.2%.\" The post also says this places Agent Mode \"at the leading edge of current systems\". https://techcommunity.microsoft.com/blog/excelblog/building-agent-mode-in-excel/4457320", "FETCHED (re-opened by this step on 2026-11-06)"),
    ("BLSX", "BLS AI exposure categories and 2025-35 projections; 7.57M workers in the matched occupations (accountants, bookkeeping clerks, analysts, business operations specialists, financial managers) https://www.bls.gov/emp/ind-occ-matrix/ai-exposure-categories.xlsx", "FETCHED by the research step; the sum is MEASURED (`research/restart/skills-exposure.md`). Not on screen."),
    ("KEY", "Every number in the practice file and the tables: `data/make_data.py` (seed 20261106) -> `manual-key.md`, `data/key.json`", "MEASURED"),
    ("RUNS", "Every AI prompt and reply: `ai-run.md` (claude-opus-5-5, recorded 2026-11-06)", "recorded verbatim"),
    ("CMP", "Level 3 vs the answer key: `tools/compare_l3.py` -> `ai-output/compare.json`, 44/44 checks", "MEASURED"),
]


def mmss(t: float) -> str:
    t = int(round(t))
    return f"{t // 60}:{t % 60:02d}"


def summarize(e: dict) -> str:
    k = e["kind"]
    win = f"{e.get('at', 0)}s" + (f" to {e['until']}s" if "until" in e else " to end")
    if k == "title_card":
        return f"title card \"{e['title']}\" / \"{e.get('subtitle', '')}\" ({win})"
    if k == "motion_text":
        return f"motion text ({e.get('size', 'medium')}) \"{e['text']}\" ({win})"
    if k == "spreadsheet":
        vis = min(14, e.get("visible_rows", len(e["rows"])), len(e["rows"]))
        extra = f", selected {e['selected']}" if e.get("selected") else ""
        hl = "; ".join(f"{h['cells'][0]}{'..' + h['cells'][-1] if len(h['cells']) > 1 else ''} {h['color']} at +{h.get('at', 0)}s" for h in e.get("highlights", []))
        return f"spreadsheet [{', '.join(e['columns'])}], {vis} of {len(e['rows'])} rows{extra}" + (f", highlights: {hl}" if hl else "") + (f", caption \"{e['caption']}\"" if e.get("caption") else "") + f" ({win})"
    if k == "chat":
        return f"chat, {e['model_label']}, prompt {len(e['prompt'])} chars, reply excerpt {len(e.get('response', ''))} chars, verbatim from ai-run.md ({win})"
    if k == "checklist":
        items = "; ".join(f"{i['text']} [{i.get('state', 'todo')} at +{i.get('at', 0)}s]" for i in e["items"])
        return f"checklist \"{e.get('title', '')}\": {items} ({win})"
    if k == "compare":
        return f"compare: {e['left']['label']} {e['left']['value']} vs {e['right']['label']} {e['right']['value']} ({win})"
    if k == "source_card":
        return f"source card [{e['tag']}] \"{e['claim']}\", {e['source']}, {e['date']} ({win})"
    return k


def write(EP: Path, scenes: dict, plan: list, VO: dict, CLIP_VO: dict, clip1: dict, clip2: dict, key: dict, mc) -> None:
    start = {p[0]: p[2] for p in plan}
    length = {p[0]: p[3] for p in plan}
    xl = json.loads((EP / "data" / "excel_check.json").read_text(encoding="utf-8"))
    total = sum(p[3] for p in plan)
    words = sum(p[4] for p in plan)
    by_id = {s["id"]: s for s in scenes["sections"]}

    # step-card times -> chapters
    chapters = [(0.0, "What you'll make")]
    l1_time = {}
    for s in scenes["sections"]:
        for e in s["elements"]:
            m = re.match(r"Step (\d+) of (\d+)", e.get("title", "")) if e["kind"] == "title_card" else None
            if m:
                t = start[s["id"]] + e.get("at", 0)
                lvl = "L1" if s["pass"] == "manual" else "L2"
                chapters.append((t, f"{lvl} Step {m.group(1)}: {e.get('subtitle', '')}"))
                if lvl == "L1":
                    l1_time[int(m.group(1))] = t
    chapters.insert(1, (start["lvl1"], "Level 1: the practice file"))
    chapters.append((start["lvl2"], "Level 2: the one rule"))
    chapters.append((start["lvl3"], "L3: Hand it over"))
    chapters.append((start["l3-b"], "L3: What the AI did, step by step"))
    chapters.append((start["recap"], "Recap"))
    chapters.sort()
    short = [(c, chapters[i + 1][0] - c[0]) for i, c in enumerate(chapters[:-1]) if chapters[i + 1][0] - c[0] < 10]

    L = []
    L.append(f"# t01 script: {scenes['title']}\n")
    L.append(f"**Venture:** ai-job-security-channel. **Episode:** t01 (pilot). **Written:** 2026-11-06, workflow step \"produce t01\". **Format:** `FORMAT.md`. **Plan:** `PLAN.md` section 4.")
    L.append(f"**Planned length:** {mmss(total)} ({total:.0f} s at 2.6 words/s, {words} words of VO, 13 voiced sections). `node render/make.mjs t01 --dry-run` gives the renderer's own number (see `NOTES.md`). Re-time after the first TTS pass.")
    L.append("**Disclosure:** AI voice. Every company, person and number is made up (Larkspur Supply, generated by `data/make_data.py`). Every AI reply on screen is a real run, recorded verbatim in `ai-run.md` (claude-opus-5-5, 2026-11-06).")
    L.append("**Sources and tags** are listed at the end. FETCHED = primary page opened; MEASURED = computed by us with code.\n")
    L.append("**Generated** by `tools/build_scenes.py` (with `tools/script_text.py`) from the same text it writes into `scenes.json`. Edit there and rebuild; do not hand-edit this file.\n")
    L.append("## Who it is for, and what they make\n")
    L.append("- **For:** accountants, bookkeeping clerks, financial and management analysts, business operations specialists, market research analysts, sales-ops staff, office admins who keep the sales sheet, business and accounting students (7.57M workers in the matched occupations, BLSX, MEASURED; not shown on screen). Beginners in the skill.")
    L.append("- **Deliverable:** a Summary sheet of net revenue by region (rows) and month (columns) built with SUMIFS, with row and column totals, a grand total and a Check cell that reads 0 against the control total; the same table as a PivotTable; one takeaway sentence with two numbers.")
    L.append("- **Practice file:** `data/sales_q1.csv` and `data/sales_q1.xlsx` (sheet Data): 60 orders, 2026-01-02 to 2026-03-31, columns A Date, B Region, C Product, D Units, E Revenue. The solved file is `data/sales_q1_solved.xlsx` (no PivotTable: openpyxl cannot make one).")
    L.append(f"- **Tools:** Excel for Windows. Every Level 1 number, click result and screen value was checked in Excel {xl['excel_version']} by `tools/excel_check.py` (XL); Google Sheets was not tested, so the episode does not offer it. A chat AI for Level 2. For Level 3, an AI that can open files and run code: recorded with `claude -p` (claude-opus-5-5) in a temp folder holding only `sales_q1.csv`, with the Read, Write and Edit tools and a shell where only `python` and `py` commands were pre-approved. Shell commands that only read (`ls`, `head`, `wc`, `cat`, `sort`, `uniq` in its calls 1 and 2) also ran without being refused; two other calls were refused (`ai-run.md`).\n")
    L.append("## Run order\n")
    L.append("| Section | Level | Starts | Length | VO words |")
    L.append("|---|---|---|---|---|")
    for sid, ps, st, ln, nw in plan:
        L.append(f"| `{sid}` | {ps} | {mmss(st)} | {ln:.0f} s | {nw} |")
    L.append(f"| **Total** | | | **{mmss(total)}** | **{words}** |\n")

    titles = {"open": "Cold open", "lvl1": "Level card", "l1-a": "Level 1: the practice file and Step 1", "l1-b": "Level 1: Steps 2 and 3",
              "l1-c": "Level 1: Steps 4 and 5", "l1-d": "Level 1: Steps 6 and 7", "l1-e": "Level 1: Steps 8 and 9", "lvl2": "Level card",
              "l2-a": "Level 2: the tutor rule, Steps 1 and 2", "l2-b": "Level 2: Step 3", "l2-c": "Level 2: Step 4", "l2-d": "Level 2: Step 5",
              "lvl3": "Level card", "l3-a": "Level 3: the handoff", "l3-b": "Level 3: what the AI did, step by step", "recap": "Recap"}
    l1_in = {"l1-a": [1], "l1-b": [2, 3], "l1-c": [4, 5], "l1-d": [6, 7], "l1-e": [8, 9]}
    l2_in = {"l2-a": [1, 2], "l2-b": [3], "l2-c": [4], "l2-d": [5]}
    for s in scenes["sections"]:
        sid = s["id"]
        L.append(f"## `{sid}`: {titles[sid]} ({mmss(start[sid])}, {length[sid]:.0f} s)\n")
        if s["vo"]:
            L.append("**VO:**\n")
            L.append("> " + s["vo"] + "\n")
        else:
            L.append("Silent level card, 2 s.\n")
        for n in l1_in.get(sid, []):
            L.append(f"**L1 Step {n} of 9, for the viewer (on the practice file):**\n")
            for i, line in enumerate(L1_TEXT[n], 1):
                L.append(f"{i}. {line}")
            L.append("")
        for n in l2_in.get(sid, []):
            helps, run, todo = L2_TEXT[n]
            L.append(f"**L2 Step {n} of 5 (-> {helps}){'' if run else ', no AI'}:**\n")
            if run:
                L.append(f"Prompt: exact text in `ai-run.md` (run `{run}`; also `ai-runs/{run}.prompt.txt`). The reply on screen is a verbatim excerpt; the full reply is in `ai-run.md`.\n")
            L.append("*Do this with the answer:*")
            for line in todo:
                L.append(f"- {line}")
            L.append("")
        if sid == "l3-a":
            L.append("**The handoff prompt** is in `ai-run.md` (run `l3`; also `ai-runs/l3.prompt.txt`) and in the description, verbatim. On screen: the build sentence and the steps.md list, with the folder sentence, the file layout and the environment line cut with \"[...]\". The AI got a fresh temp folder holding only `sales_q1.csv`. It ran 118.2 s and made 12 tool calls. Two were refused (call 3, a `mkdir` and file write in a folder outside its own; call 6, a search for LibreOffice); its read-only shell commands in calls 1 and 2 ran. It left `summary.xlsx`, `summary.csv`, `steps.md` and `build_summary.py` (all in `ai-output/`).\n")
            L.append("**For a viewer:** Level 3 needs an AI app that can open a file and run code. We used Claude Code, which works in a folder on your computer. In a chat app that takes file uploads, attach `sales_q1.csv` and begin the prompt with \"Attached is sales_q1.csv:\" instead of \"In this folder is sales_q1.csv:\" (PLAN.md's original wording). Leave out the last line, which was for our computer.\n")
        if sid == "l3-b":
            L.append("**The map (built from its `steps.md`, its files, `tools/compare_l3.py` and the Excel test `tools/excel_check.py`):**\n")
            L.append("| # | What the AI did | Where it says so | L1 step (chapter) | What you look at | Result (MEASURED) |")
            L.append("|---|---|---|---|---|---|")
            for i, (did, where, step, look, res) in enumerate(MAP, 1):
                L.append(f"| {i} | {did} | {where} | Step {step} ({mmss(l1_time[step])}) | {look} | {res} |")
            L.append("")
            grow, dele = xl["C_ai_workbook"]["after_adding_one_order_below_row_61"], xl["C_ai_workbook"]["after_deleting_data_row_30"]
            grow1, dele1 = xl["B_solved_file"]["after_adding_one_order_below_row_61"], xl["B_solved_file"]["after_deleting_data_row_30"]
            L.append("Its route differs from Level 1 in five places. Each one replaces a Level 1 step rather than skipping it:\n")
            L.append("1. Real dates instead of text months (Step 4).")
            L.append("2. Regions A to Z, like the PivotTable (Step 5).")
            L.append("3. SUMIFS over fixed ranges that end at row 61 instead of whole columns (Step 6).")
            L.append("4. A Check against a live sum of the same rows instead of a typed control total (Step 7).")
            L.append("5. A second sum in code instead of a PivotTable (Step 8).\n")
            L.append(f"On today's file nothing in its result differs from the answer key: Excel shows the same 20 numbers and Check OK (XL). Differences 3 and 4 matter only when the file changes, and Excel shows how. With one order (50.00) added in row 62, its Summary total stays {grow['Summary_E6']:,.2f} and its Check still says {grow['Check_B5_status']}; the Level 1 file's total becomes {grow1['E6']:,.2f} and its B9 shows {grow1['B9_check']:,.2f}. With Data row 30 deleted, its total drops to {dele['Summary_E6']:,.2f} and its Check still says {dele['Check_B5_status']} (the ranges shrink to row 60); the Level 1 B9 shows {dele1['B9_check']:,.2f}. That is why the VO says: if the file will grow, ask it for whole columns and a typed control total. The episode presents this as how its workbook works, not as a mistake: the prompt never asked for either.\n")
            L.append("Its workbook stores formulas without results (openpyxl writes formulas only). Excel computed every one when we opened it (XL), but a program that reads stored values sees empty cells, so the VO says to open it in Excel before sending it.\n")
        L.append("**On screen:**\n")
        for e in s["elements"]:
            L.append(f"- {summarize(e)}")
        L.append("")

    L.append("## Chapters (planned, from the 2.6 words/s estimate; refresh after TTS)\n")
    for t, name in chapters:
        L.append(f"- {mmss(t)} {name}")
    L.append("")
    L.append("Every chapter is 10 s or longer." if not short else "Chapters under 10 s: " + ", ".join(f"{c[1]} ({d:.1f} s)" for c, d in short))
    L.append("")
    # ---- the description, exactly as it would be pasted (also written to description.txt)
    prompts = {s: (EP / "ai-runs" / f"{s}.prompt.txt").read_text(encoding="utf-8") for s in ("l2-1", "l2-3", "l2-4", "l2-5", "l3")}
    # YouTube allows 5,000 characters, and the five prompts alone are about 2,900, so the prose here is kept short.
    D = ["Net revenue by region by month from 60 sales rows: by hand (SUMIFS, PivotTable), with AI at each step, then handed to an AI and read step by step."]
    D.append("Practice files, made-up data: [PRACTICE FILE LINK: add before publishing]. Checked in Excel for Windows; Google Sheets not tested.")
    D.append("")
    D += [f"{mmss(t)} {name}" for t, name in chapters]
    D.append("")
    D.append("What the AI did -> your Level 1 step:")
    D += [f"AI {i} -> L1 Step {MAP[i - 1][2]} ({mmss(l1_time[MAP[i - 1][2]])}): {txt}" for i, txt in enumerate(MAP_SHORT, 1)]
    D.append("")
    D.append("Prompts, exactly as run:")
    for s, label in (("l2-1", "L2 Step 1"), ("l2-3", "L2 Step 3"), ("l2-4", "L2 Step 4"), ("l2-5", "L2 Step 5")):
        D += [f"{label}:", prompts[s].rstrip("\n"), ""]
    D.append("Level 3 needs an AI that can open files and run code (we used Claude Code). In a chat app, attach the CSV and start with \"Attached is sales_q1.csv:\". Skip the last line (it was for our computer).")
    D += [prompts["l3"].rstrip("\n"), ""]
    D.append("AI replies on screen are real runs (claude-opus-5-5, 2026-11-06), verbatim, trimmed with [...]. Full record: [AI-RUN RECORD LINK: add before publishing]. AI voice. Made-up data; not financial advice.")
    D.append(f"Search interest (Google Trends, YouTube US, measured 2026-11-06): {TRENDS_URL}")
    D.append(f"Excel Agent Mode, 57.2% (Microsoft Excel blog, 2025-09-29): {SSB_URL}")
    desc = "\n".join(D) + "\n"
    (EP / "description.txt").write_text(desc, encoding="utf-8")
    n_desc = len(desc.rstrip("\n"))
    L.append("## Description (draft)\n")
    L.append(f"Written to `description.txt` by the same build. **{n_desc:,} characters** against YouTube's {YT_DESC_LIMIT:,}-character limit ({'fits' if n_desc <= YT_DESC_LIMIT else f'OVER by {n_desc - YT_DESC_LIMIT:,}: see NOTES.md'}). Two placeholders must be replaced before publishing: the practice-file link and the AI-run record link (`NOTES.md`, open question 6). The prompts are byte-for-byte the files in `ai-runs/` (the L2 Step 1 and Step 5 prompts carry tab-separated rows).\n")
    L.append("````text\n" + desc + "````\n")
    L.append("## Clips (1080x1920, inline sections in `scenes.json` \"clips\")\n")
    notes = {
        1: "Task: a summary table of revenue by region by month. Payoff: one formula fills it. It ends on the filled table and the 4-step list.",
        2: "Task: an AI's revenue table (net revenue by region by month). Payoff: you can read what it did, step by step. The final table shows 15 numbers, because clips allow 4 columns (Region and the three months), so the caption says 15 shown and the VO says all 20, totals included, match a table built by hand from the same file. No \"yours\": a cold viewer built nothing.",
    }
    for n, c, cv in ((1, clip1, CLIP_VO["c1"]), (2, clip2, CLIP_VO["c2"])):
        title = scenes["clips"][n - 1]["title"]
        nw = len(cv.split())
        hook = next(e["text"] for e in c["elements"] if e["kind"] == "motion_text" and e.get("size") == "huge")
        first = re.split(r"(?<=[.?!])\s+", cv)[0]
        L.append(f"### Clip {n}: {title}\n")
        L.append(f"Shape {'A (the steps to do X by hand)' if n == 1 else 'C (what the AI actually did, mapped to steps)'}. {nw} words, about {nw / 2.6 + 0.4:.0f} s.\n")
        L.append("> " + cv + "\n")
        L.append(f"**Standalone check (computed at 2.6 words/s):** hook, 0 to 3 s, {len(hook.split())} words: \"{hook}\". First sentence, {len(first.split())} words, done by about {len(first.split()) / 2.6:.1f} s: \"{first}\" {notes[n]} No channel shorthand.\n")
        L.append("**On screen:**\n")
        for e in c["elements"]:
            L.append(f"- {summarize(e)}")
        L.append("")
    L.append("## Sources\n")
    L.append("| Key | Source | Status |")
    L.append("|---|---|---|")
    for k_, src, st in SOURCES:
        L.append(f"| {k_} | {src} | {st} |")
    L.append("")
    L.append("Claims in the VO without a number on screen: \"searches for Copilot in Excel are rising fast\" and \"searches for the skill itself are falling, but there are still far more of them\" rest on TRENDS (on the l1-a source card; the card's terms are 'copilot excel' and 'pivot table'). \"Microsoft called that the leading edge\" is not in the VO; the 57.2% is (SSB). \"In our test it stayed text\" (L2 Step 3), \"its total stayed at $25,226\", \"its Check still said OK\" and \"your Check cell showed a number both times\" (Level 3) rest on XL. The clicks rest on MSFILT and MSKEY. \"Our take: the person who can prove a table ties out is the one who can sign off on the AI's version\" is our inference, said as one.")
    (EP / "script.md").write_text("\n".join(L) + "\n", encoding="utf-8")
