---
agent: bmw
query: "Build a target list of 25 small/mid-market companies in the Owner-run HVAC / plumbing contractors vertical where the highest-fit AI gap from the Mercedes brief is most likely to land. Find decision-makers (ops VP / COO / equivalent). Surface buying signals."
date: 2026-11-04
industry: Owner-run HVAC / plumbing contractors
sub_segment: NAICS 238220, owner-run, NJ 8 ex-Hudson counties (Bergen, Essex, Middlesex, Monmouth, Morris, Passaic, Somerset, Union); net-new against bmw 2026-10-20
geo: New Jersey (Tri-State primary)
size_band: 3-7 techs target (Census proxy 5-19 employees); revenue <$5M (inference)
pitch: "Missed-Call Number / LSA Charge Check": open on the Google LSA charge for unanswered calls (fallback: the 'under a sink' opener while LSA status is unknown), get a callback time when a non-owner answers, close on a free call where the owner leaves with their own missed-call count. Paid version is the $2,499 Diagnostic.
leads_delivered: 9
top_signal: "No dated buying signal on any shipped row. Best reach: H B Service Plumbing & Heating (Randolph), Michael Boud, Owner, (973) 934-2134. The published line sits in a Verizon Wireless block (possible owner cell), shop started 2020."
csv: 2026-11-04-nj-hvac-owner-reach.csv
mercedes_brief: JARVIS/wiki/raw/agents/mercedes/2026-10-27-nj-hvac-owner-reach.md
mercedes_brief_skipped: JARVIS/wiki/raw/agents/mercedes/2026-11-03-commercial-lenders-tristate.md (mode consultant, different vertical; not used)
prompt_template: bmw-weekly.md
---

# Owner-run HVAC / plumbing (NJ) lead list: owner-reach follow-on

**9 of 25 shipped, and the gap is a fetch block, not the market.** The BBB category sweep pulled 152 NJ profiles across 24 towns without trouble. The owner field lives on each profile's `/details` page, and BBB returned 403 on that page after about 10 fetches. The block held across `www.`, `prod.` and `wwwww.` and at 6-7 s pacing. The box was under its RAM floor (≈1.2 GB free vs 1.5 GB), so no subagents (no WebFetch) and no headless browser were available to route around it. 13 detail pages and 8 owner searches cleared 9 leads. **About 109 unworked candidates are still on disk**, deduped and franchise-filtered, waiting on the owner lookup. Padding to 25 would have meant shipping shop names with no human. I didn't.

**What's useful for the 11-07 falsifier:** 4 of 9 published lines sit in wireless blocks (H B Service, Cool Heatings, V & A Air, Air & Heat Specialists), against 4 of 23 on the 10-20 list. All four are single-owner shops founded 2010-2020. The five wireline rows were founded 1926-1992. Mercedes' rule still applies: wireless is a lead, not proof of an owner cell. These four are still the best owner-pickup dials added to the pool since 10-20.

## Scope
- **Industry / sub-segment:** owner-run HVAC / plumbing (NAICS 238220), owner on BBB as Owner/President/CEO.
- **Geo:** NJ, 8 ex-Hudson counties. Shipped rows: Morris 2, Monmouth 3, Bergen 2, Middlesex 1, Essex 1.
- **Size band:** 3-7 techs target. Two rows (Bill Leary, Residential Air Systems) probably sit above it and are flagged.
- **Pitch:** the Mercedes 10-27 wedge, unchanged. Qualify LSA before the dial, and when a non-owner answers, get a callback time instead of a transfer. **LSA is `unknown` on all 9**: the search-page sweep needs a browser, and the RAM floor blocked it.
- **Requested vs delivered:** 25 requested, 9 delivered.
- **Run date:** 2026-11-04 (Tue 06:00 ET scheduled).
- **Brief selection:** newest brief with a `## Auctus-fit callout` = mercedes 2026-10-27 (owner-reach + LSA). The newer mercedes 2026-11-03 brief is `mode: consultant` on Tri-State commercial lenders, a different vertical, so it wasn't read for signals.

