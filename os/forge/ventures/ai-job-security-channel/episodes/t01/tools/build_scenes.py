"""Build episodes/t01/scenes.json and script.md from one source, so the narration and the scenes cannot drift.

    py -3 -I episodes/t01/tools/build_scenes.py

- Every number on a spreadsheet comes from data/sales_q1.csv or data/key.json (MEASURED).
- Every chat prompt and reply is cut from ai-runs/<step>.prompt.txt / .response.txt with cut(), which asserts that
  each kept piece is a verbatim substring, in order, and joins pieces with "[...]". Nothing is retyped.
- Mid-section times (`at`) come from the VO: the word where a phrase starts, divided by 2.6 words/s (make.mjs's
  dry-run rate). Re-time against real TTS durations after the first audio pass.
"""
from __future__ import annotations

import csv
import json
import math
import re
from pathlib import Path

EP = Path(__file__).resolve().parents[1]
RUNS = EP / "ai-runs"
WPS = 2.6
TAIL = 0.4
MODEL = "claude-opus-5-5"

key = json.loads((EP / "data" / "key.json").read_text(encoding="utf-8"))
rows = list(csv.reader(open(EP / "data" / "sales_q1.csv", encoding="utf-8")))[1:]
R = ["North", "South", "East", "West"]
M = ["2026-01", "2026-02", "2026-03"]
T = key["table_cents"]
RT, CT = key["row_totals_cents"], key["col_totals_cents"]
GRAND, CONTROL = key["grand_total_cents"], key["control_total_cents"]

# Real Excel (tools/excel_check.py -> data/excel_check.json): every Level 1 number, the AI's workbook and the
# "what if the file changes" tests. The build refuses to run if Excel disagrees with the answer key.
XL = json.loads((EP / "data" / "excel_check.json").read_text(encoding="utf-8"))
XA, XB, XC = XL["A_level1_fresh_copy"], XL["B_solved_file"], XL["C_ai_workbook"]
assert "aborted" not in XL, "Excel check did not run"
assert XA["step6_B2_D5_values"] == [[T[g][m] / 100 for m in M] for g in R], "Excel Step 6 != key"
assert XA["step7_E2_E6_values"] == [RT[g] / 100 for g in R] + [GRAND / 100] and XA["step7_B9_value"] == 0
assert XA["step3_E2_E61"]["SUM"] * 100 == CONTROL and XA["step3_E2_E61"]["COUNTA (status bar Count)"] == 60
assert XA["step8_grand_total"] * 100 == GRAND and XA["step8_values_function"] == "Sum"
assert XA["l2_step3_spot_check_west_2026_03"]["SUBTOTAL_109 (status bar Sum of visible cells)"] * 100 == T["West"]["2026-03"]
assert XA["step4_filter_range_after_toggling_twice"] == "$A$1:$F$61"
assert XB["B9"] == 0 and XB["B2"] * 100 == T["North"]["2026-01"]
assert XC["Check_values"] == [GRAND / 100, CONTROL / 100, 0, "OK"]
assert XL["sort"]["negative_rows_at_top"] == 3
AI_B2 = XC["Summary_B2_formula"]
AI_ROWS_SHOWN = [r for r in XC["Summary_shown_as"][1:]]  # Excel's own display text, regions A to Z
AI_CHECK_SHOWN = XC["Check_shown_as"]
GROW_AI, GROW_L1 = XC["after_adding_one_order_below_row_61"], XB["after_adding_one_order_below_row_61"]
DEL_AI, DEL_L1 = XC["after_deleting_data_row_30"], XB["after_deleting_data_row_30"]
assert GROW_AI["Summary_E6"] * 100 == GRAND and GROW_AI["Check_B5_status"] == "OK" and GROW_L1["B9_check"] == 50
assert DEL_AI["Check_B5_status"] == "OK" and DEL_AI["Check_B4_difference"] == 0 and DEL_L1["B9_check"] != 0


def mc(c: int) -> str:
    s = "-" if c < 0 else ""
    c = abs(c)
    return f"{s}{c // 100:,}.{c % 100:02d}"


def run_text(step: str, kind: str) -> str:
    return (RUNS / f"{step}.{kind}.txt").read_text(encoding="utf-8")


def cut(text: str, pieces: list[str], sep: str = "\n[...]\n", lead: bool = False, trail: bool = False) -> str:
    """Join verbatim pieces of `text` with [...]. Each piece must occur in order."""
    pos = 0
    for p in pieces:
        i = text.find(p, pos)
        assert i >= 0, f"not verbatim (or out of order): {p[:60]!r}"
        pos = i + len(p)
    out = sep.join(pieces)
    return ("[...]\n" if lead else "") + out + ("\n[...]" if trail else "")


def words(vo: str) -> list[str]:
    return vo.split()


def at(vo: str, phrase: str, offset: float = 0.0) -> float:
    """Seconds into the section where `phrase` starts, at 2.6 words/s."""
    w = words(vo)
    p = phrase.split()
    norm = lambda xs: [x.strip(".,:;!?\"'()").lower() for x in xs]  # noqa: E731
    hits = [i for i in range(len(w) - len(p) + 1) if norm(w[i:i + len(p)]) == norm(p)]
    assert hits, f"phrase not in VO: {phrase!r}"
    assert len(hits) == 1, f"phrase occurs {len(hits)} times in its VO, so its time is ambiguous: {phrase!r}"
    return round(hits[0] / WPS + offset, 1)


def dur(vo: str) -> float:
    return math.ceil(len(words(vo)) / WPS + TAIL)


def grid_data(n_rows=None, with_month=False, order=None):
    src = order if order is not None else rows
    out = []
    for r in src[: n_rows or len(src)]:
        d, g, p, u, v = r
        row = [d, g, p, int(u), mc(int(round(float(v) * 100)))]
        if with_month:
            row.append(d[:7])
        out.append(row)
    return out


COLS = ["Date", "Region", "Product", "Units", "Revenue"]


RAW = {r[0]: r[1:] for r in XA["step7_shown_as_unformatted"][1:]}  # Excel's display before Step 7's number format


def summary_rows(fill="all", totals=False, control=False, order=R, labels_total="Total", raw=False):
    """raw=True draws what a fresh Excel sheet shows before Step 7's Ctrl+Shift+! (General format: 2524, 2649.5),
    read from Excel itself (data/excel_check.json). raw=False draws the formatted sheet (2,524.00)."""
    out = []
    for g in order:
        cells = RAW[g] if raw else [mc(T[g][m]) for m in M] + [mc(RT[g])]
        if fill == "none":
            out.append([g, "", "", "", ""])
        elif fill == "b2":
            out.append([g, cells[0] if g == order[0] else "", "", "", ""])
        else:
            out.append([g] + cells[:3] + [cells[3] if totals else ""])
    if fill == "all" and totals:
        out.append([labels_total] + (RAW["Total"] if raw else [mc(CT[m]) for m in M] + [mc(GRAND)]))
    else:
        out.append([labels_total, "", "", "", ""])
    if control:
        out.append(["", "", "", "", ""])
        out.append(["Control", f"{CONTROL // 100}" if raw else mc(CONTROL), "", "", ""])
        out.append(["Check", XA["step7_B9_shown_as"] if raw else mc(GRAND - CONTROL), "", "", ""])
    return out


