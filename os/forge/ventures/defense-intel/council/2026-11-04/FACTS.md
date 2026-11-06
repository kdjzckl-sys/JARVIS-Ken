# MUSTER (defense-intel): fact pack (clerk, round 1)

Written 2026-11-05 by the clerk. Facts only. No opinion, no vote. Each line cites a source, and a line with no primary source is marked `UNSOURCED`. When a source states an opinion (for example berkshire's "weak"), it is attributed to that source and isn't the clerk's view. Web pages were read on 2026-11-05 unless noted otherwise.

---

## 1. Competitors and substitutes

| Player | What it does | Price (public?) | Funding / scale | Source |
|---|---|---|---|---|
| **ForcedAlpha** DoD contracts tool | Parses DoD's daily contract announcements (5 PM ET, business days, awards of $7.5M and up) and maps contractors to tickers through a curated mapping of "40+" defense primes and IT services firms. Each row is labelled new award, modification or IDIQ ceiling. The page lists 820 contracts. Five are free and the rest need Pro. The same site also offers a Graph Explorer, Terminal, Agents, API, MCP and a "Data Lab". | **Free** tier: 10 queries/mo. **Pro**: $299/mo, or $239/mo billed annually (= $2,868/yr). **Enterprise**: contact sales. The pricing page doesn't say whether the DoD tracker is part of Pro. The tracker page says "view all 820 with Pro". | Team, funding and user count are not stated on either page. UNKNOWN | [S1] [S2] |
| **HighGround** (highgroundai.com) | "Intelligence layer for defense capital markets": budget, procurement and vendor signals from 500+ federal sources, delivered through chat, API and integrations with AI assistants (Claude, ChatGPT). Sold to investment firms, contractors and advisors. One low-tier outlet says it surfaces spending signals "6-18 months early". | Not public | $6.5M seed on 2026-06-17, led by Next Frontier Capital (Tandem, Fulcrum, Context participating). Founder John Price was previously a diligence resource for defense PE/VC. Whether it ships a ticker-level obligations feed: UNKNOWN | [S3] [S4] [S5] [S6] |
| **Govini** | Defense acquisition and national-security analytics for DoD, the services and intelligence agencies. Government-side buyer. | Not public | >$100M ARR. $150M growth investment from Bain Capital on 2025-10-13. A search summary says revenue comes entirely from US federal customers (source page not opened). | [S7] |
| **HigherGov** | Federal opportunities, forecasts and market intelligence, focused on contractor BD. API in every tier. | Starter $500/yr (1 user), Standard $2,500/yr (up to 10 users), Enterprise custom. The page doesn't explicitly mention award data. Berkshire's 10-13 brief had cited a $5,000 tier. The live page shows "custom". | UNKNOWN | [S8] [R13] |
| **Quiver Quantitative** | A retail alt-data site with a government-contracts dashboard for listed companies, among 30+ datasets. | Third-party listings conflict: Premium ~$25/mo, API $10/mo and $75/mo. Not verified on quiverquant.com, and it's UNKNOWN whether contracts data is in the $25 tier. | Closed a $2M round (biztimes, date not read) | [S9] [S10] |
| **Bloomberg Government (BGOV)** | Policy news, legislative tracking, and federal spending and task-order data. Per-seat annual contracts. | Not published. $5,700/user/yr at launch in 2010 (stale). Competitor comparison pages put it at about $5,000–10,000+/yr per seat (marketing pages, low tier). | Part of Bloomberg Industry Group (~1,400 staff in 2023) | [S11] [S12] [S13] |
| **Deltek GovWin, GovDash, Pryzm, G2Xchange** | Contractor-side capture and BD tools. POSITIONING names these as a different buyer. | Not checked | Not checked | [R2] |
| **Thinknum** | An alt-data platform whose public-web datasets include government contracts. Sells to funds. | Not checked | Not checked | [S14] |
| **Apify actor (hobby tool)** | Maps USAspending recipients to tickers. | UNKNOWN | UNKNOWN | [R14] (berkshire 10-09, scraped) |
| **Terminals / consensus vendors** | Bloomberg (BEst), FactSet, Visible Alpha and LSEG I/B/E/S for consensus revisions. TEST-PLAN lists these as the paid input for the kill test. | "Paid. Not free." Price UNKNOWN | — | [R3] |

**What users do today with no product at all.** Berkshire's qualifying question (fixed 2026-10-13) lists the options: "not at all / defense.gov or press releases by hand / a terminal (Bloomberg, BGOV, FactSet) / a paid feed or tool / our own scraper or analyst" [R13]. Other inputs on file:
- DoD posts awards of $7.5M+ daily at defense.gov [S1].
- Primes report backlog, and big awards are announced (POSITIONING risk 2) [R2].
- USAspending is public and the API needs no key [R2] [R6].
- 23 sell-side analysts cover LMT and 23 cover KTOS (stockanalysis.com / S&P Global, scraped) [R13].
- "An analyst rebuilds the entity-to-ticker mapping by hand every quarter" (POSITIONING): UNSOURCED. No source is given in the file and none was found.
- How buy-side A&D analysts actually do this job today was not observed: 0 conversations [R5]. UNKNOWN.

---

## 2. Market size

**Bottom-up: the number of buyers.**

| Segment | Count | Source |
|---|---|---|
| Sell-side analysts per A&D name | 23 on LMT, 23 on KTOS (overlapping benches) | [R13] (stockanalysis.com, scraped) |
| Distinct US A&D sell-side analysts | "A few dozen" is berkshire's inference | UNSOURCED |
| Buy-side A&D analysts and PMs (the primary ICP) | No count found | UNSOURCED |
| Hedge funds worldwide | ~11,100 single-manager funds (an aggregator, not HFR) | [S15], weak tier. Industry capital was $5.15tn at end-2025 (HFR via Hedgeweek) [S16] |
| Defense-tech VC/growth investors | No investor count found. The money: $35.4B across 415 deals in H1 2026 | Count UNSOURCED. Dollars from PitchBook first look via POSITIONING (the page returned 403, trade tier) [R2] |

**Bottom-up: spend.**
- Investment managers spent about **$2.8bn on alternative data in 2025**, up ~17% y/y. The estimate rests on 2,805 datasets listed on Neudata Scout plus buyer surveys [S17]. Neudata's own February 2025 forecast for the same year was $3.3–15.4bn, so its estimates have moved a lot between reports [S17].
- 84% of organisations in Exabel's 2026 survey spend $0.5–2.5M a year on alternative datasets [S18].
- 90% of surveyed HF/PE/VC managers use alt data and 89% plan to raise budgets (Lowenstein, released 2026-02-19; n not stated) [R13].

**Price anchors per seat or account per year** (from section 1):

| Anchor | $/yr |
|---|---|
| Quiver | ~$120–300 (unverified) |
| HigherGov | $500 / $2,500 |
| ForcedAlpha Pro | $2,868 (annual) / $3,588 (monthly) |
| BGOV | ~$5,000–10,000 (competitor pages) |
| MUSTER ladder | $3,600–10,800/seat (rung 2) and $24k–72k/fund (rung 3). Every MUSTER price is ASSUMPTION, and no customer has seen one [R2] |

**Arithmetic, not a market estimate.** These figures use only the anchors above.
- $1M ARR takes about 400 accounts at HigherGov Standard, 349 at ForcedAlpha's annual Pro, 278 seats at $300/mo, or 93 seats at $900/mo.
- $2.8bn ÷ 2,805 listed datasets is about $1.0M per dataset. That's a mean over Neudata's two numbers. It is not a revenue figure for any vendor, and Neudata doesn't claim spend is spread evenly.

Sizing this bottom-up needs the number of buyers, which is the buy-side A&D count in the table above, and no source gives it. So **no bottom-up TAM can be computed from sourced numbers.**

---

## 3. Closest failed attempt

- **No dead company was found that sold a DoD-obligation-to-ticker feed to investors, with a stated cause of death.** Searches for government-contract alt-data shutdowns returned none (search, 2026-11-05).
- **Enigma Public**, a large public-data search library from Enigma Technologies, is "now defunct" per Wikipedia, and the company now sells data on businesses [S19]. The stated reason for dropping Enigma Public was not found. UNSOURCED.
- **Qineqt**, an alt-data provider to hedge funds, was "said to shut down" (Institutional Investor) [S20]. The snippet doesn't say whether it carried government-contract data, and the stated reason was not read. UNSOURCED.
- **7Park Data**, an alt-data vendor, reported 92% of its revenue from hedge funds. After Vista bought it in Dec 2018 it had "executive shakeups and a big pivot" [S21]. It isn't dead and it isn't contract-specific.
- **Bloomberg Government** is alive. It had layoffs in Jan 2013 and in Nov 2023, when ~1% of the 1,400-person group was cut after sales and product teams were consolidated (Axios) [S13]. A reported $100M launch spend (Adweek, via search summary, article not opened) is UNSOURCED.
- **In-repo:**
  - The adjacent defense wedge, drone supply-chain compliance, died 0-7 at this council on 2026-10-09 [R7] [R2].
  - MUSTER's own 14-day distribution window (10-14 to 10-27) read **NO-READ**: 0 impressions, 0 signups, 0 QS, because nothing was posted [R8] [R9].

---

## 4. Timing: what changed in the last 24 months (Nov 2024 to Nov 2026)

**Changed:**
- **Funded competition arrived in the same buyer slice.** HighGround raised a $6.5M seed on 2026-06-17 [S3] [S4]. ForcedAlpha is live with a ticker-mapped DoD tracker and a $299/mo Pro tier. Its launch date is UNKNOWN [S1] [S2].
- **Govini became a unicorn on the government side.** >$100M ARR and a $150M Bain investment on 2025-10-13 [S7].
- **Delivery through AI assistants.** HighGround (Claude/ChatGPT integrations) and ForcedAlpha (MCP endpoint) both sell into LLM workflows [S5] [S1].
- **The procurement data plumbing moved.**
  - GSA decommissioned the public FPDS.gov site and ezSearch on **2026-02-24**. Contract-award search moved into SAM.gov and now needs a SAM/Login.gov account [S22].
  - GovSpend reports the legacy FPDS ATOM feed went offline on **2026-07-31**, replaced by a SAM.gov Contract Awards API [S23].
  - Effect on the USAspending API: UNKNOWN. The prototype pulled USAspending without a key on 2026-10-13 (124 calls) [R6].
- **A transparency carve-out.** A 2025 DPCAP memo, issued under a February 2025 presidential "radical transparency" memo, has DoD termination and cancellation notices posted in SAM without the 90-day delay. Contract action reports in FPDS still carry it [S24].
- **Budget and acquisition push** (all trade-tier or requests, via repo briefs):
  - Defense-tech funding was $35.4B across 415 deals in H1 2026 (PitchBook first look, trade) [R2].
  - A Nov 2025 Hegseth memo pushed OTAs and non-FAR buys, and the FY26 NDAA broadened CSOs (PilieroMazza, trade) [R2].
  - The FY27 request is >$74B for drone and counter-drone. It is requested, not enacted. Senate cloture on the FY27 NDAA failed 50-46 on 2026-07-14 (CRS IN12704, primary) [R14].
- **New evidence (internal, 2026-10-13).** Berkshire's event study found no announcement reaction to DoD awards across 423 awards of $100M+ from 2022 to 2026: mean 2-day CAR -11bp, t -1.06, placebo p 0.14. It also found one SMID post-lag lead, +311bp over days 63-83 with placebo p 0.004, which fails a Bonferroni correction across ~30 tests [R13].

**Not changed:**
- DoD contract action reports are not public until **90 days** after signing, under DFARS PGI 204.604, "to minimize risk to military operations" [S24]. That's the rule behind the prototype's lag. It is a standing rule, not a new one [R6].
- The underlying obligations data was already public and keyless before this window [R2].

---

## 5. The founder (repo files only)

**Live bets and how compass ranks them**
- Compass ranks the bet as "Alt. Ego (the biggest bet), Auctus (the cashflow engine), a 4.0 sophomore year, and a high-performance body" [R10 line 7].
- Compass's Dec 2027 targets: Auctus $100k MRR, Alt. Ego 10M beta users with seed raised, a 4.0, an S&T internship at JP Morgan, and a multi-sport body [R10 lines 11-15].
- Compass's 90-day signal is "Auctus weekly ramp (toward 15 qualified calls/wk) AND Alt. Ego's Instagram reach climbing" [R10 line 33].
- **MUSTER is not named in compass.md** [R10].
- Compass was last refreshed 2026-06-20 and its next refresh was due 2026-09-18 [R10 lines 3-4]. It hasn't been refreshed since [R18].
- Long-term thesis: Alt. Ego biggest, Auctus cashflow, a holding company above both, career target S&T [R11 line 14].

**Current state of those bets**

| Bet | State | Source |
|---|---|---|
| Auctus | 0 qualified calls/wk, the 13th consecutive miss against 15/wk. Funnel: 1,428 tracked, 250 contacted, 0 meetings, 0 won. One $35–50k/mo deal is unsigned, unnamed and without a deposit. Zero paying clients (registry, 10-07). Kill check 2026-12-01 | [R18] [R7] |
| Alt. Ego | Content reach 0/wk, "0 posts ever", halt Day 97. Friends beta 7-day funnel: 42 views, 15 starts, 6 completes (10-07). This council voted KILL 1-6 on 10-08 (advisory) | [R18] [R7] |
| Career (S&T) | 4 applications submitted between 10-20 and 11-04, the first of the year. Evercore ISI and Standard Chartered packets close 11-15 | [R18] |
| Self | 0/6 non-negotiables verifiable for 10-30 to 11-05. Gym last confirmed 10-22 | [R18] |
| Other forge ventures | WARRANT: KILL 0-7 at this council on 11-04, kill check 12-15. Holdfast: kill check 12-15. AI Baby Reels: kill check 11-18. Trading Floor: KILL 0-7 on 11-04 | [R7] |

**Time commitments**
- Seton Hall, B.S. Mathematical Finance, class of 2029 [R11 line 22].
- Current role: Business Development Intern (Outbound) at WOW Brand, Jul 2026 to present [R11 line 15].
- Other roles: Hall Street Fund / SMIF (Equity Research Analyst / PM / Freshman Ambassador), Consult Your Community, Stillman Exchange staff writer, Chess Club captain [R11 line 25].
- Compass non-negotiables include 8+ hours of sleep, 4+ gym days a week and 15+ minutes of reading a day [R10 lines 24-29].
- Course load this semester and hours available for MUSTER: UNKNOWN. memory.md line 10 ("semester break") is from the June starter block, and no repo file read allocates hours to MUSTER.

**Track record relevant to this venture**
- **Origin.** MUSTER was "chosen by JARVIS overnight 2026-10-13 after drone-compliance died 0-7" [R7]. POSITIONING says: "JARVIS made this call for Kenneth overnight; he can reverse it" [R2 line 6]. Kenneth then decided on distribution-first for MUSTER and WARRANT [R4].
- **Channels worked for MUSTER.**
  - The founder launch kit was desk work only: "no account was created, nothing was posted" [R9 line 3].
  - `log/posts.csv` holds only a header row [R19].
  - The 10-28 read was NO-READ: 0 impressions, 0 link clicks, 0 signups, 0 QS [R8].
  - WARRANT, run in parallel, got the same result [R8].
- **Other channels Kenneth has worked.**
  - Alt. Ego Instagram: "0 posts ever" [R18].
  - Auctus outbound: 250 contacted, 0 meetings [R18].
- **Markets tooling he has shipped.**
  - FOMC Engine is deployed on Vercel, with outside users not measured [R7].
  - Trading Floor was deployed on 2026-10-20 with no outside user on record and was killed 0-7 on 11-04 [R7].
  - The AI-native trading firm was killed 0-7 on 10-09 [R7].
- **Domain experience.**
  - Equity Research Analyst / PM at Hall Street Fund / SMIF [R11 line 25].
  - IB intern (M&A deal sourcing) at Acquisition Network, Oct 2025 to Mar 2026, ended [R11 line 15].
  - Any existing contact at an A&D desk, fund or defense-tech VC: UNKNOWN. No repo file read names one.
- **Founder-fit claims on file.**
  - "S&T is his target career seat, so he talks to desks as a peer" [R1] [R2 line 23].
  - Berkshire's brief: "highest founder fit in the defense set", and the content's career value "must not be counted toward GO" [R13].
  - POSITIONING risk 3: "Kenneth is a student; selling to funds before a track record is a credibility problem, and rung 2 needs a securities-counsel look first" [R2].

**Ratified kill check in `decisions/`**
- Only one decision mentions MUSTER: `decisions/2026-10-13-warrant-muster-distribution-first.md`. It found no other match in `decisions/` [R4].
  - §1 says: "No product code for either venture until its demand test passes", and the MUSTER prototype is "used only as a content source".
  - Kill condition: "a venture whose 14-day distribution test misses the KILL threshold … stops distribution and gets no build". A GO goes to `/greenlight` before any product code.
  - **Kill check: 2026-10-28.**
- **Result: NO-READ** (scorecard, read 2026-11-04). Under berkshire's gate, NO-READ means no build, and "a second window needs a /decide entry that names what changes in the channel" [R8] [R13].
  - No such entry exists in `decisions/` as of 2026-11-05. The decisions listing after 10-13 shows no MUSTER file [R4].
- **The venture's own kill check of 2026-12-15 is "proposed" in TEST-PLAN.md §4 and is not in `decisions/`** [R3 line 39] [R6 kill_check].
  - Its prerequisites are 5 buyer conversations, an archive running since 10-13, and one quote for consensus data.
  - On file: 0 conversations [R7]. No snapshot archive directory exists in `os/forge/ventures/defense-intel/` (file listing, 2026-11-05). No consensus-data quote was found.
- **Pre-registered tests that have not run.**
  - Free proxy P1 is "NOT RUN TO COMPLETION". TEST-PLAN says 14 of 20 tickers are cached [R3 §5]. Berkshire says 18 [R13].
  - Berkshire's pre-registered out-of-sample H-SMID test: no output found in the repo. The only reference is the 10-13 brief [R13].
  - The full H1/H2 consensus test is not run because it needs paid data [R3].

---

## 6. The prototype

Path: `os/forge/ventures/defense-intel/prototype/` [R1]

**The page the user sees: `tape.html`** [R15]
- It is one static, dark page with no backend, login, search, filters, alerts or export.
- The only action is clicking a row, which opens that award's page on usaspending.gov.

**Contents, top to bottom:**
1. **Header.** The MUSTER wordmark and the line "Who got paid. DoD contract obligations, mapped to the public company they move."
2. **Orange banner.** "As of 2026-07-10, not today. USAspending posts DoD contract data about 90 days late (generated 2026-10-13…)". It states that a daily tape needs DoD's own announcements as a second source.
3. **Four KPI cards.**
   - $14.3B mapped obligations, 30 days.
   - $58.0B mapped, 90 days.
   - 42% of $137.4B total DoD contract obligations in 90 days sit in the 20 tickers.
   - 52 of the top-100 recipients by dollars are left unmapped.
4. **"Obligations by ticker" table.**
   - 20 rows, with columns 7d / 30d / 90d / 90d name-only / 30d as % of last-FY revenue (labelled "context, not a signal").
   - Each revenue figure links to the SEC EDGAR filing.
   - RTX $12.7B and LMT $15.4B over 90 days are the largest. KTOS shows $66.6M, MRCY $41.7M, and BWXT and AXON $0.
   - Fine print: award types A-D only. OTAs, grants and IDV parents are excluded. JVs (Bell Boeing) are left unmapped. Amounts are net of deobligations.
5. **"Newest large actions" (30 days to 07-10, $5M+).** About 40 cards, each with ticker, amount, date, recipient legal name, mod number, PIID, agency and the free-text description. Many descriptions are funding or administrative mods ("funding", "inc 5 funding mod with admin updates", "fund overrun on clin 0502").
6. **"Largest actions (90d)."** 25 cards led by BA $3.0B (P-8A lot 13 definitization), GD/Bath Iron Works $1.5B (DDG 51) and HII $1.3B (DDG 51). The list includes a NOC $438.3M row described as "admin modification to change dcma name".
7. **Method footer.** api.usaspending.gov, no key, 124 calls. Hand-built `ticker_map.py`. "Not investment advice. [CONTACT TBD]".

**Landing page: `site/index.html`** [R16]
- Hero: "Who got paid." The lede reads "Headlines report contract ceilings. Revenue follows obligations."
- Two buttons: "Open the tape" and "Request the feed".
- The five largest rows, and a "What you get" section (ticker-level $, audit trail, public data only).
- The tape embedded in an iframe.
- The "Request the feed" section ends in "[CONTACT TBD]". There is no working form or capture.

**Pipeline and checks**
- Scripts: `pipeline.py`, `ticker_map.py`, `revenue.py`, `build_tape.py`, `spotcheck.py`, `recompute.py`, `proxy.py` (not run to completion) [R1 file listing].
- 5/5 spot-checks match live USAspending award amounts, and 3/3 ticker recomputes match [R6] [R17].
- `research/` holds berkshire's event-study scripts and results (17,531 actions, 2022Q1–2026Q3) [R13].

Brand assets (wordmark, tokens) and a staged content calendar exist under `brand/` and `content/`. Nothing has been posted [R8] [R19].

---

## 7. Open unknowns

**Marked UNKNOWN in PITCH.md**
- "What they do today" beyond the POSITIONING list. Partly filled in section 1 from the berkshire options list. Observed buyer behavior: UNKNOWN, with 0 conversations.
- "Why now". Section 4 lists what changed. The pitch states none.
- Prices. Every MUSTER price is ASSUMPTION [R2].

**Not found by the clerk**
- **Market:** how many buy-side A&D analysts and PMs exist; how many distinct US A&D sell-side analysts; how many defense-tech investors.
- **Competitors:**
  - ForcedAlpha: founders, users, revenue, launch date, and whether the DoD tracker sits in the $299 Pro plan.
  - HighGround: pricing, and whether it ships ticker-level obligations (berkshire's 10-09 kill line).
  - BGOV: current list price. Only competitor-page estimates were found.
  - Quiver: official pricing.
- **Failed attempts:** any dead competitor with a stated reason; why Enigma Public was dropped; why Qineqt shut.
- **Data:**
  - Whether the FPDS ATOM retirement (2026-07-31) changed USAspending's DoD feed.
  - Whether the 90-day PGI 204.604 rule has been revised since the 2025 DPCAP memo.
- **Testing inputs:** the cost of consensus data, and whether a school Bloomberg licence permits product use (TEST-PLAN: "UNVERIFIED and probably no").
- **Brand and legal:** trademark, domain and handle availability for MUSTER [R7]; the legal wrapper and a securities-counsel read [R5].
- **Founder:**
  - Whether Kenneth holds any of the 20 named tickers (the decision requires disclosure) [R4].
  - Kenneth's course load and the weekly hours he could give MUSTER.
  - Any existing A&D desk or fund contact.
- **Tests:** results of proxy P1 and H-SMID (neither run).

---

## Sources

**Repo**
- [R1] `os/forge/ventures/defense-intel/council/2026-11-04/PITCH.md`
- [R2] `os/forge/ventures/defense-intel/POSITIONING.md`
- [R3] `os/forge/ventures/defense-intel/TEST-PLAN.md`
- [R4] `decisions/2026-10-13-warrant-muster-distribution-first.md` (plus the `decisions/` listing and a grep for "muster|defense-intel", 2026-11-05)
- [R5] `os/forge/ventures/defense-intel/channels.md` and `registry-entry.json`
- [R6] `os/forge/ventures/defense-intel/prototype/data/meta.json` and `registry-entry.json`
- [R7] `os/forge/ventures/registry.json` (updated 2026-11-05)
- [R8] `os/forge/distribution/founder-launch/log/scorecard.md`
- [R9] `os/forge/distribution/founder-launch/README.md`
- [R10] `compass.md`
- [R11] `memory.md`
- [R13] `JARVIS/wiki/raw/agents/berkshire/2026-10-13-muster-demand-backtest.md`
- [R14] `JARVIS/wiki/raw/agents/berkshire/2026-10-09-ai-native-defense.md`
- [R15] `os/forge/ventures/defense-intel/prototype/tape.html`
- [R16] `os/forge/ventures/defense-intel/site/index.html`
- [R17] `os/forge/ventures/defense-intel/prototype/data/spotcheck.json`
- [R18] `JARVIS/wiki/raw/agents/chairman/2026-11-05-executive-brief.md`
- [R19] `os/forge/distribution/founder-launch/log/posts.csv`

**Web**
- [S1] https://www.forcedalpha.com/tools/dod-contracts (primary, read 2026-11-05)
- [S2] https://www.forcedalpha.com/pricing (primary, read 2026-11-05)
- [S3] https://www.businesswire.com/news/home/20260617410109/en/ (HighGround seed, 2026-06-17)
- [S4] https://axios.com/2026/06/17/highground-seed-pentagon-acquisitions-ai
- [S5] https://www.citybiz.co/article/861529/highground-raises-6-5-million-seed-round-to-build-intelligence-platform-for-defense-investors/ (AI-assistant integrations)
- [S6] https://rallies.ai/news/highground-market-debuts-ai-native-defense-intelligence-with-1218-month-forecasts ("6-18 months", low tier)
- [S7] https://www.baincapital.com/news/defense-tech-unicorn-govini-surpasses-100-million-arr-milestone
- [S8] https://www.highergov.com/pricing/ (primary, read 2026-11-05)
- [S9] https://www.findmymoat.com/vs/financial-modeling-prep-fmp-vs-quiver-quantitative (third-party, conflicting)
- [S10] https://biztimes.com/quiver-quantitative-closes-2-million-funding-round
- [S11] https://sunlightfoundation.com/2010/10/16/the-price-of-access/ (BGOV $5,700 at launch, stale; via berkshire)
- [S12] https://govcontractfinder.com/compare/bloomberg-government (competitor estimate, low tier)
- [S13] https://www.axios.com/2023/11/13/layoffs-bloomberg-industry-group-k-street-office
- [S14] https://www.integrity-research.com/thinknum-hires-wsj-writer-boost-media-presence/
- [S15] https://walnutinvest.com/stats/hedge-fund-statistics (aggregator, weak)
- [S16] https://www.hedgeweek.com/hedge-fund-launches-surge-as-industry-capital-hits-record-levels/
- [S17] https://www.neudata.co/intelligence/the-state-of-the-alternative-data-market-in-2026 and https://www.neudata.co/press-release/alternative-data-spending-by-investment-management-firms-could-top-15-4bn-in-2025-according-to-neudata-s-latest-report
- [S18] https://www.itedgenews.africa/alternative-data-spending-set-to-surge-as-94-of-fund-managers-boost-budgets-exabel-research-reveals
- [S19] https://en.wikipedia.org/wiki/Enigma_Technologies
- [S20] https://www.institutionalinvestor.com/article/2bsvze2yiiw9e4d3xn6yo/portfolio/alternative-data-provider-qineqt-said-to-shut-down
- [S21] https://www.businessinsider.in/finance/news/pe-shop-vista-equity-partners-paid-100-million-for-7park-to-get-in-on-the-alt-data-craze-insiders-told-us-how-its-trying-to-juice-business-in-an-industry-thats-showing-cracks-/articleshow/73163107.cms
- [S22] https://content.govdelivery.com/accounts/USGSA/bulletins/408f942 (GSA, FPDS.gov decommissioned 2026-02-24)
- [S23] https://support.govspend.com/fpds-sunset (ATOM feed offline 2026-07-31, third-party)
- [S24] https://www.acquisition.gov/node/55689/printable/print (DPCAP memo, PGI 204.604 90-day delay)

**Carried from repo briefs (not re-opened by the clerk):** GAO-21-501 and GAO-22-105357, PitchBook H1 2026, Lowenstein 2026-02-19, stockanalysis.com, CRS IN12704 and PilieroMazza, as cited in [R2], [R13] and [R14].

Sources: 42 cited, 7 UNSOURCED.
