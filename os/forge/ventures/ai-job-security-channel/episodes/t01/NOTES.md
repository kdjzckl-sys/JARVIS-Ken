# t01 notes: renderer gaps, deviations from PLAN, open questions

**Written:** 2026-11-06, by the workflow step that produced t01. **Revised:** 2026-11-06 evening, against the judge's must-fix list (below). **Status:** script, scenes, AI runs, answer key and an Excel check done; no TTS, no render.

## Where things stand

- **Dry runs, all three pass** (forge preflight said GO before each): `node render/make.mjs t01 --dry-run` gives 16 sections, 13 TTS calls (cap 14), **819.0 s planned (13:39)**. `--clip 1 --dry-run` gives 42.0 s and `--clip 2 --dry-run` gives 43.0 s, 1 TTS call each. Props and plans are in `renders/t01/`, `renders/t01-clip1/`, `renders/t01-clip2/` (gitignored).
- **Schema and FORMAT lint:** `scenes.json` is valid under Python `jsonschema` (Draft 2020-12) and make.mjs's validator. `tools/lint_scenes.py` finds 0 problems and 2 warnings: the AI's Check sheet labels ("Grand total (Summary)", "Sum of Data Revenue column") are longer than 12 characters. They are the AI's own text, shown in a 2-column grid that has room for them, so they stay.
- **Real AI runs: 5, unchanged.** No prompt was re-run for these fixes; none needed it. All are in `ai-run.md`, verbatim.
- **New: the recipes were checked in real Excel.** `tools/excel_check.py` -> `data/excel_check.json` (Excel 16.0 build 20527, Windows, en-US separators). See "What the Excel check did and did not test".
- **Build guard:** `tools/build_scenes.py` now refuses to build if Excel disagrees with the answer key, and `at()` refuses a timing phrase that occurs twice in a VO (one did: "By hand" in the recap; fixed).
- **Rebuild order:** `data/make_data.py`, `tools/check_numbers.py`, `tools/excel_check.py` (opens its own Excel; see below), `tools/write_ai_run.py`, `tools/build_scenes.py` (writes `scenes.json`, `script.md` and `description.txt`), `tools/lint_scenes.py`; then preflight and the three dry runs. Don't hand-edit `scenes.json`, `script.md` or `description.txt`.

## The must-fix list, item by item

