# Ep 1 script: "I let AI write my Excel formulas. Here's the one it got wrong"

**Venture:** ai-job-security-channel. **Class:** B (synthetic data only). **Task:** inventory D2, spreadsheet formula (SUMIFS + variance). **Job family:** Finance / accounting. **Written:** 2026-11-06. **Status:** AI run recorded 2026-11-06 (`ai-run.md`), script locked to **Branch C** (see below). `scenes.json` is generated from the `**VO [id]:**` lines in this file; edit the line here, then regenerate.

## Read this before filming (honesty rules)

1. **Everything deterministic is computed or measured.** The answer key ($3,002.50 over 11 rows) and plain SUMIFS ($2,447.50 over 9 rows) were computed in Python and then re-measured in Excel 16.0 (build 20527) on the same sheet typed in with row 13 `"North "` and A15 stored as text. Raw Excel output: `ai-run-excel.txt`.
2. **Pass 2 is a real run, and the script follows what happened.** Model `claude-sonnet-5-5`, Claude Code CLI 2.1.319 headless, tools disabled, 2026-11-06. The pre-written Branch A (plain SUMIFS returns 2,447.50) did **not** happen. What happened is a third case, **Branch C**: the model cleaned the trailing space with TRIM, missed the text date in row 15, and printed a result (`3,002.50`) that its own formula does not return in Excel (`2,627.50`). Outputs are shown verbatim; nothing was edited.
3. "On this run" language only. One run is one run.
4. Every external number carries a source card: `Source, date, MEASURED / FORECAST`. Tags: FETCHED = primary page read in the research; SEARCH-ONLY = search summary only (say "reported" on screen).
5. **What was and was not performed by a person.** The manual pass (row list, running total) was computed in Python and the Excel numbers were measured by script, not filmed. First-person lines such as "I read down the sheet" narrate that computed pass. Kenneth must either film the hand pass or accept that wording before posting. No hand-work stopwatch times exist, so none are claimed.
6. Narration is AI voice (Gemini TTS via the render adapter). The persistent corner badge says so, and the close says so.
7. Chat panels show the prompt and reply text verbatim. Long replies are split across consecutive panels at line breaks (a reply of about 2,000 characters does not fit one panel); the pieces concatenate exactly to the recorded reply. In prompt 1, the pasted 25-row table is replaced on screen by a bracketed note, and the sheet is shown beside it; the full text is in `ai-run.md`. Prompt 3 differs from the pre-written draft because the draft assumed a result that did not occur.

## The synthetic sheet

Sheet `March`, data in A1:F25, headers in row 1, 24 data rows. Column F is `=D*E`. The 24 rows are listed in `ai-run.md` (prompt 1 table) exactly as pasted. Row 13 region is `"North "` (trailing space). Row 15 date is `2026-03-19` stored as text. Budget for North, March 2026: $3,200 (synthetic).

**Answer key:** North, March 2026 = rows 4, 6, 8, 10, 12, 13, 15, 17, 19, 21, 22 = **$3,002.50, 11 rows.** Variance vs $3,200 = **-$197.50, -6.2%.**
**Plain SUMIFS (measured):** **$2,447.50, 9 rows**, skipping row 13 and row 15. Variance **-$752.50, -23.5%.**
**The AI's formula (measured in Excel):** `=SUMPRODUCT((TRIM(B2:B25)="North")*(A2:A25>=DATE(2026,3,1))*(A2:A25<DATE(2026,4,1))*F2:F25)` returns **$2,627.50, 10 rows**. It includes row 13 (TRIM) and skips row 15 (a text date is "greater than" any number, so `<DATE(2026,4,1)` is FALSE). Gap to the key: **$375.00**. Variance fed to the sheet: **-$572.50, -17.9%**.
**The AI's final fix (measured):** returns **$3,002.50, 11 rows**.

## Section map (voiced sections are capped at 14 by the renderer)

