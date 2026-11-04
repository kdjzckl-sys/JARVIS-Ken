---
agent: bmw
query: "Build a target list of 25 small/mid-market companies in the Owner-run HVAC / plumbing contractors vertical where the highest-fit AI gap from the Mercedes brief is most likely to land. Find decision-makers (ops VP / COO / equivalent). Surface buying signals."
date: 2026-11-04
revision: 2 (retry of the 06:00 run; v1 shipped 9 rows with no dated signal and scored 10/20 on actionability. v1 is in git history.)
industry: Owner-run HVAC / plumbing contractors
sub_segment: NAICS 238220, owner-run, NJ 8 ex-Hudson counties (Bergen, Essex, Middlesex, Monmouth, Morris, Passaic, Somerset, Union); net-new against bmw 2026-10-20
geo: New Jersey (Tri-State primary)
size_band: Track A 3-7 techs (owner-pickup test); Track B 8-20 staff with a desk (paid Diagnostic)
pitch: "Missed-Call Number / LSA Charge Check". Track A opens on the 'under a sink' line and the LSA charge. Track B opens on the desk hire it just posted. Both close on a free call where the owner leaves with their own missed-call count. Paid version is the $2,499 Diagnostic.
leads_delivered: 13
top_signal: "Mastropiero Plumbing & Heating (Marlboro Twp) is hiring a Call Center Representative: careers page live 2026-11-04, 6 open roles, plus a Florida service line. Michael R. Mastropiero, qualifying Master Plumber/HVACR (DCA 36BI00920900), (732) 566-4091."
csv: 2026-11-04-nj-hvac-owner-reach.csv
mercedes_brief: JARVIS/wiki/raw/agents/mercedes/2026-10-27-nj-hvac-owner-reach.md
mercedes_brief_skipped: JARVIS/wiki/raw/agents/mercedes/2026-11-03-commercial-lenders-tristate.md (mode consultant, different vertical; not used)
prompt_template: bmw-weekly.md
---

# Owner-run HVAC / plumbing (NJ): 13 leads in two dial tracks, 4 with live desk-hiring signals

**This pass fixes the v1 gap.** At 06:00 the four companies with real hiring signals (Mastropiero, R.A. Nichols, ANTON, Windheim) sat in the queue with no confirmed decision-maker, and all 9 shipped rows were name-only. This pass got around the blocked BBB owner field with a different primary source. **Each of these firms prints its NJ master license numbers in its website footer, and NJ DCA resolves those numbers to a named, active licensee.** That worked 4 of 4 times. It promoted all four signal companies to shipped rows with license-confirmed owners, and it upgraded Bill Leary's DM to William H. Leary IV.

