# t01 AI runs, verbatim

**One redaction:** the Windows user folder in 7 file paths reads `C:/Users/<user>`. Everything else is verbatim.

Every prompt and reply below is copied by `tools/write_ai_run.py` from the files `tools/run_ai.py` saved during the run. Nothing is retyped, tidied or fixed. Each run happened once; no run was repeated, discarded or picked from several.

**Model:** `claude-opus-5-5`, pinned with `--model`, and confirmed in each transcript (`models_in_transcript`). **Recorded:** 2026-11-06 (US Eastern).

**How each run was made** (`tools/run_ai.py`):
- Forge preflight first (`py -3 -I os/forge/bench/preflight.py --json`); every run started on verdict GO.
- Run lock: `mkdir %LOCALAPPDATA%/jarvis/ajs-ai-run.lock`, removed afterwards (also on failure).
- A fresh, empty temp dir outside the repo (`%TEMP%/ajs-t01-<step>-*`). Level 2 dirs held nothing; the Level 3 dir held only `sales_q1.csv`.
- `claude -p --model claude-opus-5-5 --safe-mode --setting-sources local --no-session-persistence --output-format stream-json --verbose`, prompt on stdin. `--safe-mode` turns off CLAUDE.md files, hooks, plugins, MCP servers and skills, and `--setting-sources local` skips user and project settings, so no repo or user instructions reach the model. The parent Claude session's environment variables were removed from the child.
- Level 2 runs: `--tools ""` (no tools at all: a plain chat, like pasting into a chat AI).
- Level 3 run: `--tools Read,Write,Edit,Bash --allowedTools "Read,Write,Edit,Bash(python:*),Bash(py:*)" --permission-mode dontAsk --permission-prompts none`. Pre-approved: the Read, Write and Edit tools, and shell (Bash) commands that start with `python` or `py`. Shell commands that only read also ran without being refused: calls 1 and 2 below ran `ls`, `head`, `wc`, `cat`, `sort` and `uniq` (call 1 also ran `py -3`). The transcript shows that they ran; we have not checked which Claude Code rule let them through. Two calls were refused automatically: call 3 (`mkdir` and writing a script into a folder outside its run dir) and call 6 (a search for LibreOffice with `where` and `ls`, then `py -3`). So "limited to Read, Write, Edit and Python" would be wrong: read-only shell commands were allowed too.
- Effort level: the CLI default (not set; user settings not loaded). Default Claude Code system prompt (no custom system prompt).
- Cost figures are what the CLI reported (`total_cost_usd`), for scale only.

## Runs at a glance

| Run | Helps with | Started | Duration (wall) | Turns | Exit | Reported cost |
|---|---|---|---|---|---|---|
| L2 Step 1 (`l2-1`) | L1 Steps 1-2 | 2026-11-06T18:46:47-05:00 | 16.2 s | 1 | 0 / success | $0.0300 |
| L2 Step 3 (`l2-3`) | L1 Steps 4-6 | 2026-11-06T18:47:21-05:00 | 12.2 s | 1 | 0 / success | $0.0236 |
| L2 Step 4 (`l2-4`) | L1 Step 8 | 2026-11-06T18:47:36-05:00 | 5.5 s | 1 | 0 / success | $0.0099 |
| L2 Step 5 (`l2-5`) | L1 Steps 7 and 9 | 2026-11-06T18:47:44-05:00 | 12.1 s | 1 | 0 / success | $0.0285 |
| Level 3 (`l3`) | all 9 | 2026-11-06T18:48:27-05:00 | 118.2 s | 13 | 0 / success | $0.3254 |

L2 Step 2 (the control total) is done by hand, with no AI, by design (`FORMAT.md`: at least one Level 2 step uses no AI).

---

## L2 Step 1: Ask what to add up, what to group by, and what to check first (-> L1 Steps 1-2)

