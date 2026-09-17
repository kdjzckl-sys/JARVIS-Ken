# Rate Exposure Diagnostic — the constitution

**Owner:** `auctus` OS (it moves qualified calls/week). **Operator:** rolls.
**Class A** — client debt schedules and balances. Never leaves Anthropic.
**Compute is Class C** — deterministic Python, no model calls, no keys beyond
FRED. There is no LLM anywhere in the path.

**Draft. Nothing here is on the public site and no number below may be quoted
until Kenneth ratifies it.**

Reads the FOMC reaction-function engine at `os/career/fomc`. It does not own it
and never writes to it. Career owns the engine because it is the S&T artifact;
Auctus owns this because it is the offer.

---

## 1. What it sells, and what it refuses to sell

Tempo measures how long a deal takes and where the removable days are. This
measures **what a rate move costs a specific balance sheet, and whether we have
any business disagreeing with the curve about it.**

The ladder is the published one. Nothing new is priced:

| Rung | Price | What it is |
|---|---|---|
| **Diagnostic** | **$2,500 fixed, one week, credited to the build** | Their debt schedule in, `report-client.md` out. |
| **Build** | **from $6,000 fixed** | The hedging/refi/repricing workflow the diagnostic selected. |
| **Managed** | **from $2,500/mo, 6-month initial term** | Re-running it each meeting and re-measuring. |

---

## 2. The thing that makes this honest, and it is uncomfortable

**CME FedWatch is free.** Anyone can read hold/hike probabilities off fed funds
futures at zero cost, and that *is* the market-implied baseline. A product whose
output is "P(hold) = 67%" competes with free and loses.

So the forecast is not the deliverable. The deliverable is:

1. **Their exposure**, which they almost certainly cannot state. How much
   floating-rate debt, on what index, repricing when, with what caps. This is
   arithmetic on documents they already have, and it is the part that is worth
   $2,500 whether or not our Fed call is any good.
2. **The differential** — where the reaction function disagrees with what is
   already priced — **quoted only if the walk-forward record earns it.**

### The gate

`differential.py` will not quote a differential unless the engine beats a REAL
fed-funds-futures baseline. `baseline_market_direction` in the engine's artifact
does not count and is named inadmissible in the code: it is a 1y-minus-funds
proxy, and section 2a shows it beats the engine 91.7% to 65.3% on move
direction. If the bar is not cleared, the report says so in those words and
ships the exposure half only.

This is the same rule as Tempo's "a prior is never quoted as a result," pointed
at the only claim here that could be dishonest. **Beating always-hold is not
evidence of anything** — roughly 70% of meetings are holds, so always-hold
scores ~69.8% by doing nothing. Beating the *curve* is the whole claim.

**As of this writing the market baseline has never been successfully measured**
(`models/backtest.json` did not exist; `cli.py backtest` never persisted it —
fixed 2026-09-17). Until a full walk-forward run lands, the gate is CLOSED and
every report ships exposure-only. That is the correct default, not a placeholder.

---

## 2a. What the learning layer found, 2026-09-17

`learn.py` scores every candidate on the same 233 walk-forward meetings, holds
and moves split for all of them. The result is negative and the product is built
around it.

| on the 72 moves | direction | false alarm | missed | wrong way | regret |
|---|---|---|---|---|---|
| **curve (1y-FF)** | **91.7%** | 46.0% | 2.8% | 5.6% | **0.050** |
| momentum | 66.7% | 14.9% | 33.3% | 0.0% | 0.108 |
| hybrid, walk-forward t | 68.1% | 11.8% | 27.8% | 4.2% | 0.109 |
| engine | 65.3% | 8.7% | 34.7% | 0.0% | 0.110 |
| always-hold | 0.0% | 0.0% | 100% | 0.0% | 0.309 |

**The hypothesis was refuted.** The engine and the curve do fail in opposite
places, but gating the curve with the engine throws the curve's edge away rather
than combining the two: the hybrid reaches 68.1% on moves against the curve's
91.7%. Tuning made it worse. The in-sample threshold scores 56.9% on moves,
because maximising overall accuracy optimises for the 69% of meetings that are
holds. That row is the whole trap in one line.

**Regret, not accuracy, is the ranking that matters**, and the weights are
stated in `learn.py` rather than fitted, because no dataset knows what a
surprise costs a specific owner. For a DIAGNOSTIC a false alarm is nearly free
(the client reads one extra row of a table and takes no position) while a missed
move is the failure the product is sold to prevent. On those weights the free
curve is ~2x better than anything this repo can build.

### Why this does not kill the product

The curve outputs a DIRECTION. The Diagnostic does not sell a direction. It
prices EVERY outcome and weights them, and that needs a calibrated distribution
-- which is the one property of the engine that survived scrutiny:

| engine said | move happened |
|---|---|
| 0-20% | 8% |
| 20-40% | 39% |
| 40-60% | 43% |
| 60-80% | 69% |
| 80-100% | 89% |

So the engine is used for what it is good at (how likely, well calibrated) and
never for what it is bad at (which way, worse than free). The gate enforces the
second half. **Do not "fix" this by swapping in the curve's call** -- the curve
has no probabilities to give.

