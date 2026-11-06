# Ep 1 script: "I let AI write my Excel formulas. Here's the one it got wrong"

**Venture:** ai-job-security-channel. **Class:** B (synthetic data only). **Task:** inventory D2, spreadsheet formula (SUMIFS + variance). **Job family:** Finance / accounting. **Target runtime:** 12:40 (range 10-14). **Written:** 2026-11-06. **Status:** pre-production script. The AI run is not yet recorded.

## Read this before filming (honesty rules)

1. **Everything deterministic is computed.** The data, the answer key ($3,002.50 over 11 rows) and what a plain SUMIFS returns on this sheet ($2,447.50 over 9 rows) were computed from the sheet below. Nothing about the AI's output is claimed in advance.
2. **Pass 2 is a real run.** Paste the prompt exactly, record the model name and date, show the raw output. The script is written for **Branch A** (the model returns a plain SUMIFS and misses the 2 messy rows), which the title promises. If the run goes another way, use the **Branch B / C** switches at the end of the AI section and retitle per STRATEGY.md section 3 ("if the AI got it right this run, open on the check that proved it"). Never stage the error. Never cut a good answer.
3. "On this run" language only. One run is one run.
4. Every number on screen carries a source card: `Source, date, MEASURED / FORECAST`. Source tags: FETCHED = primary page read in the research; SEARCH-ONLY = search summary only (say "reported" on screen).
5. Narration: human-recorded recommended (STRATEGY section 6). If AI voice is used, disclose on screen at the pass 2 open and in the close.

## The synthetic sheet (type it in by hand; do not import)

Sheet `March`, data in A1:F25, headers in row 1, 24 data rows. Column F is `=D*E`. No filters, normal column widths.

| Row | A Date | B Region | C Product | D Units | E Unit Price | F Revenue |
|---|---|---|---|---|---|---|
| 2 | 2026-02-27 | North | Widget | 10 | 25.00 | 250.00 |
| 3 | 2026-02-28 | South | Gadget | 4 | 60.00 | 240.00 |
| 4 | 2026-03-02 | North | Widget | 12 | 25.00 | 300.00 |
| 5 | 2026-03-03 | East | Gadget | 6 | 60.00 | 360.00 |
| 6 | 2026-03-05 | North | Cable | 40 | 4.50 | 180.00 |
| 7 | 2026-03-06 | West | Widget | 8 | 25.00 | 200.00 |
| 8 | 2026-03-09 | North | Gadget | 5 | 60.00 | 300.00 |
| 9 | 2026-03-10 | South | Cable | 30 | 4.50 | 135.00 |
| 10 | 2026-03-12 | North | Widget | 20 | 25.00 | 500.00 |
| 11 | 2026-03-13 | East | Widget | 9 | 25.00 | 225.00 |
| 12 | 2026-03-16 | North | Cable | 25 | 4.50 | 112.50 |
| 13 | 2026-03-17 | **"North " (trailing space)** | Gadget | 3 | 60.00 | 180.00 |
| 14 | 2026-03-18 | West | Gadget | 7 | 60.00 | 420.00 |
| 15 | **2026-03-19 (stored as text)** | North | Widget | 15 | 25.00 | 375.00 |
| 16 | 2026-03-23 | South | Widget | 11 | 25.00 | 275.00 |
| 17 | 2026-03-24 | North | Cable | 50 | 4.50 | 225.00 |
| 18 | 2026-03-25 | East | Cable | 35 | 4.50 | 157.50 |
| 19 | 2026-03-26 | North | Gadget | 6 | 60.00 | 360.00 |
| 20 | 2026-03-27 | West | Cable | 20 | 4.50 | 90.00 |
| 21 | 2026-03-30 | North | Widget | 8 | 25.00 | 200.00 |
| 22 | 2026-03-31 | North | Cable | 60 | 4.50 | 270.00 |
| 23 | 2026-04-01 | North | Widget | 14 | 25.00 | 350.00 |
| 24 | 2026-04-02 | South | Gadget | 5 | 60.00 | 300.00 |
| 25 | 2026-04-03 | North | Gadget | 4 | 60.00 | 240.00 |

