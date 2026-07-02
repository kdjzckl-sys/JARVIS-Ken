# Market Microstructure

**Track:** finance-fundamentals  
**Skill:** microstructure  
**Prereqs:** none  
**Hardest sub-skill?** no

---

## The core idea

When you buy a stock, you don't call a company and hand them money. You submit an order into a market — a system where buyers and sellers find each other — and a trade happens through a set of rules called **market microstructure**. Microstructure is the study of that mechanism: how prices get set in real time, who provides liquidity, how orders execute, and where the bid/ask spread comes from.

This matters at a fundamental level because it's the difference between the theoretical price of an asset and the price you actually pay. For a retail investor, those frictions are small. For a trader executing hundreds of millions of dollars a day, they're the whole game.

---

## The bid-ask spread: the cost of immediacy

At any moment in a market, there are two prices:

- **Bid** — the highest price any buyer is currently willing to pay
- **Ask (offer)** — the lowest price any seller is currently willing to accept

The gap between them is the **bid-ask spread**. It is not a fee charged by the exchange. It is the cost of getting an immediate trade done.

**Example:** Apple (AAPL) bid $195.10, ask $195.12. Spread = $0.02.

If you want to **buy immediately**, you pay $195.12 (the ask). If you want to **sell immediately**, you get $195.10 (the bid). You never get the midpoint ($195.11) unless you're patient and wait for the other side to come to you.

The person on the other side of your trade — who will sell to you at the ask or buy from you at the bid — is a **market maker**. They profit from the spread because they're buying at $195.10 and selling at $195.12 across many trades. Their job is to provide liquidity; the spread is their compensation for the risk of holding inventory they didn't choose.

---

## Order types

**Market order** — execute immediately at whatever the current best price is. You trade fast; you don't control the price. Used when speed matters more than price.

**Limit order** — execute only at a specified price or better. You control the price; you might not trade at all if no one meets your price. You go into the order book and wait.

**Stop order** — becomes a market order once a trigger price is reached. Used to cap losses (stop-loss) or to enter a position on a breakout. Risk: in a fast-moving market, the actual fill price can be far from the trigger.

**Immediate-or-cancel (IOC) / Fill-or-kill (FOK)** — execute whatever quantity is available right now and cancel the rest (IOC), or execute the full size or nothing (FOK). Used by institutional traders who don't want partial fills sitting in the book.

---

## The order book

A **limit order book (LOB)** is a real-time queue of all outstanding limit orders. Every exchange maintains one. It looks like this:

```
BID SIDE              ASK SIDE
Size    Price     |   Price    Size
300    $195.09    |   $195.12  200
500    $195.08    |   $195.13  400
1,200  $195.07    |   $195.14  600
```

The best bid ($195.09 here) and best ask ($195.12) together are called the **National Best Bid and Offer (NBBO)** in the US. Exchanges are legally required to route your trade to wherever the NBBO is.

When a market order arrives and hits the ask side, it eats through limit orders starting from $195.12. If the order is big enough, it climbs the ask ladder — $195.12, then $195.13, then $195.14 — paying higher and higher prices. This is called **market impact** or **slippage**: large orders move the price against the person placing them.

---

## Price discovery

**Price discovery** is the process by which information gets incorporated into prices. Every trade is a piece of information. When a large buyer repeatedly hits the ask, other participants notice and the price rises. When bad news hits, sellers flood in and prices fall.

The efficiency of price discovery depends on:
- **Liquidity** — how much size can be absorbed without moving the price
- **Information** — how quickly informed traders can act on new data
- **Competition** — more competing market makers tighten spreads and deepen books

In a liquid market (S&P 500 futures, Apple, EUR/USD), the spread is tiny and a $1M order barely moves the price. In an illiquid market (a micro-cap stock, an exotic bond), the spread is wide and even modest orders shift prices significantly.

---

## Why spreads are wider in risky markets

A market maker is always offering to buy and sell. They bear three risks:

1. **Inventory risk** — they now hold stock they didn't choose, and it might fall
2. **Adverse selection** — the person trading with them might know something they don't (an informed trader); if so, the market maker systematically loses to them
3. **Operational risk** — errors, system failures

