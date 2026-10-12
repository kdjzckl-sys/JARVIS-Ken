# The sales trainer — constitution

Live cold-call reps, scored deterministically, with a learning layer that reads
Kenneth's own tape and stages what to drill next.

Front door: `/reps`. Agent: `maverick`. Cockpit: `/trainer` (the Range).

---

## Why it exists, in one paragraph

On 2026-09-16 the Auctus pipeline held **1,172 leads, 244 contacted, 2 meetings**.
That is not a lead-generation problem — BMW has sourced more prospects than
Kenneth can call. It is a **conversation problem**, and the tape says exactly
where: of 53 connected calls recovered from the pipeline, **55% died at a
gatekeeper**, 44% of dials went to voicemail, and **53 connects produced zero
booked meetings**. The most common objection he hears is "send me an email," and
on every recorded instance he accepted it. He has **never once** been
price-objected.

A generic sales trainer would have spent his time on price objections and
closing techniques. This one drills the gatekeeper, because that is what his own
data says is in the way.

---

## The four hard rules

### 0. The `/dial` seam is a string format, and it is tested

Every call dispositioned in the speed dialer lands in the trainer automatically.
`lib/deals.ts logCall()` writes one row:

```
[<disposition>] t=HH:MM [gk=<outcome>] <Label> — <what Kenneth typed> · via /dial
```

`mine.py parse_logged()` unpacks it, and `learn.py` **re-mines on every read**, so
a call dispositioned five minutes ago is already in the posteriors — no manual
step, because "somebody remembers to run the miner" is how the console-logged
share sat at 1 row for three months.

Three things a `/dial` row carries that prose never did:

| Field | Where it comes from | Why it matters |
|---|---|---|
| `gk=<outcome>` | one extra keystroke on gatekeeper calls | the largest wall in the pipeline, previously unmeasurable |
| `segment` | resolved from `deals.json` by title, **not** from the note | the note is 80 chars of shorthand; classifying from it puts everything in `other` and every segment-matched join collapses |
| `hour` | the `t=HH:MM` stamp | pairs with `bin/dial/learn.py`'s hour-of-day model |

That format is a contract between TypeScript and Python with no shared schema,
which is exactly the join that breaks silently. `test_seam.py` pins it verbatim —
edit the note line in `lib/deals.ts` and the tests fail loudly instead of the
trainer going blind.

```bash
python bin/trainer/test_seam.py
```

### 1. The mined tape is a recovery, not a fix

`/dial` writes a structured `call` event on every dispositioned call. The lambo
activity log held 1,198 rows and **exactly one** was a `call` event — while ~99
real outcomes sat in the note field as prose Kenneth typed after hanging up.

`mine.py` recovers them with regex. That is a rescue of evidence that already
existed, and it is strictly worse than the real thing: a regex reading shorthand
is labeled `method: mined-prose`, `confidence: high|medium`, and the learning
layer discounts it. The fix is dispositioning calls in `/dial`, at which point
the console-logged share climbs and `seam_check.py` stops complaining.

This is the same failure shape as the ground-truth store that sat at 0 bytes,
`lead_signals` at 0 rows, and the cross-layer join that never fired: **a declared
input that never arrives, in a system where "no signal" and "signal absent" are
indistinguishable downstream.** A starved scorer returns a clean green zero,
which is exactly why nobody looks. `seam_check.py --strict` exits non-zero so
this one can't repeat.

### 2. Arithmetic owns the number; the model owns the texture

`score.py` is deterministic — talk ratio, real questions asked, whether a
specific day and time was ever named, whether the turn *immediately after* each
objection engaged or folded. No LLM. Class C.

Maverick's read is stored separately and **never blended into the score**. An LLM
judge drifts across model versions, prompt edits, and temperature; a rising
judge score could mean the rep improved or the judge got generous, and nothing
in the series distinguishes the two. `bin/modellab` exists in this repo precisely
because model pins are perishable. A regex scores July and December identically.

