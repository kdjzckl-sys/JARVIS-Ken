# Fixed income

A bond is a loan you can trade. You lend money, you get fixed payments back on a schedule, and you get your principal at the end. "Fixed income" is the world of these instruments — and it's the biggest thing S&T desks trade. This lesson builds straight on Time Value of Money, so make sure that one clicked first.

## The idea

Buy a bond and you're owed two things:

- **Coupons** — periodic interest payments, usually a fixed % of face value.
- **Face value (par)** — the principal, paid back at **maturity**.

A 5-year bond with $1,000 face and a 4% annual coupon pays you $40 a year for 5 years, then $1,000 at the end. Those are the cash flows. Nothing more.

## Price is just present value

Here's the payoff from the TVM lesson: **a bond's price is the present value of all its cash flows**, discounted at the market's required rate — the **yield**.

```
Price = Σ  coupon / (1 + y)^t   +   face / (1 + y)^N
```

You don't need to compute that by hand yet. You need the consequence of it.

## The one thing everyone must know: price and yield move inversely

Because yield `y` sits in the denominator, **when yield goes up, price goes down** — and vice versa. Always. This is the single most important fact in fixed income.

Intuition without the algebra: your bond pays a fixed 4%. If new bonds start paying 6% because rates rose, nobody wants yours at full price — so its price *falls* until its effective yield matches the 6% on offer. The cash flows are fixed; only the price can move to re-price the bond to the market.

## Duration — how much price moves

**Duration** measures how sensitive a bond's price is to a change in yield. Roughly:

```
% price change  ≈  - duration × (change in yield)
```

A bond with **duration 7**, if yields rise **1%**, loses about **7%** of its price. Longer-maturity bonds have higher duration, so they swing more when rates move. Duration is your rate-risk dial.

(There's a second-order correction called **convexity** — duration is a straight-line estimate, and for big yield moves the real price curve bends in your favor. That's a later lesson; for now, duration is the workhorse.)

## A worked example

You hold a bond, **modified duration 7**, currently priced at **$1,000**. The Fed surprises and yields jump **0.5%** (50 basis points). Estimate the hit:

```
% change ≈ -7 × 0.5%  =  -3.5%
new price ≈ 1000 × (1 - 0.035) = $965
```

You just lost ~$35 of price on a rate move — without anything about the *company* changing. That's interest-rate risk, and it's the core risk a rates desk manages.

## Why you care (S&T)

- Fixed income is the largest, most rate-sensitive corner of the market — rates desks, credit desks, the lot.
- "Duration," "the curve steepened," "yields backed up" — this is the daily language. Kenny's rate reads assume it.
- Every rate move reprices trillions in bonds through this exact mechanism. Internalize price↔yield and duration and you understand the engine.

## You now know

- A bond = coupons on a schedule + face value at maturity. Its price is the present value of those cash flows.
- **Price and yield move inversely** — the one fact to never forget, and *why* (fixed cash flows, only price can adjust).
- **Duration** estimates price sensitivity: `%Δprice ≈ -duration × Δyield`. Duration 7, +1% yield → ~-7%.
- Convexity is the curvature correction on top of duration — flagged now, drilled later.
