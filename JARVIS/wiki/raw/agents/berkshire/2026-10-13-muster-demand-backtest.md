---
agent: berkshire
query: MUSTER (AI-native defense contract tape) demand validation + DoD-award event-study backtest + 14-day distribution GO/KILL gate
date: 2026-10-13
lanes_covered: "1"
top_find: DoD awards don't move the mapped stocks at announcement. Across 423 awards of $100M or more, 2022-2026, the mean 2-day abnormal return is -11bp (t -1.06, placebo p 0.14); for 237 awards of 1% of revenue or more it is -20bp (t -1.01). There is no event edge for the 90-day USAspending lag to destroy, and none for a defense.gov-speed feed to capture. One fragile post-lag lead (non-prime names, +311bp in days 63-83, placebo p 0.004) fails a Bonferroni correction across ~30 placebo tests. Demand for a paid feed is WEAK.
top_conviction: watch
finds: 1
---

# MUSTER: who got paid is public, and the market already knows

## Restate
This is a targeted Lane-1 pass on one venture, run on Kenneth's 2026-10-13 instruction to test demand before any code is written. It covers five things: buyer and job, bottom-up demand evidence, an event-study backtest on real USAspending award data and free daily prices, a verdict, and the 14-day distribution gate. Lanes 2-4 are not covered. Nobody was contacted and no product code was written. The analysis scripts sit in `os/forge/ventures/defense-intel/research/`.

This is a resumed run. The 16:17 reboot killed the first pass, which had cached 3.3 of 20 tickers of award data. This pass completed the pull (17,531 actions, 2022Q1 to 2026Q3) and ran the event study for the first time. The thresholds section was written first, at ~17:00 ET, so the founder launch kit could wire MEASURE.md. It is unchanged below.

**Not run:** `prototype/proxy.py`, the pre-registered free proxy P1 (obligations vs next-quarter revenue growth). The resume rule bars it while sibling agents run heavy jobs. During this run the box also hit its memory commit limit (a fork failed with 0xC000012D at 17:28). P1 stays NOT RUN and still sits at 18 tickers cached.

## What changed since last run
- **2026-10-09 line (watch):** "Kill: 20-ticker backtest shows no lead over consensus revisions, OR HighGround/Govini ships a ticker-level feed."
  - **The revisions test is still not run.** It needs paid consensus data.
  - **The returns test is now run.** There is **no announcement reaction** to DoD awards in the 20 mapped tickers (section 1c). That doesn't fire the 10-09 kill, which is about revisions. It does remove the "awards move stocks" pitch.
- **A ticker-level feed already ships**, though not from HighGround or Govini. ForcedAlpha's page (read 2026-10-13) shows **820 DoD contracts** from defense.gov's daily 5pm release, matched to tickers through "a curated mapping of 40+ defense primes and IT services firms". Five are shown free; the rest sit behind a Pro paywall with no price on the page.
- **HighGround's product is now described in its seed release** (2026-06-17): budget, procurement and vendor signals from more than 500 federal sources, delivered by chat, a structured API and an MCP endpoint, for investors, advisors, operators and sell-side firms (BusinessWire, trade).

## Lane 1 — Uncreated / nascent markets

### 1. MUSTER: DoD obligations resolved to the listed company they move, as a tape for A&D investors
**Conviction: watch.** Demand for a **paid** feed: **weak.** The backtest gives no event alpha. What is left to sell is convenience and entity resolution, priced like a data utility.

#### 1a. Buyer and job
- **Who pays:**
  1. a buy-side A&D or industrials analyst or PM at a hedge fund or long-only, through the fund's research/alt-data budget, often bought centrally by a data-sourcing team;
  2. sell-side A&D equity research, through the bank's research budget;
  3. defense-tech VC/PE diligence, through deal budgets.

  That is HighGround's stated buyer set as well.
- **The job:**
  - resolve DoD obligations to the listed parent: subsidiaries, JVs and consortium OTAs, where GAO found DoD recorded one consortium manager at **$7.2B** that went to five companies (GAO-21-501), with tracking still "Open - Partially Addressed" (GAO-22-105357) (primary, via the 2026-10-09 brief);
  - separate obligated cash from IDIQ ceilings;
  - track each ticker's run-rate against backlog and guidance.
