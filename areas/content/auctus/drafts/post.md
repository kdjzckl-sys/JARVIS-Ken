Nineteen employees left the company this year. Nineteen software seats didn't get cancelled with them.

The vendor's own admin console had the live seat count sitting there the entire time, nobody needed a new system to see it, and the console never got any harder to read. $31,400 in paid, unused SaaS seats sat on the books because nobody was checking that console against the employee roster.

They thought they had a churn problem. They had a seat-deprovisioning problem.

A seat goes dead the moment HR closes the offboarding ticket, whenever that is, day 1 or day 40, mid-renewal-cycle or not. But the check that actually happens runs at the vendor's annual true-up, when someone finally matches paid seats against the roster, up to eleven months after most of those seats went dead. Nineteen seats sat unused before that true-up ever ran, and nineteen times nobody had a reason to cross-check the console against the roster that same week. That's not a seat anyone missed once. It's a check nobody was running at all.

We built a seat-deprovisioning agent that checks the vendor's admin console against the active employee roster the moment an offboarding ticket closes, and flags the seat for cancellation before the next billing cycle.

One year in: unused paid seats dropped from $31,400 to $2,600. That $2,600 is three seats correctly held open under a 60-day rehire clause in the severance agreement, not seats anyone forgot.

Reply "SEAT" and I'll walk you through the three pieces: the offboarding-ticket trigger, the admin-console cross-check, and the cancellation window it fires inside, built so a dead seat gets cancelled the week someone leaves, not at the next annual true-up.
