# Credit & Structured Products

**Track:** finance-fundamentals  
**Skill:** credit  
**Prereqs:** fixed-income, derivatives  
**Hardest:** no

---

## What credit risk is

When you lend money — by buying a bond, extending a loan, or writing a CDS — you take **credit risk**: the risk the borrower doesn't pay you back. This is distinct from interest rate risk (rates move, bond prices change) and market risk (asset prices fluctuate). Credit risk is specifically about counterparty default.

Three numbers define it:

- **PD — Probability of Default:** the likelihood the borrower fails to pay over the horizon you care about (1yr, 3yr, 5yr)
- **LGD — Loss Given Default:** how much you lose per dollar owed if they do default. If you recover $0.40 on the dollar, LGD = 60%.
- **EAD — Exposure at Default:** how much they owe you when they default

**Expected Credit Loss (ECL):**

```
ECL = PD × LGD × EAD
```

This is the accounting and regulatory framework for provisioning. Banks set aside ECL as a reserve — money earmarked for future losses they statistically expect.

**Example:** You hold a $10M corporate loan. PD = 2%, LGD = 50%, EAD = $10M.

```
ECL = 0.02 × 0.50 × $10M = $100,000
```

You'd reserve $100K against this loan. If they actually default, you lose $5M (50% of $10M) but you only reserved $100K — loss provisions are statistical averages, not worst-case.

---

## Credit spreads: how the market prices credit risk

A borrower with credit risk has to compensate lenders for taking that risk. The mechanism is the **credit spread** — the extra yield demanded above the risk-free rate.

**Example:** A 5-year Treasury pays 4.5%. A BBB corporate bond of the same maturity pays 5.8%. The credit spread is 130 basis points (bps). That 130bps is the market's price for taking on the credit risk of this company.

Credit spreads are dynamic — they tighten when investors are confident (bull markets, strong corporate earnings) and widen when fear enters (recessions, financial stress). When you hear "spreads blew out," it means credit risk suddenly repriced higher — bonds fell in price, yields spiked.

**Common spread measures:**

- **Z-spread:** constant spread added to the entire spot rate curve to discount a bond's cash flows to its market price. The cleanest apples-to-apples measure.
- **OAS (Option-Adjusted Spread):** Z-spread adjusted for any embedded options in the bond (callable, putable). A callable bond's OAS strips out the value of the issuer's call option, leaving only the pure credit spread.
- **CDS spread (CDS premium):** the annual fee (in bps) you pay to insure against default. If Ford 5yr CDS trades at 200bps, it costs $200,000/yr to insure $10M of Ford bonds against default. CDS spreads are the cleanest credit signal because they isolate default risk from the interest rate noise in bond prices.

**Basis:** the difference between the CDS spread and the bond's Z-spread. In theory, these should be equal (no-arbitrage: you can replicate a risk-free bond by buying the corporate bond and buying CDS protection). In practice, the basis reflects liquidity differences, repo costs, and market segmentation.

---

## Credit ratings

