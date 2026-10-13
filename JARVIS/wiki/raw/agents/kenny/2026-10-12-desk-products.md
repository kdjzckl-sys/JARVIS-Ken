---
agent: kenny
query: Detailed learning guide (PDF) on four S&T desks — convertibles, XVA, exotics, rates — intuition, mechanics, math, interview prep
date: 2026-10-12
subject: Sell-side trading desks (Convertibles, XVA, Exotics, Rates)
output_type: other
top_number: 51-page guide, 40 interview Q&As, 31 ILLUSTRATIVE worked examples
sensitivity_driver: n/a (learning guide); the key example sensitivities are noted per desk below
data_freshness: 2026-10-13 (historical/regulatory facts verified this run; all worked-example numbers ILLUSTRATIVE)
---

# Four Desks: Convertibles, XVA, Exotics, Rates — learning guide

## Setup
This is a learning guide for S&T interviews. It isn't time-sensitive except for the regulatory dates and the historical losses, and those were checked against primary or trade sources on 2026-10-12/13. The worked numbers come from a script with made-up but realistic inputs, and every one is labelled ILLUSTRATIVE.

## Where it is
- **PDF (51 pages):** `os/career/desks/2026-10-12-desk-products-guide.pdf`
- **HTML source:** `os/career/desks/2026-10-12-desk-products-guide.html`
- **Machine-readable spec (for the trading-floor game):** `os/career/desks/product-spec.json` (revision 2)
- **Calculator behind every example:** `os/career/desks/_build/calc.py` → `calc-out.txt`

## What's inside (page map)
| Pages | Chapter |
|---|---|
| 3 | Executive breakdown: each desk in 5 lines (one page) |
| 4–9 | Primer: sell side vs buy side (corrects the flip), flow vs structured, forwards/futures/swaps/options, OTC vs CCP, margin, ISDA/CSA, SOFR transition timeline, Greeks, DV01/CS01, P&L attribution |
| 10–18 | Convertibles: floor/parity/premium, four regimes, Greeks, a 3-step Tsiveriotis–Fernandes tree worked by hand, convert arb, new issues and capped calls, asset swaps, 2005 GM/Kerkorian, 2008 short-sale ban |
| 19–27 | XVA: EE/PFE/EPE, worked CVA ($148k = 3.33bp), FVA, KVA, MVA, ColVA, how XVA enters a client price (3.70% → 3.80%), hedging, CSA terms, SA-CCR, BA-/SA-CVA, JPMorgan's $1.5bn FVA charge |
| 28–36 | Exotics: barriers and in–out parity, digitals and skew, Asians, lookbacks, autocallable Monte Carlo, quantos, variance swaps, callable range accruals, CMS, closed form vs MC vs PDE, vol models, Natixis 2018 |
| 37–45 | Rates: Treasuries (DV01, convexity, carry and roll), SOFR futures, Treasury futures and the CTD, bootstrapping, swaps, basis and cross-currency swaps, FRAs, caps (Black-76), swaptions (Bachelier), 2s10s steepener, UK LDI 2022 |
| 46–48 | Glossary |
| 49 | One-page formula sheet |
| 50–51 | Sources, plus what could not be sourced |

## Key numbers to remember (all ILLUSTRATIVE)
- **10y swap DV01:** about $81k per $100mm. A DV01-neutral 2s10s position needs about $430mm of 2y against $100mm of 10y.
- **Convert:** $1,000 face, conversion ratio 20, stock at $40 gives parity of $800, a 25% premium, a $750 floor and a model value of $1,020. Delta is 71%, vega is $6 per vol point per bond.
- **CVA rule of thumb:** EPE × spread × annuity, so $2.34mm × 150bp × 4.45 ≈ $156k (the full calculation gives $148k).
- **Autocallable:** fair value 97.1 at 20% vol, falling about 0.6 points per vol point. The dealer is long vega and dividends and short correlation.
- **ATM swaption:** about 0.4 × normal vol × √T × annuity, which gives 3.1% of notional for a 1y10y at 100bp vol.

## Corrections made this run
- product-spec.json revision 1 said the dealer is **long** correlation on worst-of autocallables. That is wrong: the investor is long correlation and the dealer is short (source: Risk.net, "Sunk by correlation"). Revision 2 fixes the value and leaves the keys unchanged.

## What this doesn't capture
- There is no live market data. Real CTD conversion factors use CME's quarter-rounding, and this guide simplifies them.
- I could not confirm the current US status of the Basel III endgame or the revised CVA framework.
- The Bank of England's final gilt-purchase total for 2022 isn't given, and neither are the Q1 2020 dividend-cancellation loss amounts.

## Next pass
- Add a 1-page "desk-specific questions you ask the interviewer" sheet.
- Rerun `calc.py` with live SOFR and Treasury levels before an actual superday so the examples sound current.

## Sources
Accessed 2026-10-12/13. The full list is in the PDF (chapter 8). The load-bearing ones:
1. **BCBS press release, 1 Jun 2011** (CVA caused two-thirds of counterparty-credit losses). https://www.bis.org/press/p110601.htm. Tier: primary.
2. **JPMorgan 8-K, Q4 2013 supplement** ($1.5bn FVA loss). https://www.sec.gov/Archives/edgar/data/0000019617/000001961714000025/a4q13erfexhibit992suppleme.htm. Tier: primary.
3. **BIS, revised CVA framework, 8 Jul 2020.** https://www.bis.org/media-releases/20200708-basel-committee-publishes-final-revisions-credit-valuation-adjustment-risk-framework. Tier: primary.
4. **CME SOFR futures specs.** https://www.cmegroup.com/content/dam/cmegroup/education/files/sofr-futures-contract-specifications.pdf. Tier: primary.
5. **FCA, end of synthetic USD LIBOR (30 Sep 2024).** https://www.fca.org.uk/news/news-stories/remaining-synthetic-us-dollar-libor-settings-less-1-month-go. Tier: primary.
6. **Risk.net, Natixis €260m.** https://www.risk.net/derivatives/6229806/natixiss-eu260m-hit-linked-to-rapid-asia-expansion-and-kospi3-leverage. Tier: trade.
7. **SUERF, UK LDI crisis.** https://www.suerf.org/publications/suerf-policy-notes-and-briefs/putting-out-the-nbfire-lessons-from-the-uks-liability-driven-investment-crisis/. Tier: trade.
8. **Hedgeweek / Hennessee, convert arb −11.25% in Sept 2008.** https://www.hedgeweek.com/hedge-funds-decline-624-cent-worst-month-1998-says-hennessee/. Tier: trade.
