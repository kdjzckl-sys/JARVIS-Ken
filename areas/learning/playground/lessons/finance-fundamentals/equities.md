# Equities & valuation

A share is a slice of ownership in a company. Own one share of a company that issued a million, and you own a millionth of it — its profits, its assets, its future. Valuation is the work of figuring out what that slice is *worth*, versus what the market is charging for it. This lesson builds straight on Time Value of Money — a DCF is just that lesson with more cash flows.

## What a share actually is

When you buy a stock you're buying **equity** — the residual claim. The company's assets are funded by two groups: lenders (debt) and owners (equity). Lenders get paid first, on a fixed schedule. Whatever's left over belongs to equity. That's why equity is riskier than debt and why it earns more on average — you're last in line, so you demand a bigger return.

Two numbers people confuse constantly:

- **Equity value** (market cap) = share price × shares outstanding. What the *owners'* stake is worth.
- **Enterprise value (EV)** = what the whole *business* is worth, regardless of who funded it.

## EV vs equity value

The bridge between them is the capital structure:

```
EV = Equity value + Net debt
   where Net debt = total debt − cash
```

Intuition: if you bought the entire company, you'd pay equity holders for their stake (equity value), then inherit the company's debt (you owe it), but you'd also pocket the cash sitting on the balance sheet (it offsets the debt). So EV strips out financing and tells you the price of the *operating business itself*. This matters because some valuation metrics belong to equity (P/E) and some to the whole enterprise (EV/EBITDA) — mixing them up is a classic interview tell.

## The DCF — valuation from first principles

A company is worth the cash it will generate for its owners over its life, discounted back to today. That's the **discounted cash flow** model, and it's TVM applied to a business:

1. **Forecast free cash flow (FCF)** for ~5 years. FCF is the cash the business throws off after paying to keep itself running and growing (roughly: operating profit after tax, plus depreciation, minus capex and changes in working capital).
2. **Discount each year** back to today at a rate `r` — the **WACC**, the blended cost of the company's debt and equity. WACC is the `r` from TVM, set by how risky the cash flows are.
3. **Terminal value** — you can't forecast forever, so you bundle every year past the forecast into one number. The common move (Gordon growth): `TV = FCF_final × (1 + g) / (r − g)`, where `g` is a modest perpetual growth rate (think ~2–3%, near long-run GDP — never above it, or the company eventually eats the economy).
4. **Sum it all**, discount the terminal value back too, and you have enterprise value. Subtract net debt to get equity value, divide by shares for a per-share fair price.

## A worked example

A company throws off **$100 of FCF next year**, growing **5%/year for 5 years**. WACC is **10%**, perpetual growth after that is **2.5%**. Quick version (FCF rounded):

```
Year   FCF     Discount @10%        PV
1      100     /1.10^1   = 0.909    90.9
2      105     /1.10^2   = 0.826    86.8
3      110     /1.10^3   = 0.751    82.8
4      116     /1.10^4   = 0.683    79.2
5      122     /1.10^5   = 0.621    75.7
                                   ------
PV of explicit FCFs              ≈ 415.4

Terminal value (end of Yr 5):
  TV = 122 × (1.025) / (0.10 − 0.025)
     = 125 / 0.075  = 1,667
  PV of TV = 1,667 × 0.621 = 1,035

Enterprise value ≈ 415 + 1,035 = $1,450
```

Notice the terminal value is **~70% of the answer** — that's normal, and it's also the DCF's weakness: the number hangs on assumptions about `g` and `r` you can't verify. Move WACC from 10% to 9% and the value jumps materially. A DCF is a precise machine fed by imprecise guesses, so traders treat it as a sanity check, not gospel.

## Comps / multiples — the market's shortcut

Instead of forecasting cash flows, ask: what is the market paying for *similar* companies right now? You scale price by some fundamental:

- **EV/EBITDA** — enterprise value per dollar of operating earnings (EBITDA ≈ pre-financing, pre-tax cash earnings). EV on top because EBITDA is available to *all* capital providers. Best for comparing across different debt loads.
- **P/E** — price per dollar of *net* earnings. Equity-to-equity (price is equity, earnings are after interest and tax), so it's apples-to-apples there.

A stock trading at **8× EV/EBITDA** when its peers trade at **12×** looks **cheap** — *if* the businesses are truly comparable. The whole game is in that "if": the discount might be deserved (worse growth, more risk, weaker margins) rather than a free lunch.

## What makes a stock "rich" or "cheap"

A stock is **rich** (expensive) when its price implies cash-flow or growth assumptions more optimistic than you believe — high multiple, or a DCF that only works with aggressive inputs. It's **cheap** when the opposite holds. Neither word means "will go up/down soon" — it means price is dislocated from intrinsic value, and you're betting that gap eventually closes. (Connects to Market microstructure: "rich/cheap" is the *valuation* read; the bid-ask and order book are *how* you actually trade on it.)

## Why you care (S&T)

- Equity desks live in this vocabulary. "Trading at 15 times, rich to the group," "the DCF needs 4% terminal growth to justify the print" — this is the daily language.
- Valuation is the bar in S&T and IB interviews. You will be asked to walk a DCF and explain EV vs equity value cold. Get the EV bridge wrong and you've flagged yourself.
- Kenny's equity reads assume you know what a multiple is and why a re-rating (multiple expanding/contracting) moves a stock independent of earnings.

## You now know

- A share is the residual ownership claim — last in line, which is *why* equity earns more than debt.
- **Equity value** = market cap; **EV** = equity value + net debt = the price of the operating business itself.
- A **DCF** is TVM on a business: forecast FCF, discount at WACC, add a terminal value (usually most of the answer), sum to EV.
- **Multiples** (EV/EBITDA, P/E) price a company against its peers — fast, but only as good as the comparability of the set.
- "Rich" and "cheap" mean price is dislocated from intrinsic value — a bet that the gap closes, not a timing call.