1. **Clip 2 hook and first sentence.** Hook is now "Read an AI's revenue table" (5 words, 0-3 s). The first sentence is "Here's how to read an AI's spreadsheet work, step by step." (11 words, done by about 4.2 s at 2.6 words/s); the next sentence names the task (net revenue by region by month). Clip title: "How to read an AI's revenue table, step by step". `script.md`'s standalone check is now computed per clip from the hook and the first sentence, not a fixed sentence.
2. **Clip 2's 15-vs-20 numbers.** Clips allow 4 columns, so the table can't add a Total column. Caption: "15 shown. All 20 match a hand-built table." VO: "All twenty of its numbers, totals included, match a table built by hand from the same file." No "yours" in the clip. (The main episode still says "20 of 20 numbers match yours": there the viewer built the table in Level 1.)
3. **TRENDS URL.** The explore URL of the same request (geo US, YouTube search, today 5-y, the four terms together) is in the Sources table and the description: https://trends.google.com/trends/explore?date=today%205-y&geo=US&gprop=youtube&q=pivot%20table,copilot%20excel,excel%20ai,chatgpt%20excel . The Sources row also says Trends samples and "today 5-y" moves, so a re-pull can differ a little. VO now says "Searches for Copilot in Excel", matching the card ('chatgpt excel' fell 49% in the same pull).
4. **Level 3 prompt on screen and in the description.** The excerpt now keeps the build sentence and the whole steps.md list (418 characters) and cuts the folder sentence, the file layout and the environment line. The VO now says "Here's the core of it" when the excerpt appears, and the refunds rule is said aloud, with "The full prompt is in the description". The description holds all five prompts byte-for-byte (`description.txt`), plus one line on what kind of AI app runs Level 3 and the "Attached is sales_q1.csv:" wording for chat apps with file upload. The two links (practice files, AI-run record) are explicit placeholders: they can't be filled until hosting is decided (Q6). **Publishing blocker.**
5. **Level 3 map.** Two new rows of meaning, both tested in Excel: its SUMIFS ranges stop at row 61 (Step 6), so an order added in row 62 is left out and its total stays 25,226.00; its Check compares the grand total with a live `SUM(Data!E2:E61)` of the same rows, not a typed control total (Step 7), so it still says OK after an order is added below or a row is deleted. The Level 1 file's B9 shows 50.00 and -432.00 in the same tests. Named in the l3-b VO, the map table, the checklist and a compare card. `script.md` now says the route differs in **five** places, not three. Framed as how its workbook works (the prompt asked for neither), and the VO's advice is "if this file will grow, ask it for whole columns and a typed control total".
6. **The AI's formula on screen.** l3-b shows the AI's Summary sheet with B2 selected and its real formula `=SUMIFS(Data!$E$2:$E$61,Data!$B$2:$B$61,$A2,Data!$F$2:$F$61,B$1)` in the formula bar. The VO says "Its B2 is East in January, not North" (its regions run A to Z). The sheet is the only element on screen then, so the 66-character formula has the full formula-bar width. Its Check sheet follows, with B3's formula shown. Every value on both sheets is Excel's own display text.
7. **Excel check.** Done by script, not by hand: see the next section. All the numbers the judge listed hold in Excel. Google Sheets was not tested, so the "(or Google Sheets)" claim is gone; the episode and description say Excel for Windows, Sheets not tested.
8. **Level 1 follow-ability.** (a) Step 2 now sorts from the Revenue filter arrow and then says Ctrl+Z to undo the sort. Sorting Date oldest to newest is *not* the same: in Excel, 21 of the 60 rows ended up somewhere else (same-day orders change places), so the script says that. (b) Step 4 now says Data > Filter twice (or Ctrl+Shift+L twice) after adding Month, with a new screen state; in Excel the filter stayed on A1:E61 after Month was added and covered A1:F61 after the off/on. (c) Step 2 now starts "click any cell in the data, then Data > Filter" (Microsoft: "Select any cell within the range", MSFILT, FETCHED).
9. **L2 Step 1 VO.** Now: every sample row is units times a list price, "so it suspects Revenue is gross, and tells you to check how refunds show up". Then the full file sorted by Revenue is on screen with the 3 refunds highlighted: "the column's sum is already net of them". The duplicates grid follows.
10. **Sandbox wording.** `ai-run.md` and `script.md` now say: Read, Write and Edit plus `python`/`py` shell commands were pre-approved; read-only shell commands (`ls`, `head`, `wc`, `cat`, `sort`, `uniq`, in calls 1 and 2) also ran; calls 3 and 6 were refused. We say the transcript shows they ran, not which Claude Code rule allowed them.

**Found while fixing, and fixed too:**

- **"Excel turns 2026-01 into a date" was not true in our Excel.** Typing it (set through `FormulaLocal`, which parses like typing) kept it as text; "Jan 2026" and "1/2026" did become dates. The l1-c VO no longer claims it ("It tells Excel to keep each month as plain text"). The L2 Step 3 reply says Excel "sometimes" does this; the VO now adds "In our test it stayed text, but the apostrophe makes sure." Deviation 4 below is corrected.
- **A fresh sheet shows 2524, not 2,524.00.** SUMIFS results come out in General format. Step 6 and the first Step 7 screen now show Excel's own unformatted display (2524, 2649.5, 0), and Step 7 ends with "select B2 to E9 and press Control, Shift and 1" (Microsoft: Ctrl+Shift+! applies the Number format with two decimals and a thousands separator, MSKEY, FETCHED). After that the screen shows 2,524.00 and 0.00, as Excel did.
- **The AI's claim that text months can make SUMIFS "miss rows"** (its final reply) did not happen in our Excel: the Level 1 text method gives all 12 cells. `ai-run.md` now says so; the episode still doesn't repeat the claim.
- **The description must fit YouTube's 5,000 characters.** With all five prompts it was 6,211. It is now 4,904: no title line (the title field carries it), short map lines, short source lines, and the chapter "Level 1: the practice file" dropped (the cold-open chapter now runs to 1:00). About 100 characters are left for the two real links.

