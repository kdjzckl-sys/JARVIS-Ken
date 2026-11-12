# Andreessen lens — round 1

**Restatement:** A first-time $5–10MM real estate fund that Kenneth and a college friend would raise from accredited angels and institutions and deploy into properties in "untapped" or fast-growing markets, with property type, strategy, target market and fee/carry terms all still undefined.

## Through this lens

The seat's function is market: is there a market big and hungry enough to pull this product out of the founders? Per "The Only Thing That Matters" (pmarchive, 2007), market outranks team and product. In a great market, customers pull the product out of the startup. In a bad one, a good team and product still lose. For a fund, the "customer" is the LP and the "product" is the manager plus the terms. So the market question is how much LP capital wants *this kind of manager*, not how big real estate is.

**1. How many real potential customers exist, and what do they spend today?**
The capital pool is large and sourced. About 24.3M U.S. households met the accredited-investor financial test in 2022 (FACTS.md §2, SEC). Real estate Reg D raised about $33B/yr from 2009 to 2022 (computed from the SEC-hosted McCann deck). Global RE fundraising was $155bn in 2025, but that figure is a Preqin *snippet*. Spend per accredited buyer on private RE is `UNSOURCED` (FACTS.md §2). The slice this product actually sells into is far smaller, and its customers are LPs who will write a check to a first-time manager with no track record. On the institutional side, the average first-time RE fund was $136mn in 2024 (Preqin). In 2015, only 9% of LPs under $1bn AUM planned to back emerging managers. A $5–10MM Fund I is well below institutional scale, so in practice the reachable buyers are angels with a personal tie to the managers. FACTS.md §7 says no LP relationships or soft commitments are on record, so how many of those buyers exist is unknown.

**2. Is the market growing, flat or shrinking?**
The whole market is recovering, but the first-time-manager slice is shrinking as a share. First-time RE capital fell more than 70% in 2023, then partly rebounded to $6.8bn by Q3 2024 (Preqin, FACTS.md §4). First-time managers' share of capital fell from 26% in 2019 to 12% in 2025 (FACTS.md §2), though that is a secondary source not confirmed on Preqin's site. The cause is the rate shock that broke floating-rate syndicators like Applesway and Tides and burned passive LPs (FACTS.md §3), which pushes LP money toward managers with records. The 2026 maturity wave of $875B (MBA, FACTS.md §4) gives *buyers of property* a supply-side opening. It creates no demand for *new managers*.

**3. If the product were good, would the market pull it or would it have to be pushed?**
It would be pushed, one customer at a time. Every LP dollar already has about 2,590 RE Reg D offerings a year competing for it (computed, FACTS.md §1). LPs who want passive exposure already have Fundrise (about $3B AUM, roughly 1% all-in fees) and Arrived ($100 minimum), and CrowdStreet covers deal-by-deal investing. PITCH.md:6 lists the investor's problem as `UNKNOWN`, so nothing names an LP pain the incumbents leave unmet. The best pull case in FACTS.md is Sample Gates Fund II, which closed *oversubscribed* at $7.83M. Even that took 200+ meetings for 73 investors, three years from proposal to Fund I, a university brand, and an investment committee of experienced executives (FACTS.md §1). On those ratios this fund needs 128–256+ meetings (FACTS.md §2). That is a sales grind with no pull.

**4. What would PMF look like here, concretely?**
For a fund, PMF means commitments arrive faster than the managers can take meetings. An anchor LP writes first and others follow on their own. As a concrete first marker: at least $250k in written, non-binding indications from at least 4 accredited investors who are not family, against stated terms. The prototype shows the current reading: "Soft-circled by others to date: $0 (no raise has started)" (prototype, screen 2).

**5. Is this a non-software industry about to be eaten by software, and is this the software that eats it?**
No. This is a capital-allocation business with no software in it. Per "Why Software Is Eating the World" (*WSJ*, 2011), the software that ate RE syndication already exists: Fundrise, Arrived and CrowdStreet (FACTS.md §1). Those are the incumbents this fund competes against, not a gap it fills.

**What the prototype shows the customer.** The LP sees six fact tiles, and three of them are amber placeholders: track record "not stated", property type "not chosen", fees and carry "not set". The target market is also "not chosen". The post-action checklist marks all 4 of 4 conditions for a real commitment as unmet, including "Offering documents: none exist". The page reads "Raising now" on screen 1 and "no raise has started" on screen 2 (FACTS.md §6). An LP is being asked to soft-circle a blind pool with no terms. In market terms, the product the customer would buy doesn't exist yet, so there is nothing for the market to pull.

## The deciding reason

Real money flows into private real estate. The narrow market this product sells into is different: LPs backing a first-time, no-record, no-strategy manager at a $5–10MM fund size. That market is crowded with about 2,590 offerings a year and losing share, with first-time managers at 12% vs 26%. Every customer in it has to be convinced individually. Even the best comparable needed a university brand, an executive investment committee, three years and 200+ meetings, and its managers "haven't made a dollar from it." At $5–10MM the gross fee pool is $50k–$200k/yr (computed, rate `UNSOURCED`). That is not a venture-scale market, and it is not a reachable buyer pool with budget for a cashflow business. It also triggers two of the seat's instant-PASS patterns: every customer must be convinced, and the pitch names no buyer pain (PITCH.md:6).

```vote
{
  "seat": "andreessen",
  "round": 1,
  "restatement": "A first-time $5-10MM real estate fund that Kenneth and a college friend would raise from accredited angels and institutions and deploy into properties in untapped or fast-growing markets, with property type, strategy, market and fee/carry terms all undefined.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §2: first-time managers took 12% of RE capital in 2025 vs 26% in 2019 (secondary, citing Preqin); 9% of LPs under $1bn AUM planned to back emerging funds (Preqin 2015)",
    "FACTS.md §1: about 2,590 RE Reg D offerings per year compete for the same LP dollar (computed from SEC-hosted McCann deck); Fundrise ~$3B AUM and Arrived from $100 already serve passive RE demand",
    "FACTS.md §1: Sample Gates Fund II, the best pull comparable, needed 200+ meetings for 73 investors, a university brand and an executive investment committee; managers 'haven't made a dollar from it' (Entrepreneur)",
    "FACTS.md §2: $5-10MM at a 1-2% management fee = $50k-$200k/yr gross (computed; fee rate UNSOURCED); spend per accredited buyer on private RE is UNSOURCED",
    "PITCH.md:6: the investor's problem is UNKNOWN; PITCH.md:24: fee structure UNKNOWN",
    "prototype: 3 of 6 LP fact tiles are placeholders (track record, property type, fees); result screen shows $0 soft-circled and 4 of 4 commitment preconditions unmet, including no offering documents"
  ],
  "falsifier": "Evidence of LP pull for this specific manager: at least $500k in written, non-binding indications from at least 5 accredited investors who are not family, or a named anchor LP indicating at least $500k, given against a one-page term sheet that names property type, market and fee/carry.",
  "kill_condition": "By 2026-11-25, fewer than 4 accredited, non-family investors have given written, non-binding indications totaling at least $250k against a stated term sheet. If that happens, no market is pulling this fund and the idea is dead.",
  "test": "Write a one-page term sheet (one property type, one named market, fee and carry stated). Within 14 days, show it privately to 20 accredited investors that Kenneth or his co-manager already know personally (pre-existing relationships only, no public page, counsel's view on solicitation first). Ask each for a written, non-binding indication. Pass: at least 4 of 20 indicate at least $50k each, and at least $250k in total. Kill: fewer than 2 indicate, or less than $100k in total.",
  "changed": false,
  "new_evidence": ""
}
```