**A regex is stable, not correct — and it fails silently in the one direction
nothing downstream can see.** On 2026-09-16, before a single rep was logged,
scorer v1 rated this a perfect 1.00 on *Objection engaged, not accepted*:

```
prospect: "He's in a meeting. Send me an email and I'll pass it along."
rep:      "Okay, what's the best email for that?"
```

That is the single behaviour the trainer was built to drill — the most common
objection on the tape, accepted on every recorded instance — and it out-scored
holding the line, because the turn is interrogative and `_ENGAGE` carried an
unqualified `what's the best` clause. Nothing would have flagged it: a wrong 0.50
and a right 0.50 are the same number.

The rule the fix encodes is **precedence, not vocabulary**. "I'll send it" is not
the fold; conceding with *nothing live left in the same turn* is. `"I'll send it.
Before I do — is he free Thursday?"` and `"Okay, what's the best email?"` both
concede the email; only one is still a phone call afterwards. `_is_fold()` splits
them on whether the turn still carries a named time, a calendar ask, a request
for the decision-maker, or a bounded challenge.

Two consequences, both now enforced:

- **The instrument is versioned too.** A score is produced by the weights
  (`rubric.json`) *and* by the instrument (`score.py::SCORER_VERSION`); a rep
  stores both. Reps are scored at **write time** and never re-scored, so a store
  spanning two versions holds a trend that is partly Kenneth and partly the
  ruler. `seam_check.py` flags a mixed store.
- **`test_score.py` pins the instrument** the way `test_seam.py` pins the seam.
  This defect was free to fix at 0 reps and unfixable at 20.

### 3. Personas are cohort statistics — that is the class gate

`deals.json` is 1,172 named humans with direct numbers. It is **Class A** and
never leaves Anthropic (CLAUDE.md §8).

`personas.py` builds the deck from aggregates only: segment counts, modal size
band, mined objection frequencies. No name, no company, no phone, no address —
and `assert_clean()` fails the build rather than shipping one that carries them.
`log_rep.py` re-runs the gate on write, and the API route re-runs it on input,
because the client is not trusted to have preserved the anonymization.

**Two scrub levels, on purpose.** `scrub()` handles rows that stay local —
`calls.jsonl` is Kenneth's own tape and he reads it. `scrub_strict()` additionally
drops every capitalized token that isn't a known non-name, and is used for
anything **egress-bound**: the objection library's `real_examples` and every
persona field, because those are pasted verbatim into a prompt that leaves the
machine. Strict mode will occasionally redact an ordinary word; that is the right
trade, since a drill loses nothing when a town name becomes `[name]` and a real
person's name in a third-party prompt cannot be recalled once sent.

A verb-anchored regex will always miss a shape. The first version of this matched
`spoke to Maria` but not `Spoke to Maria` — the capitalized form that most of the
real notes actually use — so real gatekeeper first names survived into the
prompt-bound library. `test_seam.py` now pins both cases and the `<Name> gk`
shorthand.

**That anonymization is the entire named reason the roleplay lane is Class B
eligible.** Remove it and the lane goes back to Class A, where it cannot run on
an open-lane model at all. Fidelity costs nothing here: a gatekeeper who says
"he's in a meeting, send me an email" is drill-identical whether she has a name
or not.

### 4. The loop stages; Kenneth ratifies

`learn.py --propose` writes `plan.proposed.json`. `apply.py` **refuses** to
promote it while `ratified_by_kenneth` is false, and exits 2. Same contract as
`routing/apply.ps1` and `bin/intent/reweight.py`.

A learning layer that applies its own conclusions can walk its own rubric
somewhere nobody chose — and because every weight change alters every future
score, the drift is invisible in the numbers afterwards. No agent sets that flag,
including Maverick.

---

## The pieces

