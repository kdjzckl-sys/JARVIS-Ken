# Derivatives (options / futures / swaps)

**Track:** finance-fundamentals  
**Skill:** derivatives  
**Prereqs:** fixed-income, equities  
**Hardest:** yes — this is the filter skill. Master this and the rest of the track opens cleanly.

---

## What a derivative is

A **derivative** is a contract between two parties whose value depends on — *derives from* — the price of something else (the **underlying**). The underlying can be a stock, bond, currency, commodity, index, interest rate, or even another derivative.

You never have to own the underlying to trade the derivative. That's the entire point. You're buying *exposure*, not the asset itself.

The payoff from a derivative position is determined by a rule baked into the contract. Every derivative is just a different rule.

---

## The big three

### 1. Forwards and Futures

A **forward** is an agreement to buy or sell an underlying at a specific price (the **forward price**) on a specific future date. Both sides are locked in — buyer must buy, seller must sell.

**Example:** Today wheat is $6.00/bushel. You're a bread company. You worry it'll hit $8 by harvest. You enter a forward to buy 10,000 bushels in 90 days at $6.50. No money changes hands today. In 90 days, you pay $6.50 regardless of the spot price.

- If spot = $8.00: you're up $1.50/bushel ($15,000 saved)  
- If spot = $5.00: you're down $1.50/bushel ($15,000 overpaid) — but you also saved your supply chain

This is **hedging**. The bread company accepted a small guaranteed loss risk to eliminate a large unacceptable one.

A **future** is a standardized, exchange-traded forward with daily mark-to-market (gains and losses settled each day to your margin account, not at expiry). This kills counterparty risk — the exchange stands in the middle.

**No-arbitrage forward price:** The fair forward price for a non-dividend-paying asset is:

```
F = S × e^(r × T)
```

Where:
- `S` = current spot price  
- `r` = risk-free rate (annualized)  
- `T` = time to delivery in years

If `F` were higher than this, you could: borrow money, buy spot, sell the forward, deliver at expiry, repay the loan, and pocket free money. Markets arb this away instantly. This no-arbitrage argument — "if it weren't this price, I could build a riskless profit" — is the foundation of all derivative pricing.

---

### 2. Options

Options are the most important derivative for S&T. You'll spend more time on these than anything else in this track.

An option gives the buyer the **right, but not the obligation**, to transact at a fixed price (the **strike**, K) on or before a fixed date (**expiry**, T). The buyer pays an upfront **premium** for this right.

Two types:

| Type | Right | Buyer makes money when... |
|------|-------|--------------------------|
| **Call** | Buy the underlying at strike K | Underlying price rises above K |
| **Put** | Sell the underlying at strike K | Underlying price falls below K |

The person who sells (writes) an option collects the premium and takes the opposite obligation.

#### Payoff at expiry

Let S_T = underlying price at expiry, K = strike, P = premium paid.

**Long call payoff:** `max(S_T − K, 0) − P`  
**Long put payoff:** `max(K − S_T, 0) − P`

The `max(·, 0)` is critical. If the option is out-of-the-money (would cost you money to exercise), you simply don't exercise. Your loss is capped at the premium you paid.

**Worked example:**

AAPL is at $200. You buy a call with K = $210, expiry in 60 days, premium = $5 per share (each contract = 100 shares, so $500 total outlay).

| AAPL at expiry | Payoff per share | P&L per share | Total P&L |
|---------------|-----------------|---------------|-----------|
| $180 | 0 | −$5 | −$500 |
| $210 | 0 | −$5 | −$500 |
| $215 | $5 | $0 | $0 |
| $225 | $15 | $10 | $1,000 |
| $250 | $40 | $35 | $3,500 |

Break-even: K + premium = $210 + $5 = **$215**.

