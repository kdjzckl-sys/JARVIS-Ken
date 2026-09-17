# Tempo — the Auctus cycle-compression GaaS

**Owner:** Auctus OS · **Front door:** `/gaas` · **Class:** C engine, Class A data
**Status:** built and validated on synthetic data · zero clients · no scheduled task

Growth-as-a-Service for real estate. Auctus instruments a firm's sales cycle,
finds the days that are removable, removes them, and re-measures. The pitch is a
number and the product is the measurement that makes the number true.

---

## 1. The thesis

A real estate sales cycle is not slow because the work is slow. It is slow
because of **dwell** — an inbound lead that arrives at 9:40pm and sits until
morning, a qualified seller waiting four days for a calendar to line up, a
signed listing sitting seven days between signature and MLS while a photographer
is booked by text. None of that is work. All of it is on the clock.

So the product does not try to make anyone work faster. It removes queue time,
and it only claims the queue time a firm has already proven it can remove.

**The honest answer to "can you halve it" is: usually not, and here is the real
number.** On the validation dataset the engine returns **41%**, and refuses the
50% target in those words. Halving the acquisition window is reachable for a
firm with a bad launch lag and no speed-to-lead; it is not a blanket promise, and
a blanket promise is what every competitor in this category is making.

---

## 2. The five mechanisms that make the number survive a smart broker

Each one exists because the corresponding lie is easy and common.

| # | Mechanism | The lie it kills |
|---|---|---|
| 1 | **Kaplan-Meier everywhere** (`_lib.py`) | "Average cycle time" over closed deals silently drops every deal still open — which are the slow ones. Every such number is too fast. |
| 2 | **Entitlement cap** (`analyze.py`) | A stage may only be claimed down to the firm's OWN best quartile, floored at the physical minimum. You cannot be sold a day your operation has never once hit. |
| 3 | **One budget per stage** (`plan.py`) | Ten tools each claiming 20% of the same stage. Shares are scaled to sum to ≤ 1.0. |
| 4 | **External days are never committed** (`cycle-models.json`) | Nobody can sell an appraisal turnaround. Lender, title and market-absorption days are reported and worked, and excluded from the SLA. |
| 5 | **Tier gate + FDR** (`learn.py`) | A prior quoted as a result. Only `measured` reaches a client, and `measured` needs ≥40 obs and ≥5 exits per arm, p < 0.05, **and** survival of Benjamini-Hochberg across every intervention tested that run. |

Plus a sixth that is about us rather than the client: **dead deals are dropped
from the window curve, and the conversion rate is printed next to the cycle
time, always.** The cheapest way to halve a sales cycle is to kill the slow
deals. This engine makes that visible in the column right beside the win.

---

## 3. What it found on Auctus's own pipeline

The dogfood instance runs the same engine over `areas/auctus/lambo/` — 1,172
sourced RE firms, 1,428 stage events, 98 days of log.

```
VERDICT: NO BASELINE
There is no cycle time to halve yet. Insufficient follow-up: 1,169 of 1,172
never left the stage and the survival curve is still at 1.00 at the horizon,
so the median is not merely large, it is unobserved.
```

Three deals have ever reached `meeting`. That is not a cycle, it is three
events, and the engine says so instead of producing a percentage.

**The first version of this engine did not say so.** It reported a 364-day cycle
(the horizon, with a rounding error on it), found 99% headroom, and returned
`REACHABLE — 62% cut`. The `usable_for_claims` gate in `analyze.py` and the
`no_entitlement` status exist because of that run. It is the same false-green
shape as `project_false_green_gate_tsbuildinfo` and `[[GT] seam never fired`,
produced by a tool built specifically to avoid it, within an hour of being
written. Worth remembering before trusting the next clean green.

One real finding survives from that run: **`phone-verified` has 158 exits in the
verified arm and zero in the unverified arm.** Not a slow arm — a stalled one.
An unverified lead has never once been contacted. The engine correctly refuses
to call that an effect (the gate needs exits in both arms), but as an operational
fact it says bosch's enrichment queue is not a nice-to-have, it is the gate.

A second: the learner tiered `intent-hot` as **CONFOUNDED**, not measured. The
arm was derived from `qual.band` and the cohort key was the same field, so it
had "measured" a 101-day effect of a variable on itself. `docs/outreach-sop.md`
calls this shape *a tautology wearing a score*. The collinearity detector was
written in response and is now permanent.

---

## 4. The objection from the house doctrine, and the answer

`docs/learning-layers-audit.md` §3.4 is unambiguous:

> **Don't build a third learning layer.** There are now two, both correct, both
> starved. A third would be starved too. The binding constraint across the whole
> stack is outcome density, not modelling.

That is correct, and it applies to this engine on the dogfood instance — which
is exactly why the dogfood instance returns NO BASELINE rather than a result.

