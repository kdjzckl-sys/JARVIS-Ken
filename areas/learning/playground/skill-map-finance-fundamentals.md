# Skill Map: Finance Fundamentals
track: finance-fundamentals
built: 2026-06-27
hardest_sub_skill: derivatives-pricing-and-greeks

Covers markets, instruments, and valuation — everything that feeds S&T targeting and
Kenny's live tape work. Dependency order is strict: don't start a row until its
prerequisites are solid. That's the order the deck should load drills in.

---

## Dependency order

| # | Sub-skill | Prerequisites | Why it's here | Connects to |
|---|-----------|--------------|---------------|------------|
| 1 | **Time value of money + compounding** | None | Everything discounts; you can't read a bond or a DCF without this | Kenny DCF work |
| 2 | **Market microstructure** | None | How orders become prices; bid-ask, liquidity, order types, exchange mechanics | Kenny tape reads |
| 3 | **Fixed income** | 1 | Bonds, yield, duration, convexity, yield curves, rate risk — the largest asset class S&T desks trade | Kenny tape; interest-rate context for Auctus deals |
| 4 | **Equities & equity valuation** | 1, 2 | Stock mechanics, DCF, comps, EV/EBITDA multiples, factor models | Kenny tape; Auctus deal screening |
| 5 | **Derivatives (options + futures + swaps)** | 3, 4 | Black-Scholes, Greeks (delta/gamma/vega/theta/rho), futures pricing, interest-rate swaps, CDS | Kenny options analysis — **this is where candidates wash out** |
| 6 | **FX** | 2, 3 | Spot, forward rates, carry trades, PPP, UIP — every macro desk's first language | Kenny FX reads |
| 7 | **Risk & portfolio theory** | 4, 5 | CAPM, efficient frontier, VaR/CVaR, correlation — how a desk measures what it's holding | Kenny position analysis |
| 8 | **Credit & structured products** | 3, 5 | Credit spreads, HY bonds, CLOs, CDOs — the credit desk + structured products track | Kenny credit reads |

---

## Hardest sub-skill: Derivatives pricing and Greeks

This is where S&T interviews filter — interviewers assume you've memorized market facts;
they probe Greeks to see if you *think* like a trader.

**Why it's hard:**
- Black-Scholes is non-linear; intuition built on linear bond math breaks.
- Greeks interact: a delta-hedged position still has gamma exposure; gamma hedging
  introduces vega.
- Vol surface and skew are empirical departures from BS that you need to explain, not
  just compute.
- Put-call parity must be internalized as a no-arb constraint you can defend under
  pressure.

**Extra drills the deck should concentrate here:** 2–3× the reps vs other sub-skills.
The overnight loop should weight `derivatives-pricing-and-greeks` cards highest when
filling new slots.

---

## Rough time budget (first pass to competent)

| Sub-skill | Target hours |
|-----------|-------------|
| TVM + compounding | 10 |
| Market microstructure | 12 |
| Fixed income | 25 |
| Equities & valuation | 20 |
| Derivatives | 40 ← heaviest |
| FX | 12 |
| Risk & portfolio theory | 20 |
| Credit & structured products | 18 |
| **Total** | **~157 hrs** |

At 1.5 hrs/day over summer: ~105 days to first-pass competent. That's the timeline
before Kenneth needs to be able to hold his own at S&T info sessions (fall semester).

---

## How this ties to real work (retention anchor)

- TVM / fixed income → rate context for any Auctus deal model
- Microstructure → Kenny's live tape: why the bid-ask widens, what a sweep means
- Equities / valuation → interpreting Kenny's DCF / comps output, not just reading it
- Derivatives → Kenny's options analysis; understanding the Greeks he cites
- Credit → understanding HY spread context when Kenny covers macro

---

## Related wiki pages

- [[sales-and-trading]] — Kenneth's career target; S&T desk types and interview structure
- [[kenny]] — live markets agent; pulls concepts from this map constantly