SUMIFS_B2 = "=SUMIFS(Data!$E:$E, Data!$B:$B, $A2, Data!$F:$F, B$1)"
SUM_COLS = ["Region"] + M + ["Total"]

# ---------------------------------------------------------------- narration
VO = {}
# Spoken pass 2026-11-07 (Kenneth: "the reels should be like real people talk but its ai"). Every number,
# formula and click is unchanged; every at() anchor phrase still occurs exactly once in its section.
VO["open"] = (
    "This is sixty rows of sales orders, from a made-up company. And by the end of this video, you're going to turn them into this: "
    "net revenue by region and by month, with totals, and a check cell that reads zero. You'll do it three ways. "
    "First by hand, with one formula and a PivotTable. Then with AI helping at every step, but you're still the one in charge. "
    "And then you'll hand the whole job to an AI, and read what it did, step by step. "
    "The practice file's in the description, so grab it and follow along."
)
VO["l1-a"] = (
    "Searches for Copilot in Excel are up by half on the year before. Searches for the skill itself are falling, but there are still way more of them. "
    "So that's where we start. "
    "Open the practice file. The sheet's called Data. Each row is one order: a date, a region, a product, units, and revenue. "
    "Sixty rows, January to March. "
    "Step one: name the question before you touch a formula. Your manager wants net revenue by region by month, for the first quarter. "
    "That tells you three things. You add up Revenue, that's column E. You group by Region, column B. "
    "And you group by month, which you'll make from the date in column A. Product and Units? They don't matter for this question. "
    "Write the question at the top of your notes. Every step after this serves it."
)
VO["l1-b"] = (
    "Step two: check the rows before you trust them. Four quick checks. "
    "One: click any cell in the data, then go Data, Filter. Open the Region filter. "
    "You should see exactly four names: East, North, South and West. No typos, no extra spaces. "
    "Two: Revenue should sit on the right side of its cells. That means Excel's reading it as numbers, not text. "
    "Three: look for rows that repeat exactly. The file's sorted by date, so a repeat sits among that day's orders. Here it's right under its twin. "
    "There's one: January 19, East, a desk chair, $447. And with no order ID, you can't tell a second order from a double entry. "
    "So keep it, and make a note to ask. "
    "Four: open the Revenue filter and sort smallest to largest. Three rows are negative. "
    "Those are refunds, and they stay in, because net means sales minus refunds. "
    "Then press Control Z to undo the sort, so the rows go back to the file's order. "
    "Step three: get your control total. Click E2, then press Control, Shift and the down arrow. That selects every revenue value. "
    "Now look at the status bar at the bottom. Sum: $25,226. Count: 60. Write both down. "
    "Every total you build from here has to match this number."
)
VO["l1-c"] = (
    "Step four: add a Month column. In F1, type Month. In F2, use the TEXT function to turn the date into year and month. "
    "The exact formula's right there in the formula bar. Then double-click the little square at the corner of the cell to fill it down. "
    "You'll see 2026-01, 2026-02 and 2026-03. Why text? Because now every order in the same month carries the same label. "
    "And that label is what your formula's going to match. "
    "Now choose Data, Filter twice, to turn the filter off and on. That way it covers the new Month column too. "
    "Step five: lay out the summary. Add a new sheet, and name it Summary. Type the four regions down column A, A2 to A5. "
    "Across row 1, type the three months, exactly how the Month column shows them. "
    "Type an apostrophe first. That tells Excel to keep each month as plain text, same as the Month column. "
    "Then type Total at the end of row 1, and under the last region."
)
VO["l1-d"] = (
    "Step six: write one SUMIFS and fill it. Click B2. SUMIFS adds up a column, but only on the rows that pass every test you give it. "
    "So here: add up Revenue where the region matches this row, and the month matches this column. You can see it in the formula bar. "
    "The dollar signs lock what must not move. The region always comes from column A as you fill right. "
    "The month always comes from row 1 as you fill down. Fill right to D2, then down to row 5. "
    "Twelve cells, one formula. North in January: $2,524. "
    "Step seven: totals and the tie-out. In column E, add up each row. In row 6, add up each column. "
    "E6 is your grand total: $25,226. Now type your control total into B8. In B9, subtract B8 from E6. It reads zero. "
    "That zero is your proof. If it's ever not zero, go back. Step two finds missing or text rows. "
    "Step four finds months that didn't match. "
    "Last, select B2 to E9 and press Control, Shift and 1. Now every number shows two decimals and commas."
)
VO["l1-e"] = (
    "Step eight: build the same table as a PivotTable. Click any cell in Data. Choose Insert, then PivotTable, then New Worksheet. "
    "Drag Region to Rows, Month to Columns, and Revenue to Values. Make sure Values says Sum, not Count. "
    "The grand total is $25,226 again. Two methods, one answer. Notice the PivotTable sorts regions A to Z, so East comes first. "
    "So compare by name, not by row. "
    "Step nine: write the takeaway. One sentence, two numbers, both from your table. Who led the quarter? "
    "Look down column E: North, with $9,224.50. Who grew fastest from January to March? "
    "Work it out yourself: March minus January, divided by January. West went from $1,128 to $2,312.50. That's up 105 percent. "
    "So: North led Q1 with $9,224.50 in net revenue, while West grew fastest, up 105 percent. "
    "And that's level one. You built it, you proved it, and you said what it means."
)
VO["l2-a"] = (
    "In level two, you still do every step. The AI just helps with each one. One rule: ask for a hint, an explanation, or a check. "
    "Don't ask it for the whole job, because then you don't learn it. "
    "Step one goes with level one, steps one and two. Paste in the header and the first ten rows. Ask what to add up, "
    "what to group by, and what to check first. And tell it not to build the summary. Here's the real reply. "
    "Add up Revenue. Group by Region and a month made from Date. And then a sharp point: every sample row is units times a list price. "
    "So it suspects Revenue is gross, and tells you to check how refunds show up. Now run each check yourself, on all sixty rows. "
    "Sort the full file by Revenue, and three negative rows come up. Those are the refunds, so the column's sum is already net of them. "
    "It also suggests a duplicates check. That one applies here, and it finds the January 19 repeat. "
    "Step two is yours. No AI. Get the control total yourself. Everything after it gets checked against it, so you never hand that off."
)
VO["l2-b"] = (
    "Step three helps with level one, steps four to six. Tell the AI exactly where things live: Region in B, Revenue in E, "
    "Month in F, and how the Summary sheet's laid out. Ask for the one formula for B2, explained in plain words, "
    "with where the dollar signs go. Here's what came back: the same SUMIFS you built by hand, then one plain line for each part. "
    "It also says Excel sometimes turns 2026-01 into a date. In our test it stayed text, but the apostrophe makes sure. "
    "Now the important part. Type the formula yourself. Don't paste it. "
    "Say each part out loud as you type. Fill it right and down. Then spot-check one cell. Filter Data to West and March, "
    "select the Revenue cells, and read the Sum in the status bar: $2,312.50. It matches D5."
)
VO["l2-c"] = (
    "Step four helps with level one, step eight. Ask for the exact clicks to build the PivotTable. Numbered, nothing extra. "
    "You get twelve short clicks. Click a cell in your data, then Insert, PivotTable, OK. "
    "Drag Region to Rows, Month to Columns, Revenue to Values. And one thing that trips people up: if Values says Count, "
    "switch it to Sum in Value Field Settings. Follow the clicks yourself. Then compare the pivot's grand total with your "
    "control total. Both read $25,226. And if they ever differ, stop, and find out why before you go on."
)
VO["l2-d"] = (
    "Step five helps with level one, steps seven and nine. Paste in your finished table and ask two things. Check my totals. "
    "Then suggest two takeaways that quote exact numbers. It added every row and column and found nothing off. Good. "
    "But your Check cell decides, not the chat. Its takeaways: the March dip came from North and South, and West more than "
    "doubled, from $1,128 to $2,312.50. Now check its work the way you'd check a coworker's. Find each number it quoted "
    "in your table. They're all there. Redo the percent yourself: up 105 percent. One word is loose, though. It says West's March "
    "overtook East, but your table shows West passed East in February. Then write the takeaway you pick, in your own words."
)
VO["l3-a"] = (
    "Level three. One handoff. This time the AI can open files and run code. It gets a folder with only the practice file in it. "
    "The full prompt's in the description. It restates your level one rules: refunds count, because you want net revenue. "
    "Here's the core of it. Build the summary by region and month, with totals. Then write down every step: "
    "which column, the month, how many rows, the negative rows, your control total, "
    "and how you checked the total. That list is the part that matters most. It turns the AI's work into "
    "something you can actually read. It took about two minutes. Back came a workbook, the table as a CSV file, its steps, "
    "and its script. Plus one question for you."
)
VO["l3-b"] = (
    "Now read what it did, step by step, against your nine. It named Revenue as the column to add up. That's your step one. "
    "It counted sixty rows and four regions, with no spelling variants. It found the three refunds, kept them, and said they "
    "reduce the totals. It also found the January 19 repeat, kept both rows, and asked you whether to drop one. "
    "That's your step two. Its control total is $25,226. That's step three, and it matches yours to the cent. "
    "It made a Month column from the date. Your step four. One difference: it stored real dates shown as year and month, "
    "not text. A different route to the same three months. "
    "Here's its Summary sheet. It lists regions A to Z, like your PivotTable. That's step five, so compare by name. "
    "Its B2 is East in January, not North. The formula bar shows its SUMIFS: Revenue, matching region and month. Step six. "
    "One choice differs from yours, though. Its ranges stop at the last row of today's file. Yours use whole columns. "
    "We tried it in Excel. One more order below the last row, and its total stayed at $25,226. "
    "Now its Check sheet, step seven. That's what our prompt asked for: the grand total next to the sum of the Revenue column. It summed the same fixed rows, and says OK. "
    "Yours compares it with a total you typed in. A live sum moves with the data. "
    "So when that extra order came in, its Check still said OK. When we deleted an order? OK again. "
    "Your Check cell showed a number both times. "
    "So if this file will grow, ask it for whole columns and a typed control total. "
    "Instead of a PivotTable, it added the table up a second way, in code. That's its version of step eight. "
    "We compared its numbers with yours by code, and all twenty match. Its takeaway: February was the strongest month, and North "
    "the biggest region at $9,224.50, about 37 percent of the total. North's share works out to 36.6 percent, so that holds. "
    "Step nine. One caution: its file stores formulas without results, so open it in Excel before you send it."
)
VO["recap"] = (
    "So here's what you can do now. By hand: one SUMIFS fills the whole table, and a Check cell proves it ties out. "
    "With AI: you ask for hints, explanations and checks, and you still type every step. Handed off: you read the AI's steps "
    "against your nine, so you know where to look. Try it tomorrow with the practice file. Do level one by hand once, first. "
    "Then use level three on files like this, and read its steps, every time. Microsoft reported that its own Excel agent "
    "scored 57.2 percent on SpreadsheetBench, a public test of 912 spreadsheet tasks. Our take? The person who can prove "
    "a table ties out is the one who can sign off on the AI's version."
)
CLIP_VO = {}
CLIP_VO["c1"] = (
    "Okay, so one formula fills this whole summary table: revenue by region by month. First, your data needs a Month column, "
    "something like 2026-01. Step one: on a new sheet, put the regions down column A, and the months across row 1. "
    "Put an apostrophe before each month, so Excel keeps it as text. Step two: in B2, you write one SUMIFS. All it says is: "
    "add up Revenue. But only where the region matches this row, and the month matches this column. "
    "Step three: see the dollar signs? They lock column A and row 1. So you fill right, fill down, done. "
    "Step four, and don't skip it: add a total, and subtract your column's sum. It should read zero."
)
CLIP_VO["c2"] = (
    "So here's how you read an AI's spreadsheet work, step by step. "
    "We gave an AI sixty rows of sales and said: net revenue by region by month. "
    "It added up the Revenue column, and counted. Sixty rows, four regions. Good. It kept the three refunds, which is right, "
    "because we asked for net revenue. It flagged one row that repeats exactly, and asked us before dropping it. That's what you want. "
    "It made a month from each date, then wrote one SUMIFS per cell. Last, it checked itself: grand total against the column's sum. "
    "$25,226, off by zero. All twenty of its numbers, totals included? They match a table we built by hand, from the same file."
)