- **How many:**
  - **Sell-side bench:** 23 analysts in the S&P Global consensus for LMT, and **23 for KTOS** as well (stockanalysis.com, updated 2026-10-09). The US A&D sell-side bench is a few dozen people with heavy overlap (inference).
  - **Buy-side A&D seats:** UNSOURCED. No count found.
  - **Defense-tech investors:** the investor count is UNSOURCED. The money is $35.4B across 415 deals in H1 2026 (PitchBook first look, trade, via POSITIONING).
- **How hard the job is, measured on the prototype:** over 90 days the prototype maps **$58.0B of $137.4B (42%)** of DoD obligations to the 20 tickers. Of that, $50.8B is mapped on the recipient's own name and $7.2B only through the parent field (`prototype/data/meta.json`). The rest belongs to private firms, JVs and unmapped recipients.

#### 1b. Demand evidence, bottom-up
| Signal | Figure | Date | Source / tier |
|---|---|---|---|
| Buyers' data budgets | **90%** of surveyed hedge-fund, PE and VC managers use alternative data (67% a year earlier); **89%** plan to raise alt-data budgets | released 2026-02-19 | Lowenstein Sandler 2025 Alternative Data Report (trade; n not on the page) |
| | 89% of data buyers expect alt-data budgets to rise or hold (n=171) | 2025-09-17 | Neudata 2025 report (trade, search summary) |
| Direct competitor, live and charging | ForcedAlpha: 820 DoD contracts, 40+ primes/IT services mapped, daily from defense.gov, Pro paywall, **price not shown** | read 2026-10-13 | forcedalpha.com/tools/dod-contracts (primary) |
| Funded competitor | HighGround **$6.5M seed** (Next Frontier Capital lead; Tandem, Fulcrum, Context); 500+ federal sources; chat/API/MCP; **pricing not public** | 2026-06-17 | BusinessWire, Pulse 2.0 (trade, two outlets agree) |
| Adjacent, government side | Govini >$100M ARR; Bain $150M growth investment | 2025-10-13 | Bain release, CNBC (trade, via POSITIONING) |
| Substitute price ladder | Quiver Quantitative: government-contract data inside a **~$10-25/mo** retail plan | 2026 | apis.io, findmymoat (scraped; the sources conflict; unverified) |
| | HigherGov: **$500 / $2,500 / $5,000 a year**, API in every tier (contractor-BD focus) | 2026 | highergov.com/nsn via search summary (vendor; page not opened) |
| | Bloomberg Government: **$5,700/user/yr** at launch | 2010 | Sunlight Foundation / Washingtonian (trade, stale) |
| Hobby substitutes | An Apify actor already maps USAspending recipients to tickers | 2026-10-09 | Berkshire brief (scraped) |
| Sell-side coverage density | 23 analysts on KTOS, the same count as LMT | 2026-10-09 | stockanalysis.com / S&P Global (scraped) |
| Job postings naming the problem | **not measured** | | UNSOURCED |
| Search interest | **not measured** | | UNSOURCED |
| RFPs | n/a: funds don't issue public RFPs for data | | n/a |
| Willingness to pay for MUSTER | **zero measured**: no buyer conversation | 2026-10-13 | internal |

