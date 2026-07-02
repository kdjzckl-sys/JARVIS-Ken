# Foreign Exchange (FX)

**Track:** finance-fundamentals  
**Skill:** fx  
**Prereqs:** microstructure, fixed-income  
**Hardest sub-skill?** no

---

## The core idea

**FX is just the price of one currency in terms of another.** Nothing more. If you want Japanese yen and have US dollars, there is a price for that exchange — the exchange rate. The FX market is where that price is discovered, second by second, by the world's largest pool of buyers and sellers.

Because every cross-border transaction — trade, investment, tourism, debt repayment — requires converting currencies, FX is the biggest financial market on the planet by volume: roughly $7.5 trillion in daily turnover. Unlike equities or bonds, it has no central exchange. It is a global, decentralized, over-the-counter (OTC) market that runs 24 hours a day, five days a week, across Tokyo, London, and New York sessions.

---

## Exchange rate notation

**Spot rate:** The price to exchange one currency for another right now (settled in two business days — "T+2").

Exchange rates are quoted as a **currency pair**. The convention is:

> **EUR/USD = 1.0850**

Read as: **one euro costs 1.0850 US dollars.**

- The **base currency** is on the left (EUR). You're pricing one unit of this.
- The **quote (counter) currency** is on the right (USD). This is how many you pay.

**Direction matters.** EUR/USD = 1.0850 and USD/EUR = 0.9217 say the same thing from opposite sides. Never mix them up when doing math.

**USD-based conventions:**

| Pair | How quoted | Name |
|---|---|---|
| EUR/USD | How many USD per EUR | "Euro dollar" |
| GBP/USD | How many USD per GBP | "Cable" |
| USD/JPY | How many JPY per USD | "Dollar-yen" |
| USD/CHF | How many CHF per USD | "Dollar-swissy" |
| AUD/USD | How many USD per AUD | "Aussie" |

USD/JPY is "dollar per yen flipped" — USD is the base and JPY is the quote. This is because Japan historically has low rates, so it's intuitive to price yen in terms of dollars, not the other way around.

---

## Worked example: a spot trade

You run Auctus and invoice a UK client for £10,000. They pay in GBP. You need USD to cover payroll.

Current spot: **GBP/USD = 1.2700**

You sell £10,000 → receive **£10,000 × 1.2700 = $12,700**

If the rate were GBP/USD = 1.3200 instead, you'd receive $13,200. The same pound payment is worth $500 more. That's FX risk in action.

---

## Bid–ask spread and pips

Just like the equities microstructure lesson, FX has a two-sided quote:

- **Bid:** price the dealer will buy the base currency (what you get when selling)
- **Ask (offer):** price the dealer will sell the base currency (what you pay when buying)

> EUR/USD: **1.0848 / 1.0851**

Spread = 0.0003 = **3 pips**. A **pip** (percentage in point) is 0.0001 for most pairs — the 4th decimal place. For USD/JPY, it's 0.01 (2nd decimal).

The bid–ask spread is the market maker's compensation. Liquid pairs (EUR/USD, USD/JPY) have spreads of 1–3 pips. Exotic pairs (USD/ZAR) can be 50–200 pips.

---

## Cross-rates

A **cross rate** is a currency pair that doesn't involve USD, calculated from two USD pairs.

**Example:** You want EUR/GBP. You know:
- EUR/USD = 1.0850
- GBP/USD = 1.2700

$$\text{EUR/GBP} = \frac{\text{EUR/USD}}{\text{GBP/USD}} = \frac{1.0850}{1.2700} = 0.8543$$

One euro costs 0.8543 pounds. If the market is quoting something different, there's an **arbitrage** — you can round-trip EUR→USD→GBP→EUR and make risk-free profit until the mispricing closes.

---

## Spot vs. forward markets

**Spot:** Exchange now (T+2 settlement). The market you've been reading about.

**Forward:** Lock in an exchange rate today for a transaction that happens in the future — say, in 90 days. You agree on the **forward rate** now; actual exchange happens at expiry.

**Who uses forwards:** A company that knows it will receive £5M in 90 days and wants to eliminate FX uncertainty. They sell the £5M forward today, locking in a known USD amount.

**How is the forward rate set?**

This is where your fixed-income prereq pays off.

---

## Covered interest parity (CIP)