# ---------------------------------------------------------------- chat excerpts (verbatim cuts)
P = {s: run_text(s, "prompt") for s in ("l2-1", "l2-3", "l2-4", "l2-5", "l3")}
A = {s: run_text(s, "response") for s in ("l2-1", "l2-3", "l2-4", "l2-5", "l3")}
TAB = "\t"
CHAT = {}
CHAT["l2-1"] = (
    cut(P["l2-1"], [
        "I have a sheet of sales orders. My manager wants net revenue by region by month for the first quarter. Here are the header row and the first 10 rows:\n"
        + TAB.join(["Date", "Region", "Product", "Units", "Revenue"]) + "\n" + TAB.join(rows[0]),
        "Before I build anything: which column should I add up, which columns do I group by, and what should I check in the data first? Give me a short checklist. Don't build the summary for me.",
    ]),
    cut(A["l2-1"], [
        "**Sum:** `Revenue`, but with a caveat. In every sample row, Revenue is exactly Units × a fixed list price",
        "That suggests it's **gross** revenue, not net.",
        "**Group by:** `Region` and a **month** derived from `Date`",
        "1. **Define \"net.\"** Ask what should be deducted. Then check whether returns or credits appear as negative Units/Revenue rows",
        "5. **Duplicates.** Check for identical rows that may be double entries.",
        "7. **Totals tie out.**",
    ], trail=True),
)
CHAT["l2-3"] = (
    P["l2-3"],
    cut(A["l2-3"], [
        "Put this in **Summary!B2**:\n\n```excel\n=SUMIFS(Data!$E:$E, Data!$B:$B, $A2, Data!$F:$F, B$1)\n```\n\nThen fill it right to D2 and down to row 5.",
        "| `Data!$E:$E` | The numbers to add: the Revenue column on the Data sheet. |\n"
        "| `Data!$B:$B, $A2` | Test 1: the Region in column B must match the region name at the start of this row on Summary. |\n"
        "| `Data!$F:$F, B$1` | Test 2: the Month in column F must match the month at the top of this column on Summary. |",
        "Excel sometimes turns `2026-01` into a real date when you type it.",
        "Retype it as `'2026-01` (with a leading apostrophe) so it stays text",
    ], trail=True),
)
CHAT["l2-4"] = (P["l2-4"], A["l2-4"])
CHAT["l2-5"] = (
    cut(P["l2-5"], [
        "Here is my finished summary of net revenue by region and month, with totals:\n" + TAB.join(SUM_COLS) + "\n"
        + TAB.join(["North"] + [mc(T["North"][m]) for m in M] + [mc(RT["North"])]),
        TAB.join(["Total"] + [mc(CT[m]) for m in M] + [mc(GRAND)]) + "\nFirst, check my row totals, column totals and grand total, and tell me if any are off. Then suggest two one-sentence takeaways a sales manager would care about. Each takeaway must quote the exact numbers from the table it rests on.",
    ]),
    cut(A["l2-5"], [
        "# Total check: all correct",
        "None of the totals are off.\n\n# Two takeaways for a sales manager\n\n"
        "1. **The March dip came from the two biggest regions.** Total revenue fell from 9,878.50 in February to 8,427.00 in March because North dropped from 4,051.00 to 2,649.50 and South dropped from 3,011.00 to 2,035.00.\n\n"
        "2. **West is the growth story.** West more than doubled over the quarter, rising from 1,128.00 in January to 2,312.50 in March, and its March figure overtook East's 1,430.00.",
    ]),
)
CHAT["l3"] = (
    cut(P["l3"], [
        "Build a summary of net revenue by Region (rows) and month (columns) for January to March 2026, with row totals, column totals and a grand total.",
        "Then write steps.md: what you did, as numbered steps in plain words. Include which column you added up, how you got the month, "
        "how many rows and regions you found, how you treated the negative rows, your control total, and how you checked the grand total.",
    ], lead=True, trail=True),
    cut(A["l3"], [
        "I've built the summary: **Q1 2026 net revenue is 25,226.00**, and the grand total matches the sum of the Revenue column with a difference of 0.00.",
        "- **Data:** there are 60 rows across 4 regions, all dated January to March 2026. The 3 refund rows (−686.00 in total) are kept as they are, so they reduce the totals.",
        "**Decision for you:** one row appears twice with identical values (2026-01-19, East, Desk chair, 3 units, 447.00). Two identical orders on the same day are possible, so I kept both.",
        "Should I drop it?",
    ]),
)
for s, (p, r) in CHAT.items():
    assert len(p) <= 450, f"{s} prompt excerpt {len(p)} > 450"
    assert len(r) <= 700, f"{s} reply excerpt {len(r)} > 700"


