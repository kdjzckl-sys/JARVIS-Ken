# Fixed Income

**Track:** finance-fundamentals  
**Skill:** fixed-income  
**Prereqs:** tvm  
**Hardest sub-skill?** no

---

## The core idea

A **bond** is a loan in document form. You lend money to a government or corporation, they promise to pay you a fixed interest amount on a regular schedule and return your principal at a set date. Because the cash flows are pre-specified, fixed-income instruments can be valued precisely using TVM — a bond is literally a present-value calculation you already know how to do.

The reason the asset class is called "fixed income" is that the coupon payments are contractually fixed at issuance. What moves is the **price** — and price moves inversely to interest rates. Getting that relationship in your bones is the whole lesson.

---

## Anatomy of a bond

**Face value (par):** The principal amount the borrower promises to return at maturity. Almost always $1,000 for US corporate bonds, $100 for US Treasuries (but quoted per $100 of face).

**Coupon rate:** The annual interest rate applied to face value, paid out periodically. A 5% coupon on a $1,000 bond = $50/year. Coupon payments are an annuity; the final period also returns par.

**Maturity:** The date the borrower repays par. Ranges from overnight (T-bills) to 30+ years (30Y Treasury "long bond").

**Yield-to-maturity (YTM):** The single discount rate that, when applied to all future cash flows, gives you the current market price. It is the bond's internal rate of return if held to maturity. When people say "the 10Y yield is 4.5%," they mean the YTM on the 10-year Treasury.

---

## Pricing a bond: TVM applied

A bond's price is just the present value of all its future cash flows, discounted at the YTM.

$$P = \sum_{t=1}^{n} \frac{C}{(1 + y)^t} + \frac{F}{(1 + y)^n}$$

Where:
- **P** = price today
- **C** = coupon payment per period
- **y** = YTM per period (the discount rate)
- **n** = number of periods to maturity
- **F** = face value / par

The first term is an **annuity** (stream of coupon payments). The second term is the **present value of par**. You've already done both of these in TVM.

---

## Worked example

**Setup:** A 3-year bond, face value $1,000, coupon rate 5% (paid annually), currently priced to yield 6%.

Annual coupon: $50  
Cash flows: $50 at year 1, $50 at year 2, $1,050 at year 3 (coupon + par)

$$P = \frac{50}{1.06^1} + \frac{50}{1.06^2} + \frac{1{,}050}{1.06^3}$$

$$P = 47.17 + 44.50 + 882.00 = \$973.67$$

The bond trades at **$973.67**, below the $1,000 par. Why? Because the coupon rate (5%) is below the yield the market demands (6%). To make up the shortfall, the market drives the price down until the total return (coupons + price appreciation back to par at maturity) equals 6%.

**Flip it:** If the market demanded only 4%, what would the price be?

$$P = \frac{50}{1.04} + \frac{50}{1.04^2} + \frac{1{,}050}{1.04^3} = 48.08 + 46.23 + 933.51 = \$1{,}027.75$$

Now the bond trades above par ($1,027.75). Coupon rate (5%) > yield (4%) → premium bond.

---

## The inverse relationship (hardest thing to internalize)

**Price and yield move in opposite directions. Always.**

- Yield goes up → discount rate rises → future cash flows are worth less → price falls  
- Yield goes down → discount rate falls → future cash flows are worth more → price rises

This is not a coincidence or a market quirk. It is mathematically forced by the PV formula. The coupon is fixed. When the market demands a higher return, the only thing that can adjust is the entry price.

**Practical consequence:** When the Fed raises rates, existing bond prices fall. When the Fed cuts rates, existing bond prices rise. Treasury bond holders had enormous losses in 2022 when the Fed hiked from 0% to 5.25%.

---

## Duration: how much does price move?

**Duration** measures price sensitivity to yield changes. The standard version used in practice is **modified duration**:

$$\% \Delta P \approx -D_{mod} \times \Delta y$$

Where:
- **D_mod** = modified duration (in years)
- **Δy** = change in yield

If a bond has a modified duration of 7 and yields rise by 1% (100 basis points):

$$\% \Delta P \approx -7 \times 0.01 = -7\%$$

The bond loses ~7% of its price. Duration is roughly the weighted average time until you get your money back. Longer maturity → higher duration → more price sensitivity. Zero-coupon bonds have the highest duration for their maturity (all cash flows at the end). Short-maturity bonds have low duration.

**Key intuition:** Long-duration bonds are interest rate bets. When you buy a 30-year Treasury, you're making a large implicit bet that rates won't rise. S&T traders manage duration actively.

---

## Par, premium, and discount — a clean summary

| Condition | Price | Name |
|---|---|---|
| Coupon rate = YTM | P = Par ($1,000) | Par bond |
| Coupon rate < YTM | P < Par | Discount bond |
| Coupon rate > YTM | P > Par | Premium bond |

At maturity, all bonds converge to par regardless of where they traded. This "pull to par" is one source of return for discount bond buyers.

---

## The yield curve

The **yield curve** plots YTM against maturity for a set of bonds (usually US Treasuries). The normal shape is upward sloping — you demand a higher yield to lock up your money for longer because of uncertainty.

**Normal curve:** Short-term yields < long-term yields. Economy growing, rates expected to stay elevated or rise.

