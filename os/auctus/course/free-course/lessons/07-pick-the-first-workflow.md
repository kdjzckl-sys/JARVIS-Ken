# 07 · Pick the first workflow

**Module 3. First workflow** · 7 min · Build: `reports/task-scorecard.md` with a winner · Metric: the winner's T or R baseline

## Cold open
"Your first automation should be boring. Frequent, low-risk, easy to check. The exciting idea goes third, after you trust the setup."

## Talk track
- The scorecard ranks your 10 tasks from lesson 01 on five things:
  - minutes a week;
  - whether it moves revenue;
  - whether the inputs are already in a file;
  - whether it needs a judgment call every time;
  - whether a mistake lands straight on a customer.
- The scoring is deliberately crude. It's there to stop you picking the fun one.
- Revenue tasks get a bonus, because an hour saved on revenue work is worth more than an hour saved on admin.
- Anything where a mistake goes straight to a customer gets a big penalty. That's why every workflow here writes drafts: the draft is the review step.
- For most owners, lead replies win. That's what we build in lesson 08. If yours is different, the same pattern works on it.

## On screen
1. Show `data/tasks.md` with my example rows.
2. Run the prompt.
3. Open `reports/task-scorecard.md` and read the winner.

## The prompt
```
Follow the instructions in prompts/task-scorecard.md
```

## What you should see
A sorted table, and under it one line naming the top task. Any row without minutes says "need a number" and scores 0. That's correct, not a bug.

## When it goes wrong
- **It invents minutes for blank rows.** Point at hard rule 2 and run it again. If it still invents them, add "Use only the numbers in data/tasks.md" to the top of the prompt file.
- **The winner is something you hate doing but that's rare.** Rare tasks score low on purpose. Put it on a list for later.

## Close
Newsletter: The Bottleneck at auctussystemsops.com/newsletter. Free 20-minute call: auctussystemsops.com. Next: building it.