## What the Excel check did and did not test

`tools/excel_check.py` starts its **own** Excel process (`DispatchEx`), checks that the new process id is not one that was already running (one was: PID 45540, left untouched), works only on copies in a fresh `%TEMP%` folder, never saves, and quits and ends only its own process. It was run four times while building it; every run left only PID 45540 behind.

Confirmed in Excel (`data/excel_check.json`):

- Fresh copy of `data/sales_q1.xlsx`, Steps 2-8 done by the script: filter on A1:E61 from a cell inside the data; 4 region names; 60 numeric Revenue cells, 0 text; SUM(E2:E61) 25,226, COUNTA 60 (whole column: 61); TEXT months 2026-01..2026-03; filter still A1:E61 after adding Month, A1:F61 after off/on; West + 2026-03 filter: 6 rows, SUBTOTAL(109) 2,312.50; apostrophe headers stored as text with the ' prefix; SUMIFS filled right and down (D5 reads `$A5` and `D$1`); **B2 = 2524**; E6 = 25,226; **B9 = 0**; after the Number format, B2 shows 2,524.00 and B9 0.00; PivotTable: Sum (not Count) by default, "Sum of Revenue", A3:E9 with Row Labels in A4, rows East, North, South, West, **grand total 25,226**, shown 25,226.00 (the pivot takes the source's number format).
- `data/sales_q1_solved.xlsx`: B2 2,524.00, E6 25,226.00, B9 0.00.
- `ai-output/summary.xlsx`: B2 (East, Jan) 1,156.50, E6 25,226.00, Check shows 25226, 25226, 0, **OK**.
- Sort test: Revenue smallest first puts the 3 refunds on top; sorting Date afterwards leaves 21 rows in a different place than the file.

Not tested, because COM sets cells and calls Excel's methods but presses no keys:

- **Ctrl+Z** after the sort, and **Ctrl+Shift+1** itself (the same format string was applied).
- **The status bar.** Its Sum and Count were computed with SUM, COUNTA and SUBTOTAL over the same cells; the on-screen "Sum 25,226.00" formatting is assumed from the cells' format.
- **Whether typing in F1 widens the filter on its own** in the UI. Through COM it didn't. The instruction (filter off and on) works either way.
- **Ctrl+Shift+L** on Windows: our fetch of Microsoft's shortcut list found it only in the Excel for the web section. Data > Filter is the instruction; Ctrl+Shift+L stays in parentheses.
- A 10-minute pass by hand in Excel before recording would close all four.

## Deviations from PLAN.md (and why)

