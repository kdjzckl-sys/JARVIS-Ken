# Yes-loop readout: passes 4 and 5 (TORQUE, 2026-11-21 eve)

Run `wf_b70f8fac-e2f` died with every claude process at about 14:18. This seat tallied passes 4 and 5 from the seat files with `tally.py`, by code (Class C). The verdicts are `2026-11-21-pass4/VERDICT.md` and `2026-11-21-pass5/VERDICT.md`.

## The numbers

| Pass | Seats | Yes / maybe / no | Mean overall |
|---|---|---|---|
| 1 (playbooks v1, 11-20) | 21 | 0 / 14 / 7 | |
| 2 (decks, round 1) | 29 | 0 / 25 / 4 | |
| 3 | 30 | 0 / 29 / 1 | 6.77 |
| 4 | 30 | 0 / 24 / 6 | 6.23 |
| 5 | 30 | 0 / 24 / 6 | 6.17 |

That is 140 seat votes and 0 yes.

Against Kenneth's "50/50 to yes and maybe":
- **As the loop read it** (at least 15 of 30 yes, 0 no): 0 yes and 6 no. Not met.
- **Read literally** (yes plus maybe at least half): 24 of 30 = 80%. That reading has been met since pass 1.

## The loop's own stop rule fired

`REVISE-LOOP` stops "after 2 rounds with no yes gain". Rounds 4 and 5 both gained nothing (0, 0, 0). No pass-6 file exists. The decks and editions were last written at 13:46-13:48, and pass 5 graded them at 13:51-13:56. **The files on disk are the pass-5 state.** Nothing was lost.

## Why rounds 4 and 5 went backwards

Theme counts across each seat's top two fixes (regex, rough):

| Pass | data / security | proof / reference | priced pilot / term | cost |
|---|---|---|---|---|
| 3 | 19 | 4 | 1 | 13 |
| 4 | 8 | 15 | 2 | 21 |
| 5 | 6 | 18 | 8 | 11 |

- **The data line worked.** Data concerns fell from 19 to 6.
- **Proof replaced data as the blocker.** Four decks now say "no client list or results to show", "I have no result to show you", "No case studies" or "We have not built this for a law firm yet": accounting-firms, home-services, at-scale and law-firms. 9 of the 12 no votes in passes 4-5 landed on those four decks.
- **The other 3 no votes are vendor security.** They came from title-escrow (twice) and wealth-advisory, and ask which model, where the data sits, who the sub-processors are and whether there is a SOC 2.

This is the plateau the honesty guard predicted: the yes votes are blocked on proof Auctus doesn't have.

## What the seats say a yes would take (their words, not copy)

1. **A referenceable result, or a named reference or adviser.** None exists, so this can't be written.
2. **A fixed-fee, one-site pilot.** About 60 days, one named metric, and "no fee if it doesn't move". This is an offer and pricing call. It conflicts with "no price in writing" (Kenneth, 11-21), and results-based pricing was flagged as a false offer on 10-19 unless Kenneth adopts it.
3. **A vendor line for the regulated seats** (wealth, title): the model, where the data sits, sub-processors, SOC 2 status (none). Kenneth removed the data section on 11-21, and the old promise wasn't true (consumer terms, a managed laptop).

## Versions

- **Pass-5 state** is in the working tree. It has the approved one-line data asks and the industry fixes.
- **Pass-3 state** got the best simulated score: 0 / 29 / 1. It is at commit `36e66b15` (13:14). One property-management line changed while that pass was being graded.

## Cost of restarting at round 6

- **Nothing is re-spent.** The files are already at the pass-5 state, and the pass-5 seat feedback is on disk.
- **Per round:** 40 agent runs (10 aston revisers plus 30 seats). Measured wall clock was about 25 min for round 4 and about 12 min for round 5. Rounds 6 and 7 together are up to 80 runs.
- **Token cost per round isn't recorded on disk**, so it isn't estimated here.
- **Expected yes gain under the current rules: about 0.** The blocker is proof, and copy can't supply proof.

## The real test

Simulated readers find gaps; they aren't buyers. Kenneth's own calls show real prospects stall at the gatekeeper and at "email us" (20 times), not at the content (`evidence/_own-calls.md`). The live yes rate is `desk.py log <lead> playbook --note <edition>`, followed by `desk.py score`.
