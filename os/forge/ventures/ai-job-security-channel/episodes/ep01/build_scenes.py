"""Generate episodes/ep01/scenes.json from script.md (VO lines), ai-run.md outputs and the sheet data.

Run: py -3 -I episodes/ep01/build_scenes.py   (from the venture folder). Stdlib only.
Single source of truth: the `**VO [id]:**` lines in script.md. AI text is read verbatim from the recorded
files and split only at blank lines; the script asserts the pieces concatenate back to the original.
"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
NL = chr(10)
RUN = os.path.join(HERE, "_no_scratch")  # always read the recorded text from ai-run.md


def rd(p):
    return open(p, encoding="utf8").read()


def run_file(name):
    p = os.path.join(RUN, name)
    if os.path.exists(p):
        return rd(p)
    # fall back to the copy inside ai-run.md (verbatim blocks)
    md = rd(os.path.join(HERE, "ai-run.md"))
    titles = {"p1.txt": "## Prompt 1", "o1.txt": "## Reply 1", "p2.txt": "## Prompt 2", "o2.txt": "## Reply 2", "p3.txt": "## Prompt 3", "o3.txt": "## Reply 3"}
    i = md.index(titles[name])
    a = md.index("~~~text" + NL, i) + len("~~~text" + NL)
    b = md.index(NL + "~~~", a)
    return md[a:b]


script = rd(os.path.join(HERE, "script.md"))
VO = {}
for m in re.finditer(r"^\*\*VO \[([a-z0-9-]+)\]:\*\* (.+)$", script, re.M):
    VO[m.group(1)] = m.group(2).strip()


def vo(i):
    return VO[i]


def words(s):
    return len(s.split())


def est(s, tail=1.0):
    return math.ceil(words(s) / 2.6 + tail)


# ---------------- data ----------------
rows = json.load(open(os.path.join(HERE, "sheet-rows.json"), encoding="utf8"))
p1, p2, p3 = run_file("p1.txt"), run_file("p2.txt"), run_file("p3.txt")
o1, o2, o3 = run_file("o1.txt"), run_file("o2.txt"), run_file("o3.txt")
MODEL = "claude-sonnet-5-5"
DATE = "2026-11-06"
CHAT_LABEL = MODEL + " | " + DATE + " | fresh chat | raw output"


def money(x):
    return "%.2f" % x


def disp_rows(upto=15, extra=None):
    out = []
    for (i, d, r, p, u, pr, rev) in rows:
        if i > upto:
            break
        base = [d, r, p, u, money(pr), money(rev)]
        if extra is not None:
            base = base + [extra.get(i, "")]
        out.append(base)
    return out


COLS = ["Date", "Region", "Product", "Units", "Unit Price", "Revenue"]
NORTH_MARCH = [4, 6, 8, 10, 12, 13, 15, 17, 19, 21, 22]
AI_FORMULA = 'SUMPRODUCT((TRIM(B2:B25)="North")*(A2:A25>=DATE(2026,3,1))*(A2:A25<DATE(2026,4,1))*F2:F25)'
assert AI_FORMULA in o1, "AI formula not found verbatim in reply 1"
MY_SUMIFS = '=SUMIFS(F2:F25,B2:B25,"North",A2:A25,">="&DATE(2026,3,1),A2:A25,"<"&DATE(2026,4,1))'


def cells(rs, cols="ABCDEF"):
    return [c + str(r) for r in rs for c in cols]


# ---------------- verbatim chat paging ----------------
def lines_est(par, per=92):
    return sum(max(1, math.ceil(len(l) / per)) for l in par.split(NL))


def paginate(text, budget):
    pars = text.split(NL + NL)
    pages, cur, used = [], [], 0
    for par in pars:
        n = lines_est(par) + (1 if cur else 0)
        if cur and used + n > budget:
            pages.append(cur)
            cur, used = [], 0
            n = lines_est(par)
        cur.append(par)
        used += n
    if cur:
        pages.append(cur)
    out = [(NL + NL).join(p) for p in pages]
    assert (NL + NL).join(out) == text, "pagination changed the text"
    return out


def prompt1_display():
    # the pasted table is replaced on screen by a bracketed note; everything else is verbatim
    head, rest = p1.split(NL + NL, 1)
    table, tail = rest.split(NL + NL, 1)
    assert table.startswith("Date" + chr(9)) and table.count(NL) == 24
    note = "[pasted here: rows 1-25 of the sheet, tab-separated, exactly as in the file, including the messy rows]"
    return head + NL + NL + note + NL + NL + tail


PAGE_BUDGET = 15
r1 = paginate(o1, PAGE_BUDGET)
r2 = paginate(o2, PAGE_BUDGET)
r3 = paginate(o3, PAGE_BUDGET)
print("reply pages:", len(r1), len(r2), len(r3), file=sys.stderr)
assert len(r1) == 3 and len(r2) == 2 and len(r3) == 4, (len(r1), len(r2), len(r3))
CONT = "[reply continues]"


def chat(prompt, response=None, at=None, until=None, code=None):
    e = {"kind": "chat", "model_label": CHAT_LABEL, "prompt": prompt}
    if response is not None:
        e["response"] = response
    if code:
        e["code"] = True
    if at is not None:
        e["at"] = at
    if until is not None:
        e["until"] = until
    return e


def sheet(rows_, selected=None, formula_bar=None, caption=None, highlights=None, columns=None, at=None, formulas=None):
    e = {"kind": "spreadsheet", "columns": columns or COLS, "rows": rows_}
    if formulas:
        e["formulas"] = formulas
    if highlights:
        e["highlights"] = highlights
    if selected:
        e["selected"] = selected
    if formula_bar is not None:
        e["formula_bar"] = formula_bar
    if caption:
        e["caption"] = caption
    if at is not None:
        e["at"] = at
    return e


def passcard(title, color, until=2.6):
    return {"kind": "title_card", "title": title, "color": color, "at": 0, "until": until}


def sec(id_, pass_, elements, voice=None, floor=None):
    v = VO[id_] if voice is None else voice
    d = floor if floor is not None else (est(v) if v else 10)
    return {"id": id_, "pass": pass_, "vo": v, "duration_s": d, "elements": elements}


sections = []

# ---- cold open
d_cold = est(vo("cold-open"))
sections.append(sec("cold-open", "intro", [
    sheet(disp_rows(15, {2: "2,627.50"}), selected="G2", formula_bar="=" + AI_FORMULA, columns=COLS + ["Spare cell"],
          caption="The AI's formula pasted into Excel: the cell shows 2,627.50", highlights=[{"cells": ["G2"], "color": "blue", "at": 1}]),
    {"kind": "compare", "left": {"label": "The reply said", "value": "3,002.50", "color": "blue", "sub": "By hand: 3,002.50"},
     "right": {"label": "Excel returned", "value": "2,627.50", "color": "blue", "sub": "10 rows matched"},
     "gap": {"label": "$375.00 gap", "color": "red"}, "at": 0},
    {"kind": "title_card", "title": "Manual. AI. Both.", "subtitle": "One task, three passes", "color": "white", "at": max(1, d_cold - 7)},
], floor=d_cold))

# ---- stakes
d = est(vo("stakes"))
sections.append(sec("stakes", "intro", [
    {"kind": "source_card", "claim": "Bookkeeping, accounting and auditing clerks: 1,532,400 jobs (2025), projected -6% for 2025-35. Headcount measured, change a forecast.", "source": "BLS Occupational Outlook Handbook", "date": "accessed 2026-11-06", "tag": "FORECAST", "at": 0},
    {"kind": "source_card", "claim": "Accountants and auditors: 1,595,200 jobs, projected +5% for 2025-35. Change is a forecast.", "source": "BLS Occupational Outlook Handbook", "date": "accessed 2026-11-06", "tag": "FORECAST", "at": round(d * 0.18, 1)},
    {"kind": "source_card", "claim": "Ages 22-25 in the most AI-exposed jobs: employment about 19% below trend. Descriptive, not causal.", "source": "Stanford Digital Economy Lab", "date": "2026-08-12", "tag": "FETCHED", "at": round(d * 0.42, 1)},
    {"kind": "source_card", "claim": "About half of employees use AI at work once a year or never (reported).", "source": "Gallup, search summary", "date": "2026-04", "tag": "SEARCH-ONLY", "at": round(d * 0.7, 1)},
], floor=d))

# ---- sheet and question
d = est(vo("sheet"))
sections.append(sec("sheet", "intro", [
    sheet(disp_rows(15), caption="24 rows. Synthetic data. (First 14 rows shown.)"),
    {"kind": "motion_text", "text": "Q1: Total revenue, North, March 2026.", "size": "medium", "color": "amber", "at": 0},
    {"kind": "motion_text", "text": "Q2: Variance against a $3,200 budget.", "size": "medium", "color": "blue", "at": 0},
], floor=d))

# ---- manual read
d = est(vo("manual-read"))
run = 0.0
items = []
t0 = 17.0
step = (d * 0.72 - t0) / 12.0
for n, i in enumerate(NORTH_MARCH):
    rev = [r for r in rows if r[0] == i][0][6]
    run += rev
    items.append({"text": "row %d  +%s = %s" % (i, "{:,.2f}".format(rev), "{:,.2f}".format(run)), "state": "pass" if n == len(NORTH_MARCH) - 1 else "todo", "at": round(t0 + n * step, 1)})
items.append({"text": "11 rows. $3,002.50.", "state": "pass", "at": round(d * 0.82, 1)})
assert abs(run - 3002.5) < 1e-9
sections.append(sec("manual-read", "manual", [
    passcard("PASS 1. MANUAL", "amber"),
    sheet(disp_rows(15), highlights=[{"cells": cells([4, 6, 8, 10, 12, 13, 15]), "color": "amber", "at": 14}], caption="North, March rows in amber (rows 17-22 continue below the visible grid)"),
    {"kind": "checklist", "title": "Hand tally", "items": items},
], floor=d))

# ---- manual formula
d = est(vo("manual-formula"))
sections.append(sec("manual-formula", "manual", [
    sheet(disp_rows(15, {2: "2,447.50"}), selected="G2", formula_bar=MY_SUMIFS, columns=COLS + ["Spare cell"],
          caption="Sum range F, region = North, date on or after Mar 1, date before Apr 1", highlights=[{"cells": ["G2"], "color": "amber", "at": 14}]),
    {"kind": "compare", "left": {"label": "By hand", "value": "3,002.50", "color": "amber", "sub": "11 rows"},
     "right": {"label": "My SUMIFS", "value": "2,447.50", "color": "amber", "sub": "9 rows"}, "gap": {"label": "$555.00 apart", "color": "red"}, "at": round(d * 0.55, 1)},
], floor=d))

# ---- AI pass
d = est(vo("ai-prompt"))
sections.append(sec("ai-prompt", "ai", [
    passcard("PASS 2. AI", "blue"),
    sheet(disp_rows(15), caption="The sheet, pasted as text with the prompt (rows 13 and 15 left as they are)"),
    chat(prompt1_display(), at=0),
], floor=d))

d = est(vo("ai-reply-a"))
sections.append(sec("ai-reply-a", "ai", [chat("[prompt 1, shown on the previous screen]", r1[0], at=0)], floor=d))
sections.append(sec("ai-reply-b", "ai", [chat(CONT, r1[1], at=0)], voice="", floor=11))
sections.append(sec("ai-reply-c", "ai", [chat(CONT, r1[2], at=0)], voice="", floor=11))

d = est(vo("ai-paste"))
sections.append(sec("ai-paste", "ai", [
    sheet(disp_rows(15, {2: "2,627.50"}), selected="G2", formula_bar="=" + AI_FORMULA, columns=COLS + ["Spare cell"],
          caption="Pasted into a spare cell in Excel 16.0: 2,627.50", highlights=[{"cells": ["G2"], "color": "blue", "at": 3}]),
    {"kind": "compare", "left": {"label": "Reply said", "value": "3,002.50", "color": "blue", "sub": "formula result, as stated"},
     "right": {"label": "Excel returned", "value": "2,627.50", "color": "blue", "sub": "10 rows matched"}, "gap": {"label": "$375.00 gap", "color": "red"}, "at": round(d * 0.2, 1)},
], floor=d))

d = est(vo("ai-var"))
sections.append(sec("ai-var", "ai", [chat(p2, r2[0], at=0)], floor=d))
sections.append(sec("ai-var-b", "ai", [chat(CONT, r2[1], at=0)], voice="", floor=8))

# ---- both pass
d = est(vo("both-12"))
sections.append(sec("both-12", "both", [
    passcard("PASS 3. BOTH", "green"),
    sheet(disp_rows(15, {2: "24"}), selected="G2", formula_bar="=COUNTA(A2:A25)", columns=COLS + ["Spare cell"], caption="COUNTA(A2:A25) = 24, ROWS(F2:F25) = 24. Row 6, row 12, row 22: total drops by 180.00, 112.50, 270.00."),
    {"kind": "checklist", "title": "The five checks", "items": [
        {"text": "1 Ranges reach the last row", "state": "pass", "at": round(d * 0.3, 1)},
        {"text": "2 Compute 3 rows by hand", "state": "pass", "at": round(d * 0.62, 1)}]},
], floor=d))

d = est(vo("both-3"))
sections.append(sec("both-3", "both", [
    {"kind": "compare", "left": {"label": "By hand", "value": "3,002.50", "color": "amber", "sub": "11 rows"},
     "right": {"label": "AI formula, in Excel", "value": "2,627.50", "color": "blue", "sub": "10 rows (COUNTIFS with the same tests: 10)"},
     "gap": {"label": "1 row skipped, $375.00 short", "color": "red"}, "at": 0},
    {"kind": "checklist", "title": "The five checks", "items": [
        {"text": "1 Ranges reach the last row", "state": "pass", "at": 0},
        {"text": "2 Compute 3 rows by hand", "state": "pass", "at": 0.6},
        {"text": "3 Count and total vs hand tally", "state": "fail", "at": round(d * 0.22, 1)}]},
], floor=d))

helper = {}
for (i, dt, rg, p, u, pr, rev) in rows:
    if i > 15:
        break
    helper[i] = "in" if (rg.strip() == "North" and dt.startswith("2026-03") and i != 15) else "out"
assert helper[13] == "in" and helper[15] == "out"
d = est(vo("both-4"))
sections.append(sec("both-4", "both", [
    sheet(disp_rows(15, helper), columns=COLS + ["Check"], selected="A15", formula_bar="'2026-03-19   (date stored as text; shown with a leading apostrophe)",
          caption="Check column = the AI formula's own tests: TRIM(region)=North and a date test. Row 15 is out.",
          highlights=[{"cells": ["B13"], "color": "amber", "at": round(d * 0.2, 1)}, {"cells": ["A15", "G15"], "color": "red", "at": round(d * 0.3, 1)}]),
    {"kind": "checklist", "title": "The five checks", "items": [
        {"text": "3 Count and total vs hand tally", "state": "fail", "at": 0},
        {"text": "4 Read every row that differs", "state": "pass", "at": round(d * 0.7, 1)}]},
], floor=d))

sections.append(sec("both-5a", "both", [chat(p3, r3[0], at=0)], voice="", floor=14))
sections.append(sec("both-5b", "both", [chat(CONT, r3[1], at=0)], voice="", floor=14))
sections.append(sec("both-5c", "both", [chat(CONT, r3[2], at=0)], voice="", floor=12))
d = est(vo("both-5d"))
sections.append(sec("both-5d", "both", [
    chat(CONT, r3[3], at=0),
    sheet(disp_rows(15, {2: "3,002.50"}), selected="G2", columns=COLS + ["Spare cell"],
          formula_bar='=SUMPRODUCT((TRIM(SUBSTITUTE(B2:B25,CHAR(160)," "))="North")*(--A2:A25>=DATE(2026,3,1))*(--A2:A25<DATE(2026,4,1))*F2:F25)',
          caption="The AI's fix, run in Excel 16.0: 3,002.50 over 11 rows. Matches the hand key.", highlights=[{"cells": ["G2"], "color": "green", "at": 2}], at=0),
], floor=d))

# ---- wrap
d = est(vo("wrap"))
sections.append(sec("wrap", "outro", [
    {"kind": "compare", "left": {"label": "Used as is", "value": "2,627.50", "color": "red", "sub": "-17.9% vs $3,200 budget"},
     "right": {"label": "Checked against the key", "value": "3,002.50", "color": "green", "sub": "-6.2% vs $3,200 budget"},
     "gap": {"label": "$375.00 hidden in one row", "color": "red"}, "at": 0},
    {"kind": "checklist", "title": "The five checks", "items": [
        {"text": "1 Ranges reach the last row", "state": "pass", "at": round(d * 0.4, 1)},
        {"text": "2 Compute 3 rows by hand", "state": "pass", "at": round(d * 0.45, 1)},
        {"text": "3 Count and total vs your hand tally", "state": "pass", "at": round(d * 0.5, 1)},
        {"text": "4 Read every row that differs", "state": "pass", "at": round(d * 0.55, 1)},
        {"text": "5 Give the AI the evidence, re-check", "state": "pass", "at": round(d * 0.6, 1)}]},
    {"kind": "source_card", "claim": "Models do well on clear spreadsheet problems and worse when information is ambiguous (abstract only).", "source": "Thorne, arXiv 2309.00095", "date": "2023", "tag": "FETCHED", "at": round(d * 0.7, 1)},
    {"kind": "title_card", "title": "Next: a chatbot invented a refund policy.", "subtitle": "Narration: AI voice. Model: " + MODEL + ", " + DATE + ". Prompts, raw outputs and data in the description.", "color": "white", "at": max(2, d - 9)},
], floor=d))

# ---------------- clips (1080x1920) ----------------
SAID = {"label": "The reply said", "value": "3,002.50", "color": "blue"}
GOT = {"label": "Excel returned", "value": "2,627.50", "color": "blue", "sub": "one row skipped"}

c1 = [
    {"id": "c1-hook", "pass": "ai", "duration_s": 4, "vo": "This AI's formula was three hundred seventy-five dollars off.", "elements": [{"kind": "motion_text", "text": "$375 OFF", "size": "huge", "color": "red"}]},
    {"id": "c1-body", "pass": "ai", "duration_s": 12, "vo": "The reply said three thousand, two dollars fifty. Pasted into Excel, the formula returns twenty-six twenty-seven fifty. One row skipped, a date stored as text. The reply never said so. My hand total is what exposed it.",
     "elements": [{"kind": "compare", "left": SAID, "right": GOT, "gap": {"label": "$375.00 gap", "color": "red"}, "at": 0},
                  {"kind": "motion_text", "text": "By hand: 3,002.50", "size": "medium", "color": "amber", "at": 4}]},
    {"id": "c1-end", "pass": "outro", "duration_s": 3, "vo": "", "elements": [{"kind": "title_card", "title": "Manual. AI. Both.", "color": "white"}]},
]
c2 = [
    {"id": "c2-hook", "pass": "ai", "duration_s": 7, "vo": "Here is the exact prompt I gave the AI.", "elements": [chat(prompt1_display(), at=0)]},
    {"id": "c2-reply", "pass": "ai", "duration_s": 14, "vo": "It wrote a SUMPRODUCT with TRIM and said the result is three thousand and two dollars fifty. Raw output, unedited. Its only warning about dates was a conditional note at the bottom.",
     "elements": [chat("[prompt shown above]", NL.join(o1.split(NL)[:7]), at=0)]},
    {"id": "c2-result", "pass": "ai", "duration_s": 7, "vo": "In Excel, that formula returns twenty-six twenty-seven fifty.",
     "elements": [{"kind": "compare", "left": SAID, "right": GOT, "gap": {"label": "$375.00 gap", "color": "red"}, "at": 0}]},
]
assert NL.join(o1.split(NL)[:7]) in o1
c3 = [
    {"id": "c3-hook", "pass": "both", "duration_s": 7, "vo": "I checked three rows by hand. All three passed. The formula was still wrong.",
     "elements": [{"kind": "checklist", "title": "3 rows by hand", "items": [
         {"text": "Row 6: 180.00", "state": "pass", "at": 0}, {"text": "Row 12: 112.50", "state": "pass", "at": 0.6}, {"text": "Row 22: 270.00", "state": "pass", "at": 1.2}]}]},
    {"id": "c3-count", "pass": "both", "duration_s": 16, "vo": "Then I counted. By hand, eleven rows. The formula's tests count ten, and its total is three hundred seventy-five short. What caught it was the full hand tally. Do the whole task by hand once.",
     "elements": [{"kind": "compare", "left": {"label": "By hand", "value": "11 rows", "color": "amber", "sub": "3,002.50"}, "right": {"label": "Formula", "value": "10 rows", "color": "blue", "sub": "2,627.50"},
                   "gap": {"label": "1 row skipped", "color": "red"}, "at": 0}]},
]
clips = [{"n": 1, "title": "The error reveal", "sections": c1}, {"n": 2, "title": "The prompt, and what it got wrong", "sections": c2}, {"n": 3, "title": "The check that catches it", "sections": c3}]

scenes = {
    "schema_version": 1, "id": "ep01",
    "title": "I let AI write my Excel formulas. Here's the one it got wrong",
    "synthetic_data": True,
    "disclosure": {"label": "AI voice / AI-assisted", "model_label": "Model: " + MODEL + ", " + DATE},
    "sections": sections, "clips": clips,
}
out = os.path.join(HERE, "scenes.json")
open(out, "w", encoding="utf8", newline=NL).write(json.dumps(scenes, indent=2, ensure_ascii=False) + NL)
tot = sum(words(s["vo"]) for s in sections)
print("sections", len(sections), "voiced", sum(1 for s in sections if s["vo"]), "VO words", tot, "~minutes at 2.6 w/s", round(sum(max(s["duration_s"], words(s["vo"]) / 2.6 + 0.4) for s in sections) / 60, 1), file=sys.stderr)
for cl in clips:
    print("clip", cl["n"], "voiced", sum(1 for s in cl["sections"] if s["vo"]), "words", sum(words(s["vo"]) for s in cl["sections"]), file=sys.stderr)
