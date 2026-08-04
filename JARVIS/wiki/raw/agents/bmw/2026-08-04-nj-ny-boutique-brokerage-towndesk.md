---
agent: bmw
query: Independent/boutique residential brokerages (8-60 agents) in NJ ex-Hudson + outer-ring NY where Mercedes Gap 1 (TownDesk - municipal resale-certificate clearance) lands hardest
date: 2026-08-04
industry: residential real estate brokerage
sub_segment: independent / boutique residential brokerages, ~8-60 agents, non-franchise, broker-of-record-owned
geo: NJ ex-Hudson (Bergen, Essex, Morris, Union, Middlesex, Monmouth, Passaic, Somerset) + outer-ring NY (Westchester, Rockland, Nassau, Suffolk, Orange, Putnam)
size_band: 8-60 agents; revenue n/d (brokerage - sized by agent count, not GCI disclosure)
pitch: "NJ Closing Desk" - TownDesk (per-municipality resale CCO clearance) + Review Clock + Flood Filer, $3-5k/mo retainer
leads_delivered: 25
top_signal: Blue Island Homes (Bellmore, Nassau) opened a second North Shore office 2026-05-07 and launched a Commercial Division 2026-07-22 - two dated expansion events 11 weeks apart, in the county with no county-wide building department
csv: 2026-08-04-nj-ny-boutique-brokerage-towndesk.csv
---

# Residential brokerage (NJ ex-Hudson + outer-ring NY) lead list: TownDesk / NJ Closing Desk

## Scope

- **Industry / sub-segment:** residential real estate brokerage — independent and boutique firms, non-franchise, owned by a named broker of record or principal.
- **Geo:** NJ ex-Hudson (Bergen, Essex, Morris, Union, Middlesex, Monmouth, Passaic, Somerset) + outer-ring NY (Westchester, Rockland, Nassau, Suffolk, Orange, Putnam). **Not Hudson County, not Manhattan.** Every shipped row is `hq_state` NJ or NY — 16 NJ, 9 NY, zero exceptions, machine-asserted before write.
- **Size band:** roughly 8–60 agents. Franchise-network offices out on tech stack. Sub-8 solo shops out on budget. Teams inside a franchise out on decision authority.
- **Pitch:** Mercedes Gap 1 — **TownDesk**, a per-municipality resale-requirement engine, bundled with Gap 2 (Review Clock) and Gap 6 (Flood Filer) as the "NJ Closing Desk" at **$3–5k/mo**. NY-side accounts are pitched the Gap 5 (Fair Housing Ledger) / Gap 9 (Permit Clear) variant of the same wedge.
- **Cold hook (per Mercedes):** *"Which towns in your footprint require a full CCO versus just the smoke cert — and who on your team keeps that list current?"*
- **Requested vs delivered:** 25 requested, **25 verified rows shipped**.
- **Run date:** 2026-08-04.

## Verification funnel

