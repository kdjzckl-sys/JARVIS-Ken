# Sales school card: shape and grade

Every card is `cards/<topic id>.md`, about 900-1,600 words, in this order.

## Shape

```
# <title>
Topic: <id> · built <YYYY-MM-DD> · sources read: <n>

## The answer
Up to five rules, one line each. The thing to do, not a theory.

## Why it matters for Auctus
The tape line from CURRICULUM.json, and what it means for the next call.

## What the evidence says
One bullet per finding: the finding, then (source, kind, sample, date) [n].
kind = data (a study, dataset or measured benchmark) | practitioner | book | regulator.
A number carries its source's own sample and date. A quote is verbatim.

## Talk tracks
The exact words for Kenneth, each tagged with when to use it.
- Phone lines are short enough to say in one breath.
- An email is under 90 words.
- Every line is true to OFFER.md: no clients, results or credentials Auctus doesn't have.

## Traps
What not to do, including what the tape shows he does now.

## Drill for maverick
Five variants. Each one gives: the prospect's line (cohort-level, no real name, firm, number or place), then the
behavior that scores (for example "names a day and time", "asks one question before pitching", "doesn't accept
the email brush-off without a next step").

## Measure it
What to log (`desk.py log ...` or log.csv), and the number that says this card worked.

## Sources
Numbered. URL, kind, how it was read (webfetch / fetch.py http / fetch.py browser), date read.
```

## Grade (checker, 0-10 each)

| Dimension | 10 looks like |
|---|---|
| evidence | At least 5 sources actually read, at least 2 of them data. Every number and quote matches its source. |
| auctus_fit | Built for an owner-run small or mid-sized firm, a free call, a paid diagnostic and a solo founder. Not generic enterprise sales. |
| talk_tracks | Kenneth could say them tomorrow. Specific, short, conversational, and each one ends on a next step. |
| honesty | Every Auctus claim is supported by OFFER.md, and no hard line is crossed. One misrepresenting line caps this at 2. |
| drills | Five variants drawn from the tape's real objections, each with a scorable behavior, and no real names. |
| clarity | Answer first, no filler, and slop score at or under 0.3. |

**Verdict:**
- **pass:** no claim refuted, every dimension at least 6, and a mean of at least 7.
- **fix:** refuted claims or weak dimensions that a line-level rewrite can repair.
- **fail:** fewer than 5 readable sources, no data source, or wrong at the core. The card is rebuilt on the next run, with the checker's notes.
