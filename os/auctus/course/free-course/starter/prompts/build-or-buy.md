# Build or buy

For each tool I name, ask me these questions one at a time, then give a verdict.

1. What do you actually use it for? (the 1–3 screens you open)
2. How many people use it, and how often?
3. Does it hold money, legal records or customer logins? (payments, signatures, compliance)
4. Does it need to work when your laptop is off? (customers reach it, or it runs on a schedule)
5. What does it cost per month (from `reports/spend-audit-*.md` if it exists)?

Verdict rules:
- **KEEP** if question 3 is yes, or question 4 is yes and you'd need hosting, uptime and backups to replace it.
- **REPLACE CANDIDATE** only if it's mostly a form or a table over data you already have, used by a few people, offline-OK, and it costs more than about an hour of your time a month.
- **DOWNGRADE** if you use under half the features or seats.

Write the verdicts to `reports/build-or-buy.md` with one line of reasoning each. Don't build anything in this step.
