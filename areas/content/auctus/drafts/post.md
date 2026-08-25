$11,600 in vendor invoices paid twice or paid above the PO price, caught in a Q2 spot audit, months after the money was already gone.

They thought they had a vendor problem. They had a matching problem.

Three-way match, PO against receiving record against invoice, is supposed to catch this before payment, not after. It works fine at low volume, when one AP clerk can eyeball forty invoices a week. It breaks the moment volume climbs: the clerk starts matching invoice to PO and skipping the receiving record, because checking three documents per invoice doesn't scale to 400 a month. A vendor invoices for 500 units, the PO said 500, but the receiving record says 460 arrived. Nobody catches the 40-unit gap. Paid in full.

We built a matching agent that pulls the PO, the receiving record, and the invoice for every payment run and checks quantity and price line by line before anything gets approved. Anything outside a set variance threshold gets held with the exact mismatch flagged, not paid and flagged later. Everything inside the threshold clears automatically.

First full quarter running it: overpayment leakage on matched vendors went from $11,600 to $400, and that $400 was a legitimate price adjustment, not an error.

Reply "MATCH" and I'll send the spec: the variance-threshold logic, the hold-vs-pay rule, and the three-way reconciliation format.