- Started 2026-11-06T18:46:47-05:00, ended 2026-11-06T18:47:03-05:00, 16.2 s wall clock (11011 ms reported by the CLI), 1 turn(s).
- Model in transcript: claude-opus-5-5. Tools available: none.
- Run dir: `C:/Users/<user>/AppData/Local/Temp/ajs-t01-l2-1-i_zdoo1_`, files at start: none.
- Transcript: `ai-runs/l2-1.transcript.stream.jsonl`.
- Prompt changes from PLAN.md: PLAN.md wording unchanged. `[PASTE: ...]` filled with the header and the first 10 data rows of `data/sales_q1.csv`, tab-separated.

**Prompt (verbatim, as sent):**

````text
I have a sheet of sales orders. My manager wants net revenue by region by month for the first quarter. Here are the header row and the first 10 rows:
Date	Region	Product	Units	Revenue
2026-01-02	North	Pens	34	425.00
2026-01-02	North	Toner	7	623.00
2026-01-02	East	Pens	21	262.50
2026-01-05	South	Pens	28	350.00
2026-01-06	North	Labels	4	96.00
2026-01-07	North	Labels	3	72.00
2026-01-08	North	Toner	8	712.00
2026-01-09	South	Desk chair	3	447.00
2026-01-13	South	Toner	9	801.00
2026-01-15	West	Labels	14	336.00
Before I build anything: which column should I add up, which columns do I group by, and what should I check in the data first? Give me a short checklist. Don't build the summary for me.
````

**Reply (verbatim):**

````text
**Sum:** `Revenue`, but with a caveat. In every sample row, Revenue is exactly Units × a fixed list price (Pens 12.50, Toner 89.00, Labels 24.00, Desk chair 149.00). That suggests it's **gross** revenue, not net. Before you sum it as "net," confirm with your manager what "net" should exclude (returns, discounts, refunds, tax?) and where those amounts live.

**Group by:** `Region` and a **month** derived from `Date` (e.g., a helper column with `=TEXT(A2,"yyyy-mm")`). Don't group on the raw date.

**Checklist before building:**

1. **Define "net."** Ask what should be deducted. Then check whether returns or credits appear as negative Units/Revenue rows, or whether discounts are in another sheet or column you haven't shown.
2. **Dates are real dates.** Make sure they're not text. Check that they're all in one format, with none blank, and filter to Jan 1 – Mar 31, 2026 only.
3. **Region values are clean.** Look for spelling and case variants, trailing spaces ("North " vs "North"), and blanks. A quick unique list or filter dropdown will show them.
4. **Revenue is numeric.** Look for numbers stored as text, currency symbols, blanks, and mixed currencies.
5. **Duplicates.** Check for identical rows that may be double entries. There's no order ID, so ask whether one exists.
6. **Spot-check price consistency.** Revenue ÷ Units should match the list price. Rows that don't may be discounts (relevant to "net") or errors.
7. **Totals tie out.** After summarizing, the grand total should equal the sum of the filtered Q1 rows. If there's a finance figure, compare against it too.
````

---

## L2 Step 3: Ask for the one SUMIFS, explained, with the $ signs (-> L1 Steps 4-6)

- Started 2026-11-06T18:47:21-05:00, ended 2026-11-06T18:47:34-05:00, 12.2 s wall clock (10117 ms reported by the CLI), 1 turn(s).
- Model in transcript: claude-opus-5-5. Tools available: none.
- Run dir: `C:/Users/<user>/AppData/Local/Temp/ajs-t01-l2-3-c4uspwyx`, files at start: none.
- Transcript: `ai-runs/l2-3.transcript.stream.jsonl`.
- Prompt changes from PLAN.md: PLAN.md wording, with the column letters changed to match this practice file: Region **B** (PLAN: C), Revenue **E** (PLAN: H), Month **F** (PLAN: I). Reason in `NOTES.md` (the renderer draws column letters from A, so the file has 5 columns).

**Prompt (verbatim, as sent):**

````text
I'm in Excel. On a sheet called Data, Region is in column B, Revenue is in column E, and I added a Month column in F with text like 2026-01. On a sheet called Summary, region names are in A2:A5 and months are in B1:D1, typed the same way. Write the one formula for Summary!B2 that adds up Revenue for that row's region and that column's month. Explain each part in plain words, and where the $ signs go so I can fill it right and down.
````

**Reply (verbatim):**

````text
Put this in **Summary!B2**:

