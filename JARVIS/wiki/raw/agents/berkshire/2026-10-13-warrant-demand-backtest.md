---
agent: berkshire
query: WARRANT (AI-native EU CRA vulnerability handling) demand validation + GDPR-tooling historical analog + UK PSTI counter-analog + 14-day distribution GO/KILL gate
date: 2026-10-13
lanes_covered: "1"
top_find: WARRANT's wedge backtests like GDPR's breach-notification slice (RadarFirst, $6.2M Series A), not OneTrust. CRA tooling demand is real (615,272 makers; LF 2026 says 66% are unfamiliar with the CRA, up from 62%), but the Art. 14 judgment slice is low-frequency and already priced at EUR 99/mo by CVD Portal and EUR 630/yr by the Commission. Demand for the wedge is WEAK.
top_conviction: watch
finds: 1
---

# WARRANT: the CRA market is real, the wedge is the slice GDPR never paid for

## Restate
This is a targeted Lane-1 pass on one venture, run on Kenneth's 2026-10-13 instruction to test demand before any code is written. It covers five things: buyer and job, bottom-up demand evidence, a historical backtest (GDPR compliance tooling 2016-2018 and after, mapped onto CRA's 2024 → 2026 → 2027 timeline, plus one counter-analog), a verdict, and the 14-day distribution gate. Lanes 2-4 are not covered. Nobody was contacted and no product code was written. The thresholds section was written first, at ~17:00 ET, so the founder launch kit could wire MEASURE.md. It is unchanged below.

## What changed since last run
- **Prior WARRANT work** (`2026-10-04-warrant-ot-conduit-diligence.md`, `22-cra-sizing-exit.md`, the ratified 10-04 kill condition) sized the CRA wedge at about $115-290M realistic and a ~$1.5M services exit: LEANING NO. Nothing in this run reverses that. The backtest adds a reason: the history of the GDPR market says the notification-clock slice is the small one.
- **New, decided today:** `decisions/2026-10-13-warrant-muster-distribution-first.md` lets WARRANT go public from Kenneth's founder account before co-founder talk 1. The 10-04 hard stops and the 2026-12-15 kill check are unchanged.
- **Re-checked today:** CVD Portal still lists EUR 0 / 99 / 299 a month, with Enterprise on quote (pricing page, 2026-10-13). ENISA has published **no** count of Single Reporting Platform notifications since the 2026-09-11 switch-on (searched 2026-10-13). The Linux Foundation's 2026 readiness report is new evidence; it was published after the 22- sheet's sources were read.

## Lane 1 — Uncreated / nascent markets

### 1. WARRANT: done-for-you "exploited and in our build" judgment plus fix-with-proof for CRA Art. 14
**Conviction: watch.** Demand for the wedge is **weak**. Demand for CRA tooling as a category is **moderate to strong**, and it is being served by others.

#### 1a. Buyer and job
- **Who signs:** the head of product security, CTO or VP Engineering at a maker of hardware or software products sold in the EU. The first target is the mid-market maker (50-250 staff) with no dedicated PSIRT (product security incident response team). The second is the non-EU software maker (250-1,000 staff) selling into the EU (`launch/POSITIONING.md`; 22- §1).
- **Whose budget:** product-security or engineering budget. Where no such line exists, it comes from the product-compliance/CE-marking budget (inference; no buyer has confirmed a budget line).
- **The job:** inside 24 hours of becoming aware, decide whether a vulnerability is actively exploited and present in the shipped build, file the early warning through the maker's own named representatives in ENISA's Single Reporting Platform (SRP, no API), then fix it and prove closure for the 14-day final report.
- **How many firms:**

  | Population | Count | Basis | Tier |
  |---|---|---|---|
  | All manufacturers/products in scope | **615,272**, 99.58% SMEs | Commission impact assessment SWD(2022) 282 §5.1.1.3 | primary (read in 22-) |
  | Large (250+) | ~2,584 | 0.42% of the above (arithmetic) | primary + arithmetic |
  | EU medium makers (50-249) | 6,100-10,700, base ~8,400 | Eurostat SBS × an assumed digital share | inference (22-) |
  | Medium with no PSIRT | ~4,300-9,700, base ~6,700 | assumed 70-90% | inference (22-) |
  | Non-EU makers bound | no count exists | 22- used a 0.5-1.5x multiplier, "invented scaffolding" | UNSOURCED |

  Small (10-49) and micro makers are not the market. Art. 64(10) bars fines on them for missing the 24h deadlines (primary, via 22-).

