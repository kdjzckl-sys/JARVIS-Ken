"""Number checks for t01 (MEASURED). Read-only on every input; writes ai-runs/check-numbers.json.

    py -3 -I episodes/t01/tools/check_numbers.py

1. Evaluates data/sales_q1_solved.xlsx (the Level 1 result) with the same formula evaluator compare_l3.py uses,
   and confirms every Summary cell, E6 and the Check cell against data/key.json.
2. Pulls every money figure and percentage out of the recorded AI replies (Level 2 Step 5, Level 3 steps.md and
   final reply) and says whether each one is in the answer key, and recomputes the percentages they quote.
"""
import importlib.util
import json
import re
import sys
from pathlib import Path

EP = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True  # no __pycache__ in the episode folder
spec =importlib.util.spec_from_file_location("cmp", EP / "tools" / "compare_l3.py")
cmp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cmp)
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

key = json.loads((EP / "data" / "key.json").read_text(encoding="utf-8"))
R, M = ["North", "South", "East", "West"], ["2026-01", "2026-02", "2026-03"]
t = key["table_cents"]
out = {"solved_workbook": [], "replies": {}}

from openpyxl import load_workbook

book = cmp.Book(load_workbook(EP / "data" / "sales_q1_solved.xlsx"))
ok_all = True
for i, g in enumerate(R, start=2):
    for c, m in zip("BCD", M):
        v = cmp.cents(book.cell("Summary", f"{c}{i}"))
        ok = v == t[g][m]
        ok_all &= ok
        out["solved_workbook"].append({"cell": f"Summary!{c}{i}", "region": g, "month": m, "evaluated_cents": v, "key_cents": t[g][m], "match": ok})
e6 = cmp.cents(book.cell("Summary", "E6"))
b9 = cmp.cents(book.cell("Summary", "B9"))
f2 = book.cell("Data", "F2")
out["solved_workbook"].append({"cell": "Summary!E6", "evaluated_cents": e6, "key_cents": key["grand_total_cents"], "match": e6 == key["grand_total_cents"]})
out["solved_workbook"].append({"cell": "Summary!B9 (Check)", "evaluated_cents": b9, "key_cents": 0, "match": b9 == 0})
out["solved_workbook"].append({"cell": "Data!F2", "evaluated": f2, "expected": "2026-01", "match": f2 == "2026-01"})
ok_all &= e6 == key["grand_total_cents"] and b9 == 0 and f2 == "2026-01"
print(f"solved workbook: {'all match' if ok_all else 'DIFFERENCES'} (12 SUMIFS cells, E6 = {e6/100:,.2f}, Check B9 = {b9/100:.2f}, F2 = {f2})")

known = {v for g in R for v in t[g].values()} | set(key["row_totals_cents"].values()) | set(key["col_totals_cents"].values())
known |= {key["grand_total_cents"], key["control_total_cents"], key["gross_sales_cents"], abs(key["refund_total_cents"]), key["refund_total_cents"], 0}
known |= {abs(int(round(float(r["revenue"]) * 100))) for r in key["refunds"]} | {int(round(float(d["row"]["Revenue"]) * 100)) for d in key["exact_duplicates"]}
replies = {
    "l2-5": EP / "ai-runs" / "l2-5.response.txt",
    "l3-steps.md": EP / "ai-output" / "steps.md",
    "l3-final-reply": EP / "ai-runs" / "l3.response.txt",
}
for name, p in replies.items():
    txt = p.read_text(encoding="utf-8")
    money = re.findall(r"[0-9][0-9,]*\.[0-9]{2}", txt)
    vals = [cmp.cents(x) for x in money]
    stray = sorted({x for x, v in zip(money, vals) if v not in known})
    pcts = re.findall(r"([0-9]+(?:\.[0-9]+)?)\s?%", txt)
    out["replies"][name] = {"money_figures": len(money), "not_in_key": stray, "percentages": pcts}
    print(f"{name}: {len(money)} money figures, {'all in the key' if not stray else 'NOT in key: ' + ', '.join(stray)}; percentages quoted: {pcts or 'none'}")

# the percentages and comparisons the replies rest on, recomputed
g = key["growth"]
rt = key["row_totals_cents"]
recomputed = {
    "West Jan to Mar %": g["West"]["jan_mar_pct"],
    "West more than doubled (Mar >= 2 x Jan)": t["West"]["2026-03"] >= 2 * t["West"]["2026-01"],
    "North share of Q1 %": round(rt["North"] / key["grand_total_cents"] * 100, 1),
    "February is the biggest month": max(M, key=lambda m: key["col_totals_cents"][m]) == "2026-02",
    "Total Feb to Mar change": (key["col_totals_cents"]["2026-03"] - key["col_totals_cents"]["2026-02"]) / 100,
    "North Feb to Mar change": (t["North"]["2026-03"] - t["North"]["2026-02"]) / 100,
    "South Feb to Mar change": (t["South"]["2026-03"] - t["South"]["2026-02"]) / 100,
    "West above East in Jan": t["West"]["2026-01"] > t["East"]["2026-01"],
    "West above East in Feb": t["West"]["2026-02"] > t["East"]["2026-02"],
    "West above East in Mar": t["West"]["2026-03"] > t["East"]["2026-03"],
    "East Jan to Mar %": g["East"]["jan_mar_pct"],
}
out["recomputed"] = recomputed
for k_, v in recomputed.items():
    print(f"  {k_}: {v}")
(EP / "ai-runs" / "check-numbers.json").write_text(json.dumps(out, indent=2, default=str) + "\n", encoding="utf-8")