| id | Pass | Content |
|---|---|---|
| cold-open | intro | the receipt: reply said 3,002.50, the cell says 2,627.50 |
| stakes | intro | four source cards |
| sheet | intro | the sheet and the two questions |
| manual-read | manual | the hand tally |
| manual-formula | manual | my own SUMIFS and its gap |
| ai-prompt | ai | prompt 1 and the pasted sheet |
| ai-reply-a / b / c | ai | reply 1, verbatim, three panels (b and c silent) |
| ai-paste | ai | the formula in Excel: 2,627.50 |
| ai-var / ai-var-b | ai | prompt 2 and reply 2 (b silent) |
| both-12 | both | checks 1 and 2 |
| both-3 | both | check 3, count and total |
| both-4 | both | check 4, find the row |
| both-5a / 5b / 5c / 5d | both | prompt 3 and reply 3 (a, b, c silent; d voiced with the result) |
| wrap | outro | scorecard, five checks, research, close |

---

## Cold open

**Visual.** Sheet with the AI formula in the formula bar, cell result in the caption; split compare "Reply said 3,002.50" vs "Excel returned 2,627.50", red `$375.00 gap`; closing title card "Manual. AI. Both."
**VO [cold-open]:** Here is a formula an AI wrote for me, and the number it said the formula returns: three thousand, two dollars fifty. I pasted the formula into Excel. The cell says two thousand, six hundred twenty-seven fifty. Three hundred seventy-five dollars apart, and the reply never flagged it. This is one task, three ways. By hand. With AI. And with both, where the hand work is how you catch the mistake.

## Stakes

**Visual.** Four source cards.
**VO [stakes]:** If you work in accounting or finance, or you are studying toward it, this task is your job. The Bureau of Labor Statistics counts about one and a half million bookkeeping and accounting clerks, and projects that group to shrink six percent over ten years. That is a forecast, not a measurement. For accountants and auditors, the same source projects five percent growth. The squeeze that has been measured is narrow. Stanford finds employment of twenty-two to twenty-five year olds in the most exposed jobs is about nineteen percent below trend. The authors say that is descriptive, not proven cause. Gallup reports about half of workers use AI once a year or never. So most of the argument is about a tool people have not tested themselves. Let's test it on one real task.

## The sheet and the question

**VO [sheet]:** This is a small sales sheet I made up. Twenty-four rows: date, region, product, units, price, revenue. No real company, no real people. One more thing, said up front: I typed two of these rows messy on purpose. I'll show you which two after both passes, so you can watch whether either of us finds them. Two questions. What was the total revenue for the North region in March? And how far is that from a budget of thirty-two hundred dollars? I do it by hand first. The by-hand answer is the answer key. The variance is the line that decides what gets questioned. If the total underneath it is wrong, the conversation that follows is about the wrong problem.

## Pass 1: Manual (amber)

**VO [manual-read]:** Pass one. No formulas yet. I read down the sheet and write down every row that is North and in March. Why start here? Because a formula is a claim, and a claim needs something to be tested against. Row two is February, skip. Row four, twelve widgets at twenty-five, three hundred. Row six, forty cables at four-fifty, one eighty. Row eight, three hundred. Row ten, five hundred. Row twelve, one twelve fifty. Row thirteen, three gadgets, one eighty. Row fifteen, fifteen widgets, three seventy-five. Row seventeen, two twenty-five. Row nineteen, three sixty. Row twenty-one, two hundred. Row twenty-two is March thirty-first, still March, two seventy. Row twenty-three is April first. Stop. Eleven rows. Add them up. Three thousand, two dollars and fifty cents. That is my answer key, and eleven is the count to check against.

**VO [manual-formula]:** Now I write the formula the standard way. SUMIFS adds the cells in one column where other columns pass your tests. The sum range is revenue. Region equals North. Date on or after March first, and date before April first, so the last day of the month can never fall through. Enter. Two thousand, four hundred forty-seven fifty. My own formula does not match my own hand total. Five hundred fifty-five dollars apart. This is what a correct-looking formula does with those two messy rows, and without the hand total nothing on screen would tell me. I would have shipped that number. Now the AI gets the same sheet.

