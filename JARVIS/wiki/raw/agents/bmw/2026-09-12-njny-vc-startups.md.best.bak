---
agent: bmw
query: NJ/NY VC- and growth-equity-funded operating companies in ops-heavy NON-software sectors - third pass on a lane swept twice in 14 days
date: 2026-09-12
industry: Venture Capital + Startups (portfolio-company side)
sub_segment: NJ/NY funded companies in ops-heavy non-engineering sectors - CPG/food, apparel, precision manufacturing, multi-site hospitality
geo: New Jersey / New York only (hard gate)
size_band: 10-500 headcount (Kenneth override, 2026-08-27); revenue not enforced
pitch: Operational AI infrastructure for a company that just took on capital and the ops load that came with it - $2,500 flagship build
leads_delivered: 4
top_signal: Willy Chavarria's COO sits on a 40-person apparel house that just closed $7,965,654 from Chalhoub Group and FAE expressly to accelerate global expansion - a real COO seat, a real phone, and an ops load that tripled in a quarter
csv: 2026-09-12-njny-vc-startups.csv
---

# NJ/NY Venture Capital + Startups lead list: the third pass on a lane that is genuinely thin

## Scope

- **Industry / sub-segment:** VC and growth-equity **portfolio companies**, not the funds. The screen is funded NJ/NY companies in ops-heavy **non-software** sectors. A funded software startup already owns the engineering bench Auctus sells instead of, so it fails the gate by construction.
- **Geo:** New Jersey / New York only. Hard gate, tested against the operating HQ. Delivered split: **3 NY / 1 NJ**, zero out-of-footprint rows.
- **Size band:** 10-500 headcount (Kenneth's 2026-08-27 override). Revenue not enforced.
- **Requested vs delivered:** up to 15 requested, **4 shipped.** Not padded. Read the funnel before reading that as underperformance.
- **Run date:** 2026-09-12.

**The one thing to know about this run.** This lane was swept on 2026-08-29 and again on 2026-09-05, and the 09-05 run was thorough — it screened 4,784 SEC filings and hand-researched 76 companies. Seven days later the marginal surface is small, and I am reporting that rather than filling the sheet. What I did instead of re-sweeping the same ground: the 09-05 run admitted it retrieved only **1,534 of 4,738** Form D primary documents (32%) before SEC rate-limited it. I re-ran that sweep to completion for June 1 – September 12 and fetched **605 of 605** non-fund-named NJ/NY primary documents — **100% coverage**, no rate-limit gap. That closed-coverage sweep is where two of the four shipped leads came from, and both were invisible to the previous run.

---

## Verification funnel

**Candidates sourced: ~3,100 screened → ~190 named companies surfaced → 30 hand-researched → cleared the gate: 4 → shipped: 4.**

| Stage | Count |
|---|---|
| SEC Form D filings, NJ/NY declared issuer state, 2026-06-01 to 2026-09-12 | **2,974** |
| After stripping fund / SPV / vehicle names | 605 |
| `primary_doc.xml` retrieved and parsed | **605 of 605 (100%)** |
| Of those, ops-heavy non-software `industryGroupType` | **95** |
| AlleyWatch: August 2026 monthly report (24 itemised) + Sept 1-10 dailies + the 9/8 weekly notable | ~59 named rounds |
| Grow-NY 2026 finalists (ESD, announced 2026-09-09) | 20, of which 9 in footprint |
| ESD press releases + NJEDA press room + NJBIZ / ROI-NJ / Insider NJ, Jun-Sep | 7 confirmed + 5 uncertain candidates |
| Hand-researched to a decision | **30** |
| **Cleared every gate** | **4** |

**Cut and why — the 26 hand-researched companies that did not ship:**

- **12 duplicates against the corpus.** The completed EDGAR sweep resurfaced a long tail of names the prior two runs already shipped: **Sydor Optics** and **Caribbean Food Delights** (both 09-05, and both were the parallel news-lane sweep's top finds — a good check that the dedupe is working), plus **Le Botaniste**, **CleanFiber**, **Onkos Surgical**, **Princeton Critical Minerals**, **Starman New Photonics**, **PRINE Health**, **Ascendia Pharmaceuticals**, **Yuvo**, **Easy Aerial**, and **Slight Ache LLC** (= Faux). Checked by exact name plus distinctive-stem match against all 44 BMW CSVs and the 1,148 companies in `deals.json`.
- **8 under the 10-headcount floor.** This is the defining cut of the run and it has one cause, described in Patterns below. **Nuravine** — 4 total employees (D&B / ZoomInfo). **Barnwell Bio** — 8 humans named on its own `/company/team` page, and three of them are a Founding VP of Engineering, a Senior Research Engineer and a Senior Research Computational Biologist, so it fails on the in-house-engineering test as well. **Nouri Foods (brand: Nomie)**, Jersey City — the founder told NJBIZ she has **no direct employees** and works with contractors. **Quantera Analytical** — founded 2025, still inside Cornell's Praxis Center incubator. **MeridianMade** — a $20.3M raise is real but the entity was founded in 2026 and is still in stealth. Also **OrganoTech**, **CryoBio**, **RETRN Bioworks**.
- **11 out of shape on size.** Over the ceiling: **Cityblock Health** ($116M Series E, ~200k members), **Rightway Healthcare** ($155M, Form D 2026-09-08), **Blank Street** ($75M Series C, 100+ stores — the 09-05 run cut this on the same grounds and I am respecting that cut), **Wonder Group**, **BeOne Medicines** (a $300M Hopewell NJ capital investment under the Next New Jersey Manufacturing Program, but the parent is a multi-billion-dollar global biopharma). Public: **Vita Coco**, **Peapack-Gladstone**, **Grace Therapeutics**, **Hepion**, and **Jersey Mike's**, which IPO'd on the NYSE on 2026-07-31. Sponsor vehicle: **Blazing Star Intermediate** (Sycamore Partners, $202.5M).
- **25 wrong sector.** The whole NYC venture tape for this window is AI and software. From AlleyWatch alone: Ultra, K Health, Flagler Health, Advocate Technologies, Ambrook, Clay, Savvy Wealth, Luminary, Antioch, Blee, Malayy, AlgoX2, Konko, Chariot Claims, Elm AI, Forus, Inspiren, Norbert Health, Diameter Pay (Jersey City, and genuinely in footprint, but blockchain infrastructure). From EDGAR: Cruisebound, Alacriti Payments, DAKODA.AI, Innabox. From Grow-NY: **Starfish Technology**, which reads as supply-chain but is a traceability network.
- **3 no phone found after working every route.** **ColdTrack** (fka NutriFresh Services), Edison NJ, is the one that hurts — a cold-chain 3PL with six facilities and a named COO is close to a perfect ICP, but `coldtrack.com/contact` publishes `support@`, `partnerships@` and `hello@` and **no voice line anywhere on the site**. A 732-248-1925 exists on aggregators (Racklify, LeadIQ) and I did not promote it into the phone column; see the next cut reason. Also **Esperto Hospitality Group** and **HoneyGrove**, whose domains do not resolve at all.
- **1 ICP mismatch found late.** **ColdTrack** again, on a second and independent ground: its own leadership page names **Garret Richardson, EVP, Head of Digital Products & Technology**, and its marketing describes proprietary route-optimisation software. A 3PL carrying a C-suite technology seat is not a company with no in-house build capability. Flagged for override below, cut here.
- **10 out of footprint.** Vine Enterprises (Carmel IN), Habasit America (GA), Twin Rivers Paper (ME), Burtons Grill (MA), Megazone (South Korea), Enzene Biosciences (India), Hotpack (UAE), Bond Aviation Holdings (a NY-flagged filer whose issuer address is Fort Lauderdale), Healthcare Shares P.B.C. (a NJ-flagged filer whose address is Fort Worth TX), XTIUM Holdings (NY-flagged, issuer address Oldsmar FL). **The last three are the sponsor-address trap running in reverse and are worth the note: EDGAR's `biz_states` field disagreed with the filing's own declared issuer address in all three cases.**
- **~35 shells, SPVs and sponsor vehicles** stripped from the EDGAR output without hand research: 599 Holdings, MHR Acquisitions, Clock Tower Industrial, Cornell Park Drive Investor, Supernum Real Estate, InvestInTheROC, BVE SFIT, TEITF Vancouver Fee Owner, 235 E 10th Holding, Victrix-Gordon Carew Tower QOF, Bolt Jesup Storage, WLI PAWA, DP 172, Quantum Spvg1, ZT Technology PE 1, MP Industrial Holdings, plus the Broadway/film production LLCs (Semester, Old Flame, MTM 2027). **Compass Management Holdco** (Iselin NJ, filed 2026-09-11, nine named executive officers, a real 732-380-0900 line) is the one I could not resolve either way — no web presence matches the entity, and the "World Partnership Holdings, LLC" promoter block is the search-fund signature. Left unresolved rather than shipped.
- **2 no headcount figure, so the size gate was never actually cleared.** **Julii Holdings** (Williamsville NY, $18,975,000 fully sold, a real 716 number, Timothy Myers named) — I could not establish what the business does. **TETmedical** (Fair Haven NJ, David Fischell, $3.53M sold with $6.28M still open) — a medical-device newco with no published staff count.
- **0 closed or dead.** Every shipped company was liveness-checked.

---

## Top leads (ranked by fit × signal × reachability)

1. **WILLY CHAVARRIA, INC.** (Brooklyn, NY) — 40-person apparel house; closed $7,965,654 from Chalhoub Group, FAE Fashion Ventures and Webster Capital on 2026-08-03 expressly to accelerate global expansion, and it has a **real COO seat** (David Ramirez) whose stated job is building the business infrastructure behind the design side — **fit 5 / signal 4 / reach 4**
2. **Medici Brands, Inc.** (New York, NY) — parent of David Protein and HallPass; $250M Series B at a $2.25B valuation on 2026-09-02, **$111,005,206 of the Reg D still unsold**, and four open supply-chain / procurement / quality reqs in NYC right now — **fit 4 / signal 5 / reach 4**
3. **QED Technologies International, LLC** (Rochester, NY) — 135-person precision-optics manufacturer; completed an $18.7M HQ expansion on 2026-08-05 and bought a Dutch metrology firm in June to stand up a European HQ — **fit 4 / signal 4 / reach 4**
4. **Montclair Hospitality Group** (Montclair, NJ) — 12+ unit multi-concept restaurant group; new Ani Ramen at Harrison Urby announced 2026-08-26, ninth Ani Ramen opened in Princeton, and a new group leader named — **fit 4 / signal 4 / reach 3**

---

## Signals worth a same-day touch

- **Willy Chavarria, Inc.** — the Form D filed **2026-08-03** shows the strategic round fully sold at $7,965,654, and the Chalhoub Group release states the money is for global expansion ([chalhoubgroup.com](https://www.chalhoubgroup.com/en/media/332/willy-chavarria-secures-strategic-investment-from-chalhoub-group-and-fae-fashion-ventures-to-accelerate-global-expansion)). A 40-person house scaling into Paris and adidas collaborations is an ops problem, not a design problem, and the person who owns that problem is the COO. Reach **David Ramirez at 646-400-7355**.
- **Medici Brands** — the strongest timing signal on the sheet, for a reason the press release does not mention: the Form D filed **2026-08-31** reports $270,920,144 sold against **$111,005,206 still remaining**. The founder is in market and thinking about the next twelve months of spend. At the same moment the careers board carries a Supply Chain Manager–Director (Procurement), a Supply Chain Analyst (Commercialization), an Operations Associate and a 3PM Quality Associate — four open ops reqs is a company that has already priced the bottleneck at four salaries and not filled it. Reach **Peter Rahal at (646) 906-8955**.
- **QED Technologies** — completed an $18.7M expansion on **2026-08-05** adding a 20,000 sq ft R&D centre, and acquired Dutch United Instruments in June to open a European headquarters ([rbj.net](https://rbj.net/2026/08/05/qed-technologies-completes-18-7-million-expansion-rochester/)). A 135-person manufacturer that just added a facility and a foreign subsidiary in the same quarter is absorbing two integration loads at once. Reach **Michael Mohammadi at +1 585 256 6540**.
- **Montclair Hospitality Group** — new unit announced **2026-08-26** at Harrison Urby, ninth Ani Ramen opened in Princeton, and a new group leader installed ([ROI-NJ](https://www.roi-nj.com/2026/08/26/lifestyle/food-hospitality/montclair-hospitality-group-to-open-ani-ramen-restaurant-at-harrison-urby/)). Reach **Luck Sarabhayavanija via (973) 337-5299** — that is the flagship Montclair Ani Ramen line, not a corporate switchboard; ask to be routed.

---

## Patterns I noticed

**1. Grow-NY is an excellent dated signal and the wrong size cohort, and that is worth knowing before anyone works it again.** ESD announced the 20 Grow-NY 2026 finalists on 2026-09-09 — a first-party, dated, itemised list naming each company's city and what it physically does, in exactly the food/beverage/agriculture sectors this lane wants. Nine of the twenty are in footprint. **Zero of the nine cleared the headcount floor.** Nuravine has 4 employees; Nomie has none; Quantera is inside a Cornell incubator; Barnwell Bio names 8 humans. Grow-NY selects pre-seed and seed companies by design, so the cohort sits structurally below 10 heads. **Do not re-work the Grow-NY finalist list for this pitch.** It would be a genuinely good source for a pitch aimed at 2-to-8-person founders, and it is worth revisiting after the November Rochester summit when the $1M and $500k winners are named — a winner that then hires is a different company.

**2. Closing the previous run's EDGAR coverage gap was worth more than any new source.** The 09-05 run fetched 32% of its primary documents before SEC rate-limited it, and said so honestly. Refetching to 100% for June-September produced **95 ops-heavy NJ/NY issuers**, and it is where **Willy Chavarria** came from — a $7.97M fully-sold round by a nationally-covered Brooklyn fashion house that no funding database in this sweep surfaced, because apparel brands do not appear in venture press. **The lesson generalises: when a prior run reports partial coverage of a deterministic source, refetching the remainder beats adding a new source.** The mechanics that made it cheap: page `efts.sec.gov` in 10-day windows with `q=%22%22`, filter on `biz_states` client-side, then fetch `primary_doc.xml` per filing at ~0.1s spacing. Full four-month NJ/NY sweep, 2,974 filings, no 429s.

**3. The NYC venture tape has stopped producing leads for this lane, and the number is stark.** August 2026 was NYC's lightest deal month of the year — 34 rounds, $837.9M — and across the August monthly report, every September daily through the 10th, and the 9/8 weekly notable, **not one round went to a company that clears this lane's sector test.** Every qualifying lead on this sheet came from a non-venture surface: an SEC filing, an ESD release, or trade press. **If this lane runs again, cut AlleyWatch from the sweep entirely and spend the time on EDGAR and the state agencies.** It is 59 named rounds for zero yield, three runs running.

**4. A company's own leadership page beats every aggregator, and this run it cut a lead rather than adding one.** Aggregators told me ColdTrack's CEO is Ruben Cortez. `coldtrack.com/about` names **Guy Ironi** as CEO with Cortez absent entirely — the aggregator record is stale by at least one CEO. The same page then disqualified the company by naming an **EVP, Head of Digital Products & Technology**. Both facts came from one fetch of a page that costs nothing to read. **Read the target's own leadership page before scoring, not after** — it resolves the DM and tests the in-house-build question in the same request.

**5. `biz_states` in EDGAR full-text search is a filing-system artifact, not an operating footprint, and it fires in both directions.** Three filers this sweep carried NJ or NY in `biz_states` while their own declared issuer address said Fort Lauderdale, Fort Worth and Oldsmar FL. The 09-05 run found the same trap pointing outward (Luxe Supply shipped as Rye Brook NY, actually Stamford CT). **The gate that works is the address inside `<issuerAddress>` in `primary_doc.xml`, cross-checked against the company's own site — never the search index's state field.** Cheap, and it is the difference between a NJ/NY sheet and a national one.

---

## Where I'm uncertain

- **Four leads against an ask of fifteen is the finding, not a shortfall.** This lane has now been worked three times in fifteen days over the same NJ/NY footprint. The prior run hand-researched 76 companies to ship 25; I hand-researched 30 to ship 4, because the 25 easy ones are already in the corpus. **My recommendation: retire the weekly cadence on `vc-startups` and run it monthly.** A month of accumulation would let the EDGAR and ESD surfaces refill; a week does not.
- **All four phones are `main-line`, none are direct dials, and one is weaker than that.** Medici's, Willy Chavarria's and QED's are real first-party switchboards. **Montclair Hospitality Group's is the published line for its flagship Montclair restaurant**, because the company publishes no phone, no email and no mailing address on either `/about` or `/contact`. It will be answered by a host stand. I shipped a real number that reaches a real human over an unreachable perfect one, and labelled it honestly.
- **Montclair Hospitality Group's headcount is derived, not found, and the arithmetic is in the row.** Nine Ani Ramen House units is a cited fact; six further concepts is a cited fact; ~25 FTE per full-service unit is my assumption. Nothing corroborates the band — unlike the 09-05 run's Team Car Wash derivation, which at least had a LinkedIn band agreeing with it. **Treat 200-500 as an estimate and confirm it on the call.** If Kenneth would rather I had cut the row than shipped a derived band, say so and I will hold that line next run.
- **Joey Simons is reported as MHG's new group leader and I could not verify his title.** Restaurant Business Online returned HTTP 403 to every fetch, so the claim rests on a search-index snippet. He would be the better DM if it holds. **Do not use his name or title on a call until someone reads that article.**
- **Medici Brands is at the top of the band and a reasonable person could cut it.** 324 headcount is inside Kenneth's override, but ~$300M revenue is above bmw.md's default $250M ceiling and the company is valued at $2.25B. It is not F500 and I found no engineering reqs, but a company this well-capitalised may simply build in-house. **If Kenneth's filter is "small operator with a fresh capital event," it belongs; if it is "company that cannot build this itself," it may not.** I shipped it and I would not argue hard.
- **ColdTrack is the cut I would most want overruled.** Edison NJ, cold-chain 3PL, six facilities, Inc. 5000 for four consecutive years, a named COO (Luke Vaccaro) and a dated expansion signal (Jacksonville facility, ROI-NJ 2026-08-06). It fails on two counts — no first-party phone anywhere on its site, and a C-suite technology seat that reads as in-house build capability. **One call to the Edison facility resolves the phone.** The ICP question is Kenneth's to answer, not mine.
- **QED's headcount rests on a single source.** 135 global / ~90 Rochester comes from one Rochester Business Journal piece (2026-03-09). The ESD release discloses no existing headcount at all, and the company publishes none. It is six months old and the company says it has been growing.
- **Every `email_pattern` is `not-found` and every `email_confidence` is `domain-only` or `none-found`.** I confirmed the web domain on three of four rows; Medici publishes no email address at all, so even the domain is inferred from the web domain rather than observed as a mail domain. **This is a hand-off to bosch, not a gap** — a named DM plus a real phone is a complete bmw deliverable, and inventing an address would hand bosch a lie to inherit.
- **`twitter`, `instagram`, `referral_intro_path`, `referral_mutuals` and `sms_consent` are blank on all four rows, deliberately.** Willy Chavarria and Ani Ramen both run prominent brand Instagram accounts, but the spec asks for the **decision-maker's** handle and I will not substitute a brand account for a person. No warm-intro path is real for any of these four. No consent record exists for any of them, so `sms_consent` is blank and spark can never open a thread here.
- **All four `linkedin_url` cells are the decision-maker's personal `/in/` profile**, not a company page, and each was matched to the named human by role. Ramirez's and Mohammadi's are corroborated by title on an independent source; Sarabhayavanija's `/in/luck/` is short enough to be worth a second look before apex touches it.

---

## Sources

Accessed 2026-09-12. Tiers: **primary** (SEC filing, state agency release, official company page), **trade** (industry press), **scraped** (third-party aggregator).

### Primary directories and registries
1. SEC EDGAR full-text search, form type D, NJ/NY declared issuer state, 2026-06-01 to 2026-09-12 — `https://efts.sec.gov/LATEST/search-index` — 2,974 filings, 605 non-fund-named, 605 `primary_doc.xml` retrieved (100%), 95 ops-heavy.
2. SEC Form D, Medici Brands, Inc., CIK 0002069488, filed 2026-08-31 — issuer address 169 Madison Avenue Suite 2523 New York NY, issuer phone (646) 906-8955, $270,920,144 sold / $111,005,206 remaining, relatedPersons Peter Rahal / Jonathan Shulkin / Yasmina Abdel-Malek.
3. SEC Form D, WILLY CHAVARRIA, INC., Brooklyn NY, filed 2026-08-03 — issuer phone 646-400-7355, $7,965,654 sold / $0 remaining, relatedPersons William Chavarria and David Ramirez (both Executive Officer + Director).
4. Empire State Development — 2026 Grow-NY finalists, announced 2026-09-09 — `https://esd.ny.gov/esd-media-center/press-releases/empire-state-development-announces-2026-finalists-selected-eighth` — full 20-company list with city and description.
5. Empire State Development — QED Technologies International $18.7M expansion, Excelsior Jobs Tax Credit $1.5M, up to 72 jobs — `https://www.esd.ny.gov/esd-announces-18-7-million-expansion-capital-equipment-manufacturer-precision%20optics-fabricator-qed-technologies-international-monroe-county`
6. NJEDA press room — Next New Jersey Manufacturing Program awards (Starman New Photonics, BeOne Medicines), Garden State C-PACE, Aug 2026 — `https://www.njeda.gov/press-room/`

### Company leadership pages (primary)
1. `https://qedtech.com/about-qed/leadership/` and `https://qedtech.com/contact/` — Michael Mohammadi, President & CEO; +1 585 256 6540.
2. `https://www.montclairhospitalitygroup.com/about/` and `/contact/` — Luck Sarabhayavanija named as founder; **no phone, email or address published on either page.**
3. `https://www.montclairhospitalitygroup.com/team-member/luck-sarabhayavanija-copy/` — DM corroboration.
4. `https://www.aniramen.com/` — published location lines; Montclair (973) 337-5299, Jersey City (201) 408-6841, Cranford (908) 324-4165, Summit (908) 224-2085.
5. `https://www.barnwellbio.com/company/team` — 8 named humans including a Founding VP of Engineering; basis for the headcount and in-house-engineering cut.
6. `https://coldtrack.com/about/` and `/contact/` — Guy Ironi CEO, Luke Vaccaro COO, Garret Richardson EVP Head of Digital Products & Technology; **no phone published anywhere.**
7. `https://www.chalhoubgroup.com/en/media/332/willy-chavarria-secures-strategic-investment-from-chalhoub-group-and-fae-fashion-ventures-to-accelerate-global-expansion` — investor release, signal source.
8. `https://www.prnewswire.com/news-releases/medici-brands-raises-250-million-in-series-b-funding-302867137.html` — $250M Series B, 2026-09-02.

### Trade press / industry confirmations
1. `https://rbj.net/2026/08/05/qed-technologies-completes-18-7-million-expansion-rochester/` — expansion completion, 2026-08-05.
2. `https://rbj.net/2026/03/09/qed-expands-technologies-rochester-expansion-international-growth/` — 135 employees globally, ~90 in Rochester; Dutch United Instruments acquisition.
3. `https://www.roi-nj.com/2026/08/26/lifestyle/food-hospitality/montclair-hospitality-group-to-open-ani-ramen-restaurant-at-harrison-urby/` and `https://njbiz.com/ani-ramen-concept-harrison-urby/` — MHG signal.
4. `https://www.princetonmagazine.com/ani-ramen-house-opens-ninth-location-in-princeton/` — nine Ani Ramen units, the basis for the derived headcount.
5. `https://njbiz.com/nj-brands-cadootz-nomie-picky-eaters/` — Nomie/Nouri Foods has no direct employees; basis for that cut.
6. WWD, "Willy Chavarria's Business Life" and the Chalhoub investment coverage — David Ramirez co-founded the brand in 2015 and joined as COO to build business infrastructure.
7. `https://www.alleywatch.com/2026/09/the-august-2026-new-york-venture-capital-funding-report/` plus the 9/1-9/10 dailies and the 9/8 weekly notable — 59 named rounds, zero qualifying.
8. `https://www.roi-nj.com/2026/08/06/industry/logistics/coldtrack-of-edison-extends-fulfillment-footprint-with-new-facility-in-jacksonville/` — ColdTrack Jacksonville facility.

### Job-board signal sources (scraped)
1. Glassdoor / Indeed / startup.jobs, David Protein and Medici Brands, New York NY — Supply Chain Manager–Director (Procurement), Supply Chain Analyst (Commercialization), Operations Associate, 3PM Quality Associate. Four open ops reqs; no engineering reqs surfaced.

### Email pattern verification (scraped)
1. ZoomInfo, David Ramirez — redacted address `d***@willychavarria.com` confirms the mail domain only. Pattern **not** inferred from it; shipped `domain-only`.

### LinkedIn (scraped, profile-level)
1. `https://www.linkedin.com/in/peter-rahal-037bba43/` — Medici Brands.
2. `https://www.linkedin.com/in/davidgramirez/` — WILLY CHAVARRIA, COO & GM.
3. `https://www.linkedin.com/in/michaelmohammadi/` — QED Technologies, President & CEO.
4. `https://www.linkedin.com/in/luck/` — Montclair Hospitality Group / Ani Ramen.

### Notes on data hygiene
- **`roi-nj.com` and `njbmagazine.com` returned HTTP 403 to every WebFetch**, article and category pages alike. Everything sourced from ROI-NJ in this brief came through search snippets, so its article-level detail is second-hand and I have marked the two signals that rest on it.
- **`restaurantbusinessonline.com` returned HTTP 403**, which is why Joey Simons' title at MHG is unverified.
- **`njeda.gov/news/`, `/newsroom/` and `/press-releases/` all return 404.** The working path is **`njeda.gov/press-room/`**, and its pagination does not reach past August 2026 — June and July NJEDA releases could not be enumerated directly. Worth canonicalising the correct path for the next run.
- **`esd.ny.gov` pagination skips erratically across June-July**; I can certify the Grow-NY and QED releases but not exhaustive coverage of the period.
- **`drinkrecoup.com`, `organotech-llc.com` and `quantera.as` could not be fetched** — the sandbox could not verify the domains. Those three Grow-NY candidates were cut on headcount evidence from other sources, not on the fetch failure.
- **EDGAR full-text search returned intermittent HTTP 500s** under concurrent access and one query for "Every Media" failed outright. All 500s were retried to success; the 605/605 retrieval figure is complete, not estimated.
- **EDGAR's `locationCode` / `locationCodes` query parameter is silently ignored** — it returns unfiltered national results. State filtering must be done client-side on `biz_states`, and then re-checked against `<issuerAddress>`.
- No name collisions were found among the four shipped decision-makers. The Ruben Cortez / Guy Ironi discrepancy at ColdTrack was a stale aggregator record, resolved against the company's own page, and that company was cut on other grounds.