**Read:** the buyer has budget, and two companies are already charging in the exact niche (ForcedAlpha) or next to it (HighGround). The only public prices for contract data run from ~$120 a year (retail) to $5,000 a year (HigherGov's top tier). MUSTER's own ladder assumes $300-900 per seat per month (ASSUMPTION, POSITIONING). Nothing public supports that rung unless the data carries alpha. Section 1c says it doesn't.

#### 1c. Backtest: do DoD award announcements move the mapped stocks?
**Design** (`research/event_study.py`; the design was fixed in code before the reboot and before any result existed. It was not pre-registered in TEST-PLAN.md, so treat it as exploratory.)
- **Events:** ticker-days of summed DoD obligations from USAspending (award types A-D, DoD awarding agency, the prototype's name+parent ticker map), top 60 actions per ticker-quarter, 2022Q1 to 2026Q3. That is **17,502** unique actions and **10,399** ticker-days.
- **Day 0:** the USAspending action date. DoD posts awards of $7.5M or more at ~5pm ET, so day +1 is the first full trading reaction.
- **Filters:** LARGE (event day ≥ $100M); MATERIAL (≥ 1% or ≥ 3% of FY2025 10-K revenue); and SMID (material events in the 13 non-prime names).
- **Non-overlap:** within each ticker, keep the largest event inside ±10 trading days.
- **Abnormal returns:** a market model against **ITA**, estimated on days [-260, -21]. Robustness checks use market-adjusted returns and a **SPY** market model.
- **Tests:** a cross-sectional t; a date-clustered t; and a placebo of 2,000 draws of random same-ticker dates away from events, with a centred two-sided p.
- **Prices:** Yahoo adjusted closes, 2021-01-04 to 2026-10-13, 20 tickers plus ITA and SPY.

**Results, 2022-2026 extended sample** (bp = basis points; full output in `research/event_study_results.json`)

| Sample | n | AR day +1 | CAR [0,+1] (announcement) | CAR [+63,+83] (first 21 days a USAspending reader can trade) | CAR [+63,+125] |
|---|---|---|---|---|---|
| LARGE ≥ $100M | 423 | +5.1 (t 0.78, p 0.74) | **-11.0** (t -1.06; clustered -0.52; p 0.14) | -3.6 (t -0.10; p 0.40) | -72.2 (t -1.06; p 0.16; placebo mean -163) |
| MATERIAL ≥ 1% of revenue | 237 | +1.8 (t 0.12, p 1.00) | **-20.4** (t -1.01; p 0.21) | +121.0 (t 2.13; p 0.0075) | +16.2 (t 0.13; p 0.17) |
| MATERIAL ≥ 3% of revenue | 69 | +2.4 (t 0.08, p 0.98) | -56.2 (t -1.23; p 0.087) | +99.7 (t 0.98; p 0.34) | +259.5 (t 1.10; p 0.09) |
| SMID, ≥ 1% of revenue | 106 | -6.1 (t -0.20, p 0.77) | -45.9 (t -1.11; p 0.18) | **+310.7** (t 2.90; clustered 2.87; p 0.004) | +95.2 (t 0.39; p 0.35) |

The prototype's 90-day window alone (A1, 2026-04 to 07) has n = 27 LARGE events: CAR[0,+1] is -10.4bp (t -0.20). It is too small to read.

**What it says**
1. **No announcement effect.** For all four filters, the 2-day CAR is zero to slightly negative, and every |t| is below 1.3. The first tradable day for a defense.gov-speed reader (day +1) is -6 to +5bp with placebo p of 0.74 or more. At 95% confidence, date-clustered, the data rule out an average 2-day pop larger than about **+30bp** for $100M+ awards and about **+34bp** for awards worth 1% or more of revenue. Two things explain the null: big awards are usually expected (backlog, earlier ceiling announcements, company releases), and 23 analysts per name price news fast.
2. **So the 90-day lag costs almost nothing in announcement alpha, because there is none to lose.** That cuts both ways. A USAspending-fed product loses at most the ≤ ~30bp upper bound. A defense.gov-speed product, ForcedAlpha's, captures no more on this evidence. **Event alpha is not MUSTER's product, at any speed.**
3. **One post-lag lead, and it is fragile.** SMID material events show +311bp in days 63-83 (placebo p 0.004). Diagnostics (`research/es_diagnostics.json`):
   - market-adjusted +392bp (t 3.78); SPY model **+222bp (t 1.85)**;
   - calendar-clustered by ticker × quarter, +319bp (t 2.78, 74 clusters);
   - leave-one-ticker-out, the minimum t is 2.15;
   - positive in 4 of 5 years, with **2024 at -80bp**;
   - driven by KTOS, AVAV, MRCY, PLTR and SAIC, while HII (32 events) is -93bp.

   Against it:
   - **It fails a Bonferroni correction** across the ~30 placebo-tested cells (6 samples × 5 windows; it needs p < 0.0017). MATERIAL ≥ 1%, the parent sample, gets p 0.0075 and fails too.
   - **It does not persist.** [+63,+125] is only +95bp (t 0.39), so days 84-125 give most of it back.
   - It follows a weak first quarter (CAR[0,+62] -357bp, t -1.69, no placebo for that window), so it may be a bounce, an earnings-timing artefact, or the 2023-2025 drone/AI re-rating of exactly these names.
   - Primes show nothing post-lag (-30bp, t -0.57).

   **Treat it as a hypothesis for an out-of-sample test, not a signal** (pre-registered below).
4. **The quarterly lead-lag leg is null.** This is exploratory, not the pre-registered monthly H2. Year-on-year obligation growth against ITA-adjusted returns, mean Spearman IC over 21 quarters and 18 tickers: same quarter **0.078 (t 1.45)**; next quarter **-0.011 (t -0.19)**; the quarter after the lag **0.066 (t 1.13)**. None clears TEST-PLAN's t ≥ 2.0 bar.

**Pre-registration of the one follow-up (written 2026-10-13 before any out-of-sample data was pulled; hand to kenny)**
- **H-SMID:** for KTOS, AVAV, MRCY, PLTR, CW, BWXT, PSN, CACI, SAIC, BAH, LDOS, HII and AXON, DoD action-days worth 1% or more of the prior fiscal year's revenue are followed by a positive mean CAR over trading days [+63,+83] against the ITA market model.
- **Out-of-sample data:** 2019Q1-2021Q4 actions (USAspending, same method, prices from 2018-01), plus every new event from 2026-10-14 onward.
- **PASS:** all four hold:
  1. mean ≥ **+150bp**;
  2. centred placebo p < **0.01**;
  3. calendar-clustered t ≥ **2.0**;
  4. mean > 0 under **both** the ITA and SPY models.

  Also report whether the effect concentrates in windows that contain an earnings date.
- **FAIL:** mean ≤ **+50bp** or placebo p ≥ **0.10**. Then the SMID hit was noise and MUSTER has no return signal on free data.

**Caveats on the design**
- Day 0 is USAspending's action date, not a timestamped defense.gov release. Unannounced modifications add noise and bias every estimate toward zero.
- ITA holds several of the primes, which partly self-benchmarks them; the SPY model is there to catch that.
- Long-window CARs carry the market-model intercept: random-date placebo means run -33 to -163bp over 21-63 days. Read every long window against its placebo mean, not against zero.
- Top-60-per-quarter truncation and the FY2025 revenue scale are fixed choices.
- Yahoo's licence is fine for research, not for a product.

#### 1d. Verdict: demand **weak** for a paid MUSTER feed
**Three strongest signals for**
1. **Someone is already paid in the exact niche, and a VC funded the adjacent one.** ForcedAlpha paywalls a ticker-mapped defense.gov tape, and HighGround raised $6.5M in June 2026 for defense capital-markets intelligence.
2. **The buyer has rising data budgets.** In the Lowenstein survey released 2026-02-19, 90% of fund managers use alt data and 89% plan to increase alt-data spend.
3. **The entity-resolution problem is real and measurable.** GAO-21-501's $7.2B consortium case is primary-sourced. The prototype resolves only 42% of 90-day DoD obligations to the 20 listed names, so clean resolution has research value even without alpha.

**Bear case (the strongest version)**
- The return evidence says DoD awards are not news to these stocks. That leaves no alpha story, and the $300-900/seat ladder loses its anchor. What remains prices like HigherGov ($500-5,000 a year) or a retail data app (~$10-25 a month).
- ForcedAlpha and an Apify actor show the barrier is near zero. HighGround is funded, broader (500+ sources, API, MCP) and sells to the same buyer.
- The buyer pool is small and well served: 23 sell-side analysts per name, and terminals.
- A student selling a trading input to funds faces a credibility gap and a securities-counsel question.
- USAspending is 90 days late, so the free version is a history product.

**What breaks the thesis (kill conditions)**
- The 14-day distribution test reads KILL or NO-READ (gate below).
- The pre-registered H-SMID test FAILS. Then there is no free-data return signal at all.
- TEST-PLAN §4 (kill check 2026-12-15): 5 buy-side conversations yield 0 who would pay at any rung, or the consensus-revision test fails H1 and H2 and 3 of 5 already have the data.
- HighGround or Govini ships a ticker-level obligations feed (the 10-09 condition).

**What would flip it to research-deeper:**
- H-SMID passes out of sample;
- the consensus-revision test (H1) shows mean IC ≥ 0.05 with t ≥ 2.0;
- the 14-day gate reads GO with ≥ 3 payer-role signups who already pay for a terminal, a feed or their own scraper.

**Fit to Kenneth:** the highest founder fit in the defense set. The buyer is the S&T and buy-side seat he is recruiting for. The content doubles as public proof-of-work in sector analysis, and that has career value even if the venture dies. That value must **not** be counted toward GO.

**Content guardrail from this backtest:** no post may imply that an award moves a stock. On this data the average award doesn't. "We tested 423 DoD awards of $100M+. The average 2-day move against the A&D index was -0.11%" is honest market commentary, and it is a stronger hook than a claim the data contradicts. It still needs the not-investment-advice line.

## The 14-day distribution test gate (FINAL, written 17:00 ET, unchanged)

### Shared frame (identical for MUSTER and WARRANT)
- **Window:** 14 consecutive days from the first MUSTER post (Day 1). If Day 1 is 2026-10-14, Day 14 is 10-27 and scoring is 10-28, the decision's kill check (`decisions/2026-10-13-warrant-muster-distribution-first.md`).
- **What Kenneth logs daily (MEASURE.md):**
  - impressions per MUSTER post per platform (X, LinkedIn, Instagram native analytics);
  - link clicks;
  - form views and submissions by tagged source (x / li / ig);
  - for every submission, role, company and the qualifying answer;
  - every inbound DM, comment or email, classified as below.
- **Classification rules, fixed before any data:**
  - **Qualified signup (QS):** role and company are on the ICP list below; the company is checkable on a public page; Kenneth did not personally ask them to sign up; they are not a pre-test personal contact (classmates, family, Auctus clients, recruiting contacts he has messaged); they do not work for a competitor. Kenneth checks by looking only. He never contacts a signup to qualify them.
  - **Qualified inbound ask (QIA):** an unsolicited message from a QS-eligible person asking for access, history, coverage of a ticker, pricing or a call. Likes, "congrats" and "cool" do not count.
  - **Venture impressions:** the sum over every MUSTER post on X, LinkedIn and Instagram in the window.
- **Validity floor (the test is READABLE only if both hold):** at least **8,000** MUSTER impressions and at least **100** form views. Below either, the result is **NO-READ**: the test measured distribution, not demand. NO-READ means no build. A second window needs a `/decide` entry that names what changes in the channel. It is not an automatic extension.
- **How the rates were set (benchmark-implied baseline).** Signups per 1,000 impressions is roughly link CTR × form conversion × ICP share.
  - Form conversion: Unbounce's median landing-page conversion is **6.6% across all industries and 3.8% for SaaS**, from 57M+ conversions (Unbounce Conversion Benchmark Report, 2024 edition by its image labels; the page shows no year in text).
  - Link CTR: I found **no published organic benchmark**. LinkedIn's paid sponsored-content CTR band of 0.44-0.65% (trade, cleverly.co, 2026) stands in. ASSUMPTION ~0.5%.
  - ICP share of signups: ASSUMPTION 50%. UNSOURCED.
  - Result: 0.5% × 6.6% × 50% ≈ **0.17 QS per 1,000 impressions** for an average page shown to an average audience. GO needs about 4x that. KILL is anything at or below it.
- **Why not the decision's default (KILL below 25 target-role signups).** At 10,000 impressions, 25 QS is 2.5 per 1,000, about 15x the benchmark-implied rate. As a KILL line it would kill a venture with real demand most of the time, because the founder account's reach, not demand, would bind. I keep 25 as the **strong-GO** marker instead.
- **Secondary diagnostics (logged, never gating):**
  - LinkedIn engagement rate by impressions, against Socialinsider's 5.20% (business pages, 1.3M posts, 2025 data, published 2026-03-16; personal profiles are not in that sample).
  - Instagram engagement by followers, against Socialinsider's 0.48% overall and 0.55% for carousels (35M posts, 2025 data).
  - Saves per reach: no verified benchmark found (UNSOURCED), so saves are logged but not scored.

### MUSTER-specific rules
- **QS-eligible roles:**
  - buy-side analyst, PM or research at a hedge fund, long-only, family office or multi-manager;
  - sell-side equity research or S&T covering A&D, industrials or government services;
  - defense-tech VC, PE or growth investor;
  - corporate development or strategy at a defense contractor;
  - alt-data or data-sourcing role at a fund.
- **Payer roles (subset):** buy-side, sell-side research and alt-data sourcing. These are the seats with a data budget.
- **Not QS (logged separately):** students (finance clubs included), retail investors (logged as RETAIL), journalists, and staff at HighGround, ForcedAlpha, Govini or Quiver.
- **Qualifying question (single choice):** "How do you track DoD contract awards by ticker today?" Options: not at all / defense.gov or press releases by hand / a terminal (Bloomberg, BGOV, FactSet) / a paid feed or tool (name it) / our own scraper or analyst. **Payer signal** = terminal, paid feed or own scraper, because they already spend on this job.

| Outcome | Rule (READABLE test only) |
|---|---|
| **GO** (all must hold) | ≥ **10 QS**; ≥ **0.75 QS per 1,000** MUSTER impressions; ≥ **3 QS from payer roles**; ≥ **3 QS** answering terminal / paid feed / own scraper; ≥ **2 QIA** |
| **Strong GO** | ≥ 25 QS with ≥ 8 from payer roles |
| **KILL** (any one) | QS rate **< 0.20 per 1,000** impressions; OR **≤ 2 QS** in total; OR **0 payer-role QS** |
| **HOLD** | Anything between GO and KILL. No build. A second window only by `/decide` |
| **NO-READ** | < 8,000 impressions or < 100 form views. No build |

- **Retail lane:** RETAIL signups never count toward GO. If RETAIL reaches **≥150** and ≥10% of them ask for alerts or history, that is evidence for a different, prosumer business priced like a retail data app. Flag it to `/greenlight` as a variant. Do not build MUSTER-pro on it.
- **What a GO does and does not do:** GO sends MUSTER to `/greenlight` with this evidence. It does not override `TEST-PLAN.md`: the pre-registered signal test (consensus-revision IC) and the 2026-12-15 five-buyer-conversation kill still stand.

## Lane 2 — High-margin businesses (build or acquire)
Not covered this run. One note: with no alpha, MUSTER is Lane-2-shaped, a small data utility. It should be judged on HigherGov-style economics ($500-5,000 a year per account, low support cost), not venture economics.

## Lane 3 — Under-the-radar equities
Not covered this run. The event study is not a stock idea. Nothing here is a buy or sell view on any named ticker.

## Lane 4 — Lifetime portfolio moves
None. `portfolio-ledger.md` not touched.

## The one move this week
**Hand the pre-registered H-SMID out-of-sample test to kenny before anyone looks at more data.** The inputs:
- `research/pull_actions.py`, pointed at 2019Q1-2021Q4 (about 240 USAspending calls, stdlib, light);
- a Yahoo price pull from 2018-01;
- `research/event_study.py` with the SMID filter;
- the PASS/FAIL lines above, which are fixed.

It is about an hour of light compute, run when the box has 1.2 GB free and no sibling is rendering. If it FAILS, MUSTER is a content-and-convenience play with no signal, and the 14-day gate is the only thing left to read. If it PASSES, the second step is to align the window to earnings dates. That second step is the first evidence that would justify talking to a fund at a price above HigherGov's. Kenneth should also fold the null announcement result into the Day-1 MUSTER post. It is the honest hook.

## Where I'm uncertain
- **Day 0 is not a release timestamp.** USAspending action dates usually match DoD's announcement date for large awards, but not always. If many day-0s are off by one, the "no announcement effect" read weakens slightly. A defense.gov-dated rerun would settle it, but defense.gov 403s automated fetches.
- **Event alpha is not the same thing as information value.** The revisions channel (TEST-PLAN H1) is untested, because consensus data is paid. A product could help analysts model revenue without moving prices on the day.
- **The SMID lead is exploratory, with ~30 placebo tests run.** It is reported because it is the only non-null cell, not because it is believed.
- **Competitor prices:** ForcedAlpha's and HighGround's prices are not public. Quiver's are third-party and conflicting. HigherGov's come from a search summary of its own page, which I did not open. BGOV's figure is from 2010.
- **The buyer count is thin.** Buy-side A&D seats and defense-tech investor counts are UNSOURCED. The "23 analysts" figure is one aggregator.
- **Alt-data budgets are survey-based.** Lowenstein's n is not on the page, and it pools PE and VC with hedge funds.
- **The thresholds rest on an assumed ~0.5% CTR and a 50% ICP share** (UNSOURCED). Because the rules are per 1,000 impressions, they don't depend on Kenneth's absolute reach.

## Sources
Accessed 2026-10-13 unless noted. Internal: `os/forge/ventures/defense-intel/POSITIONING.md`, `TEST-PLAN.md`, `channels.md`, `prototype/data/meta.json`, `prototype/data/proxy_obl.json`; `research/event_study.py`, `research/event_study_results.json`, `research/es_diagnostics.py`, `research/es_diagnostics.json`, `research/raw_usasp/actions_ext.json` (17,531 rows, 380 ticker-quarters); `JARVIS/wiki/raw/agents/berkshire/2026-10-09-ai-native-defense.md`; `decisions/2026-10-13-warrant-muster-distribution-first.md`.

1. **USAspending.gov API, `spending_by_transaction`** (DoD awarding agency, award types A-D, 2022Q1-2026Q3). https://api.usaspending.gov/api/v2/search/spending_by_transaction/ — the event set. Tier: primary.
2. **Yahoo Finance chart API, adjusted close, 20 tickers + ITA + SPY, 2021-01-04 to 2026-10-13** (cached 2026-10-13 in `research/raw_prices/`). https://query1.finance.yahoo.com/v8/finance/chart/ — returns. Tier: scraped (research use only).
3. **ForcedAlpha, DoD contracts tool.** https://www.forcedalpha.com/tools/dod-contracts — 820 contracts, 40+ mapped, Pro paywall. Tier: primary.
4. **BusinessWire, "HighGround Lands $6.5 Million in Seed Funding…" (2026-06-17).** https://businesswire.com/news/home/20260617410109/en/ ; Pulse 2.0 https://pulse2.com/highground-raises-6-5-million-to-build-intelligence-layer-for-defense-capital-markets/ — Tier: trade.
5. **Lowenstein Sandler, 2025 Alternative Data Report release (2026-02-19).** https://www.lowenstein.com/news-insights/firm-news/lowenstein-releases-2025-alternative-data-report-highlighting-rapid-ai-integration-rising-budgets-and-evolving-governance-demands — 90% use, 89% increase. Tier: trade.
6. **Neudata, 2025 industry report (2025-09-17).** https://www.neudata.co/blog/ai-adoption-doubles-as-alternative-data-budgets-surge-neudata-2025-industry-report — search summary only. Tier: trade.
7. **stockanalysis.com, LMT and KTOS forecasts (S&P Global consensus, updated 2026-10-09).** https://stockanalysis.com/stocks/lmt/forecast/ ; https://stockanalysis.com/stocks/ktos/forecast/ — 23 analysts each. Tier: scraped.
8. **HigherGov pricing (via search summary of vendor page).** https://www.highergov.com/nsn — $500/$2,500/$5,000 a year. Tier: scraped (vendor page not opened).
9. **Quiver Quantitative listings.** https://apis.io/providers/quiver/ ; https://www.findmymoat.com/vs/quiver-quantitative-vs-trendspider — ~$10-25/mo, conflicting. Tier: scraped.
10. **Washingtonian / Sunlight Foundation on BGOV pricing (2010-2011).** https://washingtonian.com/2011/04/04/is-bloomberg-government-the-next-washington-media-death-star/ ; https://sunlightfoundation.com/2010/10/16/the-price-of-access/ — $5,700/user/yr at launch. Tier: trade (stale).
11. **GAO-21-501 and GAO-22-105357** (via the 2026-10-09 brief). https://www.gao.gov/products/gao-21-501 ; https://www.gao.gov/products/gao-22-105357 — the consortium-OTA data gap. Tier: primary.
12. **Unbounce, SaaS conversion benchmark.** https://unbounce.com/conversion-benchmark-report/saas-conversion-rate/ — 3.8% / 6.6%. Tier: trade.
13. **Socialinsider, LinkedIn (2026-03-16) and Instagram (2026-02-20) benchmarks.** https://www.socialinsider.io/blog/linkedin-benchmarks/ ; https://www.socialinsider.io/blog/instagram-benchmarks/ — Tier: trade.
14. **Cleverly, LinkedIn benchmarks (2026-04-02).** https://cleverly.co/blog/linkedin-benchmarks — sponsored CTR 0.44-0.65%. Tier: trade.

Brief landed at JARVIS/wiki/raw/agents/berkshire/2026-10-13-muster-demand-backtest.md — ready to /ingest when you want it processed.