## Pass 2: AI (blue)

Disclosure (persistent corner badge): `AI voice / AI-assisted`; `Model: claude-sonnet-5-5, 2026-11-06. Claude Code, headless. Raw output.`

**VO [ai-prompt]:** Pass two. I opened a fresh chat with Claude Sonnet 5.5 on November sixth, twenty twenty-six, with nothing else in the conversation. Same sheet, same question, in plain English, the way a busy person would ask. One formula, total revenue, North, March 2026, and explain each part. There is no trick in the wording. The sheet is the test.

**On-screen prompt 1** (verbatim except the table, which is shown as the sheet beside it): see `ai-run.md`.

**VO [ai-reply-a]:** The reply, raw. It writes a SUMPRODUCT, not a SUMIFS. It wraps the region in TRIM, and it points straight at row thirteen, the trailing space. That is better than my own first formula did. Then it says the formula returns three thousand and two dollars fifty. In this run the model had no way to open Excel or run anything, so that number is a claim. Here is the rest of the reply, in full.

*(ai-reply-b and ai-reply-c: the rest of reply 1, silent.)*

**VO [ai-paste]:** I paste the formula into a spare cell. Two thousand, six hundred twenty-seven fifty. Not what the reply said. It also said a plain SUMIFS would return twenty-eight twenty-two fifty. On this sheet a plain SUMIFS returns twenty-four forty-seven fifty, which is what my own formula gave. There was one caveat at the bottom: column A must hold real dates, not text. It was conditional. It did not say any date in the data looked off. If I had trusted it, this is where I would stop. I asked, I pasted, I got a number that looked reasonable. It only becomes an answer once something checks it.

**On-screen prompt 2** (verbatim, in `ai-run.md`).

**VO [ai-var]:** Second question, the variance. It gives me H1 minus H2 for dollars, and that over H2 for percent. Those formulas are correct. But it assumed H1 holds three thousand and two dollars fifty, the number it claimed. On my sheet H1 holds the formula's real result, twenty-six twenty-seven fifty. Fed that, the same formulas give minus five seventy-two fifty, minus seventeen point nine percent. The reply showed minus one ninety-seven fifty, about minus six percent. Hold that thought.

## Pass 3: Both (green)

**VO [both-12]:** Pass three. Now I use what pass one gave me: a total, a row count, and the habit of reading every row. Five checks, in order, on the AI's formula. Check one. Does it cover every row? The data ends at row twenty-five, the ranges run from row two to row twenty-five, and all of them are the same size. Count of dates, twenty-four. Pass. Check two. Compute three rows by hand: a first match, a middle one, and the boundary. Row six, one eighty. Then row twelve, one twelve fifty. Then the boundary, row twenty-two, March thirty-first, two seventy. I clear each one and watch the total drop by exactly that amount. All three pass. A spot check on three rows says the formula is fine. It would have shipped.

**VO [both-3]:** Check three. The count. My hand count was eleven. The same tests, counted in Excel, give ten. And the total is three hundred seventy-five short. One row is being skipped, and three spot checks could not find it, because the three rows I picked were clean. The full hand tally is what caught it. That is why you do the task by hand first. And note what the reply did: it printed the total my hand count produced, while its formula returned another. The number in the text and the number in the cell are two different things.

**VO [both-4]:** Check four. Find the missing row. I compare the formula's rows against my list. Ten in, eleven by hand, and row fifteen is the one missing. Click the date and the formula bar shows a leading apostrophe: it is stored as text. In Excel, text counts as bigger than any number, so the on-or-after test passes and the before-April test fails. It looks normal at a glance, and in pasted text it looks identical to the real dates, so the AI had no way to see it. To be fair to it, it did catch the trailing space in row thirteen, which my own formula missed. A formula does exactly what you wrote. It cannot know what you meant. What found the row was knowing what the number should have been.

*(both-5a, both-5b, both-5c: prompt 3 and the first three panels of reply 3, silent.)*

