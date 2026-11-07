# t01 notes: renderer gaps, deviations from PLAN, open questions

**Written:** 2026-11-06, by the workflow step that produced t01. **Status:** script, scenes, AI runs and answer key done; no TTS, no render.

## Where things stand

- **Dry runs, all three pass** (after a forge preflight that said GO each time): `node render/make.mjs t01 --dry-run` gives 16 sections, 13 TTS calls (cap 14), **734.0 s planned (12:14)**. `--clip 1 --dry-run` gives 42.0 s and `--clip 2 --dry-run` gives 39.0 s, each with 1 TTS call. The props and plans are in `renders/t01/`, `renders/t01-clip1/` and `renders/t01-clip2/`, which are gitignored.
- **Schema:** `scenes.json` is valid against `contracts/scene.schema.json` under Python `jsonschema` (Draft 2020-12) and under make.mjs's own validator. `tools/lint_scenes.py` also checks the FORMAT.md rules the schema can't express (at most 2 flow elements at once, title-card hold times, checklist sizes, chat lengths, source-card length, clip grid sizes, the 3-second hook) and finds 0 problems.
- **Real AI runs: 5.** These are L2 Steps 1, 3, 4 and 5, plus one Level 3 delegation. All ran on `claude-opus-5-5` and are recorded verbatim in `ai-run.md`. Each ran exactly once: none was repeated, none was dropped, none was picked from several tries.
- **Level 3 against the answer key, by code:** 44 of 44 checks match (`ai-output/compare.json`). The AI's formulas were evaluated by our own evaluator in `tools/compare_l3.py`, not by Excel. See open question 1.
- **Rebuild order**, if anything changes: run `data/make_data.py`, then `tools/check_numbers.py`, `tools/write_ai_run.py`, `tools/build_scenes.py` (which writes `scenes.json` and `script.md`) and `tools/lint_scenes.py`. After that, preflight, then the three dry runs. Don't edit `scenes.json` or `script.md` by hand: both are generated from `tools/build_scenes.py` and `tools/script_text.py`.

## Deviations from PLAN.md (and why)

1. **The practice file has 5 columns (A Date, B Region, C Product, D Units, E Revenue), not PLAN's 8.** The renderer always labels spreadsheet columns from A, and FORMAT allows 6 columns on screen. With PLAN's layout, Revenue would sit in H, but the drawn grid would put it under F, so the addresses in the VO and the prompts would not match the screen. That breaks a FORMAT rule. Order ID, Rep and Unit Price were dropped. The viewer adds F Month in Step 4. Every formula and prompt uses B, E and F. The renderer gap behind this is gap 1 below.
2. **Because there is no Order ID, one row repeats exactly:** 2026-01-19, East, Desk chair, 3 units, 447.00, at grid rows 12 and 13. Nobody planted it. The seeded random draw produced it, and nobody noticed until the Level 3 run flagged it. `make_data.py` then confirmed it by code, and the CSV did not change (sha256 `1f4b8ca1...`). We kept the file as it was: all five AI runs had already been recorded on it, and real exports without an order ID do this. L1 Step 2 now teaches it as a fourth check ("keep both, note it, ask"). It is not the hook, and every total includes both rows. **For Kenneth to decide (Q2).**
3. **Step 3 reads the control total from the status bar** (select E2:E61) instead of entering `=SUM(H:H)` in a cell. The drawn grid can't show a cell to the right of the data at its real address. The formula version is still in `script.md`. One honest catch: if you select the whole column, the status bar's Count reads 61, because it counts the header too. `script.md` says this.
4. **Typed month headers get a leading apostrophe** (`'2026-01`). Without it, Excel turns "2026-01" into a date. The L2 Step 3 reply gave the same tip without being asked.
5. **Prompts.** The L2 Step 3 prompt uses this file's column letters. The Level 3 prompt says "In this folder" instead of "Attached", lists this file's columns, and has one extra environment line: "On this computer, run Python as `py -3` (it has openpyxl)". That line is there because plain `python` on this machine is a separate 3.11 install with no openpyxl. It is production plumbing, and on screen it is trimmed with "[...]". Every final prompt is in `ai-run.md`.
6. **The clip 2 title uses "we"** ("What the AI did when we asked for revenue by region"), not PLAN's "I". The narrator is a disclosed AI voice, and "I" would suggest a human host (FORMAT 7.6).
7. **The PLAN's map had 9 rows; this one has 10.** Step 2 gets two rows: the counts and refunds, then the repeated row.