- **Candidates sourced: 66** across five parallel county-cluster sweeps (Bergen+Passaic, Essex+Union+Morris, Monmouth+Middlesex+Somerset, Westchester+Rockland+Orange+Putnam, Nassau+Suffolk).
- **Cleared the gate: 26. Shipped: 25.**
- **Cut and why:**
  - **21 — duplicate against prior BMW runs.** The single largest cut. Nicholas Real Estate, Russo Real Estate, Tarvin Realtors, Ridgeco Properties, Vera & Nechama (V&N), Stanton Company Realtors, Rosa Agency, David Realty Group, Brokers 3 Realtors, The Connolly Agency, Davis Realtors, Fox & Foxx Realty, Fischer Real Estate, R2M Realty, Briante Realty Group, Ginnel Real Estate, Wright Bros. Real Estate, River Realty Services, Ramsay Realtors, Kerrigan Country Realty, Hampton Estates Realty — all already in a prior BMW CSV. Deduped by full-name grep against all 823 prior lead names in `JARVIS/wiki/raw/agents/bmw/*.csv`.
  - **14 — out of shape on size.** Over the 60-agent cap: Terrie O'Connor (420), Signature Realty NJ (400–500), Elite Realtors of NJ (300+), Turpin Realtors (130), Town & Country (160), Island Advantage (~160), Over South (150+), Laffey (16 offices), Curasi Realty (94), J.J. Elek (~80), Resources Real Estate (~78). Under the 8-agent floor: Cavalier Realty (7), Leopizzi (5), Werner Realty (6), Local Realty (6), Michael Alexander Properties (7), Rosehip Partners (6), Westfield Realty Service (3), Exclusive Properties Realty (3).
  - **11 — franchise or no longer independent.** Abbott & Caserta (→ BHHS), Special Properties (Christie's affiliate), The Agency Rutherford, North Jersey Partners (eXp), C21 JR Gold Team, Realty Executives Elite Homes, Legends Realty Group (shares the Corcoran Legends principal address in NYS DOS), Prime Properties Long Island (301s to coachrealtors.com / Howard Hanna), plus assorted named franchise offices.
  - **8 — no confirmable phone or no named DM.** McSpirit & Beckett (2 offices, right shape, but neither phone nor agent count confirmable), Precision Realty, Stonington Realty, Shore Choice Realty, Carlin Real Estate, Autumn House Realty, Hardgrove Realty, Boraie Realty (403s every fetch).
  - **4 — HQ outside the footprint.** Executive Group Realty (HQ 31 W 34th St, Manhattan; Ronkonkoma is the branch), The Gallery Residential, NJ Real Estate Boutique, Fallivene.
  - **3 — liveness unconfirmed.** CSA Realty Group (Chester NY, 27 in DOS), Cronin & Company (Pine Bush, 19), Hudson Valley Griffith (Goshen, 14) — right size in the NYS DOS registry, **no live website confirmed**. Not called until operating status is verified.
  - **6 — referral-only entities, excluded by design.** Westchester Referral Realty (55), United Partners Referral Group (52), Bramshill Referral NY (18), Full Service Realty Referrals (10), R2M Referral Group (8), Joyce Realty Referral Corp. Referral shells generate no transaction file, which is the unit TownDesk prices on.
  - **1 — cleared but held back.** Lacerda REALTORS (New Brunswick, Middlesex; I. Cristina Lacerda BoR, verified cell 732-801-0209, 9 agents). Fully clears the gate; held as #26 because it is at the headcount floor **and** single-municipality, which makes it the weakest TownDesk fit in the pool. Add it if you want a 26th dial.
  - **Commercial-only, excluded:** RM Friedland, Houlihan Parnes, Rakow, Royal Properties, Rockland Realty Corp, Pyramid Brokerage, Bussel Realty, Pagano Company.

**Gate outcome on what shipped:** 25/25 have a real named DM in the title family. 25/25 have a phone — **14 verified direct dial/cell, 11 published main line, 0 guessed, 0 fabricated, 0 missing**. 13/25 have an identity-confirmed personal LinkedIn `/in/` profile; the other 12 are blank because the profile genuinely does not exist or could not be identity-matched (no company pages were substituted). 2/25 have a verified email address caught on a real page; the other 23 ship blank rather than pattern-guessed. **5/25 carry a genuinely dated buying signal.** That is the honest number and it is the most important finding in this brief — see Patterns.

## Top leads (ranked by fit x signal x reachability)

1. **Blue Island Homes** (Bellmore, NY — Nassau) — opened a second North Shore office 2026-05-07 and launched a Commercial Division 2026-07-22; 43 agents across 12 named Nassau/Suffolk communities in the county with **no county-wide building department**. Only lead in the run with a 5/5/5. — fit 5 / signal 5 / reach 5
2. **Hudson Premium Realty** (Middletown, NY — Orange) — Ronald Garafalo is **2026 President of the New York State Association of REALTORS**. He is a distribution node, not just an account: one referenceable install here carries statewide. Verified direct dial. — fit 4 / signal 5 / reach 4
3. **Giner Realty** (Katonah, NY — Westchester) — 47 licensees, live listings across **13+ municipalities in 3 counties + Fairfield CT**, and the firm already runs an **in-house Closing department**. The ops seat exists; you are selling it a tool, not creating the function. — fit 5 / signal 3 / reach 5
4. **Prestige Property Group Montclair** (Montclair, NJ — Essex) — 44 agents pulling IDX from **four separate MLSes** (Garden State, NJMLS, Hudson County, Monmouth AOR). Widest multi-county exposure on the NJ side. Verified cell + verified LinkedIn on the owner. — fit 5 / signal 3 / reach 5
5. **Shire Realty** (Manasquan, NJ — Monmouth) — three dated blog posts (2026-06-18, 06-25, 07-02) all pushing into Avon-by-the-Sea, a town outside home base = active geographic expansion. Runs on Luxury Presence, so **software budget is already allocated**. — fit 4 / signal 4 / reach 4
6. **Schunk Realty Group** (Peekskill, NY — Westchester) — publishes **40+ municipality area pages** across five NY counties + CT, is actively hiring, and the roster filter carries an **"Operations Manager"** position type. Widest declared footprint in the run. — fit 5 / signal 3 / reach 4
7. **Salt + Cedar Properties** (Manasquan, NJ — Monmouth) — 12 published towns and the **only NJ firm on this list with a dedicated Operations Manager on the roster**. That person is the TownDesk end user; sell through them. — fit 4 / signal 3 / reach 4
8. **Premier Homes** (Roselle Park, NJ — Union) — 59 agents (counted off their own agent sitemap) across **16 published municipalities** spanning four counties. Top of the band; best pure per-town arithmetic in NJ. Main line only. — fit 5 / signal 3 / reach 3
9. **Migrate Realty** (Bohemia, NY — Suffolk) — 36 agents; principal is a **former real estate attorney**, so lead with liability (fair-housing ledger, open permits), not hours saved. Verified cell + LinkedIn. Footprint unconfirmed. — fit 4 / signal 2 / reach 5
10. **Hudson Valley Home Connection** (Newburgh, NY — Orange) — already pays for a **Ylopo** stack and is actively recruiting. Vendor budget proven; the question is reallocation, not creation. — fit 4 / signal 3 / reach 3

Rows 11–25 in the CSV, in descending rank: Legacy Realty Group, Agency on the Ave, John J. Lease REALTORS, The Arendel Group, Brewster Realtors, Netter Real Estate, Fahey Realtors, Preferred Properties, Fortune Realty Group, Premium Group Realty, Coccia Real Estate Group, Whitley Realty, Proper Estates, Pflieger Realty Group, The Juba Team Realty.

## Signals worth a same-day touch

- **Blue Island Homes** — second office (Greenvale, North Shore Nassau) announced **2026-05-07**, Commercial Division launched **2026-07-22**. Two expansion events eleven weeks apart. Sources: https://www.globenewswire.com/news-release/2026/05/07/3290764 · https://sg.finance.yahoo.com/news/blue-island-homes-expands-launch-172400645.html. **Reach Mark Stempel at (646) 678-2875 (verified).** A new office in a *different* Nassau town cluster means a new set of village building departments his TC has never called — the pain is live this quarter, not theoretical. Backup DM: Jennie Katz, President, (516) 319-0505.
- **Hudson Premium Realty** — Ronald Garafalo is serving as **2026 NYSAR President** (https://premiumrealty.realestate/team-member/ronald%20garafalo). **Reach him at (845) 283-1279 (verified direct).** Two plays: he's a buyer, and he's the single best reference in NY State if the install lands. Note the site still carries a stale "Exit Realty Premium" string while NYS DOS shows the licensed entity as HUDSON PREMIUM REALTY with no active EXIT office in Orange County — reads as completed de-franchising. Confirm on the call; a firm that just left a franchise has **no corporate tech stack anymore**, which is the buying window.
- **Shire Realty** — dated 2026-06/07 content push into Avon-by-the-Sea, outside home base (https://shirerealtors.com/blog). **Reach Paul Amato at 732-239-6120 (verified mobile).** Expanding into new shore towns is literally the TownDesk trigger event.
- **Prestige Property Group** — office relocation (2023 press shows 7 N. Willow St; current site shows 151 Forest St Ste H) plus a live recruiting funnel, at 44 agents across four MLSes. **Reach Joseph Aziz at 201-708-5067 (verified cell)**, or the broker of record Richard Van Houten at 201-566-6142 (verified cell).
- **Giner Realty / Schunk Realty / Salt + Cedar** — all three have a **named ops function already staffed** (in-house Closing department; "Operations Manager" role type; Operations Manager on roster). Not a dated event, but a stronger qualifier than most dated events: the budget line and the end user both already exist.

## Patterns I noticed

1. **This segment has almost no public buying signal, and that is a structural fact, not a search failure.** 5 of 25 leads carry a dated signal; 20 do not. Independent brokerages at 8–60 agents don't issue press releases, don't post ops roles to public boards, and aren't covered by local trade press (Real Estate In-Depth, Westfair, lohud, ROI-NJ, LIBN all skip firms this size). **The exception proves it:** Blue Island Homes is the only firm in the pool that runs a GlobeNewswire wire, and it produced three dated signals single-handedly. **Implication for Kenneth: stop waiting for a trigger event on this segment. The cold opener has to carry the entire call.** Mercedes's CCO question is well-chosen precisely because it manufactures the trigger inside the first 20 seconds.
2. **A staffed ops seat is the better qualifier than a dated signal — and it's findable.** Three firms (Giner's in-house Closing department, Schunk's "Operations Manager" role type, Salt + Cedar's rostered Operations Manager) publish a named ops function. Those are the accounts where TownDesk has a user on day one and a budget line that already exists. **Recommend making "named non-producing ops/admin/closing staff on the roster page" the primary screen on the next pass** — it's cheap to detect (one roster fetch), it correlates with 15+ agents, and it beats hunting press releases that don't exist.
3. **Multi-office is rare; multi-town is common but rarely published.** Only 6 of 25 have 2+ offices (Blue Island, John J. Lease, Netter, Preferred Properties, plus Prestige's four-MLS reach and Schunk's five-county page set). But **9 of 25 publish an explicit municipality list** (Premier Homes 16, Giner 13+, Salt + Cedar 12, Fahey 9, Brewster 8, John J. Lease 6, Blue Island 12 communities, Schunk 40+ area pages, Shire 7+). The other 16 either say "all of Long Island"/"Morris County" or dump an unfiltered statewide MLS list. **The published town list is the single highest-value pre-call datapoint** — it's the number you read back to them in the opener — and it's absent on two-thirds of the segment. Where it's absent, the multi-town qualifier has to be established live.
4. **Nassau is being consolidated out from under this wedge.** Only 1 of 6 Long Island clears with a Nassau HQ. Compass expanded into Syosset and Corcoran into central Nassau in **May 2026** — the same window as Blue Island's Greenvale opening. Nassau's village-by-village permit fragmentation is the sharpest expression of the Gap 1 + Gap 9 pain in the entire footprint, and the firms feeling it most are increasingly franchise offices this filter excludes. **Kenneth should decide whether a franchise office with its own named broker of record and its own P&L is really a hard cut** — right now that decision is costing the best-fit geography in the run.
5. **Passaic and Somerset are close to empty at this size band.** Passaic returned exactly one candidate across a full county sweep (Nicholas Real Estate — already a duplicate, so zero net). Somerset splits between sub-5-agent shops and 130–235-agent independents (Turpin, Elite Realtors), with almost nothing between; two Somerset leads shipped (Fahey at 9, plus Fischer as a duplicate). **The 8-agent floor is the binding constraint in both counties, not search effort.** Bergen, Essex/Union, Monmouth and the NY outer ring carry the segment.
6. **NYS Open Data is the canonical primary source for the NY side and should be canonicalized for every future run.** `data.ny.gov` datasets **`nsde-gcv2`** (active RE offices), **`9twf-9yig`** (active brokers), **`i8hd-gucs`** (active salespersons) filter by county, group by business name, and return an **exact agent count + named broker of record + street address** in one query. It reproduced site roster counts closely on every cross-check (John J. Lease matched exactly at 18). NJ has no equivalent open dataset — NJ REC licensee lookup is a per-record web form, which is why every NJ headcount here is a hand-counted roster page and why NJ took roughly 3x the sourcing effort per lead.

## Where I'm uncertain

- **Headcount is the softest column on the NJ side.** WebFetch was blocked ("Unable to verify if domain is safe" / 403 / 999) on most Bergen/Passaic brokerage and MLS domains, so **Fortune Realty (~11) and Proper Estates (>=8) are search-synthesis counts, not roster counts.** Proper Estates in particular could fall below the 8-agent floor. Confirm headcount in the first 60 seconds on both. Pflieger (~8) and Juba (~9 producing of a 19-person roster, half of which are referral agents) sit exactly at the floor by counted evidence.
- **Netter Real Estate may breach the 60-agent cap.** Three published counts disagree: OneKey MLS says 55, their own team page shows 59, their About page claims "over 80 including part-timers." I shipped it on the MLS-licensed 55, which is the defensible read, but flag it before spending a slot.
- **Three DMs are confirmed owners/principals whose broker-of-record title I could not verify on-site:** George Coffenberg (Preferred Properties — ppmoves.com redirects to his personal-brand site and no page states his license role), Katie Reynolds (Salt + Cedar — titled *Broker Associate*, not BoR), Chris Coccia (Coccia Real Estate Group — site says only that the *company* is a licensed broker). All three hold the decision authority you want. **Do not open the call addressing them as broker of record.**
- **Municipality counts are site-declared service areas, not verified transaction footprints,** except where live listings were observed by town (Giner, John J. Lease, Brewster). Schunk's 40+ area pages are marketing surface — do not quote that number back to them as fact. The Arendel Group's "areas we cover" page is an unfiltered statewide MLS list and is unusable as a qualifier.
- **Email is nearly empty and that is deliberate.** Only 2 of 25 ship an address (`jan@netterrealestate.com`, `drodriguez@prealtyny.com`), both caught on the DM's own page. The rest are blank rather than pattern-guessed. **If Kenneth wants an email-led sequence on this cohort he needs a Hunter/Apollo enrichment pass first** — the phone data is far stronger than the email data here, which argues for phone-first outreach on this segment regardless.
- **Two LinkedIn profiles were deliberately withheld** rather than shipped as guesses: Jim McGuire's `linkedin.com/in/jmcguire7` (Agency on the Ave — search-title-confirmed only; LinkedIn returned HTTP 999 on direct verification) and Juan Guzman's `linkedin.com/in/computersys` (Brewster — suggestive, since the site footer credits "ComputerSys" as developer, but not identity-confirmed). Both are in the row `notes` if Kenneth wants to verify manually. Katie Reynolds's profile is linked from her own agent page but not independently identity-checked.
- **Three unverified phone numbers were found and discarded:** Whitley/Roberta Gomez (201) 321-3806, Pflieger/Leo Pflieger (551) 250-5793, and a ZoomInfo number for a lead that was cut. All three appear on third-party aggregators but on none of the firms' own pages. They are **not** in the CSV.
- **The sourcing sweeps hit the 200-call WebSearch session cap** in four of five clusters, and signal-hunting was the first casualty (it runs last). For rows 9–25, "no signal found" partly reflects a truncated search, not proven absence. A second signal-only pass on the mid-list is cheap and would likely promote two or three rows.
- **Three prior-run near-neighbours worth resolving before the next pass:** Gill Group and Christina Gibbons Group (Bergen) were left undispositioned when budget ran out — unclear whether independent brokerages or teams inside a franchise. Q Home Sales (Pomona, 56), Rodeo Realty (New City, 49), MS Realty Group USA (Monsey, 40) and Mary Jane Pastor Realty (Hartsdale, 34) are all independent and inside the band in the NYS DOS data but were never researched to the full eight-field standard.

## Sources

Accessed 2026-08-04. Tiers: **primary** (state regulator directory, official org leadership page, SEC filing), **trade** (industry press, conference release), **scraped** (third-party aggregator).

### Primary directories and registries

1. **NYS Open Data — active real estate offices**, dataset `nsde-gcv2`. https://data.ny.gov — filter `county=`, group by `business_name`. Returns named broker of record + street address per licensed office. Tier: **primary**. *Canonicalize this — it is the single highest-leverage source in the run.*
2. **NYS Open Data — active real estate brokers**, dataset `9twf-9yig`. https://data.ny.gov. Tier: **primary**.
3. **NYS Open Data — active real estate salespersons**, dataset `i8hd-gucs`. https://data.ny.gov. Counting SALESPERSON + ASSOCIATE BROKER rows per `business_name` yields an exact agent count. Tier: **primary**.
4. **NJMLS office and agent directory** — https://www.newjerseymls.com (office IDs and agent IDs cited per row; e.g. agent id 64054 = Fortunato Campesi). Tier: **primary** (MLS).
5. **OneKey MLS office profiles** — https://www.onekeymls.com/realtor/offices/ (Netter `NTTR01`, Migrate Realty office record). Tier: **primary** (MLS).
6. **NJ Real Estate Commission / NJ Division of Consumer Affairs licensee lookup** — https://www.njconsumeraffairs.gov — used to confirm active NJ licenses. Per-record web form, no bulk export; this is the reason NJ headcounts are hand-counted rather than registry-counted. Tier: **primary**.
7. **Elizabeth Chamber of Commerce member directory** — https://business.elizabethchamber.com/member-directory/Details/the-arendel-group-1693870. Tier: **primary** (chamber).
8. **North Jersey Chamber of Commerce member directory** — https://business.nnjchamber.com. Tier: **primary** (chamber).

### Brokerage leadership / team pages (primary)

1. Blue Island Homes — https://blueislandhomesny.com/about-us
2. Hudson Premium Realty — https://premiumrealty.realestate/team-member/ronald%20garafalo
3. Giner Realty — https://ginerrealty.com/about-us · https://ginerrealty.com/agent/peter-giner
4. Prestige Property Group Montclair — https://prestigepropertygrp.com/agents.php · /agents/267953/Joseph+Aziz · /agents/265459/Richard+Van+Houten · /recruit.php
5. Shire Realty — https://shirerealtors.com/team · /agent/paul-amato
6. Schunk Realty Group — https://schunkrealty.com
7. Salt + Cedar Properties — https://saltandcedarproperties.com/meet-the-team/ · /agents/katherine-reynolds/ · /join-the-team/
8. Premier Homes — https://premierhomespros.com/team · /agents/george-castro-ii · **/sitemap-agents-dpages.xml** (the agent sitemap is the real headcount source; the public team page renders only 12 of 59)
9. Migrate Realty — https://migraterealty.com/agents/ · /agent/robert-ferrara/
10. Hudson Valley Home Connection — https://hudsonvalleyhomeconnection.com
11. Legacy Realty Group — https://legacyrealtygroupus.com/agents · /agent/anjum-aaa-razi/
12. Agency on the Ave — https://agencyontheave.com/agents · /agents/109508-james-mcguire · /agents/109967-renee-gialanella
13. John J. Lease REALTORS — https://johnjlease.com (roster + About; municipality list)
14. The Arendel Group — https://thearendelgroup.com/agents.php · /contact.php
15. Brewster Realtors — https://brewsterrealtors.com/our-team/ · /agent/juan-c-guzman/
16. Netter Real Estate — https://netterrealestate.com/about · /west-islip-team · /james-netter
17. Fahey Realtors — https://fahey-realtors.com
18. Preferred Properties Real Estate — https://ppmoves.com · https://georgecoffenberg.realtor/about-me
19. Fortune Realty Group — https://fortuneluxuryrealty.com/about-us (fetch blocked; read via NJMLS agent profile + search snippets)
20. Premium Group Realty — https://premiumgrouprealty.com/choose-your-agent/ · /contact-us/
21. Coccia Real Estate Group — https://cocciarealestate.com/about
22. Whitley Realty — https://whitleyrealty.com/about
23. Proper Estates — https://properestatesnj.com/team (fetch blocked; read via search + LoopNet)
24. Pflieger Realty Group — https://prg-realestate.com
25. The Juba Team Realty — https://thejubateam.com/theteam/ · /?aios_agent=nicolaus-juba

### Trade press / industry confirmations

1. **GlobeNewswire — Blue Island Homes expands to the North Shore**, 2026-05-07. https://www.globenewswire.com/news-release/2026/05/07/3290764 — Greenvale office opening. Tier: **trade**.
2. **Yahoo Finance — Blue Island Homes launches Commercial Division**, 2026-07-22. https://sg.finance.yahoo.com/news/blue-island-homes-expands-launch-172400645.html. Tier: **trade**.
3. **GlobeNewswire — Best Boutique Real Estate Agency, Long Island**, 2025-01-10. https://www.globenewswire.com/news-release/2025/01/10/3007833. Tier: **trade**.
4. **Long Island Press — Blue Island Homes profile**, 2026-06-19. https://longislandpress.com/2026/06/19/blue-island-homes/. Tier: **trade**.
5. **Health & Life Magazines — Joseph Aziz, Owner/Realtor**, 2023-03-30. https://healthandlifemags.com/joseph-aziz-owner-realtor/ — confirms Prestige ownership and 40-agent scale; also establishes the prior office address, which is how the relocation was detected. Tier: **trade**.
6. **Shire Realty blog** — posts dated 2026-06-18, 2026-06-25, 2026-07-02. https://shirerealtors.com/blog. Tier: **trade** (first-party dated content).

### Job-board / hiring signal sources (scraped)

1. Prestige Property Group recruiting funnel — https://prestigepropertygrp.com/recruit.php (undated)
2. Premier Homes "Join the Team" — https://premierhomespros.com (undated)
3. Salt + Cedar "Join the Team" — https://saltandcedarproperties.com/join-the-team/ (undated)
4. Schunk Realty "We're Hiring" + roster filter exposing an "Operations Manager" position type (undated)
5. Ramsay Realtors careers page — https://ramsayrealtors.com/careers (candidate cut as duplicate; retained here as evidence for Pattern 1)
6. Hudson Valley Home Connection "Join Us" (undated)

*No public job posting in this entire sweep named a transaction-coordinator or ops-hire role with a dated posting. That is Pattern 1 in one line.*

### Email pattern verification (scraped)

1. `jan@netterrealestate.com` — published on James Netter's own profile page. **verified**.
2. `drodriguez@prealtyny.com` — published on Diego Rodriguez's own agent page. **verified**.
3. No other address was caught on a first-party page. **Zero pattern-guessed emails were written.**

### LinkedIn (scraped, profile-level)

Thirteen identity-matched personal profiles, each confirmed by a title/employer match on the profile itself or a link from the firm's own site: Mark Stempel, Peter Giner, Joseph Aziz, Katie Reynolds, George Castro II, Robert Ferrara, Melissa Forsyth, James Netter, Carolyn Fahey, Fortunato Campesi, Roberta Gomez, Brian Kim, Leo Pflieger. **No company (`/company/`) page was ever substituted for a missing personal profile** — a company page is dropped at apex ingest, so a blank is more honest and equally routable.

### Notes on data hygiene

- **WebFetch was blocked on the majority of Bergen/Passaic brokerage and MLS domains** ("Unable to verify if domain is safe" / 403 / HTTP 999): kurgan-bergen.com, russorealestate.com, nicholasrealestate.com, njmls.com, jkrealty.com, tarvinrealtors.com, fortuneluxuryrealty.com, properestatesnj.com. Bergen/Passaic headcounts are therefore search-synthesis rather than roster counts, and are flagged per-row.
- **realtor.com, homes.com, Zillow and Bing are bot-blocked** from this environment. Where those would normally supply a roster count, first-party roster pages and first-party XML sitemaps were used instead — a stronger source, but slower.
- **LinkedIn returned HTTP 999** (rate limit) on direct profile verification attempts. Profiles confirmed only by search-result title were treated as unconfirmed and left blank (Jim McGuire).
- **Four of five county sweeps exhausted the 200-call WebSearch session budget.** Signal-hunting runs last and was the first thing truncated; "no signal found" on rows 9–25 is partly a search limit, not proven absence.
- **Name-collision corrections:** (1) `Coccia Real Estate Group, LLC` (East Hanover, Morris — independent) is a **different entity** from `Coccia Realty Inc / Better Homes & Gardens` (Kearny — franchise) already present in a prior BMW run; kept, with the distinction noted in the row. (2) `Curasi Realty` (Montgomery, NY) recurred as a false positive against Montgomery **Township, NJ** in searches — it is a 94-licensee NY firm and was cut on size. (3) `Legends Realty Group LLC` (Tarrytown) shares 38 Main St with the **Corcoran Legends Realty** principal office in NYS DOS — franchise, cut. (4) `Fischer Real Estate` — a LinkedIn profile labeled "Fischer Real Estate" but located Whitehouse Station could not be confirmed as Thomas Fischer; the firm was cut as a duplicate anyway.
- **Three third-party phone numbers were found and deliberately discarded** as uncorroborated by any first-party page: Whitley (201) 321-3806, Pflieger (551) 250-5793, and a ZoomInfo cell for a cut lead. No number in the CSV is inferred.
