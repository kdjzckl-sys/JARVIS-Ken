"""Write episodes/t01/ai-run.md from the recorded run files, so every prompt and reply in it is byte-for-byte
what was sent and what came back (nothing retyped).

    py -3 -I episodes/t01/tools/write_ai_run.py

Inputs: ai-runs/<step>.prompt.txt, .response.txt, .meta.json; ai-output/steps.md, tool-calls.json, compare.json;
ai-runs/check-numbers.json.
"""
import json
import re
from pathlib import Path

EP = Path(__file__).resolve().parents[1]
RUNS = EP / "ai-runs"
F = "````"  # replies contain ``` fences, so blocks use four backticks

STEPS = [
    ("l2-1", "L2 Step 1", "L1 Steps 1-2", "Ask what to add up, what to group by, and what to check first"),
    ("l2-3", "L2 Step 3", "L1 Steps 4-6", "Ask for the one SUMIFS, explained, with the $ signs"),
    ("l2-4", "L2 Step 4", "L1 Step 8", "Ask for the exact PivotTable clicks"),
    ("l2-5", "L2 Step 5", "L1 Steps 7 and 9", "Ask it to check your totals and suggest takeaways"),
    ("l3", "Level 3", "all 9", "One handoff to an AI that opens files and runs code"),
]
ADJUST = {
    "l2-1": "PLAN.md wording unchanged. `[PASTE: ...]` filled with the header and the first 10 data rows of `data/sales_q1.csv`, tab-separated.",
    "l2-3": "PLAN.md wording, with the column letters changed to match this practice file: Region **B** (PLAN: C), Revenue **E** (PLAN: H), Month **F** (PLAN: I). Reason in `NOTES.md` (the renderer draws column letters from A, so the file has 5 columns).",
    "l2-4": "PLAN.md wording unchanged.",
    "l2-5": "PLAN.md wording unchanged. `[PASTE: ...]` filled with Summary!A1:E6 from the answer key (`manual-key.md`), tab-separated.",
    "l3": "PLAN.md wording with three changes: (1) \"Attached is\" became \"In this folder is\", because the run reads the file from its working folder; (2) the column list is this file's (Date, Region, Product, Units, Revenue; PLAN listed Order ID, Rep and Unit Price too); (3) one environment line was added at the end, \"On this computer, run Python as `py -3` (it has openpyxl).\", because on this box plain `python` is a different install without openpyxl. That line is production plumbing, not part of the lesson; on screen it is trimmed with \"[...]\".",
}


def block(text: str) -> str:
    return f"{F}text\n{text}\n{F}"


meta = {s: json.loads((RUNS / f"{s}.meta.json").read_text(encoding="utf-8")) for s, *_ in STEPS}
L = []
L.append("# t01 AI runs, verbatim\n")
L.append("Every prompt and reply below is copied by `tools/write_ai_run.py` from the files `tools/run_ai.py` saved during the run. Nothing is retyped, tidied or fixed. Each run happened once; no run was repeated, discarded or picked from several.\n")
L.append("**Model:** `claude-opus-5-5`, pinned with `--model`, and confirmed in each transcript (`models_in_transcript`). **Recorded:** 2026-11-06 (US Eastern).\n")
L.append("**How each run was made** (`tools/run_ai.py`):")
L.append("- Forge preflight first (`py -3 -I os/forge/bench/preflight.py --json`); every run started on verdict GO.")
L.append("- Run lock: `mkdir %LOCALAPPDATA%/jarvis/ajs-ai-run.lock`, removed afterwards (also on failure).")
L.append("- A fresh, empty temp dir outside the repo (`%TEMP%/ajs-t01-<step>-*`). Level 2 dirs held nothing; the Level 3 dir held only `sales_q1.csv`.")
L.append("- `claude -p --model claude-opus-5-5 --safe-mode --setting-sources local --no-session-persistence --output-format stream-json --verbose`, prompt on stdin. `--safe-mode` turns off CLAUDE.md files, hooks, plugins, MCP servers and skills, and `--setting-sources local` skips user and project settings, so no repo or user instructions reach the model. The parent Claude session's environment variables were removed from the child.")
L.append("- Level 2 runs: `--tools \"\"` (no tools at all: a plain chat, like pasting into a chat AI).")
L.append("- Level 3 run: `--tools Read,Write,Edit,Bash --allowedTools \"Read,Write,Edit,Bash(python:*),Bash(py:*)\" --permission-mode dontAsk --permission-prompts none`. Pre-approved: the Read, Write and Edit tools, and shell (Bash) commands that start with `python` or `py`. Shell commands that only read also ran without being refused: calls 1 and 2 below ran `ls`, `head`, `wc`, `cat`, `sort` and `uniq` (call 1 also ran `py -3`). The transcript shows that they ran; we have not checked which Claude Code rule let them through. Two calls were refused automatically: call 3 (`mkdir` and writing a script into a folder outside its run dir) and call 6 (a search for LibreOffice with `where` and `ls`, then `py -3`). So \"limited to Read, Write, Edit and Python\" would be wrong: read-only shell commands were allowed too.")
L.append("- Effort level: the CLI default (not set; user settings not loaded). Default Claude Code system prompt (no custom system prompt).")
L.append("- Cost figures are what the CLI reported (`total_cost_usd`), for scale only.\n")
L.append("## Runs at a glance\n")
L.append("| Run | Helps with | Started | Duration (wall) | Turns | Exit | Reported cost |")
L.append("|---|---|---|---|---|---|---|")
for s, name, helps, _ in STEPS:
    m = meta[s]
    L.append(f"| {name} (`{s}`) | {helps} | {m['started_at']} | {m['duration_s']} s | {m['num_turns']} | {m['exit_code']} / {m['result_subtype']} | ${m['total_cost_usd_reported']:.4f} |")