```excel
=SUMIFS(Data!$E:$E, Data!$B:$B, $A2, Data!$F:$F, B$1)
```

Then fill it right to D2 and down to row 5.

## What each part does

| Part | Plain meaning |
|---|---|
| `SUMIFS(` | Add up numbers, but only the rows that pass every test listed after. |
| `Data!$E:$E` | The numbers to add: the Revenue column on the Data sheet. |
| `Data!$B:$B, $A2` | Test 1: the Region in column B must match the region name at the start of this row on Summary. |
| `Data!$F:$F, B$1` | Test 2: the Month in column F must match the month at the top of this column on Summary. |

A row on Data is counted only if it passes **both** tests.

## Where the $ signs go and why

A `$` "pins" the part right after it, so it doesn't shift when you fill.

- **`Data!$E:$E`, `$B:$B`, `$F:$F`**: these are fully pinned. The data columns must never move, whichever way you fill.
- **`$A2`**: the `$` is before the **A**. The column stays on A, where the region names are, when you fill right. The row number has no `$`, so it changes to 3, 4, 5 as you fill down. Each row picks up its own region.
- **`B$1`**: the `$` is before the **1**. The row stays on 1, where the months are, when you fill down. The column letter has no `$`, so it changes to C and D as you fill right. Each column picks up its own month.

A quick way to remember it: the region labels run **down column A**, so you lock the column. The month labels run **across row 1**, so you lock the row.

## If you get zeros

- **Months converted to dates:** Excel sometimes turns `2026-01` into a real date when you type it. If one sheet holds text and the other holds dates, they won't match. Check by selecting a cell. If the formula bar shows something like `1/1/2026`, it's a date. Retype it as `'2026-01` (with a leading apostrophe) so it stays text, and do the same on both sheets.
- **Extra spaces:** a region typed as `"West "` with a trailing space won't match `"West"`.
````

---

## L2 Step 4: Ask for the exact PivotTable clicks (-> L1 Step 8)

- Started 2026-11-06T18:47:36-05:00, ended 2026-11-06T18:47:41-05:00, 5.5 s wall clock (3448 ms reported by the CLI), 1 turn(s).
- Model in transcript: claude-opus-5-5. Tools available: none.
- Run dir: `C:/Users/<user>/AppData/Local/Temp/ajs-t01-l2-4-1xmslojk`, files at start: none.
- Transcript: `ai-runs/l2-4.transcript.stream.jsonl`.
- Prompt changes from PLAN.md: PLAN.md wording unchanged.

**Prompt (verbatim, as sent):**

````text
In Excel, give me the exact clicks to make a PivotTable from my Data sheet with Region as rows, Month as columns, and the sum of Revenue as values. Numbered clicks only, no extra explanation.
````

**Reply (verbatim):**

````text
1. Click the **Data** sheet tab.
2. Click any cell inside your data.
3. Click **Insert** on the ribbon.
4. Click **PivotTable**.
5. Click **OK**.
6. In the PivotTable Fields pane, drag **Region** to the **Rows** box.
7. Drag **Month** to the **Columns** box.
8. Drag **Revenue** to the **Values** box.
9. If it shows "Count of Revenue," click **Count of Revenue** in the Values box.
10. Click **Value Field Settings**.
11. Click **Sum**.
12. Click **OK**.
````

---

## L2 Step 5: Ask it to check your totals and suggest takeaways (-> L1 Steps 7 and 9)

- Started 2026-11-06T18:47:44-05:00, ended 2026-11-06T18:47:56-05:00, 12.1 s wall clock (9915 ms reported by the CLI), 1 turn(s).
- Model in transcript: claude-opus-5-5. Tools available: none.
- Run dir: `C:/Users/<user>/AppData/Local/Temp/ajs-t01-l2-5-ev2iicne`, files at start: none.
- Transcript: `ai-runs/l2-5.transcript.stream.jsonl`.
- Prompt changes from PLAN.md: PLAN.md wording unchanged. `[PASTE: ...]` filled with Summary!A1:E6 from the answer key (`manual-key.md`), tab-separated.

**Prompt (verbatim, as sent):**

