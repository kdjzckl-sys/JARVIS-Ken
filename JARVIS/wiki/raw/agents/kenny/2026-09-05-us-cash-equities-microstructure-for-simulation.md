---
agent: kenny
query: US cash equities market microstructure to S&T desk depth — the mechanics a realistic trading simulator must model
date: 2026-09-05
subject: US cash equities market structure (Reg NMS, venues, order types, tick/lot, auctions, LULD, fees, MM obligations)
output_type: other
top_number: off-exchange >50% of consolidated volume (50.84% per Cboe, 2026); tick regime unchanged at $0.01 until Nov 2027
sensitivity_driver: flow toxicity by venue — a lit maker sees the residual after wholesalers internalize >90% of marketable retail flow
data_freshness: 2026-09-05
---

# US cash equities microstructure: the mechanics a realistic simulator has to model

**VERIFY:** three load-bearing claims worth an adversarial pass before you hard-code them —
1. The 2024 tick-size / access-fee amendments are postponed to the **first business day of November 2027**, so the operative access-fee cap today is still **$0.0030/share**, not the $0.001 printed in the current CFR text.
2. **Rule 611 (order protection) and Rule 610(e) (locked/crossed) are under an active SEC rescission proposal** (June 11, 2026; comments closed Aug 17, 2026). If adopted, two structural constraints your sim would otherwise model as permanent become optional.
3. The **venue-level market share splits** below (IEX at 4.20% in particular) come from a single rendered snapshot of Cboe's market-share tool and look off versus IEX's historical ~2%. The >50% off-exchange headline is confirmed; the per-exchange decomposition is not.

---

## Setup

Time-sensitive. Everything below that is a number, a date, or a rate was pulled live on **2026-09-05**. Framework mechanics (how a peg reprices, how a limit state works) are structural and stable; regulatory status is not — three separate pieces of Reg NMS moved between my training cutoff and today, and two of them move again inside your build horizon.

Two things to say before the body.

**First, a framing correction.** You asked "what Rule 201 does to a market maker's ability to quote on the **bid** side." Rule 201 restricts the **display or execution of short sale orders at or below the national best bid** — it constrains the *sell* side directly. It places no direct restriction on bidding. The bid-side effect is second-order and runs through inventory: when Rule 201 is on, the maker cannot lay off a long by shorting into the bid, cannot re-establish a short at the bid, and so rationally bids thinner and lower. That's a real effect and worth modeling, but if you code it as "bid side gets restricted" you'll get the mechanics backwards. Details in §8.

**Second, a scoping correction.** Your simulator currently models one price-time-priority book with a hidden fair value. The single largest realism gap is not order types or fees — it is that **on a real day, a lit market maker never sees the marketable retail flow at all.** More than 90% of marketable retail orders are internalized off-exchange before they reach a lit book (unverified — single academic source, §2). The flow arriving at your simulated book is the *residual* after the least-toxic slice has been skimmed. Your mixed-flow generator is currently modeling the whole distribution; a lit book sees the right tail of it. That is the #1 item in the ranked list at the end.

---

## 1. Reg NMS: NBBO, order protection, trade-through, locked/crossed

### (a) What it is

**NBBO** — the highest protected bid and lowest protected offer across all trading centers. A quote is *protected* only if it is (i) displayed, (ii) automated (immediately and automatically executable), and (iii) the best bid/offer **of a national securities exchange or association**. Consequences your sim should internalize: a dark pool's midpoint has no protection; a hidden order has no protection; and — historically — an odd lot had no protection. Since the 2020 MDI rule and the 2026 SIP go-live, **odd lots that aggregate to at least a round lot are included in the calculation of the NBB/NBO and protected bid/offer**, disseminated at the least aggressive price of the aggregated lots (17 CFR 242.600(b), current text, accessed 2026-09-05).

There is now also a separately disseminated **best odd-lot order to buy / to sell**: the highest-priced odd-lot buy priced *above* the NBB and the lowest-priced odd-lot sell priced *below* the NBO. Ties break first by size (largest wins), then by time (17 CFR 242.600(b)(69)). This is a *quote* disseminated alongside the NBBO — it is not protected, and it is not the NBBO.

**Rule 611 (order protection / trade-through).** A trading center must have written policies reasonably designed to prevent executions on that center at prices inferior to protected quotations elsewhere, and must surveil the effectiveness of those policies (17 CFR 242.611(a)). Note the construction: it is a *policies-and-procedures* rule on the **trading center**, not a per-order prohibition on the trader.

The nine exceptions, verbatim in substance from 17 CFR 242.611(b):

| # | Exception |
|---|---|
| (b)(1) | The venue displaying the protected quote was experiencing a failure, material delay, or malfunction ("self-help") |
| (b)(2) | Not a "regular way" contract |
| (b)(3) | **Single-priced opening, reopening, or closing transaction** by the trading center |
| (b)(4) | Executed while the market was **crossed** (protected bid > protected offer) |
| (b)(5) | Execution of an order identified as an **intermarket sweep order (ISO)** |
| (b)(6) | The venue **simultaneously routed ISOs** to take the full displayed size of every better protected quote |
| (b)(7) | **Benchmark trade** — price not based directly or indirectly on the quote at execution, material terms not reasonably determinable at commitment (VWAP, guaranteed close, etc.) |
| (b)(8) | **Flickering quote** — the traded-through venue displayed, within **one second** prior, a BBO equal to or inferior to the trade price |
| (b)(9) | **Stopped order** — customer account, customer agreed to the price order-by-order, and the print was better than the NBB (buy) / NBO (sell) at execution |

**ISO definition** (17 CFR 242.600(b)(47)): a limit order marked as an ISO, sent simultaneously with additional ISO-marked limit orders routed to execute against the **full displayed size** of every protected quote priced better than the ISO's limit. The sweeper takes on the compliance obligation; the receiving venue is allowed to fill it immediately without checking away markets. That is the mechanism that makes a multi-venue sweep legal in one shot.

**Rule 610(e) (locked and crossed).** Each exchange and association must have rules requiring members to reasonably avoid displaying quotes that lock or cross a protected quotation, to assure reconciliation of locked/crossed quotes, and to prohibit a *pattern or practice* of locking/crossing (17 CFR 242.610(e), accessed 2026-09-05). Note that the 2024 amendments inserted a new 610(d) (fee determinability), which **renumbered locked/crossed from (d) to (e)**. Older commentary citing "Rule 610(d) locked/crossed" is pre-2024.

### (b) Current status — and this is the live one

On **June 11, 2026** the SEC proposed to **rescind Rule 611 in its entirety and rescind Rule 610(e)**, replacing intermarket price protection with reliance on broker-dealer best-execution obligations and competition. No replacement requirement is proposed. Conforming amendments would touch Rule 15c3-5, Rule 15b9-1, and the Rule 600 definitions. Comments were due **August 17, 2026** (Federal Register, 91 FR, June 17, 2026; SEC Release 34-105655). **Confirmed** — Skadden, MoFo, Sidley, WilmerHale and Commissioner Peirce's dissent-flavored statement all describe the same action. **Not yet adopted as of 2026-09-05** — treat as proposed, not law.

If adopted: locking becomes legal, ISOs lose their raison d'être as a compliance device (they survive as a routing convention), and the economic reason a venue's displayed quote must be respected disappears.

### (c) Why it matters to P&L

For a **market maker**: Rule 611 plus the locked-market rule is what forces order-slide/repricing logic. A post-only buy that would lock the away NBO gets repriced down one tick or rejected — meaning your fill probability at the touch is a function of *which venue's book you're in* and *whether you'd be locking*, not just queue position. Under a post-611 world your displayed quote can be traded through, which means displaying is worth strictly less and the rational response is to display less size and post more midpoint.

For an **execution trader**: the (b)(3) single-price-auction exception is why the closing auction can print through a standing protected quote without violation — the close is the one moment in the day where price protection is switched off by design. And the (b)(7) benchmark exception is what makes a guaranteed-VWAP or guaranteed-close product legal.

---

## 2. The venue landscape and flow toxicity — the section that should change your simulator

### (a) The map

- **Lit exchanges (16 of them across 4 groups plus independents):** NYSE group (NYSE, Arca, American, National, Chicago/Texas), Nasdaq group (Nasdaq, BX, PSX), Cboe group (BZX, BYX, EDGX, EDGA), plus IEX, MEMX, MIAX Pearl, LTSE, TXSE, 24X National.
- **ATSs / dark pools:** ~30 registered equity ATSs. Broker-operated crossing networks (UBS ATS, Level ATS, IntelligentCross, MS Pool, CS Crossfinder successor, etc.). No protected quotes; mostly midpoint or conditional.
- **Wholesalers / single-dealer platforms:** Citadel Securities, Virtu, G1 Execution (Susquehanna), Jane Street, Hudson River Trading, Two Sigma Securities, UBS. These are OTC market makers who internalize retail marketable flow against principal capital.
- **PFOF:** the retail broker sells the right to internalize. Rebated in cents per hundred shares for equities (much larger for options).