1. **The practice file has 5 columns (A Date, B Region, C Product, D Units, E Revenue), not PLAN's 8.** The renderer always labels spreadsheet columns from A, and FORMAT allows 6 columns on screen. With PLAN's layout, Revenue would sit in H while the grid drew it under F. Order ID, Rep and Unit Price were dropped; the viewer adds F Month in Step 4. Renderer gap 1.
2. **Because there is no Order ID, one row repeats exactly:** 2026-01-19, East, Desk chair, 3 units, 447.00, at grid rows 12 and 13. Not planted: the seeded draw produced it, and the Level 3 run found it first. Kept (all five AI runs were recorded on this file). **For Kenneth (Q2).**
3. **Step 3 reads the control total from the status bar** (select E2:E61) instead of `=SUM(H:H)` in a cell; the drawn grid can't show a cell to the right of the data at its real address. The formula version is in `script.md`. Whole-column selection makes Count 61 (Excel: COUNTA(E:E) = 61).
4. **Typed month headers get a leading apostrophe** (`'2026-01`). *Corrected:* earlier notes said Excel turns "2026-01" into a date without it. In our Excel it did not (see above). The apostrophe stays as the safe habit: it costs nothing and holds even where an Excel setting would read the text as a date.
5. **Prompts.** L2 Step 3 uses this file's column letters. The Level 3 prompt says "In this folder" instead of "Attached", lists this file's columns, and adds one environment line ("On this computer, run Python as `py -3`..."), trimmed from the screen and flagged in the description as "skip the last line".
6. **The clip 2 title uses neither "I" nor "we"** now ("How to read an AI's revenue table, step by step"). The narrator is a disclosed AI voice (FORMAT 7.6).
7. **The PLAN's map had 9 rows; this one has 10.** Step 2 gets two rows: the counts and refunds, then the repeated row.
8. **The episode is 13:39 planned,** up from 12:14, because of the added steps (undo the sort, re-apply the filter, the number format) and the two Level 3 map points. Still inside 10-14 minutes, but with 21 s of room. If the TTS voice runs slower than 2.6 words/s, trim l3-b first (137 s).

## Renderer gaps (needed, not available; nothing was worked around silently)