def chat(step, at_s=None, until=None, code=False):
    p, r = CHAT[step]
    e = {"kind": "chat", "model_label": MODEL, "prompt": p, "response": r}
    if code:
        e["code"] = True
    if at_s is not None:
        e["at"] = at_s
    if until is not None:
        e["until"] = until
    return e


def card(n, of, name, color, at_s=0.0):
    return {"kind": "title_card", "title": f"Step {n} of {of}", "subtitle": name, "color": color, "at": at_s, "until": round(at_s + 1.2, 1)}


L1_STEPS = ["Name the question", "Check the rows", "Get your control total", "Add a Month column", "Lay out the summary",
            "Write one SUMIFS, fill it", "Totals and a Check of 0", "Same table as a PivotTable", "Write the takeaway"]


def l1_list(done_before: list[int], now: dict[int, float], at_s: float, until=None):
    """Level 1 step list: steps done earlier show as passed at once; this section's steps appear and pass at their time."""
    items = [{"text": f"{n} {L1_STEPS[n - 1]}", "state": "pass", "at": 0} for n in done_before]
    items += [{"text": f"{n} {L1_STEPS[n - 1]}", "state": "pass", "at": max(0.0, round(t - at_s, 1))} for n, t in now.items()]
    assert len(items) <= 7
    e = {"kind": "checklist", "title": "Level 1: 9 steps", "items": items, "at": at_s}
    if until is not None:
        e["until"] = until
    return e


def sheet(columns, rws, at_s=None, until=None, **kw):
    e = {"kind": "spreadsheet", "columns": columns, "rows": rws}
    e.update(kw)
    if at_s is not None:
        e["at"] = at_s
    if until is not None:
        e["until"] = until
    return e


def col_cells(col, r1, r2):
    return [f"{col}{r}" for r in range(r1, r2 + 1)]


S = []

# ---------------- open
v = VO["open"]
S.append({"id": "open", "pass": "intro", "duration_s": dur(v), "vo": v, "elements": [
    {"kind": "title_card", "title": "Revenue by region, by month", "subtitle": "By hand. With AI. AI does it.", "color": "white", "at": 0, "until": 2.5},
    sheet(COLS, grid_data(), 0, at(v, "net revenue by region and"), visible_rows=8, caption="Data: 60 orders, January to March"),
    sheet(SUM_COLS, summary_rows(totals=True, control=True), at(v, "net revenue by region and"),
          highlights=[{"cells": ["B9"], "color": "green", "at": at(v, "a check cell") - at(v, "net revenue by region and")}],
          caption="What you'll build: the Summary sheet"),
    {"kind": "checklist", "title": "By the end you can", "at": at(v, "You'll do it three ways"), "items": [
        {"text": "Do it by hand", "state": "todo", "at": at(v, "First by hand") - at(v, "You'll do it three ways")},
        {"text": "Do it with AI, step by step", "state": "todo", "at": at(v, "Then with AI") - at(v, "You'll do it three ways")},
        {"text": "Hand it to AI, read what it did", "state": "todo", "at": at(v, "Then you'll hand") - at(v, "You'll do it three ways")},
    ]},
]})
S.append({"id": "lvl1", "pass": "manual", "duration_s": 2, "vo": "", "elements": [
    {"kind": "title_card", "title": "Level 1: By hand", "subtitle": "Learn the skill itself", "color": "amber"}]})