````text
Here is my finished summary of net revenue by region and month, with totals:
Region	2026-01	2026-02	2026-03	Total
North	2,524.00	4,051.00	2,649.50	9,224.50
South	2,112.00	3,011.00	2,035.00	7,158.00
East	1,156.50	1,346.50	1,430.00	3,933.00
West	1,128.00	1,470.00	2,312.50	4,910.50
Total	6,920.50	9,878.50	8,427.00	25,226.00
First, check my row totals, column totals and grand total, and tell me if any are off. Then suggest two one-sentence takeaways a sales manager would care about. Each takeaway must quote the exact numbers from the table it rests on.
````

**Reply (verbatim):**

````text
# Total check: all correct

**Row totals** (Jan + Feb + Mar)
- North: 2,524.00 + 4,051.00 + 2,649.50 = **9,224.50** ✓
- South: 2,112.00 + 3,011.00 + 2,035.00 = **7,158.00** ✓
- East: 1,156.50 + 1,346.50 + 1,430.00 = **3,933.00** ✓
- West: 1,128.00 + 1,470.00 + 2,312.50 = **4,910.50** ✓

**Column totals** (North + South + East + West)
- 2026-01: 2,524.00 + 2,112.00 + 1,156.50 + 1,128.00 = **6,920.50** ✓
- 2026-02: 4,051.00 + 3,011.00 + 1,346.50 + 1,470.00 = **9,878.50** ✓
- 2026-03: 2,649.50 + 2,035.00 + 1,430.00 + 2,312.50 = **8,427.00** ✓

**Grand total**
- From the column totals: 6,920.50 + 9,878.50 + 8,427.00 = **25,226.00** ✓
- From the row totals: 9,224.50 + 7,158.00 + 3,933.00 + 4,910.50 = **25,226.00** ✓

None of the totals are off.

# Two takeaways for a sales manager

1. **The March dip came from the two biggest regions.** Total revenue fell from 9,878.50 in February to 8,427.00 in March because North dropped from 4,051.00 to 2,649.50 and South dropped from 3,011.00 to 2,035.00.

2. **West is the growth story.** West more than doubled over the quarter, rising from 1,128.00 in January to 2,312.50 in March, and its March figure overtook East's 1,430.00.
````

---

## Level 3: One handoff to an AI that opens files and runs code (-> all 9)

- Started 2026-11-06T18:48:27-05:00, ended 2026-11-06T18:50:25-05:00, 118.2 s wall clock (115184 ms reported by the CLI), 13 turn(s).
- Model in transcript: claude-opus-5-5. Tools available: ['Bash', 'Edit', 'Read', 'Write'].
- Run dir: `C:/Users/<user>/AppData/Local/Temp/ajs-t01-l3-ezrhu919`, files at start: ['sales_q1.csv'].
- Transcript: `ai-output/l3.transcript.stream.jsonl`.
- Prompt changes from PLAN.md: PLAN.md wording with three changes: (1) "Attached is" became "In this folder is", because the run reads the file from its working folder; (2) the column list is this file's (Date, Region, Product, Units, Revenue; PLAN listed Order ID, Rep and Unit Price too); (3) one environment line was added at the end, "On this computer, run Python as `py -3` (it has openpyxl).", because on this box plain `python` is a different install without openpyxl. That line is production plumbing, not part of the lesson; on screen it is trimmed with "[...]".

**Prompt (verbatim, as sent):**

````text
In this folder is sales_q1.csv: one row per order for a made-up company, with Date, Region, Product, Units and Revenue. Refunds are rows with negative Revenue, and they count: I want net revenue.
Build a summary of net revenue by Region (rows) and month (columns) for January to March 2026, with row totals, column totals and a grand total.
Save summary.xlsx with three sheets: Data (the rows as given, plus a Month column), Summary (SUMIFS formulas that point at Data), and Check (the grand total next to the sum of the Revenue column, and their difference). Also save the same table with computed values as summary.csv.
Then write steps.md: what you did, as numbered steps in plain words. Include which column you added up, how you got the month, how many rows and regions you found, how you treated the negative rows, your control total, and how you checked the grand total. End with one takeaway sentence that quotes numbers from the summary.
On this computer, run Python as `py -3` (it has openpyxl).
````