---

## 3. Hard rules

- **No differential without the record.** The gate above. It fails closed, and
  a missing backtest artifact reads as "not earned," never as "assume yes."
- **A scenario is never presented as a forecast.** The engine gives a
  distribution. The report shows what a move costs across the distribution, not
  a point estimate dressed as a prediction.
- **Never tell a client what to do with their debt.** This diagnoses exposure
  and prices scenarios. Recommending a hedge, a refinance or a swap is
  investment advice and is out of scope for this offer — the Build rung wires a
  *workflow* they direct, not a position we chose.
- **No synthetic artefact leaves without its banner.** Inherited from Tempo, no
  exceptions, including for a rehearsal deck.
- **The baseline is frozen at engagement start** — their schedule as given, with
  a stated as-of date. A cost that "improves" because a facility was excluded
  later is the oldest trick in this category.
- **Their numbers are parsed loosely, ours strictly.** A client debt schedule
  arrives as whatever the bank sent. Cells that will not parse are COUNTED into
  the intake report rather than dropped — a format we cannot read must never
  look like a client with less debt than they have.

---

## 4. Onboarding a real client

1. Their debt schedule as one row per facility. Whatever the bank's portal
   exported; it is parsed loosely on purpose.
2. `python intake.py --client <id> --file schedule.csv` -- proposes the mapping,
   or REFUSES with exactly what the export cannot support (non-zero exit).
   **Read `intake.json` and settle every CONTESTED field with the client before
   step 3.** That is the one judgement the rest of the chain cannot make for you:
   commitment versus outstanding is the undrawn portion of every revolver.
3. Confirm the three things intake will not infer -- the `as_of` date, the
   repricing frequency per facility (`exposure_share` defaults to 1.0), and caps
   and floors, which a schedule almost never carries. Add `--write` to persist.
4. `python diagnostic.py --client <id>` -- the priced ladder, on screen.
5. `python report.py --client <id>` -- writes `report-internal.md` and
   `report-client.md`. It REFUSES rather than writing a document it cannot
   defend (see section 5).
6. `python seam_check.py --client <id>` -- runs last, and it raises.
7. Read `report-internal.md` before `report-client.md`. Always.

Rehearse the whole handoff on data that describes nobody:

```
python intake.py --client rehearsal --file <a messy schedule> --write
python diagnostic.py --client rehearsal
```

The rehearsal export carries the traps a real one carries: two balance columns
that disagree, a spread packed into the index cell (`SOFR + 275`), a facility
swapped to fixed whose cell still says SOFR, a `TOTALS` row, and money formatted
as `$1,234,567` and `(50,000)`.

**Both refusals are the product working.** An export with no usable balance
column, and a book that turns out to be entirely fixed-rate, both exit non-zero.
A client with no floating debt has no rate exposure, and telling them that on
day one is worth more than a $2,500 report concluding it.

### Two bugs this chain has already had, both silent, both understating risk

- **The floating definition was duplicated.** `intake.py` emitted `TERM_SOFR`
  and `WSJ_PRIME`; `exposure.py` recognised only `SOFR` and `PRIME`. The same
  book read as 3 floating facilities at intake and 1 at pricing -- $1.58M of
  real exposure reported as fixed, with no error anywhere. There is now one
  `exposure.is_floating()` and a test asserting every token intake can emit is
  understood by it.
- **The synthetic banner was attached to the COMMAND, not the book.** `--demo`
  set it, so a rehearsal book written into `clients/` by intake rendered a
  clean, unbannered report indistinguishable from a real deliverable. The banner
  now travels with the book, and a rehearsal id banners itself whatever the file
  says -- deleting a JSON key cannot promote a rehearsal to a deliverable.

---

## 5. The two documents, and what the code refuses

`report.py` writes both from the same book, and the difference between them is
the product's integrity.

| | |
|---|---|
| `report-internal.md` | everything. The gate's full arithmetic, every assumption we made on the client's behalf, the losing comparison against the free curve, and a pre-send checklist. |
| `report-client.md` | the deliverable. A figure appears as a FACT only if it came off their own schedule. Anything we supplied is labelled ASSUMED, in the same table as the number it moves. |

**The rules are assertions in `report._enforce`, not instructions in this file**,
because a README is what fails on the call where the prospect is nodding. The
report refuses to write when:

- `as_of` is null -- a report with no as-of date cannot be defended in three months
- a synthetic book's banner did not reach the client document
- **the gate is closed and the client document quotes, implies or narrates a
  differential** -- the commercially important one
- an assumption that moves the client's numbers is not named in their document
- the total in the document does not match the total in the book

### The seam check runs last, and it raises

20 assertions, every one on a JOINT between two stores that are supposed to
agree. It exists because this lane produced two silent joint failures within an
hour of being written, both understating client risk, and neither raised
anything -- they were found by reading output, which does not scale.

It is mutation-tested: reverting `is_floating` to the buggy version makes it fail
with `intake 3, exposure 1`, and replacing the banner makes it fail on the
deliverable. A check that cannot fail is theater.

```
python seam_check.py --client rehearsal      # 20 checks, exit 0
```