1. **Column letters always start at A; no column window or offset.** Proposal: `first_col` or a `col_letters` array on `spreadsheet`.
2. **Row numbers always start at 2.** A filtered view (West + March keeps Excel's own row numbers) or a window around rows 40-61 can't be drawn at real addresses, so the L2 Step 3 spot check is a `motion_text` line, and "row 62" is said only in the script, never shown. Proposal: `first_row` or a `row_numbers` array.
3. **No status bar on the spreadsheet scene.** Sum and Count are `motion_text`. Proposal: an optional `status` string under the grid.
4. **The formula bar doesn't wrap.** About 45 characters fit at phone size. In landscape, a spreadsheet sharing the frame with one other element gets about two thirds of the width, which we estimate (from the layout code, not a render) at about 68 monospace characters; the AI's SUMIFS is 66. So l3-b shows that sheet alone. Proposal: wrap or shrink the formula bar text.
5. **A checklist item is invisible until its `at`.** It can't show as "todo" first and flip to "pass" later. Proposal: an optional `pass_at` per item.
6. **The chat panel shows Markdown raw** (`**`, backticks, `#`, `|`). Proposal: render basic Markdown in `chat.response`.
7. **The chat prompt panel drops newlines** (no `pre-wrap`), so pasted tab-separated rows run together. Proposal: `white-space: pre-wrap` on the prompt bubble.
8. **No PivotTable field list or dialog.** The pivot is drawn as a simplified grid with its header in row 1; Excel puts it at A3 with Row Labels in A4 (confirmed), so the VO never gives a pivot cell address.
9. **No filter dropdown, filter arrows or sort indicator.** The Region list is `motion_text`; "Month gets a filter too" is a caption plus a header highlight.
10. **No sheet tabs.** Data, Summary, Pivot and the AI's Check sheet are told apart only by caption and columns. Proposal: an optional `sheet` name drawn as a tab under the grid.
11. **No chart kind** (FORMAT section 9). t01 ends on the table.

## Open questions for Kenneth

1. **One hand pass in Excel before recording** (about 10 minutes): the four untested items above (Ctrl+Z after the sort, Ctrl+Shift+1, the status bar's display, whether typing in F1 widens the filter). Everything else in the recipe is now checked in Excel by script.
2. **Keep the exact repeat row?** Recommended: keep it (deviation 2). The alternative is to regenerate the file and re-record all five AI runs.
3. **PLAN section 9, still open:** which AI appears on screen (recorded with Claude; the audience's work vocabulary is Copilot), whose voice, drawn sheets or real screen recordings. Excel vs Sheets is settled for t01: Excel for Windows, Sheets untested and not offered.
4. **The Level 2 "chat AI" is `claude -p` with tools off,** on Claude Code's default system prompt, not the claude.ai chat app. Replies are terse and use Markdown.
5. **The L2 Step 5 "overtook" moment** (West passed East in February, not March). Two sentences, as a reading-precision point. Keep or cut?
6. **Where the practice files and the AI-run record are hosted.** `description.txt` has two placeholders, `[PRACTICE FILE LINK: add before publishing]` and `[AI-RUN RECORD LINK: add before publishing]`. Nothing was posted or uploaded. **The episode can't be published until both are real links.** `ai-run.md` is the record to link. Before it goes public, decide about the 6 local paths in it that show the Windows user name (`C:/Users/<name>/AppData/Local/Temp/ajs-t01-*`, the run dirs); we did not scrub them, because the file is generated verbatim from the run logs.
7. **Locale.** `TEXT(A2,"yyyy-mm")` uses English format letters. Pinned comment when the episode goes up?
8. **The Level 3 fixed-range point.** The episode teaches it as "how its workbook works; ask for whole columns and a typed total if the file will grow", from the one recorded run. The other option is a second, disclosed Level 3 run with that request added, to show the fix. Recommendation: don't re-run for t01. One honest run is the format, and the point lands without it.

## 2026-11-06 ~23:20 ET: judge recheck follow-up (JARVIS)
The recheck still said FAIL. Both clips now PASS the 5-second cold-viewer test, and teaching passes; the open items were wording and pre-record checks. Done:
- l1-a VO: "rising fast" became "up by half on the year before" (the series fell over the last two quarters).
- l1-b VO and script: "a repeat sits right under its twin" (false as a general rule) became "a repeat sits among that day's orders. Here it's right under its twin."
- l3-b VO: the Check sheet now says it is what our prompt asked for, and that the AI summed the same fixed rows. The script no longer says "the prompt never asked for either".
- Rebuilt: build_scenes.py gives 13.80 min, clips 41.2 s and 42.3 s, no sentence over 20 words. lint gives jsonschema valid, 0 problems, the same 2 known warnings.
Still open before RECORDING: the 10-minute hand pass in real Excel for the four UI states (status-bar Sum/Count, the filtered West+March sum, Ctrl+Z after the sort, Ctrl+Shift+1).
Still open before PUBLISHING: the two links in description.txt, and scrubbing the Windows user name from the run-dir paths in ai-run.md.
Render: held until the 3D renderer pass lands (Kenneth 11-06: "3d not 2d"), so t01 renders once, not twice.

## 2026-11-07: "like real people talk" voice pass (JARVIS)
Kenneth, after the 3D clips: "the reels should be like real people talk but its ai". He okayed the A/B in renders/voice-test/.
- VO rewritten in spoken English (contractions, check-ins, asides). Every number, formula and click is unchanged, and every at() anchor still occurs once. Rebuilt: 13.93 min; clips 110 and 110 words (lint 75-110); lint has 0 problems and the same 2 known warnings. The pre-rewrite build_scenes.py is in the session scratchpad.
- Voice: speaker `host` (Gemini Zubenelgenubi, "Casual") with the talk director's notes (ai-baby-reels/pipeline/lib/common.mjs TALK_*). The speaker and TALK_VERSION are in make.mjs's cache hash.
- make.mjs: element times are stretched to the real audio length (props `retime` per section). The section length is the read, not the 2.6 w/s plan. No SAPI fallback without `--sapi-ok`; a quota miss caches the rest and stops before rendering. `--voice-only` spends TTS without rendering.
- Render queue: ajs-t01-clip1-talk / clip2-talk (order 50/51) and ajs-t01-draft-talk (60) are queued. They are blocked by the 5 GB disk floor: C: is at 2.8 GB because the pagefile grew to 19.3 GB under today's memory pressure, and only a reboot shrinks it.
- 11-07: username scrub DONE. write_ai_run.py redacts the Windows user folder (7 paths, noted at the top of ai-run.md; raw ai-runs/ keep the original). Still open before PUBLISHING: the two links in description.txt.