## Renderer gaps (needed, not available; nothing was worked around silently)

1. **Column letters always start at A, and there is no column window or offset.** A realistic export with more than 6 columns can't be shown at its true addresses. Proposal: `first_col` (e.g. "C") or an explicit `col_letters` array on `spreadsheet`.
2. **Row numbers always start at 2.** A filtered view (West + March keeps Excel's own row numbers) or a window around rows 40-50 can't be drawn at real addresses. The L2 Step 3 spot check is therefore a `motion_text` line, and the repeated-row view shows rows 2-13. Proposal: `first_row`, or a `row_numbers` array.
3. **No status bar on the spreadsheet scene.** Sum and Count are shown as `motion_text`. Proposal: an optional `status` string drawn under the grid.
4. **The formula bar doesn't wrap.** At phone size it fits about 45 characters, and the 53-character SUMIFS would lose its `B$1)`, which is the part being taught. So clip 1 shows the formula as `small` motion_text, which wraps at the spaces, and selects no cell.
5. **A checklist item is invisible until its `at`.** It can't show as "todo" first and flip to "pass" later; it appears and passes together. So Level 1 lists show only finished steps, never the next one. Proposal: an optional `pass_at` per item.
6. **The chat panel shows Markdown raw** (`**`, backticks, `#` headings, `|` tables). The verbatim rule keeps those characters on screen. Proposal: render basic Markdown in `chat.response`.
7. **The chat prompt panel drops newlines** (no `pre-wrap`), so pasted tab-separated rows run together on one line. Proposal: `white-space: pre-wrap` on the prompt bubble, as the reply already has.
8. **No PivotTable field list or dialog** (known from PLAN). The clicks appear as `motion_text`, and the pivot is drawn as a simplified grid with its header in row 1. Real Excel puts "Row Labels" at A4, so the VO never gives a pivot cell address.
9. **No filter dropdown and no sort indicator.** The Region filter list is a `motion_text` line.
10. **No chart kind** (known, FORMAT section 9). t01 ends on the table, not on a chart.

## Open questions for Kenneth

1. **Open both workbooks in Excel before any screen state is final.** PLAN's production note asks for this, and it was not done. An Excel process was already running on this machine, possibly Kenneth's, and free RAM was near the forge floor (1.6 to 1.9 GB against a 1.5 GB floor). Automating Excel over COM could have attached to his session, so it was left alone. What to confirm:
   - In `data/sales_q1_solved.xlsx`, Summary!B9 reads 0.00 and B2 reads 2,524.00. This is the Level 1 recipe: text months from `TEXT()` and apostrophe headers.
   - In `ai-output/summary.xlsx`, the Check sheet shows 0.00 and OK.
   - The Level 3 AI claimed that Excel can read text like "2026-01" as a date inside a SUMIFS condition. That claim is untested, and the episode does not repeat it. If Excel does coerce both sides, the text method still matches. If B9 isn't 0 in Excel, L1 Steps 4-5 need a fix before recording.
2. **Keep the exact repeat row?** The recommendation is to keep it (deviation 2). The alternative is to regenerate the file without it and re-record all five AI runs on the new file.
3. **PLAN section 9, still open:** which AI appears on screen (recorded with Claude; the audience's work vocabulary is Copilot), whose voice, drawn sheets or real screen recordings, and Excel or Google Sheets as the default. The L1 clicks are written for Excel; the Sheets equivalents are not on screen.
4. **The Level 2 "chat AI" is `claude -p` with tools turned off,** running Claude Code's default system prompt, not the claude.ai chat app. Its replies are terse and use Markdown, and a viewer in a chat app will see a different tone. The effort level was the CLI default, and user settings were not loaded.
5. **The L2 Step 5 "overtook" moment.** The reply's numbers are all correct, but it says West's March figure "overtook" East, when West had already passed East in February. The episode spends two sentences on it, as a reading-precision point rather than a hook. Keep it or cut it?
6. **Where the practice files are hosted.** The description draft has a placeholder link. Nothing has been posted or uploaded.
7. **Locale.** `TEXT(A2,"yyyy-mm")` uses English format letters. Non-English Excel may need local ones, and `script.md` says so. Worth a pinned comment when the episode goes up?
