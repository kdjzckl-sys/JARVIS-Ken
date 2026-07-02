# Equities & Valuation

**Track:** finance-fundamentals  
**Skill:** equities  
**Prereqs:** tvm, microstructure  
**Hardest sub-skill?** no

---

## The core idea

A share of stock is a claim on a fraction of a company's future profits and assets. That's it. You are not buying a ticker symbol. You are not buying price momentum. You are buying a proportional stake in whatever cash the company will generate from today until it ceases to exist — discounted back to today at a rate that reflects the risk of not receiving it.

Everything in equity valuation follows from that definition. The price of a stock should equal the present value of all future cash flows the company will deliver to shareholders. If you understand TVM, you already understand the machinery. The hard part of equities is estimating those future cash flows and choosing the right discount rate — which is where judgment, not math, dominates.

---

## What you're actually owning

### The capital structure stack

When a company raises money, it does so in layers. At the bottom: **debt** — bonds, loans, credit lines. Debtholders get paid first: interest comes out of revenue before shareholders see anything, and in bankruptcy, debtholders are first in line on assets.

Above debt: **preferred equity** — a hybrid. Preferred stockholders get a fixed dividend before common holders receive anything. They have a priority claim. Most startups issue preferred stock to VC investors.

At the top: **common equity** — what's traded on exchanges and what "stock" usually means. Common stockholders own the residual: whatever is left after debt and preferred are paid. They get the upside (profits can compound indefinitely) and absorb the downside (bankruptcy = common equity goes to zero). This residual claim is what makes equities volatile.

### Enterprise value vs equity value

**Enterprise value (EV)** = market cap + net debt (total debt minus cash). This is the total value of the business to all capital providers.

**Equity value (market cap)** = EV minus net debt. This is just the shareholders' portion.

Why does this matter? Valuation multiples. Some multiples use enterprise value in the numerator (EV/EBITDA, EV/Revenue) because EBITDA and revenue accrue to the whole firm — debt and equity alike. Other multiples use equity value (P/E) because earnings belong to shareholders after interest. Mixing these up is one of the most common errors in basic valuation.

---

## Valuation: three methods, one idea

Every method answers the same question — "what is this stream of future cash flows worth today?" — using different approaches to estimate those cash flows.

### Method 1: DCF (discounted cash flow)

**Build on TVM directly.** A company's intrinsic value is the PV of its future free cash flows (FCF) to the firm, discounted at the weighted average cost of capital (WACC).

$$\text{Intrinsic Value (EV)} = \sum_{t=1}^{N} \frac{FCF_t}{(1+WACC)^t} + \frac{TV}{(1+WACC)^N}$$

Where:
- **FCF** = operating cash flow after capex (the cash the business actually generates)
- **WACC** = the blended cost of capital (cost of debt × debt weight + cost of equity × equity weight)
- **TV (terminal value)** = captures all cash flows beyond your explicit forecast horizon, usually modeled as a growing perpetuity: $TV = FCF_{N+1} / (WACC - g)$ where $g$ is the long-run growth rate

To get equity value: subtract net debt from the EV you calculated.

**The WACC unpacked.** The cost of equity is usually estimated with CAPM:

$$r_e = r_f + \beta \times (r_m - r_f)$$

Where $r_f$ is the risk-free rate (typically the 10Y Treasury yield), $\beta$ is how sensitive the stock is to market moves, and $(r_m - r_f)$ is the equity risk premium — the extra return equities deliver over Treasuries, historically ~5–6% in the US.

**DCF sensitivity:** Small changes in WACC or $g$ cause large swings in the terminal value, which often represents 60–80% of the total EV. This is why DCF outputs are ranges, not point estimates, and why two analysts with slightly different assumptions will value the same company 30% apart.

### Method 2: Trading comps (comparable company analysis)

Instead of modeling cash flows, you look at how similar public companies are priced and apply those multiples to your company's metrics.

**Common multiples:**

| Multiple | Formula | Used for |
|---|---|---|
| **P/E** | Price / EPS | Mature, profitable companies |
| **EV/EBITDA** | Enterprise Value / EBITDA | Capital-structure-neutral; good for cross-company comparison |
| **EV/Revenue** | Enterprise Value / Revenue | High-growth, pre-profit companies |
| **P/B** | Price / Book Value per share | Banks and financial companies |

**How it works:** Select 5–10 public companies that are genuinely comparable (same industry, similar size, similar growth profile). Pull their multiples. Take the median (or sometimes a trimmed range). Apply that multiple to your target company's metric.

Example: if SaaS comps trade at a median EV/Revenue of 8×, and your company has $20M in revenue, the implied EV is ~$160M.

**The weakness:** multiples embed the market's current sentiment about risk and growth. If the market is optimistic (2021), multiples expand. If pessimistic (2022), they compress. Comps tell you relative value, not absolute value — you're anchoring to what other things are priced at, not what they're fundamentally worth.

### Method 3: Precedent transactions

Same as comps, but using prices paid in M&A deals rather than current trading prices. Deal multiples tend to be higher than trading multiples because of **acquisition premium** — the buyer pays extra for control. Useful when you're valuing a company that might be acquired.

---

## Worked example: A simple DCF

**Setup:** A small software company generates $5M of free cash flow this year. You expect FCF to grow at 15% per year for five years, then slow to 3% (mature growth). WACC = 10%. Net debt = $10M.

**Five-year FCF projection:**

| Year | FCF ($M) | PV factor at 10% | PV ($M) |
|---|---|---|---|
| 1 | 5.75 | 0.909 | 5.23 |
| 2 | 6.61 | 0.826 | 5.46 |
| 3 | 7.60 | 0.751 | 5.71 |
| 4 | 8.75 | 0.683 | 5.98 |
| 5 | 10.06 | 0.621 | 6.25 |