# ---------------- l1-a: setup + file + step 1
v = VO["l1-a"]
t_open = at(v, "Open the practice file")
t_s1 = at(v, "Step one")
t_s1_done = at(v, "Write the question")
S.append({"id": "l1-a", "pass": "manual", "duration_s": dur(v), "vo": v, "elements": [
    {"kind": "source_card", "claim": "YouTube US, past year: 'copilot excel' +50%; 'pivot table' -32% but still 3.5x bigger",
     "source": "Google Trends, our pull", "date": "2026-11-06", "tag": "MEASURED", "at": 0, "until": t_open},
    sheet(COLS, grid_data(), t_open, visible_rows=8, caption="Data sheet: one row per order",
          highlights=[{"cells": col_cells("E", 1, 9), "color": "amber", "at": round(at(v, "You add up Revenue") - t_open, 1)},
                      {"cells": col_cells("B", 1, 9), "color": "amber", "at": round(at(v, "You group by Region") - t_open, 1)},
                      {"cells": col_cells("A", 1, 9), "color": "amber", "at": round(at(v, "And you group by month") - t_open, 1)}]),
    card(1, 9, "Name the question", "amber", t_s1),
    {"kind": "motion_text", "text": "Net revenue by region by month, Q1", "size": "small", "color": "amber", "at": round(t_s1 + 1.2, 1), "until": at(v, "That tells you")},
    l1_list([], {1: t_s1_done}, at(v, "That tells you")),
]})

# ---------------- l1-b: step 2 (four checks) + step 3
v = VO["l1-b"]
t_two, t_three, t_four = at(v, "Two: Revenue"), at(v, "Three: look"), at(v, "Four: open")
t_undo = at(v, "Then press Control Z")
t_s3 = at(v, "Step three")
by_rev = sorted(rows, key=lambda r: float(r[4]))
dup_rows = key["exact_duplicates"][0]["grid_rows"]
S.append({"id": "l1-b", "pass": "manual", "duration_s": dur(v), "vo": v, "elements": [
    card(2, 9, "Check the rows", "amber", 0),
    {"kind": "motion_text", "text": "Data > Filter. Region: 4 names", "size": "medium", "color": "amber", "at": 1.2, "until": at(v, "You should see exactly")},
    {"kind": "motion_text", "text": "East, North, South, West", "size": "medium", "color": "amber", "at": at(v, "You should see exactly"), "until": t_two},
    sheet(COLS, grid_data(), t_two, t_three, visible_rows=8, caption="Numbers sit on the right",
          highlights=[{"cells": col_cells("D", 2, 9) + col_cells("E", 2, 9), "color": "amber", "at": 0.5}]),
    sheet(COLS, grid_data(n_rows=12), t_three, t_four, visible_rows=12, caption="Rows 12 and 13 repeat exactly",
          highlights=[{"cells": [f"{c}{r}" for r in dup_rows for c in "ABCDE"], "color": "amber", "at": round(at(v, "There's one") - t_three, 1)}]),
    sheet(COLS, grid_data(order=by_rev), t_four, t_undo, visible_rows=8, caption="Revenue filter: smallest to largest",
          highlights=[{"cells": ["E2", "E3", "E4"], "color": "amber", "at": round(at(v, "Three rows are negative") - t_four, 1)}]),
    sheet(COLS, grid_data(), t_undo, t_s3, visible_rows=8, caption="Ctrl+Z: back in the file's order"),
    card(3, 9, "Get your control total", "amber", t_s3),
    sheet(COLS, grid_data(), round(t_s3 + 1.2, 1), at(v, "Look at the status bar"), visible_rows=8, selected="E2",
          highlights=[{"cells": col_cells("E", 2, 9), "color": "amber", "at": round(at(v, "then press Control Shift") - t_s3 - 1.2, 1)}],
          caption="E2, then Ctrl+Shift+Down"),
    {"kind": "motion_text", "text": "Status bar: Sum 25,226.00  Count 60", "size": "medium", "color": "amber", "at": at(v, "Look at the status bar")},
    l1_list([1], {2: at(v, "Step three"), 3: at(v, "Every total you build")}, t_two),
]})

# ---------------- l1-c: step 4 + step 5
v = VO["l1-c"]
t_s5 = at(v, "Step five")
t_refilter = at(v, "Now choose Data, Filter twice")
S.append({"id": "l1-c", "pass": "manual", "duration_s": dur(v), "vo": v, "elements": [
    card(4, 9, "Add a Month column", "amber", 0),
    sheet(COLS + ["Month"], grid_data(with_month=True), 1.2, t_refilter, visible_rows=8, selected="F2",
          formulas={"F2": '=TEXT(A2,"yyyy-mm")'},
          highlights=[{"cells": col_cells("F", 1, 9), "color": "amber", "at": round(at(v, "You'll see 2026-01") - 1.2, 1)}],
          caption="F2: TEXT turns the date into a month"),
    sheet(COLS + ["Month"], grid_data(with_month=True), t_refilter, t_s5, visible_rows=8,
          highlights=[{"cells": [f"{c}1" for c in "ABCDEF"], "color": "amber", "at": 0.5}],
          caption="Data > Filter twice: Month gets a filter too"),
    card(5, 9, "Lay out the summary", "amber", t_s5),
    sheet(SUM_COLS, summary_rows(fill="none"), round(t_s5 + 1.2, 1), selected="B1", formula_bar="'2026-01",
          highlights=[{"cells": ["A2", "A3", "A4", "A5"], "color": "amber", "at": round(at(v, "Type the four regions") - t_s5 - 1.2, 1)},
                      {"cells": ["B1", "C1", "D1"], "color": "amber", "at": round(at(v, "Across row 1") - t_s5 - 1.2, 1)},
                      {"cells": ["E1", "A6"], "color": "amber", "at": round(at(v, "Then type Total") - t_s5 - 1.2, 1)}],
          caption="Type '2026-01: the ' keeps it as text"),
    l1_list([1, 2, 3], {4: t_s5, 5: at(v, "Then type Total") + 2.5}, 1.2),
]})

# ---------------- l1-d: step 6 + step 7
v = VO["l1-d"]
t_fill = at(v, "Twelve cells")
t_s7 = at(v, "Step seven")
t_fmt = at(v, "Last, select B2")
S.append({"id": "l1-d", "pass": "manual", "duration_s": dur(v), "vo": v, "elements": [
    card(6, 9, "Write one SUMIFS, fill it", "amber", 0),
    sheet(SUM_COLS, summary_rows(fill="b2", raw=True), 1.2, t_fill, selected="B2", formulas={"B2": SUMIFS_B2},
          highlights=[{"cells": ["A2"], "color": "amber", "at": round(at(v, "The region always comes") - 1.2, 1)},
                      {"cells": ["B1"], "color": "amber", "at": round(at(v, "The month always comes") - 1.2, 1)}],
          caption="One formula in B2"),
    sheet(SUM_COLS, summary_rows(fill="all", raw=True), t_fill, t_s7, selected="B2", formulas={"B2": SUMIFS_B2},
          highlights=[{"cells": [f"{c}{r}" for r in range(2, 6) for c in "BCD"], "color": "amber", "at": 0}],
          caption="Filled right, then down: 12 cells"),
    card(7, 9, "Totals and a Check of 0", "amber", t_s7),
    sheet(SUM_COLS, summary_rows(totals=True, control=True, raw=True), round(t_s7 + 1.2, 1), t_fmt, selected="B9", formulas={"B9": "=E6-B8", "E6": "=SUM(E2:E5)"},
          highlights=[{"cells": ["E2", "E3", "E4", "E5"], "color": "amber", "at": round(at(v, "In column E") - t_s7 - 1.2, 1)},
                      {"cells": ["B6", "C6", "D6", "E6"], "color": "amber", "at": round(at(v, "In row 6") - t_s7 - 1.2, 1)},
                      {"cells": ["B8"], "color": "amber", "at": round(at(v, "Now type your control") - t_s7 - 1.2, 1)},
                      {"cells": ["B9"], "color": "amber", "at": round(at(v, "In B9") - t_s7 - 1.2, 1)}],
          caption="Check = grand total - control total"),
    sheet(SUM_COLS, summary_rows(totals=True, control=True), t_fmt, selected="B9", formulas={"B9": "=E6-B8"},
          highlights=[{"cells": [f"{c}{r}" for r in range(2, 10) for c in "BCDE"], "color": "amber", "at": round(at(v, "press Control, Shift and 1") - t_fmt, 1)}],
          caption="Ctrl+Shift+1: two decimals and commas"),
    l1_list([1, 2, 3, 4, 5], {6: t_fill, 7: at(v, "That zero is your proof")}, 1.2),
]})