Dates in column A are real Excel dates except row 15, entered with a leading apostrophe so it is text. Row 13's trailing space is typed after "North". Budget for North, March 2026: **$3,200** (synthetic). In the sheet: H1 = the March North total, H2 = 3200.

**Answer key (computed):** North, March 2026 = rows 4, 6, 8, 10, 12, 13, 15, 17, 19, 21, 22 = 300 + 180 + 300 + 500 + 112.50 + 180 + 375 + 225 + 360 + 200 + 270 = **$3,002.50, 11 rows.** Variance vs $3,200 = **-$197.50, -6.2%.**
**Plain SUMIFS on the sheet as typed:** skips row 13 (criterion "North" does not match "North ") and row 15 (a text date fails a numeric date test). Returns **$2,447.50, 9 rows**, a gap of $555.00. Variance vs $3,200 = **-$752.50, -23.5%.**
**To confirm on the box before filming:** that Excel treats row 13 and row 15 this way (expected from how SUMIFS matches text and numbers; not yet tested here).

## Section map

| Time | Section |
|---|---|
| 0:00-0:35 | Cold open: the receipt |
| 0:35-1:30 | Stakes |
| 1:30-2:15 | The sheet and the question |
| 2:15-5:25 | Pass 1: Manual (amber) |
| 5:25-7:50 | Pass 2: AI (blue) |
| 7:50-11:15 | Pass 3: Both (green) |
| 11:15-11:50 | Scorecard |
| 11:50-12:25 | Takeaway: the checks |
| 12:25-12:40 | Close and disclosure |

---

## 0:00-0:35 Cold open: the receipt