**VO [both-5d]:** Check five. I go back to the AI with evidence, not a feeling: what Excel returned, my count, my total. It does the arithmetic. The gap is three seventy-five, and only one March North row has that revenue, row fifteen. It cannot see my sheet, so it offers two causes, a text date or a hidden space. The first is right. The second is not: the region in row fifteen is five characters. And it still says its first formula returns three thousand and two dollars fifty on the data I pasted. In Excel it does not. Then it gives a fix. I run it. Three thousand and two dollars fifty. Eleven rows. It matches the key. Once I gave it a precise problem and the evidence, it did the tedious part. It did not do the part that mattered most, which was knowing something was wrong. That part was mine.

## Scorecard, takeaway, close

**VO [wrap]:** The scorecard, on this run. The model took thirty-five seconds for the formula, and about a minute and a quarter across all three prompts, per the run log. I did not time my own hand work for this render, so there is no speed comparison here. What I can give you is errors. Mine: a formula that skipped two rows. The AI's: a formula that skipped one, and a result it printed that the sheet did not return. The hand total found both. Without it, a variance of minus seventeen point nine percent goes into a report, when the real figure is minus six point two. The five checks. One, do the ranges reach the last row, and are they the same size. Two, compute three rows by hand. Three, compare the count and the total with your own hand tally. Four, find every row that differs and read it. Five, give the AI the evidence and check its new answer against the same key. Two pieces of research point the same way. A 2023 study found models do well on clear spreadsheet problems and worse when information is ambiguous. A benchmark on spotting seeded spreadsheet errors reports models were weaker at typos and outliers than at formula logic. Here is the homework. Take any sheet you use, work one total by hand, then ask an AI for the formula and compare. What that habit does for your pay or your job security, I found no study that measures. What it does for this sheet, you just watched. Use the AI. Just know the answer well enough to catch it. Next time, a chatbot invents a refund policy, and a tribunal makes the company pay. Narration is an AI voice. Prompts, raw outputs and the data are in the description.

Source card (wrap): `Thorne, arXiv 2309.00095, 2023: correct on straightforward reasoning, degrades with limited or ambiguous information (abstract only). FLARE benchmark, arXiv 2506.17330, reported via search summary (SEARCH-ONLY).`
End card: `Narration: AI voice. Model used: claude-sonnet-5-5, 2026-11-06. Prompts, raw outputs and the data are in the description.` Teaser: "Next: an AI chatbot invented a refund policy. A tribunal made the airline pay."

---

## Verification checklist (on-screen card and description text)

1. **Range coverage.** Every range reaches the last data row (row 25) and all ranges are the same size. `COUNTA` and `ROWS` agree with the row count.
2. **Three rows by hand.** A first match, a middle one, a boundary (Mar 31). Compute each by hand, clear it, confirm the total drops by that amount. Passing proves nothing about the rows you did not pick.
3. **Count and total against your hand tally.** `COUNTIFS` with the same criteria vs your count (11 vs 10 here). Total vs key ($3,002.50 vs $2,627.50).
4. **Read every row that differs.** Look for trailing spaces, dates stored as text, numbers stored as text, hidden rows.
5. **Feed back the evidence.** Give the AI the key and the count, then check its new answer against the same key.

## Source map

- BLS OOH bookkeeping clerks 1,532,400, -6% 2025-35, and accountants and auditors 1,595,200, +5% (task-inventory section 2; accessed 2026-11-06; headcount MEASURED, change FORECAST). Stanford 22-25 hiring about 19% below trend (labor-evidence M1, FETCHED, descriptive not causal). Gallup about half use AI once a year or never (demand-and-channels section 1, SEARCH-ONLY). Thorne arXiv 2309.00095 (task-inventory D2; abstract only). FLARE arXiv 2506.17330 (task-inventory D1; SEARCH-ONLY).
- AI run: `ai-run.md`. Excel measurements: `ai-run-excel.txt`.
- Not claimed: any AI pay premium, any "safe job" statement, any AI error rate from one run.
