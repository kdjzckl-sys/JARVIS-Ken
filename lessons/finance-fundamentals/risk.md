# Risk & Portfolio Theory

**Track:** finance-fundamentals  
**Skill:** risk  
**Prereqs:** equities, derivatives  
**Hardest:** no

---

## What risk actually means in finance

In everyday language, "risk" means something bad might happen. In finance it means something more precise: **risk is the dispersion of possible outcomes around an expected value**. It cuts both ways — upside and downside. The statistical measure is **variance** (or its square root, **standard deviation**), usually denoted σ (sigma).

When you hold a stock, you don't know exactly what it'll be worth in 6 months. The range of those possible returns is the risk. A stock that can go up 30% or down 30% is riskier than a bond that pays 5% either way.

The central insight of portfolio theory is that **you don't have to accept all the risk embedded in individual securities**. Some of it cancels out when you combine assets. Some doesn't. The goal is to separate the two and only take the risk the market pays you to hold.

---

## Diversification and correlation

Imagine two stocks: Stock A goes up when it rains, Stock B goes up when it's sunny. Individually each is volatile. Combined, one always wins — you've built a weather-proof portfolio.

That's diversification. It works because the two stocks are **negatively correlated** — when one zigs, the other zags.

Correlation is measured by **ρ (rho)**, ranging from −1 (perfect inverse) to +1 (perfect lockstep). When ρ < 1, combining assets reduces portfolio variance:

```
σ²_portfolio = w₁²σ₁² + w₂²σ₂² + 2·w₁·w₂·σ₁·σ₂·ρ₁₂
```

Where w₁, w₂ are the portfolio weights (fraction of capital in each asset).

**The key term is 2·w₁·w₂·σ₁·σ₂·ρ₁₂.** When ρ = −1, this subtracts from total risk. When ρ = 0 (uncorrelated), it vanishes entirely. When ρ = +1, there's no diversification benefit — you're just averaging.

**Example:** Two stocks, each with σ = 20%, equal weights, ρ = 0:

```
σ²_p = (0.5)²(0.04) + (0.5)²(0.04) + 0 = 0.01 + 0.01 = 0.02
σ_p = √0.02 ≈ 14.1%
```

Two uncorrelated assets with 20% individual risk combine to a portfolio with only 14.1% risk. That's free — you didn't give up expected return, you just shed risk by diversifying.

Extend this to many assets. As you add more uncorrelated securities, the portfolio variance shrinks. But it never reaches zero. There's a floor — the risk that everything shares because it all lives in the same economy.

---

## Systematic vs idiosyncratic risk

This is the most important split in all of risk management.

**Idiosyncratic risk** (also: specific risk, unsystematic risk) — risk that is unique to one company. Tesla's CEO tweets something weird. Apple's supply chain gets disrupted. A biotech's drug trial fails. These events affect one stock but not others. **Idiosyncratic risk is diversifiable.** Hold 20+ uncorrelated stocks and it largely disappears.

**Systematic risk** (also: market risk, undiversifiable risk) — risk that affects all assets simultaneously. A recession hits. The Fed hikes rates aggressively. A financial crisis breaks. These move the entire market. You cannot diversify away systematic risk by adding more stocks — they all get hit at once.

The implication: **the market doesn't reward you for holding idiosyncratic risk, because you can eliminate it for free by diversifying.** The only risk the market pays a premium for is systematic risk — the stuff you can't get rid of.

---

## Modern Portfolio Theory (Markowitz, 1952)

Harry Markowitz formalized diversification mathematically. His insight: given a set of assets, some portfolio combinations are simply dominated — another combination exists with the same return but less risk (or the same risk but more return). You should never hold a dominated portfolio.

The set of undominated portfolios is the **efficient frontier** — for every level of risk (σ), this is the highest expected return achievable. It looks like the left edge of a parabola when you plot expected return (y-axis) vs standard deviation (x-axis).

Every portfolio on the efficient frontier is mean-variance optimal. Portfolios below and to the right are sub-optimal (more risk for the same return, or same risk for less return).

Where you sit on the efficient frontier depends on your risk tolerance. A pension fund hugs the low-risk end. A growth investor accepts higher σ for higher expected return.

