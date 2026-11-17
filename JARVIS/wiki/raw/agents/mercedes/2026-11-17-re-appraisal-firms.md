---
agent: mercedes
query: Run a full AI-gap scan for real estate appraisal firms. Surface every workflow-grade gap in make-more, save-time and tooling, and flag the ones that fit Auctus's current offer in a separate callout.
date: 2026-11-17
industry: Real estate appraisal firms
sub_segment: Tri-State (NJ/NY/CT) appraisal firms with 2+ appraisers (5-49 employees), residential lender work plus private work; commercial (certified-general / MAI) shops as the second cut; CA counted as the focus market
run: mercedes-weekly (Monday cron, caught up Tuesday 2026-11-17); queue line "Real estate appraisal firms" (syllabus line, no Rolls steer)
---

VERIFY: (1) Is the ASC National Registry's Telephone field actually populated for NJ/NY/CT appraisers? The field exists on the public record, but NY's own roster has no phone, and bmw's gate needs a phone, so this one fact decides whether the vertical can be sourced at all. (2) What share of NYC and NJ tax appeals carry a paid appraisal? Gap 3's demand pool counts appeals, not appraisals. (3) What the Working RE "4.5-5 hrs, then ~90 min" UAD 3.6 figure actually covers.

# Real estate appraisal firms: full AI-gap scan

**The pool is thin, so read this first.** Tri-State has **92 appraisal establishments in the 5-49 employee band** (Census CBP 2023: NJ 38, NY 50, CT 4) [1]. That is a quarter of NJ/NY title's 363, which the 09-12 beachhead brief killed on that arithmetic, and 4.5% of residential PM's 2,046 [45]. 612 of 709 Tri-State establishments (86%) have 1-4 employees, and CBP doesn't count nonemployer solo appraisers at all. NY's own roster says the same thing: 1,504 of 1,569 downstate business names (96%) carry a single licensee [5, measured 2026-11-17]. Most of this market is one person with a forms-software budget of $499-2,398 a year [25].

**The gaps themselves are real and dated.**
- UAD 3.6 became mandatory for new UCDP submissions on **2026-11-02**. Sellers get a one-time exception through 2027-05-19 [8][9][10].
- AMC revision requests are the fastest-rising complaint: **35% of appraisers in 2025, up from 28% in 2023** (NAR, n=388) [22].
- GSE appraisal waivers are back to **28% of loans** (Mar 2026, up from ~23% in Oct 2025) [15][16].

**Where Auctus fits.** The in-envelope wedge is private-work capture, timed to the Jan-Mar 2027 tax-appeal windows. Report production (UAD 3.6 data entry, narrative drafting) belongs to the forms vendors, and three of them are already shipping AI into it [25][26][30].

## Restate

I'm scanning every workflow-grade AI gap inside real estate appraisal firms, which sell credentialed opinions of value to lenders through AMCs and directly to attorneys, homeowners, estates and banks.

**Sub-segment and why.** The scan covers Tri-State firms with 2+ appraisers, the 5-49 CBP band, because that's the only part of the market with a back office to sell into. Solo appraisers are counted in the inventory but not targeted. Commercial shops (certified-general / MAI) are the second cut, because their 50-150-page narrative reports carry the highest hours and fees [44]. CA is counted because it's the current focus market (977 establishments, 89 in the 5-49 band [1]).

**Out of scope:**
- AMCs as buyers. NY licenses 135 [6]. They're a different buyer with platform vendors (Reggora, Mercury) already in the seat.
- AVM / valuation-data companies.
- Appraisal-waiver data collectors.

**Extends to:** AMC panel-management ops, real-estate tax-appeal law firms (the same appeal calendar), and the business-valuation profession, where AI-concern data exists but doesn't transfer [BVR, excluded].

**Context for Rolls.** This line ran as the syllabus default. Rolls flagged it three times (W43, W45) as "0 tape data, no live deal," and nothing on disk or in the pipeline mentions appraisal firms. Treat this brief as a scan, not a steer.

### Inventory funnel (headline uses the bolded rows)

