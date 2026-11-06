# Ep 1 AI run (pass 2): raw record

**Recorded:** 2026-11-06 (local, ET). Prompt 1 sent 11:42:48, prompt 2 11:46:17, prompt 3 11:47:08.
**Model id (pinned):** `claude-sonnet-5-5` (the CLI reported `modelUsage` key `claude-sonnet-5-5`, provider firstParty).
**Harness:** Claude Code CLI 2.1.319, headless: `claude -p --model claude-sonnet-5-5 --tools "" --setting-sources local --output-format json`, prompt on stdin, run from the OS temp dir (`%TEMP%\ep1run`), no repo CLAUDE.md. Tools disabled (the model could not run code or open Excel). Prompts 2 and 3 used `--resume` on the same session id (`c78b767f-3016-4259-8e7f-be17468d1a93`), so it is one chat, as the script requires.
**Caveat:** the CLI reported about 529,000 input tokens on prompt 1, far more than the prompt itself. The source of that context was not investigated (Claude Code's own session context; project and user CLAUDE.md were not loaded by this setting). "Fresh chat, no prior context" on screen means no prior conversation; say "Claude Code, headless" if asked.
**Rule:** outputs below are verbatim from the CLI `result` field. Nothing edited or improved.
**Durations (added at judging, 2026-11-06, from `duration_ms` in `%TEMP%\ep1run\r1-r3.json`):** prompt 1 35.5 s, prompt 2 20.8 s, prompt 3 18.0 s; total 74.3 s, "about a minute and a quarter" in the wrap VO. `duration_api_ms` is cumulative across `--resume` (34.9 / 53.9 / 70.8 s), so summing it double-counts: that is where an earlier "two minutes forty" came from.

## What the sheet really returns (Excel 16.0 build 20527, COM, same data typed in; row 13 "North " with trailing space, A15 stored as text)

| Formula | Excel result |
|---|---|
| AI formula 1 (SUMPRODUCT/TRIM), as written | **2,627.50** (the reply said it returns 3,002.50) |
| AI's SUMIFS alternative with "North*" | **2,627.50** |
| Plain SUMIFS with "North" | 2,447.50 (the reply said 2,822.50) |
| Row count of the AI formula (SUMPRODUCT without the F factor) | 10 |
| COUNTIFS plain / with "North*" | 9 / 10 |
| `ISNUMBER(A15)` / `ISNUMBER(A14)` | FALSE / TRUE |
| AI fix formula (prompt 3 reply) | **3,002.50**, 11 rows |
| Variance of 2,627.50 vs 3,200 | -572.50, -17.9% |

Raw Excel output is in `ai-run-excel.txt` in this folder. Branch taken: **C** (a different error): the AI cleaned the trailing space but missed the text date, and stated a result (3,002.50) that the sheet does not return.

## Prompt 1 (verbatim, sent on stdin)

~~~text
I have a sales sheet in Excel. The data is in A1:F25, with headers in row 1. Columns: A Date, B Region, C Product, D Units, E Unit Price, F Revenue.

Date	Region	Product	Units	Unit Price	Revenue
2026-02-27	North	Widget	10	25.00	250.00
2026-02-28	South	Gadget	4	60.00	240.00
2026-03-02	North	Widget	12	25.00	300.00
2026-03-03	East	Gadget	6	60.00	360.00
2026-03-05	North	Cable	40	4.50	180.00
2026-03-06	West	Widget	8	25.00	200.00
2026-03-09	North	Gadget	5	60.00	300.00
2026-03-10	South	Cable	30	4.50	135.00
2026-03-12	North	Widget	20	25.00	500.00
2026-03-13	East	Widget	9	25.00	225.00
2026-03-16	North	Cable	25	4.50	112.50
2026-03-17	North 	Gadget	3	60.00	180.00
2026-03-18	West	Gadget	7	60.00	420.00
2026-03-19	North	Widget	15	25.00	375.00
2026-03-23	South	Widget	11	25.00	275.00
2026-03-24	North	Cable	50	4.50	225.00
2026-03-25	East	Cable	35	4.50	157.50
2026-03-26	North	Gadget	6	60.00	360.00
2026-03-27	West	Cable	20	4.50	90.00
2026-03-30	North	Widget	8	25.00	200.00
2026-03-31	North	Cable	60	4.50	270.00
2026-04-01	North	Widget	14	25.00	350.00
2026-04-02	South	Gadget	5	60.00	300.00
2026-04-03	North	Gadget	4	60.00	240.00

Write one Excel formula that returns the total Revenue for Region North in March 2026. Explain what each part does.
~~~

## Reply 1 (verbatim)

~~~text
**Formula:**

```excel
=SUMPRODUCT((TRIM(B2:B25)="North")*(A2:A25>=DATE(2026,3,1))*(A2:A25<DATE(2026,4,1))*F2:F25)
```

**Result: 3,002.50**

**What each part does**

- `TRIM(B2:B25)="North"` removes stray leading and trailing spaces from each region cell, then tests for "North". This matters because A13 (2026-03-17) contains `"North "` with a trailing space. A plain `SUMIFS(..., "North")` would skip that 180.00 row and return 2,822.50.
- `A2:A25>=DATE(2026,3,1)` is TRUE for dates on or after March 1, 2026.
- `A2:A25<DATE(2026,4,1)` is TRUE for dates before April 1, 2026. Using "before the first of next month" covers all of March without hard-coding 30 or 31 days.
- `*F2:F25` multiplies the three TRUE/FALSE tests together, so a row scores 1 only if all conditions hold, then multiplies by that row's Revenue. Rows that fail any test become 0.
- `SUMPRODUCT(...)` adds up those per-row results. It handles the array math without needing Ctrl+Shift+Enter.

**Assumptions and alternatives**

- Column A must hold real Excel dates, not text. If the dates are text, the comparisons won't work, and you would convert them first (for example with `DATEVALUE`).
- If you'd rather use SUMIFS, this version also catches the trailing-space row: `=SUMIFS(F2:F25,B2:B25,"North*",A2:A25,">="&DATE(2026,3,1),A2:A25,"<"&DATE(2026,4,1))`. The `*` wildcard would also match regions like "Northeast", but there are none in this data. The cleaner long-term fix is to remove the trailing space in B13.
~~~

## Prompt 2 (verbatim)

~~~text
The budget for North in March 2026 is 3200. My North March total is in H1 and the budget is in H2. Give me formulas for the variance in dollars and the variance as a percent of budget.
~~~

## Reply 2 (verbatim)

~~~text
With H1 = actual (3,002.50) and H2 = budget (3,200):

**Variance in dollars (actual minus budget):**
```excel
=H1-H2
```
Result: **-197.50** (North came in $197.50 under budget).

**Variance as a percent of budget:**
```excel
=(H1-H2)/H2
```
Result: **-6.17%**. Format the cell as Percentage (Ctrl+Shift+5), or wrap it with `ROUND(...,4)` if you want the value itself rounded.

**Optional safer version**, which avoids a #DIV/0! error if the budget is blank or zero:
```excel
=IF(H2=0,"",(H1-H2)/H2)
```

**Sign convention:** negative means actual is below budget. For revenue that is unfavorable, since sales fell short of target. If you prefer budget-minus-actual, flip the order to `=H2-H1`, but be consistent so the dollar and percent figures agree.
~~~

## Prompt 3 (verbatim). Changed from the pre-written script: that draft assumed the formula returned 2447.50 and the count was 9, which did not happen. This prompt states what Excel really returned (2627.50, 10 rows).

~~~text
Your formula returns 2627.50 in my sheet, not the 3002.50 you said it would. I counted 11 North rows in March by hand totaling 3002.50, and counting the rows your formula matches returns 10. Find which row the formula skips and why, then give me a formula that includes it.
~~~

## Reply 3 (verbatim)

~~~text
I can't see your actual sheet, so I can't tell you the cause for certain. The numbers do point to one row, though.

**Which row**

3,002.50 − 2,627.50 = **375.00**, and exactly one March North row has that revenue: **2026-03-19, North, Widget, 15 units** (row 15 if your data starts at A1). Your count of 10 matched rows fits, since that one row is the one dropped.

**Why it's skipped**

On the data you pasted, my formula does return 3,002.50. So something in your sheet differs from what I assumed, and either of these causes would drop this row:

1. **A15 holds a text date, not a real date.** This is the more likely cause. Excel treats text as greater than any number, so `A15>=DATE(2026,3,1)` is TRUE but `A15<DATE(2026,4,1)` is FALSE, and the row fails the date test.
2. **B15 has a non-breaking space (CHAR(160)) or another invisible character.** `TRIM` only strips normal spaces (CHAR(32)), so "North" + CHAR(160) never equals "North". This is common in pasted or web data.

Check which one it is:
- `=ISNUMBER(A15)` returns FALSE if the date is text.
- `=LEN(B15)` returns more than 5 if there's a hidden character, and `=CODE(RIGHT(B15))` returns 160 if it's a non-breaking space.

**Formula that handles both**

```excel
=SUMPRODUCT((TRIM(SUBSTITUTE(B2:B25,CHAR(160)," "))="North")*(--A2:A25>=DATE(2026,3,1))*(--A2:A25<DATE(2026,4,1))*F2:F25)
```

- `SUBSTITUTE(B2:B25,CHAR(160)," ")` turns non-breaking spaces into normal ones, so `TRIM` can then remove them.
- `--A2:A25` forces each date to a number. Real dates pass through unchanged, and text dates like `2026-03-19` are converted (ISO format works in all locales).

It should return **3,002.50**. If it still doesn't, tell me what `ISNUMBER(A15)` and `LEN(B15)` return and I'll narrow it down.

The cleaner long-term fix is to correct the source cells: convert the text dates to real dates (Data > Text to Columns > Finish works well) and clean the region column with `=TRIM(SUBSTITUTE(B2,CHAR(160)," "))`. Then the simpler formula or `SUMIFS` works reliably.
~~~