**The most important concept in FX.** CIP says the forward rate is not a prediction of where the spot rate will be — it is the **no-arbitrage price** derived from interest rates in both countries.

**The logic:**

You have $1M for 1 year. You have two paths:

- **Path A:** Invest in the US at US 1Y rate $r_{US}$. Receive $1M × (1 + r_{US})$ in one year.
- **Path B:** Convert to EUR at spot S (USD per EUR), invest in Europe at $r_{EUR}$, and **lock in a forward contract today** to convert back to USD in one year at the forward rate F.

If both paths are risk-free (you've locked in the forward), they must produce the same dollar result. Otherwise someone would borrow in the cheap currency and invest in the expensive one and pocket the spread — which arbitrage will close instantly.

**The CIP equation:**

$$F = S \times \frac{1 + r_{USD}}{1 + r_{EUR}}$$

Where S and F are spot and forward rates in USD per EUR.

**Worked example:**

- Spot EUR/USD: 1.0850 (S = 1.0850 USD per EUR)
- US 1Y rate: 5.25%
- Euro 1Y rate: 3.75%

$$F = 1.0850 \times \frac{1.0525}{1.0375} = 1.0850 \times 1.01446 = 1.1007$$

The 1-year EUR/USD forward is 1.1007 — the euro is at a **forward premium** (more USD per EUR forward than spot) because US rates are higher. The market is compensating for the fact that you're giving up higher US yields by holding euros.

**Key takeaway:** When US rates are higher than foreign rates, the dollar is expected to be cheaper in the forward market (foreign currency at a premium). This is the math of interest rate parity — rates and forward FX are locked together by no-arbitrage.

---

## Forward premium and discount

| Condition | Forward rate | Name |
|---|---|---|
| $r_{USD} > r_{foreign}$ | F > S (USD per foreign) | Foreign at forward premium |
| $r_{USD} < r_{foreign}$ | F < S | Foreign at forward discount |

In the example above, $r_{USD}$ = 5.25% > $r_{EUR}$ = 3.75%, so the euro is at a forward premium (F > S in USD per EUR).

**Swap points:** The difference F − S is called the **forward points** or **swap points**. They're quoted as pips and added to (or subtracted from) the spot rate. In the example: (1.1007 − 1.0850) × 10,000 = 157 pips — the 1-year EUR/USD "forward at +157."

---

## FX market structure (microstructure applied)

Your microstructure lesson covered how prices are set and who the players are. In FX:

**Tier 1 (interbank market):** Major banks (JPMorgan, Citi, Deutsche, Barclays) trade directly with each other in the "interdealer" market. Spreads are razor-thin. Minimum ticket size: $1M–$5M.

**Tier 2 (bank-to-client):** Banks act as market makers for corporations, hedge funds, and asset managers. Spreads are wider — banks earn the markup.

**ECNs and retail:** Electronic platforms (EBS, Reuters Matching, then retail FX brokers) aggregate price and route orders. Retail traders get the widest spreads and pay financing on leveraged positions.

**No central exchange.** Unlike NYSE or CME, FX is OTC. Price discovery happens across thousands of bilateral relationships simultaneously. The "spot rate" you see on Bloomberg is a mid-price aggregate — different counterparties will give you slightly different quotes depending on size, relationship, and platform.

**Liquidity by session:**
- **Tokyo (8am–5pm JST):** Asia-Pacific pairs (USD/JPY, AUD/USD) most liquid
- **London (8am–5pm BST):** Highest global volume; 40%+ of all FX flows here
- **New York (8am–5pm EST):** USD pairs, overlap with London is peak liquidity
- **London–New York overlap (1pm–5pm BST):** The most active window globally

---

## FX risk categories

**Transaction risk:** A known future cash flow in a foreign currency. (The Auctus £10k example.) Manageable with forwards.

**Translation risk:** A company with foreign subsidiaries must convert their local balance sheets to the home currency for reporting. Accounting volatility, not cash volatility.

**Economic (operating) risk:** Long-run competitive impact of exchange rates on revenues and costs. A UK competitor benefits if GBP weakens — their labor costs in GBP become cheaper relative to your USD costs.

---

## Hedging FX risk

**Forward contract:** Lock in the rate. Zero cost (no premium), but you give up any favorable move. Most common for corporates.

**FX options (call/put on currency):** Pay a premium to get the right, not obligation, to exchange at a set rate. Allows participation in favorable moves while capping the downside. More expensive but asymmetric.

**Natural hedge:** Match revenue and cost currencies. If Auctus invoices UK clients in GBP and hires a UK contractor in GBP, the FX risk cancels internally. No derivative needed.

---

## Key terminology

| Term | What it means |
|---|---|
| **Spot rate** | Exchange rate for immediate delivery (T+2 settlement) |
| **Forward rate** | Exchange rate agreed today for future delivery; set by CIP |
| **Base currency** | The "one unit" in the pair (left side); e.g., EUR in EUR/USD |
| **Quote currency** | What you pay per unit of base (right side); e.g., USD in EUR/USD |
| **Pip** | Smallest standard unit of FX movement; 0.0001 for most pairs |
| **Bid–ask spread** | Market maker's cut; wider for illiquid/exotic pairs |
| **Cross rate** | A pair derived without USD (e.g., EUR/GBP = EUR/USD ÷ GBP/USD) |
| **CIP (covered interest parity)** | No-arbitrage link between spot, forward, and rate differentials |
| **Forward premium/discount** | Forward > spot or < spot, driven by interest rate differential |
| **Swap points** | Forward rate − spot rate, quoted in pips |
| **Interbank market** | Tier-1 FX where major banks deal directly |

---

## Why this matters to you

**S&T career:** FX is one of the largest desks in macro trading. Rates and FX are inseparable — every macro trade involves an FX view because rate differentials drive forward rates (CIP). If you interview for a macro or rates desk, "walk me through covered interest parity" is a live question. FX options desks apply everything in your derivatives lesson to currency.

**Kenny's market briefs:** When Kenny says "DXY surged 1.2%" he's saying the US dollar strengthened against a basket of currencies (euro, yen, sterling, CAD, SEK, CHF). That reprices every dollar-denominated commodity, every EM debt burden, and every multinational's overseas earnings. "EM currency stress" means investors are fleeing local currencies into dollars — often a systemic risk signal.

**Auctus international expansion:** The moment Auctus invoices a non-US client, you have FX exposure. Understanding forwards means you can lock in your margin the instant you sign the contract, not gamble on the rate at payment date.

**Alt. Ego fundraising:** If Alt. Ego raises from a foreign VC or distributes equity to international early hires, you'll encounter FX in cap tables and term sheets. More practically: understanding that the Fed's rate policy drives the dollar, which drives global capital flows, tells you whether VC risk appetite (which correlates with dollar strength and US rates) is expanding or contracting.

---

## Common misconceptions

**"The forward rate predicts the future spot rate."** No. The forward rate is a no-arbitrage price set by interest rates today. Markets are notoriously bad at predicting spot rates — the forward is often wrong as a forecast. It is correct as a hedging price.

**"FX is just speculation."** Most FX volume is transactional (hedging trade flows, international investment) and institutional (pension funds rebalancing). Pure speculation is a minority of the market.

**"A strong dollar is always good."** For the US consumer importing goods, yes. For a US multinational reporting overseas earnings, no — a strong dollar shrinks the USD value of foreign revenues. For EM countries borrowing in dollars, a strong dollar is a debt crisis trigger.

**"You need to predict exchange rates to trade FX."** Corporates don't predict — they hedge. They lock in the forward rate and remove the uncertainty entirely. Traders try to predict; corporates try to remove risk.

---

## You now know

- An exchange rate is the price of one currency in terms of another; base/quote convention determines direction
- Spot settles in T+2; forwards lock in a rate today for future exchange
- CIP: forward rate = spot × (1 + domestic rate) / (1 + foreign rate) — interest rate differentials drive forward premiums/discounts
- FX has no central exchange; it's an OTC interbank market; London session = highest global volume
- Bid–ask spreads are the market maker's margin; liquid pairs have 1–3 pip spreads
- Cross rates are derived from two USD pairs; mispricings create arbitrage that closes instantly
- Three categories of FX risk: transaction, translation, economic; forwards and options are the hedge tools

The skills that build directly on this one: **derivatives** (currency options and FX forwards are derivatives; options pricing applies identically), and **risk** (portfolio-level FX exposure, Value-at-Risk across multi-currency books, and hedging efficiency are all risk-management problems).