| Stage | Count | Source / note |
|---|---|---|
| US establishments, NAICS 531320 | 12,346 (31,930 employees, $2.04B payroll) | CBP 2023 [1] |
| Tri-State establishments | 709 (NJ 210 / NY 428 / CT 71) | [1] |
| minus 1-4 employee band | -612 | [1] |
| **Tri-State 5-49 band** | **92 (NJ 38 / NY 50 / CT 4)** | [1]; CA adds 89 |
| NY DOS roster, all license types | 3,596 (1,693 cert general / 1,417 cert residential / 119 licensed / 367 assistants) | [5], pulled 2026-11-17 |
| NY-addressed | 2,636 | [5] |
| Downstate footprint (NYC 5 + Nassau, Suffolk, Westchester, Rockland, Orange, Putnam, Dutchess) | 1,733 licensee records → 1,569 distinct business name + ZIP | [5], measured |
| with 2+ licensees | 65 firms (229 licensees) | [5], measured |
| with 5+ licensees | 14. Mostly national CRE, bank and valuation names (CBRE, Cushman & Wakefield ×3 spellings, JLL, Colliers, Chase, BBG, Bowery) | [5]; none of them is an Auctus buyer |
| **Independent multi-appraiser firms, NY downstate** | **~50 (estimated)**: 65 minus ~10-15 national/bank/name-variant rows | Converges with CBP NY 5-49 = 50 by a different method (see triangulation) |

What the funnel means: two independent methods land at about 50 in-band NY firms, and the Tri-State total is about 92. A 10% close rate on the whole universe is ~9 clients (estimated). That is the ceiling on this vertical before a single dial.

### The contact-source question (decides whether bmw can source this at all)

- **NY DOS roster** [5]: business name, address, county and licensee name. **No phone.** NJ fields were NOT FOUND [Q3, worker].
- **ASC National Registry public record** [3]: carries **Company Name, County and Telephone** per state credential. I confirmed the fields on record 775912 on 2026-11-17. The ASC says the fields are optional and state-supplied, and a worker's one-record sample had phone present for NJ.
- **Not measured:** the population rate. That's VERIFY #1 and next pass #1.
- **Internal-only:** if it holds, ASC is the appraisal analogue of the NJ DOBI Daniel's Law registry (principal + phone at the source). If it doesn't, this vertical has the same phone gap that broke HVAC on 10-19.

## Top gaps (ranked, all buckets)

