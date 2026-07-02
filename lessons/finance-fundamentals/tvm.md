# Time Value of Money + Compounding

**Track:** finance-fundamentals  
**Skill:** tvm  
**Prereqs:** none  
**Hardest sub-skill?** no

---

## The core idea

A dollar today is worth more than a dollar a year from now. Not because inflation erodes it (that's a separate effect), but because a dollar you hold today can be deployed — lent out, invested, or put to work — and return more than a dollar by next year. That opportunity cost is real whether you use it or not.

This is the **time value of money (TVM)**. It is the foundation of every valuation in finance. Bond prices, stock valuations, derivatives pricing, real estate cap rates, project NPV — every single one is an application of the same idea: translate cash flows occurring at different times onto the same timestamp so they're comparable.

---

## Two directions: future value and present value

### Future value (FV)

You have money now and want to know what it will be worth later.

$$FV = PV \times (1 + r)^n$$

Where:
- **PV** = present value (what you have today)
- **r** = interest rate per period (expressed as a decimal: 8% = 0.08)
- **n** = number of periods

The `(1 + r)^n` term is the **growth factor**. It compounds.

### Present value (PV)

You have a future cash flow and want to know what it's worth today. Flip the formula:

$$PV = \frac{FV}{(1 + r)^n}$$

This operation is called **discounting**. The `r` here is called the **discount rate**. Higher discount rate → future cash flows are worth less today → assets are worth less.

---

## Why it compounds

Compounding means your earnings earn earnings.

Year 1: you invest $1,000 at 10%. You earn $100. You now have $1,100.  
Year 2: you earn 10% of $1,100 = $110. You now have $1,210.  
Year 3: you earn 10% of $1,210 = $121. You now have $1,331.

You didn't earn 3 × $100 = $300. You earned $331 because each year's returns were reinvested and themselves generated returns. That extra $31 is compound interest.

At short horizons, the difference between simple and compound interest is small. At long horizons, it's enormous — this is the mathematical basis for "start early."

---

## Worked example

**Setup:** You're 19. You invest $10,000 today in an S&P 500 index fund. Assume an annualized 8% real return (roughly the US market's long-run inflation-adjusted average). What will it be worth at age 65?

**n** = 65 − 19 = 46 years  
**r** = 0.08  
**PV** = $10,000

$$FV = 10{,}000 \times (1.08)^{46}$$

$(1.08)^{46} \approx 31.9$

$$FV \approx \$319{,}000$$

That single $10,000 investment, untouched, compounds to $319k. If you waited 10 years to invest (age 29):

$(1.08)^{36} \approx 14.8 \rightarrow \$148{,}000$

Ten years of delay cut the outcome by more than half. That's the compound effect on long horizons.

**Reverse it — present value:**  
If someone offers you $319,000 in 46 years, and your discount rate is 8%, what is that cash flow worth today?

$$PV = \frac{319{,}000}{(1.08)^{46}} \approx \$10{,}000$$

You've just converted a future cash flow to its present value. That's the fundamental move of all discounted-cash-flow (DCF) analysis.

---

## Key terminology

| Term | What it means |
|---|---|
| **Present value (PV)** | The value of a cash flow in today's dollars |
| **Future value (FV)** | The value of a cash flow at a future date |
| **Discount rate (r)** | The rate used to convert future dollars to today's dollars; reflects opportunity cost and risk |
| **Compounding period** | How often interest is applied (annual, semi-annual, monthly, continuous) |
| **Annuity** | A series of equal cash flows at regular intervals; TVM applied multiple times |
| **Perpetuity** | An annuity that lasts forever: PV = C / r |
| **NPV (Net present value)** | Sum of all discounted cash flows minus initial investment; the standard investment decision rule |

---

## The discount rate is doing a lot of work

The discount rate embeds two things:
1. **Time preference** — you prefer cash sooner, all else equal
2. **Risk** — riskier cash flows require a higher return to compensate you for uncertainty

This is why risky companies are valued at higher discount rates than safe companies, and why high-growth stocks are especially sensitive to rate changes: most of their value is in cash flows far in the future, so a higher discount rate shrinks their present value dramatically.

---

## Why this matters to you

**S&T / finance career:** TVM is underneath everything. Bond pricing is discounting future coupon payments + par. Equity valuation (DCF) is discounting future free cash flows. Options pricing is a risk-adjusted expected value of future payoffs. Every desk you could work on runs this machinery.

**Kenny's market briefs:** When rates move (Fed hikes, Fed cuts), bond prices move inversely and equity multiples re-rate. That's TVM. When the 10Y Treasury yield rises, the discount rate rises, and future earnings are worth less → P/E multiples compress. You'll hear this constantly.

**Auctus:** When a client asks "is it worth automating this workflow?" you're doing NPV. Upfront implementation cost versus a stream of hours saved per year, discounted at their hurdle rate. TVM is the language of that conversation.

**Alt. Ego fundraising:** Investors value early-stage companies by projecting revenues 5–7 years out and discounting back. The discount rate they apply to you (50%+ for pre-seed) is high because the risk is high. Understanding TVM tells you why your $50M-in-year-7 projection isn't worth $50M to them today.

---

## Common misconceptions

**"Compounding is only for savings accounts."** No. Compounding is any situation where gains are reinvested and themselves generate gains. Applies to stock market returns, business reinvestment, even skill acquisition (skills unlock better opportunities, which compound).

**"A higher interest rate is always better."** As a saver/investor, yes. As a borrower or as someone valuing an asset, higher rates are costly — your future cash flows are worth less.

**"Present value and future value are different formulas."** They're the same formula, rearranged. There's one relationship; you solve for whichever variable you don't know.

---

## You now know

- Why a dollar today beats a dollar tomorrow (opportunity cost)
- The two core formulas: FV = PV × (1+r)^n and PV = FV / (1+r)^n
- What discounting is and what the discount rate captures
- How compounding accelerates over time and why early deployment matters
- Why rate changes move asset prices (bond prices, equity multiples)
- How to apply TVM to investment decisions, business cases, and fundraising framing

The skills that build directly on this one: **fixed-income** (coupon bonds are annuities; yield-to-maturity is the discount rate), **equities** (DCF is multi-period PV), and **derivatives** (risk-adjusted expected value of future payoffs).
