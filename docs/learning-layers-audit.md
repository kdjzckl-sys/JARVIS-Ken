# The learning layers, audited against their own data

**Date:** 2026-08-25. Measured, not estimated — every number below came out of
the live store on the day of writing.
**Scope:** PropSignal's scoring/learning layer (`Prop-Signal-AI`, Supabase
`ctfyjzubcfxqomfndkhc`) and the Auctus intent layer (`bin/intent/`, `deals.json`,
`areas/learning/intent/performance.jsonl`).

---

## 0. The finding

Two learning layers, built two months apart, by different reasoning, in
different languages, against different stores. **Both are correctly built and
neither can currently learn anything**, and when you line up why, it is the same
three-part anatomy failing at a different joint each time:

| | Features recorded? | Labels recorded? | Anything joining them? |
|---|---|---|---|
| **PropSignal** | **NO** — `lead_signals` sat at 0 rows for the life of the product | 3 resolved (1 won / 2 lost) | yes, and it read an empty table in silence |
| **Auctus intent** | partial — tier-3 only; **all four tier-1 signals have zero rows** | 610 logged, **0 mature** (log is 3 days old) | yes, and it is honest about it |

Neither failure is a math failure. Migration 020's shrinkage and
`reweight.py`'s sample gate are both correct and both behaved exactly as
designed. The failures are upstream, in whether the data the learner reads ever
arrives — which is the part nobody instruments, because a learner starved of
data returns a clean, plausible, green result.

**That is the transplantable lesson, and §3 is the concrete fix.**

---

## 1. PropSignal — fixed today

Full write-up in `Prop-Signal-AI/docs/LEARNING_LAYER_WILL_IT_WORK.md`. Short
version: `lead_signals` had 0 rows since launch. `compute_lead_score` reads that
table; `/leads` renders chips off `leads.signals_detected`, a denormalized JSON
column on the lead row that nothing scores. So every score ever shipped had
`"distress": 0`, every lead was Tier D, and every operator-facing surface looked
correct.

Two silent failures in `ingest.py`, stacked: a catalog read that degraded to
`{}` on an RLS-filtered `200 OK []`, and a `lead_signals` POST with no
`raise_for_status()`. Repaired in migrations 024–026 plus the ingest fixes.

Post-repair state: 99 signal rows, tiers `0 A / 8 B / 13 C / 23 D`, integrity
guard armed nightly, exploration budget collecting. The learner runs and
correctly reports `insufficient_data` on all 14 signals — for the first time for
the right reason.

**Still blocked on labels:** every distress signal is at `n_resolved = 0`, and
~434 resolved leads *per signal* are needed to detect a 2× lift at a 5% base
rate. That is years at current volume, which is why the priors were repriced
from published data (migration 025) rather than waited on.

---

## 2. Auctus intent layer — not broken, 3 days old, and already capped

### 2.1 The current output is correct

```
resolve: 610 rows | advanced 3 | stalled 0 | lost 0 | still immature 607
No type clears the sample gate yet. Nothing is proposed.
```

Every one of the 610 rows was decided **2026-08-22**. `MATURITY_DAYS = 21`, so
nothing matures until **2026-09-12**. `stalled 0` is not a missing-negatives bug
— `reweight.py:79-83` manufactures a `stalled` negative from staleness, correctly,
and simply has not had 21 days to do it yet. **Nothing here needs fixing. Do not
touch it before 2026-09-12.**

This design is *better* than PropSignal's on the two points that matter most:
it scores **stage advancement** rather than closed-won (the label ladder
PropSignal still needs), and it manufactures negatives from staleness instead of
waiting for someone to mark a deal dead. Worth saying plainly, because the
deals store shows why that matters: **860 deals, 1 won, 0 lost.** Nobody ever
marks a loss. A learner that waited for one would wait forever.

### 2.2 What it will be able to learn, and what it never will

Signal presence across all 610 rows. The gate needs ≥ 40 rows **and** ≥ 5
advances in *both* arms:

| Signal | tier | with | without | verdict on 2026-09-12 |
|---|---|---:|---:|---|
| `bmw_signal_note` | — | 472 | 138 | clears |
| `regulatory` | 3 | 313 | 297 | clears — **best-balanced arm in the table** |
| `hiring_ops` | 3 | 41 | 569 | clears by **one row** |
| `tech_install` | 3 | 5 | 605 | starved |
| `expansion` | 3 | 4 | 606 | starved |
| `leadership_change` | 3 | 3 | 607 | starved |
| `hiring_growth` / `funding` / `news_mention` | 3 | 1 each | 609 | starved |
| **`inbound_reply`** | **1** | **0** | 610 | **no data at all** |
| **`site_visit`** | **1** | **0** | 610 | **no data at all** |
| **`email_engagement`** | **1** | **0** | 610 | **no data at all** |
| **`content_engagement`** | **1** | **0** | 610 | **no data at all** |

