A finance manager approved the same employee's over-cap client-dinner receipts seven times before the quarterly expense audit ever looked at them, and by then, $19,400 in reimbursements had already cleared and closed out.

They thought they had a policy-compliance problem. They had an approval-timing problem.

The per-diem rule flags an over-cap receipt the moment it's submitted, right there in the expense line item, before any manager clicks approve. But the check that would catch it doesn't run then. It runs at quarter-close, when someone in finance reconciles the quarter's receipts against policy after the money is already gone. Seven times, the same violation tripped the same flag and got approved anyway, which is what makes this a training problem and not just a spending one: the same manager signed off on it seven times running, and the rule never got any less clear.

We built an expense-policy agent that reads every receipt against the per-diem rule at submission, before it reaches a manager's queue, and holds the over-cap ones for a second look instead of surfacing the pattern at quarter-close.

One quarter in: over-cap reimbursements dropped from $19,400 to $1,200, and that $1,200 is one pre-approved exception for a client event legal had already cleared, not a miss the agent let through.

Reply "CAP" and I'll send the spec: the per-diem rule engine, the submission-time hold trigger, and the manager-notification template, so the flag stops the approval before it clears, not after the quarter closes.