| File | Class | What it does |
|---|---|---|
| `mine.py` | C | Reads `/dial` rows + recovers older outcomes from note prose; builds the objection library |
| `test_seam.py` | C | Pins the `/dial` note format and the scrub boundary |
| `test_score.py` | C | Pins the instrument — the fold, the bridge, the DM ask, the specific next step |
| `test_refresh.py` | C | Pins the calls.jsonl merge — a live `logged` row must survive a re-mine, and win the collision |
| `personas.py` | C | Builds the anonymized persona deck from cohort statistics |
| `score.py` | C | Scores one rep deterministically against `rubric.json` |
| `log_rep.py` | C | The only writer into `reps/`. Scores at write time, re-runs the scrub gate |
| `learn.py` | C | Posteriors, drill queue, the join, the staged weight proposal |
| `apply.py` | C | Promotes a ratified plan. Refuses otherwise |
| `seam_check.py` | C | Asserts every declared input actually arrives. `--strict` exits non-zero |
| `opener_round.py` | C | Ranks ten opening lines against the tape-weighted pickup card (`library/drills/opener-round.json`). Numbers come from `score.py`; flags (Gong bad-time ask, no DM ask, no named time, fold) are reported, never blended. Logs to `drills/`, never `reps/` |
| `test_opener_round.py` | C | Pins the card mix (6 gatekeeper / 3 busy / 1 live DM), the flags, and skipped-is-not-zero |

**Every one is Class C** — no model, no key, no cost. The only thing that spends
a token in this system is the roleplay itself.

## State

```
areas/sales-trainer/
  rubric.json              dimensions + weights (priors from the tape, not a curriculum)
  plan.json                the applied drill plan
  plan.proposed.json       what learn.py staged
  posteriors.json          what the learning layer measured
  reps/YYYY-MM.jsonl       every rep, append-only, scored at write time
  ground-truth/calls.jsonl real call outcomes — NEVER pooled with reps
  library/objections.json  mined objections, ranked by real frequency
  library/personas.json    the anonymized deck
```

Reps and real calls live in **separate stores on purpose**. One measures
practice, the other measures the business. The join in `learn.py` asks whether
the first predicts the second — a question that becomes unaskable the moment
they share a table.

## The loop

```bash
python bin/trainer/mine.py --write        # recover the tape (re-run as calls accumulate)
python bin/trainer/personas.py --write    # rebuild the deck when segments shift
/reps                                     # run a live rep (logs + scores itself)
python bin/trainer/learn.py               # read where you stand
python bin/trainer/learn.py --propose     # stage the next drill plan
python bin/trainer/apply.py               # diff it; promote once ratified
python bin/trainer/seam_check.py --strict # is anything starving?
python bin/trainer/test_seam.py           # is the /dial seam still the shape Python expects?
python bin/trainer/test_score.py          # does the instrument still tell a fold from a hold?
```

## The join, and why it has two strengths

*Does practice move the real tape?* The naive way to answer it splits every
connected call by whether **any** rep in the preceding window scored well. That
answers "were his good practice weeks also his good calling weeks" — a
correlation with his calendar, confounded by mood, list quality and sleep.

So the join runs **matched** first: a rep only counts toward a real call when it
drilled the same segment, or exercised an objection that call actually hit.
Practising a title-agency gatekeeper on Tuesday should predict Thursday's
title-agency gatekeeper calls and nothing else. When the matched arms are too
thin it falls back to the temporal split and reports `join_key: temporal-only`,
`claim_strength: weak`.

**Only a `strong` join may re-weight the rubric.** A weak lift is reported and
never acted on — re-weighting on it would encode "he was well rested in October"
as a permanent fact about what makes a good call.

## What it cannot tell you yet

The join reports `INSUFFICIENT` and will keep doing so until there are 20 reps,
25 connected calls, and calendar time between them. **That is the expected answer
for weeks, and it is not a failure state.** A lift computed on four calls is
noise wearing a decimal point, and acting on it would bake one lucky week into
the trainer permanently.

Connected calls are already past their gate (53/25). **Reps are the only binding
side**, and every call dialed through `/dial` from here makes the other side of
the join sharper on its own.

Until the gate is met, the drill queue is ranked on real-world frequency alone —
which is already better than any curriculum's ordering, because it is ranked on
calls Kenneth actually made.