# ---------------- l1-e: step 8 + step 9
v = VO["l1-e"]
t_drag = at(v, "Drag Region")
t_s9 = at(v, "Step nine")
t_work = at(v, "Work it out yourself")
pivot_rows = [[g] + [mc(T[g][m]) for m in M] + [mc(RT[g])] for g in key["pivot_row_order"]]
pivot_rows.append(["Grand Total"] + [mc(CT[m]) for m in M] + [mc(GRAND)])
S.append({"id": "l1-e", "pass": "manual", "duration_s": dur(v), "vo": v, "elements": [
    card(8, 9, "Same table as a PivotTable", "amber", 0),
    {"kind": "motion_text", "text": "Insert > PivotTable > New Worksheet", "size": "medium", "color": "amber", "at": 1.2, "until": t_drag},
    sheet(["Row Labels"] + M + ["Grand Total"], pivot_rows, t_drag, t_s9,
          highlights=[{"cells": ["E6"], "color": "amber", "at": round(at(v, "The grand total is") - t_drag, 1)},
                      {"cells": ["A2"], "color": "amber", "at": round(at(v, "Notice the PivotTable") - t_drag, 1)}],
          caption="PivotTable: Region rows, Month columns, Sum of Revenue"),
    card(9, 9, "Write the takeaway", "amber", t_s9),
    sheet(SUM_COLS, summary_rows(totals=True), round(t_s9 + 1.2, 1),
          highlights=[{"cells": ["E2"], "color": "amber", "at": round(at(v, "Look down column E") - t_s9 - 1.2, 1)},
                      {"cells": ["B5", "D5"], "color": "amber", "at": round(at(v, "West went from") - t_s9 - 1.2, 1)}],
          caption="North led Q1. West grew fastest, +105%."),
    {"kind": "motion_text", "text": "(2,312.50 - 1,128.00) / 1,128.00 = +105%", "size": "small", "color": "amber", "at": t_work, "until": at(v, "That's level one")},
    l1_list([3, 4, 5, 6, 7], {8: t_s9, 9: at(v, "That's level one") + 0.5}, at(v, "That's level one")),
]})

# ---------------- level 2
S.append({"id": "lvl2", "pass": "ai", "duration_s": 2, "vo": "", "elements": [
    {"kind": "title_card", "title": "Level 2: With AI", "subtitle": "You drive. AI helps at each step.", "color": "blue"}]})

v = VO["l2-a"]
t_s1 = at(v, "Step one goes")
t_reply = at(v, "Here's the real reply")
t_run = at(v, "Now run each check")
t_s2 = at(v, "Step two is yours")
S.append({"id": "l2-a", "pass": "ai", "duration_s": dur(v), "vo": v, "elements": [
    {"kind": "motion_text", "text": "Ask for a hint, an explanation, a check", "size": "medium", "color": "blue", "at": 0, "until": t_s1},
    card(1, 5, "Ask what to check first", "blue", t_s1),
    chat("l2-1", round(t_s1 + 1.2, 1), t_run),
    sheet(COLS, grid_data(order=by_rev), t_run, at(v, "It also suggests"), visible_rows=8, caption="All 60 rows, Revenue smallest first",
          highlights=[{"cells": ["E2", "E3", "E4"], "color": "blue", "at": round(at(v, "three negative rows come up") - t_run, 1)}]),
    sheet(COLS, grid_data(n_rows=12), at(v, "It also suggests"), t_s2, visible_rows=12, caption="Its duplicates check: rows 12 and 13",
          highlights=[{"cells": [f"{c}{r}" for r in dup_rows for c in "ABCDE"], "color": "blue", "at": round(at(v, "That one applies") - at(v, "It also suggests"), 1)}]),
    {"kind": "checklist", "title": "Do this with the answer", "at": t_run, "until": t_s2, "items": [
        {"text": "Run its checks on all rows -> L1 Step 2", "state": "pass", "at": 0.5},
        {"text": "3 refunds: the sum is already net", "state": "pass", "at": round(at(v, "Those are the refunds") - t_run, 1)},
        {"text": "Duplicates check fits: Jan 19 repeat", "state": "pass", "at": round(at(v, "That one applies") - t_run, 1)},
    ]},
    card(2, 5, "Control total: yours", "blue", t_s2),
    {"kind": "motion_text", "text": "No AI here: Sum 25,226.00, Count 60", "size": "medium", "color": "amber", "at": round(t_s2 + 1.2, 1)},
    {"kind": "checklist", "title": "This one's yours", "at": round(t_s2 + 1.2, 1), "items": [
        {"text": "Control total by hand -> L1 Step 3", "state": "pass", "at": 1.0}]},
]})

v = VO["l2-b"]
t_imp = at(v, "Now the important part")
t_spot = at(v, "Then spot-check")
S.append({"id": "l2-b", "pass": "ai", "duration_s": dur(v), "vo": v, "elements": [
    card(3, 5, "Ask for the formula, explained", "blue", 0),
    chat("l2-3", 1.2, t_spot),
    {"kind": "checklist", "title": "Do this with the answer", "at": t_imp, "items": [
        {"text": "Type it yourself -> L1 Step 6", "state": "pass", "at": 0.6},
        {"text": "Say each part out loud", "state": "pass", "at": round(at(v, "Say each part") - t_imp, 1)},
        {"text": "Fill right to D, down to row 5", "state": "pass", "at": round(at(v, "Fill it right") - t_imp, 1)},
        {"text": "Spot-check West, March = D5", "state": "pass", "at": round(at(v, "It matches D5") - t_imp, 1)},
    ]},
    {"kind": "motion_text", "text": "West, 2026-03: status bar Sum 2,312.50", "size": "small", "color": "blue", "at": t_spot},
]})