### (b) The numbers

| Metric | Value | Source / date | Confidence |
|---|---|---|---|
| Off-exchange (TRF) share of consolidated volume | **50.84%** | Cboe US Equities Market Share tool, data stamp 2026-04-09 | Confirmed (corroborated below) |
| TRF share, July 2026 | **exceeded 50%** | Liquidnet, *Liquidity Landscape Q3 2026 US* | Confirmed |
| TRF share, full-year 2025 | **50.6%** — first year above half | Cboe, *2025 US Equities Year in Review* | Confirmed |
| TRF share, March 2026 | 46.5% | Cboe monthly briefing | Single-source; shows the month-to-month range is wide (46.5%–>50%) |
| Consolidated ADV, 2026 YTD | **19.1bn shares**, up ~60% vs 2024 | Liquidnet Q3 2026 | Single-source |
| Pre- and post-market share of June 2026 volume | **14.5%** | Liquidnet Q3 2026 | Single-source, and surprisingly high — flag for verification |
| NYSE group | 18.95% | Cboe market share tool, 2026-04-09 | **Unverified** (see VERIFY note) |
| Nasdaq group | 14.49% | same | **Unverified** |
| Cboe group | 9.07% | same | **Unverified** — low vs Cboe's historical ~11–13% |
| IEX | 4.20% | same | **Unverified** — implausible vs IEX's historical ~2%; likely a rendering artifact |
| MEMX | 1.63% | same | **Unverified** |
| MIAX Pearl / TXSE / 24X / LTSE | 0.62% / 0.13% / 0.05% / 0.01% | same | **Unverified** |
| ATS share **of off-exchange volume** | **25%** (so non-ATS/wholesaler = 75%) | Cboe Insights, *Off-Exchange Trends*, April 2023 | Confirmed for 2023; **stale** — this is the most recent split I could source |
| ⇒ derived: ATS ≈ 12–13% of consolidated; wholesaler/SDP internalization ≈ 38% | derived | my arithmetic from the two rows above | **Estimate** — do not quote as a fact |
| Wholesaler concentration | Citadel Securities **41%**, Virtu **26%**, G1X **16%** = >80% of retail marketable flow | *A Disclosure Gap in the Market for Order Flow*, U. Chicago Business Law Review | **Unverified** — single source, period not stated in the excerpt |
| Marketable retail orders internalized off-exchange | **>90%** | same | **Unverified** — single source |
| Wholesaler price-improvement rate vs exchange | **65.71%** of wholesaler flow price-improved vs **9.49%** on exchange | Dyhrberg & Shkilko, *The Retail Execution Quality Landscape* (AEA/AFA working paper) | Academic, peer-reviewed venue; single study |
| Wholesaler economics split | Per $1 of spread revenue: **$0.24** returned as price improvement, **$0.01** paid to the routing broker | same | Academic; single study |
| **Retail share of total volume** | estimates span **17% to 35%** in 2026 depending on definition | multiple secondary sources, mutually inconsistent | **I will not give a point estimate.** The number is definition-dependent (wholesaler-routed marketable flow vs. all individual-account activity) and I could not source a defensible one. |

