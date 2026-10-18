# Response-time report

Input: the newest `data/private/leads*.csv`, or `data/sample-leads.csv` if none (say which on line 1). Columns needed: `received_at`, `first_touch_at`, `owner`, `source`.

Write `reports/response-time-<YYYY-MM-DD>.md` with:

1. **Median minutes from `received_at` to `first_touch_at`**: overall, by `owner`, by `source`, and split into received during business hours vs after hours. Business hours come from AGENTS.md; if they're not there, use 8:00–18:00 Mon–Fri and say so.
2. **Leads never touched**: count and list of IDs.
3. **The 5 slowest touches**, with ID, owner and minutes.
4. **One sentence**: the single biggest delay pattern you see. It must point at a number in the tables above.

Rules:
- Do the arithmetic with code (write and run a small script). Don't do it in your head.
- Show the script's output, then the report.
- If a timestamp can't be parsed, list the row. Don't skip it silently.
- No advice beyond the one sentence.
