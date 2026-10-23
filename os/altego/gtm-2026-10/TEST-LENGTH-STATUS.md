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

## E-1 result (2026-10-22): early stop passes; the bigger problem is real-language accuracy

Run: `node os/altego/benchmark/earlystop.mjs 20 2` (bank 1) and `BANK=2 ...` (held-out bank, written blind to the engine's keyword lists). Live code (295e907), live no-birth path, 10,560 signal users per bank, 0 errors. Runs: os/altego/benchmark/runs-earlystop/.

**Stopping after K quick picks (all 8 written prompts kept):**

| K | Bank 1 top-1 | Held-out top-1 | Held-out: same result as full test |
|---|---|---|---|
| 0 | 44.9% | 20.8% | 68.9% |
| 8 | 52.5% | 33.1% | 86.7% |
| 12 | 53.2% | 34.2% | 91.0% |
| 16 | 53.7% | 35.3% | 94.1% |
| 20 (today) | 53.8% | 35.8% | 100% |

**Adaptive stop** (check at 8 / 12 / 16, stop when the leader's margin ≥ θ; θ chosen on bank 1, reported on the held-out bank):

| θ | Bank 1 top-1 / same-as-full / picks | Held-out top-1 / same-as-full / picks |
|---|---|---|
| 0.3 | 53.5% / 98.0% / 10.4 | 35.6% / 98.8% / 12.3 |
| **0.4 (recommended)** | **53.5% / 98.8% / 11.2** | **35.7% / 99.4% / 13.2** |
| 0.5 | 53.6% / 99.3% / 12.0 | 35.8% / 99.7% / 14.1 |

**Verdict on shorter:** θ = 0.4 passes the ≤1pt rule on both banks (loss 0.3pt / 0.1pt) and gives the same result as the full test for ~99% of people, while skipping 7-9 of the 20 quick picks. Ship it as W6 ("Your read is locked in. See it now"). Caveat: quick picks are the fast part. The 8 written prompts are where the time goes, and this doesn't touch them, so the time saved is real but modest. Shadow items (8) are separate and unaffected.

**Promise check** (the panel says "finishing the rest rarely changes the result", so it was checked for everyone, not just signal users). At θ = 0.4: same result as the full test for 98.8% / 99.4% of all users, and 99.2% / 100% of no-signal users (their result is the engine's default either way). Offered to 76% / 59% of all users.

**Built:** W6 on Alt.-Ego- `feat/early-stop-2026-10-22` @ d028c8c (checkpoints 8/12/16, θ = 0.4, "Your read is locked in", See it now / Keep going; declining once never asks again; the probe restores every ENGINE key). Tests: early-stop.mjs 10/10, guest-flow 25/25, e2e chromium + webkit pass. Not deployed: Kenneth's call.

**Dropping a written prompt:** on bank 1 every prompt carries weight (dropping any one costs 0.9-1.6pt, over the 1pt line, so none is cut). On the held-out bank, dropping any one prompt changes nothing measurable (35.7-36.2% vs 35.8%).

**The finding that matters more than length:** on language the engine wasn't built around, accuracy falls from 54% to 36% (chance 8.3%), and the written prompts barely move the result. The keyword extractor mostly recognizes its own word lists. Real people write like the held-out bank, so expect real-user accuracy nearer 36% than 54% until proven otherwise. That makes "true" a language problem, not a length problem. Two levers:
1. **The model read** (built 10-04, `/api/archetype/read`, claude-haiku, ~$0.005 per intake, gated by ultron, OFF while keyless). It reads free text as language, not keywords. Needs Kenneth: `ARCHETYPE_READ_KEY` + a spend cap + one authorized smoke call. Measure it on the held-out bank before it renders anything.
2. **Fit-check labels** from real finishers (zero so far): the only real truth signal, and the GTM is what produces them.

## Model read: eval built, ceiling measured, real run waiting on a key (2026-10-22)

`os/altego/benchmark/modelread-eval.mjs` runs the production model call (the route's own SYSTEM, TOOL, fence and validate, imported from `server/routes/archetype-read.js`) on held-out bank-2 users, stores each read exactly as the app does (answersSig), and scores every user in the real engine with and without it. Cached per answer set, so nothing is paid twice. Refuses to spend without `ARCHETYPE_READ_KEY` AND `--spend`.

| Mode (bank 2, 540 users) | Keyword only | Keyword + read |
|---|---|---|
| `--oracle` (a perfect read: the ceiling) | 37.7% | **89.6%** |
| `--mock` (random scores: plumbing check) | 37.7% | 29.9% |

So the shipped weight (MODEL_READ_WEIGHT 1.0) is strong enough for a good read to fix real-language accuracy, and strong enough for a bad one to make it worse. Only the real run can say which. **To run it (~$2.70 for 540 reads on Haiku):** create a key in a separate Anthropic workspace with a spend cap (ultron's condition), then:

`$env:ARCHETYPE_READ_KEY="<key>"; node os/altego/benchmark/modelread-eval.mjs --spend`

Decision rule: turn the read on in production only if it beats keyword-only on bank 2 by more than its 95% interval AND doesn't lower the 0-on-type row (people whose text has no signal must not get a confident guess from noise).
