---
agent: bmw
query: "Build a target list of 25 small/mid-market companies in the Owner-run HVAC / plumbing contractors vertical where the highest-fit AI gap from the Mercedes brief is most likely to land. Find decision-makers (ops VP / COO / equivalent). Surface buying signals."
date: 2026-10-20
industry: Owner-run HVAC / plumbing contractors
sub_segment: NAICS 238220 shops with 2-15 techs where the owner holds the NJ Master Plumber or Master HVACR license; 8 ex-Hudson counties (Bergen, Essex, Middlesex, Monmouth, Morris, Passaic, Somerset, Union)
geo: New Jersey (Tri-State primary)
size_band: 2-15 field techs (Census proxy 5-19 employees); revenue <$5M (inference)
pitch: "Missed-Call Number": open with the LSA charge on unanswered calls (live since 2026-10-01), close on a free call where the owner leaves with their own missed-call count. The paid version is the $2,499 Diagnostic; Estimate Chase is the first Build.
leads_delivered: 23
top_signal: "Lanzo Plumbing & Sewer (Hackensack): 3 BBB complaints Aug-Oct 2025 on phone staff and responsiveness, office open Mon-Fri 9-5 only. Douglas F. Lanzo, Owner (DCA-active Master Plumber), (201) 488-4383, doug@ email published."
csv: 2026-10-20-nj-hvac-plumbing-missed-call.csv
mercedes_brief: JARVIS/wiki/raw/agents/mercedes/2026-10-19-nj-hvac-plumbing.md
prompt_template: bmw-weekly.md
---

# Owner-run HVAC / plumbing (NJ) lead list: Missed-Call Number

**Read this first: the Rolls gate wanted an owner-direct phone on every row, and none of the 23 has one.** Every phone is the shop's published line (`main-line`). Public sources (BBB, DCA, shop sites, Bradford White/Noritz finders) never print an owner's cell, and the DCA roster carries no phone at all, as Mercedes found. In a 2-15 tech shop the published line is the shop line, not a corporate switchboard. Even so, 8 of 23 rows show a named office manager, CSR or "a team member answers" layer, and on tape gatekeeper dials have gone 0 for 29. Lanzo is one of the 8, and its published owner email is the way around that layer. **14 rows score reach ≥3**: no office layer seen, or an owner path around it. Dial those first. They are the real test of Mercedes' falsifier ("owner pickups ≥3 of 20", kill check 2026-10-24).

