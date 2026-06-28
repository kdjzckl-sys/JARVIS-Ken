# Risk & portfolio theory

Investing isn't about maximizing return — it's about maximizing return *per unit of risk you take*. A 20% return that could just as easily have been −40% is worse than a steady 8%. Portfolio theory is the math of that tradeoff, and risk management is the discipline that keeps a trading desk alive. This builds on the equities and derivatives lessons — now we ask how positions behave *together*.

## Expected return vs variance — the two axes

Every position has two summary numbers:

- **Expected return** — the average outcome you anticipate, the reward.
- **Variance** (or its square root, **standard deviation** / **volatility**) — how spread out the outcomes are around that average, the risk.

The entire field reduces to one move: get the most expected return for a given level of volatility, or the least volatility for a given expected return. Volatility is the currency you pay for return.

## Diversification — the only free lunch

Here's the non-obvious result. Combine two risky assets and the portfolio's *return* is just the weighted average of theirs — but the portfolio's *risk is less than the weighted average of their risks*, as long as they don't move in perfect lockstep. You shed risk without giving up return. Harry Markowitz called this the only free lunch in finance.

The mechanism is **correlation** — a number from −1 to +1 measuring how two assets move together:

- **+1** — they move identically. No diversification benefit; combining them just averages.
- **0** — unrelated. One's bad day is often offset by the other's normal day. Meaningful risk reduction.
- **−1** — perfect opposites. One zigs exactly as the other zags; in principle you can construct a risk-free combination.

The lower the correlation, the more risk cancels out. This is *why* you hold a portfolio instead of one name — and why correlations spiking toward +1 in a crisis (everything falls together) is so dangerous: the diversification you were counting on evaporates exactly when you need it.

## Beta and CAPM — splitting risk in two

Some of an asset's risk diversifies away (its company-specific noise); some doesn't (it moves with the whole market). The part you *can't* diversify is what you get paid for.

**Beta** measures that undiversifiable, market-linked risk: how much a stock moves relative to the overall market.

- Beta **1.0** — moves with the market.
- Beta **1.5** — amplifies it; market up 1%, stock up ~1.5% (and down harder too).
- Beta **0.5** — dampened; half the market's swing.

**CAPM** (the Capital Asset Pricing Model) then says expected return is just compensation for that beta:

```
Expected return = risk-free rate + β × (market return − risk-free rate)
```

In plain terms: start with what cash earns (the risk-free rate), then add a premium for how much market risk you're carrying (`β` × the market's excess return). Take more undiversifiable risk, demand more return. (This is the same logic that sets the cost of equity inside the WACC you used to discount a DCF in Equities.)

## Value at Risk — the loss you don't exceed

Desks need one number for "how bad could a normal bad day be." **Value at Risk (VaR)** answers it: *the loss you won't exceed X% of the time over a given horizon.* A 1-day 95% VaR of $1M means: on 95% of days you lose less than $1M; on the worst 5% of days, you lose more.

The crucial caveat: VaR tells you the *threshold*, not how ugly it gets *beyond* it. On that worst 5% of days the loss could be $1.1M or $10M — VaR is silent. That blind spot is exactly what blew up in 2008. So desks pair VaR with **stress tests** and watch the **tail**.

## A worked example — a quick VaR

A portfolio worth **$10M** has a daily volatility (standard deviation) of **2%**. Assuming returns are roughly normal, the 95% threshold sits about **1.65 standard deviations** below the mean:

```
1-day 95% VaR = portfolio × volatility × 1.65
              = 10,000,000 × 0.02 × 1.65
              = $330,000
```

So on ~19 of every 20 days you lose less than **$330K**; on the 1 bad day in 20, you lose more — possibly a lot more. Cut the volatility (via diversification or hedging) and the VaR shrinks proportionally. That's the lever risk management pulls.

## Why you care (S&T)

- Every trading desk runs on risk limits — VaR, position limits, stress scenarios. Blow your limit and you're flat by lunch. This isn't academic; it's the leash you trade on.
- "What's your beta to the tape," "the book's VaR," "correlation broke down" — this is daily desk language, and Kenny's risk reads assume it.
- Interviewers test whether you grasp that diversification reduces risk without reducing return, why you're only paid for non-diversifiable (beta) risk, and what VaR does and doesn't tell you. The VaR blind spot is a favorite "do you actually get it" question.

## You now know

- Every position is **expected return vs variance** (volatility) — maximize return per unit of risk, not return alone.
- **Diversification** is the free lunch: portfolio risk falls below the weighted-average risk whenever assets aren't perfectly correlated. **Correlation** (−1 to +1) governs how much cancels.
- **Beta** is undiversifiable market risk; **CAPM** prices expected return as risk-free + β × market premium — you're paid only for the risk you can't diversify away.
- **VaR** is the loss you won't exceed X% of the time — and it's silent about how bad the rare worse days get, which is why it's paired with stress tests.