## Verification funnel
- **Candidates sourced:** 152 unique NJ profiles, from BBB category search (Plumber + Heating and Air Conditioning) × 24 towns in the 8 counties.
- **Pre-cut 24:** 17 duplicates against prior bmw CSVs and `areas/auctus/lambo/deals.json` (Lanzo, Allure, Curcio, Dawson, Bobby Van, Flood Watch, TM Adams and others from 10-20). 7 franchise/PE names.
- **Worked:** 128 candidates. 13 BBB detail pages fetched, plus 8 owner/signal web searches on unworked names.
- **Cleared the gate:** 9. **Shipped:** 9.
- **Cut, and why:**
  - **Gladiator Services, H. Hofmeister:** duplicates of 10-20. My name-normalizer missed the "fka" and rebrand variants, and the manual check caught them.
  - **Bruce S. Lessing:** a 10-20 late cut, not re-shipped.
  - **Asteroid Operating Co. (dba AEMS Service Co., Englishtown):** out of shape. It's an acquisition vehicle buying founder-owned mechanical contractors (contractormag; NJBIZ), not an owner-run shop.
  - **Valairco (Manville):** over size (inference: 855 toll-free line, founder plus a separate owner, est. 1972).
- **Next-pass queue (signal or partial DM already established; the cheapest work for next run):**
  - **R.A. Nichols Plumbing, Heating, Cooling & Drain (Helmetta, Middlesex).** Customer Service Representative posting on Teal (exact date unread). About 10-15 employees. No DM yet.
  - **ANTON HVAC & Mechanical (Old Bridge/Milltown, Middlesex).** Family-owned. Posting for an experienced office-admin/CSR with dispatch software, about $65.5k (Tallo). No DM yet.
  - **Windheim Plumbing & Heating Co. (Nutley, Essex).** Family firm since 1911, about 8 employees. Fred T. Windheim III is the contact on its registered-apprenticeship listing, with wph1911@yahoo.com. His title is unconfirmed, so the gate rule 1 seniority check isn't met yet.
  - **Mastropiero Plumbing & Heating Corp. (Englishtown, Monmouth).** (732) 566-4091. Michael R. Mastropiero Sr. is the apprenticeship contact, title unconfirmed. An assistant-manager posting confirms an office layer.
  - **Stashluk Plumbing, Heating, AC & Generators (Summit, Union).** Est. 1948. Headcount listed as 12 in one source and 50 in another. No current owner found.
  - **R.A. Dill Plumbing & Heating (Summit, Union).** (973) 635-8455. A reviewer names "Mr. Dill", but no confirmed owner.
- **Unworked:** about 103 more candidates are blocked on the BBB `/details` 403. The pool is in `%TEMP%/bmwrun/search.json` (gitignored scratch, may not survive a reboot).

## Top leads (ranked by fit × signal × reachability)
1. **H B Service Plumbing and Heating, LLC** (Randolph, NJ). Michael Boud, Owner, sole BBB contact, shop started 2020. Line in a Verizon Wireless block. Fit 4 / signal 1 / reach 4.
2. **Cool Heatings HVAC LLC** (Howell, NJ). Christopher Cseh, Owner, sole contact, est. 2014. Line in a Verizon Wireless block. Fit 4 / signal 1 / reach 4.
3. **V & A Air, LLC** (Morganville, NJ). Andriy Romanishyn, Owner, sole contact, est. 2010. Line in an AT&T Wireless block. Fit 4 / signal 1 / reach 4.
4. **C & D Cooling & Heating Co, Inc.** (Gillette, NJ). Steve Smits, President. About 7 employees, est. 1969, Carrier dealer, sells a maintenance program. Fit 4 / signal 1 / reach 3.
5. **Morin Plumbing & Heating, Inc.** (Edgewater/Cliffside Park, NJ). Steven Morin, President/Owner. Est. 1992, BBB A+ accredited. Fit 4 / signal 1 / reach 3.
6. **Bill Leary Air Conditioning & Heating** (Metuchen, NJ). Bill Leary, Owner. Dispatcher and CSR postings show a staffed desk, and the shop is probably above band. Fit 3 / signal 2 / reach 2.
7. **Air & Heat Specialists of NJ** (Tinton Falls, NJ). Evan Ferrier, CEO. Line in a Verizon Wireless block. **Liveness unverified** (newest reviews 2017). Fit 3 / signal 1 / reach 3.
8. **Residential Air Systems Inc.** (Cedar Grove, NJ). Edward Mann, President. Est. 1987, Trane dealer, heat-pump focus, may be above band. Fit 3 / signal 1 / reach 3.
9. **Wickersheim & Sons, Inc.** (Hackensack, NJ). Robert Wickersheim, President, plus a VP and a named office manager. About 15 employees, est. 1926. Fit 4 / signal 1 / reach 2.

