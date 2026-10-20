---
agent: kenny
query: Product map + live tape + 40-question drill bank for FI / derivatives S&T technicals (Summer 2028 SA, JPM / JPM AM)
date: 2026-10-20
subject: Fixed income and derivatives desk technicals
output_type: other
top_number: "2s10s +38bp; ~85bp of hikes priced in the SOFR strip to a 4.72% peak (Sep-27 contract); IG/HY OAS 87/329bp"
sensitivity_driver: Front-end hike pricing (SOFR/ZQ strip). It sets the curve shape, carry, and both trade ideas
data_freshness: 2026-10-20
dispatched_by: OUTCRY
---

# FI and derivatives primer: product map, live tape, drill bank

**How to use this.** Section 1 is the map: what each desk trades, who it trades with, and how it gets paid. Section 2 is today's tape, so you sound current in an interview. Section 3 is the drill: 40 questions in rising difficulty, each tagged [concept], [math] or [markets]. Cover the answer, say yours out loud in under 60 seconds, then check it.

**Freshness rule.** Product mechanics, formulas and frameworks don't change with the market, so Section 1 and the conceptual answers come from training. Every rate, spread, vol level and price in Sections 2 and 3 was pulled on 2026-10-20 or computed from a pulled number, and each one carries its source. Hypothetical drill inputs are labelled *(hypothetical)*. Re-pull Section 2 before any interview. A stale print is worse than none.

VERIFY: (1) The ~-22bp 2y swap spread in Q17 is my approximation from the SOFR futures strip, not a dealer quote. (2) CDX IG and HY index levels were not sourced. The credit trade uses cash OAS as a proxy, so get live CDX quotes before using it in an interview.

---

## 1. Product map by desk

