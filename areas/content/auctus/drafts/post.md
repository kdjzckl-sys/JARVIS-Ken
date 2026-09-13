Seven cores came back across the same parts counter in under four months, and every one sat in the return bin past the vendor's 60-day credit window before anyone filed the claim, and the return slip was stapled to the sale ticket every single time. $29,500 in core charges the company had already paid for went uncredited, sitting in a drawer nobody was checking against the invoice.

They thought they had a parts-inventory problem. They had a core-credit filing problem.

A core charge is refundable the moment the failed part comes back across the counter, whenever that is, day 3 or day 55, mid-shift, mid-invoice-cycle. But the check that actually happens runs at month-end AP reconciliation, when someone matches core charges paid against credits received, weeks after the vendor's 60-day window has already closed on half of them. Seven cores crossed that counter before reconciliation ever ran, and seven times nobody had a reason to log the return before racking the new part. That's not a return anyone missed once. It's a step nobody was running at all.

We built a core-return agent that logs every returned core against its vendor's return window the moment it crosses the counter, flags it before the credit deadline, and files the claim before the window closes.

One year in: unclaimed core-credit exposure dropped from $29,500 to $2,200. That $2,200 is one core the vendor correctly rejected because the returned part's serial number didn't match the original sale, not a window that slipped past uncredited.

Reply "CORE" and I'll walk you through the three pieces: the return-window tracker, the core-match validator, and the credit-claim filing, built so a core credit gets claimed the day the part comes back, not at month-end reconciliation.