## Signals worth a same-day touch
- **No shipped row carries a dated buying signal.** 8 of 9 are `name-only`. Signal score 1 on those rows means timing is unknown, not that the shop is a bad fit.
- **Bill Leary AC & Heating:** job boards list HVAC dispatcher and inside-sales/customer-service openings (ZipRecruiter; talents.vaia.com/companies/bill-leary-a-c-heating/hvac-customer-service-sales-55182853/). Posting dates aren't confirmed, and one installer post is dated 2022-06-14. Reach Bill Leary at (732) 494-9200, expect the desk to answer, and use the callback-time ask.
- **Wireless-block dial set for the 11-07 falsifier:** Boud (973) 934-2134, Cseh (732) 718-5635, Romanishyn (908) 330-7097, Ferrier (908) 477-4131. Before 8 or after 5 ET. Log owner / gatekeeper+time / voicemail.

## Patterns I noticed
- **On BBB, the search page is cheap and the owner field is rate-limited.** Category search (48 requests at 1.2 s) never blocked. `/details` blocked after about 10 pulls on every hostname variant, and 403s continued after 9 minutes of backoff. The 10-20 run cleared 23 because five WebFetch workers spread the load, and today's RAM floor took that option away. For next run, budget the owner lookup as the scarce step: about 10 detail pulls per session, or a logged-in browser pass once RAM is above the floor. Don't widen the town sweep, because the pool is already 4× the requested count.
- **Founding year predicts a cell-number main line (inference, n=9).** All 4 wireless rows were founded 2010-2020 as single-owner LLCs. All 5 wireline rows were founded 1926-1992. If this holds on the 10-20 list, "BBB business started ≥2010" becomes a free pre-filter for the owner-pickup test, using a field BBB already returns.
- **A dispatcher or CSR posting splits the ICP.** It's the visible form of the missed-call pain. It shows up at shops above band (Bill Leary, R.A. Nichols, and A.J. Perri, which is ARS), where an office layer blocks owner pickup. So it's an anti-signal for the owner-reach test and a real signal for the paid version (a staffed desk that still misses calls). Rolls should decide whether the second group gets its own list.
- **WebSearch doesn't find owners in this segment:** 0 of 8 owner searches named a confirmed owner. Registered-apprenticeship listings (skillplum, mirroring US DOL RAPIDS) did surface a family contact and sometimes an email (Windheim, Mastropiero). That's a source class to try before BBB next time.

## Where I'm uncertain
- **All 9 DMs are single-source (BBB Business Management).** BBB owner fields can be years stale. Confirm the name on the first dial.
- **Air & Heat Specialists may be dormant:** no website found and the newest reviews are from 2017. Confirm it's operating before spending a dial slot.
- **Morin's address conflicts** (BBB says Edgewater 07020, directories say Cliffside Park). Both are in Bergen, and the phone is the same.
- **Wireless ≠ owner cell.** Carrier block data shows the original assignment only, and porting can move a number.
- **Reachability beyond phone is zero:** 0 of 9 emails and 0 of 9 LinkedIn profiles. Per lessons les-00010 and les-00003, dyno's #1 overrule cause is `unreachable`, so expect these to clear only the phone channel until bosch enriches them.
- **LSA status is unknown on all 9.** Per the Mercedes falsifier, if fewer than 4 of 23 advertise, the LSA opener becomes the fallback. Until the sweep runs, lead with the "under a sink" line.

## Sources

Accessed 2026-11-04. Tiers: **primary** (state regulator directory, official org leadership page, SEC filing), **trade** (industry press, conference release), **scraped** (third-party aggregator).

### Primary directories and registries
1. BBB Serving New Jersey, category search "Plumber" and "Heating and Air Conditioning" × 24 NJ towns: https://www.bbb.org/search?find_country=USA&find_type=Category&find_text=Plumber&find_loc=Morristown%2C%20NJ (and equivalents). Tier: scraped (BBB is not a regulator, but it carries owner-entered management fields).
2. BBB profile details (Business Management, Business Started):
   - H B Service: https://www.bbb.org/us/nj/randolph/profile/plumber/h-b-service-plumbing-and-heating-llc-0221-90225343/details
   - Cool Heatings: https://www.bbb.org/us/nj/howell/profile/heating-and-air-conditioning/cool-heatings-hvac-llc-0221-90240034/details
   - V & A Air: https://www.bbb.org/us/nj/morganville/profile/heating-and-air-conditioning/v-a-air-llc-0221-90203982/details
   - C & D: BBB profile id 0221 (fetched via the details pass)
   - Morin: https://www.bbb.org/us/nj/cliffside-pk/profile/plumber/morin-plumbing-heating-inc-0221-90013595/details
   - Bill Leary: https://www.bbb.org/us/nj/metuchen/profile/heating-and-air-conditioning/bill-leary-air-conditioning-heating-0221-9000559/details
   - Air & Heat Specialists: https://www.bbb.org/us/nj/tinton-falls/profile/heating-and-air-conditioning/air-heat-specialists-of-nj-0221-90227530/details
   - Residential Air Systems: BBB profile (details pass)
   - Wickersheim: https://www.bbb.org/us/nj/hackensack/profile/plumber/wickersheim-sons-inc-0221-24003243/details