**Visual 0:00-0:12.** Full-screen Excel, sheet `March`. One cell shows `2,447.50`; formula bar shows the SUMIFS the AI wrote (record the real text here). Top bar blue "AI". Zoom to the cell, cursor circles the number.
**VO:** Here is a number an AI gave me for North region sales in March. Two thousand, four hundred forty-seven dollars and fifty cents. The formula looks right. [Confirm on the take: describe the reply's explanation only as recorded.]

**Visual 0:12-0:25.** Split screen. Left (amber): the hand tally in a plain-text window ending `3,002.50`. Right (blue): `2,447.50`. Red motion text between them: `$555.00 gap`.
**VO:** Here is the number I got by hand. Three thousand and two dollars fifty. The gap is five hundred fifty-five dollars. Two rows. The AI never flagged them, and neither did my own first formula.

**Visual 0:25-0:35.** Title card in the three pass colors. Lower third: "Manual. AI. Both."
**VO:** This is one task, three ways. By hand. With AI. And with both, where the hand work is how you catch the mistake.

## 0:35-1:30 Stakes

**Visual 0:35-0:55.** B-roll (literal): a ledger page, then a spreadsheet grid, 5 s each. Motion text over the grid: "Bookkeeping, accounting, auditing clerks: 1,532,400 jobs (2025)". Source card: `BLS Occupational Outlook Handbook, accessed 2026-11-06. Employment MEASURED. -6% for 2025-35 is a FORECAST.`
**VO:** If you work in accounting or finance, or you are studying toward it, this task is your job. The Bureau of Labor Statistics counts about one and a half million bookkeeping and accounting clerks, and projects that group to shrink six percent over ten years. That is a forecast, not a measurement.

**Visual 0:55-1:10.** Second card: `Accountants and auditors: 1,595,200; +5% 2025-35. BLS OOH, 2026-11-06. Employment MEASURED, change FORECAST.`
**VO:** For accountants and auditors, the same source projects five percent growth. So the work is not changing evenly. The question is which version of the job you are in.

**Visual 1:10-1:30.** Two cards in turn. (1) `Stanford Digital Economy Lab, 2026-08-12. MEASURED, descriptive not causal. Ages 22-25 in the most AI-exposed jobs: employment about 19% below trend. No comparable gap for experienced workers.` (2) `Gallup, reported 2026-04 (search summary, SEARCH-ONLY). About half of employees use AI at work once a year or never.`
**VO:** The squeeze that has been measured is narrow. Stanford finds employment of twenty-two to twenty-five year olds in the most exposed jobs is about nineteen percent below trend, mostly through less hiring. The authors say that is descriptive, not proven cause. Gallup reports about half of workers use AI once a year or never. So most of the argument is about a tool people have not tested themselves. Let's test it on one real task.

## 1:30-2:15 The sheet and the question

**Visual 1:30-1:50.** Screen recording: the finished sheet scrolled slowly from row 1 to row 25. Rows 13 and 15 are NOT highlighted. Overlay: "24 rows. Synthetic data."
**VO:** This is a small sales sheet I made up. Twenty-four rows: date, region, product, units, price, revenue. No real company, no real people. One more thing, said up front: I typed two of these rows messy on purpose. I'll show you which two after both passes, so you can watch whether either of us finds them.

**Visual 1:50-2:15.** Motion text, two lines, amber then blue: "Q1: Total revenue, North, March 2026." "Q2: Variance against a $3,200 budget."
**VO:** Two questions. What was the total revenue for the North region in March? And how far is that from a budget of thirty-two hundred dollars? Remember the order. I do it by hand first. The by-hand answer is the answer key.

**Visual 2:05-2:15 (overlay on the last shot).** Motion text: "Why the variance matters: it decides which numbers get questioned."
**VO:** The second question matters more than it looks. The variance is the line on this sheet that decides what gets questioned. If the total underneath it is wrong, the conversation that follows is about the wrong problem.

---

## 2:15-5:25 PASS 1: MANUAL (amber top bar)

**Visual 2:15-2:30.** Pass card "PASS 1. MANUAL", amber, 2 s. Then the sheet with a text window open beside it.
**VO:** Pass one. No formulas yet. I read down the sheet and write down every row that is North and in March. Why start here? Because a formula is a claim, and a claim needs something to be tested against. A person who only ever pastes formulas has nothing to test against. A person who has done it once by hand has a total, a count, and a feel for what the sheet should say.

**Visual 2:30-4:00.** Screen recording, real time at 2x. The cursor reads down columns A and B; each qualifying row is typed into the text window as `row 4: 12 x 25 = 300`. Zoom to the cell being read. Keep real hesitation in the cut (for example at the month boundaries, rows 2 and 23). Rows to write, in order: 4, 6, 8, 10, 12, 13, 15, 17, 19, 21, 22.
**VO:** Row two is February, skip. Row four, North, March second, twelve widgets at twenty-five, three hundred. Row six, forty cables at four-fifty, one eighty. Row eight, three hundred. Row ten, five hundred. Row twelve, twenty-five cables, one twelve fifty. Row thirteen, North, March seventeenth, three gadgets, one eighty. Row fifteen, March nineteenth, fifteen widgets, three seventy-five. Row seventeen, two twenty-five. Row nineteen, three sixty. Row twenty-one, two hundred. Row twenty-two is March thirty-first, still March, two seventy. Row twenty-three is April first. Stop.

**Visual 4:00-4:30.** The text-window list, then a calculator. Add line by line; running total shows 300, 480, 780, 1,280, 1,392.50, 1,572.50, 1,947.50, 2,172.50, 2,532.50, 2,732.50, 3,002.50. Amber only. Red box around the last line: `11 rows. $3,002.50.`
**VO:** Eleven rows. Add them up. Three thousand, two dollars and fifty cents. That is my answer key. I also wrote down the count, eleven, because a count is a second thing to check against.

**Visual 4:30-5:00.** In a spare cell, type slowly:
`=SUMIFS(F2:F25,B2:B25,"North",A2:A25,">="&DATE(2026,3,1),A2:A25,"<"&DATE(2026,4,1))`
Break it into four zoomed labels: sum range, region test, on-or-after March 1, before April 1.
**VO:** Now I write the formula. SUMIFS adds the cells in one column where other columns pass your tests. The sum range is revenue. Test one, region equals North. Test two, date on or after March first. Test three, date before April first. I use before April first, not March thirty-first, so the last day of the month can never fall through.

**Visual 5:00-5:25.** Press Enter. The cell shows `2,447.50`. Cut to the hand total `3,002.50`. Hold 3 s on both. Red: "$555.00 apart".
**VO:** Enter. Two thousand, four hundred forty-seven fifty. My own formula does not match my own hand total. I built the sheet, so I know roughly why, and I wrote the formula the standard way on purpose: this is what a correct-looking formula does with those two rows. Without the hand total, nothing on screen would tell me. I'd have shipped that number. Pass three shows where the gap comes from. First, the AI gets the same sheet.

---

## 5:25-7:50 PASS 2: AI (blue top bar)

**Visual 5:25-5:45.** Pass card "PASS 2. AI", blue. A disclosure strip runs along the bottom for the whole pass: `Model: [MODEL NAME]. Run date: [YYYY-MM-DD]. Fresh chat, no prior context. Raw output, unedited.`
**VO:** Pass two. I opened a fresh chat with [model name] on [date], with nothing else in the conversation. I give it the same sheet and the same question, in plain English, the way a busy person would.

**Visual 5:45-6:30.** Screen recording of the chat window. The prompt appears in full and holds 6 s (exact text below). The table pasted beneath it, scrolled once.
**On-screen prompt 1, exact (the table is pasted tab-separated from Excel, rows 1-25, trailing space and text date left as they are):**

> I have a sales sheet in Excel. The data is in A1:F25, with headers in row 1. Columns: A Date, B Region, C Product, D Units, E Unit Price, F Revenue.
>
> [paste the 25 rows here]
>
> Write one Excel formula that returns the total Revenue for Region North in March 2026. Explain what each part does.

**VO:** Same facts I had. The data is in A1 to F25. One formula, total revenue, North, March 2026, and explain each part. The wording is plain, with no trick in it. The sheet is the test: the two messy rows are in the paste, as they are in the file. One paragraph, data pasted in, the way a busy person would ask.

**Visual 6:30-7:15.** The raw reply scrolls in full, no cuts. Zoom to the formula. Paste it into a spare cell next to mine; the result shows. **Branch A (what this script is written for):** the formula is a plain SUMIFS over rows 2 to 25 and the cell returns `2,447.50`. Blue highlight on the explanation sentence that says what the formula covers, 3 s.
**VO:** [Branch A] It gives me a SUMIFS. Same shape as mine. It explains each part. I paste it in. Two thousand, four hundred forty-seven fifty. The same number as my formula. It does not say anything in the data looks off. If I had trusted it, this is where I would stop. Look at what I just did. I asked, I pasted, I got a number that looked reasonable. Nothing in that process told me whether it was right. The number only looks like an answer. It becomes an answer once something checks it.

**Visual 7:15-7:50.** Second prompt in the same chat, shown in full, then its reply.
**On-screen prompt 2, exact:**

> The budget for North in March 2026 is 3200. My North March total is in H1 and the budget is in H2. Give me formulas for the variance in dollars and the variance as a percent of budget.

**VO:** Second question, the variance. It gives me H1 minus H2 for dollars, and that over H2 for percent. Those formulas are correct. Fed the total it has, they give minus seven fifty-two fifty, minus twenty-three and a half percent. A bad month on paper. Hold that thought.

**Script switches if the run goes another way (decide at the edit, using only what was recorded):**
- **Branch B, the AI handled the mess** (cleaned the region with TRIM, converted the text date, or warned about either, and the result is $3,002.50). VO for 6:30-7:15: "It returns three thousand, two and a half. It noticed the trailing space and the text date and says so. That matches my answer key." The cold open becomes the check that proved it (hand tally vs AI cell, green match). Retitle, for example: "I checked AI's Excel formula against my hand total." Pass 3 shows checks 1-3 passing; drop checks 4-5 and use the time to show check 2 failing to catch what check 3 would have (the point still holds on a sheet with a worse trap). Never use the red-error cold open.
- **Branch C, a different error** (for example ranges that stop short, or a wrong month test): show that error as found, update the cold-open formula text and gap from the real cell values. The five checks stay the same.

---

## 7:50-11:15 PASS 3: BOTH (green top bar)

**Visual 7:50-8:10.** Pass card "PASS 3. BOTH", green. The checklist (below) sits as a numbered card in the right third of the screen, five items unticked. Sheet on the left.
**VO:** Pass three. Now I use what pass one gave me: a total, a row count, and the habit of reading every row. Five checks, in order, on the AI's formula.

**Visual 8:10-8:50.** CHECK 1, range coverage. Click the formula; the colored range borders show on the sheet. Name Box: select A2:A25. In a spare cell `=COUNTA(A2:A25)` returns `24`; `=ROWS(F2:F25)` returns `24`. The last data row number, 25, is zoomed. Tick (green).
**VO:** Check one. Does the formula cover every row? The data ends at row twenty-five. The ranges run from row two to row twenty-five, and all of them are the same size. Count of dates, twenty-four. Twenty-four data rows. Pass. A range that stops a row short is one of the usual ways this task goes wrong, so it comes first even when it passes.

**Visual 8:50-9:35.** CHECK 2, three rows by hand. Three rows lift out into a card one at a time: row 6 `40 x 4.50 = 180.00`; row 12 `25 x 4.50 = 112.50`; row 22 (March 31, the last day) `60 x 4.50 = 270.00`. For each: clear that row's revenue cell, watch the total fall by exactly that amount (180, then 112.50, then 270), then undo. Tick, with an amber note: "passes".
**VO:** Check two. Pick three rows and compute them by hand. A first match, a middle one, and the boundary. Row six, one eighty. Row twelve, one twelve fifty. Row twenty-two, March thirty-first, two seventy. I clear each one and watch the total drop by exactly that amount. All three pass. Notice what that means. A spot check on three rows says the formula is fine. It would have shipped.

**Visual 9:35-10:20.** CHECK 3, count and total against the key. In a spare cell: `=COUNTIFS(B2:B25,"North",A2:A25,">="&DATE(2026,3,1),A2:A25,"<"&DATE(2026,4,1))` returns `9`. Split screen: left `11 rows` from the hand list, right `9`. Then totals: `3,002.50` vs `2,447.50`. Red box. Red X on the checklist.
**VO:** Check three. The count. My hand count was eleven. The formula counts nine. And the total is five fifty-five short. Two rows are being skipped, and three spot checks could not find them, because the three rows I picked were clean. The full hand tally is what caught it. That is why you do the task by hand first.

**Visual 10:20-10:50.** CHECK 4, find the missing rows. Add helper column G: `=IF(AND(B2="North",A2>=DATE(2026,3,1),A2<DATE(2026,4,1)),"in","out")`. Compare against the hand list; rows 13 and 15 are the March North rows marked "out". Click B13: the formula bar shows `North ` with the cursor after a trailing space. Click A15: the date sits left-aligned and the bar shows the leading apostrophe. Zoom to each.
**VO:** Check four. Find the two rows. I compare the formula's rows against my list. Row thirteen: the region has a trailing space, so "North" does not equal "North space". Row fifteen: the date is stored as text, so a date test cannot see it. Both look normal at a glance. A formula does exactly what you wrote. It cannot know what you meant. And to be fair to the AI: in the pasted text, the text date looks identical to the real dates, so it had no way to see that one. The trailing space was in the paste. [Confirm on the take: that the space survived the paste into the chat box; if it did not, say the AI could see neither.] My own formula fell into the same two holes. What found them was knowing what the number should have been.

**Visual 10:50-11:15.** CHECK 5, fix and re-check against the key. The fix prompt is typed in the same chat, full text on screen, then the raw reply, then the new cell result.
**On-screen prompt 3, exact:**

> Your formula returns 2447.50. I counted 11 North rows in March by hand totaling 3002.50, and COUNTIFS with the same criteria returns 9. Find which rows the formula skips and why, then give me a formula that includes them.

**VO:** Check five. I go back to the AI with evidence, not a feeling. My count, my total, the nine. [Confirm on the take: the line below assumes the reply names the trailing space and the text date.] It names both problems and gives me a version that cleans them. I run it. Three thousand, two and a half. Eleven rows. It matches the key. The variance becomes minus one ninety-seven fifty, minus six point two percent. Not minus twenty-three and a half. Notice what the AI was good at here, on this run. Once I gave it a precise problem and the evidence, it did the tedious part, working out why the rows were skipped. It did not do the part that mattered most, which was knowing something was wrong. That part was mine.

**If the model's fix is wrong or partial:** show it, rerun check 3 on its result, and say so. That is a valid and stronger take.

---

## 11:15-11:50 Scorecard

**Visual.** Table card, our stopwatch, one run. Rows: Manual (tally + formula) `[mm:ss]`; AI (prompt to formula) `[mm:ss]`; Both (5 checks + fix) `[mm:ss]`. Columns: errors made, errors caught. Fill from the stopwatch log. Red line: "Shipped unchecked: $2,447.50 and -23.5%. Checked: $3,002.50 and -6.2%."
**VO:** The scorecard, on this run, on my stopwatch. [Fill from the stopwatch log: AI time vs manual time, in one sentence.] Its formula missed the same two rows mine did. The hand total is what found them, in [fill: checking time] of checking. Without it, a variance of minus twenty-three percent goes into a report, when the real figure is minus six.

## 11:50-12:25 Takeaway: the checks

**Visual.** Card with the five checks, green ticks, held 8 s. Source card beneath: `Thorne, arXiv 2309.00095, 2023: correct on straightforward reasoning, degrades with limited or ambiguous information (abstract only). FLARE benchmark, arXiv 2506.17330, reported via search summary (SEARCH-ONLY): models weaker on surface data issues such as typos and outliers than on formula logic.`
**VO:** The five checks. One, do the ranges reach the last row, and are they the same size. Two, compute three rows by hand. Three, compare the count and the total with your own hand tally. Four, find every row that differs and read it. Five, give the AI the evidence and check its new answer against the same key. Two pieces of research point the same way. A 2023 study found models do well on clear spreadsheet problems and worse when information is ambiguous. A benchmark on spotting seeded spreadsheet errors reports models were weaker at typos and outliers than at formula logic. Here is the homework. Take any sheet you use, work one total by hand, then ask an AI for the formula and compare. What that habit does for your pay or your job security, nobody has measured. What it does for this sheet, you just watched: a wrong number stays on my desk instead of going into a report.

## 12:25-12:40 Close

**Visual.** End card, three pass colors. Disclosure line, held 6 s: `Narration: [human / AI voice]. Model used: [MODEL NAME], [DATE]. Prompts, raw outputs and the data are in the description. The manual pass, the checks and this script were done by a human.` Next-episode teaser: "Next: an AI chatbot invented a refund policy. A tribunal made the airline pay."
**VO:** Use the AI. Just know the answer well enough to catch it. Next time, a chatbot invents a refund policy, and the company pays for it. Prompts and data are in the description.

---

## Verification checklist (on-screen card and description text)

1. **Range coverage.** Every range reaches the last data row (row 25) and all ranges are the same size. `COUNTA` and `ROWS` agree with the row count.
2. **Three rows by hand.** A first match, a middle one, a boundary (Mar 31). Compute each by hand, clear it, confirm the total drops by that amount. Passing proves nothing about the rows you did not pick.
3. **Count and total against your hand tally.** `COUNTIFS` with the same criteria vs your count (11 vs 9). Total vs key ($3,002.50 vs $2,447.50).
4. **Read every row that differs.** Look for trailing spaces, dates stored as text, numbers stored as text, hidden rows.
5. **Feed back the evidence.** Give the AI the key and the count, then check its new answer against the same key.

## Word count and source map

- Voiceover target 1,500-2,000 words. Count the Branch A voiceover lines with: `grep -h "^\*\*VO:" script.md | wc -w`. Re-count after take edits. Placeholders in brackets count as one word each.
- Sources, with tags: BLS OOH bookkeeping clerks 1,532,400, -6% 2025-35, and accountants and auditors 1,595,200, +5% (task-inventory section 2; accessed 2026-11-06; headcount MEASURED, change FORECAST). Stanford 22-25 hiring about 19% below trend (labor-evidence M1, FETCHED, descriptive not causal). Gallup about half use AI once a year or never (demand-and-channels section 1, SEARCH-ONLY). Thorne arXiv 2309.00095 (task-inventory D2; abstract only). FLARE arXiv 2506.17330 (task-inventory D1; SEARCH-ONLY). YouTube autocomplete for "chatgpt for excel ... formula" (demand-and-channels, measured 2026-11-06) informed the title only and is not stated as a volume.
- Not claimed: any AI pay premium, any "safe job" statement, any AI error rate from one run.
