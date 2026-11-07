"""Writes episodes/t01/script.md. Called by tools/build_scenes.py, which passes the same VO and scenes it wrote to
scenes.json, so the script and the scenes cannot disagree. The viewer-facing step text (exact formulas and clicks,
which the VO deliberately does not read aloud) lives here."""
from __future__ import annotations

import json
import re
from pathlib import Path

L1_TEXT = {
    1: [
        "Write the question down: **net revenue by region by month, Q1 2026.**",
        "Add up **E Revenue**. Group by **B Region**, and by month, which you will make from **A Date**.",
        "C Product and D Units are not needed for this question.",
    ],
    2: [
        "Turn on filters (Data > Filter, or Ctrl+Shift+L). Open the **Region** filter: exactly 4 names, East, North, South, West.",
        "Revenue should be right-aligned. Right-aligned means Excel reads numbers; a left-aligned number is text and SUM skips it.",
        "Look for rows that repeat exactly. The file is sorted by date, so a repeat sits right under its twin: **rows 12 and 13**, 2026-01-19, East, Desk chair, 3, 447.00. There is no order ID, so you cannot tell a second order from a double entry. Keep both and write a note to ask whoever owns the export.",
        "Sort Revenue smallest to largest. **3 negative rows** come to the top (refunds, -686.00 in total). They stay in: net revenue is sales minus refunds.",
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
        "If your Excel is not in English, the date letters in TEXT may be local ones; check the TEXT help page in your language.",
    ],
    5: [
        "New sheet, named **Summary**. A1: `Region`. A2:A5: North, South, East, West.",
        "B1:D1: `'2026-01`, `'2026-02`, `'2026-03`. The apostrophe keeps each one as text, the same as the Month column; without it Excel turns 2026-01 into a date.",
        "E1: `Total`. A6: `Total`.",
    ],
    6: [
        "B2: `=SUMIFS(Data!$E:$E, Data!$B:$B, $A2, Data!$F:$F, B$1)`.",
        "Read it as: add up Revenue where Region matches this row's region and Month matches this column's month.",
        "`$A2`: the column stays A as you fill right; the row moves as you fill down. `B$1`: the row stays 1 as you fill down; the column moves as you fill right. The `$E:$E`, `$B:$B`, `$F:$F` ranges never move.",
        "Fill right to D2, then down to D5. B2 should read **2,524.00**.",
    ],
    7: [
        "E2: `=SUM(B2:D2)`, filled down to E5. B6: `=SUM(B2:B5)`, filled right to E6. E6 = **25,226.00**.",
        "A8: `Control`. B8: type your control total, `25226`. A9: `Check`. B9: `=E6-B8`. It must read **0.00**.",
        "Not 0? Step 2 finds text numbers or missing rows; Step 4 finds month labels that do not match.",
    ],
    8: [
        "Click any cell in Data. Insert > PivotTable > New Worksheet > OK.",
        "Drag Region to Rows, Month to Columns, Revenue to Values. Values must say **Sum of Revenue** (if it says Count: Value Field Settings > Sum).",
        "Grand total **25,226.00** = Summary E6. Rows sort A to Z (East, North, South, West), so compare by name, not by position.",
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
        "Its point about \"net\": the first 10 rows have no refunds, so it cannot tell. Sorting Revenue on the full file shows 3 negative rows: those are the refunds.",
        "Keep an extra check only if it applies to your file. Its duplicates check applies: it finds the rows 12-13 repeat. Its price check (Revenue / Units = list price) also holds on this file.",
    ]),
    2: ("L1 Step 3", None, [
        "No AI. Get the control total yourself: Sum 25,226.00, Count 60. Everything after this is checked against it, so it is never outsourced.",
    ]),
    3: ("L1 Steps 4-6", "l2-3", [
        "Type the formula yourself; do not paste it.",
        "Say each part out loud: what it adds up, where it looks, what it matches.",
        "Fill it right and down.",
        "Spot-check one cell: filter Data to West and 2026-03, select the Revenue cells, read Sum in the status bar: 2,312.50 = Summary D5.",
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
    ("A SUMIFS in each cell over fixed ranges ($E$2:$E$61)", "Summary B2:D5", 6, "click B2: sums E, matches B to A2 and F to B1", "12/12 cells evaluate to the key"),
    ("Total row and column; Check sheet: ROUND(grand total - column sum, 2) and an OK flag", "Check sheet", 7, "Check B4 = 0.00, B5 = OK", "match (evaluated by our code; Excel not opened)"),
    ("Recomputed the whole table a second way in code (exact decimals), its stand-in for the PivotTable", "steps.md step 9; build_summary.py", 8, "summary.csv vs your PivotTable, cell by cell", "20/20 numbers match"),
    ("Takeaway: February strongest at 9,878.50; North biggest at 9,224.50, \"about 37%\"", "steps.md, last line", 9, "both numbers are in your table; North's share recomputed = 36.6%", "holds"),
]

SOURCES = [
    ("TRENDS", "Google Trends explore endpoints, YouTube US, 5 years weekly; last 52 weeks vs the 52 before: 'copilot excel' 7.2 -> 10.8 (+50%), 'pivot table' 55.0 -> 37.3 (-32%); 37.3 / 10.8 = 3.45, shown as 3.5x. File: `research/restart/data/learning-and-format/trends_sum2.txt`", "MEASURED 2026-11-06"),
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
    L.append("- **Tools:** Excel (or Google Sheets); a chat AI for Level 2; for Level 3 an AI that can open files and run code (recorded with `claude -p`, claude-opus-5-5, tools limited to Read, Write, Edit and Python, in a temp folder holding only `sales_q1.csv`).\n")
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
            L.append("**The handoff prompt** is in `ai-run.md` (run `l3`; also `ai-runs/l3.prompt.txt`), verbatim. The AI got a fresh temp folder holding only `sales_q1.csv`. It ran 118.2 s, 12 tool calls, 2 refused by the sandbox (a write outside its folder, and a search for LibreOffice). It left `summary.xlsx`, `summary.csv`, `steps.md` and `build_summary.py` (all in `ai-output/`).\n")
        if sid == "l3-b":
            L.append("**The map (built from its `steps.md`, its files and `tools/compare_l3.py`):**\n")
            L.append("| # | What the AI did | Where it says so | L1 step (chapter) | What you look at | Result (MEASURED) |")
            L.append("|---|---|---|---|---|---|")
            for i, (did, where, step, look, res) in enumerate(MAP, 1):
                L.append(f"| {i} | {did} | {where} | Step {step} ({mmss(l1_time[step])}) | {look} | {res} |")
            L.append("")
            L.append("Its route differs from Level 1 in three places, and each one replaces a Level 1 step rather than skipping it: real dates instead of text months (Step 4), regions A to Z (Step 5, like the PivotTable), and a second sum in code instead of a PivotTable (Step 8). Nothing in its result differs from the answer key. One open caution: its workbook stores formulas without results, and nobody has opened it in Excel yet (`NOTES.md`).\n")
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
    L.append("## Description (draft)\n")
    L.append(f"{scenes['title']}\n")
    L.append("Turn 60 raw sales rows into net revenue by region by month, three ways: by hand with SUMIFS and a PivotTable, with AI helping at each step, and by handing the whole job to an AI and reading what it did.\n")
    L.append("Practice file: sales_q1.xlsx / sales_q1.csv (made-up company, made-up numbers). Solved file: sales_q1_solved.xlsx.\n")
    L.append("What the AI did, mapped to the Level 1 steps:")
    for i, (did, where, step, look, res) in enumerate(MAP, 1):
        L.append(f"- AI step {i} = L1 Step {step} ({mmss(l1_time[step])}): {did}.")
    L.append("")
    L.append("Every AI prompt and reply shown is a real run (Claude, claude-opus-5-5, recorded 2026-11-06), shown verbatim; long replies are trimmed with [...]. Full text: [link to ai-run.md]. AI voice. No financial advice: this is a spreadsheet procedure on made-up data.\n")
    L.append("Sources: Google Trends, YouTube US, measured 2026-11-06 (search interest). Microsoft Excel blog, \"Building Agent Mode in Excel\", 2025-09-29: https://techcommunity.microsoft.com/blog/excelblog/building-agent-mode-in-excel/4457320\n")
    L.append("## Clips (1080x1920, inline sections in `scenes.json` \"clips\")\n")
    for n, c, cv in ((1, clip1, CLIP_VO["c1"]), (2, clip2, CLIP_VO["c2"])):
        title = scenes["clips"][n - 1]["title"]
        nw = len(cv.split())
        L.append(f"### Clip {n}: {title}\n")
        L.append(f"Shape {'A (the steps to do X by hand)' if n == 1 else 'C (what the AI actually did, mapped to steps)'}. {nw} words, about {nw / 2.6 + 0.4:.0f} s.\n")
        L.append("> " + cv + "\n")
        L.append("**Standalone check:** the 0-3 s hook names the task and the payoff, the first sentence says what the viewer will get, no channel shorthand, and it ends on the finished table, not a cliffhanger.\n")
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
    L.append("Claims in the VO without a number on screen: \"searches for AI help in Excel are rising fast\" and \"searches for the skill itself are falling, but there are still far more of them\" rest on TRENDS (on the l1-a source card). \"Microsoft called that the leading edge\" is not in the VO; the 57.2% is (SSB). \"Our take: the person who can prove a table ties out is the one who can sign off on the AI's version\" is our inference, said as one.")
    (EP / "script.md").write_text("\n".join(L) + "\n", encoding="utf-8")
