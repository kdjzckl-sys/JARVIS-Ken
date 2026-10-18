# 16 · The Friday page

**Module 6. Weekly numbers** · 10 min · Build: `reports/week-YYYY-WNN.md` · Metric: T, minutes to assemble

## Cold open
"Five numbers. Same five, same order, every Friday. If you can't get them in two minutes, you won't look at them, and if you don't look at them, nothing in this course matters."

## Talk track
- The five:
  - new leads;
  - median minutes to first touch;
  - quotes sent (count and dollars);
  - quotes won (count and dollars);
  - open quotes gone quiet.
- Each one is computed by a script from your exports, and under each number the page names exactly where it came from: which file, which column, which filter. That line is what lets you trust the page without redoing it.
- If a number can't be computed, the page says "not in the data" and names the missing column. That's a to-do for your CRM setup, not a reason to guess.
- The last line names the number that moved most since last week. That's where your Friday attention goes.

## On screen
1. Run the prompt on the samples.
2. Show the script output, then the page.
3. Point at a source line under one number. Open the CSV and check it by hand once, on camera.

## The prompt
```
Follow the instructions in prompts/friday-page.md
```

## What you should see
One page with five numbers and five source lines. On the samples, "last week" is thin, so some comparisons may say "not in the data". That's expected.

## When it goes wrong
- **Numbers with no source line.** Run lesson 21's verify prompt on the page before you trust it.
- **The week boundaries are off.** It used a different week start. Say "weeks run Monday to Sunday" in `AGENTS.md`.
- **You want a chart.** Add it later. Get the five numbers right for four Fridays first.

## Close
Run it four Fridays in a row before changing anything. Newsletter: The Bottleneck at auctussystemsops.com/newsletter. Free 20-minute call: auctussystemsops.com. Next: finding money that leaves quietly.