L.append("\nL2 Step 2 (the control total) is done by hand, with no AI, by design (`FORMAT.md`: at least one Level 2 step uses no AI).\n")

for s, name, helps, what in STEPS:
    m = meta[s]
    L.append(f"---\n\n## {name}: {what} (-> {helps})\n")
    L.append(f"- Started {m['started_at']}, ended {m['ended_at']}, {m['duration_s']} s wall clock ({m['duration_ms_reported']} ms reported by the CLI), {m['num_turns']} turn(s).")
    L.append(f"- Model in transcript: {', '.join(m['models_in_transcript'])}. Tools available: {m['init_tools'] if m['init_tools'] else 'none'}.")
    L.append(f"- Run dir: `{m['cwd']}`, files at start: {m['run_dir_files_before'] or 'none'}.")
    L.append(f"- Transcript: `{m['transcript']}`.")
    L.append(f"- Prompt changes from PLAN.md: {ADJUST[s]}\n")
    L.append("**Prompt (verbatim, as sent):**\n")
    L.append(block((RUNS / f"{s}.prompt.txt").read_text(encoding="utf-8")))
    L.append("")
    L.append("**Reply (verbatim):**\n")
    L.append(block((RUNS / f"{s}.response.txt").read_text(encoding="utf-8")))
    L.append("")
    if s == "l3":
        calls = json.loads((EP / "ai-output" / "tool-calls.json").read_text(encoding="utf-8"))
        L.append(f"**What it did, from its own transcript** ({len(calls['tool_calls'])} tool calls; full list in `ai-output/tool-calls.json`):\n")
        for i, c in enumerate(calls["tool_calls"], 1):
            first = c["input"].splitlines()[0] if c["input"] else ""
            first = first.replace(m["cwd"], "<run dir>").replace(m["cwd"].replace("/", "\\"), "<run dir>")
            status = " **(refused automatically)**" if c["is_error"] and "denied" in (c["result_head"] or "") else (" (error)" if c["is_error"] else "")
            L.append(f"{i}. `{c['tool']}`{status}: `{first[:140]}`")
        L.append("")
        L.append(f"Files it left in its run dir (copied to `ai-output/`): {', '.join(m['run_dir_files_after'] or [])}.\n")
        L.append("**`steps.md`, as written by the run (verbatim):**\n")
        L.append(block((EP / "ai-output" / "steps.md").read_text(encoding="utf-8")))
        L.append("")
        cmpj = json.loads((EP / "ai-output" / "compare.json").read_text(encoding="utf-8"))
        L.append(f"**Compared with the answer key by code** (`tools/compare_l3.py`, MEASURED): **{cmpj['passed']} of {cmpj['total']} checks match.**\n")
        L.append("| Check | Answer key | AI | Match |")
        L.append("|---|---|---|---|")
        for c in cmpj["checks"]:
            if c["check"].startswith("summary.csv") and c["match"]:
                continue
            L.append(f"| {c['check']} | {c['answer_key']} | {c['ai']} | {'yes' if c['match'] else 'NO'} |")
        n_csv = sum(1 for c in cmpj["checks"] if c["check"].startswith("summary.csv"))
        n_csv_ok = sum(1 for c in cmpj["checks"] if c["check"].startswith("summary.csv") and c["match"])
        L.append(f"| summary.csv, all {n_csv} cells (12 + 4 row totals + 3 column totals + grand total) | key | csv | {n_csv_ok}/{n_csv} |")
        L.append("")
        L.append(f"- Its Summary formulas, e.g. B2: `{cmpj['summary_formulas'].get('B2')}`. Its month cells are real dates (`{cmpj.get('month_cell_F2_raw')}`, format `{cmpj.get('month_cell_F2_number_format')}`), not text; its Summary header row holds the same dates shown as `mmm yyyy`, and `summary.csv` labels them Jan 2026, Feb 2026, Mar 2026.")
        L.append(f"- It lists regions A to Z (East, North, South, West), the way a PivotTable does. The answer key lists North, South, East, West. The compare matches by name.")
        xl = json.loads((EP / "data" / "excel_check.json").read_text(encoding="utf-8"))
        xc, xa = xl["C_ai_workbook"], xl["A_level1_fresh_copy"]
        L.append(f"- None of its {cmpj['formula_cells']} formula cells has a stored result (openpyxl writes formulas only), so the compare above evaluates its formulas with our own evaluator. **Then we opened it in Excel** {xl['excel_version']} (`tools/excel_check.py` -> `data/excel_check.json`, on a copy): Summary E6 = {xc['Summary_E6']:,.2f}, B2 (East, January) = {xc['Summary_B2']:,.2f}, and the Check sheet shows {', '.join(str(r[1]) for r in xc['Check_shown_as'][1:])} (B2 to B5; General format, so 0 rather than 0.00). Same numbers as the key.")
        g, d = xc["after_adding_one_order_below_row_61"], xc["after_deleting_data_row_30"]
        L.append(f"- What its fixed ranges mean, tested in Excel: with one more order (50.00) added in Data row 62, its Summary total stays {g['Summary_E6']:,.2f} and its Check still says {g['Check_B5_status']}. With Data row 30 deleted, its ranges shrink to row 60, the total drops to {d['Summary_E6']:,.2f}, and its Check still says {d['Check_B5_status']} (difference {d['Check_B4_difference']}). Its Check compares the grand total with a live `SUM(Data!E2:E61)` of the same rows, not with a typed control total, so it cannot see rows that are added below the range or deleted. The prompt did not ask for either, so this is how its workbook works, not a broken result.")
        L.append("- Two of its commands were refused: writing a script to a folder outside its run dir, and looking for LibreOffice to recalculate the workbook. It then wrote the script inside its run dir and checked the formulas by reading them back in Python.")
        L.append(f"- It changed its own approach mid-run: the first build used a text \"Month key\" helper row; it then switched the Month column and headers to real dates. Its stated reason (in its final reply) is that Excel can read text like \"2026-01\" as a date inside a SUMIFS condition, \"which could make the formulas miss rows\". We tested the Level 1 text-month method in Excel: text months from `TEXT()` matched against apostrophe headers give all 12 cells exactly ({xa['step6_B2_D5_values'][0]} for North, and so on), so in this Excel the text method misses no rows. The episode does not repeat its claim.")
        L.append("- It found one row repeated exactly (2026-01-19, East, Desk chair, 3, 447.00), kept both copies and asked whether to drop one. `make_data.py` confirms the repeat by code (`manual-key.md`, Step 2). It was not planted: the seeded draw produced it, and nobody had noticed it before this run.\n")