| # | Gap (workflow → buyer title) | Bucket | Pain (1-5) |
|---|---|---|---|
| 1 | **UAD 3.6 dataset population.** The chief or owner appraiser re-keys MLS, public-record, sketch and photo data into the new single dynamic URAR, which replaces the 1004, 1073, 1025, 2055 and 1004D and turns the General Addendum into per-section commentary [8]. Early adopters reported first 3.6 reports at **4.5-5 hrs, falling to ~90 min by the tenth**, and named "no MLS or comp import" as the complaint [24] (small panel; scope of the hours unverified). Clear Capital's early read is **+$65 per report** in fees across 2,100+ reports [20]. Mandatory 2026-11-02, seller exception to 2027-05-19 [8][9]. | Tooling BROKEN | 5 |
| 2 | **Revision / stip response.** The owner appraiser answers AMC-reviewer and underwriter revision requests one at a time out of the workfile, usually unpaid. **35% of appraisers name AMC revision requests a top business challenge in 2025, up from 28% in 2023** (NAR, n=388, ±2.62%) [22]. Orders with multiple submissions rose from **18% to 29%** across 2022 [23] (vendor; this count includes lender-driven resubmissions). | Save-time | 4 |
| 3 | **Private-work capture (tax appeal, estate/probate, divorce, PMI removal).** The owner appraiser lives off the AMC broadcast queue at ~$350-400 per report (one reader comment) [41], while private work prices from **$575** (one firm's page) [46]. The demand pool is dated and public: **NYC Tax Commission 57,304 applications** for 2024-25 (30,815 reductions, $3.79B) [33]; **NJ 15,717 county-board appeals in 2025** ($2.06B in reductions) [34]; Nassau ARC's 2028-29 filing window is **Jan 4 - Mar 1, 2027** [35]. Today: referrals and a website, with no intake, quoting or follow-up system (inference). | Make-more | 4 |
| 4 | **Commercial narrative report assembly.** The managing director or certified-general appraiser at a commercial shop assembles 50-150-page narrative reports [44] priced at ~$2,500-5,000, with complex jobs above that (sources disagree) [44]. Today: Word/Excel templates, or Valcre, whose Narrative Writer sits in the **$417/user/mo** Professional tier [26]. Hours per report: NOT FOUND from a credible source. NY has 778 firms with at least one certified general [5]. | Save-time | 4 |
| 5 | **Section commentary drafting under 3.6.** The appraiser writes the per-section commentary that replaced the General Addendum [8]. **40% of a McKissock poll say AI helps most with narrative writing**, and 23% haven't used AI yet [38] (vendor; no n, no date). Residential reports mostly take 6-8 hrs all-in (21 of 51 votes in a forum poll) [42]. USPAP AO-41 on technology use is still in exposure-draft status [37], so the compliance line is unresolved. | Save-time | 3 |
| 6 | **Trainee report QC.** The supervisory appraiser reviews and co-signs trainee reports. NY carries **367 licensed assistants** [5]. AQB criteria from 2026-01-01 raised trainee qualifying education from 75 to 83 hrs and added an 8-hr bias course [36]. The supervisor's review time caps how many trainees the firm can carry. The age profile (median ~60) is unverified and conflicting [Q6, worker]. | Save-time | 3 |
| 7 | **ROV response packaging.** The appraiser answers a borrower or lender Reconsideration of Value with new comps and a documented rationale, unpaid. Interagency ROV guidance has been final since **2024-07-18** [11][12]. The GSEs revised ROV rules **2025-09-03** (Fannie SEL-2025-07 / Freddie 2025-12) [13][14]. About 24% of ROVs change value [43] (vendor). Frequency: ~8% of one appraiser's assignments (forum anecdote) [42]. | Save-time | 3 |
| 8 | **Order intake and client-mix economics.** The owner screens broadcast/bid orders across Mercury, Reggora, other portals and email, and takes or declines each on fee vs drive time vs complexity. No tool scores profit per hour across portals or by client. Inputs: Mercury charges the appraiser a per-order transaction fee unless the client pays [28], forum-cited at $10-14 (unverified). AMC add-ons run 35-50%+ (Harney) [40]. **48% of appraisers cite fee pressure (2025), vs 47% in 2023 and 27% in 2022** [22]. | Tooling MISSING | 3 |
| 9 | **Direct-lender panel development.** The owner has no outbound motion to the credit unions and community banks that run their own appraiser panels, where one appraiser reports $550-650 per report vs $350-400 through AMCs [41] (single anecdote, unverified). | Make-more | 3 |
| 10 | **Inspection scheduling.** The appraiser or an office assistant arranges access with the homeowner, listing agent or tenant by phone and text. Time spent and no-show rates: NOT FOUND. Anow covers part of it (Grow ~$129/mo per Capterra; aggregators conflict) [27]. | Save-time | 2 (estimated) |
| 11 | **AI-use workfile log.** The appraiser documents which technology touched an assignment. Proposed USPAP AO-41, "Use of Technology in an Appraisal," had a second exposure draft in Mar 2026; NAR still called it a proposal on 2026-05-05 [37]. Adoption is unresolved, and nothing exists for it today. | Tooling MISSING | 2 |

### Bucket counts
- **Make-more:** 2 (gaps #3, #9)
- **Save-time:** 6 (gaps #2, #4, #5, #6, #7, #10)
- **Tooling MISSING:** 2 (gaps #8, #11)
- **Tooling BROKEN:** 1 (gap #1)

## Why these (evidence)

**Supply is shrinking**
- Active appraiser credentials fell from **121,407 (2007) to 89,618 (end-2025)**, down 26%. Distinct people number **~65,857** at Dec 2025, down from 71,518 in Mar 2022 [2]. That's confirmed: the ASC report plus a secondary write-up. Fewer appraisers with the same order flow means capacity, not demand, is the owner's constraint (inference).

**The lender-work channel is squeezed**
- Demand is flat. MBA (Oct 2026) puts 2026 originations at **$2.1T / 5.3M loans** and 2027 at $1.99T, with refi down 17% [18]. Fannie's Sep ESR says $2.12T for 2026 [19]. Two sources, consistent.
- Waivers are rising again: **28% of GSE loans in Mar 2026** (Freddie 32%, Fannie 25%), up from ~23% in Oct 2025 [15][16]. Fannie raised value-acceptance eligibility on purchases from 80% to 90% LTV in Q1 2025 [17]. Both outlets use AEI data, so the share is one underlying dataset; the LTV change is primary.

**UAD 3.6 is the dated shock**
- Mandatory **2026-11-02** for new submissions, with a seller exception to 2027-05-19. Reduced CU/LCA functionality starts Mar 1, 2027 [8][9][10]. Confirmed.
- The one fee datapoint is **+$65 per report** (Clear Capital via NMP, search summary) [20]. Turn time is ~7.4 business days nationally (vendor), projected to 2-3 weeks at 90% utilization [21].

**AMC friction is measured, not anecdotal**
- Per NAR 2025 [22]: 35% cite revision requests, 48% fee pressure, 17% that the AMC doesn't facilitate communication. NAR's letter to FHFA (2025-09-19) says the GSEs lack an adequate system for appraiser complaints about AMCs [47].

**Private demand is large and dated in NY/NJ**
- NYC TC had 57,304 applications [33] and NJ boards 15,717 appeals [34]. Nassau's window opens 2027-01-04 [35].
- Appraisal-attached share: **NOT FOUND**. Many appeals are filed pro se or by attorneys working from comps.

**AI entrants are in report production, not the back office**
- True Footage raised a **$40M Series C** (2026-04-07, Cox's Socium Ventures) and claims its platform touches >20% of appraisals [29] (vendor claim).
- Aivre claims to be the first platform through UAD 3.6 verification and to save >3 hrs per report [30][31] (vendor).
- Restb.ai launched UAD 3.6 photo tools 2026-01-21 [32].
- Valcre bundles comp suggestions, document extraction and Narrative Writer [26].
- No revision/ROV drafting tool and no private-work intake tool turned up (NULL; searched, not found).

## Product hypotheses

- **Gap 3 — "Appeal Season Desk."**
  - **What it does:** a web intake form and call-answer path for tax-appeal, estate, divorce and PMI-removal requests. It auto-quotes from the firm's fee card, books the inspection, chases the engagement letter and retainer, and runs a dated follow-up to last season's appeal clients plus the tax-appeal attorneys who refer them.
  - **Pitch to:** owner/chief appraiser at a 2-15-appraiser firm.
  - **Replaces:** voicemail, a contact-form inbox and memory.
  - **ACV:** $1.5-2.5k/mo band. Internal-only: Auctus's existing price points, unratified for this vertical. A 5-9-employee firm's payroll is ~$320-575k (estimated from CBP's $63.9k per employee), so a $24k/yr retainer is 4-7% of payroll. A one-time 45-Day Sprint probably fits better than a retainer (inference).
  - **Why now:** Nassau ARC window **2027-01-04 to 03-01** [35]; NYC TC filing season in Q1 (deadline dates unverified); NJ county-board appeals 15,717/yr [34]; waivers at 28% pulling lender volume away [15].
- **Gap 2 — "Revision Desk."**
  - **What it does:** parses incoming revision and stip requests from portal emails, classifies each (clerical / data / analytical / independence-pressure), drafts the response from the workfile for the appraiser to sign, and logs time per client so revision cost shows up in Gap 8's economics.
  - **Hard rule:** it never proposes a value change. Appraiser independence (Dodd-Frank / USPAP) means a human signs every response.
  - **Pitch to:** chief appraiser.
  - **Replaces:** reading each request cold and re-opening the report.
  - **ACV:** $1-2k/mo (estimated).
  - **Why now:** 35% vs 28% complaint share [22]; 3.6 reports generate new reviewer questions on new fields (inference).
- **Gap 6 — "Trainee Pre-Review."**
  - **What it does:** a firm-standards checklist plus an automated pre-review of each trainee report (3.6 completeness, comp-support consistency, commentary gaps) before the supervisor opens it.
  - **Pitch to:** supervisory appraiser at firms carrying assistants.
  - **ACV:** $750-1.5k/mo (estimated).
  - **Why now:** AQB 2026 criteria [36] plus the 3.6 learning curve [24].
- **Gap 4 — "Narrative Assembly" (commercial).**
  - **What it does:** builds the market, site, zoning and highest-and-best-use sections from the firm's own past reports and public data, with every figure cited, into the firm's Word template.
  - **Pitch to:** managing director at a commercial shop not on Valcre.
  - **ACV:** $2-4k/mo (estimated).
  - **Why now:** Valcre pricing Narrative Writer at $417/user/mo [26] shows commercial shops already pay for this.
- **Gap 1 — "3.6 Data Bridge."**
  - **What it does:** MLS/public-record extraction into the 3.6 dataset.
  - **Why only listed for completeness:** the forms vendors own the integration surface, and a la mode, Aivre, Restb.ai and Valcre are already shipping [25][30][32][26].

## Where I'm uncertain

- **Phone coverage (VERIFY #1).** The ASC Telephone field exists, but its fill rate for NJ/NY/CT is unmeasured. NJ roster fields: NOT FOUND.
- **Appraisal-attached appeals (VERIFY #2).** Appeal counts aren't appraisal counts. Nassau, Suffolk and Westchester grievance counts: NOT FOUND (Nassau ARC FOIL is the route [35]). NYC TC 2025-26 total: not read.
- **Hours.** No survey-grade hours per residential or commercial report. The forum poll (n=51) [42] and the Working RE panel [24] are what exist. The McKissock annual survey and Working RE's 2026 AI survey results weren't retrieved.
- **AMC take.** Sources disagree on magnitude: 35-50%+ add-on (Harney) [40] vs 61-84% (advocacy blog and the *Timmins v. Clear Capital* allegations) [39]. **Internal-only. Never quote either on a call.** One is an allegation in litigation.
- **Private fees.** $575 is one firm's page [46], and $350-400 vs $550-650 is one reader comment [41]. **Internal-only.** Neither is a market rate.
- **Name matching.** The NY firm count is exact-match on business name + ZIP. Variant spellings (Cushman ×3) and assistants listing their own names push it both ways. The ~50 is an estimate.
- **Regulatory status.** USPAP AO-41 adoption status and the AQB college-degree removal (proposed; a CA BREA 2026-07-15 notice unread) are both unresolved.
- **Tape.** Zero appraisal firms on the Auctus pipeline tape, so there's no owner-pickup data. The HVAC "owner answers by structure" inference was never tested here.

## Auctus-fit callout

**In-envelope today (<$50k ACV, <60-day ship, no in-house AI team needed):**
- **Gap 3 (Appeal Season Desk):** intake, quote, booking and follow-up automation is exactly what Auctus ships, with no forms-software integration and a dated Q1 2027 hook.
- **Gap 2 (Revision Desk):** runs on the firm's email and workfile folder, with a human signature on every output. Ships in under 30 days (estimated).
- **Gap 6 (Trainee Pre-Review):** a checklist plus document review, internal-only, no client-facing risk.
- **Gap 4 (Narrative Assembly):** fits, but only for commercial shops not already on Valcre Professional.

**Out of envelope today but worth tracking:**
- **Gap 1 (3.6 Data Bridge):** needs a forms-vendor integration (a la mode / ACI / ClickFORMS), and the vendors are closing it first. Track only if a vendor opens a partner API.
- **Gap 5 (commentary drafting):** 40% already reach for general AI tools [38], so this is commoditized before it's sold. Revisit if AO-41 adoption creates a documentation requirement that only a managed workflow satisfies (pairs with Gap 11).
- **Gaps 8, 9, 10:** real but low pain or unquantified. Gap 8's client-mix ledger could attach to Gap 2 later.

**Recommended wedge:** Don't open appraisal as a standing vertical. 92 Tri-State in-band establishments is below the title count that was killed on arithmetic. If Kenneth wants one test:
- **Offer:** sell **Appeal Season Desk (Gap 3)** as a 45-Day AI Operations Sprint (per the chairman 10-27 Spotter steer) to the ~50 NY downstate independent multi-appraiser firms plus NJ's 38 in-band. Land before the Nassau window opens 2027-01-04.
- **Expand:** into Revision Desk (Gap 2) at firms that buy.
- **Kill condition:** fewer than 2 meetings from 20 owner conversations by **2027-01-31**, or ASC phone fill below 50% on a 50-firm sample (next pass #1). Either one closes the vertical.

## Next pass
- **ASC phone fill rate.** Pull 50 ASC registry records for the 65 NY multi-licensee firms plus a NJ sample, and count Telephone populated vs empty. Hand-runnable; it decides sourceability (VERIFY #1).
- **Appraisal-attached share of appeals.** Read the NYC Tax Commission 2025 Annual Report [33] and parse the NJ Appeals2025 PDF county rows [34] to get it, or confirm it isn't published, and file the Nassau ARC FOIL.

## Sources

Accessed 2026-11-17. Tiers: **primary** (gov, association survey, SEC filing), **trade** (industry press), **vendor** (vendor blog/release, use with caution).

1. **Census County Business Patterns 2023, NAICS 531320.** https://www2.census.gov/programs-surveys/cbp/datasets/2023/cbp23st.zip and cbp23us.zip — establishments and size bands for US/NJ/NY/CT/CA (2024 not yet published). Tier: primary.
2. **ASC 2025 Annual Report, Appendix C.** https://www.asc.gov/sites/default/files/2026-06/2026.06.15%20ASC%202025%20Annual%20Report.pdf — credential counts 2007-2025 and distinct appraisers. Tier: primary.
3. **ASC National Registry, public appraiser record 775912.** https://www.asc.gov/individual-appraiser-public/775912 — Company Name / County / Telephone fields confirmed 2026-11-17; fill rate unmeasured. Tier: primary.
4. **ASC NJ Appraiser Compliance Review (2025-04-28).** https://asc.gov/sites/default/files/2025-04/2025.04.28%20NJ%20Appraiser%20Final%20Compliance%20Review.pdf — 2,438 NJ appraisers on the registry. Tier: primary.
5. **NY DOS Real Estate Appraisers, data.ny.gov 3nr4-s9yt.** https://data.ny.gov/resource/3nr4-s9yt.json — 3,596 records; firm-size funnel measured by Mercedes 2026-11-17; no phone field. Tier: primary.
6. **NY DOS Appraisal Management Companies, data.ny.gov 7ttn-4nwr.** https://data.ny.gov/resource/7ttn-4nwr.json — 135 licensed AMCs. Tier: primary.
7. **NY DOS Real Estate Appraiser Statistics Report, Aug 2026.** https://dos.ny.gov/real-estate-appraiser-statistics-report-august-2026 — 3,614 total as of 8/31/2026, loosely consistent with [5]. Tier: primary.
8. **Freddie Mac UAD and Forms Redesign FAQ.** https://sf.freddiemac.com//faqs/uad-and-forms-redesign — 3.6 mandatory 2026-11-02; forms replaced; per-section commentary. Tier: primary.
9. **HousingWire, GSEs' temporary UAD 3.6 exception (2026-09-30).** https://www.housingwire.com/articles/gses-temporary-uad-3-6-exception-sellers-2027-timeline/ — exception to 2027-05-19, Mar 1, 2027 reduced functionality. Tier: trade.
10. **ABA Banking Journal (2026-09).** https://bankingjournal.aba.com/2026/09/fannie-mae-freddie-mac-announce-aba-backed-uad-3-6-policy-exceptions/ — confirms the exception. Tier: trade.
11. **Federal Reserve press release, interagency ROV guidance (2024-07-18).** https://www.federalreserve.gov/newsevents/pressreleases/bcreg20240718a.htm — final guidance. Tier: primary.
12. **Federal Register notice (2024-07-26).** https://govinfo.gov/content/pkg/FR-2024-07-26/pdf/2024-16200.pdf — ROV guidance publication. Tier: primary.
13. **Fannie Mae SEL-2025-07.** https://singlefamily.fanniemae.com/news-events/announcement-sel-2025-07-selling-guide-updates — ROV revision; "appraisal waiver" term retired 2025-09-03. Tier: primary.
14. **American Banker / WBK Firm on GSE ROV changes.** https://www.americanbanker.com/news/fannie-freddie-update-reconsideration-of-value-rules ; https://www.thewbkfirm.com/industry/gses-revise-appraisal-reconsideration-of-value-requirements — ROV update detail. Tier: trade.
15. **Appraisal Institute, "Putting Fannie Mae's $3 billion appraisal savings" (2026-08-04), citing AEI.** https://www.appraisalinstitute.org/insights-and-resources/insights/newsroom/ai-news-releases/2026-08-04-putting-fannie-maes-3billion-appraisal-savings — waivers 28% Mar 2026; ~$3B savings. Tier: association (advocacy position).
16. **Working RE, waiver share ~23% Oct 2025.** https://www.workingre.com/?p=33166 — the earlier data point. Tier: trade.
17. **Fannie Mae, appraisal alternatives changes.** https://www.fanniemae.com/newsroom/fannie-mae-news/fannie-mae-announces-changes-appraisal-alternatives-requirements — value acceptance to 90% LTV on purchases. Tier: primary.
18. **MBA forecast (2026-10-11).** https://www.mba.org/news-and-research/newsroom/news/2026/10/11/mba-forecast--mortgage-originations-to-decrease-5-percent-in-2027-as-mortgage-rates-remain-above-7-percent — $2.1T 2026, $1.99T 2027 (page 403; search summary). Tier: primary.
19. **Scotsman Guide on Fannie ESR (Sep 2026).** https://www.scotsmanguide.com/news/fannie-mae-lowers-single-family-origination-forecasts-through-mid-2027/ — $2.12T 2026. Tier: trade.
20. **National Mortgage Professional, UAD 3.6 fees +$65 (Clear Capital data).** https://nationalmortgageprofessional.com/news/uad-36-appraisal-fees-climb-65-early-data-shows-faster-production — search summary only (403). Tier: trade.
21. **Asteroom, appraiser capacity and turn times after UAD 3.6.** https://blog.asteroom.com/modeling-appraiser-capacity-utilization-and-turn-times-after-uad-3.6 — 7.4 business days. Tier: vendor.
22. **NAR 2025 Appraisal Issues Survey (2025-12-19).** https://cms.nar.realtor/sites/default/files/2025-12/2025-appraisal-issues-survey-12-19-2025.pdf — revision 35% vs 28%; fee pressure 48/47/27%; communication 17%. Tier: primary (association survey).
23. **Reggora Appraisal Performance Index 2022.** https://www.reggora.com/resource/appraisal-performance-index-2022-insights — multi-submission 18%→29%. Tier: vendor.
24. **Working RE, "Rollout of 3.6 Receives Mixed Feedback."** https://www.workingre.com/?p=33729 — first 3.6 reports 4.5-5 hrs → ~90 min; no MLS/comp import. Tier: trade.
25. **a la mode, Switch / bundle pricing.** https://www.alamode.com/switch — $499-2,398/yr renewals; UAD 2.6 and 3.6 form-filling. Tier: vendor.
26. **Valcre pricing.** https://www.valcre.com/pricing/ — $167 / $417 per user/mo; Narrative Writer at Professional and above. Tier: vendor.
27. **Anow on Capterra.** https://www.capterra.com/p/198262/Anow/pricing/ — Grow ~$129/mo (aggregators conflict). Tier: vendor/aggregator.
28. **Mercury Network fee document (rev. 2024-10-01).** https://help.mercuryvmp.com/docs/2015.htm — appraiser pays the per-order fee unless the client agrees to; commercial 3%. Tier: vendor (primary for its own terms).
29. **HousingWire, True Footage $40M Series C (2026-04-07).** https://www.housingwire.com/articles/true-footage-40-million-series-c-appraisal-modernization/ — funding; >20% touch claim (vendor claim). Tier: trade.
30. **Business Wire, Aivre UAD 3.6 verification (2025-10-29).** https://www.businesswire.com/news/home/20251029713997/en — >3 hrs saved per report (vendor claim; search summary). Tier: vendor.
31. **Inman, Aivre hires Restb.ai (2025-04-25).** https://news.inman.com/2025/04/25/aivre-hires-restb-ai-cuts-appraisal-time-by-half/ — "cut appraisal time by half" (vendor claim). Tier: trade.
32. **Mann Report, Restb.ai UAD 3.6 tools (2026-01-21).** https://www.mannpublications.com/mannreport/2026/01/21/45892/ — photo/condition AI for 3.6. Tier: vendor.
33. **Commercial Observer, NYC assessment figures (Apr 2025).** https://commercialobserver.com/2025/04/new-york-citys-assessment-figures-show-where-the-discounts-went/ — 57,304 TC applications, 30,815 reductions, $3.79B. Unread primary: https://www.nyc.gov/assets/taxcommission/downloads/pdf/2025%20Tax%20Commission%20Annual%20Report.pdf. Tier: trade.
34. **NJ Treasury Appeals2025 summary + Fox 5.** https://nj.gov/njbonds/treasury/taxation/pdf/lpt/appeals2025.pdf ; https://www.fox5ny.com/news/average-nj-property-tax-bill-tops-10k-thousands-of-homeowners-challenge-billions-in-assessed-value — 15,717 appeals, $2.06B (county rows unparsed). Tier: primary + trade.
35. **Nassau County ARC + Farrell Fritz.** https://nassaucountyny.gov/arc ; https://www.farrellfritz.com/insights/tax-tracker/nassau-county-extends-2027-28-property-tax-appeal-deadline/ — 2028-29 window Jan 4 - Mar 1, 2027. Tier: primary + trade.
36. **Alaska APR notice, AQB criteria effective 2026-01-01.** https://www.commerce.alaska.gov/web/Portals/5/pub/APR%20WEB%20UPDATE%20%20AQB%20New%20Education%20Requirements%20Jan%201%202026.pdf — trainee QE 75→83 hrs + 8-hr bias course. Tier: primary (state regulator).
37. **NAR comments on AI guidance for appraisers (2026-05-05).** https://www.nar.realtor/washington-report/nar-comments-on-increased-clarity-of-appraiser-guidance-while-using-ai — AO-41 still proposed. Tier: trade.
38. **McKissock, getting started with AI for appraisers.** https://www.mckissock.com/blog/appraisal/getting-started-with-ai-for-appraisers/ — 40% narrative / 33% research / 23% none (no n, no date; search excerpt). Tier: vendor.
39. **Appraisers Blogs (AMC fee) + HousingWire (law-firm investigation).** https://appraisersblogs.com/the-appraisal-fee-debate-exposing-the-amc-fee-deception/ ; https://www.housingwire.com/articles/law-firm-opens-investigation-appraisal-fees-management-companies/ — 61-84% AMC retention (advocacy / allegation). Tier: trade/advocacy. Internal-only.
40. **Banker & Tradesman (Harney), unseen appraisal add-on fees.** https://bankerandtradesman.com/paying-unseen-add-fees-appraisal/ — 35-50%+ add-ons. Tier: trade.
41. **Working RE reader comment (Jun 2024).** https://workingre.com/?p=28904 — direct-lender $550-650 vs AMC $350-400. Tier: trade (anecdote).
42. **AppraisersForum poll + ROV post.** https://appraisersforum.com/forums/threads/how-long-does-it-take-you-to-complete-an-appraisal-report.107580/page-3 ; https://appraisersforum.com/forums/goto/post?id=3613052 — 6-8 hrs modal (21/51); ROV ~8% (one appraiser). Tier: forum (anecdote).
43. **DwellWorks / Mortgage Research on ROV outcomes.** https://blog.dwellworks.com/the-dos-and-donts-of-addressing-a-reconsideration-of-value ; https://www.mortgageresearch.com/articles/reconsideration-of-value-appraisal/ — ~24% / "less than a quarter" change value. Tier: vendor.
44. **Colliers / Lev / Appraisersblogs on commercial fees and length.** https://knowledge-leader.colliers.com/robert-allen/the-different-types-of-appraisal-options/ ; https://lev.co/blog/commercial-real-estate-appraisals ; https://appraisersblogs.com/commercial-appraisal-reports-how-much-do-they-cost — $4-5k vs $2.5-3.5k; 50-150+ pages. Tier: trade.
45. **Prior Mercedes briefs.** wiki/raw/agents/mercedes/2026-09-12-title-beachhead.md (363 title establishments); wiki/raw/agents/mercedes/2026-09-21-njny-pm-beachhead.md (2,046 PM establishments). Tier: internal.
46. **Single-firm private appraisal pricing page.** https://orca-piccolo-ghag.squarespace.com/pricing-services-appraisals — estate/tax appeal from $575. Tier: firm site. Internal-only.
47. **NAR letter to FHFA re AMC minimum standards (2025-09-19).** https://www.fhfa.gov/sites/default/files/2025-09/2025.9.19%20NAR%20Letter%20to%20FHFA%20Re%20AMC%20Minimum%20Standards.pdf — no adequate system for appraiser complaints about AMCs. Tier: primary.

### Triangulation notes
- **~50 in-band NY firms.** CBP NY 5-49 employees = 50 establishments [1], and NY DOS roster downstate multi-licensee firms = 65, ~50 after removing national/bank/variant rows [5]. They converge by different definitions: employer establishments vs firms with 2+ licensees. CBP is statewide, the roster count downstate only, so the roster-side figure is a floor for statewide.
- **Appraiser decline.** ASC report [2] and a secondary write-up agree on 89,618 / 65,857. Confirmed.
- **UAD 3.6 dates.** Freddie FAQ [8], HousingWire [9] and ABA [10] agree on 2026-11-02 and the 2027-05-19 exception. Confirmed. The Jun 27 vs Jun 28 resubmission cutoff conflicts and is unverified.
- **Waiver share rising.** [15] (28%) and [16] (~23%) are two outlets on one AEI dataset, not independent data. Direction is confirmed; the level is single-dataset.
- **Revisions rising.** NAR [22] measures complaint share and Reggora [23] measures multi-submission rate. Different constructs, same direction. STRATMOR's ~25% was Reggora-commissioned, so it isn't independent.
- **AMC take.** [40] (35-50%+) vs [39] (61-84%) disagree by ~2x. Not averaged. Both internal-only.
- **Commercial fees.** Colliers $4-5k vs Lev $2.5-3.5k [44] disagree. Reported as a $2.5-5k working range, not a point estimate.
- **Originations.** MBA $2.1T [18] and Fannie $2.12T [19] agree for 2026. They diverge on 2027 ($1.99T vs $2.28T Sep / ~$1.87T Oct unverified).
