# Staged: S&T technicals queue (from the 2026-10-12 Instagram sweep)

**Status: STAGED, not started.** gordon's slot belongs to STRL until the BAM long pitch on **2026-10-16**.
Nothing here starts before 10-17. Kenneth picks the order. OUTCRY's recommendation is below.

## Pushback on the save

IG @luke.stne lists finance projects to build: an LBO, a buy-side deck and a debt schedule. **Those are
IB and PE projects.** Kenneth's target is an S&T seat (JPM / JPM AM, Summer 2028 SA). The STRL build already
covers the buy-side deck (comps + DCF + a pitch). An LBO adds the least to an S&T interview of anything on
the list. What S&T interviews actually test is rates, options and market intuition, so the queue below swaps two of
the three for markets builds and keeps the debt schedule only for the AM track.

## Queue (recommended order)

| # | build | why it's S&T | pairs with (verified 2026-10-12, oyc.yale.edu) | done when |
|---|---|---|---|---|
| 1 | **Bond + curve workbook.** Price / YTM / Macaulay + modified duration / convexity / **DV01** for a fixed-coupon bond, and a bootstrapped zero curve from Treasury par yields (treasury.gov daily par curve, sourced row by row). Includes a teaching `_Template` + `_ANSWER_KEY`. | Rates desk canon. DV01 and the curve are interview staples, and they tie to the FOMC engine Kenneth already built. | Geanakoplos, *Financial Theory* (ECON 251, Fall 2009): L5 *Present Value Prices and the Real Rate of Interest*, L8 *…Yield*, **L9 *Yield Curve Arbitrage***, L10 *Dynamic Present Value* | `audit_xlsx.py` 0 errors; DV01 recomputed independently by finite difference (±1bp reprice) and matching |
| 2 | **Options pricer.** Black-Scholes call/put, the five Greeks, a put-call parity check row, and a delta-hedge P&L over a simulated path. | Equity derivatives is one of the five desk picks (interview-lab, 10-01). Greeks come up in nearly every derivs interview. | Shiller, *Financial Markets* (ECON 252, Spring 2011): L15 *Forward and Futures Markets*, **L17 *Options Markets***; Geanakoplos L20–21 *Dynamic Hedging* | parity row ties to 1e-9; Greeks match finite-difference bumps |
| 3 | **Debt schedule** (AM / credit track only). Revolver + term loan, cash sweep, interest on average balance with the circularity switch. | Credit/AM context for the PGIM Credit externship and JPM AM. Low value for a pure trading seat. | Geanakoplos L17 *Callable Bonds and the Mortgage Prepayment Option* (the option inside the debt) | check rows tie; circ switch off = on within tolerance |
| — | ~~LBO~~ | IB/PE. **Not queued.** It comes back only if Kenneth adds a PE/buy-side recruiting target. | | |

Shiller L21 *Exchanges, Brokers, Dealers, Clearinghouses* and L18 *Monetary Policy* are watch-only:
market-structure talking points, no build needed.

## Use of the lectures

Watch the paired lecture **before** the build, and use the build as the retrieval test (see
`areas/school/study-protocol.md`). Both courses are free on Open Yale Courses. Lecture titles were checked
first-party on 2026-10-12. The content of each lecture was not reviewed, so the "pairs with" column is matched by title.

## Kill / check

**Kill condition:** a build that hasn't started by 2026-11-15 gets cut from the queue rather than carried.
**Kill check:** 2026-11-15.