## Scope
- **Industry:** owner-run HVAC / plumbing contractors (NAICS 238220). **Geo:** NJ, 8 ex-Hudson counties. **Size:** 2-15 techs.
- **Pitch:** the Mercedes 10-19 recommended wedge. Gap 2 (LSA missed-call charges, billed since 2026-10-01) is the opener, Gap 1 (the owner's missed-call number) is the close, and Gap 3 (Estimate Chase) is the expansion.
- **DM title family:** Owner / President / Co-Owner / CEO who is the shop's NJ Master Plumber or Master HVACR licensee of record. There is no ops-VP or COO seat at this size; the owner *is* the ops seat.
- **Requested 25, delivered 23** (short by 2; see funnel). Run date 2026-10-20.
- **Brief pairing:** target brief is `mercedes/2026-10-19-nj-hvac-plumbing.md`, the newest with an Auctus-fit callout. No newer consultant-mode brief covers this vertical.

## Verification funnel
- **Candidates sourced: ~110 → cleared the gate: 23 → shipped: 23.** Five workers ran in two waves.
- **Wave 1** (WebSearch summaries, 3 workers): 65 sourced, 9 provisional clears. It couldn't surface owner names: about 17 of 65 shops print no owner anywhere searchable.
- **Wave 2** (BBB-first, 2 workers): 45 sourced, 20 provisional clears. The **BBB "Business Management" field** gave an owner name on nearly every profile, and the **NJ DCA license lookup** (Playwright form POST) confirmed an active master license for 10 owners.
- **Cut 6 of 29 provisional clears:** Mainstream P&H (likely solo, "owner-operator"), Kenneth Schmidt P&H (owner plus one assistant; 2026 liveness unshown), Good Tidings (owner unconfirmed; likely >15 staff with live answering; it was the only row with an LSA badge), Swanton Energy (phone conflict: the site shows toll-free 888, and two different 732 numbers came from secondary sources only), Karl Deigert Enterprises (no size evidence, commercial-leaning), Bruce S. Lessing (no size evidence, site unreadable, single-source).
- **Cut and why (whole funnel, approx.):** ~12 franchise/PE/acquired (Roto-Rooter x6, Mr. Rooter, Benjamin Franklin, 1-800-Plumber, Gold Medal, Air Experts/ARS, Browns→Meyers, Fras-Air/Service Experts, Anthony's→Danley 911). ~10 over size (Air Group, A.J. Perri, Pruzansky, Russo Bros, Mazzer, Advanced P&D, All Week, A. Bailey, Service Professionals, Paul M. Noll). ~22 no owner name or license mismatch (incl. Accu-Rooter, Chapman Bros). ~3 solo. ~20 out of county. ~10 not enough data after fetch. 0 duplicates against `deals.json` (1,386 rows; no NJ HVAC/plumbing shop was in the pipeline).

## Top leads (ranked by fit × signal × reachability)
Reach is scored on gatekeeper risk: 4 = owner-answers evidence, 3 = no office layer seen, 2 = office layer evidenced.

1. **Lanzo Plumbing & Sewer** (Hackensack, Bergen): the only dated call-handling signal on the list. BBB complaints 2025-08 to 2025-10 cite rude phone staff and "no response from him". Owner is a DCA-active master plumber. fit 4 / signal 3 / reach 3
2. **Gladiator Services** (Hillsdale, Bergen): hiring 4 field roles and no dispatcher, so calls still route to the owner. Dual master licenses (DCA-active). fit 5 / signal 2 / reach 3
3. **Maccabi Plumbing & Heating** (West Orange, Essex): 1 van in 2019, 4 trucks by 2025, open Mon-Sat and closed Sunday. Fast growth on a thin back office. fit 4 / signal 2 / reach 3
4. **Alexander Plumbing, Heating & AC** (North Brunswick, Middlesex): about 8 staff, listed 24h, owner gives estimates himself. Single-source owner. fit 4 / signal 2 / reach 3
5. **H. Hofmeister & Co.** (Westwood, Bergen): dual DCA-active master licenses, 360 Google reviews, recent rebrand. fit 4 / signal 2 / reach 3
6. **RupCoe Plumbing, Heating & AC** (South Plainfield, Middlesex): about 15 staff, hiring techs, but 24/7 answered phones and an office manager. Expect a gatekeeper. fit 4 / signal 2 / reach 2
7. **Dawson Mechanical Contracting** (Berkeley Heights, Union): 7 staff. Owner teaches CE for the NJ State League of Master Plumbers. fit 5 / signal 1 / reach 3
8. **Bobby Van Plumbing, Heating & Cooling** (Hawthorne, Passaic): the best owner-answers evidence on the list (a review says Bobby picked up himself). fit 3 / signal 1 / reach 4
9. **Allure Plumbing and Heating** (River Edge, Bergen). fit 4 / signal 1 / reach 3
10. **Jeffrey Burke Plumbing & Heating** (Bound Brook, Somerset): careers page live; business manager and dispatcher on the phones. fit 3 / signal 2 / reach 2
11. **Houdini Plumbing Service** (Middletown, Monmouth): BBB-accredited 2026-02-24; Ashley schedules. fit 3 / signal 2 / reach 2
12. **Force Plumbing & Heating** (Hazlet, Monmouth): "now hiring"; a team member answers. fit 3 / signal 2 / reach 2
13. **Flood Watch Plumbing** (Ridgewood, Bergen). fit 3 / signal 1 / reach 3
14. **William Travisano Plumbing and Heating** (Caldwell, Essex): solo risk. fit 3 / signal 1 / reach 3
15. **Curcio Plumbing & Heating** (Basking Ridge, Somerset): 16 staff, top of band. fit 3 / signal 1 / reach 3
16. **Pipe Fitters Plumbing Heating & Cooling** (Kenilworth, Union): closed Sunday, after-hours gap. fit 3 / signal 1 / reach 3
17. **Continental Plumbers** (Union, Union). fit 3 / signal 1 / reach 3
18. **Master Group HVAC** (Clifton, Passaic). fit 3 / signal 1 / reach 3
19. **TM Adams, Inc.** (Elmwood Park, Bergen): office manager on BBB. fit 4 / signal 1 / reach 2
20. **Above and Beyond Plumbing and Heating** (Pine Brook, Morris): office manager on BBB. fit 4 / signal 1 / reach 2
21. **MarGo Plumbing Heating Cooling** (Cedar Grove, Essex): name conflict (DCA Goran vs BBB Joseph Vragolic) plus office staff. fit 3 / signal 1 / reach 2
22. **Rylee Home Services** (Milltown, Middlesex): about 14 staff, 820 HomeAdvisor leads (a paid-lead buyer). Single-source CEO. fit 3 / signal 1 / reach 2
23. **Regional Plumbing and Heating** (Westfield, Union). fit 3 / signal 1 / reach 2

**Dial order for the falsifier test (owner pickup):** start with the 14 rows at reach ≥3 (Bobby Van, Lanzo [ask for Doug or email him first], Gladiator, Maccabi, Alexander, Hofmeister, Dawson, Allure, Flood Watch, Travisano, Curcio, Pipe Fitters, Continental, Master Group), then the 9 gatekept rows. Log each as owner / gatekeeper / voicemail so the 10-24 kill check has clean rows.

## Signals worth a same-day touch
- **Lanzo Plumbing & Sewer**: BBB complaints dated 2025-08-26 and about 2025-10-16 on phone handling and responsiveness; office open 9-5 weekdays only ([BBB complaints](https://www.bbb.org/us/nj/hackensack/profile/plumber/lanzo-plumbing-sewer-llc-0221-90160043/complaints)). Reach Douglas F. Lanzo at (201) 488-4383 or doug@lanzoplumbingandsewer.com. Don't quote the complaints; use the LSA opener.
- **Gladiator Services**: careers page hiring 4 field roles with no office role ([careers](https://www.gladiatorservicestoday.com/about/careers/), undated, page (c)2026). Reach James D. Hodges II at (201) 497-3312.
- **Houdini Plumbing Service**: BBB accreditation 2026-02-24, paying for reputation this year. Reach Vincent Parise at 732-542-0969.

Everything else is `name-only (no signal)`: **2 dated signals of 23**. See "Where I'm uncertain".

## Patterns I noticed
- **BBB + DCA is the canonical source pair for this segment, not GBP.** BBB "Business Management" gave an owner on ~95% of profiles in wave 2, versus about 0 from WebSearch summaries in wave 1. The DCA lookup confirms the license without a CAPTCHA: load `newjersey.mylicense.com/verification/Search.aspx` and POST the license number with `__VIEWSTATE`/`__EVENTVALIDATION`. Prefixes: **36BI = Master Plumber, 19HC = Master HVACR, 13VH = home-improvement registration** (not a trade license). Sites often print a short form (#13249 = 36BI01324900). **This answers Mercedes' VERIFY #2 in practice:** the license number on the site or BBB is the shop-to-licensee join. Canonicalize it for the next pass: BBB category search by town → profile `/details` → DCA POST.
- **The gatekeeper layer shows up at about 7 staff.** Shops around 7-15 staff mostly carry a named office manager on BBB (often a family member: Tiffany Delaman, Mary Vragolic). Shops under ~6 don't, but they carry solo risk. The pitch's sweet spot (owner still answers, enough volume to miss calls) is a narrow 3-7 tech band.
- **LSA presence is invisible to these tools.** 1 of ~110 sites showed a Google Guaranteed badge (Good Tidings, cut). LSA enrollment shows on the Google local pack, not on shop sites. The opener has a fallback ("when you're under a sink…"), but the LSA share in this list is unknown, which is Mercedes' own open question.
- **Consolidator contamination is about 11% of raw sourcing** (Roto-Rooter alone 6 hits, plus Danley 911, Meyers, ARS, Service Experts). Rebrands are the tell: Browns redirects to Meyers, and Anthony's is "now part of the Danley 911 Family".

## Where I'm uncertain
- **No owner-direct phones.** All 23 are `main-line`. That fails the Rolls steer's owner-direct gate (`areas/auctus/bmw/2026-10-18-context-…/brief.md`) and passes bmw.md's gate. The first 20 dials are the actual test; don't read a low pickup rate as a data error.
- **Signals are thin:** 21 of 23 are name-only. Indeed/ZipRecruiter dispatcher postings and dated Google reviews need a browser pass on Google Maps and Indeed, which wasn't run this time.
- **Size unverified** on Burke, Pipe Fitters, Continental, Master Group and Regional, plus solo risk on Travisano. Confirm crew size in the first 30 seconds of the call.
- **Single-source owners:** Alexander, Force, Allure (owner role), Burke, Houdini, Continental, Master Group, Rylee, Regional. BBB owner fields can be stale, so ask for the owner by first name.
- **Phone-source caveats:** Alexander's 609 number comes from an aggregator. Bobby Van's comes from BBB (no site). Gladiator, Hofmeister, TM Adams and Master Group each have a second listed number.
- **Name conflict:** MarGo (Goran vs Joseph Vragolic). **Ownership change risk:** Rylee (LLC formed 2023-11 on a "25-year" shop).
- **No emails pattern-guessed.** 12 rows carry a site-published address (several generic inboxes). 11 are blank and go to bosch. LinkedIn is blank on all 23: none was verified.

## Sources

Accessed 2026-10-20. Tiers: **primary** (state regulator directory, shop's own site), **trade** (industry/local press, manufacturer contractor finders), **scraped** (third-party aggregator).

### Primary directories and registries
1. NJ Division of Consumer Affairs license verification: https://newjersey.mylicense.com/verification/Search.aspx (10 licenses confirmed ACTIVE: Hodges, Adams, DiSanti, Cartagena, Lanzo, Hofmeister, Dealaman, Travisano, G. Vragolic, Van Vlaanderen). Primary.
2. BBB profiles (owner / Business Management, licenses, phones): Gladiator https://www.bbb.org/us/nj/hillsdale/profile/plumbing-and-heating/gladiator-services-llc-0221-90218190 · TM Adams https://www.bbb.org/us/nj/elmwood-park/profile/plumber/tm-adams-inc-0221-90194383 · Allure https://www.bbb.org/us/nj/bergenfield/profile/plumber/allure-plumbing-and-heating-llc-0221-90109026 · Flood Watch https://www.bbb.org/us/nj/ridgewood/profile/plumber/flood-watch-plumbing-0221-27000934 · Lanzo https://www.bbb.org/us/nj/hackensack/profile/plumber/lanzo-plumbing-sewer-llc-0221-90160043 · Hofmeister https://www.bbb.org/us/nj/westwood/profile/plumber/h-hofmeister-co-inc-0221-4003630 · Above and Beyond https://www.bbb.org/us/nj/pine-brook/profile/plumber/above-and-beyond-plumbing-and-heating-llc-0221-90184142 · Travisano https://www.bbb.org/us/nj/caldwell/profile/plumber/william-travisano-plumbing-heating-0221-90047119 · MarGo https://www.bbb.org/us/nj/cedar-grove/profile/plumber/margo-plumbing-heating-cooling-inc-0221-90008304 · Bobby Van https://www.bbb.org/us/nj/hawthorne/profile/plumber/bobby-van-plumbing-heating-cooling-0221-90049638 · Dawson https://www.bbb.org/us/nj/berkeley-hts/profile/plumber/dawson-mechanical-contracting-llc-0221-90072877 · RupCoe https://www.bbb.org/us/nj/s-plainfield/profile/plumber/rupcoe-plumbing-heating-air-conditioning-0221-16005591 · Rylee https://www.bbb.org/us/nj/milltown/profile/air-conditioning-contractor/rylee-home-services-0221-90229834 · Burke https://www.bbb.org/us/nj/bound-brook/profile/plumber/jeffrey-burke-plumbing-heating-llc-0221-90099741 · Houdini https://www.bbb.org/us/nj/middletown/profile/plumber/houdini-plumbing-service-0221-90240396 · Regional https://www.bbb.org/us/nj/westfield/profile/plumbing-and-heating/regional-plumbing-and-heating-llc-0221-90224507 · Continental https://www.bbb.org/us/nj/union/profile/plumber/continental-plumbers-llc-0221-90203763 · Pipe Fitters https://www.bbb.org/us/nj/kenilworth/profile/plumber/pipe-fitters-plumbing-heating-cooling-llc-0221-90129721 · Master Group https://www.bbb.org/us/nj/clifton/profile/plumbing-and-heating/master-group-hvac-0221-90220363. Primary-adjacent (BBB-maintained).

### Shop sites (primary)
1. https://www.gladiatorservicestoday.com/ (+ /about/careers/) · https://tmadams.com/ · https://www.allureplumbingandheating.com/ · https://floodwatch-nj.com/ · https://lanzoplumbingandsewer.net/ · https://www.hhofmeisterplumbing.com/ · https://www.aboveandbeyondplumbingnj.com/ · https://wtplumbingheating.com/ · https://www.margoplumbing.com/ · https://maccabiplumbing.com/ · https://curcioplumbingandheating.com (+ /our-story) · https://www.forceplumbingandheating.com/ (+ /careers) · https://www.dawsonmechanical.com · https://www.rupcoeplumbing.com/careers · https://ryleehomeservices.com/ · https://jeffburkeplumbing.com (+ /careers/) · https://houdiniplumbing.com · https://regionalplumbingheating.com · https://www.continentalplumbers.com/ · https://www.pipefittersplumbing.com · https://mastergroupnj.com

### Trade press / industry confirmations
1. Jewish Link, "Maccabi Plumbing: Quality Services You Can Rely On," 2025-07-10: https://jewishlink.news/maccabi-plumbing-quality-services-you-can-rely-on/
2. Patch, Hazlet plumbing business establishes HQ on Route 36, 2020-10-30: https://patch.com/new-jersey/holmdel-hazlet/hazlet-plumbing-business-establishes-headquarters-route-36
3. Barchart, Hofmeister rebrand release (date unread): https://www.barchart.com/story/news/31918863/leading-bergen-county-plumbing-company-rebrands-as-h-hofmeister-co-inc-plumbing-heating-ac-sewer
4. Bradford White contractor finder (headcounts): Curcio https://contractorfinder.bradfordwhite.com/contractors/curcio-plumbing-andamp-heating-inc-8881-basking-ridge-nj · Alexander https://contractorfinder.bradfordwhite.com/contractors/alexander-plumbing-heating-andamp-air-conditioning-inc-8830-princeton-nj · RupCoe https://contractorfinder.bradfordwhite.com/contractors/rupcoe-plumbing-heating-and-air-conditioning-28359-south-plainfield-nj (some read via search snippets only; 403 on direct fetch)
5. Noritz contractor finder (Dawson, 7 employees): https://contractorfinder.noritz.com/contractors/dawson-mechanical-contracting-31349-berkeley-heights-nj

### Job-board signal sources (scraped)
1. None found dated. Indeed/ZipRecruiter were not reachable with these tools; the careers pages above are first-party and undated.

### Email pattern verification (scraped)
1. No patterns inferred. Every email shipped is published on the shop's own site or BBB profile.

### LinkedIn (scraped, profile-level)
1. None shipped. The jim-hodges slug in Gladiator's site footer was not verified.

### Aggregators (scraped)
1. BestProsInTown (Alexander phone, reviews): https://www.bestprosintown.com/nj/north-brunswick/hvac/ · Birdeye (Bobby Van): https://reviews.birdeye.com/bobby-van-plumbing-heating-cooling-165382038334892 · Experience.com, Thumbtack, HomeAdvisor (review counts and headcounts, as cited in the CSV notes).

### Notes on data hygiene
- Wave 1 (WebSearch-only) yielded 9 provisional clears from ~65 sourced. WebSearch returns aggregator summaries and doesn't show BBB management fields, Google Maps, LSA badges or Indeed. Use the BBB-first method from the start next time.
- Bradford White, Manta, Bluebook and HomeGuide returned 403 on direct fetch. BBB search results render client-side; profiles and `/details` fetch fine.
- Several "Somerset/Essex" shops on service-area pages are physically in Hunterdon, Morris or Middlesex. Filter on the BBB or DCA address, not on service-area copy.
- Run in-thread. The bmw spec was followed by JARVIS, with 5 general-purpose (Sonnet) workers in 2 waves. Spend ~$6.5.
