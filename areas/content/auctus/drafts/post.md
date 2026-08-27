$27,800 in vendor overpayments last year, all the same invoice entered and approved twice, months apart.

They thought they had a fraud problem. They had a payment-timing problem.

Every new AP invoice is supposed to get checked against invoices already paid before it's queued. In practice, that check runs once a month, at reconciliation, after the check has already cleared. A vendor resubmits an invoice with a new PDF and a slightly different invoice number (same PO, same amount, same date range), the AP clerk keys it in as new because nothing at entry time flags the match, and it gets approved and paid before month-end ever looks at it.

We built a duplicate-payment agent that fingerprints every new invoice (vendor, PO, amount, date window) against paid and open invoices at the moment it's entered, not at month-end audit. Matches hold for review before they queue for payment; clean invoices release straight through.

Five months in: duplicate payments dropped from $27,800 to $1,900, and the $1,900 was one legitimate re-bill a reviewer correctly approved, not a miss.

Reply "DUPE" and I'll send the spec: the fingerprint-match logic, the hold-for-review trigger, and the release format.
