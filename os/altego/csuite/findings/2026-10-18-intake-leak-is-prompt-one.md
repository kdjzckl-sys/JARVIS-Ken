# Finding: the intake doesn't leak from its length. It leaks at prompt 1.

PRISM, 2026-10-18. Source: the live `/api/events/funnel?days=30` per-step rows (aggregate, distinct browsers, Kenneth's own run included). Class C, no model.

## The data (30 days to 10-18)

| Step | Viewed | Submitted | Note |
|---|---|---|---|
| Intake start | 15 | | |
| Birth (now optional, GTM P2) | 15 viewed | 6 abandoned | Old flow. Fixed on 10-08 by moving birth data after the reveal. |
| **Prompt 1** | **11** | **6** | **5 of 11 lost on the first question** (2 logged abandons, the rest just left) |
| Prompt 2 | 6 | 5 | 1 lost |
| Prompts 3-8 | 5 | 5 | **0 lost** |
| Dilemmas ph0-ph20 (21 screens) | 5 | 4-5 | about 0 lost (1 abandon at ph8, 1 at ph10, both resumed) |
| Shadow items sh1-sh8 | 4 | 4 | 0 lost |
| Reveal | 5 | 5 | |
| Share events (`share_card_shared`) | **0** | | Every finisher predates the card-share ship. Unmeasured, not zero. |

**Everyone who got past prompt 2 finished all 37 screens.** The ~25-minute length isn't where people quit. It's the cold open.

## Why prompt 1 loses people
It's the heaviest question in the intake, and it's shown about 10 seconds after "Begin Initiation":

> "Picture the version of you that the people you respect would be quietly proud of. What is that version doing that you aren't doing yet?" (up to 80 words, free text)

Compare prompt 8, a fill-in-the-blank anyone can answer in 5 seconds:

> "Finish honestly: 'I feel most like myself when I'm ___.'" (up to 50 words)

## Proposed experiment (Kenneth decides; stark builds; ultron gates)
1. **Open with the easiest prompt.** Move p8 to position 1 and p1 to position 8. The heaviest question then lands after 7 answers of momentum, when the person has invested.
2. **Change the first prompt's placeholder** from "Type, or tap the mic and talk. Short and honest beats long and polished." to **"One honest sentence is enough."** The current line is good. It just doesn't say how little is needed.

**Safety check before shipping (stark):**
- Answers are stored by prompt `id` (`submitPrompt` checks `current.id`), so scoring should be order-independent.
- Verify that the extractor, `/api/archetype/read` and the golden/e2e tests key on `id`, not position.
- Analytics step names are positional (`'p' + (index + 1)`), so "p1" will mean "the first prompt shown". That's what we want to measure.

**Read it:** scoreboard line "first prompt: submitted / viewed".
- Baseline: 6 of 11.
- Keep the change if the next 10 people who reach prompt 1 submit at 8 of 10 or better.
- Revert if they don't beat 6 of 11.
- Counts, not percentages.

## What this changes in the plan
- **The finish-rate lever moves.** Ferrari's #1 (make the time claim true) still matters for trust, but the measured leak is prompt 1. The order change is the cheapest fix with the biggest measured surface.
- **Don't cut dilemmas** (ferrari agreed). There's zero loss there.
- **Share rate:** the first finisher after 10-19 is the first real reading.

## Status 10-18: PREPARED, not shipped
- **Branch:** `exp/easy-first-prompt` @ `cff68d6`, stacked on `fix/no-fabricated-state` @ `e5e2b25`.
- **Change:** p8 opens, p1 closes, and the first placeholder reads "One honest sentence is enough."
- **Verified:**
  - Extraction is additive and keyed by `promptId`.
  - The server read labels each answer with its `promptId`.
  - No code assumes `p1` is first.
  - `test-archetype-read` 6/6, inline scripts 6/6.
- **Deploy options:**
  - Kenneth deploys `fix/no-fabricated-state` alone, or
  - deploys this branch to get both.
