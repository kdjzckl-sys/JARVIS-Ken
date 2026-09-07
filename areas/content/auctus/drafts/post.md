A dock worker flagged the same shortage code eleven times before anyone realized it was sitting inside a carrier's 30-day claim window the whole time, and by month six, $31,600 in freight losses had quietly expired unclaimed.

They thought they had a receiving-accuracy problem. They had a claim-deadline problem.

A shortage or damage gets noted on the bill of lading the moment the truck leaves, right at the dock, by whoever signs for the delivery. That's the only time it's cheap to catch. But the claim itself doesn't get filed then. It gets filed whenever AP or logistics gets around to reconciling receiving exceptions against freight invoices, which for most teams is a monthly or quarterly pass. Eleven times, the same shortage code sat flagged on the receiving report while its clock ran out unnoticed, which is what makes this a competence problem and not just an expensive one: the evidence was logged correctly every time, and the deadline still won.

We built a freight-claim agent that reads every receiving exception the day it's logged, checks it against the specific carrier's filing deadline, and opens the claim before that window closes, instead of surfacing the damage during the next logistics review.

Five months in: unclaimed freight losses dropped from $31,600 to $2,100, and that $2,100 is one claim currently under active dispute with the carrier, not a miss the agent let through.

Reply "CLAIM" and I'll send the spec: the shortage-code trigger, the carrier deadline table, and the auto-filed claim template, so the clock stops running the moment the dock flags it, not the moment someone finally reads the report.