The spread must compensate for all three. In volatile or opaque markets (thin stocks, stressed conditions), adverse selection risk is highest, so spreads widen. In calm, transparent, liquid markets, spreads compress to near-zero.

This is why S&P 500 E-mini futures might trade at a 0.25-point spread and a penny stock trades at 2–5% of its price.

---

## Worked example

**Setup:** You want to buy 10,000 shares of XYZ, currently trading at $50 bid / $50.05 ask with 2,000 shares at each price level across the book.

**Your cost if you execute a market order:**
- First 2,000 shares at $50.05
- Next 2,000 shares at $50.06 (next ask level)
- Next 2,000 shares at $50.07
- Next 2,000 shares at $50.08
- Last 2,000 shares at $50.09

Average fill: ($50.05 + $50.06 + $50.07 + $50.08 + $50.09) / 5 = **$50.07**  
versus the quoted ask of $50.05.

You paid $0.02/share more than the posted price due to slippage. On 10,000 shares, that's $200 of extra cost that never appears as a commission — it's pure market impact.

**If you instead placed a limit order at $50.05:** you'd get the first 2,000 shares and wait for the rest. You'd get a better average price but no guarantee the order fills.

This tradeoff — speed vs. price — is at the core of execution strategy.

---

## Key terminology

| Term | What it means |
|---|---|
| **Bid** | Best current buy price |
| **Ask / Offer** | Best current sell price |
| **Spread** | Ask minus bid; cost of immediacy |
| **Market maker** | Entity quoting both bid and ask, profiting from the spread |
| **Liquidity** | How easily size can be traded without moving the price |
| **Market impact / slippage** | The price movement caused by your own order |
| **Order book (LOB)** | Live queue of all outstanding limit orders at each price level |
| **NBBO** | National Best Bid and Offer — the best prices available across all exchanges |
| **Adverse selection** | Risk that the counterparty has better information than you |
| **Price discovery** | The process by which information gets incorporated into prices |
| **Dark pool** | Off-exchange venue where large orders execute anonymously to avoid market impact |

---

## Why this matters to you

**S&T career:** You will live in this layer. Sales and trading desks don't just decide what to buy — they worry about *how* to buy it, when, and at what cost. Execution quality (getting good fills) is a competitive advantage. Understanding why spreads move, why books thin out when volatility spikes, and how large orders affect prices is basic fluency.

**Kenny's market briefs:** When Kenny describes a stock "gapping up" or says "there's no liquidity in the bond market right now," he's describing microstructure phenomena — order imbalances, thin books, and the breakdown of normal bid-ask relationships. You'll read those briefs much better knowing this framework.

**Equities and derivatives (next skills):** You cannot understand how options are priced in practice without understanding that market makers hedge their inventory and widen spreads when volatility is high. Microstructure is the physical layer that the theoretical models sit on top of.

**Auctus:** If a client is running algo trading or any kind of systematic execution, microstructure is the relevant domain. Understanding this makes you credible in conversations with quantitative or institutional clients.

---

## Common misconceptions

**"The price on my screen is what I pay."** Only for very small orders in liquid stocks. The moment you trade more than the displayed size at the best ask, you start climbing the book and paying more.

**"Market makers are bad — they skim money off the top."** Market makers take on real risk (inventory, adverse selection) and provide a genuine service: you can always get a trade done immediately because they stand ready. Without them, you'd have to wait indefinitely for a natural counterparty.

**"Spreads are just a broker fee."** The spread and the broker commission are separate. You can trade at a $0 commission broker and still pay a spread on every trade.

---

## You now know

- What the bid-ask spread is and where it comes from (compensation for liquidity risk)
- The four core order types (market, limit, stop, IOC/FOK) and when to use each
- How the limit order book is structured and how large orders climb it
- What market impact / slippage is and why it's invisible but real
- What price discovery means and why liquidity determines how fast it happens
- Why spreads widen in volatile and illiquid markets (adverse selection + inventory risk)

The skills that build directly on this one: **equities** (microstructure governs how stock prices move in real time around news/earnings), **FX** (currency markets are dealer markets that run almost entirely on bid-ask spreads and inventory management), and **derivatives** (options market makers widen spreads when vol is high — same adverse-selection logic).
