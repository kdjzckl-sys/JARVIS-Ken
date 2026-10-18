# 13 · Measure response time

**Module 5. Revenue workflows** · 11 min · Build: `reports/response-time-YYYY-MM-DD.md` · Metric: R, median minutes to first touch

## Cold open
"Ask any owner how fast they answer a new lead and they'll say 'pretty fast'. Then you look at the timestamps. This lesson gets you the real number in about two minutes."

## Talk track
- Speed to first touch is one of the few things you fully control that moves revenue. Measure yours, change one thing, then measure again.
- You need two timestamps per lead: when it arrived, and when someone first answered. Most CRMs export both. If yours doesn't log first touch, start today. Even a column you fill in by hand works.
- We look at the median, not the average, so one lead that waited a week doesn't distort everything.
- We split it a few ways: per person, per lead source, and daytime against after hours. The split usually tells you more than the total. Often the problem is one channel or one evening, not the whole team.
- The arithmetic is done by a script the agent writes and runs, not by the model in its head. Models are bad at arithmetic. Code isn't.

## On screen
1. Run the prompt on the sample.
2. Show the script it wrote, then its output.
3. Read the report. On the sample, two leads show up as never touched: L-004 and L-012.
4. Run it again on your own export from `data/private/`.

## The prompt
```
Follow the instructions in prompts/response-time.md
```

## What you should see
Medians split the ways described above; the never-touched list; the five slowest; one sentence pointing at a number. Numbers on the sample are practice only. Yours are the ones that count.

## When it goes wrong
- **It gives numbers without showing a script.** Say "show me the script and its output". If the numbers change when it does, the first set was made up. That's exactly why the rule exists.
- **Timestamps don't parse.** Different formats in one column. It should list the rows; fix the export setting rather than the file.
- **Your CRM only has "date", no time.** You can't measure minutes from that. Switch to the export that includes times, or log it by hand for two weeks.

## Close
Put your median in the baselines table in `AGENTS.md`. Newsletter: The Bottleneck at auctussystemsops.com/newsletter. Free 20-minute call: auctussystemsops.com. Next: quotes that went quiet.
