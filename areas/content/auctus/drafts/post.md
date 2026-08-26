$34,200 in bad debt written off last year, all from customers who were already over their credit limit when the order shipped.

They thought they had a bad-debt problem. They had a credit-hold problem.

Every order is supposed to check against the customer's credit limit before it ships. In practice, sales reps override the hold with an email to accounting: "ship it, they're good for it." At ten orders a week, someone reads every email. At sixty, reps start shipping first and looping accounting in after, because waiting on a reply costs the deal more than the risk feels worth. By the time AR runs the aging report, the customer is $12,000 past limit and 90 days out.

We built a credit-hold agent that checks the customer's open AR balance against their approved limit at the moment the order is placed, not at month-end reconciliation. Orders inside the limit release automatically. Orders outside it hold and route to whoever owns that account for a yes or no, logged, before the warehouse touches it.

Six months in: write-offs on held accounts dropped from $34,200 to $2,100, and the $2,100 was one approved override that went bad, not a hold that got skipped.

Reply "HOLD" and I'll send the spec: the credit-limit check logic, the auto-hold trigger, and the approval-release format.
