# Time value of money

A dollar today is worth more than a dollar next year. That's the whole foundation of finance — every bond price, every DCF, every loan payment is just this one idea applied carefully.

## The idea

Money has a time value because you can *do something* with a dollar you hold now — put it in a savings account, lend it, invest it — and have more than a dollar later. So getting a dollar later is a worse deal than getting it now. How much worse depends on the **interest rate** (sometimes called the discount rate).

Two moves, and they're inverses of each other:

- **Future value (compounding):** push money *forward* in time. $100 today at 5% becomes $105 in a year.
- **Present value (discounting):** pull money *backward* in time. $105 a year from now, at 5%, is worth $100 today.

## The two formulas

For a single cash flow, `r` = the rate per period, `n` = number of periods:

- Future value: `FV = PV × (1 + r)^n`
- Present value: `PV = FV / (1 + r)^n`

That `(1 + r)^n` is the only moving part. "Compounding" just means you earn interest on your interest — the exponent is what makes money grow faster than a straight line.

## A worked example

You'll get **$1,000 in 3 years**. Rates are **6%**. What's that worth to you *today*?

```
PV = 1000 / (1.06)^3
   = 1000 / 1.191
   = $839.62
```

So you should be indifferent between $839.62 today and $1,000 in three years. If someone offered you that future $1,000 for $800 today, you'd take it — you're paying less than it's worth.

## Why you care (S&T)

This is the engine under everything you're aiming at:

- A **bond** is just a set of future cash flows (coupons + the face value). Its price *is* the present value of those cash flows. That's why bond prices fall when rates rise — a bigger `r` shrinks every discounted cash flow. You'll meet this directly in the Fixed Income lesson.
- A **DCF valuation** of a company is the same move: forecast future free cash flows, discount each one back, add them up.
- When a trader says something is "rich" or "cheap," they often mean its price is off from the present value the cash flows imply.

## You now know

- Why a future dollar is worth less than a present one — opportunity cost, expressed as a rate.
- Compounding (`× (1+r)^n`) pushes money forward; discounting (`÷ (1+r)^n`) pulls it back.
- How to find what a future amount is worth today.
- That a bond's price and a DCF are both just present-value calculations — same idea, more cash flows.

Next, drilling these turns "I followed that" into "I can do it cold." But you've been *taught* it first — that's the point.
