Six purchase orders crossed the same vendor's rebate threshold before anyone added the running total against it, and the number had been sitting in plain sight on the rate sheet the whole time. By the time finance caught up, $41,000 in rebate dollars the company had already earned and already invoiced had aged past the vendor's 90-day claim window.

They thought they had a purchasing-discipline problem. They had a volume-tracking problem.

A rebate tier clears the moment cumulative volume crosses it, whenever the sixth order lands or the sixtieth, mid-quarter, mid-invoice-cycle. But the check runs at annual rebate reconciliation, when finance matches invoices against tier levels months after the claim window on most of those orders has already closed. Six orders crossed that line before reconciliation ever ran, and six times nobody had a reason to look past the current invoice at the running total. That's not a threshold anyone missed once. It's a check nobody was running at all.

We built a rebate-tier agent that tracks cumulative purchase volume against every vendor's tier schedule daily, flags the day a threshold clears, and files the claim before the vendor's window closes.

One year in: unclaimed rebate exposure dropped from $41,000 to $3,100. That $3,100 is one vendor whose rate sheet changed mid-year without notice, a discrepancy the agent flagged and reconciled by hand, not a threshold that slipped past unclaimed.

Reply "TIER" and I'll walk you through the three pieces: the cumulative-volume tracker, the threshold-clear alert, and the claim-window filing, built so a rebate tier gets claimed the day it clears, not at annual reconciliation.