**IEX's speed bump:** a **350-microsecond** delay imposed on inbound orders and outbound cancels, implemented as ~44 miles of coiled fiber between the point-of-presence and the matching engine (extended in length after IEX's 2024 datacenter move to preserve the same 350µs). The **Crumbling Quote Indicator / IEX Signal** is a formula that predicts the NBB is about to fall or the NBO about to rise; when it fires it stays on for **2 milliseconds**, during which D-Limit orders reprice one tick less aggressive and D-Peg orders stop trading at the midpoint. (IEX Exchange technology pages, accessed 2026-09-05. Confirmed across IEX's own docs and secondary coverage.)

### (c) Flow toxicity by venue — why this is the item that changes your model

The mechanism, stated plainly: **retail marketable flow is the least informed flow in the market, and it is systematically removed from the lit book before it gets there.** A retail market order goes to a wholesaler, who internalizes it at or inside the NBBO, keeping the uninformed side. What arrives at the lit exchange is (i) institutional child orders working a parent, (ii) other market makers hedging, (iii) latency-sensitive strategies, and (iv) whatever retail flow is *not* internalizable — odd lots in illiquid names, halted/volatile names, orders the wholesaler declined. Category (iv) is precisely the adversely-selected residual.

The measured consequence, by venue type:

> "The most negative markouts are on the largest maker-taker exchanges such as NYSE, Arca, and Nasdaq, reflecting the greatest degree of adverse selection; in contrast, the inverted/flat-fee venues have universally positive markouts for the first 5 deciles." — Markets Media / Traders Magazine, *Quantifying the Cost of Maker-Taker Markets*, citing a Dimensional Fund Advisors study using 5-minute VWAP markouts. **Unverified** — single study, trade-press summary of a buy-side internal analysis. Directionally consistent with the peer-reviewed literature (see below), but I would not code the magnitudes off it.

The peer-reviewed line is more careful and worth stating exactly: *Inverted vs maker-taker routing choice and trader information* (Journal of Corporate Finance / ScienceDirect) finds **maker-fee orders (i.e., posting on an inverted venue, where you pay to add) execute faster, suffer less adverse selection, and are better informed about future prices than maker-rebate orders.** And the DFA work found that once you net fees against markouts, **all-in cost across inverted and maker-taker venues converged.** So the honest statement is not "inverted venues are cheap toxicity-free liquidity" — it is that **the rebate and the adverse selection are two prices for the same thing, and the market roughly clears them.** A maker who posts on a high-rebate venue is being paid to accept worse markouts; a maker who pays to post on an inverted venue is buying queue priority and better markouts.

**Why it matters to P&L.** A market maker's gross P&L decomposes into spread capture + rebate − adverse selection − inventory carry. Your sim already has that decomposition. What it is missing is that **the adverse-selection term is not a property of the strategy — it is a property of the venue and the flow segment**, and it is negatively correlated with the rebate term. Modeling one book with one flow mix implicitly assumes the two are independent. They are not, and that assumption will make your rebate-maximizing policy look far better than it is.

For an **execution trader**, the same fact inverts: routing a child order to the venue with the fattest rebate is routing it into the queue behind the most informed takers. The right objective is all-in cost (fee + markout + opportunity), not fee minimization.

---

## 3. Order types actually used

### (a) The catalog

**Time in force / immediacy**
- **Limit** — price-capped, rests. The atom of the book.
- **Market** — no price cap. Note: on most venues a "market" order is not really unbounded; it is bounded by the exchange's own price collar and, in a limit state, by the LULD band. Some venues (IEX, historically) do not accept plain market orders at all in continuous trading.
- **IOC (Immediate-or-Cancel)** — execute what you can now, cancel the rest. The single most-used institutional order type. All aggressive routing is IOC underneath.
- **FOK (Fill-or-Kill)** — all of it, now, or none. Rare in equities; it exists mostly for block/facilitation and for programs that cannot tolerate partials. Do not build your sim around it.
- **DAY / GTC / GTX** — resting duration. NYSE discontinued exchange-native GTC and stop orders in 2016 (**unverified — from recall, I could not re-source it today**); brokers simulate GTC and stops in their own OMS and release a day/IOC to the exchange.

**Passivity / display**
- **Post-Only / Price-to-Comply / ALO (Add Liquidity Only)** — will not take. If it would lock or cross, it is repriced one MPV back or cancelled. This is the maker's default and it is the order type that makes the maker-taker fee model workable at all.
- **Non-displayed (hidden)** — resting, invisible, and on most venues ranked *behind* displayed interest at the same price. Costs priority, buys invisibility.
- **Reserve / iceberg** — displayed tip plus hidden reserve. Nasdaq's construction is worth copying exactly: the **full** size is first presented for immediate execution consistent with Reg NMS; only the unexecuted remainder is split into a Displayed Order and a Non-Displayed Order (Nasdaq Rule 4703(h), as clarified in SEC Release 34-90389 / SR-NASDAQ-2020-071). **Replenishment of the displayed tip gets a new timestamp** — you go to the back of the displayed queue each time you refresh. That is the whole cost of icebergs and it is exactly the kind of thing a FIFO simulator can model for almost nothing.
- **Minimum quantity** — do not fill me for less than N. The maker's defense against being pennied to death by 1-share odd lots.

**Pegs**
- **Midpoint peg (M-Peg)** — prices to (NBB+NBO)/2, non-displayed, reprices continuously. This is the dark-liquidity primitive. Note it prices in half-ticks, which is legal because Rule 612 governs *display, ranking, and acceptance of orders*, not executions (see §4).
- **Primary peg** — pegs to the same-side NBBO (bid for a buy). Passive, follows the market up and down, keeps you at the touch without you managing the quote.
- **Market peg** — pegs to the *opposite* side (a buy pegged to the NBO). Aggressive-passive.
- **Discretion / D-Peg / D-Limit** — a displayed or pegged price plus a hidden willingness to trade up to a discretionary limit. IEX's D-Limit is the well-known variant: it posts at the touch and steps back one tick when the CQI fires.
- **Market Maker Peg** — a venue-supplied order that automatically prices at the Designated Percentage from the NBBO so a registered MM stays in compliance without hand-managing a stub. Reprices when the reference price drifts to the Defined Limit (§8).

**Auction-only**
- **MOO / LOO / OIO (Opening/Imbalance-Only)** for the open; **MOC / LOC / IO** for the close. Plus NYSE **D-quotes** (floor-broker discretionary) and NYSE **Closing Offset (CO)** orders.

**Conditional / other**
- **ISO** — see §1.
- **Stop / stop-limit** — a trigger, not a book entry. Sits at the broker (or, where supported, at the venue in a separate trigger table) and converts to a market or limit order when the trigger prints. Not part of the displayed book until triggered.
- **Retail modifier / RPI (Retail Price Improvement)** orders — designated retail liquidity, priced in sub-penny increments better than the NBBO on the exchange retail programs, earning the enhanced retail rebate.
- **Short sale price-sliding** — a venue-side reprice of a short-sale order that would violate Rule 201 (§8).

### (b) Which ones matter for each of your two seats

**Market-making desk — the ones you cannot omit:**
1. **Post-Only / ALO.** Without it the maker pays the take fee on every accidental cross and your fee model is nonsense.
2. **Reserve with new-timestamp replenishment.** This is the single cheapest realism win in your entire order-type backlog — you already have a FIFO queue; adding "displayed tip refresh goes to the back" is ~20 lines and it produces genuinely different optimal display sizes.
3. **IOC.** How the maker lays off inventory.
4. **Midpoint peg.** Capture without displaying; the natural comparison to the displayed quote.
5. **Minimum quantity.** The defense against odd-lot pennying — which matters a lot more now that odd lots are 64% of trades (§4).
6. **Market Maker Peg / the Designated Percentage constraint.** This is what stops the maker from simply pulling both sides in a fast tape.

**Execution desk — the ones you cannot omit:**
1. **IOC**, then **ISO** for a genuine multi-level sweep.
2. **Midpoint peg** — the dark child order.
3. **MOC / LOC** and, if you want NYSE realism, **D-quotes** — the close is where a large parent order actually gets done (§5).
4. **Primary peg** — the passive child that follows the touch.
5. **Reserve** — parent-order slicing without signalling.
6. FOK, market, and stop are cosmetic for an institutional execution sim. Build them last or not at all.

### (c) Why it matters to P&L

Post-only vs plain limit is a **$0.0060/share swing** on a single fill at current rates (you either earn a $0.0030 rebate or pay a $0.0030 take fee). That is 60% of a penny spread, decided by one order flag. Iceberg replenishment priority is the difference between capturing the spread and standing behind everyone who joined after you. For the execution seat, an ISO gets the whole sweep at one moment in time; a sequence of IOCs gets picked off level-by-level as makers cancel ahead of you.

---

## 4. Tick size and lot regime

### (a) Tick size — what's in force **today**

17 CFR 242.612, current text (accessed 2026-09-05):
- **≥ $1.00/share: $0.01** minimum pricing increment for display, ranking, or acceptance of any bid, offer, order, or IOI.
- **< $1.00/share: $0.0001.**

The amended rule adds a second tier — **$0.005** where the stock's **Time Weighted Average Quoted Spread (TWAQS) during the Evaluation Period was ≤ $0.015**, and $0.01 where it was > $0.015. Evaluation Periods are **January–March** (operative first business day of **May** through last business day of October) and **July–September** (operative first business day of **November** through last business day of April). TWAQS is the time-weighted average dollar NBB–NBO difference during regular hours. New NMS stocks get $0.01 by default.

**Critical implementation status.** The $0.005 tier is **not yet operative.** The SEC has twice extended compliance:
- Original compliance: **November 3, 2025**.
- Extended **October 31, 2025** to the first business day of **November 2026** (SEC exemptive order; cited reasons: the appropriations lapse and the Court of Appeals' denial of the petition for review).
- Extended again **June 11, 2026** to the **first business day of November 2027**, for Rules 600(b)(89)(i)(F), 610(c), and 612 — Chairman Atkins citing "other regulatory initiatives scheduled for the balance of 2026" and directing staff to review 610(c) and 612 by year-end for possible further modification.

**Confirmed** — the SEC's own statement and MoFo's client alert independently give November 2027.

**So: model a flat $0.01 tick for ≥$1.00 names. Do not build the half-penny tier as the default.** Build it as a config flag.

### (b) Access fee cap — the same trap

17 CFR 242.610(c) as printed in the current CFR says **$0.001 per share** (or 0.1% of quote price below $1.00). **That text is not operative.** The compliance date is postponed to the first business day of November 2027 by the same exemptive relief. **The cap actually binding today is the pre-amendment $0.0030 per share** (30 mils) for ≥$1.00 and 0.3% below $1.00 — which is exactly why every fee schedule in §7 shows a $0.0030 take fee and not $0.0010.

This is the single most common way to get a 2026 microstructure model wrong: reading the CFR and coding the number in it.

SIFMA formally asked the SEC (May 4, 2026 letter) to align the tick/access-fee dates with the Rule 611 review to avoid duplicative implementation cost — which is essentially what the June 11 extension did.

### (c) Round lots, odd lots, mixed lots

**Round lot is now price-tiered** and has been operative since **November 3, 2025** (17 CFR 242.600(b)(93)):

| Prior-period average closing price | Round lot |
|---|---|
| ≤ $250.00 | 100 shares |
| $250.01 – $1,000.00 | 40 shares |
| $1,000.01 – $10,000.00 | 10 shares |
| ≥ $10,000.01 | 1 share |

Evaluation is **all trading days in March** (round lot operative first business day of May) and **all trading days in September** (operative first business day of November). New NMS stocks get 100.

- **Odd lot** = any order smaller than one round lot for that stock.
- **Mixed lot** = larger than a round lot but not an integer multiple.
- Under the pre-2020 regime, odd lots were invisible to the SIP and unprotected. Now, **odd lots aggregating to ≥ one round lot are folded into the BBO / NBBO / protected quote**, disseminated at the least aggressive price of the aggregation, with sizes rounded down to the nearest round-lot multiple for display (17 CFR 242.600(b)).
- **Odd-lot information dissemination** compliance: **first business day of May 2026** (the May 1/May 4, 2026 date depending on the source). MDI-mandated inclusion of odd-lot data in the SIPs was effective **April 27, 2026** (Nasdaq trader alerts UTP2025-18, UTP2026-05, ETA2026-10).

**How big is the odd-lot problem?** **64.4% of US equity trades were odd lots in February 2025**, up from 60.6% a year earlier; **83.4% of trades in stocks priced above $250** were odd lots (MEMX Insights). BMLL's post-Reg-NMS analysis reports the November 2025 round-lot redefinition cut odd-lot trading from ~20% to 15–16% — but that is a **different, volume-based metric**, and I could not reconcile the two definitions. Report them separately, never together. The SEC's own odd-lot rates page is stale (last real data Q2 2013, 21.1% for stocks) and should not be cited as current.

### (d) The sub-penny asymmetry — most important single line in this section

Rule 612 prohibits any exchange, ATS, vendor, or broker-dealer from **displaying, ranking, or accepting** an order priced in a sub-penny increment. It says **nothing about the price at which a trade may execute.** That is why:
- a midpoint peg can execute at $10.005 on a $10.00/$10.01 market, and
- a wholesaler can internalize a retail buy at $10.0099 — a $0.0001 price improvement — legally.

The consequence for your simulator: **the set of achievable execution prices is strictly finer than the set of achievable quote prices.** If your book only permits executions on the $0.01 grid, you have structurally banned midpoint liquidity and every wholesaler economics question with it.

### (e) Why it matters to P&L

The tick is the market maker's revenue floor. On a tick-constrained name (quoted spread = $0.01 = the minimum), the spread cannot narrow, so competition expresses itself entirely as **queue position** — which is exactly what your FIFO model captures and why tick-constrained names are the right regime for a queue-position study. On a non-constrained name, competition expresses itself as spread, and queue position matters much less. Halving the tick on constrained names (the postponed 2024 rule) would roughly halve gross spread capture per share on those names while roughly doubling quote-update rates. Your model should be able to run both regimes.

---

## 5. Auctions

### (a) Mechanics and timing

**Nasdaq Opening Cross**
- Order entry from 4:00 a.m. ET. MOO / LOO / OIO (Imbalance-Only, limit-priced, must execute at or better than the 9:30 offer/bid).
- **Net Order Imbalance Indicator (NOII) disseminates 9:25–9:30 a.m. ET.**
- Cross at 9:30 a.m.

**Nasdaq Closing Cross**
- MOC / LOC / IO orders.
- **Cutoff and NOII start: 3:55 p.m. ET.** Nasdaq moved both the closing-cross cutoff and the NOII commencement from 3:50 to **3:55 p.m. ET in October 2018**. **Flagging a live conflict:** Nasdaq's own `nasdaqtrader.com/trader.aspx?id=openclose` page still displays "3:50 p.m." as of 2026-09-05, and one secondary source describes the 3:50–3:55 window as disseminating every 10 seconds. **Two Nasdaq-sourced documents contradict each other.** Verify against Nasdaq Equity Rule 4754 before hard-coding. `(unverified)`
- Cross at 4:00 p.m.

**NYSE Closing Auction** — timing here is unusually rich and is worth modeling faithfully:
- **MOC / LOC entry, cancel, and modify: until 3:50 p.m. ET.** After 3:50, MOC/LOC may still be entered only on the **opposite side of a published Significant Imbalance**, until 4:00 p.m.
- **D-quotes (floor-broker discretionary): enterable, modifiable, and cancellable until 3:59:50 p.m. ET** — nine minutes and fifty seconds of extra optionality that only floor brokers (or clients routing through them) get.
- **Order Imbalance Feed publishes every 1 second from 3:45 p.m. to 4:00 p.m.** MOC/LOC interest is folded in at **3:50**; **D-quote interest only enters the feed at 3:55**. That five-minute gap is a genuine, structural information asymmetry.
- **Floor participants account for more than one-third of total NYSE closing auction volume.**

**Halt / reopening auctions.** On a LULD pause (§6) the **primary listing exchange** runs the reopening auction after the 5-minute pause. If it cannot reopen — market-order imbalance, or an indicative pair-off outside the auction collar — the pause **extends in 5-minute increments with the auction price collars widening by the same threshold each time**, until the indicative price falls inside the collar. Nasdaq codified explicit halt-cross price protections in a rule change approved February 2025. All primary listing exchanges have harmonized the extension-and-widening procedure under LULD Amendment 12.

### (b) The numbers

| Metric | Value | Source |
|---|---|---|
| Closing auction share of Nasdaq ADV | **~10%** | Nasdaq |
| Closing auction share of NYSE volume | **~9%** | NYSE |
| Opening + closing crosses, Nasdaq | **>16%** of daily volume on average; **>25%** on ETF rebalance days | Nasdaq |
| Closing auction share for S&P 500 names | rose from ~4% eight years ago to **>10%** now | Nasdaq |
| NYSE closing auction, Q1 2026 | record **605.5mn shares / >$43bn per day** | NYSE |
| NYSE single-day record | **3.57bn shares / $230.5bn** on 2026-03-20 (quad witching) | NYSE |
| Nasdaq Closing Cross single-day record | **4.59bn shares / $334.027bn in 1.63 seconds**, 2026-06-26 (Russell reconstitution) — vs 2.51bn / $102.46bn in 2025 | Nasdaq IR press release |

That last row is the one to internalize: **$334bn cleared in 1.63 seconds at one price.** There is nothing else in the trading day remotely like it.

### (c) Why it matters

**Execution trader.** The close is where a large parent order gets done without paying continuous-market impact, because it is the one moment when natural two-sided institutional interest is concentrated at a single clearing price and (per Rule 611(b)(3)) price protection is switched off. The plan changes accordingly: you do not work 100% through the continuous session; you decide a close participation rate, then work the residual. The imbalance feed from 3:45/3:50 is the input to that decision, and on NYSE you must know that what you see at 3:50 is missing the floor's D-quotes until 3:55 — so the imbalance you're reacting to at 3:52 is a partial picture, and the direction can flip at 3:55.

**Market maker.** The close is where you flatten. Inventory carried through 4:00 p.m. becomes overnight gap risk, which is a different (and much larger) risk than intraday inventory carry. A maker who is +50,000 shares at 3:45 has a hard decision: pay continuous-market impact now, or submit to the close and accept auction price risk. Auction imbalance is also a tradeable signal in its own right — the standard MM behavior is to lean against a published imbalance in exchange for expected reversion.

---

## 6. LULD bands and halts

### (a) Price bands — current parameters

Reference price = arithmetic mean of eligible trades over the preceding 5 minutes, updated continuously. Bands = reference price ± Percentage Parameter.

| Tier | Reference price | Percentage Parameter |
|---|---|---|
| **Tier 1** (S&P 500, Russell 1000, designated ETPs) | > $3.00 | **5%** |
| **Tier 2** (all other NMS stocks, ex rights/warrants) | > $3.00 | **10%** |
| Either tier | $0.75 – $3.00 | **20%** |
| Either tier | < $0.75 | **lesser of $0.15 or 75%** |

### (b) Band doubling — **resolved from primary source, and most secondary commentary gets this wrong**

Two of my sources contradicted each other on this. Resolved against the CTA plan's own subscriber notification for LULD Amendment 18 (dated 2019-11-11, industry test 2020-01-25, **activation 2020-02-24**), corroborated by the Nasdaq UTP vendor alert UTP2019-09:

Amendment 18 **eliminated** the doubling of percentage parameters:
- **between 9:30 – 9:45 a.m. — for all NMS stocks**, and
- **between 3:35 – 4:00 p.m. — for Tier 2 NMS stocks with a reference price above $3.00.**
- **Tier 1 NMS stocks continue to be doubled between 3:35 – 4:00 p.m.** (For an early scheduled close: the last 25 minutes before the early close.)

So the current regime is:
- **9:30–9:45 a.m.: no doubling for anyone.** (Cboe's public LULD FAQ, as rendered today, still describes doubling at the open — it appears stale. Do not use it.)
- **3:35–4:00 p.m.: doubled for Tier 1 and for Tier 2 ≤ $3.00; not doubled for Tier 2 > $3.00.**

Evidence it worked: the LULD Operating Committee's 2020 annual report reports a **~50% decrease in trading pauses in the minutes after 9:45 a.m. in Q4 2020 vs Q4 2019** — because the discontinuous band-narrowing event at 9:45 no longer exists.

### (c) Limit state, straddle state, pause

- **Limit state:** the NBO equals the lower band (limit down) or the NBB equals the upper band (limit up). The SIP flags the quote with a Limit State indicator. A market cannot trade through a band; orders priced outside are repriced or rejected by the venue.
- **15-second rule:** if the security does not exit the limit state within **15 seconds**, the primary listing exchange declares a **5-minute trading pause**, market-wide (all exchanges and all off-exchange venues).
- **Straddle state:** one side of the market is outside the band — the NBB is *below* the lower band or the NBO is *above* the upper band — so the near-side band is non-executable while the market is not in a limit state. This is the dangerous one: it means one side of the book has effectively evaporated and the quote you're seeing is not a two-sided market. The primary listing exchange **may declare a pause at its discretion** in a straddle state.
- **Reopening:** primary-exchange auction after 5 minutes; extends in 5-minute increments with widening collars if the indicative price is outside the collar.

### (d) Market-wide circuit breakers, for completeness

S&P 500 single-day decline vs prior close: **Level 1 = 7%**, **Level 2 = 13%**, **Level 3 = 20%**. Level 1 or 2 **before 3:25 p.m. → 15-minute market-wide halt**; at or after 3:25 p.m. → **no halt**. Level 3 at any time → **market closed for the remainder of the day**. Each level triggers only once per day. (Investor.gov / NYSE MWCB FAQ.)

### (e) Why it matters — what happens to a maker holding inventory into a halt

This is the scenario that should make your maker's risk model non-trivial:

1. **The straddle state is the ambush.** Before any halt, the maker is quoting into a market where one band is non-executable. Their bid can get filled while the offer side is unhittable. They accumulate inventory in exactly the direction that is about to be marked against them, and the sim's "price collar" abstraction does not capture this because a collar is symmetric and a straddle state is not.
2. **The limit state freezes the escape route.** In a limit-down limit state, the maker who is long cannot sell below the lower band. There is no exit at any price. Inventory carry stops being a financing cost and becomes a pure gap-risk exposure.
3. **The 5-minute pause is not 5 minutes.** It extends in 5-minute increments with widening collars until the auction can clear. A maker sitting on inventory has an unbounded — and unhedgeable in the same name — holding period.
4. **The reopening auction is a single-price event with a collar**, so the maker's inventory is marked at a price set by whoever showed up to the auction, not by a continuous process. Reopening gaps of multiple percent are routine.
5. **The 15-second window is where the maker's alpha is.** A maker who correctly predicts a limit state 15 seconds ahead and flattens avoids the whole sequence. That is a modelable, high-value decision and your sim currently has no state in which it can be made.

---

## 7. Exchange fee schedules — real per-share numbers

All figures per share, executions at or above $1.00, pulled 2026-09-05. Rebates in parentheses. **Operative access fee cap: $0.0030/share** (see §4b).

| Venue | Model | Standard add | Top-tier add | Standard remove | Effective date on schedule |
|---|---|---|---|---|---|
| **Nasdaq** | maker-taker | ($0.0018) Tapes A/B; ($0.0013) Tape C | ($0.00305) at >1.50% of consolidated added; ($0.0030) at >0.95% | $0.0030 | current price list |
| **Nasdaq — designated retail** | | ($0.00325) | ($0.0033) at 85% add-to-total ratio | — | |
| **Nasdaq — midpoint** | | ($0.0020)–($0.0028) by tier | ($0.0028) at ≥0.30% TCV | — | M-ELO: **$0.0004 fee** |
| **NYSE** | maker-taker | ($0.0012) non-tier adding credit | **($0.0032) SLP Tier 1** at 1.00% ADAV; ($0.0031) Tier 2; ($0.00305) Tier 3; ($0.0029) Tier 4; ($0.0026) Tier 5 | $0.0030 (Tape A/B/C, tiered); **$0.0015 for Floor broker** taking | Last updated 2026-08-11 |
| **NYSE — retail modifier add** | | ($0.0032) | — | — | |
| **NYSE — non-displayed add** | | no credit standard; ($0.0010) NonDisplay Tier 2 at ≥0.12% CADV; ($0.0018) Tier 1 at ≥0.15% | — | — | |
| **Cboe BZX** | maker-taker | ($0.0016) | ($0.0032)–($0.0033) via Tier 7/8 and single-MPID investor tiers | $0.0030 | 2026-09-01 |
| **Cboe BYX** | **inverted (taker-maker)** | **$0.0020 charge to add**; tiers to $0.0012 | — | **($0.0002) rebate to remove**; tiers to ($0.0015) | 2026-09-01 |
| **Cboe BYX — non-displayed add** | | $0.0005 at ≥0.03% TCV | — | — | |
| **MEMX** | maker-taker | ($0.0015) | ($0.0033) Liquidity Provision Tier 1 at ≥0.40% TCV | $0.0030 | 2026-08-03 |
| **MEMX — retail** | | ($0.0034) | **($0.0037)** Tier 1 | — | |
| **MEMX — non-displayed/midpoint** | | ($0.0020) base | ($0.0028) Tier 1 at ≥6mn shares non-displayed ADAV | — | |
| **IEX** | low/flat | displayed add **free**; tiered rebates to ($0.0023) | — | displayed remove **$0.0024**; non-displayed remove **$0.0010** | 2026-09-01 — **`(unverified)`, single source, table rendered dynamically; IEX's own 2026 rule filings reference a $0.0009 spread-crossing remove fee. Verify against the IEX rulebook before coding.** |

### The structural fact hiding in that table

**Top-tier add rebates now equal or exceed the maximum take fee.** Nasdaq $0.00305, NYSE SLP $0.0032, BZX $0.0032–$0.0033, MEMX $0.0033 and **$0.0037 for retail** — against a $0.0030 cap on what the exchange may charge to take. On those tiers the exchange is running the displayed book **at a loss per share** and funding it out of market data and connectivity revenue. That is a real, verifiable statement about how the lit market is financed, and it is the strongest single argument that a large market maker's economics are a rebate business as much as a spread business.

### How much of the maker's economics is rebate, not spread?

Take a tick-constrained name: NBBO $10.00 / $10.01, spread $0.0100, both legs passive on a top-tier maker-taker venue.

```
Gross spread capture, round turn      = $0.0100 / share
Rebate, round turn (2 × $0.0030)      = $0.0060 / share
Total gross revenue                    = $0.0160 / share
Rebate as % of gross revenue           = 0.0060 / 0.0160 = 37.5%
```

At the **base**, non-tier rebate (say $0.0015):

```
Rebate, round turn (2 × $0.0015)      = $0.0030 / share
Total gross revenue                    = $0.0130 / share
Rebate as % of gross revenue           = 23.1%
```

Now widen the spread to $0.05 (a mid-cap, non-constrained):

```
Top-tier: 0.0060 / (0.0500 + 0.0060)  = 10.7%
```

**Answer: on penny-wide, tick-constrained names — which is where a lit maker does most of its volume — roughly a quarter to nearly forty percent of gross revenue is rebate, not spread. On wide names it collapses to ~10%.** These are my calculations from the sourced fee figures, not sourced numbers themselves — label them as derived.

And the sensitivity that follows immediately: **the difference between the base tier and the top tier is $0.0030/share round turn, or 23% of gross revenue on a penny name.** Tier attainment — a pure volume threshold — is worth more to a lit maker than a meaningful improvement in fill selection. That is why market share is an end in itself in this business, and it is a first-order feature of the industry that a spread-and-adverse-selection-only model cannot produce.

### The inverted venue, in P&L terms

On BYX you **pay $0.0020 to add** and **receive $0.0002 to remove**. Posting there costs you $0.0020/share versus earning $0.0030 elsewhere — a $0.0050/share swing. Nobody does that for the fee. They do it for **queue position and markout**: BYX's book is short, so you get to the front cheaply, and the flow that takes there is fee-motivated rather than information-motivated. The literature (§2) says the two roughly offset. Which means: **an inverted venue is a way to buy lower adverse selection with cash, at approximately the market price.** If your simulator's optimizer discovers a free lunch by switching venue models, the model is wrong.

---

## 8. Market maker obligations

### (a) Registered market maker quoting requirements — Nasdaq Rule 4613

A registered MM must maintain a **continuous two-sided displayed quotation**, of **at least one round lot** on each side, throughout regular market hours, identified to the exchange as satisfying the obligation, initially published no further than the **Designated Percentage** from the NBBO, and republished when it drifts to the **Defined Limit**.

| Security class (by Nasdaq Rule 4120(a)(11)) | Window | Designated % (initial publish) | Defined Limit (drift) |
|---|---|---|---|
| (A) LULD Tier 1 | 9:45 a.m. – 3:35 p.m. | **8%** | **9.5%** |
| (A) LULD Tier 1 | 9:30–9:45 a.m. and 3:35 p.m.–close | **20%** | **21.5%** |
| (B) LULD Tier 2 | all regular hours | **28%** | **29.5%** |
| (C) rights and warrants | all regular hours | **30%** | **31.5%** |

(SEC Release 34-90389 / SR-NASDAQ-2020-071, quoting Rule 4613(a)(2)(D) and (E); structure corroborated by Nasdaq Equity Regulatory Alert ERA2010-13. **Confirmed**, two independent sources. Note the 2010 alert lists 30%/31.5% for the non-Tier-1 bucket; the 2020 filing splits it into 28% for Tier 2 and 30% for rights/warrants — use the 2020 numbers.)

Reference price for the peg = the current NBB (buy) / NBO (sell), else the last reported sale, else the adjusted previous close.

The rule's purpose was to kill **stub quotes** — the $0.01 bid / $99,999 offer placeholders that filled at absurd prices during the May 2010 Flash Crash. The economic content: **a registered MM cannot switch off.** It can widen to 8% away and it can quote one round lot, but it must show a two-sided price. NYSE DMMs carry heavier quoting-participation obligations under NYSE Rule 104 (including a share of time at the NBBO and responsibility for the opening and closing auctions) — **I could not source a current numerical participation requirement today and will not invent one.**

### (b) Rule 15c3-5 (Market Access Rule) — 17 CFR 240.15c3-5

Every broker-dealer with market access, or providing access via its MPID, must establish, document, and maintain risk controls and supervisory procedures. Required elements:

**Financial controls** — reasonably designed to:
- **(c)(1)(i)** prevent orders exceeding pre-set **credit or capital thresholds**, in aggregate per customer and for the firm, and where appropriate finely tuned by sector or security, by **rejecting** the order.
- **(c)(1)(ii)** prevent **erroneous orders**, by rejecting orders exceeding appropriate **price or size parameters**, on an order-by-order basis **or over a short period of time**, or that **indicate duplicative orders**.

**Regulatory controls** — prevent order entry absent pre-order-entry regulatory compliance; block restricted securities; restrict system access to pre-approved persons; ensure surveillance gets **immediate post-trade execution reports**.

Plus: the controls must be under the broker-dealer's **direct and exclusive control** (§(d)); a limited written allocation of *regulatory* controls to a broker-dealer customer is permitted after due diligence but does not transfer responsibility; **annual review** and an **annual CEO certification** (§(e)). Adopted November 3, 2010; compliance July 14, 2011. Note §(b) carves out a broker-dealer routing on behalf of an exchange/ATS for Rule 611 compliance — except for the erroneous-order control, which still applies. (That carve-out is one of the provisions the June 2026 Rule 611 proposal would have to conform.)

Your sim already has a price collar. That is 15c3-5(c)(1)(ii)'s **price** parameter. The three you are missing are: **size** parameter, **rate over a short period** (message/notional velocity), and **duplicative order** detection. Also missing: the aggregate **capital threshold** — a gross/net notional and loss limit that hard-rejects rather than warns.

### (c) Reg SHO Rule 201 — the short sale circuit breaker — 17 CFR 242.201

**Trigger:** the security declines **10% or more** from the prior day's **official closing price on the listing market**, measured intraday. The listing market makes the determination and must immediately publish it.

**Restriction:** trading centers must have policies reasonably designed to **prevent the execution or display of a short sale order at a price less than or equal to the current national best bid** — i.e., you may only short at a price **strictly above the NBB**. In force **for the remainder of that day and all of the following day**.

**The two carve-outs that actually matter for a simulator:**

1. **§(b)(1)(iii)(A) — the sticky-offer rule.** A **displayed** short sale order may execute if, **at the time of initial display**, it was priced **above** the then-current NBB — *even if the NBB subsequently rises to meet it.* So the maker's already-resting offer survives the bid ratcheting up into it. A newly-entered offer at the same price would not. **This makes order age a state variable on short-sale orders.** It is the single most subtle mechanic in this whole brief and it is very cheap to implement (one boolean at insert time).
2. **§(b)(1)(iii)(B) and §(c)/(d) — "short exempt."** A broker-dealer may mark an order short exempt if it identifies the order as being above the NBB at submission (§(c)), or under the §(d) list: deemed-owner sales, **market-maker offsets of customer odd-lot orders or liquidation of an odd-lot position changing the position by no more than one unit of trading (§(d)(2))**, riskless-principal facilitation of a customer long sale (§(d)(6)), VWAP-matched sales meeting five specific conditions (§(d)(7)), underwriter over-allotments, international and domestic arbitrage.

**There is no general market maker exemption from Rule 201.** The §(d)(2) exception is narrow — customer odd-lots and one-unit-of-trading odd-lot liquidation. Contrast Rule 203(b)(2), which *does* give bona fide market making a locate exemption. Different rule, different scope; conflating them is a common error.

### (d) Why it matters to P&L — and the correction to your framing

Restating the pushback from the Setup with the rule text in hand: **Rule 201 constrains the offer, not the bid.** It prohibits displaying or executing a short sale at or below the NBB. Bidding is untouched.

What actually happens to a market maker when Rule 201 fires:

- **Venue-side price sliding.** A short-sale limit order priced at or below the NBB is not rejected on most venues — it is **repriced** to one MPV above the NBB ("short sale price sliding"). So the maker's offer silently moves away from where it was placed. Your sim needs to model the reprice, not a rejection, or the maker will see phantom fills.
- **Aggressive shorting is dead.** The maker cannot hit the bid to establish or extend a short. Any inventory reduction that requires going short must be done passively, above the bid, waiting for a buyer.
- **The asymmetry that produces the bid-side effect you were reaching for.** The maker can still buy freely. What it loses is the ability to *symmetrically* hedge that buying. So a maker that buys 10,000 shares on the bid in a Rule 201 name cannot flatten by shorting a correlated leg into a bid, cannot re-short after selling out, and faces one-way inventory accumulation on the long side in a name that is, by construction, down 10%+ and falling. The rational response is to **bid lower and smaller** — not because the rule says so, but because the exit is impaired. That's the second-order effect, and it is exactly the kind of thing your inventory-carry P&L attribution should be able to show.
- **The sticky-offer carve-out is a real edge.** A maker who has offers resting *before* the security enters a Rule 201 state retains executability that a maker entering fresh offers does not. Rule 201 therefore rewards continuous quoting and punishes pulling — which is precisely the incentive the rule was designed to create.

For the **execution trader**: a Rule 201 name cannot be shorted aggressively, which means a short parent order in a broken stock can only be worked passively or through the exempt paths (VWAP-matched under §(d)(7), riskless principal under §(d)(6)). The expected completion rate on a short program in a Rule 201 name is materially lower and the schedule has to be rebuilt around it.

---

## Sensitivity — which assumption moves the answer most

Ranked by how much the modeled maker P&L moves per unit change:

1. **Flow composition / toxicity mix.** Dominant, by a wide margin. Shifting the informed-flow fraction of arrivals from 15% to 25% will swing the adverse-selection term more than every fee, tick, and order-type change in this document combined. And per §2, the *correct* mix for a lit book is not the market-wide mix.
2. **Fee tier attainment.** $0.0030/share round-turn between base and top tier = **~23% of gross revenue** on a penny-wide name. Binary, threshold-driven, and entirely a function of volume.
3. **Tick regime.** Halving the tick on constrained names halves gross spread capture per share on those names. Postponed to Nov 2027 — so this is a scenario, not a base case.
4. **Queue position model fidelity** (iceberg replenishment, cancel/replace timestamping, hidden-order priority). On a tick-constrained name where spread is fixed, queue position *is* the strategy.
5. **Close participation.** ~10% of the day's volume in ~1.6 seconds at one price. For the execution seat this is the largest single decision in the plan.
6. **Halt / straddle-state handling.** Rare, but the tail. This is where a maker's worst days come from, and a model without it will systematically understate drawdown.

---

## What this doesn't capture

- **Latency and colocation.** Everything above is described as if orders arrive instantly. Real queue position is won in nanoseconds and real adverse selection is a race the slow maker loses. A single-book, event-driven sim cannot represent this and shouldn't pretend to.
- **The market data layer.** SIP vs direct-feed latency differential is the reason "the NBBO" is not a single well-defined object at any instant. Your sim has one clock; the market has several.
- **Clearing, financing, and locates.** Borrow cost, hard-to-borrow rates, buy-ins, and NSCC margin are real components of a maker's carry that a P&L attribution into spread/adverse-selection/inventory does not have a slot for.
- **Options and ETF hedging.** Most real equity market makers are not single-name delta traders; they hedge in ETFs, futures, and options. Inventory risk in the real world is basket risk.
- **Regulatory instability.** Rule 611 and Rule 610(e) are under an active rescission proposal; the tick and access-fee amendments have been postponed twice and are under a further staff review due by end-2026. Anything you build against the 2026 rulebook should be parameterized, not hard-coded.
- **The retail share number.** I could not source a defensible one. Three secondary sources gave 17%, ~20%, and ~35% for 2026. They are measuring different things and I will not average them.

---

## Simulator implications, ranked

Ranked by realism gained per unit of build effort. Items 1–4 are high-ratio; 5–8 are moderate; 9–12 are for later.

**1. Reweight the flow generator to a *lit-residual* distribution, not a market-wide one.**
*Effort: low (it's a parameter change to code you already have). Realism: very high.*
Add an "internalization skim" parameter: before arrivals hit your book, remove a configurable fraction of the least-informed marketable flow. Sourced anchor: >90% of marketable retail orders are internalized off-exchange (unverified, §2). Even at a conservative skim you will find your maker's measured adverse selection rises sharply and its optimal quote width widens. **This is the single largest gap between your model and a real lit book**, and it costs almost nothing to close.

**2. Add a venue-type dimension with a rebate ↔ markout tradeoff.**
*Effort: low-medium. Realism: very high.*
You do not need to simulate multiple books. Model **two or three venue archetypes as fee-and-toxicity bundles** that a single order can be routed to: maker-taker (rebate ($0.0030), worst markouts), inverted (pay $0.0020 to add, best markouts, shortest queue), and low-fee/protective (free add, CQI-style protection). Calibrate so all-in cost roughly converges across them (§2) — then let your agents discover *why*. This is the item you flagged as most likely to change the simulator and it is right to prioritize it, but the cheap version is a fee/toxicity vector on the fill, not a multi-venue matching engine.

**3. Iceberg / reserve with new-timestamp replenishment.**
*Effort: very low (~20 lines on an existing FIFO queue). Realism: high.*
Full size presented for immediate execution first; remainder split into displayed tip + hidden reserve; **each tip refresh takes a new timestamp and goes to the back of the displayed queue.** Nasdaq Rule 4703(h) construction. This immediately produces a real, non-obvious optimization: display size becomes a decision variable with a genuine tradeoff, which is exactly the kind of thing a market-making seat should have to learn.

**4. Post-only / ALO with lock-avoidance repricing, and a real maker/taker fee model.**
*Effort: low. Realism: high.*
Right now a maker crossing the spread by accident costs nothing. Give every order a liquidity flag, apply $0.0030 take / ($0.0030) add, and implement post-only reprice-or-cancel on a would-be lock. The P&L delta between a post-only and a plain limit is $0.0060/share — 60% of a penny spread — decided by one flag. Your existing spread-capture attribution bucket becomes meaningfully wrong without it.

**5. Sub-penny execution prices with a $0.01 quoting grid.**
*Effort: low. Realism: high.*
Decouple the quote grid from the execution grid (§4d). Quote in $0.01; permit execution at the midpoint and at arbitrary sub-penny improvements. Without this you have structurally banned midpoint liquidity and every price-improvement question with it.

**6. Odd lots — accept them, and give the maker a minimum-quantity defense.**
*Effort: low-medium. Realism: medium-high.*
64.4% of trades are odd lots (Feb 2025, MEMX); 83.4% in >$250 names. Implement the price-tiered round lot (100 / 40 / 10 / 1 by price band) and let orders be sized below it. Then add **min-quantity** so the maker has a defense. If your book only accepts round lots you are modeling the 2015 market.

**7. LULD bands with limit state, straddle state, and the 15-second pause.**
*Effort: medium. Realism: high — and it's where the maker's tail risk lives.*
Bands per §6a; **no doubling at the open, doubling 3:35–4:00 for Tier 1 only**; limit state at NBB=upper / NBO=lower; 15 seconds to exit or a 5-minute pause; reopening auction with a collar that widens in 5-minute increments. Implement the **straddle state** explicitly — it is the state in which your maker gets filled on one side into an unhittable other side, and it is invisible to a symmetric price collar. This replaces your current price collar with something that actually generates the losses collars exist to prevent.

**8. A closing auction.**
*Effort: medium. Realism: high for the execution seat specifically.*
Single-price cross at T+end, MOC/LOC order types, an imbalance feed published on a schedule before the cross, and Rule 611(b)(3) exemption (the auction may print through resting quotes). ~10% of daily volume at one price. Without it your execution desk has no way to represent the decision that actually dominates a real trader's day: how much to leave for the close. If you want NYSE realism cheaply, add the **3:50 MOC cutoff / 3:55 D-quote imbalance inclusion asymmetry** — it's a two-line schedule change that creates a genuine information edge to trade against.

**9. Rule 201 short-sale state, including the sticky-offer carve-out.**
*Effort: medium. Realism: medium-high in stressed regimes, zero otherwise.*
Trigger at −10% from prior close; for the rest of the day and the next day, short sales may only display/execute **above** the NBB, implemented as **price sliding** not rejection. Then the carve-out: an offer that was above the NBB **at initial display** stays executable when the bid rises into it. That one boolean makes order age matter and rewards continuous quoting — a real, correct incentive your maker should have to discover. Only build this once you have a stressed-market regime for it to bite in.

**10. Full 15c3-5 pre-trade controls.**
*Effort: low. Realism: medium.*
You have the price collar. Add: **size** cap, **rate over a short interval** (message and notional velocity), **duplicate-order** detection, and an **aggregate capital/loss threshold** that hard-rejects. Cheap, and it constrains the degenerate strategies an optimizer will otherwise find.

**11. Registered market maker obligations as a hard constraint.**
*Effort: low. Realism: medium.*
Require the maker seat to maintain a continuous two-sided displayed quote of ≥1 round lot within the Designated Percentage (8% Tier 1 during 9:45–3:35; 20% in the open/close windows; 28% Tier 2), republishing at the Defined Limit. This is the constraint that stops your maker from simply flattening and standing aside in a fast tape — which is exactly what an unconstrained optimizer will learn to do, and exactly what a registered MM legally cannot.

**12. Opening auction, halt reopening auctions, and MWCB.**
*Effort: medium-high. Realism: medium.*
Do these after the close. The opening cross matters much less than the closing cross for a working-order simulation, and MWCB events are rare enough that they're a stress-test scenario rather than a daily mechanic.

**Explicitly deprioritize:** FOK, plain market orders, stop orders, GTC, and a genuine multi-venue matching engine. FOK and stops are cosmetic for both seats. A real multi-venue engine is 10× the effort of item 2 for a fraction of the incremental insight — the toxicity-by-venue effect you care about is captured by a fee-and-markout vector on the fill, not by simulating sixteen books.

---

## Next pass

Two things worth a follow-up. **First**, verify the three VERIFY-flagged items — most urgently the IEX fee table and the Nasdaq 3:50-vs-3:55 closing-cross conflict, both of which would go straight into code. **Second**, once the Rule 611 rescission is adopted or withdrawn (comments closed 2026-08-17; adoption plausible in H1 2027), the entire order-protection and locked-market layer of the simulator becomes a scenario switch rather than a constant — which is arguably the most interesting research question the simulator could be pointed at: *how does a lit market maker's optimal display policy change when its quote is no longer protected?*

---

## Sources

All accessed **2026-09-05** unless noted.

**Primary — regulation**
1. **17 CFR 242.611** (Order Protection Rule). https://www.ecfr.gov/current/title-17/part-242/section-242.611 — full exception list, quoted in §1. Tier: primary.
2. **17 CFR 242.610** (Access to Quotations). https://www.ecfr.gov/current/title-17/part-242/section-242.610 — access fee cap text, fee determinability (d), locked/crossed (e). Tier: primary.
3. **17 CFR 242.612** (Minimum Pricing Increment). https://www.ecfr.gov/current/title-17/part-242/section-242.612 — tick tiers, TWAQS, Evaluation Periods. Tier: primary.
4. **17 CFR 242.600(b)** (Reg NMS definitions). https://www.ecfr.gov/current/title-17/part-242/section-242.600 — round lot tiers, odd lot, best odd-lot order, ISO, core data odd-lot aggregation. Tier: primary.
5. **17 CFR 242.201** (Reg SHO short sale circuit breaker). https://www.ecfr.gov/current/title-17/part-242/section-242.201 — 10% trigger, above-NBB restriction, sticky-offer carve-out, short-exempt list. Tier: primary.
6. **17 CFR 240.15c3-5** (Market Access Rule). https://www.ecfr.gov/current/title-17/part-240/section-240.15c3-5 — required financial and regulatory controls. Tier: primary.
7. **SEC, Statement Regarding Minimum Pricing Increments and Access Fee Caps** (Atkins, 2026-06-11). https://www.sec.gov/newsroom/speeches-statements/atkins-statement-minimum-pricing-increments-access-fee-caps-061126 — extension to first business day of **November 2027**. Tier: primary.
8. **SEC Press Release 2025-130, Exemptive Order re Compliance with Certain Reg NMS Rules** (2025-10-31). https://www.sec.gov/newsroom/press-releases/2025-130-sec-issues-exemptive-order-regarding-compliance-certain-rules-under-regulation-nms — the first extension, to Nov 2026. Tier: primary.
9. **SEC Press Release 2024-137 / Release 34-101070** (2024-09-18), tick size, access fees, round lots, odd-lot transparency. https://sec.gov/newsroom/press-releases/2024-137 — 30 mils → 10 mils; May 2026 odd-lot compliance. Tier: primary.
10. **SEC, Tick Sizes — Small Entity Compliance Guide.** https://www.sec.gov/resources-small-businesses/small-business-compliance-guides/tick-sizes — TWAQS ≤ $0.015 threshold, May/November operative periods. Tier: primary.
11. **Federal Register, The Trade-Through Rule and Locked and Crossed Markets Provisions of Regulation NMS** (91 FR, 2026-06-17; Release 34-105655; File S7-2026-20). https://www.federalregister.gov/documents/2026/06/17/2026-12163/ — the Rule 611 / 610(e) rescission proposal; comments due 2026-08-17. Tier: primary.
12. **SEC Release 34-90389 / SR-NASDAQ-2020-071** (Federal Register, 2020-11-17). https://www.federalregister.gov/documents/2020/11/17/2020-25270/ — Rule 4613(a)(2)(D)/(E) Designated Percentage and Defined Limit values; Rule 4703(h) reserve-order behavior. Tier: primary.
13. **SEC Press Release 2024-32 / Rule 605 amendments** (2024-03-06) and **Federal Register, Extension of Compliance Date for Disclosure of Order Execution Information** (2025-10-02). https://www.federalregister.gov/documents/2025/10/02/2025-19316/ — Rule 605 compliance extended to **2026-08-01**; large retail brokers now reporting. Tier: primary.
14. **SEC, Odd Lot Rates data highlight.** https://www.sec.gov/about/odd-lot-rates — **stale**; last real data Q2 2013. Cited only to warn against using it. Tier: primary but obsolete.

**Primary — plans, exchanges, fee schedules**
15. **CTA Plan, LULD Amendment 18 (Elimination of Double-Wide Bands) subscriber notification**, 2019-11-11, activation 2020-02-24. https://www.ctaplan.com/publicdocs/ctaplan/notifications/trader-update/CQS_CTS_LULD_Amendment_18_Notification_Update.pdf — **the source that resolves the doubling conflict.** Tier: primary.
16. **Nasdaq UTP Vendor Alert #2019-9**, LULD Amendment 18. https://www.nasdaqtrader.com/TraderNews.aspx?id=UTP2019-09 — corroborates #15. Tier: primary.
17. **LULD Plan (luldplan.com)** and **Cboe Limit Up/Limit Down FAQ.** https://www.luldplan.com/ · https://www.cboe.com/document/tech-spec/document/technical-specifications/cboe-limit-updown-faq — tier percentages, limit/straddle state, 15-second rule, 5-minute pause. **The Cboe FAQ's open-doubling description appears stale**; superseded by #15. Tier: primary (one stale).
18. **LULD Operating Committee Annual Report 2020.** https://cdn.luldplan.com/reports/LULD-2020-Annual-Report.pdf — ~50% decrease in post-9:45 pauses, Q4 2020 vs Q4 2019. Tier: primary.
19. **Nasdaq US Equity Trading Price List.** https://www.nasdaqtrader.com/Trader.aspx?id=PriceListTrading2 — add/remove/midpoint/M-ELO/retail rates. Tier: primary.
20. **NYSE Price List 2026** (last updated 2026-08-11). https://www.nyse.com/publicdocs/nyse/markets/nyse/NYSE_Price_List.pdf — non-tier adding credit $0.0012, SLP Tier 1–5 credits, Floor broker taking $0.0015, non-display tiers. Tier: primary.
21. **Cboe BZX US Equities Fee Schedule** and **Cboe BYX US Equities Fee Schedule**, both effective 2026-09-01. https://www.cboe.com/us/equities/membership/fee_schedule/bzx/ · https://www.cboe.com/us/equities/membership/fee_schedule/byx/ — maker-taker and inverted rates. Tier: primary.
22. **MEMX US Equities Fee Schedule**, effective 2026-08-03. https://info.memxtrading.com/equities-trading-resources/us-equities-fee-schedule/ — base and Tier 1 add, retail rates, non-displayed. Tier: primary.
23. **IEX Exchange Fee Schedule**, effective 2026-09-01. https://www.iex.io/resources/trading/fee-schedule — **`(unverified)`**, rate table rendered dynamically; conflicts with IEX rule filing SR-IEX-2026-03 ($0.0009 spread-crossing remove). Tier: primary but unresolved.
24. **IEX Exchange, Technology / Speed Bump** and **IEX Square Edge, Breaking Down M-Peg and D-Peg.** https://exchange.iex.io/about/speed-bump · https://www.iex.io/article/breaking-down-m-peg-and-d-peg — 350µs, 44-mile coil, CQI 2ms fire duration. Tier: primary.
25. **Nasdaq, The Nasdaq Opening and Closing Crosses.** https://www.nasdaqtrader.com/trader.aspx?id=openclose — order types and NOII windows. **Conflicts with the 2018 rule change on the 3:50/3:55 cutoff — flagged.** Tier: primary but internally inconsistent.
26. **Nasdaq Equity Regulatory Alert #2010-13**, Market Maker Quotation Obligations. https://nasdaqtrader.com/TraderNews.aspx?id=ERA2010-13 — Designated Percentage / Defined Limit construction and derivation from the pause trigger. Tier: primary.
27. **Nasdaq IR, Record Trading Volume on the Nasdaq Closing Cross During the June 2026 Russell US Indexes Reconstitution.** https://ir.nasdaq.com/news-releases/news-release-details/record-trading-volume-nasdaq-closing-cross-during-june-2026 — 4.59bn shares / $334.027bn in 1.63 seconds, 2026-06-26. Tier: primary.
28. **NYSE, Behind the Scenes: An Insider's Guide to the NYSE Closing Auction** and **NYSE Auctions Closing Process Fact Sheet.** https://www.nyse.com/article/nyse-closing-auction-insiders-guide · https://www.nyse.com/publicdocs/nyse/NYSE_Auctions_Closing_Process_Fact_Sheet.pdf — 3:50 MOC/LOC cutoff, 3:59:50 D-quote cutoff, 3:45 imbalance feed start, floor >1/3 of auction volume. Tier: primary.
29. **FINRA, ATS Transparency Data Quarterly Statistics** (most recent: Q2 2026). https://www.finra.org/filing-reporting/otc-transparency/ats-quarterly-statistics — the authoritative ATS volume source; **data files not parsed this pass**, flagged for next pass. Tier: primary.
30. **Investor.gov, Stock Market Circuit Breakers** and **NYSE MWCB FAQ.** https://www.investor.gov/introduction-investing/investing-basics/glossary/stock-market-circuit-breakers · https://www.nyse.com/publicdocs/nyse/NYSE_MWCB_FAQ.pdf — 7/13/20%, 3:25 p.m. cutoff. Tier: primary.

**Trade / industry data**
31. **Cboe, US Equities Market Share.** https://www.cboe.com/us/equities/market_share/ — venue shares and 50.84% TRF, data stamp 2026-04-09. Tier: trade. **Per-exchange decomposition flagged unverified.**
32. **Cboe Insights, Off-Exchange Trends: Beyond Sub-dollar Trading.** https://www.cboe.com/insights/posts/off-exchange-trends-beyond-sub-dollar-trading — ATS = 25% of off-exchange, non-ATS = 75% (April 2023). **Stale but the best-sourced split available.** Tier: trade.
33. **Cboe, 2025 US Equities Year in Review.** https://www.cboe.com/insights/posts/2025-u-s-equities-year-in-review — TRF 50.6% for full-year 2025. Tier: trade.
34. **Liquidnet, Liquidity Landscape Q3 2026 US.** https://www.liquidnet.com/expert-insights/liquidity-landscape-q3-us-2026 — 19.1bn share ADV YTD (+~60% vs 2024), TRF >50% in July 2026, pre/post-market 14.5% of June volume. Tier: trade.
35. **MEMX Insights, Equity ADV, option contracts, and odd lot trades all up year-over-year.** https://memx.com/insights/equity-adv-option-contracts-and-odd-lot-trades-all-up-year-over-year — odd lots 64.4% of trades Feb 2025; 83.4% in >$250 names. Tier: trade.
36. **BMLL, The data beneath the surface: what the first month of Reg NMS actually revealed.** https://www.bmlltech.com/news/market-insight/the-data-beneath-the-surface-what-the-first-month-of-reg-nms-actually-revealed — round-lot change cut odd-lot trading ~20% → 15–16% (**different metric from #35**). Tier: trade.
37. **Databento Microstructure Guide, NYSE D-quotes** and **Market Access Rule** and **Markouts.** https://databento.com/microstructure/d-quote · /market-access-rule · /markout — D-quote mechanics and the 3:50/3:55 imbalance-feed asymmetry. Tier: trade.
38. **Markets Media / Traders Magazine, Quantifying the Cost of Maker-Taker Markets.** https://www.marketsmedia.com/quantifying-the-cost-of-maker-taker-markets/ — markouts most negative on large maker-taker venues, positive on inverted; DFA 5-min VWAP markout study; all-in costs converge. Tier: trade. **`(unverified)` — trade-press summary of an internal buy-side study.**
39. **SIFMA, Supplemental Request for Immediate Extension of Tick Size and Access Fee Compliance Dates** (2026-05-04). https://www.sifma.org/advocacy/letters/supplemental-request-for-immediate-extension-of-tick-size-and-access-fee-compliance-dates — industry request to align tick/fee dates with the Rule 611 review. Tier: trade.
40. **FlexTrade, Round-Lots, Odd-Lots Push Forward, while SEC Delays Tick Size and Access Fees** and **The Order Protection Rule: Is an Equity Market Structure Shake-Up Ahead?** https://flextrade.com/resources/round-lots-odd-lots-push-forward-while-sec-delays-tick-size-and-access-fees/ — implementation timeline corroboration. Tier: trade.

**Law firm commentary (used for corroboration only, never as the sole basis for a number)**
41. **Morrison Foerster**, SEC Proposes Landmark Rollback of Core Regulation NMS Requirements and Delays Implementation of 2024 Market Structure Reforms (2026-06-12). https://www.mofo.com/resources/insights/260612-sec-proposes-landmark-rollback-of-core-regulation — independent confirmation of the November 2027 date.
42. **Skadden**, A New Era for Equity Market Structure (2026-06). https://www.skadden.com/insights/publications/2026/06/a-new-era-for-equity-market-structure
43. **Sidley**, SEC Proposes Rescission of the Order Protection Rule (2026-06). https://www.sidley.com/en/insights/newsupdates/2026/06/sec-proposes-rescission-of-the-order-protection-rule
44. **Katten**, SEC Revises Tick Size, Access Fees and Round-Lot Definition (2024). https://katten.com/sec-revises-tick-size-access-fees-and-round-lot-definition-and-takes-steps-to-disseminate-odd-lot-and-other-better-priced-orders — 30 mils → 10 mils; 0.3% → 0.1% sub-dollar.
45. **WilmerHale**, The SEC Takes Aim at the Trade-Through Rule (2026-06-17). https://www.wilmerhale.com/en/insights/client-alerts/20260617-the-sec-takes-aim-at-the-trade-through-rule

**Academic (labeled as such throughout)**
46. **Dyhrberg & Shkilko**, The Retail Execution Quality Landscape. https://www.aeaweb.org/conference/2024/program/paper/5Gtsa7ra — wholesalers price-improve 65.71% vs exchanges 9.49%; per $1 of spread revenue, $0.24 to retail and $0.01 to the routing broker.
47. **A Disclosure Gap in the Market for Order Flow**, University of Chicago Business Law Review. https://businesslawreview.uchicago.edu/print-archive/disclosure-gap-market-order-flow — Citadel Securities 41% / Virtu 26% / G1X 16%; >90% of marketable retail orders internalized. **`(unverified)` — single source, period unstated.**
48. **Inverted vs maker-taker routing choice and trader information**, Journal of Corporate Finance (ScienceDirect). https://www.sciencedirect.com/science/article/abs/pii/S0927539824000653 — maker-fee orders execute faster, less adverse selection, better informed than maker-rebate orders.