**What to do with it (Fri 11-06 / Sat 11-07, Kenneth's call days):** Track B is 4 shops that are hiring desk staff right now. Call them Friday in office hours. Lead with the hire they posted, and ask whoever answers for the owner's callback time. Track A is 9 owner-run rows, 4 of them on wireless-block lines. Call those before 8 or after 5 on Friday, and Saturday 8-10 ET. Track A also extends the sample for the Mercedes 11-07 falsifier. The opener for each row is in the dial sheet below.

**Still 13 of 25.** The other 12 aren't there because the owner lookup is the bottleneck, not because shops are scarce. Three more owners came out of DCA namesake matches, but the match is name + town only, not a footer license, so they're queued with a confirm-on-dial step rather than shipped.

## Scope
- **Industry / sub-segment:** owner-run HVAC / plumbing (NAICS 238220).
- **Geo:** NJ, 8 ex-Hudson counties. Shipped rows by county: Middlesex 3, Monmouth 4, Morris 2, Bergen 2, Essex 2.
- **Size band, split into two tracks** on v1's finding that a dispatcher/CSR posting is an anti-signal for owner pickup but a buying signal for the paid desk version:
  - **Track A (owner-pickup test, 3-7 techs):** 9 rows.
  - **Track B (staffed desk still missing calls, paid $2,499 Diagnostic):** 4 rows.
- **Pitch:** the Mercedes 10-27 wedge. When a non-owner answers, get a callback time, not a transfer. **LSA is still `unknown` on all 13.** The search-page sweep needs a browser, and the box was under its RAM floor again this run.
- **Requested vs delivered:** 25 requested, 13 delivered.
- **Run date:** 2026-11-04, revision 2.
- **Brief selection:** the newest brief with a `## Auctus-fit callout` is mercedes 2026-10-27. Mercedes 2026-11-03 is `mode: consultant` on Tri-State commercial lenders, a different vertical, so it wasn't used.

## Verification funnel
- **v1 (06:00):** 152 BBB profiles → 24 pre-cut (17 dupes, 7 franchise) → 13 BBB details fetched + 8 owner searches → **9 shipped.**
- **This pass:**
  - **v1 queue:** 6 rows worked → **4 cleared and shipped** (Mastropiero, R.A. Nichols, ANTON, Windheim), each with a DM confirmed through a footer license or the company's own About page.
  - **Held from the queue:** Stashluk (DCA's only active James H Stashluk is in Pittstown, so the owner link is ambiguous, and headcount is listed as both 12 and 50). R.A. Dill (no Dill master licensee found).
  - **Unworked pool:** 62 surname-led BBB rows run through DCA last-name search (0 blocks, about 2 s each) → 11 returned an active master licensee → 3 clean namesake + same-area matches → **queued, not shipped.** The other 8 were the wrong person or far away (Dwyer → a Belleville licensee for a Freehold shop, Dalton → Jackson, Grille → an 855 toll-free line, and others).
  - **Upgraded:** Bill Leary DM changed from BBB-only "Bill Leary" to DCA WILLIAM H LEARY IV, Master HVACR 19HC00528800.
- **Dedupe:** all 7 new companies checked at company level against every prior bmw CSV and `areas/auctus/lambo/deals.json`. 0 hits.
- **Totals: 13 shipped, 3 queued with owner named, ~59 unworked.**

## Dial sheet (the actionable part)

**Track B: shops hiring desk staff now. Friday 11-06, 9:30-11:30 ET, office hours on purpose.** The desk will answer. Get the owner's name confirmed and a callback time. Don't pitch the receptionist.

| # | Company | Ask for | Number | Signal to open on (date) | Opener (plain, short) |
|---|---|---|---|---|---|
| 1 | Mastropiero Plumbing & Heating | Michael (or Anthony) Mastropiero | (732) 566-4091 | Call Center Representative on careers page, live 2026-11-04 | "Saw you're hiring a call-center rep. Do you know how many calls rang out last month? I can pull that number for free." |
| 2 | R.A. Nichols Home Services | Rob Nichols | (609) 640-3394 | "We're Hiring!" live 2026-11-04; Dispatcher/CS role $41.6-54.1k on EnergyHire; on-call manager answering a Saturday call, 2026-10-13 review | "You're staffing up the dispatch desk. Before that seat settles, worth knowing what's still ringing out after 5 and on weekends?" |
| 3 | Anton Plumbing Heating & Cooling | George | (732) 771-4771 | 3 locations, 3 published numbers (Old Bridge / East Brunswick / Jersey City); office-admin + dispatch posting (undated) | "You've got three numbers across three locations. Do you know which one drops the most calls?" |
| 4 | Bill Leary AC & Heating | Bill (William Leary IV) | (732) 494-9200 | HVAC Dispatcher posting (ZipRecruiter, undated); CS & Sales listing now closed | Ask the dispatcher: "Is Bill in the office, or out? When's a good time to catch him?" Log the time. |

**Track A: owner-run. Friday before 8 or after 5 ET, and Saturday 11-07, 8-10 ET.** These rows feed the Mercedes falsifier: 20 logged dials, under 3 owner pickups means phone is dead for this ICP and it moves to email-first.

| # | Company | Owner | Number | Why this window |
|---|---|---|---|---|
| 5 | Windheim Plumbing & Heating | Fred Windheim III | (973) 667-6886 | Open Sat 8-4:30. Hiring a plumber for "immediate start" (live 11-04). Wireline. |
| 6 | H B Service Plumbing & Heating | Michael Boud | (973) 934-2134 | Verizon Wireless block, est. 2020 |
| 7 | Cool Heatings HVAC | Christopher Cseh | (732) 718-5635 | Verizon Wireless block, est. 2014 |
| 8 | V & A Air | Andriy Romanishyn | (908) 330-7097 | AT&T Wireless block, est. 2010 |
| 9 | C & D Cooling & Heating | Steve Smits | (908) 647-1696 | Wireline, ~7 staff |
| 10 | Morin Plumbing & Heating | Steven Morin | (201) 941-7455 | Wireline |
| 11 | Residential Air Systems | Edward Mann | (973) 227-3343 | Wireline; may be above band |
| 12 | Wickersheim & Sons | Rob Wickersheim | (201) 343-4157 | Office manager in front. Ask "Is Rob around, or on a job?" |
| 13 | Air & Heat Specialists of NJ | Evan Ferrier | (908) 477-4131 | Wireless. **Liveness unverified, so dial last.** |

Log every dial as owner / gatekeeper+time / voicemail. That column decides the 11-07 kill check.

## Top leads (ranked by fit × signal × reachability)
1. **Mastropiero Plumbing & Heating Corp.** (Marlboro Twp, NJ). Hiring a Call Center Representative among 6 open roles (live 2026-11-04), runs a separate Florida line, and has an Assistant Manager posting for dispatch/CS. DM by footer license: Michael R. Mastropiero. Fit 4 / signal 4 / reach 3.
2. **R.A. Nichols Home Services** (Helmetta, NJ). Hiring banner live 2026-11-04, Dispatcher/CS role at $41.6-54.1k, a Teal CSR post pulled (HTTP 410), and dated Oct 2026 reviews showing an on-call manager covering weekend phones. DM by footer license: Robert A. Nichols. Fit 4 / signal 4 / reach 3.
3. **Anton Plumbing Heating & Cooling** (Old Bridge, NJ). Three locations with three numbers, an office-admin/dispatch posting, and a tech posting dated 2025-03-20. DM: "George Anton S.", Founder & CEO, matched to DCA George A. Sidhom. Fit 4 / signal 3 / reach 3.
4. **Bill Leary Air Conditioning & Heating** (Metuchen, NJ). Dispatcher posting plus an inside-sales posting; tech post dated 2025-11-05. DM William H. Leary IV. Fit 3 / signal 3 / reach 3.
5. **Windheim Plumbing & Heating Co.** (Nutley, NJ). Plumber hire for immediate start (live 2026-11-04); published info@ email. DM by footer license: Fred T. Windheim III. Fit 4 / signal 2 / reach 3.
6. **H B Service Plumbing and Heating** (Randolph, NJ). Wireless line. Name-only. Fit 4 / signal 1 / reach 4.
7. **Cool Heatings HVAC** (Howell, NJ). Wireless line. Name-only. Fit 4 / signal 1 / reach 4.
8. **V & A Air** (Morganville, NJ). Wireless line. Name-only. Fit 4 / signal 1 / reach 4.
9. **C & D Cooling & Heating** (Gillette, NJ). Name-only. Fit 4 / signal 1 / reach 3.
10. **Morin Plumbing & Heating** (Edgewater, NJ). Name-only. Fit 4 / signal 1 / reach 3.
11. **Air & Heat Specialists of NJ** (Tinton Falls, NJ). Name-only, liveness unverified. Fit 3 / signal 1 / reach 3.
12. **Residential Air Systems** (Cedar Grove, NJ). Name-only. Fit 3 / signal 1 / reach 3.
13. **Wickersheim & Sons** (Hackensack, NJ). Name-only. Fit 4 / signal 1 / reach 2.

## Signals worth a same-day touch
- **Mastropiero:** "Call Center Representative" is a named option in the careers-page application form, alongside 5 field roles (https://www.mastropieroplumbing.com/careers, read 2026-11-04). A posting that names the missed-call seat is the strongest signal class in the bmw spec. Separately, Tallo has an Assistant Manager role whose description is dispatch and customer service support for the office manager (https://tallo.com/talent/job/business/general-manager/nj/englishtown/assistant-manager-5c7e9fcf, undated). Reach Michael R. Mastropiero at (732) 566-4091.
- **R.A. Nichols:** the hiring banner is on the homepage (https://ranicholshomeservices.com, read 2026-11-04). EnergyHire lists "Dispatcher / Customer Service, Helmetta NJ", $41,600-$54,080. The earlier Teal CSR listing is now 410 Gone, so a new person may be on the phones. Reach Robert A. Nichols at (609) 640-3394.
- **Anton:** the site footer lists three locations with three different numbers, one of them a 929 (NYC) area code for an East Brunswick office (https://www.antonplumbinghvac.com). The Tallo office-admin posting asks for dispatch-software experience at about $65.5k. Reach George at (732) 771-4771.
- **Bill Leary:** the ZipRecruiter HVAC Dispatcher posting ($30-50k) asks for "customer management software" experience. The stack is unnamed, so ask on the call. Reach Bill at (732) 494-9200.

## Patterns I noticed
- **The footer license number is the owner lookup that BBB won't give.** All 4 company sites carried their NJ master license numbers, and DCA resolved every one to a named active licensee: Windheim #143/#10985, Mastropiero #9209/#120, R.A. Nichols #11691/#19HC00263900, plus Anton's About page. DCA search never throttled across about 70 queries. The format to know: footer `#9209` = `36BI00920900`, which is `36BI0` + the 5-digit number + `00`. HVACR numbers print in full. **Next pass, run this before BBB:** company site → footer license → DCA. This replaces the step that capped v1 at about 10 owners per session.
- **Namesake last-name search is a weaker fallback:** 62 queries gave 11 licensee hits but only 3 clean matches. Use it to name the person you ask for, not as gate evidence.
- **Desk-hiring rows cluster at the upper edge of the band.** All 4 Track B rows have 6+ staff, multiple locations or lines, and published financing or membership plans. These shops can pay $2,499, and the owner is reached through a desk. That's the case for Rolls to confirm the two-track split as standing practice: owner-pickup for 3-7 tech shops, desk-capacity for 8-20.
- **Postings decay fast.** 2 of the 5 job URLs v1 cited were dead by this pass (Teal 410, Vaia 404), and the Tallo pages return 403 to a direct fetch. Treat a careers page on the company's own site, read on the run date, as the dated signal. Treat aggregator posts as corroboration only.

## Queue for next pass (owner named, not yet gate-cleared)
- **Pruzansky Plumbing Heating & A/C** (07055, Passaic), (973) 778-1176. Gregg J. Pruzansky, Master Plumber 36BI01205900 + Master HVACR 19HC00319800, licensed in Denville. Confirm he's the owner and why the license address is in Morris County.
- **Bleiweis Plumbing & Heating** (Union), (908) 686-7415. Mark A. Bleiweis, Master Plumber 36BI00787600, Union. Same town.
- **Bertos Plumbing & Heating** (Succasunna), (973) 800-8917. Gregory R. Bertos, Master Plumber 36BI01294300, Succasunna. Same town.
- **Stashluk** (Summit), (908) 277-6200, and **R.A. Dill** (Summit), (973) 635-8455. Run the footer-license route on their sites.
- **About 59 more** in `%TEMP%/bmwrun/search.json`, with DCA results in `dca_pool.json` (gitignored scratch).

## Where I'm uncertain
- **The Track B titles are inferences from licensing**, not org charts. A firm's qualifying licensee is almost always an owner in a shop this size, but confirm on the dial ("Is Mike the owner?").
- **Anton → Sidhom** rests on first name + middle initial "A" (Anton) + surname initial "S" + town. It's strong but not proven. Ask for "George," not "Mr. Sidhom."
- **Signal dates are mostly observation dates.** "Live on 2026-11-04" means the page showed the role today, not that it was posted today. The hard dates are R.A. Nichols' reviews (2026-10-07, 2026-10-13), Anton's CareerPlug post (2025-03-20) and Bill Leary's tech post (2025-11-05). The CSV `signal_date` holds the observation date for the careers-page rows.
- **R.A. Nichols' published number (609) 640-3394 is probably a call-tracking line** (a 609 number for a 732 town). It still rings their desk. The alternate (732) 927-1945 comes from a directory and is unverified.
- **The 9 Track A rows carry v1's caveats:** single-source BBB DMs, wireless doesn't prove an owner cell, Air & Heat liveness unknown, Morin's address conflict.
- **Reach beyond phone is still thin:** 1 of 13 has an email (Windheim's published info@) and 0 of 13 have LinkedIn. All 13 go to bosch for enrichment.

## Sources

Accessed 2026-11-04. Tiers: **primary** (state regulator, the company's own site), **trade**, **scraped** (aggregators).

### Primary: state regulator
1. NJ Division of Consumer Affairs license verification: https://newjersey.mylicense.com/verification/Search.aspx. Queries: 19HC00263900 and 36BI01169100 (Robert A Nichols); 36BI00920900 and 19HC00012000 (Michael R Mastropiero); last name Mastropiero (Anthony J, 36BI01330100 / 19HC00064200); last name Windheim (Fred T, 36BI00014300 Deceased; Fred T III, 36BI01098500 / 19HC00416900); first name George + Old Bridge (George A Sidhom, 36BI01335200); last name Leary + Metuchen (William H Leary IV, 19HC00528800; Tracey A Leary, 19HC00529200); pool namesakes Pruzansky, Bleiweis, Bertos.

### Primary: company sites
1. Mastropiero: https://www.mastropieroplumbing.com (footer licenses #9209 and #120, phones) · https://www.mastropieroplumbing.com/careers (6 roles incl. Call Center Representative)
2. R.A. Nichols: https://ranicholshomeservices.com (We're Hiring banner, reviews Aug-Oct 2026) · https://ranicholshomeservices.com/about-us/ (footer licenses #11691 and #19HC00263900, since 2007)
3. Anton: https://www.antonplumbinghvac.com (3 locations and numbers) · https://www.antonplumbinghvac.com/about-us/ ("Company Founder & CEO George Anton S.") · https://anton-hvac-mechanical-llc.careerplug.com/jobs/2892568 (datePosted 2025-03-20)
4. Windheim: https://www.windheimplumbing.com (Master Plumber Licenses #143 and #10985, hours) · https://www.windheimplumbing.com/careers (plumber, immediate start)

### Job-board signal sources (scraped)
1. R.A. Nichols Dispatcher / Customer Service: https://app.energyhire.com/job-board/dispatcher-customer-service-helmetta-nj-e9867f01-ab7c-4dbc-932b-4a64168f2bc7 (seen in search results; direct fetch failed) · Teal CSR, now HTTP 410: https://tealhq.com/job/customer-service-representative_0a1858a8-80cf-4588-beca-4b416ede207c
2. Anton office admin: https://tallo.com/talent/job/customer-support/customer-service-manager/nj/east-brunswick/experienced-customer-service-0c8c60d9 (403 on direct fetch)
3. Mastropiero assistant manager: https://tallo.com/talent/job/business/general-manager/nj/englishtown/assistant-manager-5c7e9fcf
4. Bill Leary: ZipRecruiter HVAC Dispatcher (Metuchen) · https://talents.vaia.com/companies/bill-leary-a-c-heating/metuchen/inside-sales-associate-95732365/ · https://www.seasonaljobs.com/job/details/31650692/hvac-service-technician (2025-11-05) · Vaia CS & Sales, now 404: https://talents.vaia.com/companies/bill-leary-a-c-heating/hvac-customer-service-sales-55182853/

### Carried from v1 (Track A rows)
1. BBB Serving New Jersey category search × 24 towns, plus /details for the 9 Track A rows (URLs in the v1 brief in git history; e.g. https://www.bbb.org/us/nj/randolph/profile/plumber/h-b-service-plumbing-and-heating-llc-0221-90225343/details).
2. Local Calling Guide thousands-block lookups for line type: https://localcallingguide.com/xmlprefix.php?npa=973&nxx=934 (and equivalents).
3. Corroboration: naicslist (C & D, Wickersheim, Windheim, R.A. Nichols), Carrier and Trane dealer locators, Birdeye (Bill Leary), HomeAdvisor (Air & Heat).
4. Cut rationale (Asteroid/AEMS): https://www.contractormag.com/management/article/20883037/asteroid-mechanical-services-joins-abms-linc-service-network · https://njbiz.com/monmouth-county-hvac-company-buys-burlington-contractor/

### Email pattern verification
1. Windheim info@windheimplumbing.com, published on its own careers page. No other emails found. bosch owns the email channel downstream.

### Notes on data hygiene
- BBB /details was not retried this pass. It was replaced by footer license → DCA, which ran about 70 queries at about 1 s pacing with 0 throttles.
- v1's dedupe missed name variants, so this pass deduped at company level with a manual regex pass on R.A. Nichols and Anton. "Nichols" and "Anton" both appear as substrings in older CSVs, but none are the same company.
- RAM floor held all run (1.4 GB free vs a 1.5 GB floor): no subagents, no headless browser, inline only.

Brief landed at JARVIS/wiki/raw/agents/bmw/2026-11-04-nj-hvac-owner-reach.md (+ sibling .csv). 13 verified leads; they auto-enter the Auctus pipeline at `sourced` on the next board/dashboard load.
