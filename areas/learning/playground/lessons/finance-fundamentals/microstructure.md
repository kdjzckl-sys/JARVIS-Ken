# Market microstructure

This is the plumbing: *how* an order you place actually turns into a trade at a price. Valuation tells you what something is worth; microstructure tells you how it gets bought and sold. On a trading desk this is the air you breathe.

## The idea

At any moment, a stock doesn't have one price — it has **two**:

- The **bid** — the highest price someone is willing to *buy* at.
- The **ask** (or offer) — the lowest price someone is willing to *sell* at.

The gap between them is the **bid-ask spread**. If the bid is $10.00 and the ask is $10.02, the spread is 2 cents. You buy at the ask and sell at the bid, so that spread is a real cost you pay just to get in and out.

## The order book

Behind those two prices is a stack of resting orders called the **order book** — every price someone's willing to trade at, and how many shares they want there. The best bid and best ask are just the top of each side of that stack.

- A **limit order** says "trade me, but only at this price or better." It *rests* in the book and adds liquidity. It might not fill.
- A **market order** says "trade me right now at whatever the best price is." It *takes* liquidity and fills immediately — but it pays the spread, and if it's big it eats into the book and gets a worse average price (this is **slippage**).

## Liquidity

**Liquidity** = how easily you can trade size without moving the price. A liquid stock (Apple) has a penny-wide spread and thousands of shares resting at each level — you can buy a lot without budging it. An illiquid one has a wide spread and a thin book — a modest order swings the price. Liquidity is *why* spreads are tight or wide.

## A worked example

The book for a stock looks like:

| Side | Price | Shares |
|------|-------|--------|
| Ask  | 10.03 | 200 |
| Ask  | 10.02 | 500 |
| Bid  | 10.00 | 500 |
| Bid  | 9.99  | 300 |

You send a **market buy for 600 shares**. You take all 500 at 10.02, then 100 at 10.03. Your average fill is ~10.02 — and you've just pushed the best ask up to 10.03. A patient trader would instead post a **limit buy at 10.00**, join the bid, and wait — paying no spread, at the risk of not filling.

## Why you care (S&T)

- The spread is the market-maker's edge and your cost — desks live and die on it.
- "The bid-ask widened" or "a sweep just hit the offer" — Kenny's live tape reads are exactly this vocabulary. Once microstructure clicks, the tape stops being noise.
- Execution *is* a skill: market vs. limit, how to work a large order without telegraphing it, when liquidity is thin (open, close, news).

## You now know

- Bid = best buy price, ask = best sell price, spread = the gap (and your cost).
- The order book is the full stack of resting orders; best bid/ask sit on top.
- Limit orders *add* liquidity and rest; market orders *take* liquidity and pay the spread.
- Liquidity is how much size you can trade without moving price — it's what makes spreads tight or wide.
