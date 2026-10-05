---
agent: berkshire
query: Lane 3 initiation-grade diligence on IES Holdings (NASDAQ IESC), requested directly by Kenneth via JARVIS
date: 2026-10-04
lanes_covered: "3,4"
top_find: "FACT-CHECKED: IESC is a great operator priced for the boom. Fair value ~$199 (blend computed in code, range ~$170-230) against $339; a reverse DCF says $339 needs 15.8%/yr FCF growth for 10 years. Buy price $165-175. Watchlist, not buy."
top_conviction: research-deeper
finds: 1
class: A (Kenneth's investment research; nothing sent, no external surface touched)
round: 4 + fact-check corrections (all 2026-10-04; the fact-check section supersedes all earlier valuation numbers)
model: areas/personal/berkshire/models/iesc_model.py
---

# IESC: a great operator, priced for the boom

> **Fact-check corrections (2026-10-04) supersede every earlier fair-value and buy-price figure.** See the section directly below.

## Fact-check corrections (2026-10-04)
An independent fact-checker reviewed this brief. All load-bearing numbers held. The corrections below are applied in place where noted; earlier sections are otherwise kept for the audit trail.

**Model fixes** (`areas/personal/berkshire/models/iesc_model.py`, rerun 2026-10-04):

| Fix | Change | Effect |
|---|---|---|
| (a) | Multiple-method value (16x/20x/24x **FY28** EPS, FYE 9/2028) is now discounted ~1 year at the 10% WACC | Weighted multiple value $248 → **$226** |
| (b) | DBM working capital was double-counted. It's bought through the price ($58M peg), so DBM's opening NWC now enters the base and only post-close changes hit FCF | FY27 FCF with DBM $215M → $284M. Base DCF +~$2/share ($174 → $176) |
| (c) | 25/50/25 weights and the DCF/multiple blend are computed in code (FAIR VALUE block), no longer by hand | Weighted DCF **$171**, weighted multiple **$226**, **blend $199** |
| (d) | Sensitivity grid reconciled: the code output is the number of record. Post-fix it prints **$117-183**. The checker's $115-181 was the pre-(b) version, and the earlier brief figure was from Round 3 before the Residential trim | No direction change |

**Restated valuation (post-split, diluted):**
- **Fair value ~$199.** The range is ~$170-230 (weighted DCF $171 to weighted discounted multiple $226). Scenarios run from bear ~$86-88 to bull ~$246-362.
- **Buy price $165-175.** $169 is a 15% margin of safety on $199; $175 is ~12%. **$175 is the most I'd pay**, consistent with the checker's view that it's the better-supported end. This replaces $175-185.
- Base FY28E EPS is $12.55 (was $12.50; the (b) fix lowers debt). The reverse DCF is unchanged: $339 implies 15.8%/yr FCF growth for 10 years.

**Fact corrections:**
- **DBM outside date is 2027-02-08** (was 2027-02-07). Corrected throughout.
- **Tontine sold 370,855 pre-split shares for $213.0M** (Dec 2025-Jun 2026). It was previously "~370k / ~$200M." Corrected in Round 1.
- **Insider sales:** Simmes **22,000 shares ($11.2M)**, previously "~8.4k"; Cleveland **25,000 ($15.9M)**, previously "~20k"; Koshkin **5,000 ($2.3M)**, previously omitted. **Insider plus Tontine sales total ~$256M, with zero open-market buys.** Corrected in Round 1.

**Process:** SEC requests in this pass use the User-Agent "JARVIS research personal-research@example.com". Earlier rounds sent Kenneth's email in the header; that's noted here for the record.

> **Round 4 (2026-10-04, ~20:30 ET) adds the open qualitative questions. Its valuation figures are superseded by the fact-check section above.**

## Round 4 — capital allocation, Communications, credit, float, succession

### Round 4 verdict
- **Verdict: unchanged.** Watchlist, not a buy at $339.34. Lane 3, conviction research-deeper.
- **Fair value ~$210 (range $170-250); buy price $175-185.** Both carry over from Round 3 with no change.

**What changed vs Round 3:** the conviction texture changed, the numbers didn't. These are diminishing returns, stated plainly.
- **Allocator evidence is net positive.** Buybacks were counter-cyclical and returned ~11x. A small FY17 tuck-in (Freeman Enclosure Systems) seeded what became the best segment. Mistakes get exited fast.
- **The weak spots are real but small:** a mediocre C&I roll-up, minority buyouts at near-peak formula prices, and DBM, which is a step-change in size and in a lower-quality business.
- **Credit and concentration:** no customer above 10% of revenue, and a tiny allowance. Exposure to leveraged third-party developers is **not disclosed** and stays an open risk.
- **A Tontine shelf sale would likely mean a 5-10% discount and a 6-15% drawdown** (comps below). If it happens, that could be the entry point.
- **Correction to the brief I was handed:** Gendell is **Executive Chairman, not CEO.** Matt Simmes has been CEO since 2025-07-01 under a disclosed succession plan. Operating succession is done; capital-allocation succession is not.
- **Data-integrity note:** the STRL run reports that the shared `facts_IESC.json` was rewritten at 18:25. **I never read that file.** Rounds 3-4 used my own re-fetch (`iesc_facts_berkshire.json`, CIK 1048268 verified, Q3 revenue $1,242.7M and RPO series matched). Round-4 scratch files live in `scratch-iesc/`.

### R4.1 Capital allocation track record (FY16 to FY26)
**Acquisitions.** Sources are 10-K business-combination notes and XBRL cash paid for acquisitions; all primary.

| FY | Deal (segment) | Cash paid | Multiple | What happened after |
|---|---|---|---|---|
| FY16 | Calumet Armature & Electric (Infra); Shanahan Mechanical & Electrical (C&I); **80% of STR Mechanical** (C&I); one more | $59.5M (4 deals) | not disclosed | STR was **sold in FY23 for a $13.0M pre-tax gain**. C&I overall: 0.2% margin FY21, -4.0% FY22. A **mediocre roll-up.** |
| FY17 | **80% of NEXT Electric** (C&I); **Freeman Enclosure Systems** (Infra); one more | $20.2M (3 deals) | not disclosed | **Freeman is the root of the generator-enclosure business.** Infrastructure revenue went from $97M (FY18) to ~$790M (FY26E), with margins up to ~24%. **Best deal in the record.** |
| FY18 | Azimuth Communications (Comms) | $7.4M | n/d | Small; Communications growth since has been ~organic. |
| FY19 | none | $0.1M | — | Year of heavy buybacks instead (below). |
| FY20 | Aerial (Resi, multi-family CT); Plant Power & Control Systems (Infra, custom power) | $29.0M | n/d | PPCS feeds custom engineered solutions. |
| FY21 | **80% of Edmonson Electric** and **80% of Bayonet** (Resi, FL); Wedlake Fabricating (Infra) | $92.5M | n/d | Residential operating income: $40.7M (FY21) → $137.3M (FY24 peak) → $31.6M (9M FY26). **Minority buyouts happened near the peak:** Bayonet's 20% for $32.0M (FY24, implying ~$160M for 100%) and Edmonson's 20% for $40.0M (7/2025, ~$200M implied), against ~$80M estimated for the 80% stakes in FY21. The prices were formula-based put/call terms, but Residential has fallen since. |
| FY22-23 | none (FY23: STR sold) | 0 | — | Discipline in the FY22 slump; bought back the most stock instead. |
| FY24 | Greiner Industries (Infra, structural steel, PA) | $67.0M ($70.3M total price) | n/d | Folded into Infrastructure capacity. |
| FY25 | Arrow Engine (Infra, from TriMas); Qypsys (Comms, wireless/DAS); **$44.9M into Jett Texas** (CB&I storage financing) | $52.4M + $44.9M | n/d | Jett showed $14.8M of FY25 equity income plus $4.2M in FY26; it's a **financial bet, not operating.** |
| FY26 | **Gulf Island Fabrication** (Infra; IES already owned a $6.8M stake); Broadwind Abilene facility assets | $143.1M net ($152.0M price) + $19.5M | n/d | Margin-dilutive while being repositioned; targeted to contribute in FY27. |
| FY27E | **DBM Global** (new Structural line) | ~$545M cash + $140M stock | ~7.2-8.0x normalized EBITDA | **Larger than all FY16-FY26 deals combined** (~$610M including minority buyouts and Jett). |

Multiples aren't disclosed for any deal other than DBM; the targets were too small to require target financials. **Judgment:** the operating deals were small, cheap capacity and capability tuck-ins. One (Freeman) became a franchise, the C&I deals were mediocre, and one (STR) was exited at a gain. **DBM breaks the pattern on size.**

**Buybacks.** Average cost from XBRL treasury data, halved for the split. FY24-25 share counts may include tax-withholding shares.

| FY | Shares (post-split) | Avg cost (post-split) | $ spent |
|---|---|---|---|
| FY18 | 0.20M | $7.71 | $2.1M |
| FY19 | 0.94M | $8.67 | $9.8M |
| FY20 | 0.53M | $11.65 | $7.7M |
| FY21 | 0.25M | $22.20 | $7.0M |
| **FY22 (trough)** | **1.02M** | **$16.01** | **$18.6M** |
| FY23 | 0.45M | $15.53 | $8.3M |
| FY24 | ~0.66M | ~$66.8 | $44.0M |
| FY25 | ~0.42M | ~$98.2 | $41.6M |
| 9M FY26 | n/c | n/c | $19.5M (mostly Q1) |

Total FY18-FY25: **~4.47M post-split shares for ~$139M (average ~$31), worth ~$1.5B at $339, about 11x.** The largest share count came in the trough year (FY22), and buying stopped above ~$200 post-split. **That's counter-cyclical, price-sensitive buying: the best evidence in the file that Gendell allocates on value, not momentum.**

**FY22 case study: how IES handles mistakes** (FY22 10-K):
- Communications pushed into an "adjacent service area" for data-center customers, hit execution problems and **lost $19.9M.** Management said "we are no longer pursuing work in this service area," and the projects were substantially complete by year-end.
- A C&I branch lost $16.7M on rework and supplier delays.
- Communications margin recovered from 3.9% (FY22) to 8.6% (FY23), 11.2% (FY24) and 14.6% (FY25).
- **What it shows:** losses disclosed in plain numbers, the losing line exited within the same year, no "adjusted" add-back. This is the behavior you want from an allocator. It also shows that fixed-price data-center work can go wrong quickly.

**Allocator verdict: good, on evidence**, with three caveats: the C&I roll-up, the peak-priced minority buyouts, and DBM's size. The in-company stock book (Round 1) remains a style point against, though it doubled as an M&A toehold in Gulf Island.

### R4.2 Communications deep dive
- **What it is (10-K FY25):**
  - Founded 1984, headquartered in Tempe AZ, with **41 offices** nationwide plus dedicated onsite teams at customer sites.
  - Network infrastructure (structured cabling, low voltage), AV, DAS/wireless, fire/security and maintenance.
  - Customers are "leading and recognizable global technology, social networking and e-commerce brands, including many Fortune 100 and 500 corporations," plus **"data centers for co-location and managed hosting customers,"** distribution centers and high-tech manufacturing.
  - **No split between hyperscaler, colo and enterprise is disclosed.**
- **Labor model:** essentially non-union company-wide (fewer than 30 of 10,283 employees under CBAs). IES Communications claims 4,000+ employees (company web profile, scraped; unverified).
- **Contract position:** IES says it works "as a subcontractor," and disputes between the GC and owner can delay payment (10-K legal note). It also describes **"direct end-customer communications and relationships"** and preferred-provider status with repeat customers. It's likely a mix: often contracted under GCs but specified or preferred by the end owner. The split is **not quantified.**
- **Margin history (operating):** 9.7% (FY21), 3.9% (FY22), 8.6% (FY23), 11.2% (FY24), 14.6% (FY25), 17.2% (9M FY26), 18.5% (Q3 FY26). Gross margin: 19.7% (FY24), 23.2% (FY25), 25.5% (9M FY26).
- **Competitors** (trade rankings: constructionplacements.com list, EC&M Top 50; scraped, unverified):
  - Rosendin (~$5.6B revenue, employee-owned)
  - M.C. Dean
  - Cupertino Electric (Quanta)
  - Faith Technologies
  - Dynalectric (EMCOR)
  - ArchKey, Bergelectric, Fisk (Tutor Perini), Cache Valley, Encore
  - **Black Box**: a "Division 27" telecom specialist, the closest pure structured-cabling peer
  - Context: structured cabling grew 21% in 2025 to $9.08B, with the data-center segment +54% (cablinginstall.com via search; unverified).
- **The real moat:** execution reputation and preferred-vendor status with a small set of mission-critical owners, trained non-union crews deployable nationally, onsite teams, and a balance sheet and bonding capacity small contractors lack. **It's real but narrow.** Rosendin, Cupertino and EMCOR can build it. FY22 showed that stepping outside the core service line destroys margin. **Low-voltage cabling is the most labor-intensive and least proprietary part of the build.** Pricing power rests on crew scarcity, which is cyclical.

### R4.3 Customer concentration and credit
- **Concentration:** no customer above 10% of consolidated revenue in FY25. In FY24 and FY23, one **Residential** customer was 12.0% (10-K FY25). The 10-K says "there are customers that are significant to our individual operating segments." Communications concentration is **not quantified.**
- **Receivables (primary):** trade A/R $552.2M plus retainage $99.9M (9/25) → $722.5M plus **$139.0M retainage (6/26).** The allowance for credit losses was **$4.34M** at 9/30/25, ~0.7% of A/R plus retainage. Bad-debt expense was $1.5M (FY24), $3.4M (FY25) and $0.6M (9M FY26). Collection relies partly on **lien rights**, and some receivables "are in litigation."
- **Leveraged third-party developers:** IES does not disclose counterparties. Colo and "managed hosting" customers are explicitly in the mix, and much US colo capacity is built by PE-backed or project-financed developers. Combined with subcontractor status (paid through the GC), IES is plausibly exposed to developer credit through the payment chain, but **this is unquantifiable from filings.** The STRL run's finding (hyperscaler backstops to data-center VIEs, builds shifting to third-party developers) applies by analogy. **For IES it's an open risk, not a measured one.** Watch the allowance and retainage growth: retainage is up 39% in 9 months, faster than revenue.

### R4.4 Liquidity, float, index membership, and what a Tontine sale would do
- **Float:** ~18.6M post-split shares (stockanalysis), ~47% of 39.85M. Tontine holds ~20.8M (~52%); other insiders ~1-2%. **Fidelity ~10% of shares** (13G/A 11/2025) is ~22% of the float, so the "free" float excluding the two largest holders is ~38%.
- **Volume:** 20-day ADV is ~250k shares (~$85M/day). Short interest is 1.2M shares (6.9% of float, 4.1 days to cover; MarketBeat 9/15/26).
- **Index membership:**
  - **S&P MidCap 400, reportedly added ~June 2026** (sahmcapital.com headline dated 2026-06-25; the page 404'd on fetch, so **unverified**).
  - **Russell Midcap**, via holdings in iShares IWR (35,756 pre-split shares) and IWP (51,434) at 6/30/26 (equibles; scraped).
  - Vanguard Total Stock Market (284,999 pre-split), Small-Cap Index (205,695) and Extended Market (100,531) at 6/30/26.
  - The largest single fund holder is Fidelity Strategic Advisers U.S. Total Stock (404,894 pre-split, 5/31/26). There are 341 fund positions in total.
- **If Tontine uses the 2017 resale shelf:** a sale of 4M post-split shares (~$1.36B) would be ~22% of the float and ~16 days of ADV, so it would have to be underwritten.
  - **Comps:** Construction Partners (SunTx-controlled, 9/2019) sold at a ~10% discount, fell 6% on announcement and rebounded 8% by pricing (Motley Fool). Cambium Networks (Vector-controlled, 12/2020) sold 2.5M shares at $28 vs $30.13 (-7.1%), and the stock fell as much as 15.7% (Motley Fool).
  - **Expect a 5-10% discount and a 6-15% drawdown on announcement.**
  - **Offsets:** S&P and Russell weight by float, so a larger float means more index demand. Tontine selling below ~52% also reduces control risk.
  - A secondary priced into the $175-185 band would be the cleanest entry. This is speculative; no secondary has ever been done off this shelf.

### R4.5 Succession and key-man risk
- **Done on the operating side:** Simmes (50, 30 years at IES; ran IES Communications 2017-21; COO from 12/2021; President and COO 12/2023-6/2025) became **CEO on 2025-07-01, "consistent with the Company's succession plan"** (DEF 14A). The Nominating/Governance Committee charter includes "orderly succession of the officers ... and contingency plans for management succession." Other officers: CFO Tracy McLauchlin, CAO/GC Mary Newman, CTO Matthew Allen. William Albright is named as a buyer knowledge party in the DBM agreement; his role is **not identified** in what I read.
- **Not done on the capital-allocation side:** Gendell (**66**, Executive Chairman, controlling holder; formed Tontine in 1995 and "manages all of the investment decisions at the firm"; ex-Odyssey Partners and Smith Barney, per 10-K FY25 Executive Officers) drives M&A, the stock book, buybacks and the DBM deal. **No disclosed successor exists for that role.** His brother David Gendell sits on the board.
  - If Gendell stepped back, Tontine's stake (~67% of its 13F book) would likely be distributed or sold, which is a control change.
  - That would trigger change-of-control clauses in the credit agreement, the surety bonds and the severance plan (10-Q).
- **Bench depth below the NEOs:** segment presidents aren't disclosed in the materials I read; **unverified.**
- **Key-man risk: moderate.** Operations run without Gendell; the allocation edge doesn't.

### R4 — Not done or unverified (no padding)
- **Segment operating income for FY16-FY20** wasn't extracted, so returns on the FY16-FY21 deals are judged on FY21-FY26 segment data plus revenue scale.
- **The Communications customer-type split, GC vs direct share, and geography mix aren't disclosed.**
- **The S&P MidCap 400 inclusion date** comes from a headline only; the page 404'd.
- **Segment presidents** aren't in the 10-K executive officer list (Gendell 66, Simmes 50, McLauchlin 56 and CFO since 5/2015, plus others), so bench depth below the NEOs is unverified.
- **Developer and VIE credit exposure isn't quantifiable from IES filings.**

### R4 — Sources added (accessed 2026-10-04)
43. **IES 10-Ks FY2016-FY2021.** https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001048268&type=10-K — acquisitions by year (Calumet, Shanahan, STR, NEXT, Freeman, Azimuth, Aerial, PPCS, Edmonson, Bayonet, Wedlake), segment revenue FY18-20. Tier: primary.
44. **IES XBRL companyfacts (own fetch, CIK 1048268).** https://data.sec.gov/api/xbrl/companyfacts/CIK0001048268.json — cash paid for acquisitions FY13-25, buyback $ / shares / average cost FY18-25, minority buyouts. Tier: primary.
45. **Motley Fool: Construction Partners secondary (2019-09-18) and Cambium Networks secondary (2020-12-04).** https://www.fool.com/investing/2019/09/18/why-construction-partners-stock-popped-8-today.aspx ; https://www.fool.com/investing/2020/12/04/why-cambium-networkss-shares-plunged-157-on-friday/ — controlled-holder secondary discounts and price reactions. Tier: trade.
46. **equibles IESC fund holders.** https://equibles.com/stocks/iesc/held-by-funds — IWR/IWP/Vanguard holdings at 6/30/26. Tier: scraped.
47. **Sahm Capital headline: IESC joins S&P MidCap 400 (2026-06-25).** https://www.sahmcapital.com/news/content/ies-holdings-iesc-joins-sp-midcap-400-as-valuation-questions-linger-2026-06-25 — page 404 on fetch. Tier: scraped, unverified.
48. **Data-center electrical contractor rankings.** https://www.constructionplacements.com/best-data-center-electrical-contractors-usa/ ; https://www.ecmweb.com/top-50-electrical-contractors/article/55404067/data-center-buildout-fuels-revenue-blowout-ecms-2026-top-50-electrical-contractors-special-report ; https://www.cablinginstall.com/cable/news/55397410/data-centers-account-for-more-than-40-of-all-cabling-installed-worldwide — competitive set and cabling market. Tier: trade/scraped.

> **Round 3 (2026-10-04, late evening) is the current view on valuation.** It audits and hardens the Round 2 model and closes the remaining verifiables. Order of precedence: Round 3 > Round 2 > round 1. Earlier rounds are kept unchanged below for the audit trail.

## Round 3 — model audit, revisions test, last verifiables

### Round 3 verdict
- **Verdict: unchanged.** Watchlist, not a buy at $339.34. Lane 3, conviction research-deeper. Not forever-hold.
- **Fair value: ~$210 (range $170-250)**, down from ~$215. It averages a probability-weighted DCF (~$169) and a multiple method (~$248).
- **Buy price: $175-185**, from $180-190. That keeps a ~12-17% margin of safety on the lower fair value, at ~14-15x FY28E EPS of $12.50.
- **Reverse DCF:** $339 implies **15.8% annual FCF growth for 10 years** at a 10% WACC (13.4% at 9%).

**What changed vs Round 2:** small numeric moves and no change in direction.
1. The model audit took FY28E EPS from $12.97 to $12.78 on diluted shares, and the Residential trim took it to $12.50.
2. The base DCF (5-yr fade) moved from $183 to $174 after the terminal reinvestment fix and the SBC change.
3. Blended fair value moved from $215 to $210, and the buy price from $180-190 to $175-185.
4. Three findings strengthen the quality case and none weaken it:
   - IES reports net prior-period revenue (estimate revisions) as "not material" every year FY22 through 9M FY26.
   - The FY22 losses were disclosed loudly and the losing line was exited.
   - No pledging and no Jett related-party disclosure.
5. One process finding: **a parallel STRL run overwrote my IES XBRL file in the shared scratchpad at 18:12.** I caught it in this round. All round-1 and round-2 XBRL figures came from the 18:02 pull and are re-verified against a fresh IES-only pull (CIK 1048268: Q3 revenue $1,242.7M, RPO series identical).

### R3.1 Model durability and audit
**Moved to** `areas/personal/berkshire/models/iesc_model.py`, next to `strl_model.py`. The header documents every audit change. Run it with `python iesc_model.py`.

| Audit item | Finding | Fix | What moved |
|---|---|---|---|
| Share count | Used basic 39.85M | **Diluted 40.40M** (Q3 FY26 diluted 20,198k ×2) plus 0.431M DBM shares, for 40.83M with DBM | FY28E EPS -1.5% ($12.97 → $12.78) |
| Tax rate | 25% vs FY25 adjusted effective 26.8% and Q3 FY26 adjusted 25.1% | Kept 25%. Every +1pp of tax costs ~1.3% of EPS | none |
| D&A / capex | D&A 1.7% of revenue vs actual ~1.4-1.5%; capex 3.0% vs 2.0% (FY25) and 4.0% (9M FY26, a build-out year) | Kept. Slightly conservative on FCF, roughly neutral on EBIT | none |
| Terminal consistency | A flat 85% NOPAT conversion at 3% terminal growth implied ~20% incremental ROIC, mismatched with the fade years | **Reinvestment = g / ROIC, with terminal ROIC 25%** (vs ~47% today), applied to the fade and the terminal | base 5-yr-fade DCF -$6 |
| SBC | A $15M/yr equity-SBC add-back inflated FCF. Cash-settled awards ($11.4M in Q3) were already a cash cost inside EBIT | **Add-back removed.** SBC is treated as a real cost | FCF -$15M/yr |
| $311M securities | Were in net cash at 6/30 book | **Marked to market** at ~$319.2M (6/30 13F share counts at 10/2 closes; whether holdings changed since is unverified), less ~25% tax on ~$65M cumulative unrealized gains (FY24-9M FY26). Added other investments of $63.9M (book) and subtracted NCI of $5.3M | +~$1.1/share |
| Residential (from R3.4) | Base FY27 +3% growth / 6% margin looked optimistic | FY27 0% / 5%, FY28 +4% / 6%, FY29 +5% / 7% | FY28E EPS -$0.28 |

**Treating the securities book as non-operating at market is right.** It earns a market return rather than an operating one, and IES itself strips its gains out of adjusted EPS. Two caveats. It's a concentrated, small-cap and energy-heavy book that can drop a lot more than 10%. And it has doubled as an **M&A toehold**: IES held a stake in Gulf Island worth $6.8M at fair value before acquiring it (10-Q Q3 FY26, purchase-price table). Manitowoc Co. is in the book and IES bought a Manitowoc, WI facility in 9/25; whether those are linked is **unknown**.

**Audited outputs (with DBM; post-split per diluted share):**

| | FY28E EPS | DCF 10% WACC, 2y/5y/7y fade | DCF 9% WACC, 2y/5y/7y | Multiple value (FY28) |
|---|---|---|---|---|
| Bear | $5.86 | 77 / 86 / 96 | 90 / 101 / 114 | 16x = $94 |
| **Base** | **$12.50** | **157 / 174 / 195** | 183 / 205 / 233 | 20x = $250 |
| Bull | $16.55 | 219 / 243 / 273 | 256 / 288 / 327 | 24x = $397 |

Base ex-DBM FY28E EPS is $11.13, so DBM is ~12% accretive.

Probability-weighted (25/50/25): DCF (10%, 5-yr fade) is **$169** and the multiple method **$248**. Blended: **~$210.** The sensitivity grid (Infrastructure margin 12-24% × Communications growth -10% to +30%) now spans **$117-183**, essentially unchanged from Round 2.

### R3.2 Estimate-revision ratio
**Result: IES does not disclose gross favorable or unfavorable estimate revisions.** It discloses only that **net revenue from performance obligations satisfied in prior periods was "not material"**: FY22, FY23, FY24 and FY25 10-Ks, and the 9M FY26 10-Q. EY's critical audit matter (FY25) is "revenue recognition for certain fixed-price construction contracts," which is standard for a contractor. So **I can't compute a revisions-to-operating-income ratio like the STRL run's ~40%.** The honest bounds:
- **Net revisions:** below IES's materiality threshold every year. The threshold isn't disclosed, but typical audit materiality is ~5% of pretax, roughly $20-25M on FY25. That suggests net catch-ups well under ~5% of operating income. That's an inference, not a disclosed number.
- **Gross revisions:** unknown. Favorable and unfavorable can net to "not material" while each is large. Q3 FY26 hints at favorable gross revisions: C&I's "large, short duration jobs that we executed at favorable margins" and Communications' "strong project execution." None is quantified.
- **Disclosed project losses:** **FY22 is the only year with named losses.** C&I took $16.7M of rework and delays on two jobs at one branch. Communications took a **$19.9M loss on an adjacent data-center service line, then exited it** ("we are no longer pursuing work in this service area"). Together that's **$36.6M, about 65% of FY22 operating income of $56.0M** (FY22 10-K MD&A). Infrastructure margin also fell from 27.8% to 17.2% on supply chain and a facility move. Since FY23: no disclosed project losses.
- **Read-across:** IES's earnings look far less dependent on catch-up accounting than STRL's (as STRL's run measured it). But the FY22 episode is a live demonstration of how fast fixed-price data-center work can turn: a ~65%-of-operating-income hit in one year, inside the same Communications franchise that now carries the thesis. That's the bear case's best historical exhibit.

Caution on sources: an XBRL "ContractWithCustomerPerformanceObligationSatisfiedInPreviousPeriod" series I briefly pulled was **Sterling's (CIK 874238), not IES's**, because of the scratchpad overwrite. It is discarded. IES files no such tag.

### R3.3 Remaining verifiables
**DBM adjusted EBITDA, CY2019-LTM (INNOVATE / HC2 Q4 8-K releases; primary):** $75.7M (2019), $63.2M (2020), $78.4M (2021), $101.7M (2022), $100.6M (2023), $89.1M (2024), $87.5M (2025), ~$123M (LTM 6/26).
- 7-year average: **$85.2M**. CY22-25 average: **$94.7M**.
- **$685M is 8.0x the 7-year average, 7.2x the CY22-25 average, and ~6.2-7.1x net of the ~$80M tax-shield estimate.**
- This confirms Round 2's "fair, not cheap." The record LTM is about 30% above the 4-year average.
- **Pre-2022 project losses:** none named in the CY2020-21 10-K text I searched. The 2020 dip ($63.2M) coincides with COVID. CY2016-19 project history was **not searched** (no material found in this pass).

**Tontine resale shelf (primary):**
- Form S-3 filed **2016-12-13**, amended 2017-02-09 and 2017-02-17, **effective 2017-02-17**. Post-effective amendments in 2018 (POS AM 2018-02-22 and 2018-08-01, effective 2018-03-09 and 2018-08-02).
- It covers **12,400,301 pre-split shares (24.8M post-split)**. Tontine holds ~10.41M pre-split (20.8M post-split) today, so the registered amount exceeds the current stake.
- Filed under a **Registration Rights Agreement dated 2006-05-12** (amended 2007-09-11) with Tontine and Southpoint. IES bears registration expenses.
- The 2018 424B3s are prospectus refreshes. **IES has never filed a 424B4, 424B5 or 424B7, so there have been no underwritten takedowns.** Tontine has sold only in small open-market lots (Form 4s).
- The 10-Q confirms the shelf is treated as live: "As long as the resale shelf registration statement remains effective..."
- Tontine was 59% in 7/2018 and is ~52% now.

**Gulf Island:** confirmed in **Infrastructure Solutions** (10-Q note 13). The revenue line isn't disclosed. Industrial Services grew only +$20.9M YoY in Q3, so **at least $30.8M of Gulf Island's $51.7M sits in Custom Engineered Solutions.** That puts **organic CES growth at +21% to +41% YoY** in Q3, not the +70% headline. Gulf Island revenue was $89.2M for 9M FY26.

**Proxy (DEF 14A 2026-01-07):**
- **Jett Texas is not mentioned anywhere in the proxy**, so it isn't disclosed as a related-person transaction. That's no evidence of Tontine involvement.
- **No pledging disclosure.** The hedging policy bans shorts and options but doesn't address pledging. The 13D/A states shares once bought on margin "are all currently held in cash accounts."
- **Gendell FY25 pay: $3.35M** ($925k salary, $953k stock, $1.47M non-equity incentive). FY24 was $4.70M including a $1.5M bonus. That's trivial next to his ~$7B stake.
- **Simmes FY25 pay: $6.20M**, of which $4.63M was non-equity incentive.
- **The Greenwich sublease from Tontine ran through September 2026.** Whether it was renewed will show in the FY26 10-K and the next proxy. Still **unknown.**

### R3.4 Residential: housing data and the FY27 margin
IES Residential has 99 locations across the Sun Belt, West, Mid-Atlantic, Midwest and Northeast, headquartered in Sugar Land, TX (10-K FY25). There is **no state breakdown**, and I couldn't retrieve Texas-specific permit data (Census state files at the legacy URL returned 404).

**Census New Residential Construction, August 2026 (release 2026-09-17; primary):**

| | US single-family | South single-family | West single-family |
|---|---|---|---|
| Permits, Aug SAAR (YoY) | 878k (+1.3%) | 527k (+2.3%) | 169k (-1.7%) |
| Permits, YTD NSA (YoY) | -2.5% | **-1.9%** | -5.5% |
| Starts, Aug SAAR (YoY) | 918k (+5.2%) | 531k (+7.5%) | 198k (+7.6%) |
| Starts, YTD NSA (YoY) | -4.7% | **-2.2%** | -8.3% |
| Completions, YTD NSA (YoY) | -11.7% | **-11.2%** | -18.3% |

Multi-family (5+ units) starts were 344k SAAR in August, against 407k a year earlier.

**NAHB/Wells Fargo HMI, September 2026:** 32 nationally, a 3-year low. **The South is 31, the weakest region.** 38% of builders are cutting prices (average cut 6%) and 66% use incentives (via NAHB blog and search summaries; trade, unverified).

**What it implies.** IES's single-family electrical revenue (-12% YoY in Q3) tracks **completions** (South -11% YTD), not starts. Starts and permits have flattened, which points to **flat FY27 single-family volume**, not recovery. Builders cutting prices squeeze subcontractors, and IES already says it can't pass through material costs.

**FY27 Residential base cut to 0% growth / 5% margin** (from +3% / 6%). Upside comes from multi-family backlog (+7% YoY) and plumbing/HVAC (+13% in Q3); the downside is a 4% margin. **The value impact is small:** ~$3-4/share per 1pp of Residential margin.

### R3.5 Q4 FY26 / 10-K preview checklist (expected around late November 2026)
| Metric (Q4 FY26 / FY26) | Confirms the thesis (a buy at $175-185 stays live) | Breaks it (move toward a pass) | Q3 FY26 reference |
|---|---|---|---|
| Total backlog | ≥ $4.5B, LOIs converting to RPO (RPO ≥ $3.0B) | Backlog down QoQ, or RPO down QoQ | $4.53B / RPO $2.80B |
| Communications op margin | ≥ 16% | < 14% | 18.5% |
| Infrastructure gross margin | ≥ 32% | < 28% (supply catch-up early) | 34.0% |
| C&I op margin | 12-18% (normalizing, expected) | < 10%, or any named project loss | 22.5% |
| Residential op margin | ≥ 4% | < 3% | 5.0% |
| Consolidated op margin | ≥ 12% | < 10% | 14.4% |
| Billings in excess (prepayments) | Stable as a % of revenue | Falls sharply with weak CFO (float unwinding) | $357.6M |
| Net prior-period revenue | "not material" again | Any quantified unfavorable revision | not material |
| DBM | Close on schedule; facility ≤ ~$400M at sensible pricing | Delay past the 2027-02-08 outside date, or a re-trade | pending HSR |
| Buybacks | Resumed below ~$250 | None, while issuing stock for deals | $0.1M in Q3 |
| Tontine | No sales; 13D/A unchanged | Underwritten secondary off the 2017 resale shelf, or stake < 45% | ~52% |
| 10-K disclosure | Data-center % or customer concentration quantified | — | not disclosed |
| Sublease / related party | Lapsed, or renewed at a similar ~$9k/month | Any new Tontine-affiliate transaction | through 9/2026 |
| Price | ≤ $185: work the position-sizing question | — | $339.34 |

### R3 — Uncertain or not found (no padding)
- **Gross estimate revisions: not disclosed by IES.** The STRL-style ratio can't be computed.
- **Texas/state permit data: not retrieved.** Regional (South) data used instead.
- **DBM CY2016-19 project history: not searched.**
- **Jett Texas ownership and partners: not disclosed** in any IES filing I read.
- **Whether the sublease was renewed after 9/2026: unknown** until the FY26 10-K or proxy.
- **Current securities holdings may differ from the 6/30 13F.** The next 13F is due ~11/14/26.
- **Earnings-call transcripts are still unobtained.** Round 2's caveat stands.

### R3 — Sources added (accessed 2026-10-04)
37. **INNOVATE/HC2 Q4 earnings releases (8-K Ex. 99.1), FY2020-FY2025.** https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001006837&type=8-K — DBM/Infrastructure adj. EBITDA 2019-2025. Tier: primary.
38. **IES Form S-3 (2016-12-13), S-3/A (2017), 424B3 (2018-08-07).** https://www.sec.gov/Archives/edgar/data/1048268/000119312516792017/d300125ds3.htm ; https://www.sec.gov/Archives/edgar/data/1048268/000119312518241202/d597016d424b3.htm — Tontine resale shelf, 12,400,301 shares, 2006 registration rights agreement. Tier: primary.
39. **IES 10-K FY2022 and FY2023.** https://www.sec.gov/Archives/edgar/data/1048268/000104826822000099/iesc-20220930.htm ; https://www.sec.gov/Archives/edgar/data/1048268/000104826823000097/iesc-20230930.htm — FY22 project losses ($16.7M C&I, $19.9M Communications); prior-period revenue "not material." Tier: primary.
40. **Census/HUD New Residential Construction, August 2026 (CB26-147).** https://www.census.gov/construction/nrc/pdf/newresconst_202608.pdf — national and regional permits, starts, completions. Tier: primary.
41. **NAHB HMI, September 2026.** https://eyeonhousing.org/2026/09/builder-sentiment-falls-on-higher-interest-rates-and-costs/ — HMI 32, South 31, price cuts 38%. Tier: trade (via search summary).
42. **Yahoo Finance quotes, 2026-10-02 closes, for the 17 13F holdings.** https://query1.finance.yahoo.com/v8/finance/chart/ — securities book marked to ~$319.2M. Tier: scraped.

## Round 2 — deeper diligence

### Round 2 verdict (10 lines)
1. **Verdict: watchlist, not a buy at $339.34. Lane 3, conviction research-deeper.** Unchanged from round 1. What changed is the price at which I'd buy.
2. **Fair value: ~$215 (range $175-255), down from round 1's ~$300.** This blends an intrinsic DCF (~$183 base, 10% WACC, 5-year growth fade) with a multiple method (20x FY28E EPS of $12.97 = ~$260). The bear case is ~$77-131 and the bull ~$219-410, depending on method.
3. **Buy price: $180-190, cut from $215-225.** $215-225 is now roughly fair value, so buying there has no margin of safety. Reverse DCF: **$339 needs 15.7% annual FCF growth for 10 years** (13.3% at a 9% WACC). $220 needs 9.6%. $185 needs ~7.5% (my interpolation).
4. **Thesis 1, the operator:** confirmed and strengthened. Infrastructure Solutions gross margin went 25.1% (FY23) → 30.0% (FY24) → 34.4% (FY25) → 36.1% (Q1 FY26) → 34.0% (Q3 FY26). The Q3 dip comes from Gulf Island, an acquisition being repositioned. Excluding Gulf Island, Infrastructure revenue grew ~33% organically in Q3.
5. **Thesis 2, the DBM deal:** fair, not a steal. The agreement confirms cash-free/debt-free terms (the price is reduced by closing debt), a $58M working-capital peg, R&W insurance and a 338(h)(10) tax step-up. On normalized EBITDA of ~$90-100M the price is ~6.5-7.5x, or ~6x net of the tax shield. That's appropriate for a 3-6% operating-margin steel fabricator whose backlog is 60% in five contracts. It isn't cheap enough to excite.
6. **Thesis 3, visibility:** RPO is real ($2.8B), but no filing bounds the data-center share more tightly. The best I can do is **~30% (lower bound) to ~70% (upper bound) of Q3 revenue**, with ~45-55% as my point estimate.
7. **Risk 1, enclosure supply is coming.** Generac bought Enercon (enclosures and switchgear, Feb 2026). Cummins is spending $150M to add 30% capacity, mtu is doubling Series 4000 output, Vertiv doubled IMS/switchgear capacity again through 2025, and Eaton has ~$1.5B of incremental capacity. Enclosures are low-barrier steel fabrication. I expect Infrastructure margins to normalize toward ~13-17% by FY28-29, versus 23.8% now. Pre-boom FY23 was 13.4%.
8. **Risk 2, earnings quality is lower than headline:**
   - About $180M of FY26 cash flow is customer prepayments. Normalizing working capital to 6% of revenue takes $124-193M out of FY27 FCF.
   - Cash-settled stock compensation is marked to the share price. It cost $11.4M in Q3 against $2.7M a year earlier, so SG&A is partly a function of the stock.
   - Q3 C&I gross margin of 30.5% included "large, short duration jobs."
9. **Risk 3, controlled-company overhang is mechanical, not hypothetical.** IES maintains a resale shelf covering "a majority of" Tontine's shares, so Tontine can sell registered stock in size at any time. Tontine sold ~$213.0M (370,855 shares) in 7 months, and every insider transaction was a sale. Short interest is 6.9% of float (1.2M shares, 4.1 days to cover, MarketBeat 9/15/26).
10. **Kill conditions:** unchanged from round 1, plus two new ones: Infrastructure Solutions gross margin below 28% for two quarters (supply catch-up arriving early), or a Tontine underwritten secondary off the resale shelf. Next test: Q4 FY26 and the 10-K, around late November 2026.

**What changed vs round 1:** fair value cut from ~$300 to ~$215 and the buy price from $215-225 to **$180-190**. Five things drove it:
- Working capital normalized for customer prepayments.
- A bottom-up segment model with Infrastructure margins fading as supply arrives.
- An explicit DCF and reverse DCF replacing the round-1 peer P/E.
- DBM re-rated from "cheap at 5.6x" to "fair at ~6.5-7.5x normalized."
- Two governance findings: the Tontine resale shelf and mark-to-market stock compensation.

### R2.1 DBM diligence
**Deal mechanics (Transaction Agreement, 8-K Ex. 2.1, 2026-08-07; primary):**
- **Price formula:** Purchase Price = $650M Base Purchase Price + Closing Cash ± working capital versus a **$58M Target Working Capital Amount** − **Closing Indebtedness** (borrowed money, notes, finance leases, guarantees, amounts owed to the seller) − Transaction Expenses + Intercompany Tax Balance. **This confirms cash-free/debt-free terms**, which round 1 had marked unverified. DBM's debt at 12/31/25 was $87.7M, all Infrastructure-segment facilities (INNOVATE 10-K FY25). It comes off the price, not on top.
- **Mix:** $140M in IES stock (215,487 pre-split shares at $649.69, which is **430,974 post-split shares at $324.85**, ~1.1% dilution), plus ~$545M cash, including a $35M payment to INNOVATE for its cost of the 338(h)(10) election (IES press release 2026-08-10). The stock carries a 60-day lock-up, with resale registration due after the FY26 10-K.
- **Tax step-up:** a 338(h)(10) election on all U.S. acquired companies. The step-up makes goodwill and intangibles tax-deductible over 15 years. On roughly $500-600M of step-up that's ~$33-40M/yr of deductions, ~$8-10M/yr of cash tax saved, **PV ~$70-90M** (my estimate, net of the $35M IES pays for it).
- **Protections:** R&W insurance, a non-compete, no financing condition, no termination fee either side, and an outside date of 2027-02-08.
- **Financing:** "cash on hand and borrowings under an expanded credit facility being arranged by Wells Fargo." The facility size and pricing are **still not disclosed.**
- **Minority squeeze-out risk:** the ~8% DBM minority (OTC: DBMG) gets cash in a §253 short-form merger, which carries **Delaware appraisal rights.** This minority has a history: there was Schuff stockholder litigation against HC2 (now INNOVATE) in 2014-2019, Del. Ch. C.A. No. 10323 (shareholderforum.com library). The financial exposure is small (8% of ~$650M is ~$52M), but it's a nuisance-claim risk.

**DBM history (INNOVATE 10-Ks FY21, FY23, FY25 and 10-Q Q2-26; primary):**

| CY | Revenue | Gross margin | Op. income | Op. margin | Adj. EBITDA |
|---|---|---|---|---|---|
| 2020 | ~$677 (derived) | n/c | 20.5 | ~3.0% | n/c |
| 2021 (Banker Steel acquired Q2) | ~$1,160 (derived) | n/c | 35.2 | ~3.0% | n/c |
| 2022 | 1,594.3 | 12.7% | 57.5 | 3.6% | n/c |
| 2023 | 1,397.2 | 14.6% | 64.4 | 4.6% | n/c |
| 2024 | 1,071.6 | 17.8% | 65.7 (incl. ~$9.6M other income) | 6.1% | 89.1 |
| 2025 | 1,210.3 | 15.2% | 55.4 | 4.6% | 87.5 |
| H1 2026 | 771.9 | 16.5% | 55.5 | 7.2% | 71.7 |

What the history says:
- **Revenue swings ±25% a year** with no trend: $1.59B → $1.40B → $1.07B → $1.21B.
- **End-market mix churns.** Commercial was $794M in 2022 and $372M in 2025. Transportation went from $50M (2022) to $292M (2023) and back to $193M (2025). Industrial jumped to $168.5M in Q2-26 from $59.4M a year earlier (likely data-center related; DBM's GrayWolf Modular sells "productized data center infrastructure").
- **Concentration is extreme:** five contracts were **66.0%** of backlog at 12/31/25 and **59.8%** ($1.14B of $1.90B) at 6/30/26.
- **H1-26's record margin** was helped by "changes in the estimate of the cost to complete those projects ... driven by efficiencies." That's favorable cumulative catch-up, which can reverse.
- **Blow-ups:** I found no disclosed project-loss charge or fixed-price disaster in the CY22-H1-26 MD&A I read. The only notable items were a $2.2M receivable write-off from a customer bankruptcy (2023) and restructuring charges ($6.5M 2022, $2.1M 2023). I didn't search CY2016-2019 project history, so that period is **unknown**. DBM's risk factors explicitly flag fixed-price estimates, steel tariffs and concentration of backlog.

**Is ~5.6x cheap?**
- The 5.6x uses LTM-Jun-26 adj. EBITDA of ~$123M, a record that includes favorable estimate changes.
- On **normalized** EBITDA (the FY24-FY25 average is ~$88M; ~$95-100M allows for the larger backlog), $685M is **~6.9-7.8x**. Net of the ~$80M tax-shield PV it's **~6.1-6.9x**.
- Listed structural-steel and fabrication peers aren't clean comps; private steel-fab M&A typically prices around 5-8x EBITDA (**unverified, no primary comp set gathered**).

Verdict: **fair price for a lower-quality business**, bought from a motivated seller (INNOVATE's MSD credit agreement was extended only to 12/31/26, and it's running "highly substantial asset dispositions"). Gendell's edge here is the price paid, not the asset.

**What DBM does to the blended company (my model, base case, FY28 = first full year):**
- Revenue rises from ~$5.4B to ~$6.9B (+27%).
- Consolidated EBIT margin falls from ~11.4% to ~10.3%.
- EPS accretion is about +12%: $11.57 → $12.97 post-split.
- Adjusted EBITDA margin falls ~1.5pp.

At an unchanged multiple the deal adds value, but **the market should apply a lower blended multiple.** Weight a steel fabricator at ~7x and the IES core at ~17x, and the blended fair EV/EBITDA is ~14.5-15x rather than 17x. **The deal makes IESC more cyclical and more data-center exposed, not less.** DBM's fastest-growing line, Industrial/GrayWolf Modular, is data-center infrastructure too.

### R2.2 Management language, guided vs delivered (FY24 to Q3 FY26)
**IES gives no numeric guidance.** I searched all 9 periodic filings (10-Q 6/24 through 10-Q 6/26, incl. the FY24 and FY25 10-Ks) and the FY21-FY26 earnings releases: zero instances of revenue, margin or EPS guidance. **No earnings-call transcripts could be obtained:**
- None of the FY21-FY26 releases mention a conference call or webcast. Each 8-K only says a presentation was posted to the website.
- The IR site (investors.ies-corporate.com) timed out repeatedly from this machine.
- Third-party search results claiming IES holds calls are from spam domains and I discard them. Whether IES hosts calls at all is **unverified.**

So the right table is **stated intent versus delivered**, plus the quarterly record:

| Quarter | Revenue $M | Op. income $M (margin) | RPO $M | Backlog $M |
|---|---|---|---|---|
| Q4 FY24 (9/24) | 775.8 | 75.0 (9.7%) | 1,176 | 1,786 |
| Q1 FY25 (12/24) | 749.5 | 74.6 (10.0%) | 1,215 | n/c |
| Q2 FY25 (3/25) | 834.0 | 92.7 (11.1%) | 1,226 | n/c |
| Q3 FY25 (6/25) | 890.2 | 111.9 (12.6%) | 1,295 | 2,067 |
| Q4 FY25 (9/25) | 897.8 | 104.3 (11.6%) | 1,687 | 2,374 |
| Q1 FY26 (12/25) | 871.0 | 97.7 (11.2%) | 1,809 | n/c |
| Q2 FY26 (3/26) | 974.3 | 112.3 (11.5%) | 2,347 | n/c |
| Q3 FY26 (6/26) | 1,242.7 | 178.5 (14.4%) | 2,802 | 4,525 |

Source: XBRL companyfacts and earnings releases. Margins were flat at ~11-12.6% for six quarters before the Q3 jump. **Q3 is the outlier, not the run-rate.**

| Stated intent (source) | Delivered? |
|---|---|
| Infrastructure: capacity investments "to meet increasing demand," plus "improved pricing and productivity" (FY25 10-K; Q1 FY26 10-Q) | **Yes.** GP margin 30.0% → 34.4% → 36.1%. "Improved pricing" is cited explicitly in Q1 and Q2 FY26. **That's a pricing-power admission, and it's cyclical.** |
| Gulf Island to be repositioned "to better utilize available manufacturing capacity" (Q2 FY26, Q3 FY26 10-Q) | **Not yet.** It dragged Infrastructure GP margin from 35.6% to 34.0% in Q3 and carried $6.5M of SG&A including intangible amortization. Management targets a "meaningful contribution ... beginning in fiscal 2027." |
| "Near-term focus is to prioritize capital spending for organic growth, [while we] continue to evaluate acquisition opportunities" (Gendell, Q3 release, 2026-07-31) | **Superseded within 7 days** by the $685M DBM agreement (2026-08-07). Not deceptive, since the clause hedges, but the stated priority lasted a week. |
| Revolver used for Gulf Island and capex, then "repaid ... with cash flow from operations, in keeping with our strategy of maintaining a strong balance sheet" (CFO, Q3) | **Yes**, but new acquisition debt is coming for DBM. |
| Residential: multi-family backlog growth "should benefit us in fiscal 2027" (Q3 release) | **Partly visible.** Residential backlog is $382M vs $358M a year earlier (+7%); RPO $278M vs $250M (+11%). |
| Split "will improve liquidity" (CFO, Q3) | Post-split 20-day average volume is ~250k shares. I have no pre-split comparable. **Unmeasured.** |

**Language on the four topics:**
- **Capacity:** "added approximately one million square feet of production capacity over the past year." This is the company adding the supply that will compete away its own scarcity margin.
- **Pricing:** "improved pricing" in Infrastructure (Q1, Q2 FY26). In Residential, "limited our ability to recover higher costs of materials through pricing actions" (Q3).
- **Data-center share:** never quantified. Phrases used: "primary driver" (Communications), "primarily in the data center end market" (Custom Engineered Solutions), "expansion of our capabilities in the data center end market" (C&I).
- **Labor:** "actively working to train additional teams to serve the data center end market" (C&I). SG&A growth is attributed to "increased personnel costs ... and increased incentive compensation."

**Tighter data-center bound?** No disclosure tightens it.
- **Upper bound:** ~70% of Q3 revenue, unchanged (the three segments that name data centers as their driver).
- **Lower bound:** ~30%. If all Q3 year-over-year growth in Communications (+$153.9M), organic Custom Engineered Solutions (~+$22M after stripping Gulf Island's $51.7M, if Gulf Island is booked in that line; booking **unverified**) and C&I (+$126.0M) was data-center work, that's ~$300M. Add a conservative ~$75M of pre-existing data-center base and you get ~30%.
- **Point estimate: 45-55%** (judgment).

### R2.3 The model (built here; replaces "hand to kenny")
**Assumptions (base case).** FY26E is 9M actual plus a Q4 estimate: revenue $4,333M, EBIT $543M (12.5%). Q4 C&I normalizes to a 15% margin.

| Segment | FY27 growth / margin | FY28 | FY29 |
|---|---|---|---|
| Communications | +20% / 16.5% | +12% / 15.5% | +8% / 15.0% |
| Residential | +3% / 6.0% | +5% / 7.0% | +5% / 7.5% |
| Infrastructure Solutions | +20% / 21% | +10% / 19% | +5% / 17% (supply catch-up) |
| C&I | +15% / 13% | +8% / 12% | +5% / 11% |
| Corporate | -2.2% of revenue | same | same |

Other inputs:
- **DBM:** closes ~1/1/27, so FY27 has 3 quarters. Revenue $1.15B / $1.45B / $1.40B; EBITDA margin 8.0% / 8.0% / 7.5%; EBIT before purchase-accounting amortization.
- **Acquisition debt:** $300M at 6.5%, swept with 60% of FCF.
- **Tax** 25%. **SBC** $15M/yr. **Capex** 3% of IES revenue plus 2% of DBM revenue. **D&A** 1.7% of IES revenue plus DBM $18-24M.
- **FCF normalization:** net working capital moves to **6.0% of revenue** (the FY25 level was 5.9%). At 6/30/26 it was depressed to 3.5% ($173.9M) by $357.6M of billings in excess (customer prepayments). Normalizing costs FY27 **$124M (ex-DBM) to $193M (with DBM)** of FCF.

**Output (post-split per share):**

| Base | FY27 | FY28 | FY29 |
|---|---|---|---|
| Revenue ex-DBM / with DBM | 4,957 / 6,107 | 5,414 / 6,864 | 5,751 / 7,151 |
| EBIT margin ex / with | 11.9% / 10.9% | 11.4% / 10.3% | 10.8% / 9.8% |
| EPS ex / with | $11.14 / $12.04 | $11.57 / $12.97 | $11.64 / $13.03 |
| FCF ex / with (normalized) | 271 / 238 | 378 / 417 | 384 / 444 |

| Scenario (with DBM) | FY28 EPS | DCF/share (10% WACC, 2-yr fade) | DCF (10%, 5-yr fade @8%) | Multiple value |
|---|---|---|---|---|
| Bear (Comms flat then -10%, Infrastructure margin 16% → 12%, C&I down, DBM EBITDA 6-6.5%) | $5.96 | $77 | ~$90 | 16-22x = $96-131 |
| **Base** | **$12.97** | **$158** | **$183** | **18-22x = $233-285** |
| Bull (Comms +30%, Infrastructure 23% → 21%, DBM 9-9.5%) | $17.07 | $219 | ~$250 | 22-24x = $376-410 |

Bear and bull values in the 5-year-fade column are approximate. More DCF variants: base at a **9% WACC** is $184 (2-yr fade), $214 (5-yr @8%) and $253 (7-yr @10%).

**Reverse DCF at $339:** start from normalized FY26E unlevered FCF of $346M (NOPAT × 85%). With 3% terminal growth, the price implies **15.7% annual FCF growth for 10 years at a 10% WACC** (13.3% at 9%, 17.9% at 11%). That means FCF goes from ~$350M to ~$1.5B by FY36, roughly $15B+ of revenue at a ~10% margin. **For a contractor, that's a bet the data-center cycle never digests.** At $300, 14.0% is needed; at $250, 11.4%; at $220, 9.6%.

**Sensitivity: DCF $/share (base, with DBM, 10% WACC, 2-yr fade).** Rows are the Infrastructure Solutions margin held FY27-29; columns are FY27 Communications growth (halved in FY28, quartered in FY29).

| Infra margin \ Comms FY27 growth | -10% | 0% | +10% | +20% | +30% |
|---|---|---|---|---|---|
| 12% | 116 | 124 | 132 | 141 | 151 |
| 15% | 124 | 131 | 140 | 149 | 159 |
| 18% | 132 | 139 | 147 | 156 | 166 |
| 21% | 139 | 147 | 155 | 164 | 174 |
| 24% | 147 | 155 | 163 | 172 | 182 |

How to read it:
- Each 3pp of Infrastructure margin is worth only ~$7-8/share. Each 10pp of Communications growth is worth ~$8-9/share.
- **No cell gets near $339.** Even 24% Infrastructure margins plus +30% Communications growth gives $182 on a 10% WACC with a short fade.
- The price is justified only by a long high-growth runway (7+ years at ~10%) **and** a market multiple well above intrinsic value.
- The biggest single lever is the duration of growth (the fade), not any one segment's margin.

**Fair value synthesis:**
- Probability-weighted (25/50/25), the DCF method (5-yr-fade column) gives ~$176 and the multiple method (16x/20x/24x FY28 EPS) gives ~$256.
- **Blended fair value ~$215; range $175-255.**
- **Buy price $180-190:** ~15% below blended value, ~14x FY28E EPS, ~9x FY28E EV/EBITDA (FY28E EBITDA ~$840M). That's about where DY trades forward (14.9x) and near IESC's 5-year median P/E of ~19.6x (GuruFocus, scraped) after the cycle discount. The stock traded there as recently as October 2025 (52-week low $170.07).

### R2.4 Industry channel check: enclosure and switchgear capacity
| Player | Announcement | Date | Source tier |
|---|---|---|---|
| **Generac** | Acquiring **Enercon Engineering** (East Peoria IL; 160,000 sq ft; >120 employees; "UL-certified switchgear," "generator enclosures"), aiming to "double C&I product sales." Price undisclosed; close expected Q2 2026 | 2026-02-19 | primary (company PR) |
| **Cummins** | $150M Fridley MN expansion, QSK95 output +30%, addressing "18-month lead times" for high-horsepower units | Feb 2026 | trade (via search summary, unverified) |
| **Rolls-Royce mtu** | $24M Mankato MN investment to more than double Series 4000 genset production vs 2024 | 2025-26 | trade, unverified |
| **Vertiv** | Switchgear/busway/IMS capacity up >100% (11/21-1/24), "further doubling capacity with expansions through the end of 2025" (SC, Mexico, Slovakia, UAE, Ireland, N. Ireland) | 2024-01-16 | primary (company PR) |
| **Eaton** | ~$1.5B incremental capacity (transformers, switchgear, distribution); $30M Nebraska switchgear plant (2027); $50M+ Virginia "grid-to-chip" plant | 2025-26 | trade, unverified |
| **Schneider / ABB / Siemens** | Scaling prefabricated eHouse/skid/modular power and US switchgear output; no specific 2026 plant figures found | — | primary product pages / trade |
| **Fidelity Manufacturing** (private enclosure maker) | Grew from 40 to 500+ employees in under a decade, building sub-bases and enclosures for CAT, Cummins, Rehlko, mtu and Generac engines | — | trade, unverified |
| **IES itself** | ~1M sq ft added in 12 months (Manitowoc 9/25, Gulf Island 1/26, Abilene 4/26) | 2025-26 | primary |

**Lead times:**
- Switchgear averages ~44 weeks. Standard switchboards run ~52 weeks, power-circuit-breaker switchboards 84+ weeks, and data-center-spec medium-voltage gear 2-3 years (Wood Mackenzie via trade aggregators, unverified).
- Packaged gensets run 50-60 weeks at Generac and ~18 months for Cummins high-horsepower units.
- Distribution transformers are back to ~30 weeks from 100+ in 2023. Large power transformers are still 128-160+ weeks.
- Wood Mackenzie sees the generator step-up transformer supply gap falling **below 10% by 2030.**

**When does supply catch up for IES's products?**
- The binding constraints today are engines, medium-voltage gear and large transformers, all high-barrier. **The enclosure is the low-barrier part:** steel fabrication, painting, acoustic treatment, UL integration.
- Distribution transformers have already normalized (100+ weeks to ~30).
- Generac buying Enercon shows the engine OEMs want to own the enclosure margin.
- As genset output ramps 30-100% through 2026-27, enclosure demand rises with it. So supply catch-up hits pricing before volume.

**My estimate:** enclosure pricing normalizes over **FY27-FY29.** Infrastructure operating margin drifts from ~24% toward **~15-17%** (base) or **~12-13%** (bear, back to FY23's 13.4% with the 25% gross margin of a non-scarce market). Per the sensitivity grid, that alone costs ~$15-20/share against holding 24%. It isn't the thesis-breaker; **the multiple is.**

### R2.5 Red team: the strongest bear work, steelmanned
**What exists:**
- No dedicated short report or sell-side bear initiation on IESC turned up.
- GuruFocus's model flags IESC as **~167-179% above its "GF Value" (~$260 pre-split, ~$130 post-split)**. It cites insider selling of **$146.5M with zero buys** and a P/E of 38.7x against a **5-year median of 19.6x** (scraped; directionally consistent with my Form 4 sum of ~$200M).
- Short interest is **1.2M shares, 6.9% of float, 4.1 days to cover** (MarketBeat 9/15/26), down 1.7% from 8/31.
- On the bull side, Seeking Alpha's quant rating is reportedly "Strong Buy" (via search summary; unverified).
- Sell-side coverage is ~1 analyst.

**Steelman, adding round-2 evidence to the round-1 short case:**
"You're paying 26x forward for a business whose margin is a scarcity rent:
- **Management says 'improved pricing' out loud, while adding a million square feet of the same capacity.**
- Q3's margin jump came from short-duration C&I jobs and a record quarter that a 30.5% C&I gross margin won't repeat. For six quarters before that, margins sat flat at 11-12.6%.
- A third of the operating cash flow is customer prepayments.
- Part of SG&A is a derivative on the stock price.
- The CEO's 'organic first' line lasted seven days before a $685M bet on a 4.6%-margin steel fabricator with 60% of its backlog in five jobs.
- The controlling holder can dump registered shares off a resale shelf at will, and has been selling every rally.
- No earnings calls I could find, one analyst, and 47% float.

When the data-center cycle digests, IESC doesn't fall to peer multiples; it falls *through* them, because its premium is built on the margin that disappears first."

**Where the steelman is weak:**
- Hyperscaler 2027 capex expectations are still rising (secondary sources).
- RPO is $2.8B of enforceable work.
- The balance sheet is net cash before DBM and ~0.3x levered after.
- Gendell has a 6-year record of buying distress well.

The bear case is about **price and duration**, not solvency or fraud. I found no accounting red flags. IES's $310M stock book doesn't overlap Tontine's, and the related-party footprint is a ~$104k/yr sublease.

**Does $215-225 still hold?** **No.** After round 2, $215-225 is approximately **fair value**, with no margin of safety. **Revised buy price: $180-190.** I'd start a small position no higher than ~$215 only if Q4 shows backlog growing, Communications margin holding above 16% and Infrastructure gross margin above 30%. I'd go full size only at $180-190.

### R2 — Where I'm still uncertain
- **Earnings-call transcripts were not obtained.** Whether IES hosts calls is unverified, and the IR site was unreachable. Management language comes from 10-Q/10-K MD&A and releases only.
- **DBM normalized EBITDA ($90-100M) is a judgment call.** FY21-23 adj. EBITDA wasn't collected, and FY20-21 revenue is derived by subtraction. DBM's pre-2022 project history is unexamined.
- **The 338(h)(10) shield PV (~$70-90M) is my estimate.** The purchase-price allocation isn't public.
- **The Wells Fargo facility size and rate are unknown.** I modeled $300M at 6.5%.
- **The model is mine, not a peer-reviewed build.** The most sensitive inputs are the growth-fade duration and the WACC (9% vs 10% moves base intrinsic value ~$26-40/share). FY26 Q4 is estimated.
- **Most channel-check facts are trade or secondary.** Cummins, mtu, Eaton and Wood Mackenzie lead times come via aggregators. Only the Generac/Enercon and Vertiv releases were read at source.
- **I haven't verified which Infrastructure line Gulf Island is booked in.** That affects the organic Custom Engineered Solutions growth estimate.

### R2 — Sources added (accessed 2026-10-04)
25. **IES–DBM Transaction Agreement (8-K Ex. 2.1).** https://www.sec.gov/Archives/edgar/data/1048268/000149315226036976/ex2-1.htm — Purchase Price / Indebtedness / Target Working Capital ($58M) definitions, 338 elections, R&W insurance. Tier: primary.
26. **INNOVATE 10-K FY2025.** https://www.sec.gov/Archives/edgar/data/1006837/000100683726000014/vate-20251231.htm — DBM CY24-25 P&L, end-market mix, backlog concentration 66.0%, debt $87.7M. Tier: primary.
27. **INNOVATE 10-K FY2023.** https://www.sec.gov/Archives/edgar/data/1006837/000100683724000023/vate-20231231.htm — DBM CY22-23 P&L and mix. Tier: primary.
28. **INNOVATE 10-K FY2021.** https://www.sec.gov/Archives/edgar/data/1006837/000100683722000015/hchc-20211231.htm — Infrastructure op. income CY20-21, Banker Steel acquisition. Tier: primary.
29. **INNOVATE 10-Q Q2 2026.** https://www.sec.gov/Archives/edgar/data/1006837/000100683726000063/vate-20260630.htm — DBM H1-26 P&L, estimate-change language, backlog concentration 59.8%, GrayWolf Modular. Tier: primary.
30. **IES 10-Qs and 10-Ks, 6/2024 through 6/2026 (9 filings).** https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001048268&type=10-Q — segment MD&A language, Infrastructure gross-margin path, cash-settled SBC ($11.4M vs $2.7M), Tontine resale-shelf disclosure, absence of guidance. Tier: primary.
31. **Schuff stockholder litigation stipulation (Del. Ch.).** https://www.shareholderforum.com/shfk/Library/20191115_DelCh-Schuff-Stipulation.pdf — DBM minority-litigation history. Tier: primary (court document via library).
32. **Generac–Enercon release (2026-02-19).** https://www.prnewswire.com/news-releases/generac-signs-agreement-to-acquire-enercon-accelerating-growth-in-data-center-and-switchgear-markets-302692333.html — enclosure/switchgear competitor consolidation. Tier: primary.
33. **Vertiv capacity release (2024-01-16).** https://www.vertiv.com/en-in/about/news-and-events/news-releases/vertiv-projects-doubling-of-global-manufacturing-capacity-for-switchgear-busway-and-integrated-modular-solutions-to-support-increased-demand/ — IMS/switchgear capacity doubling. Tier: primary.
34. **Lead-time and capacity aggregators.** https://usevawn.com/resources/electrical-equipment-lead-times/ ; https://syaala.com/blog/transformer-lead-times-2026 ; https://www.datacenterdynamics.com/en/news/generac-acquires-switchgear-maker-enercon/ ; https://enkiai.com/data-center/800v-dc-architecture-nvidia-ai/ ; https://www.mordorintelligence.com/industry-reports/data-center-generator-market — switchgear/transformer/genset lead times, Cummins/mtu/Eaton expansions. Tier: trade/scraped, unverified.
35. **MarketBeat IESC short interest.** https://www.marketbeat.com/stocks/NASDAQ/IESC/short-interest/ — 1.21M shares, 6.94% of float, 4.1 days, as of 9/15/26. Tier: scraped.
36. **GuruFocus IESC valuation notes.** https://www.gurufocus.com/news/8978819/ies-holdings-inc-iesc-shares-fall-57-gf-value-says-still-overvalued — GF Value, insider selling $146.5M, 5-yr median P/E 19.6x. Tier: scraped.

---

## Round 1 (original, 2026-10-04 afternoon; valuation and buy price SUPERSEDED by Round 2 above)

No VERIFY line: nothing here is high-conviction. If Kenneth wants to size a position at the buy price later, run `verify-claims` on three claims first: (1) DBM's LTM adj. EBITDA of ~$123M and the 5.6x deal multiple; (2) the 92% data-center profit concentration; (3) Tontine's ~52% stake and its selling pattern.

## Verdict (10 lines)
1. **Verdict: watchlist, not a buy at $339.34** (close 2026-10-02). Lane 3. Conviction: research-deeper. It fails the margin-of-safety test, not the quality test.
2. **Fair value:** bear ~$140 / base ~$300 / bull ~$465 per post-split share. Probability-weighted (25/50/25): **~$300, about 11% below the current price.**
3. **Buy price: $215-225.** That's a ~25-30% margin of safety on base value, or about 16-17x FY27E EPS. The stock was last there in April 2026.
4. **Thesis 1, the operator:** operating margin went from 2.6% (FY22) to 11.4% (FY25) to 14.4% (Q3 FY26). TTM ROIC is about 47% (my calculation), there is zero debt, and FCF compounded from -$13M in FY22 to about $417M TTM (adjusted, see section 2).
5. **Thesis 2, the capital allocator:** Gendell buys distressed capacity cheap. DBM Global costs ~$685M all-in, about 5.6x LTM adj. EBITDA, bought from a forced seller (INNOVATE). IES pays partly in its own stock, which trades at ~23x. That multiple arbitrage is real value creation.
6. **Thesis 3, visibility:** backlog is $4.5B (+91% since FY25 year-end) and RPO is $2.8B (+116% YoY). Customer demand is real and contracted for about 12-18 months.
7. **Risk 1, concentration:** Communications, Infrastructure Solutions and C&I all name data centers as their primary growth driver. Together they produced **92% of Q3 segment operating income** (FY22: 19%). This is a data-center capex bet trading as a diversified contractor.
8. **Risk 2, margins are partly cyclical:** Residential margin fell from 9.9% to 3.5% once housing turned. Infrastructure's 23.8% is a scarcity rent that 1M sq ft of new IES capacity (and competitors' capacity) will compete away. Management itself calls Q3 C&I margins (22.5%) a benefit of "large, quick-turning jobs."
9. **Risk 3, the insiders are sellers:** there were **zero open-market insider buys** in 10 months. Tontine sold ~370k pre-split shares ($418 to $764) and the CEO, CFO and directors sold too. Buybacks stopped (only $0.1M in Q3) while management used the stock as acquisition currency at ~$325.
10. **Kill condition (for any future position):** consolidated backlog falls two quarters in a row, OR ex-DBM operating margin drops below 10% for two consecutive quarters, OR Tontine drops below 45% or files a registered secondary. Next test: Q4 FY26 results, expected around late November 2026 (FY25 reported 2025-11-21).

## Restate
Lane 3 single-name initiation on IESC, with a Lane-4 hold-forever test. This is a direct request, not a scheduled sweep. IESC is new to the Berkshire universe: no prior brief, no watchlist line, no ledger entry. All price, valuation, backlog and earnings figures were pulled live on 2026-10-04 from SEC EDGAR (10-K FY25, 10-Qs, 8-Ks, DEF 14A, 13D/A, Form 4s, 13F-HRs), INNOVATE Corp's filings (for DBM) and stockanalysis.com / Yahoo (prices and peer multiples).

**Per-share warning.** IES did a **2-for-1 split, distributed after the close on 2026-08-21.** Every pre-split figure in filings (EPS of $7.57, Form 4 prices of $418-764, the $649.69 DBM share price) must be halved to compare with today's $339.34. I label each figure *pre-split* or *post-split*.

## What changed since last run
- First coverage. No prior IESC record, so there is no delta to report on IESC itself.
- Since the 2026-10-04 founder-owners brief, nothing has changed on other tracked names (WINA, MBGL, LMAT, ITIC, BVXP). This run didn't re-test them.
- Material IESC events in the last 90 days, all primary-sourced:
  - **2026-07-31:** Q3 FY26 results. Revenue +40%, operating income +60%, backlog $4.5B. The 2:1 split was announced the same day.
  - **2026-08-07/10:** definitive agreement to buy DBM Global from INNOVATE for $650M base price (~$685M including the 338(h)(10) payment and minorities). Expected to close in the Dec-26 quarter. HSR is pending and there is no financing condition.
  - **2026-08-21:** split distributed.
  - **Since 2026-06-12, no Tontine Form 4 sales.** The selling paused once DBM talks began; it hasn't ended.

## Lane 1 / Lane 2
Not in scope this run (single-name request).

## Lane 3 — IESC full card

### Ticker / name / exchange / market cap
**IESC — IES Holdings, Inc. — NASDAQ Global Market.** Price $339.34 (close 2026-10-02). There are 39.85M shares post-split (stockanalysis; the 10-Q cover shows 19,924,356 pre-split as of 2026-07-27). That gives a **market cap of ~$13.5B** and an **EV of ~$13.1B**: $13.52B less $77.3M cash and $310.6M marketable securities at 6/30/26, with no debt. The 52-week range is $170.07-$408.26 (Yahoo).

### What it does
IES installs electrical, low-voltage and communications systems inside buildings: data centers, homes (mostly Texas/Sun Belt single-family), and commercial/industrial sites. It also manufactures custom power equipment, mainly generator enclosures and switchgear housings for data centers. It earns a fixed or T&M price per job, and 81% of Q3 revenue was fixed-price (10-Q Q3 FY26).

### 1. Business: segments, FY21 to Q3 FY26
Revenue ($M) and operating margin by segment, from the year-end 8-K press releases (FY22, FY24, FY25) and the Q3 FY26 release. FY21/FY23 comparatives come from the following year's release.

| Segment | FY21 | FY22 | FY23 | FY24 | FY25 | 9M FY26 | Q3 FY26 |
|---|---|---|---|---|---|---|---|
| Communications | 446 / 9.7% | 560 / 3.9% | 601 / 8.6% | 777 / 11.2% | 1,141 / 14.6% | 1,173 / 17.2% | 453 / **18.5%** |
| Residential | 687 / 5.9% | 1,131 / 5.2% | 1,280 / 6.5% | 1,389 / 9.9% | 1,305 / 8.0% | 896 / 3.5% | 324 / **5.0%** |
| Infrastructure Solutions | 147 / 11.6% | 167 / 2.2% | 217 / 13.4% | 351 / 19.2% | 499 / 23.8% | 557 / 23.5% | 224 / **23.8%** |
| Commercial & Industrial | 256 / 0.2% | 309 / -4.0% | 280 / 6.9%* | 368 / 11.2% | 428 / 11.1% | 463 / 18.5% | 241 / **22.5%** |
| Corporate ($M) | -16.0 | -16.2 | -23.1 | -32.2 | -52.5 | -61.6 | -29.0 |
| **Total** | **1,537 / 5.6%** | **2,167 / 2.6%** | **2,377 / 6.7%** | **2,884 / 10.4%** | **3,372 / 11.4%** | **3,088 / 12.6%** | **1,243 / 14.4%** |

*FY23 C&I includes a $13.0M gain on the STR Mechanical sale; ex-gain it was ~2.3%.

**Data-center exposure.** IES does not disclose a data-center revenue percentage (I searched the FY25 10-K and the Q3 10-Q). What the filings do say:
- **Communications:** data centers are "the primary driver" of the +51% Q3 growth.
- **Infrastructure Solutions:** Custom Engineered Solutions (generator enclosures etc.) grew from $105.8M to $179.5M in Q3 (+70%), "primarily in the data center end market." Industrial Services was $44.6M.
- **C&I:** +109% in Q3, "driven by an expansion of our capabilities in the data center end market."

The three segments together were 70% of Q3 revenue and **92% of Q3 segment operating income** ($191.2M of $207.5M), up from 19% in FY22 and 59% in FY24. The true data-center share of revenue is lower than 70% because distribution centers, high-tech manufacturing and industrial work sit inside those segments. **The exact share is unknown and needs work.**

**Residential and housing sensitivity.** Q3 Residential revenue was $324.1M (-6% YoY): single-family electrical -12%, single-family plumbing/HVAC +13%, multi-family -14%. Operating income halved ($33.4M to $16.3M) because IES could not pass material cost increases through in a soft market. One Residential customer was 12.0% of consolidated revenue in FY24 and FY23 (10-K FY25; unnamed, very likely a national homebuilder, unverified). Macro: August 2026 starts were 1.275M SAAR (-1.2% YoY). Single-family was 918k (+7.6% MoM, +5.2% YoY) and multi-family -14.6% YoY (Census, via FT Portfolios). Management says multi-family backlog has started growing again "which should benefit us in fiscal 2027."

**Backlog and RPO ($M), from the Q3 FY26 press release table:**

| | RPO 6/30/26 | Backlog 6/30/26 | Backlog 9/30/25 | Backlog 6/30/25 |
|---|---|---|---|---|
| Communications | 1,329 | 1,612 | 756 | 693 |
| Residential | 278 | 382 | 374 | 358 |
| Infrastructure Solutions | 356 | 1,129 | 619 | 593 |
| C&I | 839 | 1,402 | 625 | 424 |
| **Total** | **2,802** | **4,525** | **2,374** | **2,067** |

RPO history: $713M (9/21), $967M (9/22), $1,143M (9/23), $1,176M (9/24), $1,687M (9/25), $2,802M (6/26). **Caution: $1.72B of the $4.5B backlog (38%) is LOIs and signed agreements that IES "does not have a legal right to enforce."** For Infrastructure Solutions, 69% of backlog is unenforceable ($774M of $1,129M). RPO is the number to underwrite.

### 2. Financials (primary filings; FY ends Sept 30)

| $M | FY21 | FY22 | FY23 | FY24 | FY25 | TTM 6/26 |
|---|---|---|---|---|---|---|
| Revenue | 1,537 | 2,167 | 2,377 | 2,884 | 3,372 | 3,986 |
| Gross profit | (n/c) | (n/c) | (n/c) | 697 (24.2%) | 859 (25.5%) | 1,035 (26.0%) |
| Operating income | 85.6 | 56.0 | 159.8 | 300.9 | 383.5 | 492.8 |
| Adj. EBITDA | 109.0 | 79.9 | 171.6 | 330.1 | 437.5 | 568.6 |
| Net income to IES | 66.7 | 34.8 | 108.3 | 219.1 | 306.0 | 456.1 |
| Adj. diluted EPS (pre-split) | (n/c) | (n/c) | 4.71 | 9.62 | 13.66 | 18.33 |
| CFO, as reported | 37.9 | 16.3 | 153.9 | 234.4 | 286.1 | 371.4 |
| **FCF, adjusted** (CFO + trading-securities buys - capex) | 30.5 | -13.0 | 136.2 | 222.4 | 280.9 | **~416.7** |
| Capex | 7.4 | 29.3 | 17.7 | 45.2 | 67.3 | 142.9 |
| Buybacks | 7.0 | 18.6 | 8.3 | 44.0 | 41.6 | ~19.6 |
| Acquisitions (cash) | 92.5 | 0 | 0 | 67.0 | 52.4 (+44.9 Jett, +40.0 Edmonson NCI) | 143.1 (Gulf Island) + 19.5 (Abilene assets) |
| Diluted shares (M, pre-split) | (n/c) | (n/c) | 20.41 | 20.42 | 20.18 | 20.20 |

Sources: FY press releases (8-K Ex. 99.1, 2022-12-06 / 2024-11-22 / 2025-11-21), Q3 FY26 release (2026-07-31) and XBRL companyfacts. (n/c) means not collected this pass. TTM = Q4 FY25 plus 9M FY26.

**Three accounting points a buyer must understand:**
1. **Securities purchases flow through operating cash flow.** IES classifies trading-securities purchases inside CFO: -$153.9M in 9M FY26 and -$62.1M in FY25. Reported FCF therefore understates the business's FCF. stockanalysis shows P/FCF of 59x; on adjusted FCF it is ~32x (3.1% yield). I add those purchases back.
2. **9M FY26 FCF is flattered by customer prepayments.** Billings in excess of costs rose +$179.8M, against -$4.2M the year before. That is working-capital float from data-center customers, and it reverses when growth slows. On normalized conversion (~90% of net income, the FY25 level) TTM FCF is closer to **$330-350M** (my estimate).
3. **GAAP EPS includes investment gains.** 9M FY26 GAAP EPS includes $80.4M of marketable-securities gains plus $4.2M of equity-method income. The adjusted EPS the company reports strips these out. **Use adjusted EPS, not GAAP**: GAAP P/E of 30x flatters the stock versus adjusted P/E of 37x.

**ROIC.** TTM NOPAT is ~$370M (EBIT $492.8M at a 25% tax rate). Invested capital is ~$782M: equity $1,229M plus NCI $5M, less cash $77M, securities $311M and investments $64M. **ROIC is ~47%** (my calculation). stockanalysis reports 41% and ROE 44.5%. Either way it is exceptional for a contractor, partly because the asset-light installation segments need little capital.

**Net cash.** At 6/30/26: $77.3M cash, $310.6M securities, $0 debt, and $287.8M undrawn on a $300M revolver maturing 2030-01-21. Pro forma for DBM (~$545M cash out) and assuming Q4 FCF of ~$100M (my estimate), **net debt after close is roughly $50-150M, under 0.2x EBITDA.** The new Wells Fargo facility size and terms are **unknown.**

**Share count.** Diluted shares fell from 20.41M (FY23) to 20.20M pre-split, so the buyback largely offset SBC. The DBM deal issues 215,487 pre-split shares (430,974 post-split, ~1.1% dilution). The $200M authorization (2024-07-31) had ~$80-110M remaining as of 6/30/26 (my inference from cumulative buybacks; the exact remainder is **unknown**).

**The $311M stock portfolio.** IES runs a concentrated equity book inside the company. The 6/30/26 13F-HR (filed by IES itself) shows: CECO $56.6M, Ranger Energy $33.3M, American Tower $28.2M, Belden $21.0M, Devon $20.7M, Manitowoc $20.6M, Quanex $20.1M, Mistras $19.6M, Methode $16.4M, plus 8 smaller names. **None of the 17 names appear in Tontine's own 6/30/26 13F**, so I find no evidence of co-investment or front-running. Still, it is a hedge fund bolted onto a contractor. It adds earnings noise (a 10% move is $31M pretax) and is an unusual use of minority shareholders' capital.

### 3. Moat: is the margin step-up structural or cyclical?
**My call: about half structural, half cyclical. Through-cycle operating margin is ~9-11%, not 14%.**

The structural half (survives a downturn):
- **Operational discipline under Gendell (CEO 10/2020 to 6/2025).** C&I went from losses (-4.0% in FY22) to double digits, STR Mechanical was sold, corporate costs are run tight, and project selection is disciplined. IES had **no large project write-downs** in the FY23-FY26 data I reviewed.
- **Mix shift.** Communications plus Infrastructure Solutions went from 34% of revenue (FY22-23) to 54-56% (FY26). Both segments earn more than Residential in any year.
- **A non-union, capital-rich competitor in fragmented markets.** Only <30 of 10,283 employees are under CBAs (10-K FY25). IES's own description of its competition: "small, privately owned contractors who generally have limited access to capital." Bonding capacity and balance sheet win large data-center jobs that small contractors can't bond.
- **Customer stickiness in Communications.** Hyperscale and colo customers re-hire contractors who hit schedules ("our customers continue to engage us for larger and more complex projects"). The moat is execution reputation plus trained crews. That is real but copyable over 2-3 years by EME, Rosendin, Cupertino Electric and the like.

The cyclical half (mean-reverts):
- **Residential proved it.** Margin went 9.9% (FY24) to 3.5% (9M FY26) once housing softened and pricing power vanished. The FY23-24 pricing gains were cyclical.
- **Infrastructure Solutions' ~24% is a scarcity rent.** Generator-enclosure demand outran industry capacity. IES itself added ~1M sq ft (Gulf Island 1/26, Abilene 4/26, Manitowoc 9/25), and every competitor is adding capacity. When supply catches up, pricing normalizes. FY22 margin was 2.2%; FY21 was 11.6%.
- **C&I Q3 (22.5%) is explicitly flagged as non-recurring.** Management cites "certain large, quick-turning jobs that we executed at favorable margins."
- **Corporate costs went from -$16M to ~-$116M annualized (Q3 x4).** That reflects growth investment and a heavier corporate layer, a fixed cost that turns into operating leverage in reverse in a downturn.

**Labor constraints.** Electricians are the binding constraint industry-wide. That supports pricing today and caps growth. IES says it is "actively working to train additional teams to serve the data center end market." Specific labor-cost and wage-inflation data: **unknown, needs work.**

**Competitive set.** National: EME, MYRG, PRIM, MTZ, DY, STRL (E-Infrastructure). Private: Rosendin, Cupertino Electric, Faith Technologies, Bergelectric. Enclosures and power products: Vertiv, Schneider, Eaton and numerous fabricators. IES has no technology moat in any of these. **Moat grade: narrow.** It rests on execution culture plus balance sheet plus an owner's capital allocation, not a structural barrier.

### 4. Ownership and governance
- **Tontine / Jeffrey Gendell: ~52%** (10-Q Q3 FY26, citing a 2026-06-16 Form 4). The 13D/A No. 32 (2026-01-09) showed 10,595,320 pre-split shares (53.2%). The latest Form 4 shows 10,406,559 pre-split, or ~20.8M post-split. IESC is ~67% of Tontine's reported $11.3B 13F book (6/30/26: $7.56B of $11.32B). Gendell's net worth is overwhelmingly this stock. **That is alignment, and also a reason he will keep trimming.**
- **Tontine's selling, from the Form 4s (pre-split prices):** 182,094 shares in Dec 2025 at $418-480; ~9,000 in Feb 2026 at $520-533; ~170,000 in May-Jun 2026 at $670-765. In total **370,855 pre-split shares (~3.5% of the stake) for $213.0M** (corrected by fact-check; originally "~370k / ~$200M"). The pattern is a steady, price-sensitive trim into strength. No sales since 2026-06-12.
- **Other insiders (2025-11 to 2026-10):** CEO Simmes sold **22,000** pre-split shares (**$11.2M**) at $400-662 and still holds 86.6k pre-split. The CFO sold 8k at $411-663. Director Cleveland sold **25,000 ($15.9M)** at $500-763. Director Koshkin sold **5,000 ($2.3M)** in 12/2025 (originally omitted). Director David Gendell (Jeffrey's brother) sold 17.9k at $452. GC Newman and CTO Allen made small sales. **Open-market purchases: zero.** Director grants are small quarterly phantom units.
- **Float and liquidity.** Free float is ~18.6M post-split shares (stockanalysis), about 47%. Fidelity holds ~10.4% (2,066,431 pre-split, 13G/A 2025-11-05, per the DEF 14A). 20-day average volume is ~250k shares, or ~$85M/day. Fine for Kenneth's size; a constraint for large institutions.
- **Controlled-company risk.** Tontine can elect the board and block or approve any change of control. A Tontine sale of control would trigger change-of-control clauses in the credit agreement, the surety bonding agreements and the executive severance plan (10-Q risk factor). There is no formal executive stock-ownership guideline (DEF 14A 2026). IES has a **universal primary shelf (S-3ASR, 2026-07-02) with no takedown yet.** DBM's sellers get registration rights after the FY26 10-K.
- **Related-party items (DEF 14A 2026).** There is a Greenwich office sublease from Tontine Associates at ~$8.8k/month (~$104k in FY25), with the term ending September 2026. It is immaterial. Whether it was renewed is **unknown**. Separately, IES paid $44.9M for an interest in Jett Texas Company LLC, which financed the CB&I storage-solutions acquisition. Whether Tontine or Gendell co-invested in Jett is **unknown and worth checking**: the proxy doesn't list it as a related-party transaction.
- **CEO track record.** Matt Simmes, 50, has been CEO since 2025-07-01 and spent 30 years at the company. He ran IES Communications 2017-2021, the segment that became the crown jewel, then served as COO from 12/2021. Gendell (Executive Chairman, CEO 2020-2025) remains the capital allocator. The proxy's pay-versus-performance table shows $100 invested at FY20 end grew to **$1,931 by FY25 end, versus $1,140 for the peer group.**
- **Capital-allocation tell.** In Q3 FY26 IES spent $0.1M on buybacks, $70.4M (net) on other companies' stocks, $52.6M on tax credits and $19.5M on the Abilene assets, then agreed to issue stock at $324.85 post-split for DBM. **Management is treating its own stock as currency, not as a bargain.** Gendell is a disciplined buyer; when he stops buying his own stock and starts selling it, that is information.

### 5. Valuation
**Current (TTM to 6/30/26, price $339.34):**
- EV / TTM adj. EBITDA: **23.1x** (stockanalysis: 24.0x).
- EV / TTM EBIT: 26.7x.
- P/E on TTM adj. EPS ($9.17 post-split): **37.0x**. On GAAP ($11.26, inflated by securities gains): 30.1x.
- Forward P/E: **27.0x** (stockanalysis; implies ~$12.58 FY27 EPS from very thin coverage).
- FCF yield: **3.1%** on adjusted TTM FCF, ~2.5% on normalized FCF. Reported FCF gives 1.7%.

**IESC's own history (EV / adj. EBITDA at fiscal year-end, my calculation from Sept closes and filed EBITDA):** FY21 ~8.8x, FY22 ~8.0x, FY23 ~7.8x, FY24 ~11.9x, FY25 ~17.8x, **today ~23x.** Shareholders got roughly 5x from EBITDA growth and 3x from multiple expansion. The second factor doesn't repeat.

**Peers (stockanalysis, 2026-10-02 close):**

| | Price | Mkt cap | EV/EBITDA | Trailing P/E | Fwd P/E | FCF yield | Op margin | ROIC |
|---|---|---|---|---|---|---|---|---|
| **IESC** | 339.34 | $13.5B | **24.0x** | 30.2x | 27.0x | 1.7% (adj. ~3.1%) | 12.4% TTM | 41% |
| STRL | 533.42 | $16.3B | 22.7x | 38.5x | 23.8x | 3.0% | 18.1% | 42% |
| EME | 786.61 | $34.7B | 17.2x | 24.5x | 22.6x | 3.4% | 9.6% | 37% |
| MYRG | 304.77 | $4.8B | 16.1x | 28.9x | 23.5x | 4.1% | 5.5% | 26% |
| PRIM | 79.08 | $4.3B | 16.5x | 30.8x | 19.9x | 2.1% | 3.0% | 7% |
| MTZ | 215.93 | $17.1B | 15.3x | 34.4x | 19.9x | 1.4% | 5.3% | 11% |
| DY | 273.75 | $8.3B | 11.8x | 24.9x | 14.9x | 5.7% | 8.1% | 10% |

**IESC is the most expensive name in the set on EV/EBITDA**, at a premium even to STRL. The peer group has already de-rated hard: STRL is -47%, MTZ -51%, DY -52% and PRIM -62% from 52-week highs (Yahoo). The August trigger was STRL's margin compression in data-center work and concerns about concentration in mega projects (trade press, see sources). IESC is only -17% from its high. **It hasn't taken the sector de-rating yet.** That gap is either justified by IESC's superior margin and ROIC, or it is the trade.

**Scenarios (fair value today on FY27E, Oct-26 to Sep-27; ~40.3M post-split shares including DBM issuance; DBM closes ~Jan 2027, 3 quarters consolidated). All my assumptions; hand to kenny for a real model.**

| | Bear | Base | Bull |
|---|---|---|---|
| Organic revenue FY27 (FY26E ~$4.36B) | ~$4.3B, flat. DC digestion, Residential flat | ~$5.0B, +15%. RPO converts | ~$5.7B, +30%. Backlog converts fully |
| Organic op margin | 10.0%. Infra and C&I normalize | 13.0% | 14.5%. Q3 run-rate holds |
| DBM EBIT (3Q) | ~$60M. Margin reverts toward FY25's 7.5% EBITDA | ~$80M | ~$90M |
| Interest on acquisition debt | -$20M | -$20M | -$20M |
| EPS FY27E (25% tax) | ~$8.75 | ~$13.0 | ~$16.6 |
| Multiple | 16x P/E. The de-rated peer median | 23x. In line with EME/STRL forward | 28x. Sustained premium |
| **Value per share** | **~$140** | **~$300** | **~$465** |
| Cross-check (EV/EBITDA) | ~9x on ~$600M | ~15x on ~$860M, less ~$250M net debt = ~$314 | ~17x on ~$1.05B |

**Probability-weighted at 25/50/25: ~$300. Today's $339 is ~11% above it. Margin of safety: none, negative.** At $339 you're paying for the bull case at roughly 2:1 against its odds. **Buy price: $215-225** (~30% below base value, ~16.5x base FY27 EPS, about where EME has traded through-cycle).

### 6. The bear case, as a short-seller would write it
"IESC is a cyclical subcontractor wearing a compounder's multiple. **Ninety-two percent of segment profit now comes from three segments riding one theme, data-center construction**, and the company won't tell you the exact exposure. The margin expansion didn't come from a moat; it came from scarcity. Generator enclosures earn 24% because nobody could build them fast enough. IES just added a million square feet of capacity, and so did everybody else. Look at Residential to see what happens to IES margins when demand softens: 9.9% to 3.5% in six quarters. C&I's 22.5% quarter was 'quick-turning jobs,' management's own words.

The cash flow is flattered by $180M of customer prepayments that reverse the moment hyperscalers digest. The backlog headline is 38% unenforceable LOIs. The controlling shareholder, who knows this business better than anyone, has been selling every rally from $418 to $765, as have the CEO, CFO and directors, with zero buys. Management stopped buying back stock and started using it as currency. They're telling you it's fully valued.

Meanwhile the company runs a $311M stock-picking book inside a contracting business. It just bought a lower-margin, fixed-price structural-steel business ($1.3B revenue, 7.5% EBITDA margin as recently as Q4 2025) that will dilute group margins. With only ~47% float and no real sell-side, there is nobody to catch the stock when the data-center cycle turns. Peers have already fallen 45-60%. IESC is next."

**What the short gets wrong (my rebuttal):** hyperscaler capex guidance is still rising into 2027. 2026 guidance from the big four is ~$725B, and analysts project 2027 above $1T (secondary sources, unverified). RPO is $2.8B of enforceable work. The balance sheet means a downturn wouldn't threaten solvency. And the DBM price (5.6x) is the cheap part of the story, not the expensive part. **The bear case is about price and duration, not survival.** That's why the verdict is "watchlist at a lower price," not "avoid."

### 7. Kill conditions, what to watch, verdict
**Kill conditions (any one breaks the thesis for a future position):**
1. **Demand rollover:** consolidated backlog (or RPO) declines QoQ for two consecutive quarters, or Communications plus Infrastructure Solutions backlog falls below $2.0B (it is $2.74B now).
2. **Margin mean-reversion:** ex-DBM operating margin below 10% for two consecutive quarters, or Infrastructure Solutions below 15%.
3. **Control change:** Tontine below 45%, a registered secondary or block sale of Tontine shares, or any new related-party transaction between IES and Tontine/Gendell affiliates beyond the office sublease.
4. **DBM:** a cost-to-complete charge, or structural-segment EBITDA margin below 6%, within four quarters of closing.

**Watch at Q4 FY26 (10-K and release expected around late November 2026):**
- Backlog versus $4.5B, and whether LOIs convert to RPO.
- Communications margin holding above 16%.
- C&I normalizing from 22.5% (expected).
- Infrastructure margin dilution as Gulf Island and Abilene ramp.
- Whether Residential is bottoming (multi-family backlog).
- DBM close timing and Wells Fargo facility terms.
- Any new 10-K disclosure of data-center share or customer concentration.
- Buyback activity (a resumed buyback below $250 would be a positive tell).
- New Form 4s or a 13D/A from Tontine.

**Verdict:**
- **Lane:** 3.
- **Action at $339.34:** watchlist, not buy. Pass at today's price.
- **Conviction:** research-deeper. It earns full-card status on quality but not high-conviction on price.
- **Buy price:** $215-225, conditional on the kill conditions being clear at that time.
- **Hold-forever verdict:** **multi-year hold candidate at the right price, not forever-hold.** It fails the 10-year "market closed" test on two counts. The moat is narrow (execution, not structure), and the earnings are levered to one capex cycle. A Gendell succession question also sits behind it: he's the allocator, and Tontine will keep trimming.

## Lane 4 — Lifetime portfolio moves
- **No ledger entry.** IESC does not qualify for the forever basket at any price under the current evidence, because the moat is narrow and the earnings are cyclically concentrated. If bought at $215-225, it would be tracked as a multi-year Lane-3 hold. It would be reconsidered for Lane 4 only after a full data-center digestion cycle shows through-cycle margins of 10% or more.
- No changes to existing ledger names this run.

## The one move this week
**Don't buy. Set the alert and hand the model to kenny.**

Concrete next steps:
1. **kenny dispatch:** a three-statement FY27-FY29 model with DBM consolidated from Q2 FY27, plus a reverse DCF at $339 (what growth and margin are implied?). The inputs are the tables above. Key sensitivities are the organic margin (10-14.5%) and the exit multiple (15-25x).
2. **Price alert at $225 (post-split).**
3. **Read when it lands:** the FY26 10-K (late November). Check for data-center disclosure, the customer-concentration footnote, the Jett Texas related-party question and the DBM financing terms.
4. **Read INNOVATE's DBM information statement** (to be filed by INNOVATE under the deal terms). It should carry DBM's audited financials, debt and contract mix.

Cheap way to stay close: re-test at the Q4 print. If the price is in the $215-225 band and backlog is intact, upgrade to high-conviction and run `verify-claims`.

## Where I'm uncertain
- **Data-center share of revenue: unknown.** The 70% revenue / 92% profit figures are an upper bound built from segments that cite data centers as the primary driver, not a disclosed number.
- **DBM LTM adj. EBITDA of ~$123M is my construction:** FY25 $87.5M less H1-25 $36.0M, plus H1-26 $71.7M, from INNOVATE's 8-K press releases (2026-03-26, 2026-08-06). Single issuer source, non-GAAP. Q2-26 EBITDA was helped by favorable cost-to-complete estimate changes. Whether the $650M is cash-free/debt-free is **unverified**. DBM debt and capital leases at close are **unknown.**
- **FY27 scenarios are my assumptions,** not management guidance. IES gives no formal guidance in the materials I read. The forward P/E (27.0x) comes from stockanalysis on thin coverage (search shows ~1 analyst, "Hold," pre-split PT $700, i.e. ~$350 post-split; single scraped source, unverified).
- **Normalized FCF of $330-350M is my estimate.** It strips the 9M customer-prepayment swing at ~90% conversion.
- **ROIC of ~47% is my calculation** (25% tax, invested capital net of cash/securities/investments). stockanalysis shows 41%. The definitions differ.
- **Hyperscaler capex figures** ($725B for 2026, above $1T for 2027) come from secondary aggregators. Unverified; context only.
- **The cause of the peer sell-off** (STRL margin and concentration in August, PRIM's May collapse) comes from trade press. PRIM's specific cause wasn't investigated.
- **Tontine's ~370k pre-split shares sold** is my sum of Form 4 lines (Dec-25 to Jun-26). The May-June total is approximate.
- **Gross margin FY21-FY23** and adj. EPS FY21-FY22 were not collected this pass.
- **Labor:** no wage or labor-cost data gathered. Circle-of-competence caveat: I can't independently judge enclosure-capacity supply and demand. That is the single biggest swing factor and needs industry-channel work (Vertiv/Eaton commentary, enclosure lead times).

## Sources
Accessed 2026-10-04.
1. **IES Q3 FY26 press release (8-K Ex. 99.1, 2026-07-31).** https://www.sec.gov/Archives/edgar/data/1048268/000104826826000131/q32026pressrelease-june.htm — segments, backlog/RPO, cash flow, adj. EBITDA, split. Tier: primary (filing).
2. **IES 8-K 2026-07-31 (split).** https://www.sec.gov/Archives/edgar/data/1048268/000104826826000131/iesc-20260731.htm — 2:1 split, record date 8/14, distribution 8/21. Tier: primary.
3. **IES 10-Q Q3 FY26.** https://www.sec.gov/Archives/edgar/data/1048268/000104826826000130/iesc-20260630.htm — shares outstanding, Tontine ~52%, revenue disaggregation, fixed-price mix, revolver, Gulf Island $152.0M, securities risk. Tier: primary.
4. **IES 8-K 2026-08-11 and Ex. 99.1 (DBM Global).** https://www.sec.gov/Archives/edgar/data/1048268/000149315226036976/form8-k.htm and https://www.sec.gov/Archives/edgar/data/1048268/000149315226036976/ex99-1.htm — $650M base, 215,487 shares at $649.69 pre-split, $545M cash plus $140M stock, ~$685M total, outside date 2027-02-08. Tier: primary.
5. **IES FY25 press release (8-K, 2025-11-21).** https://www.sec.gov/Archives/edgar/data/1048268/000104826825000175/q42025pressrelease-sep.htm — FY25/FY24 segments, adj. EPS, cash flow. Tier: primary.
6. **IES FY24 press release (8-K, 2024-11-22).** https://www.sec.gov/Archives/edgar/data/1048268/000104826824000135/q42024pressrelease.htm — FY24/FY23 segments, adj. EBITDA, backlog. Tier: primary.
7. **IES FY22 press release (8-K, 2022-12-06).** https://www.sec.gov/Archives/edgar/data/1048268/000104826822000100/q42022pressrelease.htm — FY22/FY21 segments, adj. EBITDA, cash flow, backlog. Tier: primary.
8. **IES 10-K FY25.** https://www.sec.gov/Archives/edgar/data/1048268/000104826825000174/iesc-20250930.htm — customer concentration, employees/CBAs, competition, Jett Texas. Tier: primary.
9. **IES DEF 14A (2026-01-07).** https://www.sec.gov/Archives/edgar/data/1048268/000104826826000018/iesc-20260107.htm — beneficial ownership, FMR 13G, Tontine sublease, pay-vs-performance TSR, Simmes bio, no ownership guidelines. Tier: primary.
10. **Schedule 13D/A No. 32 and No. 31 (Tontine/Gendell).** https://www.sec.gov/Archives/edgar/data/1048268/000110465926002521/primary_doc.xml and https://www.sec.gov/Archives/edgar/data/1048268/000110465925090877/primary_doc.xml — 53.2% / 54.2%, Dec-2025 sale tables. Tier: primary.
11. **Form 4 filings, IESC insiders, 2025-11-21 to 2026-10-01 (56 filings).** https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001048268&type=4 — all insider transactions above. Tier: primary.
12. **IES 13F-HR, 6/30/26.** https://www.sec.gov/Archives/edgar/data/1048268/000104826826000139/information_table.xml — $310.6M portfolio holdings. Tier: primary.
13. **Jeffrey Gendell 13F-HR, 6/30/26.** https://www.sec.gov/Archives/edgar/data/1056581/000121465926010404/infotable.xml — IESC ~$7.56B of $11.32B; no overlap with IES's book. Tier: primary.
14. **IES S-3ASR (2026-07-02).** https://www.sec.gov/Archives/edgar/data/1048268/000149315226031948/forms-3asr.htm — universal primary shelf. Tier: primary.
15. **INNOVATE Q2 2026 press release (8-K, 2026-08-06).** https://www.sec.gov/Archives/edgar/data/1006837/000100683726000061/exhibit991-q22026pressrele.htm — DBMG Q2 revenue $414.0M, adj. EBITDA $48.7M, H1 $71.7M, backlog $1.9B / $2.7B adjusted. Tier: primary (seller's filing).
16. **INNOVATE Q4 2025 press release (8-K, 2026-03-26).** https://www.sec.gov/Archives/edgar/data/1006837/000100683726000013/ — DBMG FY25 adj. EBITDA $87.5M, Q4 margin 7.5%. Tier: primary.
17. **INNOVATE 8-K (2026-09-02).** https://www.sec.gov/Archives/edgar/data/1006837/000100683726000110/hchc-20260828.htm — MSD credit agreement extended to 2026-12-31 (forced-seller context); the broadcasting sale, not DBM. Tier: primary.
18. **SEC XBRL companyfacts, IESC.** https://data.sec.gov/api/xbrl/companyfacts/CIK0001048268.json — quarterly revenue, EPS, RPO, equity, cash series. Tier: primary.
19. **stockanalysis.com statistics pages (IESC, STRL, EME, PRIM, MTZ, MYRG, DY).** https://stockanalysis.com/stocks/iesc/statistics/ — prices, market caps, EV/EBITDA, P/E, FCF yield, ROIC, float, volume. Tier: scraped.
20. **Yahoo Finance chart API.** https://query1.finance.yahoo.com/v8/finance/chart/IESC — split-adjusted price history, 52-week ranges, peer paths. Tier: scraped.
21. **Census new residential construction, August 2026 (via FT Portfolios).** https://www.census.gov/construction/nrc/pdf/newresconst_202608.pdf ; https://www.ftportfolios.com/Commentary/EconomicResearch/2026/9/17/housing-starts-declined-2.6percent-in-august — starts 1.275M, single-family 918k. Tier: primary/trade.
22. **Sector sell-off context.** https://simplywall.st/stocks/us/capital-goods/nasdaq-strl/sterling-infrastructure/news/sterling-infrastructure-strl-stock-pullback-follows-ai-backl ; https://tickeron.com/blogs/sterling-infrastructure-strl-declines-28-in-30-days-as-valuation-concerns-take-hold-16010/ ; https://news.alphastreet.com/dycom-industries-drops-6-6-amid-sector-wide-selling/amp/ — STRL margin/concentration, sector selling. Tier: trade.
23. **Hyperscaler capex context.** https://datacenterdynamics.com/en/news/moodys-hyperscaler-capex-forecasts-marked-up-by-85bn-to-close-in-on-1trn-by-2027/ ; https://www.fool.com/investing/2026/08/03/microsoft-and-amazon-won-the-ai-spending-week/ — 2026/2027 capex outlook. Tier: trade.
24. **Analyst coverage note.** https://weissratings.com/en/instant-news-alerts/ies-holdings-inc-iesc-down-5-0-time-to-exit (via search summary) — ~1 analyst, Hold, pre-split PT $700. Tier: scraped, unverified.

Brief landed at JARVIS/wiki/raw/agents/berkshire/2026-10-04-iesc-initiation-a-great-operator-priced-for-the-boom.md — ready to /ingest when you want it processed.