**The math behind it:**

For N assets, you need:
- N expected returns (μᵢ)
- N variances (σᵢ²)
- N(N−1)/2 pairwise covariances

These go into a **covariance matrix** Σ. Markowitz's optimization: minimize portfolio variance w'Σw subject to target return w'μ = μ_target, and weights summing to 1. This is quadratic programming — doable, but for large N the covariance matrix estimation becomes the main problem (estimation error swamps the optimization).

---

## The Capital Asset Pricing Model (CAPM)

CAPM is the biggest idea in all of portfolio theory. It asks: if everyone holds the efficient frontier, what determines individual asset prices?

**The answer:** in equilibrium, every investor holds the same portfolio — the **market portfolio** (every asset weighted by its market cap). That's because if everyone's optimizing, they'll all arrive at the same optimal combination. The efficient frontier in the presence of a risk-free asset produces a unique tangency portfolio: the market portfolio.

The return on any asset is then:

```
E[Rᵢ] = Rƒ + βᵢ × (E[Rₘ] − Rƒ)
```

Where:
- `Rƒ` = risk-free rate (e.g., 3-month T-bill)
- `E[Rₘ]` = expected return on the market portfolio (historically ~10%/yr for S&P 500)
- `E[Rₘ] − Rƒ` = **equity risk premium (ERP)** — the extra return investors demand for holding the market over cash (historically ~5–7%)
- `βᵢ` = **beta** — the sensitivity of asset i to the market

**Beta:**

```
βᵢ = Cov(Rᵢ, Rₘ) / Var(Rₘ)
```

Beta measures how much of the market's moves an asset amplifies or dampens:
- β = 1: moves in lockstep with the market
- β > 1: amplifies market moves (higher return, higher risk — e.g., small-cap growth stocks, tech)
- β < 1: dampens market moves (lower risk — e.g., utilities, consumer staples)
- β = 0: uncorrelated with the market (e.g., T-bills)
- β < 0: moves opposite the market (rare; gold partially qualifies in some periods)

**CAPM says:** the only risk that commands a return premium is systematic risk, captured by beta. Idiosyncratic risk earns nothing because the market knows you can diversify it away.

**Alpha (α):**

The excess return above what CAPM predicts:

```
α = Actual return − [Rƒ + β(Rₘ − Rƒ)]
```

Alpha > 0 means you beat the CAPM prediction — you generated return that can't be explained by market exposure alone. This is what active managers chase. Academic evidence suggests persistent positive alpha is rare.

**Security Market Line (SML):**

Plot expected return vs beta for all assets. CAPM says every fairly-priced asset should lie on the SML. Assets above the line are underpriced (buy signal), below are overpriced (sell signal). This is the theoretical grounding for equity valuation.

---

## Risk measures you'll use at a desk

### Sharpe Ratio

```
Sharpe = (Portfolio return − Risk-free rate) / Portfolio standard deviation
```

Return per unit of risk. Higher is better. A Sharpe of 1.0 is good; 2.0 is excellent; 3.0+ is suspicious. Used to compare strategies or funds on an apples-to-apples basis.

### Value at Risk (VaR)

VaR answers: "What's the maximum I can lose over X days, with Y% confidence?"

**Example:** A 1-day 95% VaR of $1M means: on 95% of days, the loss will be less than $1M. On 5% of days, you can expect to lose more.

VaR is the industry standard for risk reporting. Every major bank calculates daily VaR for every desk. It's reported to regulators under Basel III.

**The fatal flaw:** VaR tells you *where* the bad tail begins but says nothing about *how bad* it gets. A 95% VaR of $1M is compatible with losing $1.01M or $100M in that 5% — you can't distinguish.

### Expected Shortfall (CVaR / ES)

Fixes VaR's tail problem:

```
CVaR (95%) = average loss conditional on being in the worst 5% of outcomes
```

CVaR fully captures tail severity. Basel IV now requires ES instead of VaR for regulatory capital. You'll see both at a risk desk.

### Information Ratio (IR)

```
IR = α / Tracking error
```

