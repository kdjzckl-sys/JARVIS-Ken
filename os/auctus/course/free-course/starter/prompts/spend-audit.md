# Spend audit

Input: the newest `data/private/spend*.csv` (a card or bank export), or `data/sample-spend.csv` if none (say which).

Write `reports/spend-audit-<YYYY-MM-DD>.md` with one table, one row per vendor:

| Vendor | Charges seen | Latest monthly amount | Change vs previous charge | Cards used | Flag |

Flags:
- **PRICE UP**: the latest charge is higher than the one before.
- **DUPLICATE**: the same vendor is charged on two cards, or for two plans, in the same month.
- **CHECK SEATS**: the description mentions seats; list the seat count so I can check it against headcount.
- **ANNUAL?**: the description mentions annual billing; I may be overpaying monthly.

Under the table:
- the total monthly software spend;
- the dollars per month attached to any flag.

Rules:
- Compute with a script you write and run.
- Don't recommend cancelling anything. Flags only; I decide.
- Don't guess what a vendor is. If the description is unclear, flag it "UNKNOWN".