v = VO["l2-c"]
t_follow = at(v, "Follow the clicks yourself")
S.append({"id": "l2-c", "pass": "ai", "duration_s": dur(v), "vo": v, "elements": [
    card(4, 5, "Ask for the PivotTable clicks", "blue", 0),
    chat("l2-4", 1.2, at(v, "Then compare")),
    {"kind": "checklist", "title": "Do this with the answer", "at": at(v, "And one thing"), "items": [
        {"text": "Values must say Sum, not Count", "state": "pass", "at": round(at(v, "switch it to Sum") - at(v, "And one thing"), 1)},
        {"text": "Follow the clicks -> L1 Step 8", "state": "pass", "at": round(t_follow - at(v, "And one thing"), 1)},
        {"text": "Grand total = control -> L1 Step 7", "state": "pass", "at": round(at(v, "Both read") - at(v, "And one thing"), 1)}]},
    {"kind": "compare", "at": at(v, "Then compare"),
     "left": {"label": "Your control total", "value": mc(CONTROL), "color": "amber", "sub": "L1 Step 3"},
     "right": {"label": "Pivot grand total", "value": mc(GRAND), "color": "blue", "sub": "built from its clicks"}},
]})

v = VO["l2-d"]
t_check = at(v, "Now check its work")
S.append({"id": "l2-d", "pass": "ai", "duration_s": dur(v), "vo": v, "elements": [
    card(5, 5, "Ask it to check your totals", "blue", 0),
    chat("l2-5", 1.2),
    {"kind": "checklist", "title": "Do this with the answer", "at": at(v, "But your Check cell"), "items": [
        {"text": "Your Check cell decides -> L1 Step 7", "state": "pass", "at": 0.6},
        {"text": "Find each quoted number", "state": "pass", "at": round(at(v, "Find each number") - at(v, "But your Check cell"), 1)},
        {"text": "Redo the %: +105% -> L1 Step 9", "state": "pass", "at": round(at(v, "Redo the percent") - at(v, "But your Check cell"), 1)},
        {"text": "West passed East in Feb, not Mar", "state": "pass", "at": round(at(v, "One word is loose") - at(v, "But your Check cell"), 1)},
        {"text": "Rewrite it in your own words", "state": "pass", "at": round(at(v, "Then write the takeaway") - at(v, "But your Check cell"), 1)},
    ]},
]})

# ---------------- level 3
S.append({"id": "lvl3", "pass": "both", "duration_s": 2, "vo": "", "elements": [
    {"kind": "title_card", "title": "Level 3: AI does it", "subtitle": "One handoff. Then read what it did.", "color": "green"}]})

v = VO["l3-a"]
t_back = at(v, "Back came")
t_core = at(v, "Here's the core of it")
ai_rows = [[g] + [mc(T[g][m]) for m in M] + [mc(RT[g])] for g in key["pivot_row_order"]]
ai_rows.append(["Total"] + [mc(CT[m]) for m in M] + [mc(GRAND)])
assert AI_ROWS_SHOWN == ai_rows, "Excel's display of the AI's Summary differs from the key"
AI_COLS = XC["Summary_shown_as"][0]
S.append({"id": "l3-a", "pass": "both", "duration_s": dur(v), "vo": v, "elements": [
    {"kind": "motion_text", "text": "One folder. One file. One prompt.", "size": "medium", "color": "green", "at": 0, "until": t_core},
    chat("l3", t_core, t_back + 6),
    sheet(AI_COLS, AI_ROWS_SHOWN, round(t_back + 6, 1),
          highlights=[{"cells": ["E6"], "color": "green", "at": 0.6}], caption="The AI's Summary sheet, regions A to Z"),
]})

v = VO["l3-b"]
t_sum = at(v, "Here's its Summary sheet")
t_ranges = at(v, "One choice differs")
t_check = at(v, "Now its Check sheet")
t_cmp2 = at(v, "So when that extra order")
t_ask = at(v, "If this file will grow")
t_code = at(v, "Instead of a PivotTable")
items_a = [
    ("Added up Revenue -> L1 Step 1", at(v, "That's your step one")),
    ("Rows, regions, refunds -> L1 Step 2", at(v, "It also found")),
    ("Flagged the Jan 19 repeat -> L1 Step 2", at(v, "That's your step two")),
    ("Control total 25,226.00 -> L1 Step 3", at(v, "That's step three")),
    ("Month from Date (real dates) -> L1 Step 4", at(v, "A different route")),
]
items_b = [
    ("Regions A to Z by month -> L1 Step 5", t_ask),
    ("SUMIFS to row 61 only -> L1 Step 6", t_ask),
    ("Checks a live sum, not yours -> L1 Step 7", t_ask),
    ("Added it up again in code -> L1 Step 8", at(v, "That's its version")),
    ("Takeaway with numbers -> L1 Step 9", at(v, "Step nine")),
]
check_rows = [r for r in AI_CHECK_SHOWN[1:]]
S.append({"id": "l3-b", "pass": "both", "duration_s": dur(v), "vo": v, "elements": [
    {"kind": "checklist", "title": "What the AI did, step by step", "at": 0, "until": t_sum,
     "items": [{"text": t, "state": "pass", "at": a} for t, a in items_a]},
    {"kind": "compare", "at": at(v, "Its control total"), "until": t_sum,
     "left": {"label": "Your control total", "value": mc(CONTROL), "color": "amber", "sub": "L1 Step 3"},
     "right": {"label": "AI's control total", "value": "25,226.00", "color": "green", "sub": "its steps.md, step 6"}},
    # The AI's Summary sheet is shown alone, so its 66-character formula fits the formula bar.
    sheet(AI_COLS, AI_ROWS_SHOWN, t_sum, t_ranges, selected="B2", formulas={"B2": AI_B2},
          highlights=[{"cells": ["A2", "A3", "A4", "A5"], "color": "green", "at": round(at(v, "It lists regions") - t_sum, 1)},
                      {"cells": ["A2", "B1"], "color": "green", "at": round(at(v, "Its B2 is East") - t_sum, 1)}],
          caption="Its Summary: regions A to Z, so B2 is East, Jan"),
    sheet(AI_COLS, AI_ROWS_SHOWN, t_ranges, t_check, selected="B2", formulas={"B2": AI_B2},
          caption="Its ranges stop at row 61. Yours use whole columns."),
    sheet(AI_CHECK_SHOWN[0], check_rows, t_check, t_ask, selected="B3", formulas={"B2": "=Summary!E6", "B3": "=SUM(Data!E2:E61)"},
          highlights=[{"cells": ["B5"], "color": "green", "at": round(at(v, "and says OK") - t_check, 1)}],
          caption="Its Check: a live sum of the same rows"),
    {"kind": "compare", "at": t_cmp2, "until": t_ask,
     "left": {"label": "Your Check, +1 order", "value": f"{GROW_L1['B9_check']:,.2f}", "color": "amber", "sub": "L1 Step 7, B9"},
     "right": {"label": "Its Check, +1 order", "value": GROW_AI["Check_B5_status"], "color": "green", "sub": "tested in Excel"}},
    {"kind": "checklist", "title": "What the AI did, continued", "at": t_ask,
     "items": [{"text": t, "state": "pass", "at": round(a - t_ask, 1)} for t, a in items_b]},
    {"kind": "motion_text", "text": "Ask for whole columns and a typed total", "size": "small", "color": "white", "at": t_ask, "until": t_code},
    {"kind": "motion_text", "text": "20 of 20 numbers match yours", "size": "medium", "color": "green", "at": at(v, "We compared its numbers"),
     "until": at(v, "One caution")},
    {"kind": "motion_text", "text": "Open it in Excel before you send it", "size": "small", "color": "white", "at": at(v, "One caution")},
]})