Maximum loss: limited to the $500 premium (you can't lose more than you paid).  
Maximum gain: unlimited (stock can go arbitrarily high).

This asymmetry — capped downside, unlimited upside — is the core feature of options. You're buying optionality.

#### Moneyness

- **In-the-money (ITM):** exercising now would be profitable. Call ITM when S > K. Put ITM when S < K.
- **At-the-money (ATM):** S ≈ K
- **Out-of-the-money (OTM):** exercising now would hurt you

#### Option value = Intrinsic value + Time value

**Intrinsic value** = what you'd get if you exercised right now = `max(S − K, 0)` for a call.

**Time value** = everything else. Even a $200 stock with a $210 call has value *before* expiry because there's a chance it'll hit $210. Time value decays to zero at expiry — this is called **theta decay**. It accelerates as expiry approaches.

A key insight: you almost never actually exercise early. You sell the option back to the market and capture both intrinsic + remaining time value. Exercise only at expiry (for European options, exercise is only allowed at expiry; American options allow early exercise).

#### Put-call parity

For European options on a non-dividend-paying stock:

```
C − P = S − K × e^(−rT)
```

Where C = call price, P = put price, S = spot, K = strike, r = risk-free rate, T = time to expiry.

This is a no-arbitrage relationship. If it's violated, you can construct a riskless profit. It connects calls and puts to each other and to the underlying — which means if you know any three of the four (C, P, S, forward price), you know the fourth.

Put-call parity is how trading desks run consistency checks on their books.

---

### 3. Swaps

A **swap** is an agreement to exchange cash flow streams. No principal changes hands; you're just swapping payment obligations.

**Interest rate swap (IRS)** — the most common:

Company A has a floating-rate loan (paying SOFR + 2%). They want certainty. They enter a swap with Bank B:
- A pays Bank B a fixed rate (say 5%)  
- Bank B pays A the floating SOFR rate

Net effect: A is now synthetically paying fixed (5% + 2% spread = 7% effectively). The floating exposure is neutralized.

Why does this exist? Different entities have comparative advantages in different funding markets. The swap lets both sides exploit that.

**Credit default swap (CDS)** — insurance on a bond:

You own $10M of Tesla bonds and worry about default. You buy a CDS: you pay a premium periodically, and if Tesla defaults, the protection seller pays you face value for the bonds. It's bond insurance. It also lets you speculate on credit quality without owning the bonds.

---

## The Greeks (delta, gamma, vega, theta)

Options traders manage **Greeks** — sensitivities of the option's price to market variables. These are the vocabulary of an options desk.

| Greek | What it measures | Sign for long call |
|-------|-----------------|-------------------|
| **Delta (Δ)** | Change in option price per $1 move in underlying | 0 to +1 |
| **Gamma (Γ)** | Rate of change of delta per $1 move in underlying | Positive |
| **Vega (ν)** | Change in option price per 1% move in implied volatility | Positive |
| **Theta (Θ)** | Change in option price per 1 day passing | Negative (decay) |

**Delta** is the most important day-to-day. A delta of 0.4 means: for every $1 the stock moves, the option moves $0.40.

**Delta-hedging**: if you're short 100 calls with delta 0.4, you buy 40 shares of underlying to neutralize directional exposure. You're now running a "delta-neutral" position — you don't care which way the stock moves, you care about *volatility* and *time*.

**Gamma** is the enemy of the delta-hedger. As the stock moves, delta changes (gamma measures how fast), so your hedge becomes stale constantly. You have to re-hedge. This is called **dynamic hedging**. Every re-hedge has a cost — that cost is what you're paying for if you're long gamma.

**Vega** — options are a bet on realized volatility vs implied volatility. If you buy a call when implied vol is 20% and the stock actually moves as if vol were 30%, you made money even if the stock didn't move the direction you expected. This is the core insight behind volatility trading.

---

## Black-Scholes (the pricing engine)

The **Black-Scholes model** (1973) gives an analytic price for a European option assuming:
- The underlying follows geometric Brownian motion (log-normal returns)
- No dividends
- Constant volatility and interest rates
- No transaction costs

```
Call price = S × N(d1) − K × e^(−rT) × N(d2)

d1 = [ln(S/K) + (r + σ²/2)T] / (σ√T)
d2 = d1 − σ√T
```

Where:
- `N(·)` = cumulative standard normal distribution
- `σ` = volatility of the underlying (annualized)
- All other variables as before

Don't memorize the formula. Understand what it says: the call price is essentially the expected value of `max(S_T − K, 0)` discounted back to today, weighted by the probability the option expires in the money. The two `N(·)` terms handle that probability weighting.

The key input the market *doesn't* observe directly is **σ** — volatility. Black-Scholes is inverted daily: given the market price of the option, what volatility does it imply? This is **implied volatility (IV)** — the market's consensus forecast of future volatility baked into the option price. When you hear "vol is elevated," this is what traders mean.

**The volatility smile**: Black-Scholes assumes constant σ across strikes. In reality, OTM puts trade at higher IV than ATM options (because markets price in tail risk / crash risk). Plot IV vs strike and you get a skewed smile. Managing this skew is what structured products desks spend their careers on.

---

## Why Kenneth should care

**For S&T:** Options desks are among the most intellectually demanding seats in a bank. Delta-hedging, gamma scalping, vol surface management — all of this sits on the math you just learned. An interviewer will ask you to price a call, explain put-call parity, or walk through delta-hedging. You now have the vocabulary.

**For portfolio/risk:** Every equity position has embedded optionality. Convertible bonds are bonds + a call on equity. Credit has default optionality. Understanding derivatives unlocks reading every complex instrument.

**For Auctus clients:** Private businesses use FX forwards and interest rate swaps constantly without knowing it. If a client has a floating-rate loan or international revenue, you understand their exposure better than they do.

---

## You now know

- A derivative is a contract whose value derives from an underlying; you're buying exposure, not the asset
- Forwards lock in a future price with no upfront payment; futures are exchange-traded forwards with daily settlement
- Calls give the right to buy, puts give the right to sell — buyer's loss is capped at premium, gain is unlimited for calls
- Option value = intrinsic value + time value; time value decays to zero at expiry
- Put-call parity: C − P = S − PV(K) — a no-arbitrage identity connecting calls, puts, and the underlying
- Interest rate swaps exchange fixed for floating payments; CDSs are bond insurance (and speculation tools)
- The Greeks (delta, gamma, vega, theta) measure option sensitivity to market variables — delta-hedging neutralizes direction, leaving a bet on vol and time
- Black-Scholes prices European options; implied volatility is the market's vol forecast backed out of option prices

---

## What to push next

- **Risk and portfolio theory** — now that you have derivatives, you can understand how portfolios use options to hedge tail risk (put protection, collars, variance swaps)
- **Credit** — CDSs and structured products build directly on the option logic here
- Deep-dive: vol surface and skew (why the smile exists, how desks manage it)
- Deep-dive: delta-gamma hedging mechanics (walk through a real re-hedge numerically)