**Reply (verbatim):**

````text
I've built the summary: **Q1 2026 net revenue is 25,226.00**, and the grand total matches the sum of the Revenue column with a difference of 0.00.

| Region | Jan | Feb | Mar | Total |
|---|---:|---:|---:|---:|
| East | 1,156.50 | 1,346.50 | 1,430.00 | 3,933.00 |
| North | 2,524.00 | 4,051.00 | 2,649.50 | 9,224.50 |
| South | 2,112.00 | 3,011.00 | 2,035.00 | 7,158.00 |
| West | 1,128.00 | 1,470.00 | 2,312.50 | 4,910.50 |
| **Total** | 6,920.50 | 9,878.50 | 8,427.00 | **25,226.00** |

- **Data:** there are 60 rows across 4 regions, all dated January to March 2026. The 3 refund rows (−686.00 in total) are kept as they are, so they reduce the totals.
- **Checking:** Excel isn't available here, so I couldn't open the workbook and let it calculate. Instead I read the saved file back and applied each SUMIFS rule to the Data rows; every cell matched `summary.csv`. The Check sheet should show 0.00 and "OK" once Excel calculates it.
- **Dates:** I stored Date and Month as real Excel dates rather than text like "2026-01". Excel can read text like that as a date when it's used as a SUMIFS condition, which could make the formulas miss rows. Month is the first day of each month, shown as `yyyy-mm`.

**Decision for you:** one row appears twice with identical values (2026-01-19, East, Desk chair, 3 units, 447.00). Two identical orders on the same day are possible, so I kept both. If it's a duplicate entry, East's January figure and the grand total are 447.00 too high. Should I drop it?

Files are in the working folder:
- summary.xlsx
- summary.csv
- steps.md
- build_summary.py (the script that builds the workbook and CSV; re-run with `py -3 build_summary.py .`)
````

**What it did, from its own transcript** (12 tool calls; full list in `ai-output/tool-calls.json`):

1. `Bash`: `cd "<run dir>" && ls -la && head -5 sales_q1.csv && wc -l sales_q1.csv && py -3 -c "`
2. `Bash`: `cd "<run dir>" && cat sales_q1.csv | sort | uniq -d; cat -A sales_q1.csv | head -3`
3. `Bash` **(refused automatically)**: `mkdir -p "C:/Users/<user>/AppData/Local/Temp/ajs-scripts" && cat > "C:/Users/<user>/AppData/Local/Temp/ajs-scripts/build.py" <<'EOF'`
4. `Write`: `<run dir>\build_summary.py`
5. `Bash`: `cd "<run dir>" && py -3 build_summary.py . && cat summary.csv`
6. `Bash` **(refused automatically)**: `cd "<run dir>" && (where soffice 2>/dev/null; ls "/c/Program Files/LibreOffice/program/soffice.exe" 2>/dev/null); py -3 -c "`
7. `Bash`: `cd "<run dir>" && py -3 -c "`
8. `Edit`: `<run dir>\build_summary.py`
9. `Edit`: `<run dir>\build_summary.py`
10. `Edit`: `<run dir>\build_summary.py`
11. `Bash`: `cd "<run dir>" && py -3 build_summary.py . && cat summary.csv && py -3 -c "`
12. `Write`: `<run dir>\steps.md`

Files it left in its run dir (copied to `ai-output/`): build_summary.py, sales_q1.csv, steps.md, summary.csv, summary.xlsx.

**`steps.md`, as written by the run (verbatim):**

````text
# How the Q1 2026 net revenue summary was built

