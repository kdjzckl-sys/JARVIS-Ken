$14,300 in vendor overcharges last year, all from contracted rates that quietly went up and nobody caught until the annual spend review.

They thought they had a vendor-negotiation problem. They had a rate-verification problem.

Every recurring vendor invoice is supposed to get checked against the signed contract rate. In practice, that check happens once a year, at the spend review, months after the higher rate has already been paid a dozen times. A vendor raises its price 6% at renewal, bakes it into the next invoice with no separate notice, and AP pays it because the invoice matches the PO and the historical amount looks close enough, nobody's cross-referencing the actual contract line at the moment the bill lands.

We built a rate-verification agent that checks every recurring invoice against the contracted rate at the moment it's entered, not at annual review. Mismatches hold for approval before payment; invoices at the contracted rate release straight through.

Four months in: overcharges dropped from $14,300 to $890, and the $890 was one approved rate increase a reviewer had actually signed off on, not a miss.

Reply "RATE" and I'll send the spec: the contract-match logic, the hold-for-approval trigger, and the release format.