Two things fall out.

**The four tier-1 signals have zero rows.** `signals.json` weights
`inbound_reply` at 20 and `site_visit` at 18 — the highest in the table, and
described there as *"the only signal that is not an inference."* They have never
fired. The layer is 100% tier-3 inference, exactly as
`[[project-auctus-intent-layer]]` recorded, and in three weeks it will be able
to produce a measured verdict on **two or three inferred signals and none of the
four it trusts most.**

**`hiring_ops` clears the gate by a single row** (41 vs a floor of 40). One
dropped row, one taxonomy edit, one dedup pass, and it silently falls back to
INSUFFICIENT. Not wrong — but it is a coin balanced on its edge and should not
be read as a real result if it lands.

### 2.3 The one real test coming

`regulatory` at 313/297 is the only genuinely well-powered comparison in the
system, in either product. On 2026-09-12 it will produce the first measured lift
number Kenneth has ever had on any scoring layer. **That number is worth
reading carefully**, and it is worth not touching the taxonomy before then —
a mid-flight change to signal definitions invalidates the arm split it depends on.

---

## 3. What to actually do

Ranked by value, with the reasoning for the order.

### 3.1 Wire `inbound_reply` — the highest-value single change in the stack

It is the only tier-1 signal with a data path that already exists: replies land
via `lambo` (the response front door) and `hermes-mail` triages inbound. Nothing
converts a reply into an intent-layer row. It is weighted highest, it is the only
non-inferred evidence, and it has n = 0.

It also fixes the labels, not just the features: a reply is the cleanest possible
positive, and `deals.json` currently offers 1 won out of 860.

### 3.2 Transplant `assert_signal_wiring()` — the most reusable artifact from today

Migration 024's guard is nine lines of logic that would have caught the
PropSignal bug on day one instead of month three:

> *Nightly, assert that what the human sees matches what the model scores. Fail
> the run — do not log.*

The general shape of both failures in this document, and of
`[[project-ground-truth-seam-never-fired]]` (a store at 0 bytes for months), is
**a display path and a scoring path reading different stores with nothing
reconciling them.** Every such pair in the stack deserves one assertion:

- intent: rows written per scored lead vs leads scored — a scoring run that logs
  nothing is currently indistinguishable from one that logs everything
- lambo work-rank: deals ranked vs deals with the inputs the rank claims to use
- Rev Engine's 5-stage evidence gate: same question at each stage boundary

The rule that makes it work is that **it raises**. A view nobody queries is the
same as no check at all — that is precisely how `lead_signals` stayed empty
while a nightly agent ran 168 successful times against it.

### 3.3 Give lambo's work-rank the same audit

`[[project-lambo-autopriority-and-script]]` describes a deterministic 0–100
work-rank over stage urgency, note-signal scan, overdue/staleness and intent.
That is the same object as PropSignal's `lead_score`: **hand-set weights that
have never been checked against an outcome.** PropSignal's turned out to be
inverted at the top — pre-foreclosure priced highest and converting lowest.

Do not build a learner for it. Do the cheap half first: check whether the
weights are defensible against anything at all, the way migration 025 repriced
PropSignal's from published conversion data. `deals.json` has 169 contacted of
860 sourced — a 19.7% contact rate is enough to sanity-check *ranking*, long
before it is enough to *learn* one.

### 3.4 Don't build a third learning layer

There are now two, both correct, both starved. A third would be starved too. The
binding constraint across the whole stack is **outcome density**, not modelling —
and every hour spent on features and labels buys more than an hour spent on
fitting. Revisit when `regulatory` returns a real number on 2026-09-12.

### 3.5 What PropSignal should borrow back

The exchange runs both ways. `reweight.py` has two things migration 020 lacks and
should get, tracked as §3.2 and §3.55 in the PropSignal doc:

- **stage advancement as the label**, not just closed-won. PropSignal collects
  `n_worked` (42 signal-lead pairs vs 8 resolved — 5× the label) and throws it
  away in the fit.
- **negatives manufactured from staleness**, so the outcome variable is not
  degenerate. PropSignal has the mirror-image problem — 1 won, 2 lost — but the
  same fix applies as volume grows.

---

## 4. The one-line version

Both learning layers work. Neither has anything to learn from, for opposite
reasons — PropSignal had no features, Auctus has no matured labels and no tier-1
signal has ever fired — and in both cases the failure was invisible because a
starved learner returns a clean green result. Wire `inbound_reply`, put a
raising assertion on every display-path/scoring-path pair, and read the
`regulatory` number on 2026-09-12 before building anything else.
