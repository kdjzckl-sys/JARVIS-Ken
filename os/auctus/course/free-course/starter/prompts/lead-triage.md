# Lead triage: drafts only

Input: the newest CSV in `data/private/` whose name starts with `leads`. If there is none, use `data/sample-leads.csv` and say so on the first line of the output.

Write one file: `drafts/leads-<today's date YYYY-MM-DD>.md`. Send nothing. Do not touch any other file.

For each lead with status `new`:
1. **Priority**, one of:
   - **A**: named company, a specific job, or recurring work.
   - **B**: a specific job, no company.
   - **C**: vague or price-shopping.
2. **Why**: one line, quoting the words in their message that set the priority.
3. **Reply draft**, following "How we write" in AGENTS.md: under 120 words, answer what they asked, one question, one next step with a specific day and time. If they gave no email, write "PHONE ONLY: call script" and draft three lines to say on the phone instead.
4. **Missing**: anything a human must fill before sending (price, date, address). Put it in [brackets] inside the draft.

At the top of the file:
- a count of new leads by priority;
- leads older than 24 hours with no `first_touch_at`, listed first.

Rules: never invent a price, a date that's already booked, or a fact about the business that isn't in AGENTS.md or the CSV.
