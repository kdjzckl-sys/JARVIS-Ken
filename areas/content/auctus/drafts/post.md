$31,600 in freight loss and damage went unclaimed over six months because the carrier's claim window closes 30 days after delivery, and nobody was checking that calendar against the receiving report.

They thought they had a receiving-accuracy problem. They had a claim-deadline problem.

A shortage or damage gets noted on the bill of lading the moment the truck leaves, right at the dock, by whoever signs for the delivery. That's the only time it's cheap to catch. But the claim itself doesn't get filed then. It gets filed whenever AP or logistics gets around to reconciling receiving exceptions against freight invoices, which for most teams is a monthly or quarterly pass. The same shortage code shows up on the receiving report eleven times before anyone cross-references it against the carrier's 30-day window, and by the time it does, the window closed weeks ago and the claim is dead on arrival regardless of merit.

We built a freight-claim agent that reads every receiving exception the day it's logged, checks it against the specific carrier's filing deadline, and opens the claim before that window closes, instead of surfacing the damage during the next logistics review.

Five months in: unclaimed freight losses dropped from $31,600 to $2,100, and that $2,100 is one claim currently under active dispute with the carrier, not a miss the agent let through.

Reply "CLAIM" and I'll send the spec: the shortage-code trigger, the carrier deadline table, and the auto-filed claim template.
