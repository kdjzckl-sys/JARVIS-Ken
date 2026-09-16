# Sales trainer — area state

> Built 2026-09-16. Constitution: `bin/trainer/README.md`. Front door: `/reps`.
> Agent: `maverick`. Cockpit: `/trainer` (the Range).

## What this area owns

Live cold-call reps and the learning layer under them. Cross-lane by design —
the same skill serves Auctus outbound (the primary case), the WOW Brand D2D
internship, and Primerica warm calls.

It does **not** own pipeline state, KPIs, or lead quality. Those are lambo's and
bmw's. This area owns one question: *is Kenneth getting better at the live
conversation, and how would we know?*

## The diagnosis it was built on (2026-09-16)

Mined from `areas/auctus/lambo/log.csv`, 1,198 rows → 99 recovered call outcomes:

| | |
|---|---|
| Pipeline | 1,172 leads · 244 contacted · **2 meetings** |
| Dials that reached a human | 53 of 99 recovered outcomes |
| **Connects that died at a gatekeeper** | **29 / 53 — 55%** |
| Dials to voicemail | 44 — 44% |
| **Meetings from 53 connects** | **0** |
| Most-heard objection | `send-me-an-email` (6), accepted every recorded time |
| Price objections ever received | **0** |

The constraint is not lead volume. It is the gatekeeper, and then the ask.

## Live state

- **Ground truth:** 99 outcomes · **1 console-logged, 98 recovered from prose.**
  The recovery is a rescue, not a fix — see rule 1 in the constitution. This
  number should climb on its own as `/dial` dispositions get used.
- **Reps logged:** 0. Every posterior is still its prior.
- **Join (does practice move the tape?):** INSUFFICIENT — needs 20 reps
  (has 0) and 25 connected calls (has 53). **Reps are the binding side.**
- **Drill queue mode:** `frequency-only` — ranked on the real tape alone until
  reps exist to weight it by weakness.
- **Plan:** staged, never applied. `ratified_by_kenneth: false`.
- **Persona deck:** 25 personas across 5 segments, anonymization verified CLEAN.

## Open items

1. **Run reps.** Nothing here learns anything until reps exist. 20 is the gate.
2. **Disposition calls in `/dial`.** Every console-logged call replaces a regex's
   guess with a fact, and the mined share falls.
3. **The `unknown` gatekeeper bucket is 41%** (12 of 29). Those notes recorded
   that a gatekeeper was reached but not what happened next. Nothing to fix
   retroactively — but noting the outcome on future gatekeeper calls makes the
   single largest wall in the pipeline measurable.
4. **Five objections are declared but never once heard** (`not-right-now`,
   `too-small`, `already-have`, `no-budget`, `what-is-this-about`). They stay in
   the library and stay at the bottom of the queue. Do not promote them on
   instinct.

## Boundaries

- Not a task manager. It records reps and surfaces what to drill; it does not
  chase Kenneth to do them.
- Never uses a real prospect name, company, or number. Personas are cohort
  statistics — that is what keeps the lane off Class A.
- Reps and real calls never pool. Separate stores, separate evidence.
