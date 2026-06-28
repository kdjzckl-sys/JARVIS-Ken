# Derivatives (options, futures, swaps)

A derivative is a contract whose value is *derived* from something else — a stock, a rate, a currency, a commodity. You're not trading the thing; you're trading a claim that pays off based on what the thing does. This is the hardest sub-skill in the lesson set, and it's exactly where S&T interviews filter candidates — so go slow, and make sure Time Value of Money and Fixed Income clicked first.

## Options — the right, not the obligation

An **option** gives you the right (not the duty) to trade an asset at a fixed price by a fixed date. Two flavors:

- **Call** — the right to *buy* at the **strike** price `K`. You want this when you think the asset goes up.
- **Put** — the right to *sell* at the strike `K`. You want this when you think it goes down.

You pay a **premium** up front for that right. Because it's a right and not an obligation, your downside as a buyer is capped at the premium — you simply walk away if it's not worth exercising.

Payoff at expiry (S = the asset's price at the end):

- Call: you make `max(S − K, 0)` — you only exercise if the asset is above the strike.
- Put: you make `max(K − S, 0)` — you only exercise if the asset is below the strike.

The seller (the **writer**) is on the other side: they take the premium up front and take on the obligation. A call writer's loss is theoretically unlimited as the stock rises. This asymmetry — capped loss for the buyer, capped *gain* for the seller — is the heart of options.

## Intrinsic vs time value

An option's premium splits into two parts:

- **Intrinsic value** — what it's worth if you exercised right now. For a call, that's `max(S − K, 0)`. If the stock is $55 and the strike is $50, there's $5 of intrinsic value (the option is **in the money**).
- **Time value** — everything above intrinsic. It's the value of *optionality*: more time means more chance the stock moves your way, and you can't lose more than the premium if it doesn't. An out-of-the-money option (stock below the call strike) has **zero** intrinsic value but still trades for something — that something is all time value.

Time value decays to zero at expiry. At the final bell, an option is worth exactly its intrinsic value — the optionality is used up.

## The Greeks — how an option's value moves

An option's premium responds to several forces at once. The **Greeks** measure each sensitivity. You don't need the formulas; you need the intuition.

- **Delta** — how much the option price moves per $1 move in the underlying. A call with delta 0.50 gains ~$0.50 if the stock rises $1. Delta runs 0→1 for calls, 0→−1 for puts. It's also a rough read on the probability of finishing in the money, and it tells you your effective share-equivalent exposure (delta 0.50 ≈ holding half a share).
- **Gamma** — how fast delta itself changes as the stock moves. High gamma means your directional exposure shifts quickly — delta is a moving target, and gamma is the speed. Highest for at-the-money options near expiry. This is why hedging options is dynamic, not set-and-forget.
- **Vega** — sensitivity to **volatility**. More expected movement in the underlying makes *both* calls and puts worth more (more chance of a big favorable move, downside still capped). When traders "buy vol," they're buying vega. Options are, at bottom, a bet on volatility.
- **Theta** — time decay. Each day that passes, an option loses a bit of time value, all else equal. Theta is negative for the buyer (you bleed value as expiry approaches) and positive for the seller (they collect it). "Theta is working for me" = you sold the option.

One frame ties them together: an option buyer is **long gamma and long vega but short theta** — they profit from big moves and rising volatility, and pay for it through daily time decay. The seller has the mirror position.

## Put-call parity — the no-arbitrage backbone

Calls and puts aren't independent. They're locked together by a no-arbitrage relationship. For European options on a non-dividend stock:

```
C − P = S − K / (1 + r)^T
```

`C` = call price, `P` = put price, `S` = stock price, `K` = strike, and `K / (1+r)^T` is the present value of the strike (TVM, again). 

Why it must hold: a call minus a put (same strike, same expiry) gives you a payoff *identical* to owning the stock and borrowing the discounted strike — both deliver `S − K` at expiry. Two portfolios with the same future payoff must cost the same today, or you'd buy the cheap one, sell the rich one, and pocket a riskless profit. Arbitrageurs enforce this within pennies. Put-call parity is the cleanest example of the no-arbitrage logic that underpins all derivatives pricing — and a near-certain interview question.

## A worked payoff example

You buy a **call**, strike **$50**, premium **$3**. Your break-even is `K + premium = $53` — below that, the premium eats your intrinsic gain.

```
Stock at expiry (S)   Intrinsic max(S−50,0)   − Premium   Net P&L
   45                      0                     −3         −3   (max loss)
   50                      0                     −3         −3
   53                      3                     −3          0   (break-even)
   60                     10                     −3         +7
   75                     25                     −3        +22
```

Loss is floored at **−$3** (the premium) no matter how far the stock falls — that's the right-not-obligation paying off. Upside is uncapped. The seller of this call has the exact opposite: +$3 best case, unbounded loss. That shape — limited risk, unlimited reward for the buyer — is *why* options exist.

## Futures — cost of carry in one line

A **future** is an obligation (not a right) to buy or sell an asset at a set price on a set date — both sides are locked in. Its fair price is the spot price compounded forward at the financing cost, adjusted for any income the asset pays: `Future ≈ Spot × (1 + r)^T − income` — the **cost of carry**. Intuition: buying the future instead of the asset today saves you from financing the asset now, so the future price builds that saved interest back in.

## Interest-rate swaps

An **interest-rate swap** is an agreement to exchange interest payments on a notional amount: one party pays a **fixed** rate, the other pays a **floating** rate (tied to a reference like SOFR). No principal changes hands — just the net interest difference, periodically. 

Why anyone does it: a company with a floating-rate loan that fears rising rates can swap into fixed and lock its cost; a counterparty with the opposite view takes the other side. The swap's value at inception is ~zero (the fixed rate is set so both legs have equal present value via the discounting you know from Fixed Income), then drifts as rates move — making swaps the core tool a rates desk uses to take and hedge interest-rate risk. They are the largest derivatives market in the world by notional.

## Why you care (S&T)

- Derivatives *are* the trading floor. Options, futures, and swaps desks are some of the biggest seats in the bank, and pricing/hedging them is the daily job.
- This is the filter. Interviewers lean hard on options intuition, the Greeks, and put-call parity precisely because they separate people who memorized from people who understand. Knowing delta is a probability proxy, or being able to derive put-call parity from no-arbitrage, signals you think like a trader.
- Kenny's vol and rates reads assume this vocabulary — "the gamma is short into the close," "vol is bid," "receiving fixed in 5s" only parse once these click.

## You now know

- A derivative's value comes from an underlying. **Calls** = right to buy, **puts** = right to sell; the buyer pays a premium and has capped downside, the seller takes the premium and the obligation.
- Premium = **intrinsic** (exercise-now value) + **time value** (optionality), and time value decays to zero at expiry.
- The **Greeks**: delta (move per $1), gamma (how fast delta changes), vega (volatility sensitivity), theta (time decay). A buyer is long gamma/vega, short theta.
- **Put-call parity** (`C − P = S − PV(K)`) locks calls and puts together by no-arbitrage — the foundational pricing constraint.
- **Futures** price off cost of carry (`Spot` compounded forward minus income); an **interest-rate swap** exchanges fixed for floating interest and is how rates desks trade and hedge rate risk.