3. Local Calling Guide NANP prefix/thousands-block XML, one lookup per shipped phone: https://localcallingguide.com/xmlprefix.php?npa=973&nxx=934 (etc.). Tier: primary-adjacent (mirrors industry block assignment).
4. Registered apprenticeship listings (queue rows): https://skillplum.com/apprenticeship/windheim-plumbing-heating-co-inc-nutley-nj · https://skillplum.com/apprenticeship/mastropiero-plumbing-heating-corporation-aberdeen-nj. Tier: scraped (mirrors US DOL RAPIDS).

### Practice / org leadership pages (primary)
1. None fetched this run (WebFetch unavailable in-thread). Wickersheim site per directory: wickersheimplumbing.com (unread).

### Trade press / industry confirmations
1. Contractor Magazine, "Asteroid Mechanical Services joins ABM's Linc Service Network": https://www.contractormag.com/management/article/20883037/asteroid-mechanical-services-joins-abms-linc-service-network (cut rationale).
2. NJBIZ, "Monmouth County HVAC company buys Burlington contractor": https://njbiz.com/monmouth-county-hvac-company-buys-burlington-contractor/ (cut rationale).

### Job-board signal sources (scraped)
1. Bill Leary, HVAC customer service & sales: https://talents.vaia.com/companies/bill-leary-a-c-heating/hvac-customer-service-sales-55182853/ · installer (2022-06-14): https://www.thejobnetwork.com/job/a6540568-b515-4cfa-9c5f-dd7754fc92cf/hvac-installer
2. R.A. Nichols CSR (queue): https://tealhq.com/job/customer-service-representative_0a1858a8-80cf-4588-beca-4b416ede207c
3. ANTON office admin (queue): https://tallo.com/talent/job/customer-support/customer-service-manager/nj/east-brunswick/experienced-customer-service-0c8c60d9 · https://anton-hvac-mechanical-llc.careerplug.com
4. Mastropiero assistant manager (queue): https://tallo.com/talent/job/business/general-manager/nj/englishtown/assistant-manager-5c7e9fcf

### Company corroboration (scraped)
1. C & D: https://naicslist.com/company-profile/c-d-cooling-heating-co-gillette-nj-07933 · https://www.carrier.com/residential/en/us/dealers/nj/gillette · https://www.customerlobby.com/reviews/45735/c-d-cooling-and-heating-co/review/51135501
2. Wickersheim: https://naicslist.com/company-profile/wickersheim-sons-inc-hackensack-nj-07601
3. Bill Leary: https://birdeye.com/bill-leary-air-conditioning-heating-157132336830034?page=2
4. Air & Heat Specialists: https://www.homeadvisor.com/rated.AirHeatSpecialistsofNJ.94984761.html
5. Residential Air Systems: https://www.trane.com/residential/en/dealers/residential-air-systems-inc-fairfield-nj
6. Morin: https://d7leadfinder.com/app/prospector/1382493/dc1156dc179f8890c6b6db4435ec9b68/
7. Windheim (queue): https://naicslist.com/company-profile/windheim-plumbing-heating-co-nutley-nj-07110

### Email pattern verification (scraped)
1. None. 0 of 9 shipped rows have an email. bosch owns the email channel downstream.

### LinkedIn (scraped, profile-level)
1. None searched this run.

### Notes on data hygiene
- BBB `/details` returned HTTP 403 after about 10 fetches. The block held across www/prod/wwwww hosts at 1.0-7 s pacing, with 20-45 s backoffs, through a 9-minute retry window. Category search pages were unaffected.
- Dedupe ran on normalized company names against every prior bmw CSV and `areas/auctus/lambo/deals.json` (1,339 keys). Two name variants slipped past the normalizer (Gladiator "fka", Hofmeister rebrand) and were caught by hand. Keep the manual pass.
- No DCA license verification this run: the 9 shipped rows carry no license number from the details pages. Run the DCA POST on the next pass (36BI = Master Plumber, 19HC = Master HVACR).

Brief landed at JARVIS/wiki/raw/agents/bmw/2026-11-04-nj-hvac-owner-reach.md (+ sibling .csv). 9 verified leads; they auto-enter the Auctus pipeline at `sourced` on the next board/dashboard load.