Rating agencies (Moody's, S&P, Fitch) assign letter grades to issuers and bonds. They're an outsider's estimate of PD.

| S&P / Fitch | Moody's | Category |
|-------------|---------|----------|
| AAA | Aaa | Prime |
| AA+, AA, AA− | Aa1, Aa2, Aa3 | High grade |
| A+, A, A− | A1, A2, A3 | Upper medium |
| BBB+, BBB, BBB− | Baa1, Baa2, Baa3 | Lower medium |
| **BBB− / Baa3 is the IG cutoff** | | |
| BB+, BB, BB− | Ba1, Ba2, Ba3 | High yield (junk) |
| B+, B, B− | B1, B2, B3 | Speculative |
| CCC and below | Caa and below | Highly speculative / distressed |
| D | D | Default |

**Investment grade (IG):** BBB−/Baa3 and above. Lower default probability. Many institutional mandates (pension funds, insurance companies) can only hold IG.

**High yield (HY):** BB+ and below. Also called "junk" — higher PD, higher spread, higher return. Typically 300–600bps over Treasuries (vs 50–200bps for IG in normal markets). The HY bond market is the funding mechanism for leveraged companies, LBOs, and growth businesses without investment-grade cash flows.

**Fallen angels:** IG bonds downgraded to HY. When a major issuer gets cut (Ford, GE, Kraft Heinz), forced selling by IG-only mandates creates a temporary dislocation — often a buying opportunity for HY funds.

**Why ratings matter at a desk:** Index eligibility, mandate constraints, and Basel capital treatment all turn on ratings. A downgrade from BBB− to BB+ can force billions in selling.

---

## Credit default swaps (CDS) — the full picture

You learned the basics in the derivatives lesson. Here's the full mechanics.

**Structure:**
- **Protection buyer** pays a periodic fixed premium (the CDS spread, annualized) to the protection seller
- **Protection seller** agrees to make the buyer whole if the reference entity defaults
- The **reference entity** is the issuer whose credit you're insuring (e.g., Ford, Italy sovereign debt)
- On default, settlement is either physical (you deliver the defaulted bonds, receive face value) or cash (you receive face value minus recovery value)

**Uses:**

1. **Hedging:** You own $50M of corporate bonds and want to reduce credit exposure without selling (tax reasons, liquidity reasons). Buy $50M of CDS protection. You've effectively delta-hedged your credit position.

2. **Speculation:** You think Company X is going to struggle (bad earnings, leverage looks unsustainable). You buy CDS protection even without owning the bonds. If spreads widen or if they default, your CDS position gains. This is a synthetic short on credit.

3. **Synthetic long:** You want corporate bond exposure but can't buy the bonds (off-the-run, illiquid). Sell CDS protection — you collect premium and bear default risk, just like a bond holder, without holding the bond.

**CDS indices:** The most important are **CDX** (North American corporates) and **iTraxx** (European). CDX IG = basket of 125 IG names; CDX HY = 100 HY names. These index CDS are the most liquid credit instruments in the world — traded like equity indices. When a credit market maker hedges a corporate bond trade, they're often using CDX/iTraxx, not single-name CDS.

---

## Securitization: turning loans into bonds

**Securitization** is the process of pooling loans or other cash-flow-generating assets and issuing bonds backed by that pool. It transforms illiquid, hard-to-trade bank loans into marketable securities.

**Why it exists:**
- Banks originate mortgages, auto loans, credit cards — but holding them all on balance sheet requires capital. Securitizing moves the risk off-balance-sheet (or to investors who can bear it), freeing capital for more lending.
- Investors get access to diversified credit exposure they couldn't get by lending directly to individual borrowers.

**Basic structure:**

```
Borrowers (homeowners, car buyers, students)
    ↓ pay loans to
Pool of loans
    → sold into a Special Purpose Vehicle (SPV)
        → SPV issues bonds to investors
            → bonds pay from the pool's cash flows
```

The SPV is legally bankruptcy-remote — if the originating bank fails, the bonds don't fail with it (the collateral belongs to the SPV, not the bank).

---

## Tranching: slicing risk

This is where structured products get interesting. The SPV doesn't issue one bond — it issues **tranches** with different priority claims on the pool's cash flows.

**The waterfall:**

Imagine a mortgage pool. Each month, borrowers make principal and interest payments. These flow into the SPV and get distributed down the capital stack:

1. **Senior tranche** (AAA): gets paid first. Only loses money if losses in the pool exceed a very large cushion.
2. **Mezzanine tranche** (BBB or BB): gets paid second. Absorbs moderate losses.
3. **Equity / first-loss tranche** (unrated): gets paid last. Takes the first hit the moment any loans default.

**Why this works:**

If you have a pool of 1,000 mortgages, even if the average is BBB credit, the *senior* claim on that pool can be AAA — because so many borrowers would have to default simultaneously before the senior tranche loses a dollar. The equity tranche absorbs the first 5–10% of losses; the senior tranche might not lose a cent unless 30%+ of borrowers default.

This is **credit enhancement** — using subordination to improve the credit quality of the senior tranches above the average quality of the underlying pool.

**Overcollateralization and excess spread** are additional credit enhancement mechanisms: issue fewer bonds than the pool is worth (OC), and the pool generates more interest than bond coupons require (XS). Both create cushion before losses hit bondholders.

---

## Key structured product types

### MBS — Mortgage-Backed Securities

Pool of residential mortgages → SPV → MBS tranches.

- **Agency MBS** (Fannie Mae, Freddie Mac, Ginnie Mae): government-guaranteed. The credit risk is essentially zero. The dominant risk is **prepayment risk** — when rates fall, homeowners refinance, returning your principal early so you can't reinvest at the old high yield.
- **Non-agency MBS** (private label): no government guarantee. Credit risk + prepayment risk. These blew up in 2008.

**Key metric:** **CPR (Constant Prepayment Rate)** — the annualized rate at which the pool prepays. Modeling CPR correctly is what mortgages desks spend enormous time on.

### ABS — Asset-Backed Securities

Same structure but the pool is auto loans, credit cards, student loans, or equipment leases. Auto ABS is among the most liquid short-duration credit instruments in the market.

### CLO — Collateralized Loan Obligation

The most important structured product in modern credit markets. The collateral is a pool of leveraged loans (loans to BB-rated, highly leveraged companies — the same borrowers who issue HY bonds).

CLOs have a professional manager who actively manages the loan portfolio within the structure's constraints. They raise capital by issuing tranches:
- AAA, AA, A, BBB, BB (debt tranches) — sold to institutional investors
- Equity tranche — typically retained by the CLO manager, who earns performance fees

CLOs fund ~70% of the leveraged loan market. They are why PE firms can do LBOs — the LBO loans end up in CLO portfolios. This is one of the most important feedback loops in corporate credit markets.

### CDO — Collateralized Debt Obligation

Like a CLO but the collateral can be bonds, ABS, or even tranches of other CDOs (CDO-squared). CDOs of subprime MBS tranches were the core instrument of the 2008 crisis.

---

## The 2008 crisis in one paragraph

Rating agencies gave AAA ratings to CDO tranches backed by pools of subprime mortgage ABS. The models used historical default correlations that severely underestimated the true correlation — when housing prices declined nationally (a scenario the models treated as near-impossible), every single subprime pool defaulted simultaneously. The AAA tranches — supposed to survive anything — collapsed. Banks that held these on balance sheet (sometimes via off-balance-sheet vehicles called SIVs and conduits) faced sudden enormous losses. Counterparty trust evaporated. The money markets froze. The structured credit market shut down entirely. The lesson: correlation assumptions in tranched structures are fragile, and "AAA" assigned by a conflicted rating agency on a novel instrument is not the same as "AAA" US Treasury.

---

## Why Kenneth should care

**For S&T:** Credit desks (IG bonds, HY bonds, leveraged loans, structured credit) are large, well-compensated, and intellectually demanding. CDS and CLO are liquid, complex instruments that require both the math (spreads, OAS, structured waterfall modeling) and the macro judgment (spread environment, default cycle). S&T credit roles are among the best-paying lateral moves.

**For interviews:** "Walk me through how a CDO works" is a classic structured products interview question. "What drives CDS spreads?" is standard. "How does a CLO equity tranche make money?" separates candidates who read about CLOs from candidates who actually understand them.

**For Auctus:** Private credit is booming (direct lending, BDCs). AI-powered credit underwriting is one of the most defensible Auctus wedge opportunities. Understanding PD/LGD/EAD is the table-stakes entry for that conversation.

---

## You now know

- Credit risk = PD × LGD × EAD; ECL is the statistical reserve against expected losses
- Credit spreads = yield premium above risk-free; Z-spread and OAS are the clean measures; CDS spread is the purest credit-only signal
- Investment grade = BBB−/Baa3 and above; high yield = below; fallen angels create forced-selling dislocations
- CDS: protection buyer pays fixed premium; seller pays face-minus-recovery on default; used for hedging, short positions, and synthetic longs
- CDX/iTraxx are the liquid CDS index instruments — how market makers hedge credit books
- Securitization pools loans into an SPV and issues bonds from that pool; tranching splits claims by priority (waterfall)
- Subordination creates AAA tranches from BBB average pools — but correlation is the hidden risk
- CLOs fund the leveraged loan market (~70%); they're the bridge between LBOs and institutional fixed income investors
- 2008: correlation in CDO models was catastrophically wrong — AAA tranche ratings built on bad assumptions destroyed bank balance sheets

---

## What to push next

- Deep-dive: CLO equity mechanics — how the manager earns fees, what "overcollateralization test failure" means, how the equity IRR is modeled
- Deep-dive: mortgage prepayment modeling — PSA benchmark, CPR, OAS calculation on an MBS
- Deep-dive: the credit cycle — how default rates, spreads, and recovery rates move together through boom/bust
- **Risk** covers the portfolio math that governs how credit portfolios are managed — read it alongside this lesson
