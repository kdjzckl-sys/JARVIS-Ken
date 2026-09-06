$18,300 in telecom and utility overcharges got signed off on, invoice by invoice, for five months, because a promotional rate expired mid-contract and each bill still looked close enough to last month's to approve without a second look.

They thought they had a rising operating-cost problem. They had a rate-verification problem.

A telecom or utility invoice rarely just says "we raised your rate." The promo period ends, the plan reverts to standard pricing, a line item gets re-coded, or a second line gets billed on an account that was supposed to be cancelled, and the total creeps up in increments small enough that no single invoice trips a flag. Someone approves that total eight times running before anyone catches it, which is what makes it embarrassing and not just expensive. It only surfaces as a real number at the annual budget review, by which point six or eight invoices have already cleared at the wrong rate.

We built a rate-verification agent that checks every incoming invoice's line-item rate against the last contracted or last-verified rate the moment the invoice lands, before it's approved for payment, instead of waiting on a year-end spend review to catch the drift.

Four months in: overbilled charges dropped from $18,300 to $650, and that $650 is one documented tariff increase the utility filed and applied correctly, not a miss the agent let through.

Reply "RATE" and I'll send the spec: the rate-table match logic, the variance-flag threshold, and the pre-payment hold trigger.
