Seven times, the same manager approved the same over-cap client-dinner receipt before the quarterly expense audit ever looked at it. By the time it did, $19,400 in reimbursements was already cleared and gone.

They thought they had a policy-compliance problem. They had an approval-timing problem.

The per-diem rule flags an over-cap receipt the moment it's submitted, right there in the line item, before any manager clicks approve. But nobody checks that flag then. The check runs at quarter-close, when finance reconciles the quarter's receipts against policy after the money is already out the door. Seven times, the same violation tripped the same flag and got approved anyway. That's a training problem, not a spending one: the same manager signed off on it seven times running, and the rule never got any less clear.

We built an expense-policy agent that reads every receipt against the per-diem rule at submission, before it reaches a manager's queue, and holds the over-cap ones instead of letting the pattern surface at quarter-close.

One quarter in: over-cap reimbursements dropped from $19,400 to $1,200. That $1,200 is one pre-approved exception for a client event legal had already cleared, not a miss the agent let through.

Reply "CAP" and I'll send you the fix: the rule engine, the submission-time hold, and the manager alert. It stops the approval before the money clears, not after the quarter closes.
