---
agent: mercedes
mode: consultant
query: "For the unsigned commercial-lending client ($35-50k/mo for 50,000 business-needs-capital leads/mo): what do Tri-State lenders/funders pay per lead, can public signals produce the volume, where is the compliance line, and who are lenders #2 and #3?"
date: 2026-11-03
client: Auctus Systems & Ops (Kenneth), re hot-pipeline row 1 (os/auctus/2026-11-01-hot-pipeline.md)
industry: Commercial lenders / business-capital providers (Tri-State NJ/NY/CT)
sub_segment: SBA 7(a) + community-bank business lenders, equipment finance, MCA / revenue-based funders, commercial mortgage brokers
queue_tag: "[rolls 2026-11-01]"
partial: false
---

VERIFY: (1) the Tri-State volume ceiling. The UCC-1 line is a per-capita proxy from Pennsylvania, not a NY/NJ/CT count, and it carries most of the total. (2) Whether per-record pricing keeps Auctus outside "commercial financing broker" status in CT, and under NY's CFDL and pending NJ S1760. That's a counsel question; the definition below is primary, the application is mine. (3) Whether the 12 named firms are what the aggregator listings say they are. Every firm name is aggregator- or self-reported.

> **Use restriction (internal-only):** the $35-50k/mo quote, the ~$0.70-1.00/lead implied price and the client's existence stay out of every prospect-facing sentence, including any pitch to lender #2 or #3. The deal is unsigned and the client is unnamed. Pitching the client's competitors before knowing whether the contract carries exclusivity is a breach risk (inference).

# Commercial lenders, Tri-State: the price holds, but the volume doesn't, and "SEC filings" can be 5% of the product at most

## Executive summary

**Reversal first.** The deal as Kenneth described it is "50,000 business-needs-capital leads a month, sourced from SEC filings + web signals." **SEC Form D can supply no more than 5.4% of that, even nationally**: 32,554 Reg D offerings in 2024 [1] is about 2,713 a month for the entire US, which is 5.4% of 50,000 at 100% capture. Restricted to Tri-State issuers, it's **≤ ~1.9%** (inference, assuming NY/NJ/CT is ≤35% of issuers). **Restricted to NY/NJ/CT, honest capital-need signals produce about 35k gross records a month before dedupe and before a phone match, and roughly 15-18k deliverable** (estimated, below). So 50k a month is a **national-scope data contract**, or it is padded with new-EIN records that aren't "needs capital" leads.

**Price is market-consistent, at the top of the data tier.** At $0.70-1.00 a record, the client is paying 4-6x commodity UCC lists ($175 per 1,000 records = $0.175 [2]). That's below fresh exclusive leads ($15-100) and live transfers ($20-150) [3][4]. The premium only survives if every record is fresh (days, not months), carries a named owner and a direct phone, and is exclusive or semi-exclusive. Without those, the client can buy the same UCC rows for a fifth of the price.

**Compliance line:** sell **data, per record, flat**, and Auctus stays a data vendor. Take a cut per funded deal, or talk to the business about getting financing, and Auctus walks into broker territory. That means NMLS registration in CT [5][6], CFDL broker duties in NY [7], and pending S1760 in NJ [8]. Outreach delivery puts TCPA, TSR and CAN-SPAM liability on Auctus directly.

**Recommendation:** don't sign "50k/mo from SEC + web" as worded. Counter with a written spec: national scope (or Tri-State at ~15k/mo), a UCC-led signal mix with SEC shown as a minor source, per-record pricing with a freshness SLA, and the buyer warranting TCPA/DNC use. Auctus flags wireless numbers on every record.

## Governing question

Should Auctus sign row 1 ($35-50k/mo, 50k leads/mo) on the terms Kenneth quoted, and if not, what spec makes it deliverable and lawful and lets lenders #2 and #3 buy the same product?

## Issue tree (MECE)

