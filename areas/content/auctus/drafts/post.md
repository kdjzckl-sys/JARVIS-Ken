$19,200 in sales tax assessed on exempt customers last year, because the exemption certificate had expired eleven months before the invoice went out.

They thought they had a compliance problem. They had a certificate-expiration problem.

A customer submits a resale or exemption certificate once, it gets filed, and the account is flagged "exempt" for good. The certificate itself has an expiration date, some states require renewal every one to three years, but nothing re-checks that date against the invoice being cut. The state audit does, three years later, and every invoice billed exempt against a lapsed certificate becomes unremitted tax plus penalty, all at once, on a filing nobody's looked at since it was scanned in.

We built a certificate-verification agent that checks the exemption certificate's expiration date against the invoice date at the moment the invoice is cut, not at audit. Invoices against an expired certificate hold for a tax-code correction before they go out; invoices against a valid certificate release straight through.

Four months in: audit-exposed invoices dropped from $19,200 to $1,100, and the $1,100 was one customer whose renewal certificate was sitting in the state's filing queue with a stamped receipt to prove it, not a miss.

Reply "CERT" and I'll send the spec: the certificate-to-invoice match logic, the hold-for-correction trigger, and the release format.