Where tracking error = standard deviation of (portfolio return − benchmark return). IR measures active return per unit of active risk. High IR = consistent alpha generation. This is how PM performance is evaluated.

---

## Factor models beyond CAPM

CAPM says one factor explains returns: the market. But research found systematic patterns that CAPM doesn't capture.

**Fama-French Three-Factor Model (1993):**

```
E[Rᵢ] = Rƒ + β_mkt × (Rₘ − Rƒ) + β_smb × SMB + β_hml × HML
```

Where:
- **SMB** (Small Minus Big): small-cap stocks historically outperform large-caps, even after controlling for market beta
- **HML** (High Minus Low): value stocks (high book-to-price) historically outperform growth stocks

Adding two more factors explains equity returns far better than CAPM alone. This seeded the entire **factor investing** industry (also called smart beta).

Today there are hundreds of claimed factors. The credible ones that survive out-of-sample testing:
- Market (β)
- Size (SMB)
- Value (HML)
- Momentum (stocks that went up keep going up, short-term)
- Profitability (quality)
- Low volatility (the low-vol anomaly — low-risk stocks outperform risk-adjusted predictions)

Factor exposure is now how institutional portfolios are constructed and attributed. When a hedge fund claims alpha, the first question is always: "Are you just exposed to known factors you're not disclosing?"

---

## Using derivatives to manage portfolio risk

This is where the derivatives lesson connects directly.

**Protective put:** Buy a put option on a stock (or index) you own. Caps your downside at the strike price. You've bought insurance — paid a premium to floor your loss.

**Collar:** Sell an OTM call (giving up upside above the call strike) and use the premium to buy an OTM put (protecting downside below the put strike). Cost-effective tail protection — you give up some upside to fund the downside hedge.

**Portfolio insurance:** At scale, desks use put options on index futures (SPX/SPY puts) to hedge systematic risk across large books. When you hear "the desk is long gamma," that often means they own puts as hedges.

**Variance swaps:** A contract that pays the difference between realized variance and a fixed strike. Lets you take a pure view on volatility without directional exposure — the cleanest instrument for vol trading.

---

## Why Kenneth should care

**For S&T:** Risk is the job. Equity desks are continuously managing delta, gamma, and VaR. Fixed income desks report DV01 (dollar value of a basis point) next to VaR. Whenever you're explaining a position to a PM or risk manager, you're speaking CAPM + VaR + Greek. You'll use beta, Sharpe, VaR in every conversation.

**For recruiting:** CAPM, efficient frontier, beta, VaR — these are core to every S&T interview. "Walk me through how you'd hedge a $10M equity portfolio" is a real question. Now you can answer it (buy SPX puts or sell SPX futures to reduce beta).

**For understanding markets:** When you see "the market sold off on risk-off sentiment," that's systematic risk spiking — correlations go to 1 in a crisis, diversification fails exactly when you need it most. This is the core tension of all portfolio management.

---

## You now know

- Risk = dispersion of outcomes, measured by σ; it splits into idiosyncratic (diversifiable) and systematic (market, undiversifiable)
- Adding uncorrelated assets reduces portfolio σ without reducing expected return — diversification is free lunch
- Efficient frontier: for each σ, the max achievable return; dominated portfolios lie below and to the right
- CAPM: E[Rᵢ] = Rƒ + β(Rₘ − Rƒ); beta is the only risk the market pays you for; alpha is excess return above that prediction
- Beta < 1 = defensive; beta > 1 = aggressive; beta 0 = uncorrelated
- Sharpe ratio = excess return per unit of σ; VaR = max loss at a confidence level; CVaR = average loss in the tail
- Factor models (Fama-French) show market, size, and value explain returns better than CAPM alone
- Derivatives (puts, collars, variance swaps) are the practical tools for managing portfolio tail risk

---

## What to push next

- **Credit** — credit risk is the next risk class; it adds probability of default and recovery rate to the framework
- Deep-dive: CAPM empirical failures (the β anomaly, why low-beta stocks outperform)
- Deep-dive: walk a full VaR calculation numerically (historical simulation vs parametric)
- Deep-dive: delta-hedging a book at scale — how a real equities desk manages Greeks across hundreds of positions
