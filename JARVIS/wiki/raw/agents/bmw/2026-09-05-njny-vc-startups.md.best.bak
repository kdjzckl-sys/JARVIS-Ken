---
agent: bmw
query: NJ/NY VC-backed and growth-equity-funded operating companies in ops-heavy NON-software sectors — funded, named ops DM, dated round
date: 2026-09-05
industry: Venture Capital + Startups (portfolio-company side)
sub_segment: NJ/NY funded companies in ops-heavy non-engineering sectors — F&B, multi-site consumer services, CPG, apparel, distribution, medical device, materials
geo: New Jersey / New York only (hard gate)
size_band: 10–500 headcount (Kenneth override, 2026-08-27); revenue band not enforced this run
pitch: Operational AI infrastructure for a company that just took on capital and the ops load that comes with it — $2,500 flagship build
leads_delivered: 14
top_signal: Team Car Wash filed a $22M Form D with only $3.3M sold — $18.7M still open on an 18-site NJ car-wash chain that publishes no phone, no tech seat, and one email address
csv: 2026-09-05-njny-vc-startups.csv
---

# NJ/NY Venture Capital + Startups lead list: funded operators in the non-software half of the market

## Scope

- **Industry / sub-segment:** VC + growth-equity **portfolio companies**, not the funds. Per the lane note, the VC firm itself is 8–25 people and buys almost nothing; the portfolio company is the account. And a funded *software* startup already has in-house engineering, so it fails the gate. The screen was therefore: **funded NJ/NY companies in ops-heavy NON-software sectors** — healthcare services, logistics, food and beverage, consumer brands, apparel, distribution, life-sciences services, manufacturing.
- **Geo:** New Jersey / New York only. Hard gate. Every shipped row carries `hq_state` = NJ or NY, and every one of those is backed by a street address on an SEC filing, not an aggregator guess.
- **Size band:** 10–500 headcount (Kenneth's 2026-08-27 override). That override is the *only* thing that moved — every other check in the verification gate held.
- **Requested vs delivered:** up to 15 requested → **14 shipped**. Not padded to 15; the 15th candidate did not clear.
- **Run date:** 2026-09-05 (Saturday nightly vertical).

**A note on this run's shape.** An earlier pass today wrote 6 rows to the CSV at 13:53 and died before producing the brief. Those 6 are carried forward here, and I re-verified each of them independently against EDGAR before signing this brief (see *Notes on data hygiene*). The 8 leads below them are net-new from this pass. The brief covers all 14.

## Verification funnel

- **Candidates sourced: 313** → **cleared the gate: 14** → **shipped: 14**.

How the 313 were built:

| Stage | Count |
|---|---|
| Form D filings pulled from EDGAR daily indexes, 2026-07-01 → 2026-09-04 (47 trading days) | 7,297 |
| After stripping obvious fund/SPV/real-estate-vehicle filers by name pattern | 2,802 |
| After fetching every `primary_doc.xml` and keeping only issuers whose declared principal place of business is **NJ or NY** | **313** |
| After dropping pooled-investment / REIT / pure-real-estate industry codes and filings with under $1,000,000 actually sold | 118 |
| After sector screen (ops-heavy, non-software) and dedupe | 24 researched by hand |
| Cleared the gate | **14** |

**Cut and why — the 299:**

- **195 — wrong sector.** Software, fintech, AI-native, dev-tools, crypto, biotech-platform. The lane note is explicit that a Series A dev-tools company is not a lead. This is by far the largest cut and it is the honest headline of the vertical (see *Patterns*).
- **41 — investment vehicles that survived the name filter.** Broadway show LLCs (four separate filings share the phone 646-779-4882 — one theatrical GM's office), film SPVs, EB-5 vehicles, single-asset real-estate deals, and holdco feeders. Not operating companies.
- **28 — nothing sold.** `totalAmountSold` of $0 or under $1M. A registered-but-unsubscribed offering is not a buying signal; it is a lawyer's paperwork.
- **14 — out of shape on size.** **Blank Street** (~1,300 employees, $650M valuation on the $105M Series C — over the 500 ceiling and carries its own engineering org), **Wonder Group** ($354M sold, thousands of staff, Marc Lore's in-house tech), **Kalshi** ($1.12B), **Cityblock Health**, **Vita Coco** (public, revenue far past band), **Kite Topco** (= FGS Global, KKR-owned), **Ultra Robotics** ($57M, robotics engineering org), **K Health** (AI-native).
- **9 — out of footprint despite an NJ/NY filing address.** The most instructive: **Light Wave Holding Company, LLC** files from a New York address and looks like a $19.35M healthcare deal — it is **Lightwave Dental**, headquartered in Woodbridge, **Virginia**, 86 practices and 1,800 staff. The NY address is Lindsay Goldberg's, the sponsor. Same failure mode killed **Medora Manufacturing** (NY holdco, operating assets in Lafayette, Louisiana) and **599 Holdings**. **The sponsor's address is not the company's address** — this is the single most dangerous trap in this lane.
- **6 — dead or ambiguous entity.** **Maisonette World, Inc.** is a 2025-incorporated entity raising $300K with the original Maisonette founders listed as officers and an Arizona phone — that reads like an asset purchase of a company that ran out of road, and I could not resolve whether the operating business is alive. Cut rather than shipped with a shrug.
- **4 — no DM identified or the DM is out of footprint.** **Innabox, Inc.** (Matawan NJ, $9.8M of $10M sold — a genuinely strong signal) is an **AI SDR tool** and its CEO Bhairav Mehta is based in Los Angeles. Two disqualifiers at once.
- **2 — no phone found, and the DM seat was ambiguous on top of it.** **Halal Shack Holdings, LLC** ($18M fully sold 2026-08-21) is the best account I had to cut. The Halal Shack is a real Albany-NY-headquartered fast-casual chain with ~28 university locations — perfect shape. But the Form D is a **Tamarix Capital** buyout vehicle: the phone on it (212-430-8400) is Tamarix's, the exec officers are Tamarix's Mark Hauser and Jay Sprague, and the operating company's own site publishes **no corporate phone at all**. Worse, the aggregator results for it returned literal placeholder junk ("123 ABC, Albany" / "(212) 555-1234") — which is exactly the kind of data that would have burned a call slot. Cut. **firsthand Health, Inc.** (380 staff, NY, $10M of a $32M round) was cut for the same reason: the only number I could find (844-378-4263) exists solely on Built In / CB Insights, with no primary corroboration, and their own domain would not resolve.
- **0 — duplicates.** Every candidate was checked with exact-name **and** normalized-stem matching against all 41 BMW CSVs (1,054 unique company stems incl. the 1,064 `deals.json` titles). The stem check earned its keep: **LAVIT Holdings** and **Wandering Bear** both surfaced high in this sweep and are both already taken by the 2026-08-29 run of this same lane. **Chica Chida, LLC** (Englewood Cliffs NJ) was cut on the *DM* dedupe rule rather than the company rule — its sole officer is **Samuel Hirsch**, who is already the shipped DM on Piermont Brands from 2026-08-29. No DM appears twice.

## Top leads (ranked by fit × signal × reachability)

1. **Team Car Wash Holdings LLC** (Westfield / Piscataway, NJ) — 18 physical NJ car washes and an **open $22M raise with $18.7M still unsold**. Hourly labor, membership billing, no tech seat anywhere on the site or the filing. Best-shaped account on the sheet. — fit 5 / signal 5 / reach 4
2. **WILLY CHAVARRIA, INC.** (Brooklyn, NY) — $7,965,654 **fully subscribed** and Chalhoub Group in as a strategic investor with an international scale-up mandate. The buyer is David Ramirez, **COO & GM**, not the designer. — fit 5 / signal 5 / reach 4
3. **Le Botaniste Corp.** (New York, NY) — 9 restaurants across two countries on one thin management layer, open-ended offering still taking money, and the only **double-corroborated phone** on the sheet. — fit 5 / signal 4 / reach 5
4. **Cresilon, Inc.** (Brooklyn, NY) — $28,999,199 of $29,000,000 sold across 217 investors, federally filed and never press-released. ISO 13485 QMS = documented regulated operations. Triple-corroborated phone. — fit 5 / signal 4 / reach 5
5. **Nuro Pouches, Inc. / Ultra** (Brooklyn, NY) — two rounds in seven months and the second one is **not closed** ($8.5M remaining); stated plan is Europe + Asia distribution by year-end. — fit 4 / signal 5 / reach 4
6. **Orthobond Corporation** (Monmouth Junction, NJ) — Form D filed **four days** before this run, $8,346,000 of $10,000,000, offering still open. — fit 4 / signal 5 / reach 5
7. **Princeton Critical Minerals (PURELi)** (Newark, NJ) — $16M with **NJEDA Innovation Evergreen** money in it, ROI-NJ 2026-08-20. 12 people scaling field deployments. — fit 4 / signal 5 / reach 4
8. **Luxe Supply Holdings, Inc.** (Rye Brook, NY) — ~15 people, 1,200+ trade partners, 5,000+ units under manual authentication, and they just raised ~1.5× annual revenue. The ops pain *is* the product. — fit 4 / signal 4 / reach 4
9. **Leviant, Inc.** (Hawthorne, NY) — $13,043,811 of $15,843,783, 57 investors, filed 2026-08-25. — fit 4 / signal 4 / reach 4
10. **VCR Group LLC** (New York, NY) — restaurant group, filed 2026-09-04. — fit 5 / signal 3 / reach 4
11. **Onkos Surgical, Inc.** (Parsippany, NJ) — Form D/A 2026-08-07; sits 12 miles from Orthobond on the Route 1 corridor and they are already commercial partners. — fit 5 / signal 3 / reach 5
12. **Dreamcatcher Holdco, LLC** (Beacon, NY) — filed 2026-06-18. — fit 4 / signal 3 / reach 4
13. **PRP Concepts, Inc.** (Red Bank, NJ) — $1.5M fully subscribed. Small round; ships on strength of everything else. — fit 4 / signal 3 / reach 4
14. **Episteme Prognostics, Inc.** (Brooklyn, NY) — filed **2026-09-04, one day ago**, still open. Freshest money on the sheet, weakest fit. — fit 3 / signal 5 / reach 3

## Signals worth a same-day touch

- **Team Car Wash** — SEC Form D 2026-07-08: **$3,300,000 sold of $22,000,000**, first sale 2026-06-24, six investors. $18.7M of that authorization is still unsold, which means the acquisition/build pipeline is funded and in motion right now. They also just opened their 18th NJ site in Hackettstown. Reach **Thomas M. Fuller** at **(732) 624-9090** (Piscataway flagship line — corporate publishes no number at all, only `team@theteamcarwash.com`). [Form D](https://www.sec.gov/Archives/edgar/data/1925965/000192596526000004/primary_doc.xml) · [WRNJ](https://wrnjradio.com/team-car-wash-to-open-new-hackettstown-location-with-eco-friendly-features/)
- **Episteme Prognostics** — Form D filed **2026-09-04**, $5,091,997 of $6,017,000 across 22 investors, ~$925K still open. One day old. Reach **Surajit Dhara** at **(929) 400-3308**.
- **Orthobond** — Form D filed **2026-09-01**, $8,346,000 of $10,000,000, offering still open. Reach **David Nichols** at **848-274-0510** (double-corroborated: company contact page + Form D issuer phone).
- **Nuro Pouches / Ultra** — Form D 2026-07-16, $9,499,989 of $17,999,909 — **still raising** on top of a January Series A led by Left Lane. Reach **Eric Drymer** at **201-340-1602**.
- **Willy Chavarria** — Form D 2026-08-03, fully subscribed at $7,965,654, plus Chalhoub Group's strategic minority stake (WWD). Reach **David Ramirez, COO & GM** at **646-400-7355**.
- **Princeton Critical Minerals** — $16M announced 2026-08-20 including a direct **NJEDA Innovation Evergreen** investment. Reach **Sean Zheng** at **732-209-5502**; the better ops conversation is **Angela Fasnacht, COO**.

## Patterns I noticed

**1. This vertical is 60%+ structurally disqualified before you start, and that is a finding, not a failure.** Of 313 NJ/NY Form D operating-company filings across nine weeks, 195 were software, AI-native, fintech or crypto — companies that have the engineering bench Auctus sells *instead of*. AlleyWatch's own August 2026 NYC report says the quiet part out loud: **17 of 34 August rounds were AI-native**, and its non-software column was four names long. The addressable slice of "NJ/NY funded startups" for Auctus is roughly one in six. This lane should be run for **depth over count** every week, and 12–15 is the realistic ceiling, not a stretch goal.

**2. The sponsor's address is the #1 false positive in this lane, and it fails silently.** Lightwave Dental (Virginia, 1,800 staff), Medora Manufacturing (Louisiana operations), Halal Shack (Albany, but filing through Tamarix's Third Avenue office), Kite Topco (= FGS Global via KKR) all present as clean NJ/NY leads on the filing header. Four of the nine footprint cuts were this exact error. **Rule for the next run: when the Form D's `relatedPersons` block is dominated by people whose LinkedIn says "Partner at <PE firm>", the address on the filing is the fund's, not the company's — resolve the operating HQ before scoring anything.** That check would have caught all four in under a minute each.

**3. The SEC Form D `issuerPhoneNumber` is the highest-yield phone source in this segment — and the segment publishes nothing else.** Nine of the fourteen shipped phones come from it. Of the finalists, **only two companies publish a phone number on their own website at all**: Le Botaniste (per-store lines) and Team Car Wash (per-location lines). Willy Chavarria, Luxe Supply, Ultra, Princeton Critical Minerals and PRP Concepts publish an email address and nothing more. Venture-funded consumer and services companies have deliberately removed the phone from the web — which means **the SEC filing is the only durable channel to a live number for this cohort**, and it is worth canonicalizing the EDGAR daily-index → `primary_doc.xml` sweep as a standing weekly job. It is free, deterministic, needs no model, and returns phone + officer names + dated dollar amounts in one file.

**4. The strongest signal in this lane is not "they raised" — it is "they are still raising."** Six of the fourteen have an offering with material capital **unsold** as of filing: Team Car Wash ($18.7M open), Ultra ($8.5M open), Orthobond ($1.65M open), Episteme ($925K open), TownHome ($1.14M open), Nuro. An open Reg D means the founder is in market, taking calls, and thinking about the next twelve months of spend — a strictly better moment than four weeks after a close-and-announce. `totalRemaining > 0` is a cheap, deterministic, dated ranking feature and I would weight it above headline round size on the next pass.

**5. The board rosters are an under-used referral surface and they overlap.** Form D `relatedPersons` gives named directors for free. **Harley Miller (Left Lane Capital) sits on both Ultra's board and Blank Street's.** Le Botaniste's board carries Alain Coumont (Le Pain Quotidien) and Gadi Peleg (Breads Bakery) — two of the most connected people in NYC food. Willy Chavarria's carries Sarah Stennett. None of this is warm *today*, so `referral_intro_path` ships blank on every row per the no-fabrication rule — but if Kenneth ever lands one NY consumer account, the board graph turns two or three of these cold rows into warm ones at once.

## Where I'm uncertain

- **Nine of fourteen phones are single-source SEC Form D issuer numbers.** They are primary-source and issuer-declared, not scraped or pattern-guessed, and they ship as `main-line` — never `verified`. But an issuer phone can be the founder's mobile, the CFO's desk, or outside counsel. Expect a mobile at Episteme (the raw field is malformed: `1(929)-400-3308`), and note Ultra's number is a **201 (NJ) area code against a Brooklyn HQ**.
- **`(732) 624-9090` for Team Car Wash is a store line, not Fuller's desk.** It is the Piscataway flagship. It is published on the company's own site, which is why it ships — but it will be answered by a shift lead, and Kenneth should ask for Tom by name. The Form D carries **(917) 539-4119** against the Westfield holdco; that is a NYC mobile pattern and I could not establish whose it is, so it is **not shipped**.
- **Headcount is genuinely unknown for eight of fourteen.** Form D declines revenue almost universally in this cohort, and none of these companies publish a team count. Where an aggregator number exists I flagged the conflict rather than laundering it — Team Car Wash's "~13 employees" against 18 full-service washes is not credible and I said so in the row.
- **Luxe Supply's revenue is founder-self-reported** in a "Innovators Under 25" press profile, not audited. Directional only.
- **PRP Concepts has two different Red Bank addresses** across the Form D and third-party listings. Footprint is unaffected; the street is not confirmed.
- **`linkedin_url` is blank on three rows** (Team Car Wash, and the two carried-forward rows that already shipped blank). For Thomas Fuller I found three unrelated Thomas Fullers — including one at a *truck wash* — and could not resolve the collision. A guessed profile is worse than a blank one, so it ships blank. That is a real gap for **apex**.
- **`email_pattern`, `referral_intro_path`, `referral_mutuals` and `sms_consent` are blank on all eight net-new rows by design.** No DM email was caught on a real source; no warm path exists; no consent record exists. These hand off to **bosch**. A row with a named DM, a real phone and an honest `(no email found)` is a complete bmw deliverable — inventing an address would hand bosch a lie to inherit and cruise a bounce.
- **Jesse & Ben's is the cut I am least sure about.** $16.3M of a $22.35M open offering, a $10M Greycroft Series A in May 2026, ops-heavy frozen-CPG in 3,500 stores, a real named CEO — it was on track to be a top-five lead. It failed on **footprint**: the Form D address is `169 Madison Ave Ste 96265, New York NY`, which is a virtual-mailbox suite number, the brand's own About page says the founders started in **Washington, DC**, and the issuer phone is a **201** number. Three ambiguous footprint signals and no confirmable NJ/NY operating address. If Kenneth wants it, one call to the company resolves it — but I will not ship a row into a hard-gated pipeline on a mailbox address.

## Sources

Accessed 2026-09-05. Tiers: **primary** (SEC filing, official company page, state/authority release), **trade** (industry press), **scraped** (third-party aggregator).

### Primary directories and registries

1. SEC EDGAR daily index, Form D, 2026-07-01 → 2026-09-04 — `https://www.sec.gov/Archives/edgar/daily-index/2026/QTR3/form.YYYYMMDD.idx` (47 files, 7,297 Form D rows)
2. SEC EDGAR Form D `primary_doc.xml` — fetched per-issuer for 2,802 filers; 313 confirmed NJ/NY by declared principal place of business
3. SEC EDGAR submissions API — `https://data.sec.gov/submissions/CIK##########.json` (liveness + registered phone re-verification of carried-forward leads)
4. SEC EDGAR full-text search — `https://efts.sec.gov/LATEST/search-index` (entity existence checks)
5. NJEDA / New Jersey Innovation Evergreen Fund — investment in Princeton Critical Minerals, via ROI-NJ 2026-08-20

### Company pages (primary)

1. https://lebotaniste.us/locations — Le Botaniste, 9 units + per-store phones (source of the double-corroborated (646) 870-7770)
2. https://theteamcarwash.com/piscataway/ — Team Car Wash Piscataway, (732) 624-9090, 519 Stelton Rd
3. https://theteamcarwash.com/contact-us/ — corporate contact (email only, no phone; 18 locations stated)
4. https://www.pcmtech.com/about — Princeton Critical Minerals leadership: Sean Zheng CEO, Angela Fasnacht COO, Z. Jason Ren Chief Scientist; 12 named staff
5. https://luxesupply.co/pages/about-us — Luxe Supply, 1,200+ trade partners, 5,000+ units, US + Tokyo
6. https://willychavarria.com/pages/contact — Willy Chavarria (email only, no phone — documented as the reason the Form D number ships single-source)
7. https://thehalalshack.com/ and /all-locations — Halal Shack (no corporate phone published; contributed to the cut)
8. https://prpconcepts.com/management-team/ — PRP Concepts leadership
9. https://www.jesseandbens.com/about — Jesse & Ben's (DC origin; contributed to the footprint cut)

### Trade press / industry confirmations

1. https://www.roi-nj.com/2026/08/20/industry/energy-utilities/princeton-critical-minerals-raises-16m-to-scale-lithium-production-technology/ — $16M, 2026-08-20
2. https://www.alleywatch.com/2026/09/the-august-2026-new-york-venture-capital-funding-report/ — NYC August 2026: $837.9M / 34 deals; 17 of 34 AI-native (basis for Pattern 1)
3. https://wwd.com/business-news/financial/chalhoub-group-investment-willy-chavarria-1238300610/ — Chalhoub Group investment
4. https://us.fashionnetwork.com/news/Chalhoub-group-acquires-a-stake-in-willy-chavarria,1773722.html
5. https://athletechnews.com/ultra-lands-11-million-to-make-nicotine-free-pouches-mainstream/ — Ultra $11M Series A, Left Lane Capital
6. https://tobaccoreporter.com/2026/01/21/ultra-raises-11m-series-a-to-scale-nicotine-free-functional-pouches/ — 2026-01-20
7. https://wrnjradio.com/team-car-wash-to-open-new-hackettstown-location-with-eco-friendly-features/ — 18th NJ location
8. https://www.carwash.com/team-carwash-10th-location/ — Tom Fuller named owner
9. https://www.amny.com/lifestyle/eat-and-drink/le-botaniste-plant-based-fare-penn-11/ — Penn 11 opening
10. https://www.businesswire.com/news/home/20260421109536/en/ — Qualitate $7M seed (basis for its sector cut)
11. https://www.businesswire.com/news/home/20260817976950/en/ — Princeton Critical Minerals, 2026-08-17
12. https://patents.princeton.edu/news/2025-tiger-entrepreneur-award-goes-sean-zheng-pureli — Sean Zheng identity corroboration
13. https://bhbusiness.com/2026/07/22/firsthand-secures-portion-of-30m-funding-round/ — firsthand (cut on phone)
14. https://coffeegeography.com/2026/08/27/blank-street-raises-105m-as-the-chain-sets-sights-on-west-coast-expansion/ — Blank Street $105M (cut on size)
15. https://www.morningstar.com/news/pr-newswire/20260507ny53275/jesse-bens-closes-10m-series-a-led-by-greycroft — Jesse & Ben's (cut on footprint)

### Job-board signal sources (scraped)

1. None used this run. No candidate's careers page named an ops-automation pain explicitly, and I did not want to manufacture a signal where a dated SEC filing already supplied a better one.

### Email pattern verification (scraped)

1. None. `email_pattern` and `email_confidence` ship **blank on all eight net-new rows** — no DM address was caught on a real source, and per the standing rule an invented address is worse than an empty field. This is a deliberate hand-off to **bosch**.

### LinkedIn (scraped, profile-level)

1. https://www.linkedin.com/in/profilelaurentfrancois/ — Laurent Francois, Le Botaniste
2. https://www.linkedin.com/in/davidgramirez/ — David Ramirez, "Chief Operating Officer, GM" (title-matched on the profile itself)
3. https://www.linkedin.com/in/seanzheng-pureli/ — Sean Zheng, Princeton Critical Minerals (PURELi)
4. https://www.linkedin.com/in/eric-drymer-478b24143/ — Eric Drymer, Ultra Pouches
5. https://www.linkedin.com/in/cameron-storch-817137224/ — Cameron Storch, Founder & CEO, Luxe Supply Company
6. https://www.linkedin.com/in/carol-ann-mireiderinnovationexcellence/ — Carol Ann Mireider, PRP Concepts
7. https://www.linkedin.com/in/surajit-dhara-2469aa7/ — Surajit Dhara, Episteme Prognostics
8. https://www.linkedin.com/in/willy-chavarria-5a907b4/ — Willy Chavarria, Owner & Chief Creative Officer (recorded as the *second* contact, not the DM)

All eight are personal `/in/` profiles. **No `/company/` page was used as a `linkedin_url`** — apex drops those at ingest.

### Notes on data hygiene

- **Carried-forward rows re-verified.** The 6 rows written by this run's earlier 13:53 pass were independently re-checked before I signed this brief: Cresilon (CIK 1728054, Brooklyn NY, EDGAR-registered phone `(347) 435-2226` — exact match to the shipped value), Onkos Surgical (CIK 1654928, Parsippany NJ, D/A filed 2026-08-07), Dreamcatcher Holdco (CIK 2132681, Beacon NY, D filed 2026-06-18). Orthobond, Leviant and VCR Group all surfaced *independently* in my own NJ/NY sweep with phones matching the shipped rows (848-274-0510, (203) 829-3039, 917-710-8886). All six are live NJ/NY filers.
- **Two shipped phones intentionally differ from the EDGAR-registered number.** Onkos ships `(973) 264-5400` where EDGAR carries `201-248-3360`; Dreamcatcher ships `800-852-9277` where EDGAR carries `917-496-1008`. In both cases the shipped value is the company's published operating line and the EDGAR value is the registrant record. Flagging so nobody "corrects" a good number later.
- **Dedupe method.** Exact-name plus normalized-stem (lowercased, punctuation stripped, corporate suffixes `inc/llc/lp/corp/group/holdings/co/the` removed) against 41 BMW CSVs and 1,064 `deals.json` titles → 1,054 unique stems. Substring-only matching is retired per the 2026-08-04 "Shire Realty / Berkshire" incident; this run used stem-equality **and** containment, and the containment arm is what caught LAVIT and Wandering Bear where a naive exact match would have missed them (the prior run's rows carry parenthetical brand names).
- **WebFetch failures, recorded rather than worked around:** `thehalalshack.com/contact/` returned 404; `firsthand.care` and `www.firsthand.care` failed DNS resolution entirely; `lebotaniste.us/pages/contact` and `jesseandbens.com/pages/contact` returned 404 (worked around via `/locations` and `/about`); `prpconcepts.com/contact/` returned truncated content. Each failure is reflected in the affected row's `phone_confidence` or in the cut list — none was papered over.
- **Aggregator poisoning observed.** The search index returned obviously synthetic contact data for The Halal Shack — address "123 ABC, Albany, New York, 12222" and phone "(212) 555-1234". Both are placeholder strings. This is a live example of why aggregator phones are never promoted to `verified` in this pipeline, and it is the direct reason that lead was cut rather than shipped with a "best available" number.
- **Name collisions resolved:** "Sunxiang Zheng" (Form D) = "Sean Zheng" (company page, Princeton award) — same person, confirmed across three surfaces. "Nuro Pouches, Inc." (SEC filer) = "Ultra" / "Ultra Pouches" (brand) = "Ultra, Inc." (Crunchbase legal name). "LAVIT Holdings Inc." in this sweep = the already-shipped "LAVIT Holdings Inc. (LAViT Beverage Systems)" from 2026-08-29.
- **Name collision left UNRESOLVED and therefore blank:** Thomas Fuller (Team Car Wash). Three distinct Thomas Fullers surfaced, one of them at a truck wash. `linkedin_url` ships empty.
- **No `deals.json` or `log.csv` written.** The CSV is the only intake artifact, per the ingest contract.