1. **Price:** is ~$0.70-1.00/lead what the market pays? **Yes, at the top of the data tier, conditional on freshness + owner phone + exclusivity.**
2. **Volume:** can public signals produce 50k/mo? **Tri-State: no (~15-18k deliverable, estimated). National: yes, UCC-led. SEC share: ≤5.4% national, ≤~1.9% Tri-State.**
3. **Compliance:** where is the line between data-only and outreach? **Data-only + per-record pricing = vendor. Per-funded-deal pay or recipient contact = broker. Outreach = Auctus is the caller/sender.**
4. **Buyers #2/#3:** who else buys this? **Depends.** Per-record buyers are MCA/RBF funders and ISOs. Banks and SBA lenders pay per funded referral, not per lead. Embedded lenders (Square, Shopify, Stripe) buy nothing.

## Findings

### 1. What lenders and funders pay per business-capital lead

Hypothesis: $0.70-1.00 is above market for raw data. **Partly killed:** it's above *commodity* data and inside the band vendors publish for UCC and trigger leads.

| Lead type | Published price | Source (tier) |
|---|---|---|
| Bulk UCC records | $175 / 1,000 = **$0.175/record** | Lead Tycoons pricing page [2] (vendor) |
| UCC / trigger leads | $0.20-0.75 (one guide); $1-5 (another) | [3] (vendor guides, disagree) |
| Aged leads | $0.05-0.50 (one), $0.50-3.00 (another), $0.10-3.50 (Lead Slaps) | [3] (vendor) |
| Fresh applications / exclusive real-time | $15-45; exclusive $40-100 | [3][4] (vendor) |
| Live transfers | $75-150+ (most); $20-40 (Synergy Direct); $55 → $40 at volume | [3] (vendor) |
| SBA 7(a) referral (bank side) | **paid on funded loans, not per lead**; disclosed on SBA Form 159; "up to 2 points" (unverified, from a training-webinar title) | [9][10] (primary form + trade) |

**So what:** the client's ~$0.70-1.00 is a data-tier price for a premium data product. Two buyer economies exist, and they don't mix. **MCA/RBF funders and ISOs** buy records and think in cost per funded deal; one vendor's worked example puts it at $850 (aged) vs $1,450 (exclusive) [3]. **Banks and SBA lenders** pay referral fees at funding through Form 159 [9] and don't buy 50k-row lists (inference, consistent with how Form 159 is structured). That makes the row-1 client almost certainly an MCA/RBF funder, an ISO, or an alt-lender (inference). That matters for both compliance and reputation (section 3).

(inference) Breakeven: at the $42.5k midpoint, the client needs roughly 29-50 funded deals a month off 50k records for the $850-1,450 cost-per-funded-deal yardstick to hold, a **0.06-0.10% record-to-funded rate**. That's the number to ask the client about before signing. It's their unit economics, and it tells you whether month 2 renews.

### 2. Can public signals produce 50k/mo? Monthly-count math

| Signal | National / month | NY+NJ(+CT) / month | Capital-need fit | Source |
|---|---|---|---|---|
| **SEC Form D** (Reg D 504 + 506(b) + 506(c)) | 351 + 28,395 + 3,808 = 32,554 in 2024 → **~2,713** | **≤ ~950** (inference: ≤35% Tri-State share) | Weak for MCA/SBA: these issuers just raised equity, and a large share are pooled funds (inference). Better for venture debt and equipment finance. | SEC Reg D statistics [1] (primary) |
| **UCC-1 filings** | ~210k (estimated, PA per-capita × US) | **~20k (estimated)** | Strongest. A new lien means they just borrowed; MCA-flagged UCCs mean stacking or renewal demand | PA DOS: 98,118 UCC-1/yr [11] (primary, PA only); **no NY or NJ count found** |
| **SBA 7(a) loan data** | 64,096 FY2025 → ~5,340 (single source) | ~500-650 (estimated) | Medium: refinance and second-position signal, low volume | [12] (trade/aggregator); M&T press release [13] |
| **New EIN applications** (Census BFS) | n/a | NY 26,915 (Sep 2026 SA) + NJ 14,249 (Mar 2026 SA) = **~41k**; high-propensity (likely to hire): NY 9,897 (Feb 2026 SA) + NJ 4,051 (May 2026 NSA) = **~14k** | Volume without fit. New entities usually miss MCA time-in-business floors (inference). BFS is an **aggregate statistic, not a list**: named records come from state registries | FRED / Census BFS [14][15] (primary) |
| **Hiring / expansion signals** | not measured this run | not measured | Intent proxy only | none, so marked open |

