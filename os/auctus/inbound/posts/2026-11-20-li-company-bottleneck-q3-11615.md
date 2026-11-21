# LinkedIn (Auctus COMPANY page): The Bottleneck: Real Estate, "The $11,615"

Written 2026-11-20 by TORQUE on Kenneth's "post the bottleneck: real estate on my company page and i'll repost it on my main".
Company voice (no "I"), modeled on os/auctus/content/2026-10-13-linkedin-issue-07-company.md.

- **Asset id:** `li-company-bottleneck-q3-11615`
- **Why not the Issue 11 post as written:** its headline is MBA Q2 2026 ($10,936 cost, $973 kept). MBA released Q3 2026 on 2026-11-17, so Q2 is no longer the current number. This post leads with Q3 and sends readers to Issue 11 for the method, which is unchanged.
- **Figures (checked 11-20 in two independent reports of the MBA release, both dated 2026-11-17):** HousingWire (Sarah Wolak): production revenue $11,585 per loan, expenses $11,615, a $30 pretax production loss for IMBs and bank mortgage subsidiaries. Scotsman Guide: "lenders lost an average of $30 on each loan originated in the third quarter, a swing from a net production profit of $973 per loan in the second quarter." mba.org itself was not read (it refuses automated fetches; not worked around).
  - https://www.housingwire.com/articles/imbs-30-loan-loss-mba/
  - https://www.scotsmanguide.com/news/independent-mortgage-banks-slipped-into-the-red-during-the-third-quarter/
- **Denominator line** is carried over from Issue 11, which TORQUE verified against MBA's method on 10-07.

### POST (company page)

The Bottleneck: Real Estate. The $11,615.

Independent mortgage banks lost an average of $30 on every loan they made in the third quarter.

That is the Mortgage Bankers Association's Q3 2026 number, reported November 17. Production cost rose to $11,615 per loan. Revenue fell to $11,585. One quarter earlier, the same group kept $973 a loan.

Read the denominator before quoting either figure. MBA divides total production cost by loans that closed. Every file that withdrew after a processor spent two weeks on it sits in the cost and nowhere in the count. The funded loan pays for the ones that died.

A lender does not set rates or loan balances. It does set how many hours go into each file: conditions after submission, documents asked for twice, calls asking where the file stands.

Issue 11 lays out how to count those hours on your own last twenty closed files. Link in the first comment.

### FIRST COMMENT

The method, with every source linked: https://auctussystemsops.com/newsletter/the-10936?utm_source=linkedin-company&utm_medium=post&utm_campaign=li-company-bottleneck-q3-11615

### LOG AFTER POSTING

Not yet in os/auctus/inbound/queue.jsonl. Log it by hand in assets.jsonl via `python os/auctus/inbound/inbound.py asset` (or tell TORQUE the post URL and it logs it).
