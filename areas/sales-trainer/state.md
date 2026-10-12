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

## The `/dial` seam (wired 2026-09-16)

Every call dispositioned in the speed dialer now lands in the trainer
automatically — `learn.py` re-mines on every read, so there is no manual step.

A `/dial` row carries three things the prose never did: the **gatekeeper outcome**
(one extra keystroke, `1`–`5`, only on gatekeeper calls — `passed` /
`callback-promised` / `message-taken` / `deflect-email` / `blocked`), the
**segment** resolved from `deals.json` rather than from 80 characters of
shorthand, and the **hour** off the `t=HH:MM` stamp.

Skipping the gatekeeper keystroke is always allowed and records `unknown`; the
strip never blocks the next dial. `bin/trainer/test_seam.py` pins the note format
so an edit to `lib/deals.ts` fails loudly instead of blinding the trainer.

## Live state

- **Ground truth:** 99 outcomes · **1 via `/dial`, 98 recovered from prose.**
  The recovery is a rescue, not a fix — see rule 1 in the constitution. This
  number climbs on its own now that the seam is wired; every console disposition
  replaces a regex's guess with a fact.
- **Reps logged:** 0. Every posterior is still its prior.
- **Join (does practice move the tape?):** INSUFFICIENT — needs 20 reps
  (has 0) and 25 connected calls (has 53). **Reps are the binding side.**
- **Drill queue mode:** `frequency-only` — ranked on the real tape alone until
  reps exist to weight it by weakness.
- **Plan:** staged, never applied. `ratified_by_kenneth: false`.
- **Persona deck:** 25 personas across 5 segments, anonymization verified CLEAN.
- **Instrument:** `score.py` **v2** (2026-09-16). v1 never scored a stored rep.

## The instrument bug, found before the first rep (2026-09-16)

The write path had never executed — 0 reps means `log_rep.py` → `score.py` →
`learn.py` had never run on data. Exercised end to end with synthetic
transcripts, it worked; the **scorer** did not.

Scorer v1 rated this a perfect 1.00 on *Objection engaged, not accepted*:

```
prospect: "He's in a meeting. Send me an email and I'll pass it along."
rep:      "Okay, what's the best email for that?"
```

That is THE fold — the most-heard objection on the tape, accepted every recorded
time, the single behaviour this whole area exists to drill — and it scored 0.50
overall, beating a rep that actually held the line on the dimension meant to
separate them. Same shape as every other false-green in this repo, with one extra
twist: a wrong 0.50 and a right 0.50 are the same number, so nothing downstream
could ever have surfaced it.

Three regexes were also missing most of their subject on the two heaviest
dimensions (0.25 each) — `_GK_ASK` caught 4 of 11 ordinary ways to ask for the
decision-maker ("Is Mike around?", "Who's in charge of that?" both scored as
never having asked), and `_CALENDAR_VERB` 4 of 7.

Fixed in v2: fold detection is **precedence, not vocabulary** (a concession folds
only when nothing live is left in the same turn), lexicons widened, `test_score.py`
pins all of it, and `SCORER_VERSION` is stored on every rep so a future change
can't silently mix two rulers in one trend. On the synthetic set: the polite fold
0.50 → **0.21**, the rambling fold 0.20 → **0.18**, the hold unchanged at **0.64**.

**Free to fix at 0 reps; unfixable at 20** — reps are scored at write time and
never re-scored.

## Open items

1. **Run reps.** Nothing here learns anything until reps exist. 20 is the gate.
   The instrument is now v2 — reps logged from here are scored on a ruler that
   tells a fold from a hold.
2. **Disposition calls in `/dial`.** Every console-logged call replaces a regex's
   guess with a fact, and the mined share falls.
3. **The `unknown` gatekeeper bucket is 41%** (12 of 29) on the recovered rows.
   Nothing to fix retroactively — but the `gk=` keystroke in `/dial` closes it
   going forward, and that bucket should shrink toward zero from here.
4. **Five objections are declared but never once heard** (`not-right-now`,
   `too-small`, `already-have`, `no-budget`, `what-is-this-about`). They stay in
   the library and stay at the bottom of the queue. Do not promote them on
   instinct.

## Opener round (added 2026-10-12)

Ten pickups weighted by the tape: 6 gatekeepers, 3 busy decision-makers, 1 live
DM. Card: `library/drills/opener-round.json`. Scorer: `bin/trainer/opener_round.py`
(score.py's own dimensions; flags reported, never blended). Rounds log to
`drills/opener-rounds.jsonl` and never count toward the 20-rep gate.

Why: of 29 gatekeeper calls on the tape, **0 were recorded as passed** and 17
ended with Kenneth leaving his number with the gatekeeper. The opener is mostly
said to a gatekeeper, a population the Gong 90,380-call study (the external prior
on the card) doesn't directly describe.

`creator_lines` on the card is empty until Kenneth pastes the actual lines from
the saved reels. Never reconstructed from captions.

## Scrub fix (2026-10-12)

`scrub()` missed a first name typed in lowercase ("best way to reach <name>"),
and it was sitting in `objections.json` real_examples, which are egress-bound.
`_LOWER_NAME` in `_lib.py` now catches it, `test_seam.py` pins it, and the library
was re-mined. Nothing had left Anthropic: the roleplay runs on Claude and the
revolver is blocked for this OS.

## Boundaries

- Not a task manager. It records reps and surfaces what to drill; it does not
  chase Kenneth to do them.
- Never uses a real prospect name, company, or number. Personas are cohort
  statistics — that is what keeps the lane off Class A.
- Reps and real calls never pool. Separate stores, separate evidence.
