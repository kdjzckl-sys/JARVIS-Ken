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

`differential.py` will not quote a differential unless the engine's own
walk-forward backtest beats `baseline_market_direction`. If it does not, the
report says so in those words and ships the exposure half only.

This is the same rule as Tempo's "a prior is never quoted as a result," pointed
at the only claim here that could be dishonest. **Beating always-hold is not
evidence of anything** — roughly 70% of meetings are holds, so always-hold
scores ~69.8% by doing nothing. Beating the *curve* is the whole claim.

**As of this writing the market baseline has never been successfully measured**
(`models/backtest.json` did not exist; `cli.py backtest` never persisted it —
fixed 2026-09-17). Until a full walk-forward run lands, the gate is CLOSED and
every report ships exposure-only. That is the correct default, not a placeholder.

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
