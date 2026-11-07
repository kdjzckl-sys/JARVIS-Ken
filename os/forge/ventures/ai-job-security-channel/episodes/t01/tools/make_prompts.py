"""Fill the PLAN.md Level 2 and Level 3 prompts for t01 and write them to ai-runs/*.prompt.txt.

    py -3 -I episodes/t01/tools/make_prompts.py

[PASTE: ...] slots are filled from data/sales_q1.csv and data/key.json (MEASURED). The prompt wording is PLAN.md
section 4, with column letters changed to match this practice file (Region B, Revenue E, Month F; see NOTES.md).
"""
import csv
import json
from pathlib import Path

EP = Path(__file__).resolve().parents[1]
TAB = "\t"
NL = "\n"

rows = list(csv.reader(open(EP / "data" / "sales_q1.csv", encoding="utf-8")))
paste1 = NL.join(TAB.join(r) for r in rows[:11])
k = json.load(open(EP / "data" / "key.json", encoding="utf-8"))


def mc(c: int) -> str:
    s = "-" if c < 0 else ""
    c = abs(c)
    return f"{s}{c // 100:,}.{c % 100:02d}"


R = ["North", "South", "East", "West"]
M = ["2026-01", "2026-02", "2026-03"]
lines = [TAB.join(["Region"] + M + ["Total"])]
for g in R:
    lines.append(TAB.join([g] + [mc(k["table_cents"][g][m]) for m in M] + [mc(k["row_totals_cents"][g])]))
lines.append(TAB.join(["Total"] + [mc(k["col_totals_cents"][m]) for m in M] + [mc(k["grand_total_cents"])]))
paste5 = NL.join(lines)

PROMPTS = {
    "l2-1": (
        "I have a sheet of sales orders. My manager wants net revenue by region by month for the first quarter. "
        "Here are the header row and the first 10 rows:" + NL + paste1 + NL +
        "Before I build anything: which column should I add up, which columns do I group by, and what should I check "
        "in the data first? Give me a short checklist. Don't build the summary for me."
    ),
    "l2-3": (
        "I'm in Excel. On a sheet called Data, Region is in column B, Revenue is in column E, and I added a Month column "
        "in F with text like 2026-01. On a sheet called Summary, region names are in A2:A5 and months are in B1:D1, typed "
        "the same way. Write the one formula for Summary!B2 that adds up Revenue for that row's region and that column's "
        "month. Explain each part in plain words, and where the $ signs go so I can fill it right and down."
    ),
    "l2-4": (
        "In Excel, give me the exact clicks to make a PivotTable from my Data sheet with Region as rows, Month as columns, "
        "and the sum of Revenue as values. Numbered clicks only, no extra explanation."
    ),
    "l2-5": (
        "Here is my finished summary of net revenue by region and month, with totals:" + NL + paste5 + NL +
        "First, check my row totals, column totals and grand total, and tell me if any are off. Then suggest two "
        "one-sentence takeaways a sales manager would care about. Each takeaway must quote the exact numbers from the "
        "table it rests on."
    ),
    "l3": (
        "In this folder is sales_q1.csv: one row per order for a made-up company, with Date, Region, Product, Units and "
        "Revenue. Refunds are rows with negative Revenue, and they count: I want net revenue." + NL +
        "Build a summary of net revenue by Region (rows) and month (columns) for January to March 2026, with row totals, "
        "column totals and a grand total." + NL +
        "Save summary.xlsx with three sheets: Data (the rows as given, plus a Month column), Summary (SUMIFS formulas that "
        "point at Data), and Check (the grand total next to the sum of the Revenue column, and their difference). Also "
        "save the same table with computed values as summary.csv." + NL +
        "Then write steps.md: what you did, as numbered steps in plain words. Include which column you added up, how you "
        "got the month, how many rows and regions you found, how you treated the negative rows, your control total, and "
        "how you checked the grand total. End with one takeaway sentence that quotes numbers from the summary." + NL +
        "On this computer, run Python as `py -3` (it has openpyxl)."
    ),
}

for name, text in PROMPTS.items():
    (EP / "ai-runs" / f"{name}.prompt.txt").write_text(text, encoding="utf-8")
    print(f"{name}: {len(text)} chars")
