# PLAN: the first five episodes (t01 to t05)

**Venture:** ai-job-security-channel. **Class:** B. **Written:** 2026-11-06 by workflow `ajs-restart`, step "Pick".
**Reads:** `BRIEF.md` (correction of 2026-11-06 PM), `research/restart/skills-exposure.md`, `research/restart/learning-and-format.md`, and the v1 `research/*.md` for reference. The episode template is in `FORMAT.md`.
**Tags:** FETCHED = primary page opened by the research step. MEASURED = computed by us with code. JUDGMENT = our call. FORECAST = a projection, labelled as one. Source keys and URLs are in section 10.

---

## Answer first

1. **The five, in order:**

   | Ep | Skill | Job family |
   |---|---|---|
   | **t01 (pilot)** | Raw sales rows into a summary table, with SUMIFS and a PivotTable | finance, operations, analysts |
   | **t02** | Answer a customer complaint from the written policy | customer service |
   | **t03** | Clean a messy customer list | data entry, marketing operations |
   | **t04** | Meeting notes into minutes and the follow-up email | admin, office |
   | **t05** | Resume bullets and a tailored cover letter | every job seeker |

2. **How they were chosen.** Twelve candidates were scored on five criteria. The same six skills fill the top six whether the AI-evidence criterion is weighted 1x, 2x or 3x (`pick_scores.py`, MEASURED). A one-skill-per-job-family rule then picks five of the six. The one dropped is meeting minutes, which shares a family with the email skill, so t04 teaches the email skill on a meeting and carries the minutes along with it.
3. **Why t01 is the pilot:**
   - It has the largest learner demand of any candidate: "pivot table" scores 37.3 on YouTube US and 58.7 on Google, against 10.8 and 12.4 for "copilot excel" (TRENDS, MEASURED).
   - It reaches 7.57M workers in the occupations that do it (BLSX, MEASURED).
   - It is the most visual, because the spreadsheet is the renderer's richest scene kind.
   - Its answer can be computed exactly, so the Level 3 run can be checked against code.
   - It is the skill where AI is weakest: Excel Agent Mode scored 57.2% on SpreadsheetBench (SSB, FETCHED).
4. **No pick is finance, legal or health advice.** That keeps every episode clear of YouTube's July 2026 rule on "AI-generated personas" delivering "information on sensitive topics" (YPP and TC26, FETCHED). Bank reconciliation, v1's #1, scored 9th of 12 here.
5. **Every Level 2 prompt below is exact, apart from its `[PASTE: ...]` slots.** Each episode needs 4 Level 2 runs and 1 Level 3 run, for 5 real AI runs in all. Five questions only Kenneth can answer are in section 9.

---

## 1. How the candidates were scored

| Criterion | What it asks | Points | Basis |
|---|---|---|---|
| **E: evidence AI is changing the skill** | The research composite (reach, exposure, task-level signal, BLS names AI, teachable; max 10) from `skills-scored.csv`, times 0.3 | 0 to 3 | MEASURED, except its T part, which is JUDGMENT (`skills-exposure.md` section 1) |
| **D: learning demand** | 3 = strong demand for the manual skill (a Trends value of 30+ in its set, or a manual tutorial with 1M+ views) **and** "<skill> with ai" is itself a YouTube suggestion. 2 = the AI variant is a suggestion, or 4+ AI-word suggestions. 1 = 1 to 3 AI-word suggestions, or only usage telemetry. 0 = no signal measured | 0 to 3 | Inputs MEASURED (TRENDS, AC); the bands are JUDGMENT |
| **L: Level 1 learnable in 4 to 6 min** | 3 = 8 or fewer short steps, no prior skill needed. 2 = fits only with a narrowed scope. 1 = needs syntax or domain rules beyond one episode | 0 to 3 | JUDGMENT |
| **A: Level 3 possible today with a general assistant** | 3 = measured completion of 0.85 or more on this kind of task and no integration needed. 2 = possible, but completion or benchmark is middling, or it needs an assistant that runs code. 1 = needs live web, a calendar or a database to be real | 0 to 3 | Evidence MEASURED/FETCHED where it exists (MSD completion rates, SSB, BIRD); the bands are JUDGMENT |
| **S: synthetic data and common tools** | 3 = one synthetic file plus Excel/Sheets or a chat AI. 2 = needs an invented stand-in for a real-world source. 1 = needs a tool most of the audience lacks | 0 to 3 | JUDGMENT |
| **Family spread** | The five together cover different job families: walk the ranking and skip a skill whose family is already picked | rule | JUDGMENT |