1. I opened `sales_q1.csv`. It has 60 order rows (plus a header) and the columns Date, Region, Product, Units and Revenue.
2. I checked what the file contains. Every date falls between January and March 2026: 20 rows in January, 19 in February and 21 in March. There are 4 regions (East, North, South, West) with no spelling variants or extra spaces. No values are missing.
3. I worked out the month from the Date column by keeping the year and month and dropping the day (for example, 2026-01-27 becomes January 2026). In the workbook this is a new Month column on the Data sheet. It holds the first day of each month, displayed as `yyyy-mm`.
4. The column I added up was **Revenue**. Units were not used in any total.
5. Negative rows: 3 rows have negative Revenue. They are refunds (East Toner −178.00 in January, North Desk chair −298.00 in February, South Copy paper −210.00 in March), adding up to −686.00. I kept them as they are, so they reduce the totals and the result is **net** revenue. Gross sales (positive rows only) were 25,912.00, and 25,912.00 − 686.00 = 25,226.00.
6. My control total, the plain sum of every value in the Revenue column, is **25,226.00**.
7. I built the Summary sheet with one row per region and one column per month. Each cell is a `SUMIFS` formula that adds Data!Revenue where Data!Region matches the row's region and Data!Month matches the column's month. A Total column adds each row, and a Total row adds each column. The bottom-right cell is the grand total.
8. I built the Check sheet. It shows the grand total from Summary next to `SUM` of the whole Data Revenue column, their difference (rounded to cents) and an OK/MISMATCH flag.
9. I checked the grand total in two ways. First, the script recomputed the whole table on its own in exact decimal arithmetic, and its grand total (25,226.00) equals the control total. Second, I read the saved workbook back and applied each SUMIFS rule to the Data sheet rows. Every cell matched `summary.csv`, so the difference is 0.00.
10. I saved the same table, as computed values, to `summary.csv`.
11. Note: one row appears twice with identical values (2026-01-19, East, Desk chair, 3 units, 447.00). The file has one row per order, and two identical orders on the same day are possible, so I kept both. If it is a duplicate entry, East's January figure and the grand total are 447.00 too high.

| Region | Jan 2026 | Feb 2026 | Mar 2026 | Total |
|---|---:|---:|---:|---:|
| East | 1,156.50 | 1,346.50 | 1,430.00 | 3,933.00 |
| North | 2,524.00 | 4,051.00 | 2,649.50 | 9,224.50 |
| South | 2,112.00 | 3,011.00 | 2,035.00 | 7,158.00 |
| West | 1,128.00 | 1,470.00 | 2,312.50 | 4,910.50 |
| **Total** | **6,920.50** | **9,878.50** | **8,427.00** | **25,226.00** |

**Takeaway:** Q1 2026 net revenue was 25,226.00, with February the strongest month at 9,878.50 and North the biggest region at 9,224.50 (about 37% of the total).

````

**Compared with the answer key by code** (`tools/compare_l3.py`, MEASURED): **44 of 44 checks match.**

| Check | Answer key | AI | Match |
|---|---|---|---|
| xlsx has sheets Data, Summary, Check | ['Data', 'Summary', 'Check'] | ['Data', 'Summary', 'Check'] | yes |
| Data sheet data rows | 60 | 60 | yes |
| Data sheet Revenue sum (control total) | 2522600 | 2522600 | yes |
| Data sheet negative rows kept | 3 | 3 | yes |
| Data Month column values | ['2026-01', '2026-02', '2026-03'] | ['2026-01', '2026-02', '2026-03'] | yes |
| Month agrees with Date on every row | 0 | 0 | yes |
| Recompute from its Data sheet (Region x Month) | 4x3 table | 4x3 table | yes |
| Summary B3 (North 2026-01) evaluated | 252400 | 252400 | yes |
| Summary C3 (North 2026-02) evaluated | 405100 | 405100 | yes |
| Summary D3 (North 2026-03) evaluated | 264950 | 264950 | yes |
| Summary B4 (South 2026-01) evaluated | 211200 | 211200 | yes |
| Summary C4 (South 2026-02) evaluated | 301100 | 301100 | yes |
| Summary D4 (South 2026-03) evaluated | 203500 | 203500 | yes |
| Summary B2 (East 2026-01) evaluated | 115650 | 115650 | yes |
| Summary C2 (East 2026-02) evaluated | 134650 | 134650 | yes |
| Summary D2 (East 2026-03) evaluated | 143000 | 143000 | yes |
| Summary B5 (West 2026-01) evaluated | 112800 | 112800 | yes |
| Summary C5 (West 2026-02) evaluated | 147000 | 147000 | yes |
| Summary D5 (West 2026-03) evaluated | 231250 | 231250 | yes |
| Summary grand total E6 evaluated | 2522600 | 2522600 | yes |
| Check sheet has a difference that evaluates to 0 | 0 | ['B4'] | yes |
| steps.md money figures all appear in the answer key | all in key | all in key | yes |
| steps.md states the control total | 2522600 | True | yes |
| steps.md says 60 rows | 60 | True | yes |
| summary.csv, all 20 cells (12 + 4 row totals + 3 column totals + grand total) | key | csv | 20/20 |