#### 1b. Demand evidence, bottom-up
| Signal | Figure | Date | Source / tier |
|---|---|---|---|
| Obligation live | Art. 14 reporting applies from **2026-09-11**; full application **2027-12-11** | Reg. (EU) 2024/2847, Art. 71 | primary (mirror read in POSITIONING) |
| Platform live, no API | ENISA switched the SRP on **2026-09-11**; no reporting API at launch | 2026-09-14 | Help Net Security (trade); ENISA SRP FAQ Q15 (primary, via 22-) |
| Report volume | **No published count** of SRP notifications | searched 2026-10-13 | UNSOURCED |
| Awareness gap | **66%** of respondents unfamiliar with the CRA in 2026, up from **62%** in 2025; 72% in US/Canada | report early June 2026, blog 2026-06-19 | Linux Foundation Research (trade/primary research; the sample is the open-source community, not makers only; n not shown on the page) |
| Maker readiness | **32%** produce SBOMs for all products (unchanged); **41%** of manufacturers expect full compliance by Dec 2027; **39%** "entirely uncertain"; 51% passively rely on upstream for fixes (46% in 2025) | 2026 | same LF report |
| Regulator's own cost | **EUR 4,410 one-off + EUR 630/yr per maker** for reporting; ~EUR 0.39bn/yr across all makers | 2022 | SWD(2022) 282 Table 11 (primary, read in 22-) |
| Live spend on substitutes | CVD Portal: Free / **EUR 99/mo** Reporting (Art. 14 workflow, SRP-ready package) / **EUR 299/mo** Compliance / Enterprise quote (AI triage) | re-checked 2026-10-13 | cvdportal.com/pricing (primary) |
| | HackerOne median **$41.5k/yr** across 316 purchases | Feb 2026 | Vendr (scraped, via 22-) |
| | Fractional CISO median **$200/h** | 2026 | GoFractional (scraped, via 22-) |
| Competitor traction | ArmorCode CRA module: 24h/72h/14d clock tracking, VEX, agentic AI; Wabtec CPSO named | 2026-06-17 | Help Net Security (trade), via 18- |
| | Finite State managed CRA service; Quectel named; ~$69.5M raised over 6 rounds | 2026-09-10; 2024-03 | vendor PR reprint (trade); CB Insights (scraped) |
| | Drata CRA framework (22 Annex I requirements) | 2026-09-29 | vendor (primary), via 18- |
| | ONEKEY "CRA Fast Start" | 2026-06-02 | vendor, via 18- |
| | CRACI (Helsinki) **EUR 1.4M pre-seed**, Lifeline Ventures lead; CI/CD-native SBOM + CRA docs | 2026-05-19 | BeBeez, TheSaaSNews, Startuprise (trade, three outlets agree) |
| Job postings naming CRA | **not measured this run** | | UNSOURCED |
| Search interest | **not measured** (Google Trends isn't machine-readable from this box) | | UNSOURCED |
| RFPs / tenders | none found; EU TED not searched | | UNSOURCED |
| Willingness to pay for WARRANT's slice | **zero measured**: no buyer conversation, no LOI | 2026-10-13 | internal (10-04 decision) |

**Read:** the obligated population is huge and under-prepared, and the readiness gap widened between 2025 and 2026. That is real category demand. But every priced data point sits at the workflow-tool level (EUR 99-299 a month) or the Commission's EUR 630 a year. Nothing priced sits at WARRANT's assumed EUR 15-60k ACV, except bug-bounty platforms, which do a different job.

#### 1c. Backtest: GDPR as the analog, UK PSTI as the counter-analog

**The timelines, side by side**

| Milestone | GDPR (Reg. 2016/679) | CRA (Reg. 2024/2847) |
|---|---|---|
| Adopted / in force | 2016-04-27 / 2016-05-24 | 2024-10-23 / 2024-12-10 (OJ 2024-11-20) |
| First hard obligation | 2018-05-25, everything at once | 2026-09-11, Art. 14 reporting only |
| Full application | 2018-05-25 (24 months after entry into force) | 2027-12-11 (36 months after) |
| Where "today" sits | 2026-10-13 is 61% of CRA's runway, which is GDPR's **Aug 2017** pro rata or **Mar 2018** by calendar months | |
| First headline fine | CNIL, EUR 50M on Google, **2019-01-21** (8 months after application) | none yet |

**What GDPR's tooling market did**

| Measure | Before enforcement (2016 to 2018-05) | After (2018-05 onward) | Source / tier |
|---|---|---|---|
| Vendor count (IAPP vendor report) | **44** in the first 2017 edition (99 by a later 2017 update) | 225+ (2019, secondary) → 304-343 (2020) → 356 (2021) → **364** (2022, last edition) | IAPP (primary for 2017/2021/2022; 2019 via RadarFirst, scraped) |
| VC into privacy startups | **>$497M** in 2017; **>$506M** in Q1-Q3 2018 | Crunchbase's "~$10B" for 2019 uses a broader sector definition and isn't comparable | PitchBook via The Information (trade); Crunchbase (trade) |
| The winner's capital | OneTrust, incorporated June 2016, **bootstrapped** | First outside money: **$200M Series A at $1.3B, July 2019**, 14 months after application; 3,000+ organisations and 1,000 staff at the time | TechCrunch + Gunderson (trade, two outlets agree) |
| The winner's scale | | **14,000+ customers; >$500M ARR expected in 2024; FCF positive** | OneTrust press release 2024-05-21 (primary) |
| Buyer adoption | IAPP's 2017 forecast: 75,000 DPOs needed worldwide, ~28,000 in Europe | **~500,000** organisations registered DPOs in Europe by May 2019 (extrapolated from 376,306 in 12 states) | IAPP 2019-05-16 (primary, an estimate) |
| Obligation volume | | **>89,000** breach notifications and **>144,000** queries/complaints in year one | EDPB 2019-05-22 (primary) |
| A late winner | | Securiti, founded **2019** (after application), raised >$156M; Veeam agreed to buy it for **$1.725B** (Oct 2025) | CyberScoop, Yahoo Finance (trade) |
| **The notification-clock slice** | RADAR (RadarFirst) spun out Aug 2016 with a **$6.2M Series A** | Undisclosed Vista Equity strategic investment Nov 2018; revenue ~**$11.6M** | Xconomy (trade); RadarFirst site; Latka (scraped, unverified, and it contradicts the funding record) |

**Lessons from the analog, in order of weight**
1. **The obligated population buys, and overshoots forecasts.** DPO registrations ran ~18x IAPP's European forecast. Apply that to CRA's 615,272 makers and the category will be large.
2. **The money arrived after enforcement, not adoption.** VC into privacy was ~$0.5B a year before the cliff. OneTrust took its first dollar 14 months after application, after the first headline fine. On the CRA clock that points to **2028-2029** for the funding wave, after the 2027-12-11 cliff and after the first Art. 14 or Annex I fines.
3. **The winners owned high-frequency, recurring workflows**: consent on every page view, subject-access requests, records of processing. They were already operating before the cliff. In CRA, the equivalent recurring work is SBOM upkeep, Annex I vulnerability handling, technical documentation and conformity assessment. SCA/ASPM/SBOM vendors already own that work, and four have shipped CRA modules (table 1b).
4. **The notification-clock slice stayed small, even at volume.** GDPR generated more than 89,000 breach notifications in its first year. The vendor built for the 72-hour clock, RadarFirst, raised $6.2M plus an undisclosed strategic round and reports about $11.6M revenue (unverified). Notification became a module inside the platforms. **WARRANT's wedge is the CRA version of that slice**, at a far lower event rate: 0-5 Art. 14 filings a year per maker (22- §2, inference) against 245 KEV entries in all of 2025.
5. **Late entry is survivable only with capital and the next wave.** Securiti started a year after GDPR applied and won by riding data security and AI governance with >$156M. A services wedge run by a part-time founder is not that path.

**Counter-analog: the UK PSTI product security regime (in force 2024-04-29). A rule that did not create a tooling market.**
- **What it requires:** no default passwords, a vulnerability disclosure policy, and a published minimum security-update period for consumer connectable products. It is the closest legal cousin to CRA's vulnerability-handling duties. Compliance is a self-declared Statement of Compliance with no third-party assessment (gov.uk guidance; Cooley, Bird & Bird; trade).
- **The cost it created:** the Regulatory Policy Committee validated an **EANDCB (equivalent annual net direct cost to business) of GBP 21.8M a year** (2019 prices, 2020 PV) for the whole regime, across all UK business (RPC opinion RPC-DCMS-4353(4), March 2023; read from the PDF; primary).
- **Enforcement:** the OPSS page for this regime lists the enforcement *powers*, not any individual action (page last updated 2025-08-08; the parent "enforcement actions" collection was not checked). Mondaq notes that "limited information is available as to what enforcement posture the OPSS is taking" (trade).
- **Market:** one targeted search found **no venture-funded company whose primary product is PSTI compliance**. Multi-framework platforms such as Certivo list PSTI as one framework among many. This is absence of evidence from one search, labelled as such.
- **Why no market:** the duties are one-off design changes plus a web page, self-declared, cheap in aggregate (GBP 21.8M a year nationally) and not visibly enforced. There is no recurring workflow to sell into.

**Mapping both onto CRA**

| CRA duty | Shape | Analog it resembles | What that predicts |
|---|---|---|---|
| Annex I security requirements, SBOM, technical documentation, conformity assessment (from 2027-12-11) | Recurring, documented, third-party-assessed for some classes, fines up to EUR 15M / 2.5% | GDPR's consent/DSAR/records platforms | A real, large tooling market. **Incumbents are already in it** |
| Art. 14 reporting (from 2026-09-11): WARRANT's wedge | Low frequency, self-filed, costed at EUR 630/yr by the Commission, a EUR 99/mo workflow already exists | GDPR's breach-notification slice and PSTI's disclosure-policy duty | A module or a small company. Not a venture outcome |

**Backtest result:** on the record of the closest analog, CRA as a category should produce a OneTrust-scale outcome for someone, most likely an incumbent SBOM/ASPM vendor, with the funding wave after 2027-12. The slice WARRANT targets resembles the two cases where regulation did not produce a large standalone vendor. The backtest supports the 22- sheet's LEANING NO. It does not overturn it.

#### 1d. Verdict: demand **weak** for WARRANT's wedge (moderate-to-strong for CRA tooling generally)
**Three strongest signals for**
1. The duty is live and binds a huge, under-prepared population. Art. 14 has applied since 2026-09-11 across 615,272 makers. Medium makers get no 24h fine relief. LF 2026 found awareness falling, not rising (66% unfamiliar).
2. The GDPR analog says obligated populations buy more than forecast (DPO registrations ran ~500k against ~28k forecast for Europe).
3. Capital and incumbents validate the category. Four vendors shipped CRA modules between June and September 2026, CRACI raised EUR 1.4M, and Finite State names a CRA customer.

**Bear case (the strongest version)**
- The wedge is the low-frequency slice. That slice is priced at EUR 630 a year by the regulator and EUR 99 a month by a live tool.
- In the best historical analog, the equivalent slice produced a ~$6M-raised, ~$12M-revenue company (unverified), even with 89,000 events in year one.
- The recurring work, where GDPR's money went, is already owned by funded incumbents.
- A founder-led service exits at 0.7-1.2x revenue (22-, single broker source).
- There is no team. The deliverable carries reliance liability, and the hard stops forbid touching customer data.
- **The distribution test is structurally mismatched.** Kenneth's founder account reaches US students and finance contacts, not EU product-security leads. The most likely 14-day outcome is NO-READ, and that would measure the audience, not CRA demand.

**What breaks the thesis (kill conditions)**
- The 14-day test reads KILL, or reads NO-READ with no channel fix approved by `/decide` (gate below).
- The ratified 10-04 condition: no signed full-time co-founder plus 2 of 5 priced LOIs by **2026-12-15**. The 2026-11-15 tripwire also stands.
- The Commission FAQ's strict reading (report only if exploited *in your product*) is confirmed in the FAQ text itself. That pushes per-maker filings toward zero.
- ENISA ships an SRP API, or ArmorCode, Finite State or CVD Portal documents staff-delivered 24h triage with closure evidence.

**What would flip it to research-deeper:** priced LOIs at EUR 25k or more (the 10-04 leg b); pilot logs showing 20+ "in our build?" judgments a year per maker; or a published fine against a medium maker for a missed 24h warning.

**Hold-forever / fit:** not a holdco build on current evidence. If CRA demand proves real, the better holdco exposure is owning or partnering with the recurring-workflow layer, not running the on-call judgment.

## The 14-day distribution test gate (FINAL, written 17:00 ET, unchanged)

### Shared frame (identical to MUSTER's, so both ventures are scored the same way)
- **Window:** 14 consecutive days from the first WARRANT post (Day 1). If Day 1 is 2026-10-14, Day 14 is 10-27 and scoring is 10-28, the decision's kill check (`decisions/2026-10-13-warrant-muster-distribution-first.md`).
- **What Kenneth logs daily (MEASURE.md):**
  - impressions per WARRANT post per platform (X, LinkedIn, Instagram native analytics);
  - link clicks;
  - form views and submissions by tagged source (x / li / ig);
  - for every submission, role, company and the qualifying answer;
  - every inbound DM, comment or email, classified as below;
  - for each WARRANT LinkedIn post, the top viewer locations and industries from LinkedIn's post analytics.
- **Classification rules, fixed before any data:**
  - **Qualified signup (QS):** role and company are on the ICP list below; the company is checkable on a public page; Kenneth did not personally ask them to sign up; they are not a pre-test personal contact; they do not work for a competitor. Kenneth checks by looking only. He never contacts a signup to qualify them, and never asks for or accepts an SBOM or vulnerability data (10-04 hard stop).
  - **Qualified inbound ask (QIA):** an unsolicited message from a QS-eligible person asking for access, a design-partner slot, pricing or a call. Likes, "congrats" and "cool" do not count.
  - **Venture impressions:** the sum over every WARRANT post on X, LinkedIn and Instagram in the window.
- **Validity floor (the test is READABLE only if all three hold):**
  1. at least **8,000** WARRANT impressions;
  2. at least **100** form views;
  3. on at least 3 WARRANT LinkedIn posts, at least **10%** of viewers in EU locations or in a target industry (computer hardware, software development, industrial machinery, electrical or electronic manufacturing, IT security), per LinkedIn's post demographics.

  If any of the three fails, the result is **NO-READ**: the test measured Kenneth's audience, not CRA demand. NO-READ means no build. A second window needs a `/decide` entry that names the channel change.
- **How the rates were set (benchmark-implied baseline).** Signups per 1,000 impressions is roughly link CTR × form conversion × ICP share.
  - Form conversion: Unbounce's median landing-page conversion is **6.6% across all industries and 3.8% for SaaS**, from 57M+ conversions (Unbounce Conversion Benchmark Report, 2024 edition by its image labels; the page shows no year in text).
  - Link CTR: I found **no published organic benchmark**. LinkedIn's paid sponsored-content CTR band of 0.44-0.65% (trade, cleverly.co, 2026) stands in. ASSUMPTION ~0.5%.
  - ICP share of signups: ASSUMPTION 50%. UNSOURCED.
  - Result: 0.5% × 6.6% × 50% ≈ **0.17 QS per 1,000 impressions** for an average page shown to an average audience. GO needs about 4x that. KILL is anything at or below it.
- **Why not the decision's default (KILL below 25 target-role signups).** At 10,000 impressions, 25 QS is 2.5 per 1,000, about 15x the benchmark-implied rate. As a KILL line it would kill a venture with real demand most of the time, because reach, not demand, would bind. I keep 25 as the **strong-GO** marker instead.
- **Secondary diagnostics (logged, never gating):**
  - LinkedIn engagement rate by impressions, against Socialinsider's 5.20% (business pages, 1.3M posts, 2025 data, published 2026-03-16; personal profiles are not in that sample).
  - Instagram engagement by followers, against Socialinsider's 0.48% overall and 0.55% for carousels (35M posts, 2025 data).
  - Saves per reach: no verified benchmark found (UNSOURCED), so saves are logged but not scored.

### WARRANT-specific rules
- **QS-eligible (maker side):** product security or PSIRT lead; AppSec or vulnerability-management lead; CTO, VP or head of engineering; product compliance or regulatory lead. The company must make hardware or software products sold in the EU (a manufacturer, not a SaaS-only or services firm) and have 10+ staff. **Core segment:** 50-1,000 staff, where 22-cra-sizing-exit.md puts the ACV.
- **INFLUENCER (logged, never QS):** CRA counsel, consultants, notified bodies, auditors, security vendors. Staff of CVD Portal, Finite State, ArmorCode, Drata or any other CRA tool are excluded entirely.
- **Qualifying question (single choice):** "Since 11 September 2026, has your team had to decide whether an actively exploited vulnerability affects a product you sell in the EU?" Options: yes, more than once / yes, once / not yet / not sure we're in scope. A **"yes" is a past-tense event**, the strongest signal a form can carry before a product exists.

| Outcome | Rule (READABLE test only) |
|---|---|
| **GO** (all must hold) | ≥ **10 maker-side QS**; ≥ **0.75 QS per 1,000** WARRANT impressions; ≥ **3 QS in the 50-1,000-staff core segment**; ≥ **2 QS answering "yes"**; ≥ **2 QIA** |
| **Strong GO** | ≥ 25 maker-side QS with ≥ 8 in the core segment |
| **KILL** (any one) | QS rate **< 0.20 per 1,000** impressions; OR **≤ 2 maker-side QS** in total |
| **HOLD** | Anything between GO and KILL. No build. A second window only by `/decide` |
| **NO-READ** | Fails the validity floor (reach, form views or EU/target-industry share). No build |

- **What a GO does and does not do (binding):** GO sends WARRANT to `/greenlight` with this evidence and gives Kenneth a co-founder recruiting pitch.
  - It does **not** count toward the ratified 2026-12-15 kill condition (a signed full-time co-founder plus 2 of 5 priced LOIs).
  - It lifts **no** hard stop. Before co-founder, entity and E&O all exist: no review, no SLA or on-call promise, no customer SBOM or vulnerability data (`decisions/2026-10-04-warrant-kill-condition.md`; the 10-13 decision keeps all of these).
  - The 2026-11-15 co-founder tripwire is unchanged.

## Lane 2 — High-margin businesses (build or acquire)
Not covered this run (targeted venture pass). One note: if WARRANT is ever run as a service, it is a second cashflow consultancy next to Auctus (22-), and it should be judged on Lane-2 terms (services margin, 0.7-1.2x exit), not venture terms.

## Lane 3 — Under-the-radar equities
Not covered this run.

## Lane 4 — Lifetime portfolio moves
None. `portfolio-ledger.md` not touched.

## The one move this week
**Don't spend WARRANT's 7 distribution days on audience you don't have.** The highest-information action costs no build and no contact: before Day 1, pull LinkedIn's demographic panel on Kenneth's last 5 posts. If EU and target-industry viewers are under 10%, the WARRANT leg will read NO-READ by construction. Kenneth should then decide via `/decide` whether to (a) run it anyway as an audience test, or (b) give WARRANT's posting days to MUSTER and let the 2026-11-15 co-founder tripwire decide WARRANT. Separately, a desk task for ANVIL with zero Kenneth-hours: count "Cyber Resilience Act" job postings on one public job board, logged out, and re-check ENISA for a first SRP volume figure. Those are the two demand signals this brief marks UNSOURCED.

## Where I'm uncertain
- **The GDPR-to-CRA mapping is an analogy, not a law.** CRA phases its duties (reporting first) where GDPR applied all at once, and CRA has third-party conformity assessment for some product classes, which GDPR lacked.
- **RadarFirst's scale is weakly sourced.** The $6.2M Series A is trade-sourced. Vista's amount is undisclosed. Latka's $11.6M revenue is scraped, and it contradicts the funding record (Latka calls the company bootstrapped). The lesson ("the notification slice stayed small") rests on the absence of any large notification-only vendor, not on that one number.
- **PSTI "no market" is absence of evidence** from one targeted search plus the OPSS page. A PSTI-specific vendor I didn't find would weaken the counter-analog.
- **The LF 2026 sample is the open-source community.** The page didn't show n or fieldwork dates. Maker-specific percentages come from a sub-population of unknown size.
- **The IAPP 500k DPO figure is an extrapolation** from 12 states, and it mixes "organisations" with "registrations".
- **Privacy VC totals use inconsistent definitions** (PitchBook ~$0.5B for 2017 vs Crunchbase ~$10B for 2019). I used only the PitchBook pre-cliff figures, for direction.
- **The threshold arithmetic rests on an assumed ~0.5% link CTR and a 50% ICP share**, both UNSOURCED. If Kenneth's real CTR differs, the rate thresholds still hold, because they are per 1,000 impressions and the arithmetic only set where they sit.
- **Not measured:** job postings, search interest, RFPs.

## Sources
Accessed 2026-10-13 unless noted. Internal: `os/forge/ventures/warrant/launch/POSITIONING.md`; `os/forge/research/cyber-2026-10/18-cra-and-cicd-teardown.md`, `22-cra-sizing-exit.md` (sources there accessed 2026-10-04); `decisions/2026-10-04-warrant-kill-condition.md`; `decisions/2026-10-13-warrant-muster-distribution-first.md`.

1. **CVD Portal, pricing.** https://cvdportal.com/pricing — EUR 0/99/299/quote tiers, re-checked. Tier: primary.
2. **Linux Foundation, "The CRA Readiness Reality: What Changed (and What Didn't) Between 2025 and 2026?" (2026-06-19).** https://www.linuxfoundation.org/blog/the-cra-readiness-reality-what-changed-and-what-didnt-between-2025-and-2026 — awareness, SBOM and manufacturer-readiness figures. Tier: trade (primary research by a non-neutral body).
3. **Help Net Security, ENISA launched the CRA Single Reporting Platform (2026-09-14).** https://www.helpnetsecurity.com/?p=384510 — SRP switched on 2026-09-11. Tier: trade.
4. **European Commission, CRA impact assessment SWD(2022) 282** (read in 22-). https://eur-lex.europa.eu/resource.html?uri=cellar:af2401a4-34e9-11ed-9c68-01aa75ed71a1.0001.02/DOC_1&format=PDF — 615,272 makers; EUR 630/yr reporting. Tier: primary.
5. **BSI / Clifford Chance / presencis on CRA dates.** https://bsigroup.com/en-US/insights-and-media/insights/blogs/eus-cyber-resilience-act-cra-is-officially-published ; https://www.cliffordchance.com/hubs/tech-group-hub/tech-group/cyber-security/eu-cyber-resilience-act.html — OJ 2024-11-20, in force 2024-12-10. Tier: trade.
6. **CRACI EUR 1.4M pre-seed.** https://www.bebeez.eu/2026/05/19/craci-raises-e1-4-million-pre-seed/ ; https://www.thesaasnews.com/news/craci-raises-1-4-million-in-funding — Tier: trade.
7. **TechCrunch, OneTrust raises $200M at $1.3B (2019-07).** https://techcrunch.com/?p=1854355 ; Gunderson https://www.gunder.com/news/onetrust-raises-200m — bootstrapped until then; 3,000+ orgs; 1,000 staff. Tier: trade.
8. **OneTrust, TrustWeek 2024 momentum release (2024-05-21).** https://www.onetrust.com/news/onetrust-trustweek-2024-momentum/ — 14,000+ customers, >$500M ARR expected, FCF positive. Tier: primary (vendor).
9. **IAPP Privacy Tech Vendor Report pages.** https://iapp.org/resources/article/privacy-tech-vendor-report ; https://iapp.org/news/a/privacy-tech-vendor-report-v1-4-expands-as-quickly-as-the-marketplace — vendor counts 44 → 364. Tier: primary (industry body).
10. **IAPP, ~500,000 organisations registered DPOs (2019-05-16).** https://iapp.org/about/approaching-one-year-gdpr-anniversary-iapp-reports-estimated-500000-organizations-registered-dpos-in-europe — Tier: primary (industry body, estimate).
11. **EDPB, "1 year GDPR – taking stock" (2019-05-22).** https://edpb.europa.eu/news/news/2019/1-year-gdpr-taking-stock_pl — >89,000 breaches, >144,000 queries/complaints. Tier: primary.
12. **EDPB/CNIL, EUR 50M penalty on Google (2019-01-21).** https://edpb.europa.eu/news/national-news/2019/cnils-restricted-committee-imposes-financial-penalty-50-million-euros_ga — Tier: primary.
13. **The Information via BigID, VC into privacy startups (PitchBook).** https://bigid.com/?p=808 ; TechCrunch "Who's funding privacy tech" https://techcrunch.com/2021/04/20/whos-funding-privacy-tech — Tier: trade.
14. **CyberScoop, Veeam to acquire Securiti AI for $1.725B (2025-10).** https://cyberscoop.com/veeam-securiti-ai-acquisition/ — founded 2019, >$156M raised. Tier: trade.
15. **Xconomy, RADAR $6.2M Series A (2016).** https://legacy.xconomy.com/?p=331084 ; Latka https://getlatka.com/companies/radarfirst — Tier: trade / scraped.
16. **UK RPC opinion RPC-DCMS-4353(4), consumer connectable product cyber security (2023-03-02).** https://assets.publishing.service.gov.uk/media/64abdb531121040013ee655c/2023-03-02-RPC-DCMS-4353_4_-_Regulation_of_consumer_connectable_product_cyber_security___1_.pdf — EANDCB GBP 21.8M. Tier: primary (read from the PDF).
17. **OPSS, consumer connectable product security regulations enforcement page (updated 2025-08-08).** https://www.gov.uk/government/publications/opss-enforcement-enforcement-actions/consumer-connectable-product-security-regulations — Tier: primary.
18. **Mondaq, "The UK PSTI regime: implementation challenges".** https://admin.mondaq.com/uk/security/1534462/the-uk-psti-regime-implementation-challenges-faced-by-companies — Tier: trade.
19. **Unbounce, SaaS conversion benchmark.** https://unbounce.com/conversion-benchmark-report/saas-conversion-rate/ — 3.8% SaaS / 6.6% all industries. Tier: trade (vendor dataset).
20. **Socialinsider, LinkedIn benchmarks (2026-03-16) and Instagram benchmarks (2026-02-20).** https://www.socialinsider.io/blog/linkedin-benchmarks/ ; https://www.socialinsider.io/blog/instagram-benchmarks/ — Tier: trade.
21. **Cleverly, LinkedIn benchmarks (2026-04-02).** https://cleverly.co/blog/linkedin-benchmarks — sponsored-content CTR 0.44-0.65%. Tier: trade.

Brief landed at JARVIS/wiki/raw/agents/berkshire/2026-10-13-warrant-demand-backtest.md — ready to /ingest when you want it processed.