**Inverted curve:** Short-term yields > long-term yields. Historically one of the most reliable recession predictors (the 2Y-10Y spread went negative before every US recession since 1980).

**Flat curve:** Short and long yields roughly equal. Transition state; often uncertain policy environment.

When traders say "the curve is steepening" or "the curve is flattening," they're describing how the spread between short- and long-term yields is changing — and they're making bets on that spread, not just on the level of rates.

---

## Credit quality

Not all issuers are equal. A US Treasury is considered risk-free (backed by the world's reserve currency issuer). A corporation might default. The **credit spread** is the extra yield a corporate bond offers above a same-maturity Treasury — compensation for default risk.

**Investment grade:** Rated BBB−/Baa3 or above (S&P/Moody's). Low default probability. Spreads are tight (50–200 bps above Treasuries in normal conditions).

**High yield (junk):** Rated BB+/Ba1 or below. Higher default probability. Spreads are wide (300–800+ bps above Treasuries, can blow out to 1500+ in crises).

**Spread widens** → market sees more default risk → bond price falls → yield rises relative to Treasuries. In the 2008 crisis, high-yield spreads hit 2,000 bps. Following the spread is a real-time sentiment indicator for corporate health.

---

## Key bond types

| Type | Issuer | Notes |
|---|---|---|
| **T-bills** | US government | <1 year; zero coupon (sold at discount) |
| **T-notes** | US government | 2–10 year; semi-annual coupon |
| **T-bonds** | US government | 20–30 year; the "long bond" |
| **Corporate bonds** | Companies | Carry credit spread above Treasuries |
| **Municipal bonds (munis)** | State/local govts | Interest exempt from federal tax |
| **Agency bonds** | Fannie Mae, Freddie Mac | Implicitly backed by US government |
| **TIPS** | US government | Par adjusts with CPI; real-rate instrument |

---

## Key terminology

| Term | What it means |
|---|---|
| **Face value / par** | Principal amount returned at maturity ($1,000 standard) |
| **Coupon rate** | Annual interest rate applied to par; determines coupon cash flow |
| **YTM (yield-to-maturity)** | Discount rate that equates bond's price to its PV of cash flows; the bond's IRR |
| **Duration** | Price sensitivity to yield changes; longer = more sensitive |
| **Basis point (bp)** | 1/100th of 1% — the unit yields are quoted in |
| **Credit spread** | Extra yield of a corporate bond above a same-maturity Treasury |
| **Yield curve** | Plot of YTM vs. maturity across bonds |
| **Inversion** | Short-term yields exceed long-term yields; recession signal |
| **Pull to par** | All bonds converge to face value at maturity |
| **Investment grade / HY** | Rating categories dividing lower- and higher-default-risk bonds |

---

## Why this matters to you

**S&T career:** Fixed income is the largest financial market in the world by notional — larger than equities. Rates desks, credit desks, macro desks, structured products — all run on this foundation. The yield curve and credit spreads are inputs to everything else. You will not survive a macro or rates interview without knowing bond math cold.

**Kenny's market briefs:** "The 10Y yield moved 20 bps" means the most widely watched global rate just shifted, repricing trillions of assets. When Kenny says "curves inverting again," he's saying the 2Y yield is above the 10Y yield — a classic recession signal. Knowing this means you're reading the brief, not just consuming it.

**Auctus:** When clients ask about financing costs, refinancing decisions, or whether to take on debt for an AI infrastructure build, the bond market sets the baseline. Corporate bond yields tell you the all-in cost of debt capital.

**Alt. Ego fundraising:** When VC discount rates are high (because risk-free rates are high), your pre-seed valuation suffers — same mechanism as a bond price dropping when yields rise. The risk-free rate is the floor under every discount rate in the economy.

---

## Common misconceptions

**"The coupon rate and the yield are the same thing."** Only at issuance if the bond prices at par. After that, they diverge constantly. The coupon is fixed by contract; the yield is set by the market every second.

**"A bond is boring because the return is fixed."** The coupon is fixed. The total return (price change + coupons) absolutely is not. A 30-year Treasury can lose 30%+ in a year if rates spike — more volatile than many stocks.

**"Investment grade means safe."** IG means low default probability, not zero. In 2008 and 2020, even IG bonds saw massive price swings. "Safe" is relative to high yield — and relative to rates.

**"Higher yield = better investment."** Higher yield also means higher risk. A junk bond yielding 12% might be pricing in a 40% probability of restructuring. The extra yield is compensation for risk, not free lunch.

---

## You now know

- A bond is an annuity (coupons) + PV of par — pure TVM
- Price and yield are inversely related by mathematical necessity
- YTM is the single discount rate that reconciles price and cash flows (the bond's IRR)
- Modified duration measures price sensitivity: ~1% yield change ≈ −duration% price change
- Par/premium/discount is determined entirely by coupon rate vs. market yield
- The yield curve shape carries macro signals (inverted curve = recession warning)
- Credit spreads are real-time measures of perceived default risk

The skills that build directly on this one: **equities** (DCF is the same annuity machinery applied to free cash flows), **derivatives** (interest-rate swaps, bond futures, and options on bonds are all fixed-income derivatives), and **FX** (covered-interest parity ties currency forward rates to the interest-rate differential between two countries).