- Its Summary formulas, e.g. B2: `=SUMIFS(Data!$E$2:$E$61,Data!$B$2:$B$61,$A2,Data!$F$2:$F$61,B$1)`. Its month cells are real dates (`2026-01-01 00:00:00`, format `yyyy-mm`), not text; its Summary header row holds the same dates shown as `mmm yyyy`, and `summary.csv` labels them Jan 2026, Feb 2026, Mar 2026.
- It lists regions A to Z (East, North, South, West), the way a PivotTable does. The answer key lists North, South, East, West. The compare matches by name.
- None of its 24 formula cells has a stored result (openpyxl writes formulas only), so the compare above evaluates its formulas with our own evaluator. **Then we opened it in Excel** 16.0 build 20527.0 (`tools/excel_check.py` -> `data/excel_check.json`, on a copy): Summary E6 = 25,226.00, B2 (East, January) = 1,156.50, and the Check sheet shows 25226, 25226, 0, OK (B2 to B5; General format, so 0 rather than 0.00). Same numbers as the key.
- What its fixed ranges mean, tested in Excel: with one more order (50.00) added in Data row 62, its Summary total stays 25,226.00 and its Check still says OK. With Data row 30 deleted, its ranges shrink to row 60, the total drops to 24,794.00, and its Check still says OK (difference 0). Its Check compares the grand total with a live `SUM(Data!E2:E61)` of the same rows, not with a typed control total, so it cannot see rows that are added below the range or deleted. The prompt did not ask for either, so this is how its workbook works, not a broken result.
- Two of its commands were refused: writing a script to a folder outside its run dir, and looking for LibreOffice to recalculate the workbook. It then wrote the script inside its run dir and checked the formulas by reading them back in Python.
- It changed its own approach mid-run: the first build used a text "Month key" helper row; it then switched the Month column and headers to real dates. Its stated reason (in its final reply) is that Excel can read text like "2026-01" as a date inside a SUMIFS condition, "which could make the formulas miss rows". We tested the Level 1 text-month method in Excel: text months from `TEXT()` matched against apostrophe headers give all 12 cells exactly ([2524, 4051, 2649.5] for North, and so on), so in this Excel the text method misses no rows. The episode does not repeat its claim.
- It found one row repeated exactly (2026-01-19, East, Desk chair, 3, 447.00), kept both copies and asked whether to drop one. `make_data.py` confirms the repeat by code (`manual-key.md`, Step 2). It was not planted: the seeded draw produced it, and nobody had noticed it before this run.

---

## Number checks on the replies (MEASURED, `tools/check_numbers.py`)

- `l2-5`: 49 money figures, every one is in the answer key. Percentages quoted: none.
- `l3-steps.md`: 36 money figures, every one is in the answer key. Percentages quoted: 37%.
- `l3-final-reply`: 26 money figures, every one is in the answer key. Percentages quoted: none.
- L2 Step 5 says West "more than doubled": March is at least twice January; the key's Jan-to-Mar change is +105.0%.
- L2 Step 5 says West's March figure "overtook East's 1,430.00". West above East: January False, February True, March True. So West passed East in February, not March. The numbers it quotes are right; the word "overtook" puts the change one month late.
- L2 Step 5 says the March dip came from North and South: total Feb to Mar -1,451.50; North -1,401.50; South -976.00. East and West rose.
- Level 3 takeaway: North "about 37% of the total". Recomputed: 36.6%. February the strongest month: True.
- The Level 1 solved workbook (`data/sales_q1_solved.xlsx`), evaluated the same way: all 12 SUMIFS cells, E6 and the Check cell match the key.
