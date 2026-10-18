# The Friday page

Inputs: every CSV in `data/private/` (or the `data/sample-*` files if that folder is empty; say which).

Write `reports/week-<YYYY>-W<week number>.md`. It is one page, with the same five numbers every week, in this order:

1. New leads this week (Mon–Sun), and last week.
2. Median minutes to first touch this week.
3. Quotes sent this week: count and dollars.
4. Quotes won this week: count and dollars.
5. Open quotes gone quiet (3+ days): count and dollars.

Under each number, write the source: file name, the column used, and the filter, for example "sample-quotes.csv, status=won, sent_on in week".

Rules:
- Compute with a script you write and run. Show the script output before the page.
- If a number can't be computed from the files, write "not in the data" and say what column is missing.
- At the bottom, one line: the number that moved most vs last week, and by how much.
