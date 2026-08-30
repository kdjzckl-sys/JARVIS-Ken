$21,900 in freight accessorial overcharges last year, all liftgate and residential-delivery fees billed on shipments that never used them, caught only when finance sampled invoices for the quarterly freight audit.

They thought they had a carrier-honesty problem. They had a fee-verification problem.

Every freight invoice carries accessorial charges, liftgate, redelivery, residential surcharge, that are supposed to get checked against the actual bill of lading and delivery scan. In practice that check happens quarterly, on a sample of invoices, months after the freight has already been paid. A carrier bills a residential surcharge on a commercial dock delivery, AP pays it because the invoice total is close to the freight budget line, and nobody is cross-referencing the BOL at the moment the invoice lands.

We built a freight-accessorial verification agent that checks every freight invoice against the BOL and delivery scan data at the moment it's entered, not at quarterly audit. Mismatches hold for approval before payment; invoices matching the delivery record release straight through.

Five months in: accessorial overcharges dropped from $21,900 to $1,650, and the $1,650 was two liftgate fees for actual heavy-freight deliveries a reviewer verified and approved, not misses.

Reply "BOL" and I'll send the spec: the invoice-to-BOL match logic, the hold-for-approval trigger, and the release format.