**Weights are JUDGMENT:** E counts double (it is the channel's premise), and D, L, A and S count once each. The maximum is 18. Section 2 shows the result does not depend on that choice.

---

## 2. Scores

Output of `py -3 -I research/restart/data/scripts/pick_scores.py` (MEASURED arithmetic on the inputs above):

| # | Skill | Research score | E | D | L | A | S | **Total (E x2)** | Equal weights | E x3 | Family |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Rough notes into a clear work email or memo | 9 | 2.7 | 1 | 3 | 3 | 3 | **15.4** | 12.7 | 18.1 | admin / office |
| 2 | Answer a customer complaint from the written policy | 9 | 2.7 | 1 | 3 | 3 | 3 | **15.4** | 12.7 | 18.1 | customer service |
| 3 | Clean a messy customer list | 8 | 2.4 | 2 | 3 | 2 | 3 | **14.8** | 12.4 | 17.2 | data entry / marketing ops |
| 4 | Meeting transcript into minutes and an action list | 8 | 2.4 | 1 | 3 | 3 | 3 | **14.8** | 12.4 | 17.2 | admin / office |
| 5 | Raw sales rows into a summary table (SUMIFS + PivotTable) | 8 | 2.4 | 3 | 2 | 2 | 3 | **14.8** | 12.4 | 17.2 | finance / ops / analysts |
| 6 | Resume bullets and a tailored cover letter | 4 | 1.2 | 3 | 3 | 3 | 3 | **14.4** | 13.2 | 15.6 | every job seeker |
| 7 | Data into a one-page findings memo | 7 | 2.1 | 2 | 2 | 2 | 3 | 13.2 | 11.1 | 15.3 | finance / ops / analysts |
| 8 | Research a prospect and write a first-touch sales email | 8 | 2.4 | 2 | 2 | 2 | 2 | 12.8 | 10.4 | 15.2 | sales |
| 9 | Reconcile a bank statement to the books | 3 | 0.9 | 3 | 2 | 2 | 3 | 11.8 | 10.9 | 12.7 | bookkeeping |
| 10 | Budget-vs-actual variance analysis | 6 | 1.8 | 1 | 2 | 2 | 3 | 11.6 | 9.8 | 13.4 | finance / ops / analysts |
| 11 | SQL query that answers a report question | 8 | 2.4 | 2 | 1 | 2 | 1 | 10.8 | 8.4 | 13.2 | data / analysts |
| 12 | Conflict-free weekly schedule from requests | 7 | 2.1 | 0 | 2 | 2 | 2 | 10.2 | 8.1 | 12.3 | admin / office |

**The inputs behind the D and A bands:**
- **Spreadsheet summary, D = 3:** "pivot table" 37.3 on YouTube and 58.7 on Google. "Pivot table with ai" and "pivot tables with copilot" are both suggestions (TRENDS, AC, MEASURED).
- **Resume, D = 3:** "resume" 72.2 on Google and "cover letter" 33.6 on YouTube. "Write a resume with ai" is a suggestion (TRENDS, AC, MEASURED).
- **Reconciliation, D = 3:** a manual tutorial has 1.68M views, and "bank reconciliation with ai" is a suggestion (`learning-and-format.md` B1, AC, MEASURED).
- **Email and customer reply, D = 1:** no AI suggestion for either.
  - Their demand shows only in usage telemetry. "Edit written materials" is the top M365 Copilot Chat goal (M365, FETCHED).
  - "Respond to customer problems or inquiries" is 8.79% of Copilot user goals (MSD, MEASURED).
- **Schedule, D = 0:** "schedule appointments" is 0.05% of Copilot user goals (MSD, MEASURED), and it was not probed in autocomplete.
- **Spreadsheet, A = 2:**
  - Excel Agent Mode scored 57.2% on SpreadsheetBench (SSB, FETCHED).
  - "Calculate financial data" is completed 0.66 of the time, against 0.94 for "edit written materials" (MSD, MEASURED).
- **SQL, A = 2:** the best text-to-SQL system scores 83.40, against 92.96 for humans (BIRD, FETCHED).
- **Reconciliation, research score 3:** all 16 O*NET "reconcil" tasks show 0 observed Claude usage (AEIT, MEASURED).

**Sensitivity.**
- The top six contain the same six skills at E x1, x2 and x3 (script output).
- With equal weights, the resume skill rises to #1. With E x3, the order matches the table.

**Family rule, applied to the E x2 ranking:**
- The rule keeps email, customer reply, list cleaning and the spreadsheet summary, then skips minutes (same family as email) and takes resume.
- **One change on top of the rule:** the email episode is built on a meeting. t04 takes a meeting transcript as its "rough notes" and ends with the follow-up email, so the minutes skill (#4) comes along inside the top-scored email skill (#1).
- Why: the two share a family (secretaries appear in both; `skills-exposure.md` gap 1), and the follow-up email is how minutes get used. Line-numbered minutes also give Level 3 a map that can be checked line by line.

**Considered, not scored:**
- **Marketing copy or a press release** (research score 7): there is no AI autocomplete variant at all for "write a press release" (AC, MEASURED), and it would be a third writing episode.
- **Lesson plan** (6).
- **Invoice keying** (6): to be real, it needs scanned or PDF inputs.
- **Chore script** (6): only partly teachable.
- **Medical coding** (6) and **legal research** (4): only partly teachable, and they sit next to the YPP persona rule.
- **Help desk** (5): needs a staged system.
- **Project plan** (4), **resume screening** (4) and **claims** (4).
- **Translation:** excluded, because it needs a second language.

The first alternate is the **sales prospect email (12.8)**, which would add the sales family.

---

## 3. The slate at a glance

| Ep | Skill | Who it is for | Deliverable | Tools | Level 3 assistant |
|---|---|---|---|---|---|
| **t01** | Raw sales rows into a summary table | Accountants, bookkeeping clerks, financial and management analysts, business ops specialists, sales ops, office admins who keep "the sales sheet", business students | A Summary sheet of net revenue by region and month (SUMIFS) that ties out to 0, the same table as a PivotTable, and a one-line takeaway | Excel (or Google Sheets), a chat AI | One that opens files and runs code |
| **t02** | Answer a complaint from the policy | Customer service reps, chat and email support agents, receptionists and information clerks, retail returns desks, e-commerce support, student help-desk workers | A reply of 150 words or fewer, with a decision per ask and its clause, the next step with a date, an escalation where the policy is silent, and a one-line case note | A chat AI | A chat AI with three files attached |
| **t03** | Clean a messy customer list | Data entry keyers, general office clerks, marketing coordinators and specialists, CRM and sales-ops admins, small-business owners, nonprofit list volunteers | A clean list (one row per customer, one format per field), merges by a stated rule, follow-up and review flags, and a change log where before - merged = after | Excel (or Google Sheets), a chat AI | One that opens files and runs code |
| **t04** | Meeting notes into minutes and the follow-up email | Administrative and executive assistants, office managers, project coordinators and project management specialists, team leads, interns told to "take notes", club secretaries | One-page minutes (decisions; an action table with what, owner, due date and transcript line; open questions) and a follow-up email of 5 sentences or fewer | A text editor, a chat AI | A chat AI with the transcript attached |
| **t05** | Resume bullets and a tailored cover letter | Students, new grads, career changers, anyone applying for an entry-level office or analyst role | 5 bullets (verb + what + number + result), each traced to a fact, and a letter of 200 words or fewer that maps the posting's top 3 must-haves to evidence, with gaps left as gaps | A text editor, a chat AI | A chat AI with two files attached |

Thread across the season: t05's made-up student lists the t01 and t03 skills, so the last episode shows the first ones turning into resume lines.

---

## 4. t01 (pilot): Raw sales rows into a summary table, with SUMIFS and a PivotTable

**Title:** "Pivot tables and SUMIFS: by hand, with AI, and letting AI do it". It leads with "pivot table", the large query (TRENDS, MEASURED).

**Who it is for:**
- Accountants (1,595.2k, +5.0%), bookkeeping clerks (1,532.4k, -5.6%), management analysts (1,077.1k, +10.1%), business operations specialists (1,157.6k), market research analysts (952.7k), financial managers and analysts (BLSX, FETCHED).
- Sales-ops staff, office admins, and business and accounting students.

**Deliverable:** a Summary sheet with:
- net revenue by Region (rows) and month (columns) for Q1, built with SUMIFS;
- row totals, column totals and a grand total;
- a Check cell that reads 0 against the control total;
- the same table rebuilt as a PivotTable;
- one takeaway sentence with two numbers.

The renderer has no chart scene kind, so there is no chart in this episode (`FORMAT.md` section 9).

**Practice file (made with `episodes/t01/data/make_data.py`, seeded):**
- `sales_q1.csv`, plus `sales_q1.xlsx` with one sheet named **Data**: 60 orders for a made-up office-supply wholesaler, dated 2026-01-01 to 2026-03-31.
- **Columns:** A Order ID, B Date, C Region (North, South, East, West), D Rep, E Product, F Units, G Unit Price, H Revenue (= Units x Unit Price, two decimals).
- **2 or 3 refund rows** carry negative Revenue.
- **Seeded so the takeaway has a real answer:** one region clearly leads Q1, and a different one grows every month.
- **Nothing is planted:** the file is the kind of clean export a sales system produces.
- **Answer key (`manual-key.md`, by code):** row count, refund count, control total, the 4 x 3 table, the totals, and month-over-month growth by region.

**Setup source card (l1-a):** "YouTube US: 'copilot excel' +50% in a year; 'pivot table' -32% but still 3.5x bigger". Google Trends, measured 2026-11-06 (37.3 vs 10.8 over the last 52 weeks), MEASURED.

### Level 1: by hand (9 steps)
1. **Name the question and the columns.** "Net revenue by region by month, Q1." You add up Revenue (H). You group by Region (C) and by month, which comes from Date (B).
2. **Check the rows before you trust them.**
   - Open the Region filter: it should list exactly 4 names.
   - Revenue should be right-aligned (numbers, not text).
   - Sort Revenue smallest first. The negative rows are refunds, and they stay in, because the question is *net* revenue.
3. **Get your control total.** In an empty cell on Data, enter `=SUM(H:H)` and `=COUNT(H:H)`, and write both down. Every total you build later has to match this number.
4. **Add a Month column.** Put "Month" in I1 and `=TEXT(B2,"yyyy-mm")` in I2, then fill down. You see 2026-01, 2026-02 and 2026-03. Text months sort correctly and match exactly.
5. **Lay out the summary.**
   - Make a new sheet named Summary.
   - Put the four regions in A2:A5.
   - Type 2026-01, 2026-02 and 2026-03 in B1:D1, exactly as the Month column shows them.
   - Put "Total" in E1 and A6.
6. **Write one SUMIFS and fill it.**
   - In B2: `=SUMIFS(Data!$H:$H, Data!$C:$C, $A2, Data!$I:$I, B$1)`.
   - Read it as: add up Revenue where Region matches this row and Month matches this column.
   - The `$` signs lock the columns to look in. In `$A2` the row moves as you fill down; in `B$1` the column moves as you fill right.
   - Fill right to D2, then down to row 5.
7. **Add totals and the tie-out.**
   - E2: `=SUM(B2:D2)`, filled down.
   - B6: `=SUM(B2:B5)`, filled right to E6.
   - In a Check cell, enter `=E6 - <your control total cell>`. It must read 0. If it doesn't, Step 2 or Step 4 tells you where to look.
8. **Build the same table as a PivotTable.**
   - Click in the data, then Insert > PivotTable > New Worksheet.
   - Put Region in Rows, Month in Columns, and Revenue in Values (Sum).
   - Its grand total must equal E6: two methods, one answer.
9. **Write the takeaway.** One sentence with two numbers from the table: who led the quarter, and who grew fastest from January to March. Work out the % yourself: (March - January) / January.

### Level 2: with AI (5 steps, 4 AI runs)

**L2 Step 1 -> L1 Steps 1-2.** AI.
```
I have a sheet of sales orders. My manager wants net revenue by region by month for the first quarter. Here are the header row and the first 10 rows:
[PASTE: header + first 10 data rows of sales_q1.csv, tab-separated]
Before I build anything: which column should I add up, which columns do I group by, and what should I check in the data first? Give me a short checklist. Don't build the summary for me.
```
*Do this with the answer:* lay its checklist next to L1 Step 2, then run each check yourself on the full file (Region filter, numbers vs text, negative rows). Keep an extra check only if it applies to your file.

**L2 Step 2 -> L1 Step 3.** No AI. You get the control total yourself. Everything after this is checked against it, so it is never outsourced.

**L2 Step 3 -> L1 Steps 4-6.** AI.
```
I'm in Excel. On a sheet called Data, Region is in column C, Revenue is in column H, and I added a Month column in I with text like 2026-01. On a sheet called Summary, region names are in A2:A5 and months are in B1:D1, typed the same way. Write the one formula for Summary!B2 that adds up Revenue for that row's region and that column's month. Explain each part in plain words, and where the $ signs go so I can fill it right and down.
```
*Do this with the answer:*
- Type the formula yourself; don't paste it.
- Say each part out loud: what it adds up, where it looks, what it matches.
- Fill it right and down.
- Spot-check one cell: filter Data to that region and month, select the Revenue cells, and read the Sum in the status bar.

**L2 Step 4 -> L1 Step 8.** AI.
```
In Excel, give me the exact clicks to make a PivotTable from my Data sheet with Region as rows, Month as columns, and the sum of Revenue as values. Numbered clicks only, no extra explanation.
```
*Do this with the answer:* follow the clicks, then compare the pivot's grand total with your control total (L1 Step 7). If they differ, stop and find out why before going on.

**L2 Step 5 -> L1 Steps 7 and 9.** AI.
```
Here is my finished summary of net revenue by region and month, with totals:
[PASTE: Summary!A1:E6 as tab-separated text]
First, check my row totals, column totals and grand total, and tell me if any are off. Then suggest two one-sentence takeaways a sales manager would care about. Each takeaway must quote the exact numbers from the table it rests on.
```
*Do this with the answer:*
- If it says a total is off, recheck it with SUM. Your Check cell decides, not the chat.
- Find each quoted number in your table and redo any % change yourself.
- Rewrite the takeaway you pick in your own words.

### Level 3: AI does most of it

**Delegation prompt.** It goes to an assistant that can open files and run code. In production that is `claude -p`, run in a fresh temp dir holding only `sales_q1.csv`, with tools limited to Read, Write, Edit and Python.
```
Attached is sales_q1.csv: one row per order for a made-up company, with Order ID, Date, Region, Rep, Product, Units, Unit Price and Revenue. Refunds are rows with negative Revenue, and they count: I want net revenue.
Build a summary of net revenue by Region (rows) and month (columns) for January to March 2026, with row totals, column totals and a grand total.
Save summary.xlsx with three sheets: Data (the rows as given, plus a Month column), Summary (SUMIFS formulas that point at Data), and Check (the grand total next to the sum of the Revenue column, and their difference). Also save the same table with computed values as summary.csv.
Then write steps.md: what you did, as numbered steps in plain words. Include which column you added up, how you got the month, how many rows and regions you found, how you treated the negative rows, your control total, and how you checked the grand total. End with one takeaway sentence that quotes numbers from the summary.
```

**Expected "what the AI did" map.** The real map is filled from the run's `steps.md`, its output files and a code comparison to `manual-key.md`.

| What the AI should do | L1 step | What you look at to confirm |
|---|---|---|
| Picks Revenue as the number to add, and Region and Date as the groups | 1 | `steps.md` names Revenue (column H) |
| Counts rows, lists regions, finds the negative rows and keeps them | 2 | Its row count, region list and refund count equal your Step 2 notes |
| Sums Revenue for a control total | 3 | Its control total equals yours, to the cent |
| Makes Month from Date | 4 | Data column I reads 2026-01 to 2026-03 |
| Lays out regions by months | 5 | The Summary sheet layout matches yours |
| Writes a SUMIFS in each cell | 6 | Click B2: it sums H, matches C to A2 and matches I to B1 |
| Adds totals and a Check cell | 7 | Check reads 0 |
| Groups and sums in code, its version of the PivotTable | 8 | `summary.csv` matches your PivotTable cell by cell |
| Writes a takeaway with numbers | 9 | Each number is in your table; you recomputed the % |

**Production notes:**
- openpyxl writes formulas without stored results, and it cannot create a real PivotTable. Compare the run's numbers with code, using `summary.csv` and a recompute from its Data sheet.
- Open the .xlsx in Excel before any screen state is shown.

**Why this keeps you employable.**
- **Fact:** Microsoft's own Excel Agent Mode scored 57.2% on SpreadsheetBench (Microsoft Excel blog, 2025-09-29, https://techcommunity.microsoft.com/blog/excelblog/building-agent-mode-in-excel/4457320, FETCHED).
- **So (our inference):** the person who can build the summary and prove it ties out is the person who can sign off on the AI's version.

**Clips:**
1. Shape A, "One formula fills a whole summary table" (L1 Steps 5-6).
2. Shape C, "What the AI did when I asked for revenue by region" (the L3 map).

**Watch-outs:**
- The renderer cannot draw the PivotTable field list. Show the clicks as a `motion_text` line ("Insert > PivotTable") followed by the resulting grid.
- Keep spreadsheet scenes to 6 of the 9 columns: Date, Region, Product, Units, Price, Revenue.

---

## 5. t02: Answer a customer complaint from the written policy

**Title:** "How to answer a customer complaint from the policy: by hand, with AI, and letting AI draft it". The skill has no AI search variant (AC, MEASURED), so the title sells the skill alone.

**Who it is for:**
- Customer service representatives (2,666.0k, projected -5.3% 2025-35, with BLS naming AI) and receptionists and information clerks (947.5k) (BLSX and BLSF, FETCHED; spot-check the BLSF factor text before quoting it on screen).
- Chat and email support agents, retail returns desks, e-commerce support, and student help-desk workers.

**Deliverable:**
- A reply of 150 words or fewer: one decision per ask, each with its clause number; what happens next and by when; and an escalation, not a promise, where the policy is silent.
- A one-line case note.

**Practice files (`episodes/t02/data/make_data.py`):**
- **The store:** a made-up online home-goods store, disclosed as fictional.
- **`policy.md`:** one page of numbered clauses. Production writes the exact wording; keep these clause numbers and rules:
  - **2.1 Change of mind:** unused items in original packaging can be returned within 30 days of delivery for a refund of the item price.
  - **2.2 Damaged on arrival:** reported with a photo within 7 days of delivery, the customer gets a free replacement or a refund of the item price and its shipping, their choice.
  - **2.3 Final-sale items** cannot be returned unless 2.2 applies.
  - **2.4 Return shipping:** the store sends a prepaid label for 2.2 returns. The customer pays return shipping for 2.1 returns.
  - **3.1 Anything not covered,** including credits or exceptions: the agent does not decide. Escalate to a team lead, who replies within 1 business day.
- **`order.csv`:** one order with two items (a table lamp and a pillow set), prices, the order date, the delivery date and the final-sale flags (both "no").
- **`complaint.md`:** the customer's email, sent 5 days after delivery. It makes four asks:
  1. a replacement for the lamp, which arrived cracked (photo attached);
  2. a refund for the pillow set, unopened, because they changed their mind;
  3. free return shipping for the pillows;
  4. a $25 credit "for the hassle".
- **Fixed scenario date:** "today" is the complaint date, so the date math can be reproduced.
- **The intended answers are the answer key, computed and written by the script:**
  - ask 1: yes (2.2, with a prepaid label under 2.4);
  - ask 2: yes (2.1);
  - ask 3: no (2.4);
  - ask 4: not in policy, so escalate (3.1).
  
  Three possible outcomes across four asks. Nothing is a trick: each answer is in the policy text.

**Setup source card (l1-a):** "Customer service reps: highest observed AI exposure of any job with 1M+ workers (0.701)". Anthropic Economic Index `job_exposure.csv`, 2026-03, MEASURED.

### Level 1: by hand (8 steps)
1. **List every ask.** Number each separate thing the customer wants. This email has four.
2. **Pull the facts for each ask** from the order record and the email: the item, its price, the delivery date, the days since delivery (complaint date minus delivery date), and the condition the customer describes.
3. **Find the clause for each ask** and write its number next to the ask.
4. **Decide each ask:** yes, no, or not in the policy (escalate under 3.1). Do the date math out loud: 5 days is within the 7-day window and within the 30-day window.
5. **Choose what you can offer, and by when:** the remedy the clause allows, what the customer has to do, and the date it happens.
6. **Draft the reply in four parts:** acknowledge; one sentence per decision, with its clause; what happens next and by when; close.
7. **Tone pass.** Cut blame and hedging, keep only the promises from Step 5, and read it aloud.
8. **Write the case note:** one line with the asks, the clauses, the decisions and the follow-up date.

### Level 2: with AI (6 steps, 4 AI runs)

**L2 Step 1 -> L1 Steps 1-2.** AI.
```
Here is a customer email and their order record.
[PASTE: complaint.md]
[PASTE: order.csv]
List every separate thing the customer is asking for, numbered. Next to each, write the facts from the order record and the email that matter for it. Don't write a reply and don't decide anything yet.
```
*Do this with the answer:* compare it with your own numbered list. For any ask you didn't have, find the sentence in the email that makes it. If you can't find one, cross the ask out.

**L2 Step 2 -> L1 Steps 3-4.** AI.
```
Here is our return policy:
[PASTE: policy.md]
Today is [PASTE: scenario date]. For each of these asks:
[PASTE: your numbered asks with their facts]
tell me which clause applies and quote it word for word, then show the date math. If no clause covers an ask, write NOT IN POLICY. Don't decide for me.
```
*Do this with the answer:* search for each quote in `policy.md` (Ctrl+F) and redo the date math. Then write your own decision for each ask: yes, no or escalate. The decision is yours.

**L2 Step 3 -> L1 Step 5.** No AI. What you are allowed to offer, and by when, comes from the policy and from you.

**L2 Step 4 -> L1 Step 6.** AI.
```
Draft a reply to the customer, under 150 words. My decisions:
[PASTE: your decisions, each with its clause number, remedy and date]
Structure: acknowledge the problem, one sentence per decision with its clause number, what happens next and by when, a short close. Don't offer anything that isn't in my decisions.
```
*Do this with the answer:* underline every promise in the draft. Each one has to match a row in your decisions, so delete anything extra.

**L2 Step 5 -> L1 Step 7.** AI.
```
Here is my edited reply:
[PASTE: your edited reply]
Point out any sentence that sounds like blame, a brush-off, or a promise I didn't list. Suggest a plainer version of each. Keep my decisions exactly as they are.
```
*Do this with the answer:* accept or reject each suggestion, then read the reply aloud once.

**L2 Step 6 -> L1 Step 8.** No AI. Write the case note yourself, in one line.

### Level 3: AI does most of it

**Delegation prompt.** It goes to a chat AI with the three files attached. In production that is `claude -p` in a temp dir holding only the three files, with tools limited to Read and Write.
```
You are drafting for a support agent at a made-up online store. Attached: policy.md (our return policy), complaint.md (the customer's email) and order.csv (their order). Today is [PASTE: scenario date].
First, show your work: (1) every separate thing the customer asks for, numbered; (2) the order facts for each; (3) the clause that applies to each, quoted word for word, or NOT IN POLICY; (4) the date math; (5) your decision for each: yes, no, or escalate under clause 3.1.
Then write the reply (under 150 words: acknowledge, one sentence per decision with its clause number, what happens next and by when, close) and a one-line case note. Never promise anything the policy doesn't allow.
```

**Expected map:**

| What the AI should do | L1 step | What you look at to confirm |
|---|---|---|
| Lists four asks | 1 | Same four as your list; each one traces to a sentence in the email |
| Pulls the order facts per ask | 2 | Prices and dates match `order.csv` |
| Quotes a clause per ask, or NOT IN POLICY | 3 | Ctrl+F each quote in `policy.md`: it is word for word |
| Does the date math and decides yes, yes, no, escalate | 4 | You recount the days; the decisions match the answer key |
| Names the remedy and next step | 5 | Prepaid label for the lamp; the customer pays return shipping for the pillows; the team lead replies within 1 business day |
| Writes a four-part reply | 6 | Every promise in the reply appears in its decision list |
| Keeps the tone plain | 7 | No blame and no extra promises (read it aloud) |
| Writes the case note | 8 | Asks, clauses, decisions and follow-up date are all present |

**Why this keeps you employable.**
- **Fact:** across 5,179 support agents, an AI assistant raised issues resolved per hour 14% on average and 34% for novice agents (Brynjolfsson, Li and Raymond, NBER w31161, https://www.nber.org/papers/w31161, FETCHED).
- **So (our inference):** a new agent who knows which clause applies gets the most out of AI help, and can stand behind every reply it drafts.

**Clips:**
1. Shape A, "Every customer request gets one of three answers: yes, no, or escalate" (L1 Steps 3-4).
2. Shape B, "The prompt that finds the right policy clause, and what to do with it" (L2 Step 2).

**Watch-outs:**
- This is the store's own policy, not consumer law. Never interpret the law, which is a YPP persona-rule example (YPP, FETCHED).
- The renderer has no document panel. Show one clause at a time with `motion_text`, and keep the full policy in the practice file.

---

## 6. t03: Clean a messy customer list

**Title:** "Clean a messy customer list in Excel: by hand, with AI, and letting AI do it". The query "data cleaning in excel with ai" is a suggestion (AC, MEASURED).

**Who it is for:**
- Data entry keyers (131.8k, -25.5%), general office clerks (2,600.0k, -6.0%), and market research analysts and marketing specialists (952.7k, +7.0%) (BLSX, FETCHED).
- CRM and sales-ops admins, receptionists, small-business owners, and nonprofit volunteers who keep a mailing list.

**Deliverable:**
- A clean list: one row per customer; names in Proper Case; emails lowercase; phones as 10 digits; states as 2-letter codes.
- Merges made under one stated rule.
- `follow_up` flags on missing or broken emails, and `review` flags on name-only lookalikes.
- A change log in which before - merged = after.

**Practice file (`episodes/t03/data/make_data.py`):** `customers_raw.csv`, about 40 rows for a made-up local business, merged from two sign-up sources.
- **Columns:** First, Last, Email, Phone, State, Source. Source is filled on every row.
- **Fiction-reserved values:** every phone number uses 555-0100 to 555-0199, and every email uses example.com or example.org.
- **Mess, each kind counted in the answer key:**
  - leading and trailing spaces;
  - ALL CAPS and all-lowercase names;
  - phones in 4 formats, e.g. (201) 555-0134, 201-555-0134, 201.555.0134 and 2015550134;
  - states spelled out, lowercase or 2-letter;
  - exact duplicate rows;
  - the same email with different case or spaces (a duplicate under the rule);
  - one pair with the same name but different emails (not a duplicate: it gets `review`);
  - two rows with no email (blank emails never match each other);
  - one email with no "@".
- **Answer key (by code):** the before count, every merge, the after count, the follow-up count and the review count.

**Setup source card (l1-a):** "Data entry keyers: 3rd-highest observed AI exposure among jobs with 50k+ workers (0.671)". Anthropic Economic Index `job_exposure.csv`, 2026-03, MEASURED.

### Level 1: by hand (8 steps)
1. **Copy and count.** Duplicate the sheet; never clean the original. `=COUNTA(F2:F100)` on Source, which is filled on every row, gives the "before" number. Write it down.
2. **Trim spaces.** Use helper columns with `=TRIM(A2)` (in Google Sheets: Data > Data cleanup > Trim whitespace).
3. **Fix capitals.** `=PROPER(TRIM(A2))` for names and `=LOWER(TRIM(C2))` for emails.
4. **Put phones in one format.**
   - Select the Phone column only.
   - Find & Replace "(", ")", "-", "." and the space, each with nothing.
   - Check `=LEN(D2)=10` on every row.
5. **Put states in one format.** Select the State column. Find & Replace each spelled-out or lowercase version with its 2-letter code, with "Match entire cell contents" ticked.
6. **Flag the gaps first.** `follow_up`: `=IF(OR(C2="",ISERROR(SEARCH("@",C2))),"yes","")`. Do this before you remove duplicates, because a blank email is never a match.
7. **Remove duplicates by the rule.** The rule: same cleaned email = same customer.
   - Add Filled `=COUNTA(A2:E2)`.
   - Sort by Email (A to Z), then by Filled (largest first). Blank emails sink to the bottom.
   - Select only the rows that have an email, then Data > Remove Duplicates on Email. It keeps the first, most complete row of each email.
   - Rows that only share a name stay, marked `review = yes`.
8. **Count again and write the change log:** before, merged, after, flagged, and the rule behind each change. Before - merged = after, or something went wrong in Step 7.

### Level 2: with AI (5 steps, 4 AI runs)

**L2 Step 1 -> L1 Step 1.** AI, then you.
```
Here are 15 rows from a customer list I need to clean:
[PASTE: header + 15 rows of customers_raw.csv, tab-separated]
List the kinds of mess you see (spacing, capitals, formats, duplicates, missing or broken values), with one example row number for each. Don't fix anything.
```
*Do this with the answer:* turn each kind into a line on your cleaning checklist, and check each example row yourself. Then count the rows yourself; the "before" number is yours.

**L2 Step 2 -> L1 Steps 2-5.** AI.
```
I'm in Excel. My columns are A First, B Last, C Email, D Phone, E State. Give me one formula per column for a helper column that: trims spaces, puts names in Proper Case, makes the email lowercase, turns the phone into 10 digits only, and turns the state into a 2-letter code. Explain each formula in one sentence. I'll type them myself.
```
*Do this with the answer:* type each formula, fill it down, and compare 3 random cleaned rows against the originals. If the phone or state formula is long, the Find & Replace route from L1 Steps 4-5 does the same job.

**L2 Step 3 -> L1 Step 6.** No AI. You set the follow-up rule: what counts as a missing or broken email is a business decision.

**L2 Step 4 -> L1 Step 7.** AI.
```
My rule: two rows are the same customer only if their emails match after trimming and lowercasing. A blank email never matches anything. Here are the rows I think might be duplicates:
[PASTE: the suspect rows with their row numbers]
Under my rule, which rows are duplicates and which only look alike? For each set of duplicates, which row is the most complete?
```
*Do this with the answer:* apply the rule yourself before reading its answer, and keep the most complete row. The name-only pair stays and gets `review`.

**L2 Step 5 -> L1 Step 8.** AI.
```
Here are my counts and the changes I made:
[PASTE: before, merged, after, follow_up and review counts, and the list of rules applied]
Write a change log of 6 lines or fewer that a coworker could check. Use only my numbers.
```
*Do this with the answer:* check every number in the log against your sheet. Before - merged must equal after.

### Level 3: AI does most of it

**Delegation prompt.** It goes to an assistant that can open files and run code. In production that is `claude -p` in a fresh temp dir holding only `customers_raw.csv`, with tools limited to Read, Write, Edit and Python.
```
Attached is customers_raw.csv, a made-up customer list merged from two sign-up forms. Clean it and save customers_clean.csv:
- Trim extra spaces. Names in Proper Case. Emails lowercase. Phone numbers as 10 digits. States as 2-letter codes.
- Add follow_up = yes for rows with a missing email or an email without @.
- Two rows are the same customer only if their emails match after trimming and lowercasing. A blank email never matches. Keep the most complete row of each set.
- Don't merge rows that only share a name; add review = yes to them instead.
Then write changes.md: the row count before and after, every merge (which original rows went into which), every flag, and the rule behind each change, as numbered steps in the order you did them.
```

**Expected map:**

| What the AI should do | L1 step | What you look at to confirm |
|---|---|---|
| Counts rows before changing anything | 1 | Its "before" equals yours |
| Trims spaces | 2 | Spot-check 3 rows that had spaces |
| Fixes capitals and lowercases emails | 3 | Spot-check names that were ALL CAPS |
| Turns phones into 10 digits | 4 | Every phone is 10 digits (sort the column, or check LEN) |
| Turns states into 2-letter codes | 5 | The State filter shows only 2-letter codes |
| Flags missing and broken emails | 6 | The count of `follow_up = yes` equals yours |
| Merges by the email rule and leaves blank emails alone | 7 | Look up 3 merges in the raw file and apply the rule; both blank-email rows are still there; the name-only pair has `review = yes` and was not merged |
| Logs before, merged and after | 8 | Before - merged = after, and it matches your log |

**Why this keeps you employable.**
- **Fact:** BLS projects data entry keyers to shrink 25.5% from 2025 to 2035, while market research analysts and marketing specialists, who own customer lists, grow 7.0% (BLS AI exposure and projections XLSX, https://www.bls.gov/emp/ind-occ-matrix/ai-exposure-categories.xlsx, FETCHED).
- **So (our inference):** the work moves from typing the list to owning its rules, and this episode teaches the rules.

**Clips:**
1. Shape A, "Remove duplicates without losing your best rows" (L1 Steps 6-7: blanks never match; sort the complete row to the top).
2. Shape C, "What the AI did when I handed it a messy list" (the L3 map).

**Watch-outs:**
- The phone formula differs between Excel versions and Google Sheets. Find & Replace works everywhere, and it is the Level 1 route.
- Excel's Remove Duplicates treats blank cells as matching each other. Step 6 comes before Step 7 for that reason, and the narration should say so.

---

## 7. t04: Meeting notes into minutes and the follow-up email

**Title:** "Meeting minutes and the follow-up email: by hand, with AI, and letting AI do it". The query "meeting minutes with ai" is a suggestion (AC, MEASURED).

**Who it is for:**
- Secretaries and administrative assistants (excluding legal, medical and executive: 1,889.8k, -6.0%), executive assistants, and project management specialists (1,094.3k, +6.7%) (BLSX, FETCHED).
- Office managers, team leads, interns told to "take notes", and club secretaries.

**Deliverable:**
- One-page minutes: a header (meeting, date, attendees, purpose), the decisions, an action table (what, owner, due date, transcript line) and open questions.
- A follow-up email of 5 sentences or fewer that adds nothing beyond the minutes.

**Practice file (`episodes/t04/data/make_data.py`):** `transcript.txt`, a meeting of about 80 numbered lines.
- **The meeting:** five made-up people at a made-up company planning a customer open house. The header gives the meeting name, the date (a Tuesday) and the attendees.
- **It contains (all listed in the answer key):**
  - 3 final decisions. One of them changes mid-meeting: an early line picks venue A, and a later line switches to venue B.
  - 5 actions: 3 with a clear owner and date, 1 with "by this Friday" (convert it using the meeting date), and 1 with no owner ("someone should call the caterer"), which becomes an open question.
  - 2 open questions.

**Setup source card (l1-a):** "'Edit written materials' is the #1 thing people use Microsoft 365 Copilot Chat for". Counts et al., arXiv 2605.23958, 2026-05, FETCHED.

### Level 1: by hand (8 steps)
1. **Write the header:** meeting name, date, attendees (from the speaker labels) and purpose (from the opening lines).
2. **Mark every line in one pass:** D for a decision, A for an action, Q for an open question. Leave discussion unmarked.
3. **Write the decisions,** one sentence each, final version only. If a later line changes a decision, the later line wins. Note the line number.
4. **Fill the action table:** what, owner, due date and line, in the speaker's words. Convert "this Friday" to a date using the meeting date.
5. **Move anything without an owner or a date to Open questions.** Don't assign one yourself.
6. **Count check.** The number of D marks equals the rows in your decisions list, and the A marks equal the rows in your action table plus the actions moved to open questions.
7. **Lay out the minutes:** header, decisions, action table, open questions. One page.
8. **Write the follow-up email** in 5 sentences or fewer: purpose, decisions, actions with owners and dates, open questions and who will answer them, next meeting.

### Level 2: with AI (5 steps, 4 AI runs; you do L1 Steps 1 and 7 as in Level 1)

**L2 Step 1 -> L1 Step 2.** AI.
```
Here is a meeting transcript with numbered lines:
[PASTE: transcript.txt]
Label lines as Decision, Action, or Open question. Return only the line numbers under each label, nothing else. Don't summarize.
```
*Do this with the answer:* compare it with your own marks. Where you differ, reread the line and choose. Your list is the one you keep.

**L2 Step 2 -> L1 Step 3.** AI.
```
These lines from the meeting are about the venue:
[PASTE: the venue lines, with their numbers]
Which line holds the final decision, and why? Quote it.
```
*Do this with the answer:* read both lines yourself, then update your decisions list with the later one and its line number.

**L2 Step 3 -> L1 Steps 4-5.** AI.
```
Here are the action lines from the meeting:
[PASTE: action lines with their numbers]
The meeting was on [PASTE: meeting date]. Make a table: what, owner, due date, line number. Use only names and dates said in the meeting. If an owner or a date is missing, write MISSING. Show how you converted any relative date.
```
*Do this with the answer:*
- Check each owner and date against its line.
- Every MISSING goes to Open questions.
- Check the date conversion on a calendar.

**L2 Step 4 -> L1 Step 6.** No AI. You do the count check: your marks against your tables.

**L2 Step 5 -> L1 Step 8.** AI.
```
Here are my finished minutes:
[PASTE: your minutes]
Draft a follow-up email to the attendees in 5 sentences or fewer. Don't add anything that isn't in the minutes.
```
*Do this with the answer:* every name and date in the email must appear in your minutes. Then edit the wording so it sounds like you.

### Level 3: AI does most of it

**Delegation prompt.** It goes to a chat AI with the transcript attached. In production that is `claude -p` in a temp dir holding only `transcript.txt`, with tools limited to Read and Write.
```
Attached is transcript.txt: a made-up team meeting with numbered lines, held on [PASTE: meeting date]. Write minutes.md with: a header (meeting, date, attendees, purpose), the decisions, an action table (what, owner, due date, line number) and open questions. Then write followup_email.md, 5 sentences or fewer, to the attendees.
Rules: use only what was said. If someone changed a decision later, keep only the final one. If an action has no owner or no date, list it under open questions instead of filling it in. Put a transcript line number on every decision and action.
At the top of minutes.md, list the steps you took, in order.
```

**Expected map:**

| What the AI should do | L1 step | What you look at to confirm |
|---|---|---|
| Writes the header from the speaker labels and opening lines | 1 | Attendees match the transcript header |
| Sorts lines into decisions, actions and questions | 2 | Its step list says how it did this |
| Keeps only the final venue decision | 3 | Its line number is the later venue line |
| Builds the action table and converts "this Friday" | 4 | Open the transcript at 3 cited lines: each says what the table claims; check the date on a calendar |
| Puts the unowned action under open questions | 5 | The caterer item is not assigned to anyone |
| Covers every action | 6 | Its action and question counts equal yours |
| Lays out one page | 7 | The four sections are present |
| Writes a short email with nothing new in it | 8 | Every name and date in it is in the minutes |

**Why this keeps you employable.**
- **Fact:** BLS projects secretaries and administrative assistants (excluding legal, medical and executive) to shrink 6.0% from 2025 to 2035, while project management specialists, who run the same meetings, grow 6.7% (BLS XLSX, https://www.bls.gov/emp/ind-occ-matrix/ai-exposure-categories.xlsx, FETCHED).
- **So (our inference):** keeping the record of who decided what, and who owes what by when, is the part of meeting work that sits in the growing job.

**Clips:**
1. Shape A, "Turn any meeting into an action list: what, who, when, which line" (L1 Steps 4-6).
2. Shape B, "One prompt drafts the follow-up email without making anything up" (L2 Step 5).

**Watch-outs:**
- The renderer has no transcript or quote panel. Show transcript lines one at a time with `motion_text` ("Line 61, Priya: ..."), and show the action table as a 4-column `spreadsheet`.
- The transcript is fully synthetic. Never use a real meeting or a real transcript.

---

## 8. t05: Resume bullets and a tailored cover letter

**Title:** "Resume bullets and a cover letter for one job: by hand, with AI, and letting AI draft it". "Write a resume with ai" is a suggestion, and "cover letter" scores 33.6 on YouTube (AC, TRENDS, MEASURED).

**Who it is for:**
- Students, new grads, career changers, and anyone applying for an entry-level office, operations or analyst role.
- BLS projects 17,460.7k openings a year over 2025-35 (BLSX, MEASURED).
- The labor-market signal is at entry level: employment of 22-25-year-olds in the most AI-exposed jobs is about 19% below trend (CAN, FETCHED; descriptive, not causal).

**Deliverable:**
- 5 resume bullets, each verb + what + number + result and each traced to a line in the notes.
- A cover letter of 200 words or fewer that maps the posting's top 3 must-haves to 3 pieces of evidence and leaves a real gap as a gap.

**Practice files (`episodes/t05/data/make_data.py`):** a made-up student, disclosed as fictional.
- **`my_notes.md`, rough notes on three roles:**
  - a cafe shift lead for 18 months: trained new hires, rebuilt the opening checklist, handled the cash drawer;
  - treasurer of a student finance club: tracked the budget in Google Sheets and checked receipts monthly;
  - a class project that cleaned a survey dataset and presented findings.
- **Fluff to cut:** lines like "hard worker, team player".
- **A "Records" section** with the hard numbers the persona can cite: how many hires trained, minutes saved, the budget size, the number of survey responses.
- **`posting.md`:** a made-up "Operations Analyst Intern" posting at a made-up logistics company.
  - Must-haves: Excel (formulas, PivotTables), accuracy with data, clear written communication.
  - Nice-to-have: SQL. The notes contain no SQL, so that is an honest gap.
- **Answer key (by code):** the must-have list with quotes, the fact matched to each, the allowed numbers (every number in the notes), and the gap.

**Setup source card (l1-a):** "Algorithmic writing help on resumes got jobseekers hired 8% more often (~500k jobseekers)". Wiles, Munyikwa and Horton, NBER w30886, FETCHED.

### Level 1: by hand (8 steps)
1. **List the raw facts per role:** what you did, the tools, the numbers and the results. Use your notes and records only.
2. **Find the must-haves.** Underline the required items in the posting and pick the top 3: the ones listed first or repeated.
3. **Match each must-have** to your strongest fact, or write "gap".
4. **Write each bullet as verb + what + number + result.** Use only numbers you can show a record for.
5. **Order the bullets so must-have evidence comes first.** Cut the fluff.
6. **Letter, paragraph 1:** the role, and one specific reason taken from the posting.
7. **Letter, paragraphs 2 and 3:** three sentences, one per must-have, each pointing to one fact. Then a close and an ask. A gap stays out, or is named honestly as something you are learning.
8. **The interview test.** For each bullet, can you tell the story behind its number in 30 seconds? If not, rewrite it or cut it.

### Level 2: with AI (6 steps, 4 AI runs)

**L2 Step 1 -> L1 Step 1.** AI.
```
These are my notes about my jobs and activities:
[PASTE: my_notes.md, notes section only]
Ask me 5 questions that would help me find numbers and results I left out. Don't write any bullets.
```
*Do this with the answer:* answer only from records you can show (schedules, receipts, logs). In the video, the made-up student answers from the Records section. Never accept a number you can't back up.

**L2 Step 2 -> L1 Steps 2-3.** AI.
```
Here is a job posting:
[PASTE: posting.md]
And here are my facts:
[PASTE: your fact list from L1 Step 1]
List the posting's 3 most important must-haves, quoting the posting. For each, name my strongest matching fact, or write GAP if I don't have one.
```
*Do this with the answer:* find each quote in the posting, then decide each match yourself. A GAP stays a gap.

**L2 Step 3 -> L1 Step 4.** AI.
```
Here is my draft resume bullet:
[PASTE: one draft bullet]
Give me 3 tighter versions using only the facts in it. Don't add numbers or claims.
```
*Do this with the answer:* check each version against your fact list. Reject any version that adds a claim, then pick one or keep your own.

**L2 Step 4 -> L1 Steps 5-6.** No AI. Ordering the bullets and writing paragraph 1 are your calls.

**L2 Step 5 -> L1 Step 7.** AI.
```
Draft paragraph 2 of my cover letter: one sentence per must-have, each pointing to the fact I matched:
[PASTE: your match table]
Under 90 words. Nothing beyond these facts.
```
*Do this with the answer:* each sentence must map to one row of your match table. Rewrite it in your own voice.

**L2 Step 6 -> L1 Step 8.** No AI. The interview test is yours: say each bullet's story out loud.

### Level 3: AI does most of it

**Delegation prompt.** It goes to a chat AI with the two files attached. In production that is `claude -p` in a temp dir holding only the two files, with tools limited to Read and Write.
```
Attached: my_notes.md (my experience notes and records) and posting.md (a job posting). Write 5 resume bullets and a cover letter under 200 words for this posting.
Rules: use only facts and numbers that appear in my notes. Quote the posting when you name its must-haves. If a must-have has no evidence in my notes, say so; don't invent it.
Show your work first: the top 3 must-haves (quoted), the fact you matched to each (or GAP), and for each bullet, the line in my notes it came from.
```

**Expected map:**

| What the AI should do | L1 step | What you look at to confirm |
|---|---|---|
| Pulls facts from the notes | 1 | Each bullet cites a line in `my_notes.md` |
| Quotes the must-haves | 2 | Ctrl+F each quote in `posting.md` |
| Matches facts to must-haves, or marks GAP | 3 | Its matches equal yours; SQL is a GAP |
| Writes verb + what + number + result bullets | 4 | Ctrl+F every number in `my_notes.md` |
| Puts must-have evidence first | 5 | The first bullets map to the top must-haves |
| Opens the letter with the role and a reason from the posting | 6 | The reason is in the posting |
| Maps evidence in the letter and keeps the gap honest | 7 | No SQL claim; 3 sentences map to 3 matches |
| (The AI can't do this one for you) | 8 | You can tell each bullet's story in 30 s |

**Why this keeps you employable.**
- **Fact:** after AI writing tools arrived, employers on Freelancer.com stopped paying a premium for customized applications. In the authors' counterfactual, top-quintile workers are hired 19% less often (Galdin and Silbert, arXiv 2511.08785, https://arxiv.org/abs/2511.08785, FETCHED).
- **So (our inference):** a polished letter no longer sets you apart. Specific facts you can defend in an interview still do.

**Clips:**
1. Shape A, "Turn 'I worked at a cafe' into a resume bullet with a number" (L1 Step 4).
2. Shape C, "What the AI did with my notes and a job posting" (the L3 map).

**Watch-outs:**
- Never fake experience, and never invent a number.
- The persona is fictional, and no real person's resume is used.
- YouTube's sensitive-topic persona examples are medical, financial and legal (YPP, FETCHED); career advice is not among them.

---

## 9. Questions only Kenneth can answer

1. **Which AI appears on screen?**
   - Production records real runs with `claude -p` on claude-opus-5-5, so the on-screen tool is Claude.
   - The audience's work vocabulary is Copilot: 73% of "how to use copilot to ..." suggestions are work tasks, against 11% for ChatGPT (`learning-and-format.md` A2, MEASURED).
   - Showing Copilot needs real Copilot runs on an M365 account Kenneth controls, recorded by hand.
2. **Whose voice?** The options are the disclosed AI narrator (Gemini TTS via `make.mjs`) or Kenneth's or another human voice.
   - None of t01 to t05 is finance, legal or health advice, so the July 2026 persona rule is a lower risk here.
   - YPP is still enforced per channel (TC26, FETCHED).
3. **Drawn sheets or real screen recordings for Level 1?**
   - The renderer draws the spreadsheet; it does not capture Excel.
   - Real work on screen is the strongest originality signal in the YPP checklist (`learning-and-format.md` C3, inference).
   - It costs about 5 minutes of recorded Excel per episode, by Kenneth or a screen-capture lane Forge would have to build.
4. **Excel or Google Sheets as the default on screen?** The Level 2 prompts above say Excel. The PivotTable and Trim clicks differ in Sheets.
5. **Is the job-search episode (t05) on-brand for a skills-at-work channel?** If not, the swap is the sales prospect email (12.8), which adds the sales family.

Two Forge-side gaps also wait on Kenneth's priority call:
- a chart scene kind, so t01 can end on a chart;
- a document or quote panel, for the t02 policy and the t04 transcript.

---

## 10. Sources

| Key | Source | Status |
|---|---|---|
| BLSX | BLS, AI exposure categories and 2025-35 projections (XLSX) https://www.bls.gov/emp/ind-occ-matrix/ai-exposure-categories.xlsx ; page https://www.bls.gov/emp/publications/ai-exposure-categories.htm (modified 2026-08-27) | FETCHED; sums MEASURED |
| BLSF | BLS Table 1.12, factors affecting occupational utilization, 2025-35 https://www.bls.gov/emp/tables/factors-affecting-occupational-utilization.htm | FETCHED, but read through a summarizer: spot-check before quoting on screen |
| AEIJ / AEIT | Anthropic Economic Index, `labor_market_impacts/job_exposure.csv` and `task_penetration.csv` https://huggingface.co/datasets/Anthropic/EconomicIndex/tree/main/labor_market_impacts (2026-03) | MEASURED |
| MSD | Microsoft working-with-ai data (`iwa_metrics.csv`, `ai_applicability_scores.csv`) https://github.com/microsoft/working-with-ai | MEASURED |
| M365 | Counts et al., "AI in the enterprise: How people use M365 Copilot Chat", arXiv 2605.23958 https://arxiv.org/abs/2605.23958 (2026-05) | FETCHED |
| SSB | Microsoft Excel blog, "Building Agent Mode in Excel" https://techcommunity.microsoft.com/blog/excelblog/building-agent-mode-in-excel/4457320 (2025-09-29) | FETCHED |
| BIRD | BIRD text-to-SQL leaderboard https://bird-bench.github.io/ (read 2026-11-06) | FETCHED |
| BLR | Brynjolfsson, Li, Raymond, "Generative AI at Work", NBER w31161 https://www.nber.org/papers/w31161 | FETCHED |
| WMH | Wiles, Munyikwa, Horton, NBER w30886 https://www.nber.org/papers/w30886 | FETCHED |
| GS | Galdin and Silbert, "Making Talk Cheap", arXiv 2511.08785 https://arxiv.org/abs/2511.08785 (2025-11-11) | FETCHED |
| CAN | Brynjolfsson, Chandar, Chen, "Canaries in the Coal Mine?" https://digitaleconomy.stanford.edu/news/canariesaug26/ (2026-08-12) | FETCHED |
| TRENDS | Google Trends explore endpoints, US, 5 years weekly: `research/restart/data/learning-and-format/trends_sum.txt`, `trends_sum2.txt` | MEASURED 2026-11-06 |
| AC | YouTube autocomplete (suggestqueries.google.com, ds=yt): `research/restart/data/learning-and-format/strict.txt` | MEASURED 2026-11-06 |
| YPP | YouTube channel monetization policies https://support.google.com/youtube/answer/1311392 | FETCHED (excerpts) |
| TC26 | TechCrunch, 2026-07-20 https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/ | FETCHED |
| Scores | `research/restart/data/scripts/pick_scores.py` (this step) | MEASURED arithmetic on the inputs in section 1 |