It does not apply to the client instance, and the difference is the whole
commercial idea. A brokerage doing 200 transactions a year generates more stage
transitions in one month than the Auctus pipeline has produced in four. **The
answer to a starved learner is not to wait for density, it is to go stand where
the density already is** — and to get paid for the instrumentation that captures
it. That is what the Diagnostic is.

The audit's other two instructions are obeyed rather than argued with:
stage advancement is the label (not closed-won), and `seam_check.py` raises.

---

## 5. Pipeline

```
intake.py     raw export        -> mapping.json + intake.json   THE HANDOFF GATE
ingest.py     CRM export        -> events.jsonl + deals.jsonl + arrival.json
analyze.py    survival curves   -> analysis.json    cycle time, entitlement, removable
learn.py      log-rank + FDR    -> effects.json     THE LEARNING LAYER
plan.py       the three rules   -> plan.json        what to build, and the verdict
report.py     two documents     -> report-client.md + report-internal.md
seam_check.py ten assertions    -> exit 1 on any broken joint
```

`intake.py` sits in front of the chain because the export is where a paid week
quietly goes wrong. A cycle time computed off `Last Contacted` instead of
`First Contact` is not wrong in any way the survival maths can catch — every
gate downstream passes, the seam check is green, and the number is meaningless.
So intake maps the export against `crm-aliases.json`, and three rules do the
work: **a name only proposes a column, the values promote it** (a `Closing
Price` full of dollars is not the closing stage); **a two-candidate stage is
never resolved in silence** (the loser is printed as CONTESTED and coverage
breaks the tie); and **a thin export returns REFUSE on day one** — no entry
stage, under 40 dated opportunities, under two quarters of window, or no
dead-deal column, and the exit code is non-zero. It also reads d/m vs m/d per
column from the data rather than assuming, and says which columns nothing in
them ever settles.

Run it all: `python gaas.py run --client <id> --adapter <lambo|csv|synthetic> --model <id>`

| File | What it is |
|---|---|
| `cycle-models.json` | Stage models: `re-listing`, `re-buyer`, `auctus-re`. Floors and external flags live here. |
| `interventions.json` | The catalog. Every entry names the one stage it attacks, a prior share, and what would disprove it. |
| `_lib.py` | Kaplan-Meier, log-rank, RMST, io hygiene. No dependencies outside the standard library. |
| `demo.py` | The synthetic brokerage. Stamps `synthetic.json`; every report it produces carries a SYNTHETIC banner. |
| `crm-aliases.json` | Column-name evidence for intake. Every CRM pack in it is UNVERIFIED and labelled so — a pack raises a column's score, it can never map one on its own. |
| `test_gaas.py` | 18 adversarial tests. Each one encodes a way to report a good number that is not true. |
| `test_intake.py` | 20 more, one layer earlier: ways to measure the WRONG COLUMN and then report an honest number about it. |
| `clients/<id>/` | One directory per engagement. Class A — client PII lives here. |

### Onboarding a real client

1. Their CRM export as one row per deal, one date column per stage.
2. `python intake.py --client <id> --file export.csv` — writes `mapping.json`,
   or refuses and says exactly what the export is missing. **Read `intake.json`
   and settle every CONTESTED stage with the client before step 3.** That is the
   one judgement the rest of the chain cannot check for you.
3. `python gaas.py run --client <id> --adapter csv --model re-listing`
4. Read `report-internal.md` before `report-client.md`. Always.

Rehearse the whole handoff on data that describes nobody:

```
python demo.py --client rehearsal --as-export rehearsal.csv
python intake.py --client rehearsal --file rehearsal.csv
python gaas.py run --client rehearsal --adapter csv --model re-listing --file rehearsal.csv
```

The generated export carries the four traps a real one carries — a sparse
duplicate column for a stage that already has one, a recency date, a money
column named like a stage, and a dead-deal marker — and the round-trip test
asserts it reaches the same curve as the canonical store.

---

## 6. Hard rules

- **A prior is never quoted as a result.** `report.py` enforces it by tier; it is
  not left to discipline on a call where the prospect is nodding.
- **No synthetic artefact leaves without its banner.** No exceptions, no "they
  know it's illustrative."
- **The seam check runs last and it raises.** A chain that produced a beautiful
  report over an empty store exits non-zero.
- **Client data is Class A.** It never leaves Anthropic, and the engine itself
  needs no model at all — it is deterministic Python, which is the cheapest
  route in the catalog and the only one with no egress surface.
- **A client export is parsed loosely and our own stores strictly.** `parse_day`
  takes ISO because we write those files; `parse_day_loose` reads what a CRM
  actually ships. Cells that still do not parse are COUNTED into `arrival.json`
  rather than dropped — a date format we cannot read must never look like a
  client whose data is thin.
- **The baseline is frozen at engagement start** and the stage definitions with
  it. A cycle that shortens because "contacted" started counting voicemails is
  the oldest trick in this category.
