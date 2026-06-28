# FX (foreign exchange)

FX is the market for trading one currency against another — the largest, most liquid market on earth, trading trillions a day, around the clock. A currency isn't priced in dollars the way a stock is; it's priced in *another currency*. That one twist is the source of every quirk in this lesson.

## Quote conventions — base and quote

A currency pair always has two sides. In **EUR/USD = 1.10**:

- **EUR** is the **base** currency — the thing being priced.
- **USD** is the **quote** (or counter) currency — what you pay in.

So 1.10 means *one euro costs 1.10 dollars*. If the pair rises to 1.12, the euro **strengthened** (costs more dollars) and the dollar weakened — same fact, two ways of saying it. The base is always the unit you're buying one of. Getting the direction right is the entire foundation: "EUR/USD up" = euro up, dollar down. Reverse it and every trade is backwards.

## Spot vs forward

- **Spot** — the exchange rate for trading *now* (settling in ~2 business days). The price on the screen.
- **Forward** — the rate agreed *today* for an exchange that settles at a future date. You lock the rate now, exchange later.

The forward rate is **not** a forecast of where spot will go. It's pinned by the interest rate difference between the two currencies — and that pin is a no-arbitrage law, not an opinion.

## Why rates drive currencies

The forward price comes straight from the fact that you could hold *either* currency and earn its interest rate in the meantime. If euros earn 2% and dollars earn 5%, holding dollars earns you 3% more. For there to be no free lunch, the euro must be *more expensive* in the forward market — its forward price rises just enough to cancel the dollar's interest advantage. This is **covered interest parity (CIP)**:

```
Forward = Spot × (1 + r_quote) / (1 + r_base)
```

The currency with the *higher* interest rate trades at a forward **discount** (it buys fewer of the other currency forward than at spot). The market prices away the rate gap so you can't earn it risklessly. This is why FX traders watch central banks obsessively: a rate hike changes the relative return on holding a currency, which moves spot and resets every forward.

## A worked example — covered interest parity

Spot **EUR/USD = 1.10**. One-year rates: USD **5%**, EUR **2%**. What's the 1-year forward?

```
Forward = Spot × (1 + r_USD) / (1 + r_EUR)
        = 1.10 × (1.05 / 1.02)
        = 1.10 × 1.0294
        = 1.1324
```

The euro is worth *more* dollars forward (1.1324 vs 1.10) — exactly enough to offset the 3% extra interest a dollar holder earns. Check the arbitrage is dead: take $1.10, either (a) buy 1 euro, invest at 2% → 1.02 euros, sell forward at 1.1324 → **$1.155**; or (b) keep the dollars at 5% → 1.10 × 1.05 = **$1.155**. Identical. CIP is the rate that makes both paths break even — if the forward were anything else, you'd borrow one currency, lend the other, and lock a riskless profit.

## The carry trade

If CIP kills the *covered* (hedged) profit, where's the money? The **carry trade** is the *un*hedged version: borrow in a low-rate currency (say JPY at ~0%), convert, and invest in a high-rate one (say MXN at ~10%), pocketing the rate gap — *without* locking a forward.

The catch: you're now exposed to spot. CIP says the forward already predicts the high-rate currency weakening enough to erase the gap. The carry trader is *betting that won't happen* — that spot stays put or moves their way. It often works for months, earning a steady drip, then unwinds violently when the funding currency spikes ("picking up nickels in front of a steamroller"). Carry is short volatility: calm pays you, chaos crushes you.

## Why you care (S&T)

- FX is a massive, 24-hour S&T business, tightly wired to rates — an FX desk *is* a rates view expressed in currencies.
- Kenny's FX reads ("dollar bid on the hawkish hold," "carry unwinding as the yen rips") are exactly this material — base/quote direction, rate differentials driving spot, carry positioning. Once base/quote and CIP click, those reads stop being jargon.
- CIP and the carry trade are common interview ground because they test whether you understand no-arbitrage (same logic as put-call parity in the Derivatives lesson) versus just memorizing definitions.

## You now know

- A pair is **base/quote**: EUR/USD = 1.10 means one euro costs 1.10 dollars; pair up = base strengthens.
- **Spot** = trade now; **forward** = a rate locked today for a future exchange — set by rates, not a forecast.
- **Covered interest parity**: `Forward = Spot × (1 + r_quote)/(1 + r_base)` — the forward exactly offsets the interest-rate gap, killing riskless arbitrage. Higher-rate currency trades at a forward discount.
- The **carry trade** earns the rate gap *unhedged*, betting spot doesn't move against you — steady gains, occasional blowups (short volatility).
- Rates drive currencies because the rate differential is what the forward, and the whole no-arbitrage structure, is built on.
