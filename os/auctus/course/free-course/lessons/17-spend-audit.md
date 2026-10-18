# 17 · Spend audit

**Module 6. Weekly numbers** · 10 min · Build: `reports/spend-audit-YYYY-MM-DD.md` · Metric: C, dollars a month flagged

## Cold open
"Nobody signs up for a price increase. It just shows up on the card one month. Here's every vendor you pay, with the quiet changes flagged."

## Talk track
- Export two or three months of card or bank transactions as CSV into `data/private/`.
- The audit builds one row per vendor and flags four things:
  - **price up** since the last charge;
  - **duplicates**: the same tool on two cards, or two plans;
  - **seats** to check against your headcount;
  - **annual plans** you might be paying monthly for.
- It flags and doesn't recommend. Cancelling is your call, because only you know whether the second design seat is the intern's.
- The total at the bottom is dollars a month attached to a flag. It's not "savings" until you act on it.

## On screen
1. Run the prompt on `data/sample-spend.csv`.
2. Walk through the flags the sample is built to show:
   - the CRM going from $330 to $385;
   - the design tool billed on two cards;
   - the survey tool on "annual billed monthly";
   - seat counts to check.
3. Then run it on your own export (blurred).

## The prompt
```
Follow the instructions in prompts/spend-audit.md
```

## What you should see
A vendor table with PRICE UP, DUPLICATE, CHECK SEATS and ANNUAL? flags, the monthly software total, and the flagged dollars.

## When it goes wrong
- **Vendor names vary** ("CRM Example Inc" vs "CRMEXAMPLE*INC"). Ask it to group by a cleaned name and show you the mapping before it builds the table.
- **It recommends cancelling.** The prompt says flags only. Point at that line and run it again.
- **Refunds show as charges.** Check the sign convention in your bank's export and tell it which way round it is.

## Close
Act on one flag this week and write down the dollars. Newsletter: The Bottleneck at auctussystemsops.com/newsletter. Free 20-minute call: auctussystemsops.com. Next module: building one small tool, or deciding not to.
