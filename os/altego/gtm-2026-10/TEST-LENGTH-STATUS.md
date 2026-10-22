# Test length vs accuracy: status, 2026-10-21

## Short answer
**No, the test has not gotten shorter.** The live intake is still 36 answers: 8 written prompts, 20 either/or dilemmas, 8 shadow items. The last timing on record is about 25 minutes (10-03). Nobody has re-timed the live build since.

What did change, and why length wasn't touched first:

| Date | Change | Live? |
|---|---|---|
| 10-08 | Birth data moved after the reveal (it was costing 6 of 15 starters) | Yes |
| 10-18 | Measured where people actually quit: **prompt 1**, not length. 5 of 11 left on the first question; everyone past prompt 2 finished all 37 screens | Finding |
| 10-18 | Easiest prompt first + "One honest sentence is enough" (cff68d6) | **Built, not deployed** (inside integ/beta-2026-10-20) |
| 10-18 | Removed the false "About 10 minutes" claim from the landing | Yes |

So the decision so far has been: fix the cold open, keep the length, because the length isn't where the data says people leave. That holds on n=11, which is thin.

## Accuracy: what we can claim, and what we can't

| Measure | Number | What it actually means |
|---|---|---|
| Synthetic benchmark, top-1 | 51.1% (100k runs, chance 8.3%) | Our scorer recovers the archetype we *built into* a synthetic user. It checks scoring consistency. **It is not evidence that the result is true for a real person.** |
| Chart-off top-1 | 54.2% (10.8k) | Same caveat |
| Secondary right | 21.5% | Same caveat; weak |
| Real-user fit check ("Did we get you right?") | **0 labels** | The only real-person truth signal we have, and it's empty |

Kenneth asked for "true", not "accurate". That's the right bar, and we haven't met it, for two reasons:
1. **Twelve archetypes is not a validated psychometric construct** the way the Big Five is. Nobody, us included, can honestly claim a 12-archetype test "predicts" a person. We can claim it is **reliable** (same person, same answer), **recognized** (people say "that's me"), and **anchored** (it agrees with a validated measure).
2. **We have zero human labels.**

## The plan to make it shorter AND defensibly true

**E-1 Adaptive stop (shorter, simulation first).** The scorer's margin is already calibrated (top-quartile margin = 91.5% correct in the benchmark). Rule: after the 8 prompts and the first K dilemmas, if the margin clears a threshold, offer "Your read is locked in. Finish early?" Simulate every K and threshold on the benchmark. **Ship only the shortest setting that loses ≤1 point of top-1 vs the full test.** Also ablate: drop each prompt and dilemma one at a time and rank them by the information they carry. Prompts are the slow part (free text), dilemmas are fast taps, so cutting a prompt saves far more time than cutting dilemmas. Owner: PRISM (benchmark.mjs), after a box restart (RAM was 1.0 GB today; the last 100k run died at 25k on low RAM). App code changes go through stark and ultron only after the sim passes.

**E-2 Truth signals (true, needs real people).**
- **Fit check:** already built and live. It needs finishers, which is the GTM.
- **Test-retest:** ask 10 finishers to retake after 14 days. Same primary? Target ≥70%.
- **Anchor:** add an optional 15-item Big Five short form (BFI-2-XS, about a minute) after the reveal for consenting users. Check that each archetype lands where it should on Big Five profiles. This needs a privacy.html update + ultron before it ships. Staged, not built.

**Decision rule:** a shortened test ships only if E-1 says ≤1pt loss in simulation **and** the first 20 real fit-check labels on the short version are no worse than on the long one.