chk = json.loads((RUNS / "check-numbers.json").read_text(encoding="utf-8"))
L.append("---\n\n## Number checks on the replies (MEASURED, `tools/check_numbers.py`)\n")
for name, r in chk["replies"].items():
    L.append(f"- `{name}`: {r['money_figures']} money figures, {'every one is in the answer key' if not r['not_in_key'] else 'not in the key: ' + ', '.join(r['not_in_key'])}. Percentages quoted: {', '.join(p + '%' for p in r['percentages']) or 'none'}.")
rc = chk["recomputed"]
L.append(f"- L2 Step 5 says West \"more than doubled\": March {'is' if rc['West more than doubled (Mar >= 2 x Jan)'] else 'is not'} at least twice January; the key's Jan-to-Mar change is +{rc['West Jan to Mar %']}%.")
L.append(f"- L2 Step 5 says West's March figure \"overtook East's 1,430.00\". West above East: January {rc['West above East in Jan']}, February {rc['West above East in Feb']}, March {rc['West above East in Mar']}. So West passed East in February, not March. The numbers it quotes are right; the word \"overtook\" puts the change one month late.")
L.append(f"- L2 Step 5 says the March dip came from North and South: total Feb to Mar {rc['Total Feb to Mar change']:+,.2f}; North {rc['North Feb to Mar change']:+,.2f}; South {rc['South Feb to Mar change']:+,.2f}. East and West rose.")
L.append(f"- Level 3 takeaway: North \"about 37% of the total\". Recomputed: {rc['North share of Q1 %']}%. February the strongest month: {rc['February is the biggest month']}.")
L.append(f"- The Level 1 solved workbook (`data/sales_q1_solved.xlsx`), evaluated the same way: {'all 12 SUMIFS cells, E6 and the Check cell match the key' if all(x['match'] for x in chk['solved_workbook']) else 'DIFFERENCES, see check-numbers.json'}.")
text = "\n".join(L) + "\n"
# Publishing (NOTES.md open item, 11-06): the Windows user name sits in the recorded run-dir paths. It is the ONE
# change from the recorded text, and the file says so at the top. The raw ai-runs/ files keep the original.
user = Path.home().name
text, n_paths = re.subn(r"(?i)([A-Z]:)[\\/]+Users[\\/]+" + re.escape(user) + r"(?=[\\/\"'`\s]|$)", r"\1/Users/<user>", text)
assert user.lower() not in text.lower(), f"the user name is still in ai-run.md outside a C:/Users path: fix the scrub"
if n_paths:
    note = f"**One redaction:** the Windows user folder in {n_paths} file paths reads `C:/Users/<user>`. Everything else is verbatim.\n"
    text = text.replace("\n\n", "\n\n" + note + "\n", 1)  # right under the title
(EP / "ai-run.md").write_text(text, encoding="utf-8")
print("wrote ai-run.md", len(text), "chars;", n_paths, "user paths redacted")
