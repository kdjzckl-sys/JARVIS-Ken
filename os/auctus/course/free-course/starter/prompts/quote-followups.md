# Quote follow-up drafts

Input: the newest `data/private/quotes*.csv`, or `data/sample-quotes.csv` if none (say which on line 1).

Today's date: use the system date. Find every quote with status `open` and `last_contact_on` 3 or more days ago.

Write `drafts/followups-<YYYY-MM-DD>.md`. For each quote:
- Header: client, amount, days since last contact.
- A follow-up draft in the voice from AGENTS.md, under 90 words. Mention one specific detail from `notes` so it's clearly about their job. End with one easy yes/no question. No discounts, no pressure lines, no "just checking in".
- If `notes` mentions an open question (for example "asked about response SLA"), answer it only if AGENTS.md has the answer. Otherwise put [ANSWER NEEDED: …] in the draft.

Sort by amount, largest first. At the top, write the total dollar value of open quotes that have gone quiet.

Send nothing.