v = VO["recap"]
S.append({"id": "recap", "pass": "outro", "duration_s": dur(v), "vo": v, "elements": [
    {"kind": "checklist", "title": "You can now", "at": 0, "items": [
        {"text": "By hand: SUMIFS + a Check of 0", "state": "pass", "at": at(v, "By hand: one")},
        {"text": "With AI: hints and checks, you type", "state": "pass", "at": at(v, "With AI")},
        {"text": "Handed off: read its steps vs your 9", "state": "pass", "at": at(v, "Handed off")},
    ]},
    {"kind": "motion_text", "text": "Try it tomorrow: practice file below", "size": "small", "color": "white", "at": at(v, "Try it tomorrow"), "until": at(v, "Microsoft reported")},
    {"kind": "source_card", "claim": "Excel Agent Mode scored 57.2% on SpreadsheetBench's 912 tasks",
     "source": "Microsoft Excel blog, Building Agent Mode in Excel", "date": "2025-09-29", "tag": "FETCHED", "at": at(v, "Microsoft reported")},
]})

# ---------------- clips
v = CLIP_VO["c1"]
t2, t3, t4 = at(v, "Step two"), at(v, "Step three"), at(v, "Step four")
c1_cols = ["Region"] + M
c1_empty = [[g, "", "", ""] for g in R]
c1_full = [[g] + [mc(T[g][m]) for m in M] for g in R]
clip1 = {"id": "c1-sumifs", "pass": "manual", "duration_s": dur(v), "vo": v, "elements": [
    {"kind": "motion_text", "text": "One formula fills the table", "size": "huge", "color": "amber", "at": 0, "until": 3},
    sheet(c1_cols, c1_empty, 3, t3, caption="Type '2026-01 so it stays text",
          highlights=[{"cells": ["A2", "A3", "A4", "A5"], "color": "amber", "at": round(at(v, "put the regions") - 3, 1)},
                      {"cells": ["B1", "C1", "D1"], "color": "amber", "at": round(at(v, "the months across") - 3, 1)},
                      {"cells": ["B2"], "color": "amber", "at": round(t2 - 3, 1)}]),
    sheet(c1_cols, c1_full, t3, highlights=[{"cells": [f"{c}{r}" for r in range(2, 6) for c in "BCD"], "color": "amber", "at": 0.3}],
          caption="Filled right, then down: 12 cells"),
    {"kind": "motion_text", "text": SUMIFS_B2, "size": "small", "color": "amber", "at": t2, "until": t4},
    {"kind": "checklist", "title": "Revenue by region by month", "at": t4, "items": [
        {"text": "1 Regions down, months across", "state": "pass", "at": 0},
        {"text": "2 One SUMIFS in B2", "state": "pass", "at": 0.6},
        {"text": "3 Fill right, then down", "state": "pass", "at": 1.2},
        {"text": "4 Total minus your sum = 0", "state": "pass", "at": round(at(v, "It should read zero") - t4, 1)},
    ]},
]}
v = CLIP_VO["c2"]
t_end = at(v, "All twenty")
c2_rows = [[g] + [mc(T[g][m]) for m in M] for g in key["pivot_row_order"]]
c2_rows.append(["Total"] + [mc(CT[m]) for m in M])
clip2 = {"id": "c2-ai-map", "pass": "both", "duration_s": dur(v), "vo": v, "elements": [
    {"kind": "motion_text", "text": "Read an AI's revenue table", "size": "huge", "color": "green", "at": 0, "until": 3},
    {"kind": "checklist", "title": "What the AI did", "at": 3, "until": t_end, "items": [
        {"text": "Added up Revenue: 60 rows", "state": "pass", "at": round(at(v, "It added up") - 3, 1)},
        {"text": "Kept the 3 refunds (net)", "state": "pass", "at": round(at(v, "It kept the three") - 3, 1)},
        {"text": "Flagged 1 exact repeat, asked", "state": "pass", "at": round(at(v, "It flagged") - 3, 1)},
        {"text": "Month from date, SUMIFS per cell", "state": "pass", "at": round(at(v, "It made a month") - 3, 1)},
        {"text": "Total - column sum = 0", "state": "pass", "at": round(at(v, "Last, it checked") - 3, 1)},
    ]},
    sheet(["Region", "Jan 2026", "Feb 2026", "Mar 2026"], c2_rows, t_end, caption="15 shown. All 20 match a hand-built table.",
          highlights=[{"cells": [f"{c}{r}" for r in range(2, 7) for c in "BCD"], "color": "green", "at": 0.3}]),
]}

scenes = {
    "schema_version": 1,
    "id": "t01",
    "title": "Pivot tables and SUMIFS: by hand, with AI, and letting AI do it",
    "synthetic_data": True,
    "disclosure": {"label": "AI voice / AI-assisted", "model_label": f"AI runs: {MODEL}, recorded 2026-11-06"},
    "sections": S,
    "clips": [
        {"n": 1, "title": "One SUMIFS formula fills a whole summary table", "sections": [clip1]},
        {"n": 2, "title": "How to read an AI's revenue table, step by step", "sections": [clip2]},
    ],
}
(EP / "scenes.json").write_text(json.dumps(scenes, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- report
def est(vo):
    return len(words(vo)) / WPS


total = 0.0
plan = []
for s in S:
    length = max(s["duration_s"], est(s["vo"]) + TAIL if s["vo"] else 0)
    plan.append((s["id"], s["pass"], total, length, len(words(s["vo"]))))
    total += length
for pid, ps, start, length, nw in plan:
    print(f"{pid:7s} {ps:6s} start {start/60:5.2f} min  {length:6.1f}s  {nw:4d} words")
print(f"total {total/60:.2f} min, {sum(p[4] for p in plan)} words, voiced {sum(1 for s in S if s['vo'])}")
for c in (clip1, clip2):
    print(f"clip {c['id']}: {len(words(c['vo']))} words, {est(c['vo']) + TAIL:.1f}s")
long = [(s["id"], x) for s in S + [clip1, clip2] for x in re.split(r"(?<=[.?!:])\s+", s["vo"]) if len(x.split()) > 20]
print("sentences over 20 words:", long or "none")
banned = ["gotcha", "caught the ai", "ai got it wrong", "job security", "ai-proof", "will ai take your job", "replace you"]
hits = [(s["id"], b) for s in S + [clip1, clip2] for b in banned if b in s["vo"].lower()]
print("banned words:", hits or "none")

# ---------------------------------------------------------------- script.md
import importlib.util  # noqa: E402
import sys  # noqa: E402

sys.dont_write_bytecode = True  # no __pycache__ in the episode folder

_spec = importlib.util.spec_from_file_location("script_text", EP / "tools" / "script_text.py")  # -I keeps tools/ off sys.path
script_text = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(script_text)

script_text.write(EP, scenes, plan, VO, CLIP_VO, clip1, clip2, key, mc)
print("wrote script.md")
