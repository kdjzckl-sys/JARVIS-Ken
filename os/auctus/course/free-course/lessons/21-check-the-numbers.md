# 21 · Check the numbers it gives you

**Module 8. Guardrails** · 9 min · Build: a verify step for any report · Metric: errors caught

## Cold open
"These models will give you a confident number that doesn't exist. Not often, but when it happens, it looks exactly like a real one. So no number goes in front of you, or your team, until it's been traced to a row."

## Talk track
- Three habits have run through this whole course:
  1. Arithmetic is done by a script, not by the model in its head.
  2. Every number names its source: file, column, filter.
  3. If it's not in the data, it says so.
- This lesson adds the backstop: a second pass that lists every number in a report, recomputes it from the files and marks it MATCH, MISMATCH or NO SOURCE.
- Treat NO SOURCE as wrong until proven otherwise, even when it looks plausible. Plausible is exactly the problem.
- Run it on anything a decision rides on: the Friday page, a quote total, a spend audit before you cancel something.

## On screen
1. Open last week's Friday page. Quietly change one number by hand.
2. Run the prompt on it.
3. It catches the MISMATCH and proposes the fix. Say "apply".

## The prompt
```
Follow the instructions in prompts/verify-numbers.md for reports/<file>
```

## What you should see
A table of every number with recomputed values, and the edited one flagged.

## When it goes wrong
- **It "verifies" by re-reading the report instead of the data.** The prompt says recompute with a script. Ask to see the script.
- **Dates are counted as numbers.** Fine. A wrong date in a report matters too.
- **Everything matches every week.** Good. Keep running it on anything you act on. It costs a minute.

## Close
Newsletter: The Bottleneck at auctussystemsops.com/newsletter. Free 20-minute call: auctussystemsops.com. Last lesson: cost, and what's next.