Sum of 5-year PVs = **$28.6M**

**Terminal value** (at end of year 5):

$$TV = \frac{10.06 \times 1.03}{0.10 - 0.03} = \frac{10.36}{0.07} = \$148M$$

PV of TV = $148M / (1.10)^5 = $148M / 1.61 = **$91.9M**

**Total EV** = $28.6M + $91.9M = **$120.5M**

**Equity value** = $120.5M − $10M net debt = **$110.5M**

Note: the terminal value ($91.9M) is 76% of the total EV. This is typical and is why the long-run growth assumption ($g = 3\%$) is the most sensitive input in the model.

---

## Key metrics you'll see on every earnings call

| Metric | What it measures | What to watch |
|---|---|---|
| **EPS (earnings per share)** | Net income ÷ diluted shares | Direction + beats vs consensus |
| **Revenue growth** | YoY top-line change | Organic vs acquired; pricing vs volume |
| **EBITDA margin** | EBITDA / Revenue | Operational efficiency |
| **FCF conversion** | FCF / net income | Quality of earnings (cash vs accounting) |
| **ROIC** | After-tax NOPAT / invested capital | How efficiently the business deploys capital |
| **P/E ratio** | Price / EPS | How much the market pays per dollar of earnings |
| **Net debt / EBITDA** | Leverage ratio | Risk: > 3–4× is elevated in most industries |

**ROIC vs WACC is the fundamental question.** A company creates value if and only if ROIC > WACC. If a company earns 15% on invested capital and its cost of capital is 10%, it creates $0.05 of value for every dollar deployed — and the market should price that in as a premium above book value. If ROIC < WACC, the company destroys value no matter how fast it grows.

---

## How market price moves

Equity prices reflect expectations about future earnings, not current earnings. When a company beats earnings estimates, the stock may still fall — if the beat was smaller than expected or guidance disappointed. The price moves on the **delta between reality and consensus expectation**, not on the level of earnings itself.

Three things drive stock prices over time:
1. **Earnings growth** — the underlying cash generation growing
2. **Multiple expansion/contraction** — the market pays more or less per dollar of earnings (driven by rates, sentiment, risk appetite)
3. **Capital allocation** — buybacks, dividends, acquisitions that are accretive or dilutive to per-share value

This is connected directly to **microstructure**: the mechanism by which expectations are reflected in price is through market makers adjusting quotes and active investors submitting orders when they believe price is wrong. Price discovery is the microstructure process; valuation tells you what the discovered price should converge toward.

---

## Common misconceptions

**"Cheap stocks are at low prices."** Price per share is meaningless without context. A $5 stock can be expensive and a $500 stock can be cheap. What matters is the multiple (what you're paying per dollar of earnings, book, or cash flow) and whether the business can grow into that valuation.

**"A high P/E means overvalued."** A high P/E could mean the market expects high growth, which would be justified. Amazon traded at 100× earnings for years and delivered — the multiple was pricing in a secular growth story. Whether a multiple is justified depends on whether the growth assumption embedded in it is realistic.

**"DCF is objective."** DCF is a disciplined framework, not a calculator of objective truth. The outputs are only as good as the growth and discount rate assumptions going in. Garbage in, garbage out. A good analyst uses DCF to understand the implied assumptions at the current market price, not to produce a "correct" valuation.

**"The company's profit is my return."** Your return as a shareholder depends on what price you paid relative to what earnings eventually prove to be — and how much of those earnings get returned to you versus reinvested. A company can be highly profitable and a terrible investment if you overpaid for it.

---

## Why this matters to you

**S&T career:** Every equity desk lives in these numbers. When you rotate from MD to managing a book, you'll assess whether a long position in AAPL at 28× forward earnings is justified given rate expectations and the growth profile. You'll hear "P/E compression" and "multiple expansion" in every strategy meeting — this is why.

**Kenny's market briefs:** Earnings season, Fed moves, and macro data all feed into equity prices through this lens. A rate hike compresses multiples (higher WACC → lower PV). A better-than-expected earnings print closes the gap between price and intrinsic value. Kenny's read will make more sense once you can visualize the DCF machinery underneath.

**Auctus:** When a client asks whether to build vs buy a software solution, you're comparing the NPV of internal build (FCF impact over time) against the acquisition cost. Same machinery, applied to operational decisions.

**Alt. Ego fundraising:** VCs value your company using a comps + growth framework. They'll look at what public SaaS companies with similar metrics trade at, apply a private discount, and back into what your company is worth. Your cap table structure (common vs preferred, option pool) directly determines what equity value shareholders at each layer receive. Understanding this before you sign a term sheet is non-negotiable.

---

## You now know

- A stock is a residual claim on future cash flows — common equity is last in line, which is why it's the highest-risk and highest-return layer
- Enterprise value captures the whole firm; equity value captures just the shareholders' piece — don't mix the denominators
- Three valuation methods: DCF (absolute, cash-flow based), trading comps (relative to peers), precedent transactions (relative to M&A deals)
- DCF mechanics: FCF forecasts discounted at WACC, plus a growing-perpetuity terminal value that typically dominates the answer
- ROIC vs WACC is the fundamental value-creation test — every company that earns above its cost of capital creates value
- Stock prices move on expectation gaps, not earnings levels — this is why beats can still cause sell-offs
- P/E, EV/EBITDA, ROIC are the most common metrics you'll encounter; know what belongs in numerator vs denominator and why

The skills that build directly on this: **derivatives** (options are priced using equity as the underlying; equity vol is an input) and **risk & portfolio theory** (how equities behave in a portfolio, beta, the equity risk premium).
