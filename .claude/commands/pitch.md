---
description: The S&T outreach learning layer — score a cold message against the mass, check the ask against what that seat can actually do, and freeze the features so the lane can eventually learn. Class C, deterministic, no spend.
---

# /pitch [status | queue | templates | levels | freeze | learn | followups | check | score]

The measurement layer under S&T cold outreach. It answers one question — *is this
distinguishable from the 10,000 other student emails this person gets* — with
numbers rather than taste. Constitution: `os/career/outreach/README.md`.
Everything runs offline with no model call.

Owned by **career** OS. Pairs with `bin/network/st_line.py`, which owns the
pipeline; this owns the copy and the level model.

## Read first
1. `os/career/outreach/README.md` — in particular "The honest frame, first."
   **This lane has sent zero emails.** Nothing in the layer predicts a reply, and
   saying otherwise is the one failure mode that matters here.
2. `os/career/outreach/levels.json` → `measured_priors`. One dataset, direction
   usable, level not. Quote the caveat in the same breath as the number.

## Steps
1. **status** (default) — `py -3 cli.py status` in `os/career/outreach`. Report
   the queue against the work order. If the top of the work order is empty, lead
   with that: those are the seats that can change the channel.
2. **queue** — `py -3 cli.py queue`. Report MASS, boilerplate share, SIGNAL and
   the verdict per message, then the named fixes. Lead with **boilerplate
   share** — it is the number measured on Kenneth's own tape and it needs no
   external corpus to be true.
3. **templates** — `py -3 cli.py templates`. The ten level templates scored
   against the same gate the queue faces. If one fails, fix the template, never
   the threshold.
4. **levels** — `py -3 cli.py levels`. What each seat can actually do, in work
   order. Use this before arguing about wording: the ask is what fails first.
5. **freeze** — `py -3 cli.py freeze`. Snapshot the queue's features before a
   send. Idempotent per (id, body hash).
6. **learn** — `py -3 cli.py learn [--power]`. What the outcome ledger knows.
   With zero sends it prints zeros and explains why; do not editorialise that
   into a hedge.
7. **followups** — `py -3 cli.py followups`. What is due at +5 and +10 business
   days, and what has hit the two-follow-up cap. Record one with
   `py -3 cli.py followups --sent <id>`. **Report the CLOSED list as a result,
   not as a gap** — stopping at two is the finding, because the measured series
   (4.1% → 6.6% → 6.9%) shows the third follow-up returning nothing.
8. **check** — `py -3 cli.py check`. Lexicon citations plus the template gate.
9. **score** — `py -3 cli.py score <file> --level <seat>` for an ad-hoc draft.

## Rules
- **Never quote a reply rate this layer did not measure.** The published numbers
  (M&I 5–10%, Wall Street Prep 25–45%, alumni 40–60%) have no method or sample
  size attached. Saying "industry benchmarks suggest" is the exact move this
  layer exists to prevent.
- **The ask outranks the wording.** A beautifully written message that asks an MD
  for a referral fails, and no rewrite of the prose fixes it.
- **Boilerplate share before cliché count.** The cliché list is 17 rules from one
  research pass; the shared-5-gram number is a direct measurement.
- **Never fabricate an anchor.** A template slot left unfilled is a template, not
  a message — say so rather than inventing a plausible fact about the recipient.
- **Nothing sends.** Same hard rule as the rest of the career lane.
- If Kenneth asks to loosen a threshold to get a draft through, say no once and
  show the fix list instead. Both config files carry
  `ratified_by_kenneth: false`; changing a weight is his call, not an agent's.