How a desk makes money, in general. **Flow** desks make markets for clients: they earn the bid/ask, warehouse the resulting inventory briefly, and hedge it. **Risk** desks (or a flow desk's own book) take positions: carry, roll-down, relative value, or a directional view. Since post-2008 capital rules (Volcker, SLR, FRTB), most bank desks are flow-first. They are paid on client franchise plus inventory management, and balance-sheet usage is charged back internally. So "how does the desk make money" is usually answered as: **spread capture × volume − hedging slippage − funding/balance-sheet cost**.

### 1a. Rates

**US Treasuries (cash).** *What:* Bills (≤1y, discount), notes (2–10y), bonds (20–30y), TIPS (inflation-indexed, real yield) and FRNs. The on-the-run issue is the most recently auctioned and most liquid. Off-the-runs trade cheaper because they are less liquid. *Clients:* real money (pensions, insurers, mutual funds) for duration matching and benchmark tracking; hedge funds for RV and basis trades; central banks and reserve managers; banks for HQLA liquidity buffers; corporates for cash management. *Desk P&L:* bid/ask on client RFQs (Tradeweb, Bloomberg, dealer-to-dealer via BrokerTec), primary dealer auction bidding, and inventory carry and roll. *Hedge:* offset in other cash issues, Treasury futures (the cheapest DV01), or swaps. *Metric:* **DV01** (dollar value of 1bp), bucketed by key rate.

**Treasury futures (TU/FV/TY/US/WN, plus Ultra-10 TN).** *What:* Exchange-traded contracts for delivery of any Treasury in a deliverable basket. Invoice price = futures price × conversion factor + accrued interest. The short delivers the **cheapest-to-deliver (CTD)** bond. *Clients:* asset managers adjusting duration fast without moving cash bonds; hedge funds in the **cash-futures basis trade** (long cash, short futures, financed in repo); dealers hedging inventory. *Desk P&L:* bid/ask on basis and roll (moving a position from the expiring contract to the next), plus net basis. *Hedge:* cash CTD against repo. *Metric:* DV01 of the CTD ÷ conversion factor (the contract DV01), and **net basis** (gross basis − carry, which equals the value of the short's delivery options).

**Fed funds futures (ZQ) and SOFR futures (SR1/SR3).** *What:* ZQ settles on the monthly average effective fed funds rate. SR3 settles on compounded SOFR over an IMM quarter. Both are quoted as 100 − rate. *Clients:* everyone who needs a Fed path: macro funds, banks hedging floating-rate assets, asset managers. *Desk P&L:* mostly an exchange hedging tool for the swap desk, not a franchise in itself. *Metric:* **$25 per bp per contract** (SR3 and ZQ on a $5mm face; ZQ is $41.67/bp on a month's accrual).

**SOFR interest rate swaps.** *What:* Exchange a fixed rate for compounded SOFR on a notional, with no principal exchange. **Pay fixed** = short duration (you gain when rates rise). **Receive fixed** = long duration. Mostly cleared at LCH/CME. *Clients:* corporates converting fixed-rate debt to floating or the reverse; issuers hedging new deals; insurers and pensions receiving long-end fixed for LDI; mortgage servicers and MBS investors hedging convexity; banks hedging asset-liability gaps; macro funds expressing views. *Desk P&L:* bid/ask in bp of running rate, plus a spread on bespoke structures (forward starts, amortizing notionals). Exposure is warehoused across the curve and netted. *Hedge:* futures for the front end, Treasuries plus swap-spread exposure, and other swaps. *Metric:* **DV01 / PV01**, bucketed. Also swap-spread risk when hedging with Treasuries.

**Curve and butterfly trades.** *What:* **Steepener** = buy short end, sell long end. **Flattener** = the reverse. A **butterfly** is short the belly against long the wings, or the reverse. All are DV01-weighted so the trade is neutral to a parallel shift and only bets on shape. *Clients:* macro and RV funds; real money expressing a Fed-cycle view. *Desk P&L:* bid/ask on packaged trades, often executed as a single spread price. *Metric:* **DV01-neutral notional ratio**, plus **carry + roll in bp of spread**, which is the cushion you earn while you wait.

**Repo.** *What:* A collateralized loan. You sell a bond today and agree to buy it back tomorrow (or at term) at a slightly higher price, and the difference is the repo rate. **GC** (general collateral) trades near SOFR. **Special** = a specific bond in high demand (usually because it is shorted or is the CTD), so its repo rate trades below GC. *Clients:* hedge funds funding levered longs; MMFs lending cash; dealers funding inventory; the Fed's facilities (RRP/SRF) at the edges. *Desk P&L:* the spread between cash borrowed and cash lent (matched book), plus specials trading. *Hedge:* term structure via SOFR futures. *Metric:* **funding spread to SOFR** and **balance-sheet usage**, since repo is SLR-intensive.

### 1b. Credit

**IG and HY corporate bonds (cash).** *What:* Fixed-coupon corporate debt. IG is BBB−/Baa3 and above. HY is below that. Quoted as a spread to Treasuries: G-spread, I-spread to swaps, Z-spread, and **OAS** (option-adjusted spread, which strips out embedded calls). *Clients:* insurers and annuity writers (IG, buy-and-hold, yield buyers), mutual funds and ETFs, pensions, CLO managers (loans, plus some HY), distressed funds (stressed HY). *Desk P&L:* new-issue syndicate fees (DCM) plus secondary bid/ask, which is wider and more inventory-heavy than rates. Portfolio trading (pricing a basket at once) has grown fast. *Hedge:* rate risk with Treasuries or swaps. Spread risk with CDX indices or single-name CDS, imperfectly, because that leaves **basis risk**. *Metric:* **spread duration (CS01)**. For HY, also price and recovery, because spread duration breaks down when bonds trade on price.

**Single-name CDS.** *What:* Insurance on a reference entity's default. The protection buyer pays a running coupon (standardized at 100bp or 500bp) plus an upfront that makes the economics equal the quoted spread. The seller pays par − recovery on a credit event (decided by an ISDA DC auction). *Clients:* banks hedging loan books (CVA desks); funds shorting credit without borrowing bonds; basis traders. *Desk P&L:* bid/ask, plus the **CDS-bond basis** (CDS spread − bond spread). *Metric:* **CS01 / spread DV01**, and **jump-to-default (JTD)** = notional × (1 − R) − upfront.

**CDX / iTraxx indices.** *What:* Equal-weighted baskets of 125 IG names (CDX.NA.IG) or 100 HY names (CDX.NA.HY), with a new series every six months (the **roll**). The on-the-run 5y is the most liquid credit instrument in the world. Tranches slice index losses by attachment point. *Clients:* macro hedgers, portfolio managers adjusting beta quickly, correlation desks, insurers. *Desk P&L:* tight bid/ask, high volume, and index-versus-constituent arbitrage (skew). *Metric:* **CS01 / spread duration**. For tranches, **correlation**.

**CLOs (basics).** *What:* A special-purpose vehicle buys roughly 200–300 leveraged loans and funds itself with tranches: AAA (about 60–65% of the stack), AA, A, BBB, BB, then equity. Interest and principal follow a **waterfall**. **OC/IC tests** (overcollateralization and interest coverage) divert cash away from equity toward senior notes when the pool deteriorates. *Clients:* banks, Japanese and US insurers (AAA/AA), credit funds (mezz), hedge funds and the manager's own risk-retention capital (equity). *Desk P&L:* structuring and arranging fees on new deals, secondary bid/ask, and warehouse financing. *Metric:* **discount margin** (spread to SOFR), **WAL**, and for mezz and equity, sensitivity to default and recovery scenarios (CDR / recovery).

### 1c. Securitized

**Agency MBS.** *What:* Pools of conforming mortgages guaranteed by Fannie, Freddie or Ginnie, so credit risk is about zero and the risk is **prepayment**. They trade forward as **TBA** (to-be-announced: coupon, agency and settle month agreed, with the specific pools delivered later), or as **specified pools** that carry a **pay-up** over TBA for slower prepays. **Negative convexity:** when rates fall, borrowers refinance, so you get par back just when you would want to hold the asset, and price gains are capped. When rates rise, prepays slow and duration extends, so you get longer exactly as prices fall. Economically, the investor is **short a call option** (the borrower's refi option) and is paid a spread (OAS) to bear that. *Clients:* banks (HQLA), money managers (the Agg index is about a quarter MBS), the Fed when it does QE, REITs (levered), overseas reserve managers. *Desk P&L:* TBA bid/ask, **dollar rolls** (selling the front month and buying the next; the "drop" reveals implied financing), spec-pool pay-ups, and CMO structuring. *Hedge:* **delta-hedge duration with swaps or Treasuries and re-hedge as duration moves** (this convexity hedging can amplify rate moves), or buy swaptions/options to hedge the short-convexity directly. *Metric:* **effective/OAS duration and convexity**, plus prepay speed (CPR/PSA).

**ABS.** *What:* Securitizations of auto loans, credit cards, student loans, equipment, and newer collateral (data centers, solar, fiber). Investors take credit risk, so credit enhancement (subordination, OC, excess spread, reserve accounts) is the protection. *Clients:* money managers, insurers, banks (AAA, short WAL). *Desk P&L:* new-issue structuring plus secondary. *Metric:* **spread to swaps/Treasuries**, **WAL**, and **CE coverage multiple** of expected losses.

### 1d. FX

**Spot.** *What:* Exchange of two currencies for T+2 settlement (T+1 for USD/CAD). Quoted as base/quote, for example EUR/USD 1.1233 = dollars per euro. The market is overwhelmingly electronic (EBS, Reuters Matching, single-dealer platforms). *Clients:* corporates (trade flows and repatriation), asset managers (hedging foreign holdings, rebalancing), macro funds, central banks. *Desk P&L:* bid/ask (fractions of a pip in majors), internalization (netting client flows against each other before going to market), and skew management. *Hedge:* offset in the interbank market. *Metric:* **delta / net open position** by currency.

**Forwards and FX swaps.** *What:* An outright forward locks an exchange rate for a future date. An FX swap is spot plus an opposite forward, which is effectively a collateralized loan in one currency against another. NDFs are cash-settled forwards for restricted currencies (INR, KRW, BRL, TWD). *Clients:* corporate treasurers hedging receivables, asset managers rolling share-class hedges, banks managing funding. *Desk P&L:* bid/ask on **forward points**, plus the funding desk's view on xccy basis. *Metric:* **forward points / rate-differential exposure (IR delta per currency)**.

**Covered interest parity (CIP) and cross-currency basis.** No-arbitrage requires **F = S × (1 + r_quote·T)/(1 + r_base·T)**. The higher-yielding currency trades at a forward discount, so carry is not free when hedged. In practice CIP has failed since 2008. The **xccy basis** (the spread added to one leg so parity holds) reflects USD funding scarcity and bank balance-sheet costs: arbitrage would need balance sheet, which is expensive. *Metric:* **basis in bp**.

### 1e. Equity and rates derivatives

**Options (equity and rates).** *What:* The right, not the obligation, to buy (call) or sell (put) at strike K. European options exercise only at expiry. American options exercise any time, which matters for puts and dividend-paying calls. *Clients:* asset managers (overwriting, protective puts, collars), hedge funds (vol arbitrage, event trades), corporates (buybacks via accelerated programs, converts), retail (listed, short-dated). *Desk P&L:* bid/ask in **vol points**, plus the flow desk's ability to warehouse and net risk, then hedge the residual greeks. *Hedge:* **delta-hedge** with the underlying. Hedging gamma and vega requires other options. *Metrics, by risk:*
- **Δ (delta)** = ∂V/∂S, the direction.
- **Γ (gamma)** = ∂²V/∂S², how fast delta changes. Long gamma profits from realized movement.
- **ν (vega)** = ∂V/∂σ, exposure to implied vol. This is the **one metric for an options desk**.
- **Θ (theta)** = time decay, the rent paid for gamma.
- **ρ (rho)** = rates exposure.

**Put-call parity (European).** **C − P = S − K·e^(−rT)** (subtract PV of dividends from S if the stock pays them). A long call plus a short put is a synthetic forward. A violation is an arbitrage. Q35 works one.

**Implied vs realized vol.** Implied vol is the σ that makes Black-Scholes match the market price, a forward-looking risk-neutral price. Realized vol is the annualized standard deviation of actual returns. Long a delta-hedged option earns roughly **½·Γ·S²·(σ_realized² − σ_implied²)·dt** per step. You are long the gap. Implied usually sits above realized: the **variance risk premium**, paid by hedgers to insurers of tail risk.

**Skew.** Implied vol differs by strike. Equity index skew is put-skewed (OTM puts richer) because of crash risk and structural demand for protection, and because vol rises when spot falls (spot-vol correlation is negative). FX skew depends on the pair: risk reversals show which way the market fears a jump. Rates skew depends on the regime (receiver vs payer demand).

**Swaptions.** *What:* An option to enter a swap. A **payer swaption** = the right to pay fixed (a call on rates). A **receiver** = the right to receive fixed (a put on rates). Named expiry × tenor: "1y10y" is a 1-year option on a 10-year swap. Quoted in **normal (bp) vol**. *Clients:* MBS investors and servicers (buying convexity), callable bond issuers (Agencies, which sell the call embedded in their debt and hedge it by buying swaptions), insurers (variable-annuity hedging), macro funds. *Metric:* **vega in bp-vol**, plus delta in DV01.

**Caps and floors.** A strip of caplets or floorlets: options on each period's floating fixing. A cap pays max(SOFR − K, 0)·α·N each period. *Clients:* floating-rate borrowers (commercial real estate and LBO borrowers buy caps, often lender-mandated). Banks and depositors buy floors. *Metric:* vega, delta.

**Variance swaps.** Payoff = N_var × (σ²_realized − K²_var), a pure bet on realized variance with no path-dependent delta hedging. Variance notional N_var = vega notional / (2K). Replicated by a strip of OTM options weighted 1/K², which is why the VIX formula looks the way it does. Payoff is convex in vol, so long variance gains more on a vol spike than a vega-equivalent vol swap. *Clients:* vol funds, dispersion traders. *Metric:* **vega notional**.

**Structured notes.** Bank-issued debt with an embedded derivative: principal-protected (zero-coupon bond + call), reverse convertibles / autocallables (bond + short put, which funds a high coupon), range accruals (bond + digital rate options). *Clients:* private banks, retail, Asian/European wealth channels. *Desk P&L:* the structuring margin (fair value below issue price) plus the bank's own funding spread. The issuing desk is left **long or short exotic risk** (autocall books leave dealers long vol and short correlation, and gap risk is the tail). *Metric:* vega, correlation, and gap risk for autocalls.

---

## 2. Live tape (as of 2026-10-20)

Treasury publishes par yields at the prior day's close. Market-traded items (VIX, MOVE, DXY, futures) are 10/19 closes plus intraday prints from about 11:15–11:45 ET on 10/20.

| Item | Level | As-of | Source |
|---|---|---|---|
| UST 2y | **4.77%** | 10/19 close | Treasury Daily Par Yield Curve |
| UST 5y / 7y | 4.94% / 5.04% | 10/19 close | Treasury Daily Par Yield Curve |
| UST 10y | **5.15%** | 10/19 close | Treasury Daily Par Yield Curve |
| UST 20y / 30y | 5.53% / **5.48%** (20y above 30y) | 10/19 close | Treasury Daily Par Yield Curve |
| UST 1y / 3m | 4.50% / 4.27% | 10/19 close | Treasury Daily Par Yield Curve |
| **2s10s** | **+38bp** (5.15 − 4.77) | 10/19 | Computed. Matches FRED T10Y2Y 0.38 |
| 5s30s / 2s5s10s fly (2×5y − 2y − 10y) | +54bp / −4bp | 10/19 | Computed |
| 10y TIPS real yield / 10y breakeven | 2.80% / **2.35%** | 10/19 | Treasury Real Yield Curve. BE computed |
| SOFR | **3.87%** | 10/19 | NY Fed via FRED (SOFR) |
| EFFR | 3.88% | 10/19 | NY Fed via FRED (EFFR) |
| **Fed funds target** | **3.75–4.00%** (hiked 25bp, effective 2026-09-17) | 10/20 | FRED DFEDTARL/DFEDTARU |
| Market path, ZQ | Oct-28 hike 18%; Dec-9 hike 90.2% (implied 4.150%); Mar-27 implied 4.431%; Sep-27 implied 4.665% | snapshot 10/20 01:14 ET | Kenneth's FOMC dashboard, from CME ZQ |
| Market path, live intraday check | ZQX26 96.075 → Nov avg 3.925% (= 18% Oct hike). ZQZ26 95.925 → post-Dec 4.136% (**~84%** Dec hike) | 10/20 ~11:40 ET | Yahoo/CME futures. Computed (Q13) |
| SOFR futures strip, SR3 Z26→U28 | 4.245 / 4.52 / 4.67 / **4.72** / 4.70 / 4.685 / 4.67 / 4.66% | 10/20 ~11:40 ET | Yahoo/CME. Rate = 100 − price |
| Priced peak vs today | **+85bp** (4.72% vs 3.87% SOFR) | 10/20 | Computed |
| IG OAS (ICE BofA US Corp) | **87bp** | 10/19 | FRED BAMLC0A0CM |
| HY OAS (ICE BofA US HY) | **329bp** | 10/19 | FRED BAMLH0A0HYM2 |
| HY/IG ratio | 3.78x (96th pct of 3y window) | 10/19 | Computed from FRED (3y window, 783 obs) |
| VIX | 18.44 close / **17.87** intraday | 10/19 / 10/20 11:30 ET | CBOE via FRED VIXCLS; Yahoo ^VIX |
| MOVE | 101.30 close / **102.37** intraday | 10/19 / 10/20 11:17 ET | ICE via Yahoo ^MOVE |
| DXY | 101.98 close / **101.75** intraday | 10/19 / 10/20 11:35 ET | ICE via Yahoo DX-Y.NYB. Reuters had 101.99 on 10/15 |
| EUR/USD / USD/JPY | 1.1233 / 158.20 | 10/20 ~11:45 ET | Yahoo |
| €STR / ECB deposit rate | 2.441% / 2.50% | 10/19 / 10/20 | ECB Data Portal |
| Sep CPI (released 10/14) | headline **3.7%** y/y, core **2.6%** y/y | Sep 2026 | BLS via FRED CPIAUCSL/CPILFESL (computed 3.72% / 2.57%), confirmed by InvestingLive |

**What the tape says, in one paragraph.** The Fed hiked in September into a supply-driven inflation shock: headline CPI is 3.7% but core is 2.6%, so the gap is energy. The market prices about two more hikes by mid-2027, with zero cut probability in futures. SOFR options (Atlanta Fed, 10/16) still put 10–14% on cuts by mid-2027, so futures understate the left tail. The curve is upward-sloping and bear-steepened: 10y at 5.15%, near the 5.35% 24-year high printed around Oct 8 (Reuters via tradingeconomics). The 20y trades above the 30y, a supply/liquidity kink. Credit has **decompressed** sharply. Since 9/18, IG widened 10bp (77→87) while HY widened **61bp** (268→329), consistent with idiosyncratic AI-capex credit stress (CoreWeave CDS ~1,100bp per Kenny's 10/19 close read, *unverified* here). Rates vol (MOVE ~102) is elevated relative to equity vol (VIX ~18).

### Pitch a trade: rates. 2s10s steepener, DV01-neutral (buy 2y, sell 10y)

- **Structure:** For every $10mm of 10y sold, buy **$41.0mm of 2y** (DV01 $774 vs $189 per $1mm; Q9). Leg DV01 is about **$7,740/bp**.
- **Why:** (1) The front end already prices about +85bp of hikes to a 4.72% peak, with zero cut probability in futures, against options pricing a 10–14% cut tail. The asymmetry favours owning the 2y. (2) Inflation is supply-driven (core 2.6% vs headline 3.7%), so if oil keeps fading or growth cracks, the front end rallies hardest: a **bull steepener**. (3) If term premium and fiscal supply keep pushing the long end, you get a **bear steepener** and the trade still works. It wins in two of the three regimes.
- **Carry + roll:** Long 2y carry (4.77 − 3.87 repo)/1.886 ≈ **+47.7bp/yr**. Short 10y carry costs (5.15 − 3.87)/7.74 ≈ **−16.5bp/yr**. 2y roll-down is +27bp/yr (1y–2y slope). 10y roll is 3.7bp/yr, a cost on the short. Net ≈ **+54.5bp/yr of spread, about 13.6bp per quarter, about $105k per quarter** on this sizing. You get paid to wait. The honest caveat: the 2y roll-down is exactly the hikes the forwards price. If the Fed delivers the strip, the roll never shows up. Carry plus roll is your breakeven, not free money.
- **Risk:** A **bear flattener**. A hot Nov-10 CPI or a hawkish December SEP pushes the 2y up faster than the 10y; the classic late-hiking-cycle shape. A 10bp flattening costs about $77k on this sizing.
- **Stop:** 2s10s below **+25bp**. Take profit at +60bp.

### Pitch a trade: credit. HY/IG compression, beta-weighted (long HY risk, short IG risk)

- **Structure:** Sell 5y CDX HY protection (long risk), buy 5y CDX IG protection (short risk), with DTS-weighted notionals: N_IG/N_HY = (SD_HY × S_HY)/(SD_IG × S_IG) = (4.0 × 329)/(4.6 × 87) ≈ **3.3x**. The spread durations (SD) are *estimated*, and the spreads are cash OAS proxies. **Pull live CDX levels first.**
- **Why:** HY/IG is at **3.78x, the 96th percentile** of the 3-year window, after HY widened 61bp versus IG's 10bp in a month. The move is concentrated in AI-infrastructure and energy-sensitive names rather than a broad default wave, and HY fundamentals have been carrying 5%+ base rates. If the stress stays idiosyncratic, the ratio mean-reverts. On DTS weighting you are hedged against a uniform proportional move.
- **Risk:** This is the start of a default cycle: the Fed hikes into 5%+ long yields, refinancing walls hit HY issuers, and AI-capex credit contagion spreads beyond CoreWeave-class names. Decompression can run well past a 3-year high. **The 96th percentile is window-dependent:** the window covers a benign regime, so the ratio is not calibrated against recessions. Treat "stretched" as unverified against long history.
- **Stop:** ratio above 4.0x, or HY OAS above 375bp.

---

## 3. Drill bank (40 questions, basic to hard)

### Basics (Q1–Q10)

**Q1. [concept] Why do bond prices fall when yields rise, and why is the price/yield curve not a straight line?**
Price is the PV of fixed cash flows, P = Σ CF_t/(1+y)^t, so a higher discount rate means a lower PV. The curve is convex because the derivative −dP/dy shrinks as y rises: each extra bp hurts less at high yields, since cash flows are already heavily discounted. Convexity means the bond gains more on a rally than it loses on an equal-size sell-off.

**Q2. [concept] What is DV01 and why does a desk think in DV01 instead of notional?**
DV01 is the dollar change in value for a 1bp yield move: DV01 = ModDur × Price × Notional × 0.0001. $10mm of 2y and $10mm of 10y carry very different risk (about $1.9k vs $7.7k per bp at today's yields; Q9). Risk limits, hedge ratios and P&L attribution all run on DV01, so notional on its own says almost nothing.

**Q3. [markets] Where are the 10y and 2s10s today, and what does the curve shape tell you?**
10y 5.15%, 2y 4.77%, so 2s10s is +38bp (Treasury, 10/19 close). The curve is positively sloped and has been bear-steepening: long yields rose on term premium and supply even as the Fed hiked (target 3.75–4.00% since September). Futures price about +85bp more to a 4.72% SOFR peak. The front end tells you the Fed is still tightening; the long end tells you investors want more compensation for inflation and fiscal risk.

**Q4. [math] Price a 10-year Treasury with a 5.00% semiannual coupon at a 5.15% yield.**
P = Σ_{i=1}^{20} 2.5/(1.02575)^i + 100/(1.02575)^20 = **98.839**. Sanity check: coupon below yield, so the bond prices below par.

**Q5. [concept] Macaulay vs modified vs effective duration. When do you use each?**
- **Macaulay:** the PV-weighted average time to cash flows, in years.
- **Modified:** Macaulay/(1 + y/f), the % price change per unit yield change. Use it for option-free bonds.
- **Effective:** (P₋ − P₊)/(2·P₀·Δy), computed by reshocking a model. Use it when cash flows depend on rates: callables, MBS, anything with optionality. Modified duration is wrong for MBS because prepayments change the cash flows.

**Q6. [math] For the Q4 bond, compute Macaulay and modified duration and the DV01 on $10mm.**
Macaulay = **7.976 years**. Modified = 7.976/1.02575 = **7.775**. DV01 = 7.775 × 98.839 × 0.0001 = **$0.0769 per $100**, so **$7,685 per bp on $10mm**. A numeric bump of ±1bp gives the same 0.07685.

**Q7. [math] Use duration and convexity to estimate the Q4 bond's price after +100bp, and compare with the exact price.**
Convexity = 73.35.
- Duration only: 98.839 × (1 − 7.775 × 0.01) = **91.154**.
- Adding convexity: + ½ × 73.35 × 0.0001 × 98.839 → **91.517**.
- Exact reprice at 6.15%: **91.505**.
The convexity term recovers about 0.36 points. For −100bp: duration-only 106.524, with convexity 106.887, exact 106.899. Duration alone understates the gain and overstates the loss, which is positive convexity at work.

**Q8. [concept] Who is long and who is short convexity, and why does it matter for markets?**
Long convexity: plain bonds and option buyers. Short convexity: MBS holders (short the borrower's refi call), callable-bond investors, option sellers. MBS investors delta-hedge as duration extends: in a sell-off they must sell duration (pay fixed or sell Treasuries), which pushes yields higher. That **convexity hedging** amplifies big rate moves. It is also why MBS spreads widen when rate vol (MOVE) rises.

**Q9. [math] Build a DV01-neutral 2s10s steepener at today's yields. How much 2y do you buy per $10mm of 10y sold?**
Price par bonds at today's yields:
- 2y (4.77%): ModDur 1.886, DV01 $188.6 per $1mm.
- 10y (5.15%): ModDur 7.74, DV01 $774.0 per $1mm.
Ratio = 774.0/188.6 = 4.10, so buy **$41.0mm of 2y** against $10mm of 10y. Leg DV01 is about $7,740/bp. P&L ≈ $7,740 × Δ(2s10s in bp).

**Q10. [math] What are the 3-month carry and roll on that steepener?**
Use SOFR 3.87% as the repo proxy. Carry in yield terms = (y − repo)/ModDur:
- 2y: (4.77 − 3.87)/1.886 = 47.7bp/yr.
- 10y: (5.15 − 3.87)/7.74 = 16.5bp/yr, which you give up on the short.
Roll = curve slope over the roll period:
- 2y rolls toward 1y: (4.77 − 4.50)/1 = 27.0bp/yr.
- 10y rolls toward 7y: (5.15 − 5.04)/3 = 3.7bp/yr.
Net = (47.7 − 16.5) + (27.0 − 3.7) = **54.5bp/yr ≈ 13.6bp per quarter ≈ $105k per quarter**.

### Intermediate (Q11–Q25)

**Q11. [concept] What is repo, what's the difference between GC and special, and why does a bond go special?**
Repo is a secured overnight or term loan against bond collateral. GC repo is collateral-agnostic and trades near SOFR (3.87%). A bond goes **special** when demand to borrow that exact issue is high: heavy shorting, CTD for futures delivery, or a recent auction. Its repo rate falls below GC, so owning it earns extra funding value. That's why on-the-runs trade rich.

**Q12. [concept] How do Treasury futures work? Explain CTD, conversion factor, gross basis and net basis.**
The short can deliver any bond in the basket. Invoice = F × CF + AI. The conversion factor normalizes bonds to a 6% yield. The CTD is the bond with the highest implied repo rate, equivalently the lowest net basis.
- Gross basis = Cash − F × CF.
- Net basis = gross basis − carry (coupon income − repo cost).
Net basis is about the value of the short's delivery options (quality/switch, timing, wildcard). Basis traders go long cash and short futures, earning the implied repo minus actual repo, levered through repo.

**Q13. [math] ZQZ26 (December fed funds) is 95.925 and ZQX26 (November) is 96.075. What hike probability does the market put on December 9?**
- November average = 100 − 96.075 = 3.925%. That is the post-Oct-28 rate, since the whole month follows the meeting. EFFR is 3.88% today, so the Oct hike probability = (3.925 − 3.88)/0.25 = **18%**.
- December average 4.075% = (9 days × 3.925 + 22 days × post)/31, so post = (4.075 × 31 − 3.925 × 9)/22 = **4.136%**.
- Priced move = 21.1bp, so the Dec hike probability is about **84.5%** (live, 10/20 ~11:40 ET). Kenneth's 01:14 ET snapshot showed 90.2%; the difference is intraday repricing plus averaging conventions.

**Q14. [math] Using the SR3 strip, what's the fair fixed rate on a 2-year SOFR swap starting December 2026?**
Forwards Z26–U28: 4.245, 4.52, 4.67, 4.72, 4.70, 4.685, 4.67, 4.66%, with α = 0.2528 per quarter. Build discount factors D_i = D_{i−1}/(1 + α·f_i). Par rate = Σ α·f_i·D_i / Σ α·D_i = **4.606%**, with annuity 1.92. A swap rate is a DF-weighted average of forwards. No convexity adjustment is applied; it would lower the rate by about 1bp at this tenor (Q16).

**Q15. [concept] Give the intuition for the fixed rate on a swap. What does paying fixed mean for risk?**
At inception, PV(fixed) = PV(float). The floating leg plus a notional at the end is worth par, so the fixed rate is the **par coupon**: the single rate that gives the same PV as the expected floating fixings, a DF-weighted average of forwards. Paying fixed is short duration. You gain if rates rise, like shorting a bond, with DV01 about equal to annuity × notional × 1bp. Receiving fixed is long duration.

**Q16. [math] Why do futures rates need a convexity adjustment against FRA/swap forwards, and how big is it?**
Futures are marked to market daily. When rates rise, the short future gains and reinvests that cash at higher rates; when rates fall, the losses are financed cheaply. That is an edge to the short, so futures rates sit **above** forwards. Ho-Lee approximation: adj ≈ ½σ²·T₁·T₂. With σ = 100bp normal vol (*hypothetical*), T₁ = 2, T₂ = 2.25: ½ × 0.01² × 2 × 2.25 = **2.25bp**. It grows with the square of maturity, so it matters a lot past 5y.

**Q17. [markets] Why are swap spreads negative, and what are they now?**
Spot 2y SOFR swap ≈ **4.55%** (approximation: a 57-day stub at about 3.93% plus SR3 forwards, annuity-weighted). The 2y UST is 4.77%, so the 2y swap spread is about **−22bp** (*approximate*; conventions differ by a few bp, so verify against a dealer screen). Negative spreads exist because dealers' balance sheets are expensive (SLR), heavy Treasury supply must be absorbed, and a swap needs no balance sheet. Owning a Treasury and paying fixed (a "long swap spread") should earn the spread but is capital-intensive, so the arbitrage does not close it.

**Q18. [math] What's the 2s5s10s butterfly today? What's the difference between a 50/50 fly and a DV01-neutral fly?**
Fly = 2 × 4.94 − 4.77 − 5.15 = **−4bp**. The belly is rich (low yield) relative to the wings. A DV01-neutral fly sets belly DV01 = sum of wing DV01s, but leaves a slope bias. A **50/50 fly** splits the belly's DV01 half to each wing, which makes it neutral to both level and a symmetric slope move, so it isolates curvature. PCA weights are the desk standard.

**Q19. [math] What's the 10y breakeven inflation rate and what's in it?**
5.15% nominal − 2.80% real = **2.35%**. The breakeven equals expected inflation + the inflation risk premium − the TIPS liquidity premium. Breakeven at 2.35% while headline CPI runs 3.7% says the market believes the energy shock is transitory, or that the Fed will crush it.

**Q20. [markets] Pitch me a rates trade.**
See the Section 2 steepener: buy $41mm of 2y against $10mm of 10y. Hike pricing is one-sided (+85bp, zero cut probability in futures, 10–14% in options). The trade carries and rolls about 13.6bp per quarter. Risk is a bear flattener on hot CPI; stop at +25bp. Deliver it in 45 seconds: view, structure, carry, catalyst, risk, stop.

**Q21. [concept] G-spread vs I-spread vs Z-spread vs OAS.**
- **G-spread:** yield minus the interpolated Treasury yield.
- **I-spread:** yield minus the interpolated swap rate.
- **Z-spread:** the constant spread over the whole Treasury/swap zero curve that reprices the bond.
- **OAS:** the Z-spread after removing embedded option value, computed across simulated rate paths.
Use OAS for callables and MBS. For bullets, Z-spread ≈ OAS.

**Q22. [math] You own $10mm of an IG bond with spread duration 7. Spreads widen 15bp. What's the P&L?**
−7 × 0.0015 × $10mm = **−$105,000**. CS01 = $7,000/bp. For context, IG index OAS moved +10bp in the month since 9/18 (FRED).

**Q23. [math] Back out risk-neutral default probabilities from IG and HY spreads.**
Credit triangle: h ≈ S/(1 − R), with R = 40% (*assumed*).
- IG at 87bp: h = 1.45%/yr, 5y PD = 1 − e^(−5h) = **7.0%**.
- HY at 329bp: h = 5.48%/yr, 5y PD = **24.0%**.
These are risk-neutral, so they include risk and liquidity premia and overstate actual (physical) defaults. That gap is the premium credit investors earn.

**Q24. [math] A 5y CDS trades at a 700bp spread with a standard 500bp coupon. What's the upfront?**
h = 0.07/0.6 = 11.67%. With r = 3.87%, RPV01 = Σ 0.25·e^(−(r+h)·0.25i) over 20 quarters = **3.41**. Upfront ≈ (S − C) × RPV01 = 2% × 3.41 = **6.82 points**, paid by the protection buyer. Note that RPV01 is well below 5 because high hazard plus discounting shortens the expected premium stream.

**Q25. [concept] What is the CDS-bond basis and how do you trade a negative basis?**
Basis = CDS spread − bond spread (Z or par-equivalent). Negative basis means the bond is cheap relative to CDS. Buy the bond and buy CDS protection, locking in the spread pickup with the default risk hedged. The trade is funded in repo, so it blows up when funding costs spike, as in 2008. Basis is driven by funding, the delivery option, supply, and cash-bond liquidity.

### Advanced (Q26–Q40)

**Q26. [concept] Why would a PM use CDX instead of buying or selling bonds, and what is the roll?**
CDX trades in large size at tight bid/ask, can be shorted without borrowing bonds, and is pure spread exposure with no rate risk. A new series launches every March and September, rebalancing names. The on-the-run carries the liquidity premium, so hedgers "roll" by selling the old series and buying the new.

**Q27. [concept] Walk me through a CLO.**
A manager buys about 200–300 broadly syndicated loans (B/B+ average), funded roughly 60–65% with AAA and then down the stack to about 8–10% equity. Interest flows through the waterfall to each tranche in order, with the residual to equity. If OC or IC tests fail (from defaults or CCC buckets above about 7.5%), cash diverts to pay down senior notes. AAA buyers are banks and insurers wanting spread for low risk. Equity is a levered bet on loan spreads minus liability costs, with a reinvestment-period option.

**Q28. [markets] Pitch me a credit trade.**
See Section 2: HY/IG compression via CDX, DTS-weighted about 3.3x IG notional per HY. The ratio is 3.78x, the 96th percentile of 3 years, after HY widened 61bp vs IG's 10bp. The risk is a real default cycle, and the 3-year percentile is not calibrated to recessions. Saying that unprompted is what separates you from people who memorized the pitch.

**Q29. [concept] Explain agency MBS negative convexity and how the desk hedges it.**
The borrower holds a free call: refinance at par. When rates fall, prepays accelerate and duration shortens, so price is capped near par plus a small premium. When rates rise, prepays slow and duration extends. The investor is short a call and paid OAS for it. Desks hedge duration dynamically with swaps or Treasuries and buy swaptions for the gamma. TBAs also hedge spec pools. In a big rate move this delta hedging is pro-cyclical.

**Q30. [math] Convert CPR to SMM. What SMM is 10% CPR? What is 100% PSA at maturity?**
SMM = 1 − (1 − CPR)^(1/12).
- 10% CPR gives **0.874%** of the remaining balance prepaid per month.
- 100% PSA ramps from 0.2% CPR in month 1 by 0.2% per month to 6% CPR at month 30 and flat after; 6% CPR = **0.514%** SMM.

**Q31. [concept] How does ABS credit enhancement work?**
Losses hit in this order:
1. Excess spread: collateral yield minus bond coupons minus fees.
2. Overcollateralization: collateral above note balance.
3. Reserve account.
4. Subordination: junior tranches absorb losses before senior.
AAA tranches are sized so CE covers base-case losses many times over (rating agencies stress at multiples of expected loss).

**Q32. [math] Compute the 1-year EUR/USD forward from CIP using today's rates.**
- Spot = 1.1233 (10/20).
- r_USD = 4.50%, the 1y UST (Treasury, 10/19).
- r_EUR = 2.95% annual, from the ECB AAA 1y spot rate of 2.909% continuously compounded, converted (ECB, 10/19).
F = 1.1233 × 1.0450/1.02952 = **1.1402**, so forward points ≈ **+169 pips**. EUR trades at a forward *premium* because USD rates are higher. A USD-based investor hedging EUR assets earns about 155bp/yr from the hedge. Using O/N rates for 3 months (SOFR 3.87%, €STR 2.441%): F₃ₘ = 1.1273, about +40 pips. These are government/OIS proxies; real points also embed xccy basis.

**Q33. [concept] Why does CIP fail, and what does xccy basis tell you?**
Arbitraging a basis means borrowing USD, swapping into EUR, and lending EUR (or the reverse), which uses balance sheet. Post-2008 leverage ratios and quarter-end window dressing make that capital expensive, so the deviation persists. A deeply negative EUR/USD or JPY/USD basis means global USD funding demand (Japanese lifers, European banks) is paying a premium for dollars. Watch it at quarter-ends and in stress.

**Q34. [math] You sell EUR 10mm 1y forward at 1.1402, and spot is unchanged at expiry. What's your P&L, and what does it say about carry?**
You deliver EUR and receive $11.402mm. You buy EUR back at spot 1.1233 for $11.233mm. P&L = **+$169k**. That is the rate differential: being short the low-yielder and long the high-yielder earns carry if spot does not move. Uncovered interest parity says spot should depreciate by the differential, but empirically it often doesn't, which is the carry-trade premium. You are short crash risk.

**Q35. [math] S = 100, K = 100, r = 4% (continuous), T = 1, no dividends. Call = 10.50, put = 6.00. Is there an arbitrage? Trade it.**
Parity: C − P should equal 100 − 100·e^(−0.04) = **3.921**. Observed: 10.50 − 6.00 = 4.50. The call is rich relative to the put by **0.579**. Trade: sell the call, buy the put, buy the stock, and borrow PV(K) = 96.079. Today's cash flow = +10.50 − 6.00 − 100 + 96.079 = **+0.579**. At expiry the position is worth exactly K in every state, which repays the loan. Riskless profit is 0.579 per share before costs. In practice, check borrow costs, dividends and early exercise on American options.

**Q36. [math] You're short 100 ATM calls (100 shares each). S = 100, K = 100, T = 3m, r = 4%, σ = 20% (*hypothetical*). Delta-hedge, then the stock moves to 102. What do you do and what's your P&L?**
- Black-Scholes: call = 4.485, Δ = **0.5596**, Γ = 0.0395.
- Short 10,000 options gives delta −5,596, so **buy 5,596 shares**.
- At S = 102, Δ = 0.6361, so **buy 765 more** shares. You are short gamma: you buy high and will sell low.
- Hedged P&L ≈ −½·Γ·(ΔS)²·10,000 = −½ × 0.0395 × 4 × 10,000 ≈ **−$789**. Exact reprice: **−$774**.
Theta is what compensates you. You make money if realized vol < 20%.

**Q37. [math] Convert VIX 17.87 and MOVE 102 into expected daily moves.**
- VIX: 17.87/√252 = **1.13% per day** one-sigma for the S&P.
- MOVE (normal bp vol on a Treasury basket): 102.37/√252 = **6.4bp per day**.
A 10y daily move above about 13bp is a 2-sigma day. MOVE/VIX is elevated: rates are the stressed asset class right now, not equities.

**Q38. [concept] Implied vs realized vol and skew. Where does a delta-hedged option's P&L come from, and why are equity puts expensive?**
Hedged P&L ≈ Σ ½·Γ·S²·(σ²_realized − σ²_implied)·dt, gamma-weighted, so it depends on path *and* where spot is when it moves. Put skew comes from negative spot-vol correlation, crash risk, and structural buyers (pension and insurance hedges, collars) against few natural sellers. Realized below implied most of the time is the variance risk premium that vol sellers earn and give back in tails.

**Q39. [math] Variance swap: $100k vega notional, strike 18. Realized vol comes in at 22. Payoff?**
N_var = vega/(2K) = 100,000/36 = **2,777.8**. Payoff = 2,777.8 × (22² − 18²) = 2,777.8 × 160 = **$444,444**. A vol swap would pay 100,000 × 4 = $400,000. The extra $44k is convexity: variance is convex in vol, so long var gains more on spikes and loses less on lulls than vega-equivalent vol. The dealer charges for this, so var strikes sit above ATM implied.

**Q40. [math/concept] (a) Price an ATM 1y10y swaption straddle in normal vol. (b) Decompose a 5y principal-protected note.**
(a) ATM normal straddle ≈ σ_n·√T·√(2/π)·Annuity. With σ_n = 100bp/yr (*hypothetical*, about where MOVE sits) and a 10y annuity of about 7.7 (*estimated*): 100 × 0.7979 = **79.8bp running**, which is 0.0080 × 7.7 ≈ **6.14 points upfront**. Breakeven: the 10y swap rate must move about ±80bp in a year.
(b) The 5y zero at the 4.94% 5y UST is 100/(1.0247)^10 = **78.35**, which leaves an option budget of **21.65 points** before the bank's margin and funding spread. High rates make principal-protected notes attractive: more budget means more call participation. Structured-note supply rises when rates rise, and dealers end up long the vol they bought from the street to hedge.

---

## Sensitivity: what moves this primer most

The front end of the curve. Every live number in the trade ideas and in Q10, Q13, Q14 and Q17 runs off the SOFR/ZQ strip. One Nov-10 CPI surprise can move the December hike probability 20–30pp (it went to about 50% for October after the 10/14 CPI, then back to 18%, per Reuters 10/15). That reprices the 2y by roughly 5–8bp, which is ±$40–60k on the steepener sizing. Re-pull Section 2 before every interview.

## What this doesn't capture

- No CDX or single-name CDS quotes (paywalled). The credit trade uses cash OAS as a proxy.
- No dealer swap-rate screens. The swap rates and swap spreads are strip-derived approximations.
- No SOFR swaption vol surface. The swaption math uses a hypothetical 100bp vol.
- No MBS current-coupon spread.
- The 3-year FRED window on ICE spread data is too short to call a level stretched against recessions.
- Hedge-ratio betas (DTS spread durations) are estimated, not regressed.

## Next pass

1. Pull CDX IG/HY on-the-run levels and the MBS current coupon (e.g. from bank research shared via Seton Hall or the Bloomberg terminal).
2. Re-run Section 2 the morning after the Oct-28 FOMC.
3. Pull the swaption surface for Q40.

## Sources (accessed 2026-10-20)

1. **US Treasury, Daily Par Yield Curve and Daily Real Yield Curve.** https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/2026/all?type=daily_treasury_yield_curve&field_tdr_date_value=2026&page&_format=csv. 2y/5y/7y/10y/20y/30y/1y/3m and TIPS real yields, 10/19 close. Tier: primary.
2. **FRED (St. Louis Fed).** Series DGS2, DGS10, DGS30, T10Y2Y, SOFR, EFFR, DFEDTARL, DFEDTARU, BAMLC0A0CM, BAMLH0A0HYM2, VIXCLS, CPIAUCSL, CPILFESL: https://fred.stlouisfed.org/graph/fredgraph.csv?id=<series>. Rates, target range, OAS, VIX, CPI. Tier: primary/aggregator.
3. **Yahoo Finance chart API.** ^MOVE, DX-Y.NYB, ^VIX, EURUSD=X, USDJPY=X, SR3Z26–SR3U28 (CME), ZQX26/ZQZ26/ZQF27 (CBOT): https://query1.finance.yahoo.com/v8/finance/chart/<ticker>. Intraday 10/20. Tier: scraped.
4. **FOMC dashboard (Kenneth's engine).** https://fomc-dashboard-sigma.vercel.app/fed. ZQ meeting-by-meeting path and Atlanta Fed SOFR-options cross-check; snapshot 10/20 01:14 ET. Tier: derived.
5. **ECB Data Portal.** €STR (EST), deposit facility rate (FM DFR), AAA 1y spot yield (YC SR_1Y): https://data-api.ecb.europa.eu/service/data/. Tier: primary.
6. **Reuters via Hargreaves Lansdown, "Dollar retreats from 18-month high as Treasury yields dip; Fed hike bets ease," 2026-10-15.** https://www.hl.co.uk/news/dollar-retreats-from-18-month-high-as-treasury-yields-dip-fed-hike-bets-ease. Oct-hike odds to 50% after CPI; Warsh as chair; DXY 101.99. Tier: trade.
7. **InvestingLive, "US September CPI 3.7% vs 3.6% expected."** https://investinglive.com/news/us-september-cpi-vs-3-6-expected-0/. CPI corroboration. Tier: trade.
8. **Trading Economics.** https://tradingeconomics.com/united-states/government-bond-yield/news/590525. 10y 24-year high of 5.35% around Oct 8. Tier: trade.
9. **Columbia Threadneedle, hyperscaler issuance note.** https://www.columbiathreadneedle.com/en/ch/intermediary/insights/hyperscaler-debt-issuance-a-technical-opportunity-in-investment-grade-credit/. $256bn of hyperscaler IG issuance YTD (Sep 2026); tech spreads wide on technicals. Tier: trade.
10. **J.P. Morgan AM, "Can credit markets absorb the AI buildout."** https://am.jpmorgan.com/us/en/asset-management/adv/insights/market-insights/market-updates/on-the-minds-of-investors/can-credit-markets-absorb-the-ai-buildout. Tech spreads trading wider than the IG benchmark. Tier: trade (read before a JPM AM conversation).
11. **Kenny markets read, 2026-10-19 close.** C:\Users\lionelke\Downloads\JARVIS\areas\personal\kenny\commentary.md. CoreWeave CDS context (unverified here). Tier: internal.