**Tri-State gross, capital-need signals only:** Form D ≤950 + UCC ~20k + SBA ~600 + high-propensity new entities ~14k ≈ **~35.5k/mo before dedupe** (estimated). Apply a ~50% owner-plus-direct-phone match (inference; bmw's 10-20 HVAC pass found 23/23 main lines and no owner-direct phones in public sources) and **~15-18k/mo is deliverable**. That's 30-36% of 50k.

**SEC-vs-web split, honestly stated:** SEC is ≤5.4% of 50k at full national capture and ≤~1.9% Tri-State. The product is a UCC + registry + enrichment product with an SEC garnish. If the client heard "SEC filings" as the core source, reset that expectation before signing, not after month one.

**Nulls, each with a fallback (les-00005):**
- No NY or NJ annual UCC-1 count is published in anything I reached. Fallback: buy one 1,000-record Tri-State UCC sample ($175 at the Lead Tycoons price [2]). Count rows by filing date to get a real weekly rate, which replaces the PA proxy.
- The CT DOB registered provider/broker list (page dated "as of October 6, 2026") returned **HTTP 404 on the download link** on 11-03 [6]. Fallback: NMLS Consumer Access search, which the DOB page names as the verification route.

**(inference) On "can't be delivered on current hardware":** 50k records/mo is about 1,650/day. At that scale the binding constraints are likely **source access** (UCC bulk data, state registry pulls) and **per-record enrichment cost** (phone append, line-type lookup), not local compute. Check that premise before asking the client for a deposit "to fund compute." If the constraint is actually data licensing, the deposit buys a different thing.

### 3. The compliance line: data-only vs outreach delivery

**Data-only (Auctus sells records; the client contacts businesses):**
- **Broker status turns on what Auctus is paid for.** CT defines a "commercial financing broker" as a person who "for compensation or the expectation of compensation, offers, or offers to obtain, commercial financing for a recipient" [6] (primary). Selling records to a provider at a flat per-record price is not offering financing to a recipient (inference; counsel to confirm). **Pay per funded deal and that reading weakens.** CT requires registration of sales-based-financing brokers and providers through NMLS (P.A. 23-201; sales-based financing ≤$250k; disclosures from 2024-07-01; registration due ~2024-10-01) [5].
- **NY:** the Commercial Finance Disclosure Law (DFS regs adopted 2023-02-01, compliance 2023-08-01) covers sales-based financing and applies to brokers as well as funders. Where a broker is involved, the funder must disclose how and by whom the broker is paid [7]. A bill (S1726/A4918) to cap MCA rates at 25% and add DFS licensing is **pending; passage not confirmed** [7].
- **NJ:** no commercial-financing disclosure law is enacted. **S1760 (2026-27 session) is pending**: APR disclosure for sales-based financing and factoring, separate broker-fee disclosure, exemption for deals >$500k and providers with ≤5 NJ deals/yr [8].
- **If the scope goes national:** Texas HB 700 requires sales-based-financing providers *and brokers* to register with the OCCC by **2026-12-31** [8] (Venable overview, law firm).
- **TCPA still reaches the data.** Autodialed or prerecorded calls and texts to wireless numbers need prior express consent regardless of content, and there's no "existing business relationship" shortcut for cell phones [16] (FCC consumer guidance, primary). Small-business owners' "business" numbers are often cell phones (inference). The FCC's one-to-one consent rule was vacated by the 11th Circuit on 2025-01-24, and the FCC restored the prior written-consent standard on 2025-08-29 [17]. **Product implication:** a wireless/landline flag on every record is both a compliance feature and a reason to pay $0.70 instead of $0.175.
- **TSR B2B exemption narrowed.** Since 2024-05-16, B2B telemarketing must comply with the TSR's misrepresentation prohibitions. Recordkeeping and DNC-fee-access rules still don't apply to B2B calls [18]. **Whether a sole proprietor's cell on the National DNC Registry counts as a "business" number is unresolved in what I read** (unverified; counsel).
- **NY/NJ state DNC statutes:** not verified this run. Treat as open (see Next diligence).

**Outreach delivery (Auctus calls or emails the businesses for the lender):** Auctus becomes the telemarketer and sender. TCPA consent for wireless numbers, TSR misrepresentation rules, and CAN-SPAM's B2B coverage (FTC CAN-SPAM guide; not re-read this run) all attach to Auctus. Talking to a business about getting financing for compensation is the core of the CT broker definition [6]. **Data-only is the clean line. Outreach is a different, licensed business.**

**Reputation, not law:** NY AG's Yellowstone Capital judgment was **$1.065B** (announced 2025-01-22): $534M in debt cancelled, $16.1M paid, ~$514M uncollected. It followed a $77M+ Richmond Capital judgment (2024-02) [19]. The litigation against Delta Bridge Funding, Cloudfund and David Glass continues [19]. If the unnamed client is an MCA funder, **find out who it is before Auctus's name sits next to theirs.** The hot-pipeline record still has no name (os/auctus/2026-11-01-hot-pipeline.md).

### 4. Lenders #2 and #3: who else buys this

Sorted by buyer economy. **No firm below has been contacted. None is verified beyond the cited listing. All are internal-only research targets.**

**Per-record buyers (the product as specced):**
1. **MCA/RBF direct funders, NYC cluster** (named, aggregator-sourced [20]; HQs per CB Insights/BuiltIn/Dealroom, verify each):
   - Everest Business Funding (New York, NY)
   - Revenued (New York, NY)
   - Wall Street Funding (30 Broad St, New York)
   - Simply Funding (45 Broadway, New York)
   - Merchant Cash and Capital (460 Park Ave S, New York)
   - Altbanq, formerly SOS Capital (New York)
   - FundFi Merchant Funding (NYC; Dealroom AI profile, weakest source)
   - Swish Funding (Hauppauge, Long Island)
2. **Spartan Capital**, ~$120M annualized in revenue-based financing per deBanked [21]. HQ not confirmed.
3. **ISOs / sales-based-financing brokers.** The largest per-lead buyers by count (inference). Source the names from CT's NMLS-registered broker list once the download works, or from NMLS Consumer Access [6].
4. **Equipment finance companies.** A type, not named this run; Form D and UCC equipment liens fit them best (inference).

**Per-funded-referral buyers (a different product: referral, not list):**
5. **M&T Bank**: #3 SBA 7(a) lender in the NJ district (273 loans / $25.5M) and in NYC Metro (312 / $29.6M), FY2025, 2,701 loans across its footprint [13] (self-reported press release).
6. **Newtek Bank**: called the most active SBA lender, FY2025, >2,000 7(a) loans and >$1B (single aggregator source) [12].
7. **TD Bank**: named top NJ SBA lender by one aggregator. **Conflicts** with M&T's self-reported ranking and the 2023 NJBIZ list [12]. Unverified.
8. **Community banks and commercial mortgage brokers.** Types only. They buy referrals at funding (Form 159 for SBA [9]), not 50k-row lists (inference).

**Not buyers:** Square, Shopify, Stripe, Intuit, and Amazon/Walmart/DoorDash via Parafin are deBanked's largest sales-based-financing providers [21]. They lend to their own merchants on their own data, so a lead list has nothing to sell them. Leave them off the list.

**So what:** lender #2 and #3 are MCA/RBF funders and ISOs. That's the same buyer economy as row 1 and the same reputational exposure. Banks are a referral business with different economics and a Form 159 paper trail.

## Market & economics

- **Deal size:** 50k records × $0.70-1.00 = $35-50k/mo (Kenneth, 11-01; internal-only).
- **Commodity floor:** $0.175/record [2]. The client is paying a 4-6x premium for freshness, owner phone, exclusivity and line-type flags. If those aren't in the spec, the price isn't defensible at renewal.
- **Volume ceiling, Tri-State:** ~35.5k gross → ~15-18k deliverable/mo (estimated). At $0.70-1.00, a Tri-State-only contract is worth **~$10.5-18k/mo** (estimated), not $35-50k.
- **Volume ceiling, national:** UCC alone ~210k/mo (estimated) covers 50k with room for freshness filtering.
- **Client's yardstick:** 0.06-0.10% record-to-funded rate needed to match $850-1,450 cost per funded deal (inference from one vendor example [3]).

## Strategic options

| Option | Case for | Case against | What must be true | Cost / risk |
|---|---|---|---|---|
| **A. Sign as quoted** (50k/mo, "SEC + web", Tri-State implied) | Biggest number in the pipeline; client already heard it | Tri-State math gives ~15-18k; SEC ≤1.9%; month-one miss kills renewal | A volume source this brief didn't find | High: under-delivery plus a reputation hit on the first data contract |
| **B. Re-spec and sign:** national, UCC-led, per-record, freshness SLA, buyer warrants TCPA/DNC, Auctus flags wireless | Deliverable on the math; keeps Auctus a data vendor; the price is defensible | Needs bulk UCC access and an enrichment budget; national scope triggers TX HB 700 if brokering | Client accepts national scope and per-record terms; counsel OKs the vendor reading | Medium: data licensing cost; the client's name is still unknown |
| **C. Tri-State only at ~15k/mo, ~$10.5-18k/mo** | Honest scope; matches what the signals produce | A third of the quoted revenue | Client values geography over count | Low |
| **D. Referral model** (paid on funded deals, banks + funders) | Higher $/deal; banks become buyers | Broker registration (CT now, TX by 12-31, NY/NJ pending); Auctus contacts recipients | Kenneth wants a licensed brokerage business | High: licensing, plus outreach liability |

## Recommendation

**Option B, with C as the fallback.** It's the only option where the volume math, the price and the compliance line all hold together. First three moves:

1. **Before any signature, get four facts from the client in writing:** their name, the geography (Tri-State or national), the lead definition (which signals, how fresh), and exclusivity. The hot-pipeline record already asks for the name. Without it, the Yellowstone-class reputation check can't run.
2. **Measure, don't assume (falsifier):** buy one 1,000-record Tri-State UCC sample ($175 [2]) and pull one week of EDGAR Form D daily index for NY/NJ/CT issuers. Dedupe, then count records with an owner name and direct phone. **If one week yields ≥11.5k deliverable Tri-State records (= 50k/mo), this brief's Tri-State reversal is wrong**, and Option A becomes viable.
3. **Price per record, flat, with a wireless flag on every row and a buyer TCPA/DNC warranty.** Have counsel confirm the vendor reading against CT's broker definition [6] before taking any per-funded-deal component.

**Kill condition:** no named client and no written spec (geography, lead definition, exclusivity) by the check date → stop building toward 50k/mo and record row 1 as "quoted, unspecified."
**Kill check:** 2026-11-17

## Risks & what would change our mind

- **The UCC proxy is wrong by 2x or more.** It's PA per-capita, and NY is a heavy UCC state [22]. A real NY count could raise the Tri-State ceiling. The step-2 sample settles it.
- **The client means national.** Then volume is fine, and the open issues are price defense and TX registration.
- **The client is a bank, not a funder.** Banks don't buy per-record lists at 50k scale (inference). If it is a bank, the product is probably a referral relationship, which means Option D and broker exposure.
- **"Hardware" is the real constraint.** If the pipeline needs an LLM pass on every record, compute and token cost scale with the 50k. Re-cost at ~1,650 records/day before quoting the deposit.

## Next diligence

1. Counsel read (1 hour): does flat per-record data sale to a sales-based-financing provider sit outside the CT broker definition [6], NY CFDL broker duties [7], and NJ S1760 as drafted [8]? And does a sole proprietor's cell on the National DNC Registry get residential protection?
2. The step-2 UCC + Form D one-week count (replaces every "(estimated)" in section 2).
3. NMLS Consumer Access pull of CT-registered sales-based-financing brokers and providers, which gives a primary-sourced lender #2/#3 list to replace the aggregator names above.

## Sources

Accessed 2026-11-03. Tiers: **primary** (gov, regulator, SEC, statute/bill), **trade** (industry press, law-firm alerts), **vendor** (vendor pages; use with caution).

1. **SEC, Regulation D Offerings statistics** — https://www.sec.gov/data-research/statistics-data-visualizations/regulation-d-offerings — 2024: 351 Rule 504, 28,395 Rule 506(b), 3,808 Rule 506(c). Tier: primary. Also: SEC exempt-offerings dashboard (55,162 exempt filings 2024), https://www.sec.gov/data-research/data-visualizations/exempt-offerings-statistics. Tier: primary.
2. **Lead Tycoons pricing** — https://leadtycoons.com/pricing/ — 1,000 UCC records for $175. Tier: vendor.
3. **MCA lead pricing guides** — https://mcaleadsworld.com/mca-leads/ · https://mastermca.com/blog/ultimate-guide-mca-leads-2026/ · https://leadslaps.com/products · https://synergydirectsolution.com/blog/mca-lead-services-pricing/ — aged, UCC/trigger, fresh and live-transfer price bands; cost-per-funded-deal example ($850 vs $1,450). Tier: vendor.
4. **The Leads Warehouse, MCA lead cost 2026** — https://theleadswarehouse.com/how-much-do-mca-leads-cost-in-2026/ — exclusive real-time bands. Tier: vendor.
5. **Greenberg Traurig, "New Commercial Financing Laws Take Effect in Connecticut, Kansas"** — https://www.gtlaw.com/en/insights/2024/9/new-commercial-financing-laws-take-effect-in-connecticut-kansas — CT P.A. 23-201 scope, registration, no-action window. Tier: trade. Also Orrick: https://infobytes.orrick.com/2023-06-30/connecticut-joins-states-enacting-commercial-financing-disclosures-and-lender-and-broker-registration-requirements/. Tier: trade.
6. **CT Department of Banking, Commercial Financing Providers and Brokers Registered in CT** — https://portal.ct.gov/dob/consumer-credit-licenses/consumer-credit-licenses/commercial-financing-providers-and-brokers-registered-in-ct — statutory definitions of provider and broker; list "as of October 6, 2026" (download returned 404 on 2026-11-03). Tier: primary.
7. **NY CFDL commentary** — https://www.gtlaw.com/en/insights/2023/2/new-york-set-to-join-the-fray-nydfs-finalizes-commercial-financing-disclosure-regulation · https://grantphillipslaw.com/new-york-mca-final-disclosure-laws/ — DFS regs 2023-02-01, compliance 2023-08-01, broker coverage; S1726/A4918 pending. Tier: trade.
8. **NJ S1760 / S1397 and the state overview** — https://pub.njleg.state.nj.us/Bills/2024/S1500/1397_I1.HTM (primary, predecessor bill text) · https://debanked.com/?p=207260 (trade) · https://www.venable.com/insights/publications/2026/03/state-commercial-financing-disclosure-laws (trade; TX HB 700 registration by 2026-12-31).
9. **SBA Form 159, Fee Disclosure and Compensation Agreement** — https://www.sba.gov/document/sba-form-159-fee-disclosure-compensation-agreement — referral and packaging compensation is disclosed per agent. Tier: primary.
10. **Coleman Report, Form 159 / referral fees** — https://colemanreport.com/what-brokers-need-to-know-from-sba-lenders-to-earn-up-to-2-points-referral-fee-11-5/ — "up to 2 points" (webinar title; unverified against SOP 50 10). Tier: trade.
11. **Pennsylvania DOS, Uniform Commercial Code report** — https://pa.gov/content/dam/copapwp-pagov/en/dos/resources/business/reports/2020%20uniform%20commercial%20code%20report.pdf — ~98,118 UCC-1 filings/yr. Tier: primary (PA only; used as a per-capita proxy).
12. **SBA lender aggregators** — https://www.aol.com/finance/sba-loan-statistics-top-sba-214922266.html · https://gosbaloans.com/states/new-jersey-sba-lenders/ · https://sourcefunding-com.pages.dev/sba-lenders/state/new-jersey/ — FY2025 64,096 7(a) loans; NJ totals conflict (2,520 vs 2,831); Newtek; TD. Tier: trade/aggregator.
13. **M&T Bank press release, FY2025 SBA rankings** — https://ir.mtb.com/node/40796 — #3 NJ district (273 / $25.5M), #3 NYC Metro (312 / $29.6M), 2,701 loans in footprint. Tier: primary (self-reported).
14. **FRED / Census BFS, New York business applications** — https://fred.stlouisfed.org/series/BABATOTALSANY (Sep 2026 SA 26,915) · https://fred.stlouisfed.org/series/BAHBATOTALSANY (high-propensity Feb 2026 SA 9,897). Tier: primary.
15. **FRED / Census BFS, New Jersey business applications** — https://fred.stlouisfed.org/series/BABATOTALSANJ (Mar 2026 SA 14,249) · https://fred.stlouisfed.org/series/BABATOTALNSANJ (Jul 2026 NSA 17,238) · https://fred.stlouisfed.org/series/BAHBATOTALSANJ (high-propensity May 2026 4,051). Tier: primary.
16. **FCC consumer guide, robocalls and wireless numbers** — https://www.fcc.gov/cgb/consumerfacts/robocalls.pdf — consent required for autodialed/prerecorded calls to wireless numbers regardless of content; no EBR shortcut. Tier: primary.
17. **One-to-one consent vacatur** — https://www.kelleydrye.com/viewpoints/podcasts/ad-law-access/eleventh-circuit-vacates-tcpa-1-1-consent-rule · https://www.goodwinlaw.com/en/insights/blogs/2025/09/the-fcc-issues-final-rule-formally-eliminating-the-one-to-one-consent-requirement — vacated 2025-01-24; prior standard reinstated 2025-08-29. Tier: trade.
18. **TSR B2B amendment** — https://huntonak.com/insights/legal/telemarketing-sales-rule-changes-remove-exception-for-business-to-business-calls-and-impose-new-recordkeeping-requirements · https://www.huschblackwell.com/newsandinsights/ftc-amends-telemarketing-sales-rule-to-increase-recordkeeping-requirements-and-cover-business-to-business-telemarketing-calls — effective 2024-05-16. Tier: trade.
19. **NY AG, Yellowstone Capital settlement** — https://ag.ny.gov/resources/individuals/credit-debt-lending/yellowstone-settlement · https://www.insurancejournal.com/news/east/2025/01/24/809497.htm — $1.065B judgment; $534M cancelled; $16.1M paid; ~$514M owed; Richmond Capital $77M+. Tier: primary + trade.
20. **NYC MCA/RBF funder listings** — https://www.cbinsights.com/compare/everest-business-funding-vs-merchant-cash-express · https://www.supermoney.com/reviews/merchant-cash-advance/wall-street-funding-business-cash-advance · https://www.cbinsights.com/company/simply-funding · https://www.cbinsights.com/company/merchant-cash-and-capital · https://app.dealroom.co/companies/fundfi_merchant_funding · https://www.unitedcapitalsource.com/business-loans/lender-reviews/swish-funding-review — HQ listings. Tier: aggregator (verify each).
21. **deBanked** — https://debanked.com/2025/05/the-largest-sales-based-financing-providers (largest SBF providers: Square, Shopify, Stripe, Intuit, Amazon/Walmart/DoorDash via Parafin) · https://debanked.com/?p=207285 (fintech origination snapshot). Spartan Capital ~$120M annualized RBF (search snippet; article not opened). Tier: trade.
22. **EntityCheck, NY UCC search** — https://entitycheck.com/ucc-search/new-york — NY described as a high-volume UCC state, no count. Tier: vendor.

### Triangulation notes
- **Form D volume:** SEC Reg D table [1] and the exempt-offerings dashboard (55,162 exempt filings in 2024) converge on a national order of magnitude (low thousands of offerings a month). The 300-350k/yr Form D figure on a secondary site was **not used**; it can't be reconciled with [1] and likely counts amendments and all exempt forms.
- **UCC lead price:** three vendor sources disagree ($0.175 [2]; $0.20-0.75; $1-5 [3]). I anchored on the only one with a posted list price ([2]) and reported the spread rather than averaging. All vendor-tier.
- **UCC-1 volume:** **single-source proxy** (PA [11]). No NY, NJ or CT count was found, so every Tri-State UCC number is marked estimated and gated by the step-2 sample.
- **SBA NJ totals:** aggregators disagree (2,520 vs 2,831 FY2025 loans [12]), and lender rankings conflict (TD vs M&T [12][13]). Both are reported; neither carries a decision.
- **CT broker definition:** read on the regulator's own page [6] and consistent with GT and Orrick [5]. Applying it to a per-record data vendor is **my inference**, so it's in VERIFY.
- **BFS:** NY and NJ figures are mixed SA/NSA and from different months [14][15]. Read them as an order of magnitude (~41k apps/mo NY+NJ), not a precise sum. CT not pulled.
