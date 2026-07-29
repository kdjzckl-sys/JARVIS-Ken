---
agent: bmw
query: NJ/NY independent boutique residential brokerages (8-60 agents) for TownDesk - per-municipality resale-CCO ruleset engine + form generator, Mercedes 2026-07-28 Gap 1
date: 2026-07-28
industry: residential real estate brokerage
sub_segment: independent / boutique residential brokerages, ~8-60 agents, NJ ex-Hudson (Bergen, Essex, Morris, Union, Middlesex, Monmouth, Passaic, Somerset) + outer-ring NY (Westchester, Rockland, Nassau, Suffolk, Orange, Putnam)
geo: NJ + NY only (hard footprint gate)
size_band: 8-60 licensed agents; revenue not disclosed at this firm tier
pitch: "NJ Closing Desk" - TownDesk (Gap 1) + Review Clock (Gap 2) + Flood Filer (Gap 6) at $3-5k/mo; Fair Housing Ledger (Gap 5) as the parallel NY track at $2-4k/mo
leads_delivered: 31
top_signal: Carole McCann (Hudson Heritage Realty, Washingtonville NY) named HGAR REALTOR of the Year and installed as 2026 HGAR Regional Director - Orange, 2026-02-02 - owner-broker of a 13-agent independent, direct dial published by HGAR
csv: 2026-07-28-njny-boutique-brokerage-towndesk.csv
---

# NJ/NY independent boutique residential brokerage lead list: TownDesk (per-municipality resale-CCO ruleset engine)

## Scope

- **Industry / sub-segment:** residential real estate brokerage; independent and boutique firms only, no franchise-network offices, no teams inside a franchise.
- **Geo:** NJ ex-Hudson (Bergen, Essex, Morris, Union, Middlesex, Monmouth, Passaic, Somerset) + outer-ring NY (Westchester, Rockland, Nassau, Suffolk, Orange, Putnam). Hard NJ/NY footprint gate applied; every shipped row is `hq_state` NJ or NY.
- **Size band:** roughly 8-60 licensed agents. Sub-8 solo shops cut on budget; 60+ cut on corporate tech stack and buying-committee complexity.
- **Pitch:** Mercedes 2026-07-28 Gap 1 (**TownDesk**) - a per-municipality resale-requirement engine across the ~267 NJ target-county municipalities, bundled with Gap 2 (Review Clock, NJ attorney review) and Gap 6 (Flood Filer) as the "NJ Closing Desk" at **$3-5k/mo**. Gap 3 (Closability Sweep) is the 90-day expansion at the same account. **Gap 5 (Fair Housing Ledger)** at $2-4k/mo is the parallel NY track for the NY-HQ rows.
- **Buyer:** broker of record / owner-broker, or the ops lead (Director of Operations / transaction-coordination manager / office manager) where one exists.
- **Requested vs delivered:** 25 requested, **31 shipped**. Nothing was padded to get there - the list cleared 25 only after two late county sweeps (Union, Suffolk) landed and a third source class, the **NY DOS license registry**, was worked mechanically. See the correction in Patterns: my initial read that this cohort was too thin to fill 25 was **wrong**, and it was wrong because of my sourcing method.
- **Run date:** 2026-07-28.

## Verification funnel

**Candidates sourced: ~910 firms screened -> ~95 evaluated in depth -> cleared the gate: 31 -> shipped: 31.**

Screened by cluster: **Suffolk ~600** (NY DOS license registry, screened mechanically - 134 fell inside 8-60 licensees after stripping franchise brands), Westchester/Rockland/Orange/Putnam ~100, Bergen/Passaic ~80, Nassau ~45, Middlesex/Somerset/Monmouth ~40, Essex/Union/Morris ~45.

The Suffolk number dwarfs the others because it was screened by a **different and better method** - see Patterns. The other clusters were worked via association rosters and firm-site discovery, which surface an order of magnitude fewer candidates.

Cut and why:

| Cut reason | Count | Notable |
|---|---|---|
| **Franchise office or team inside a franchise** | ~95 named, plus the bulk of the ~466 Suffolk registry groups filtered out mechanically | The dominant cut by a wide margin. Coldwell Banker, Keller Williams, RE/MAX, Compass, Weichert, Corcoran, Sotheby's/Prominent Properties, Christie's, eXp, Real, Howard Hanna Rand, BHHS, BHG, ERA, NextHome, EXIT, HomeSmart, Charles Rutenberg, Signature Premier, Realty Connect. |
| **In-band but not reached this run (Suffolk registry surplus)** | ~124 | The Suffolk DOS screen found **134** firms inside 8-60 licensees after stripping franchise brands; 10 were worked to a verified lead. The remaining ~124 are a standing, pre-qualified queue - not cut, just unworked. This single fact is why the "thin cohort" read was wrong. |
| **Too large (60+ agents)** | ~12 | Terrie O'Connor Realtors (351 advisors, 8 offices), Diane Turton (~350), Daunno Realty (140+), Turpin (99-130), Curasi (94), Resources Real Estate (90+), Laffey (500+, and the only *independent* in the whole NY AG fair-housing enforcement set), Saunders (180), James A. Netter (~80 - closest miss on Long Island). |
| **Too small (sub-8 agents)** | ~45 | Echo Realty Hackensack (**2 agents** - see Uncertainty, this one hurts), Madison Adams Ridgewood (7), Houlihan & O'Malley Bronxville (7), SP Realty Group (5), Wright Bros (4), Fast Track (2), plus ~35 Rockland 1-5 person shops. |
| **Duplicate vs prior BMW runs** | 11 | Shire Realty, Ginnel Real Estate, Gilsenan & Company, Tarvin Realtors, Nicholas Real Estate Agency, Russo Real Estate, Special Properties, Vera & Nechama (V&N Realty), Group Twenty Six, Stanton Company Realtors, Daunno Realty. Checked against all 784 companies across every prior BMW CSV. |
| **Unverifiable / site blocked / aggregator-only** | ~19 | Kurgan-Bergen (Rutherford, legacy ColdFusion refuses all clients), Sokolich Real Estate (no roster page), NJ Elite Group (403 on every path), Camassa Agency (expired TLS cert), plus ~15 Bergen names that exist only on directory aggregators and are likely defunct. |
| **Out of footprint / wrong county** | ~12 | Hudson County shops (excluded by construction), DeFelice + Glen Kelly (Ocean), McGrath + Ally Realty (Dutchess), Genesis + Dynamax (Bronx/Manhattan), Rieber (Sullivan), Lifestyle International (FL HQ). |
| **Not operating (liveness fail)** | ~10 | Hollingsworth Real Estate Group (no domain resolves - see below), Liberty 100 Realty, Bergen County Realty (HTTP 500), Cedarcrest, Rockledge, Palisades, Vantage, First United, Preakness, Imagine Properties (domain parked). |
| **Wrong business line** | ~10 | Commercial-only, property-management-only, or title/mortgage (a different cohort already covered nine times over). |
| **No DM identified / DM unresolved** | 4 | Integrity Core Realty (Jericho NY, 20+ agents, genuinely in-shape, but names *no* individual anywhere - "three founders" unnamed); John J. Lease Realtors (John Lease's associate-broker license **expired 2022-02-24**, so he may no longer be broker of record, and the firm publishes no titles at all); NJ Elite Group; Kurgan-Bergen. |

The single most painful cut is **Gilsenan & Company (Ridgewood)** - it had the best-corroborated DM and a genuinely dated December-2025 double-board-seat signal, and it is a prior-run duplicate. Kenneth already has it.

## Top leads (ranked by fit x signal x reachability)

1. **Hudson Heritage Realty** (Washingtonville, NY - Orange) - Carole McCann was named **HGAR REALTOR of the Year and installed as 2026 Regional Director-Orange on 2026-01-29** (published 2026-02-02); she founded the firm in 1991, still holds the license, 13 agents, and HGAR publishes her direct dial. Four independent sources. - fit 5 / signal 5 / reach 5
2. **Joyce Realty Corp** (Pearl River, NY - Rockland) - **relocated HQ 2026-01-29** after 34 years, moving the brokerage *and* affiliated QuestStar Mortgage into one new building, with Kevin Joyce on record saying it is about "positioning our companies for the next phase of growth." ~32 licensees, two businesses to re-integrate. - fit 5 / signal 5 / reach 4
3. **HomeQuest Realty Group** (West Orange, NJ - Essex) - firm holds the **NCJAR 2026 Secretary/Treasurer seat**; Rachele Jeanlouis is Broker of Record *and* Owner with a published direct dial and a real published email. 18 agents, founded 2018, no corporate tech anything. - fit 5 / signal 4 / reach 4
4. **Mission Realty** (Wyckoff, NJ - Bergen) - best-corroborated firm in the NJ set: two named principals, both with published direct dials *and* personal LinkedIn profiles. Already pays for content marketing, so the "buy tooling" conversation is not cold. Bergen = 70 municipalities. - fit 5 / signal 2 / reach 5
5. **Q Home Sales** (Pomona, NY - Rockland) - 48 agents across five offices, one of which crosses into Westchester. **Licensed in both NY and NJ** - the only lead in the batch where TownDesk and Fair Housing Ledger sell to one buyer. - fit 5 / signal 2 / reach 4
6. **DeFino Realtors** (Wyckoff, NJ - Bergen) - third-generation broker of record, 16 agents, and a **1.9% listing commission** model, which means thin per-deal margin and an expensive blown closing date. - fit 5 / signal 2 / reach 5
7. **Briante Realty Group** (Carmel, NY - Putnam) - 25 agents, woman-owned independent, principal broker with a published cell and email, four-source corroboration. Zero signal, perfect contact data. - fit 5 / signal 1 / reach 5
8. **The Gallery Residential Brokerage** (Spring Lake, NJ - Monmouth) - cleanest contact set in NJ (direct cell + personal LinkedIn + real email). Went from four Monmouth offices to one and the entire 2018 exec bench, **including a Director of Operations, is gone.** - fit 5 / signal 2 / reach 5
9. **Fischer Real Estate Brokers** (Bridgewater, NJ - Somerset) - 28 agents selling across **seven NJ counties**, family-run since 1937. On footprint alone this is the purest TownDesk case in the batch. - fit 5 / signal 1 / reach 4
10. **The Connolly Agency** (Avon-by-the-Sea, NJ - Monmouth) - 21 agents, verified cell for Brenda Connolly, but her broker/owner title is single-source. - fit 4 / signal 1 / reach 4
11. **Exclusive Properties Realty** (Fair Lawn, NJ - Bergen) - 30 agents working Bergen + Passaic + Hudson since 1984. Genuine multi-county rule surface. - fit 5 / signal 1 / reach 3
12. **Robert A. McCaffrey Realty** (Cold Spring, NY - Putnam) - 11 agents, principal broker with a real email, NY DOS license active to 2027. - fit 4 / signal 1 / reach 4
13. **GoodBuy Homes NJ Realty** (Union, NJ - Union) - 9 people, founder with a published direct dial and email. - fit 4 / signal 1 / reach 4
14. **Ridgeco Properties** (Ridgefield, NJ - Bergen) - 12 agents, named broker of record, main line only. - fit 4 / signal 1 / reach 3
15. **Walter R. Breyer Real Estate** (Oradell, NJ - Bergen) - ~12 agents, est. 1971, already buying Matterport/3D/virtual tours with nobody internal running it. Live succession story. - fit 4 / signal 1 / reach 3
16. **River Realty Services** (New Windsor, NY - Orange) - named principal broker with a direct extension; headcount uncertain across three offices. - fit 3 / signal 1 / reach 3
17. **Abdy Realty Group** (Little Falls, NJ - Passaic) - ships at the absolute size floor with a mixed residential/commercial/PM book. Work it last. - fit 3 / signal 1 / reach 3

### Union County (late sweep - Union is one of the eight NJ target counties)

18. **Lois Schneider Realtor** (Summit, NJ) - ~25-28 agents, Karen Schneider is President and the founder's daughter, real published email, two sources. Genuinely independent - LeadingRE and Luxury Portfolio are referral networks, not brand franchises. - fit 5 / signal 1 / reach 3
19. **David Realty Group** (Westfield, NJ) - ~29-31 agents, David Barbosa, published direct line **and** email. I re-verified this one first-hand. - fit 5 / signal 2 / reach 4
20. **Michelle David Realty Group** (Kenilworth, NJ) - exactly 8 licensed, at the floor. Broker-Owner with a published number and email. - fit 3 / signal 1 / reach 3

### Suffolk County (late sweep - screened off the NY DOS license registry)

21. **Ed Ryan Real Estate Group** (West Islip, NY) - **the only dated Long Island signal in the batch**: Paige Ryan elected LIBOR 2027 Secretary/Treasurer, 2026-06-24. A ~20-30-agent firm with **no website at all** - the purest "no in-house tech" account in the list. - fit 5 / signal 4 / reach 3
22. **Aliano Real Estate** (Miller Place, NY) - 33 agents, the largest Suffolk roster, with both a published direct line and a real email. - fit 5 / signal 1 / reach 5
23. **Kerrigan Country Realty** (Westhampton Beach, NY) - 18-20 agents, three sources, mobile + email + personal LinkedIn, and the **only named ops seat in all 31 leads** (JoAnne Tufano, Executive Assistant). - fit 5 / signal 1 / reach 5
24. **Leesa Byrnes Realty** (Sayville, NY) - 27-37 agents, three sources. Has a DOS-registered **branch office in Hauppauge** - undated, so it does not clear the signal bar, but it is the single highest-value call-to-verify in the batch. - fit 5 / signal 2 / reach 4
25. **Cornerstone Properties of Long Island** (Oakdale, NY) - 31-37 agents, husband-and-wife principals both carrying DOS Corporate Broker licenses. - fit 5 / signal 1 / reach 3
26. **Ramsay Realtors** (Bay Shore, NY) - 21-48 agents. Name-collision caution: do not use the "Rick" nickname in outreach. - fit 5 / signal 1 / reach 3
27. **Northshore Properties Realty** (Setauket, NY) - 15-16 agents, verbatim Broker/Owner title, tight site-vs-DOS agreement. - fit 5 / signal 1 / reach 3
28. **Jolie Powell Realty** (Port Jefferson, NY) - 12 licensees per DOS, published cell and a firm-published LinkedIn. - fit 4 / signal 1 / reach 4
29. **Simon Harrison Real Estate** (Sag Harbor, NY) - 10 licensees, mobile plus a real email. - fit 4 / signal 1 / reach 4
30. **Hampton Estates Realty** (Westhampton Beach, NY) - 23 licensees per DOS; title is the license class, not firm copy. - fit 4 / signal 1 / reach 3
31. **Hamptons Realty Associates** (Southampton, NY) - 8-9, at the floor, but with a published mobile and email. - fit 3 / signal 1 / reach 4

## Signals worth a same-day touch

Only **four** of 31 rows carry a dated, sourced, firm-specific event. Everything else is honestly marked `name-only (no signal)`.

An important caveat on the 11 Suffolk rows: their search budget was exhausted before signal hunting, and the sweep **refused to invent signals rather than pad them**. So for Suffolk, "no signal" means *not looked for*, not *looked for and absent*. Those rows are shipped on structural fit. A dedicated signal pass over the Suffolk 11 is cheap and would likely promote several of them.

- **Hudson Heritage Realty** - Carole McCann named **HGAR REALTOR of the Year** and installed as **2026 Regional Director - Orange**, installation 2026-01-29, published 2026-02-02. [https://www.hgar.com/rey-hollingsworth-falu-installed-as-2026-hgar-president-mccann-named-realtor-of-the-year-montalenti-tabbed-as-affiliate-of-the-year] Reach **Carole McCann** at **845-656-1651** (direct, published by HGAR). Open on the award, pivot to Orange County's village-by-village CO regime.
- **Joyce Realty Corp** - **HQ relocation after 34 years**, brokerage plus affiliated QuestStar Mortgage into one new Pearl River headquarters, article dated 2026-01-29, with Joyce quoted on "the next phase of growth." [https://rcbizjournal.com/2026/01/29/community-foundation-of-orange-sullivan-orange-bank-people-on-the-move/] Reach **Kevin P. Joyce** at **914-393-0100** (direct cell). A firm mid-move with two businesses to re-integrate is buying process, not just software.
- **HomeQuest Realty Group** - firm holds the **NCJAR 2026 Secretary/Treasurer seat** on the published 2026 leadership roster. [https://members.ncjar.com/ncjar2026leadership] Reach **Rachele Jeanlouis** at **908-392-4644** (direct). Board seats are status currency in this business - naming it is a warm opener, not flattery.

- **Ed Ryan Real Estate Group** - **Paige Ryan elected LIBOR 2027 Secretary/Treasurer, announced 2026-06-24** - the only dated signal on Long Island. [https://www.lirealtor.com/news/member-news/view/2026/06/24/new-board-officer-election-results-announced] Reach her at **631-647-4100**. Two primary sources put the firm at 145 Higbie Lane, West Islip (NY DOS principal office #10991203878 and LIBOR's own directory), and the firm has **no website at all** - open on the election, then ask how they track town-by-town resale requirements without one.

Three more worth calling early on *structural* rather than dated grounds:

- **The Gallery Residential Brokerage** - they had a Director of Operations in 2018 and do not now, and they went from four offices to one. That is an account where a ruleset engine replaces headcount they already lost. Reach **John Meechan** at **732-904-0614**.
- **Fischer Real Estate Brokers** - seven NJ counties on 28 agents. Ask the Mercedes cold-open verbatim: *"Which towns in your footprint need a full CCO versus just the smoke cert, and who keeps that list current?"* Reach **Thomas M. Fischer** at **908-685-9444** (main line).
- **Leesa Byrnes Realty** - a DOS-registered branch office at 550 Route 111, Hauppauge, with **no open date in the dataset**. If that branch is recent this becomes a top-five lead in the whole list, because a Suffolk brokerage crossing into new towns is the exact moment the ruleset problem bites. One question answers it. Reach **Leesa Byrnes** at **631-589-2000**.

## Patterns I noticed

- **CORRECTION - I got this wrong mid-run, and the correction is the most useful thing in this brief.** My first read was that "consolidation has hollowed out the middle of this cohort," evidenced by 1-of-24 in-band independents on the HGAR 2026 board, 1-of-18 on NCJAR, and zero shippable leads off LIBOR. **That conclusion was an artifact of my sourcing method, not a property of the market.** The Suffolk sweep bypassed board rosters entirely and screened the **NY DOS license registry** mechanically: ~600 Suffolk brokerage/city groups, of which **134 fell inside the 8-60 band after stripping franchise brands - in one county.** The cohort is not thin. What is thin is the *slice of it that sits on association boards*.
- **The failure mode is specific and worth remembering: REALTOR-board leadership rosters skew hard toward one-person and micro-brokerages.** The LIBOR-director firms my sweeps checked came back at **3, 1, and 5 licensees** - board seats are disproportionately held by solo operators with the free time to serve, which is precisely the population my 8-agent floor excludes. So the rosters were simultaneously the source of my best *signals* and a systematically biased sample of *firms*. Both things are true, and I conflated them.
- **The right primary source for this cohort is the STATE LICENSE REGISTRY, not the association roster.** NY DOS gives exact licensee count per firm, the named broker of record with license class (Corporate Broker / Limited Liability Broker / Associate Broker), and principal-office-vs-branch structure - **with no login wall**, which is the other thing the association directories get wrong. It is also self-correcting on liveness, since it counts *active* licenses rather than whatever a website last published. Association rosters keep a real but narrower job: they are the best **dated-signal** source (a term year plus, at HGAR, a direct phone per member), not the best discovery source. Use the registry to build the universe, the rosters to time the call.
- **Corrected NEXT step.** My original "canonicalize the three board rosters and get credentialed NJMLS access" was pointed at the weaker source. The real unlock for the under-covered Bergen tranche is almost certainly the **NJ REC / DOBI license registry**, screened the same mechanical way DOS was - not a credentialed NJMLS pass. NJ's registry resisted this run only because it requires POST form submission with an exact office name; solving that one mechanical problem plausibly opens Bergen, Essex, Passaic, Union, Middlesex, Monmouth, Morris and Somerset the way DOS opened Suffolk in a single pass.
- **Not one of the ~95 firms evaluated in depth showed any sign of an in-house tech or AI function.** Every single site is vendor-built - Agent Image, Real Estate Webmasters, Delta Media, iHouse, WordPress, or legacy ColdFusion. Nothing was disqualified on the in-house-AI-team criterion. That is the Auctus thesis holding up cleanly, and it has a second implication: **the owner-broker is the only decision-maker.** There is no technical buyer to route around and no internal team to displace, which is why the DM title family collapsed to "broker of record / owner" on 15 of 17 rows.
- **The NY fair-housing enforcement lane is a dead end for this cohort - drop it as a sourcing vector.** Every named target from the post-*Long Island Divided* AG/DOS actions is either a national franchise (Keller Williams x2, Coldwell Banker) or far too large (Laffey, 500+ agents across 13 offices). The DOS discipline landed on **individual agent licenses** - 3 revoked, 7 suspended, 5 fined - not on independent boutique firms. Gap 5 is still the right *pitch* for NY-HQ rows; enforcement history is just not a way to *find* them.
- **The ops-lead title barely exists below ~30 agents.** Only three of 31 firms have anyone in an ops seat: Mission Realty (Amy Werner, Broker/Managing Partner), Q Home Sales (Kayla Wiederman, Broker/Office Manager), and Kerrigan Country Realty (JoAnne Tufano, Executive Assistant). Gallery Residential *had* a Director of Operations and cut the role. At this tier the broker of record **is** the transaction coordinator, which is precisely the pain TownDesk names - and it means the pitch must be framed as "replaces what's in your head," not "helps your ops team." The Mercedes cold-open - *"who on your team keeps that list current?"* - has a named answer other than the broker at exactly one of 31 accounts.

## Where I'm uncertain

- **Echo Realty (Hackensack) is the one I most want re-checked.** Elisa Cho is Broker of Record/Owner, a **2026 RISMedia Real Estate Newsmaker**, and sits on the boards of **both NJMLS and Greater Bergen Realtors** - on paper the second-best signal in the entire sweep, with a verified phone (201-300-7838), a verified personal LinkedIn (linkedin.com/in/elisacho/), and a firm that expanded from NJ into NY. I cut it because the roster count came back at **2 agents**, below the hard sub-8 floor. If Kenneth wants to relax the floor for a high-signal principal, this is the first row to add back - but I would not ship a $3-5k/mo retainer pitch at a 2-agent shop without him deciding that explicitly.
- **Three DM titles are single-source and should be confirmed on the call**, not before: Brenda Connolly (The Connolly Agency - "broker and owner" comes only from a third-party aggregator; her own firm site publishes no titles), Malik Crichlow (GoodBuy Homes - "Founder" is the only published title; I inferred broker-of-record status from his being the roster's only 07-series broker-class NJ license), and William Broderick (Ridgeco). Nine more rows are single-source on the *name* off the firm's own site, which is authoritative but uncorroborated.
- **Fischer Real Estate Brokers needs a franchise check before the first call.** A stale Yahoo Local record lists "Weichert James - Fischer Realtors Inc" at the Bridgewater address. The live site carries zero Weichert branding and says family-operated since 1937, so I read it as a legacy affiliate record - but Weichert is a hard-cut brand and I could not disprove it from primary sources.
- **Exclusive Properties Realty's street address is unverified.** The firm publishes no address on its own site; 24-19 Fair Lawn Avenue came from aggregators only. The phone is verified off their contact page. Do not mail it without confirming.
- **River Realty Services' headcount is soft.** NY DOS shows 11 at the New Windsor principal office, but they run Poughkeepsie and White Plains offices too and posted 88 active + 124 sold in the trailing twelve months, which is heavy for 11 people. Their site is bot-protected so no roster count was possible. Nothing seen puts them near 60, but the band is an estimate, and they are a residential/commercial hybrid - confirm residential dominance.
- **Q Home Sales' principal broker is unresolved.** NY DOS lists Hedva Y. Dahan as the Limited Liability Broker, but her own firm page calls her an Associate Broker and claims no ownership. I shipped Kayla Wiederman (Broker/Office Manager) as the verified ops decision-maker, which is the correct entry point regardless, but the license-holder question is open. Her email is **pattern-matched, not observed** - the pattern is proven live by a colleague's address, but do not present it as verified.
- **LinkedIn coverage is thin and deliberately so: 6 of 17 rows carry a personal `/in/` profile.** LinkedIn returns HTTP 999 to every automated fetch, so for Adam DeFino and Bill Hussung I saw plausible profile URLs in search snippets but could not open them - I left both blank rather than ship a guess. Ridgeco and Briante have `/in/` URLs I deliberately excluded: Ridgeco's belongs to a Senior Associate who is *not* the named broker of record, and Briante's is near-dormant at roughly one connection. apex will simply skip those rows.
- **Zero `referral_intro_path`, `referral_mutuals`, or `sms_consent` values were populated** - no genuine warm path or logged consent record exists for any of these seventeen. Blank is the honest default; paddock and spark get nothing from this batch.
- **Two Union County leads could not be re-verified by me first-hand, both for TLS reasons.** `www.lsrnj.com` (Lois Schneider) serves a certificate for `*.1percentgo.com` - a reproducible hostname mismatch across every fetch variant - and `michelledavidgroup.com` serves a **self-signed certificate**. Both were read live by the sourcing sweep, so the data is real, but I could not confirm it myself and scored reachability 3 accordingly. The Lois Schneider cert anomaly in particular is worth a glance before outreach: `1percentgo.com` is a discount-brokerage platform brand, and it is worth knowing whether that is a shared-hosting artifact or something about the firm's affiliation.
- **David Realty Group has a title discrepancy.** My own re-fetch renders David Barbosa as "Broker"; the sourcing pass read "Broker/Owner". I shipped the conservative "Broker". Owner status is strongly implied - his surname is the firm name and he is the only broker listed - but it is not confirmed.
- **The 11 Suffolk rows carry no signal because none was hunted, not because none exists.** That sweep's search budget ran out and it correctly refused to fabricate. Treat their empty signal fields as *unknown*, not *absent* - the opposite of the NJ rows, where absence was actually tested.
- **Suffolk headcounts differ between the firm's own roster and the DOS registry, sometimes materially** - Ramsay 21 vs 48, Leesa Byrnes 27 vs 37, Cornerstone 31 vs 37. Both figures stay inside the band in every case, but Ramsay at 48 would sit near the ceiling. I shipped both numbers rather than picking one. Where they conflict I would trust DOS, since it counts active licenses rather than whatever the website last published.
- **Three Suffolk DMs carry a DOS license class rather than a printed title** - Cornerstone (Kerri Murphy-Schlomann and Jason Schlomann, both Corporate Broker), Hampton Estates (Craig J. Amodemo, Limited Liability Broker), Simon Harrison (Simon C. Harrison, LLB). A license class does confirm seniority - an LLB is the licensed broker *of* the entity - but none of these firms prints a verbatim title, so the exact internal role is unconfirmed.
- **Ramsay Realtors has a live name-collision risk.** The About page credits "Rick and Tammy Ramsay" and nowhere states that Rick is Eric G. Ramsay III. **Do not use the nickname in outreach copy** until he self-identifies.
- **Ed Ryan Real Estate Group ships with an unconfirmed firm title.** Paige Ryan's seniority is confirmed - she is a LIBOR officer-elect - but whether she is the broker of record at the firm is not; that may be Ed Ryan. Confirm who signs before pitching. Headcount also differs by source (19 vs ~30+ across two West Islip addresses).
- **The Bergen unlock is probably not the one I originally named.** I first flagged the login-walled Greater Bergen member-office search (`ebor.rapams.com`, ~69 offices) and a credentialed NJMLS pass as the way to extend Bergen. After the Suffolk result I think that was the wrong target: the **NJ REC / DOBI license registry**, screened mechanically the way NY DOS was, is the likelier unlock and has no login wall. It resisted this run only because it requires POST form submission with an exact office name. That is a mechanical problem, not an access problem.

## Sources

Accessed 2026-07-28. Tiers: **primary** (state regulator directory, official association leadership page, official org leadership page, SEC filing), **trade** (industry press, conference release), **scraped** (third-party aggregator).

### Primary directories and registries

0. **NY Department of State real-estate license registry** (primary) - **the single highest-yield source in this run and the one that corrected its central finding.** Screened mechanically for Suffolk: ~600 brokerage/city groups, **134 inside the 8-60 band** after stripping franchise brands. Gives exact licensee count, named broker of record with license class, and principal-vs-branch structure, with **no login wall**. Reached via the opengovny mirror, e.g. https://opengovny.com/real-estate-license?q=Ed+Ryan+Real+Estate+Group (principal office #10991203878). Also used for Hudson Heritage #109930920, McCaffrey #109902931, River Realty #10991202829, Briante, Joyce, and all 11 Suffolk rows. **Canonicalize this, and build the NJ REC/DOBI equivalent.**
1. **Hudson Gateway Association of REALTORS - 2026 Board of Directors** (primary) - https://www.hgar.com/who-we-are/our-leadership/board-of-directors - 26 named officers and directors; **publishes a direct phone for every member**. Source of Carole McCann's direct dial. Best *signal* source; a biased *discovery* source - see Patterns.
2. **North Central Jersey Association of REALTORS - 2026 Leadership** (primary) - https://members.ncjar.com/ncjar2026leadership - 18 named officers/trustees with firm, phone and email. Source of the HomeQuest board-seat signal.
3. **Monmouth Ocean Regional REALTORS - Our Leadership** (primary) - https://monmouthoceanrealtors.com/our-leadership/ - 2026 officers plus directors by term year, with firm and town.
4. **Greater Bergen Realtors - Directors** (primary) - https://www.greaterbergenrealtors.com/staff/directors/ - 11 named directors mapped to exact brokerages. No contacts published.
5. **Long Island Board of REALTORS - 2026 Board of Directors** (primary) - https://www.lirealtor.com/brokers-agents/about-us/board-of-directors - 30 named directors with firm affiliation. Screened; produced zero shippable leads.
6. **LIBOR - 2027 officer election results, 2026-06-24** (primary) - https://www.lirealtor.com/news/member-news/view/2026/06/24/new-board-officer-election-results-announced
7. **LIBOR - 2026 YPN 20 Rising Stars, 2026-06-01** (primary) - https://www.lirealtor.com/news/member-news/view/2026/06/01/libor-announces-2026-ypn-20-rising-stars-in-real-estate-award-recipients
8. **NY Department of State eAccessNY license records** (primary) - via opengovny mirror, e.g. https://opengovny.com/real-estate-license/109930920 (Hudson Heritage, 13 licensees). Also used for McCaffrey #109902931, Briante, River Realty #10991202829, Joyce Realty.
9. **NJ REALTORS - 2026 leadership team** (primary) - https://www.njrealtor.com/2025/12/meet-your-2026-new-jersey-realtors-leadership-team/ - screened; state-level officers all sit at franchises.
10. **Greater Bergen Realtors member-office search** (primary, **login-walled - not reached**) - https://ebor.rapams.com/ - ~69 Bergen member offices. Flagged as the next-run unlock.

### Firm leadership / roster pages (primary)

1. Hudson Heritage Realty - https://hudsonheritagerealty.com/our-agents/ (13 agents; McCann's title, phone, email)
2. Joyce Realty - https://kjoyce.joycerealty.com/ (Kevin Joyce, "Lic. RE Broker, Owner")
3. HomeQuest Realty Group - https://gohomequest.com/meet-the-team/ and .../page/2/ (18 total; Jeanlouis "Broker of Record and Owner", direct dial, email)
4. Mission Realty - https://www.missionrealestatenj.com/agents/ (20 roster; Werner "Broker/Managing Partner" 201-359-5843; Pruiksma "Broker Owner" 201-835-4193)
5. Q Home Sales - https://qhomesales.com/kayla-wiederman/ and https://qhomesales.com/category/agents/ (48 agents)
6. Briante Realty Group - https://www.brianterealtygroup.com/profiles (25 agents; Briante "Licensed Principal Broker", cell 914-806-1950)
7. DeFino Realtors - https://www.definorealtors.com/about/ (16 agents, each with direct line and email) and https://www.definorealtors.com/adam-defino/adam-defino/
8. Fischer Real Estate Brokers - https://www.fischerbrokers.com/ (28 agents; Thomas M. Fischer, Broker of Record, NJ lic #7843008)
9. The Gallery Residential Brokerage - https://www.thegallerynj.com/agents (14 agents), https://www.thegallerynj.com/john, https://www.thegallerynj.com/careers, https://www.thegallerynj.com/contact
10. The Connolly Agency - https://theconnollyagency.idxbroker.com/idx/roster (21 entries; Connolly cell 732-272-7700)
11. Exclusive Properties Realty - https://exclusivepropertiesrealty.com/the-agents/ (30 unique) and https://exclusivepropertiesrealty.com/the-founder/
12. Ridgeco Properties - https://ridgecoproperties.com/team/ (12 agents; William Broderick, Broker of Record)
13. Walter R. Breyer Real Estate - https://www.breyerrealty.com/our-family and https://www.breyerrealty.com/agency-information
14. Robert A. McCaffrey Realty - https://mccaffreyrealty.com/agents.php (11 agents; Hussung "Principal Broker/Owner")
15. GoodBuy Homes NJ Realty - https://www.gbhnj.com/meet-the-team/ (9; every NJ license number printed) and https://www.gbhnj.com/blog/
16. River Realty Services - https://lraphael.riverrealty.com/
17. Abdy Realty Group - https://www.abdyrealty.com/
18. Lois Schneider Realtor - https://www.lsrnj.com/agents (25 profiles; Karen Schneider "President") - **could not be re-fetched by me, TLS hostname mismatch**
19. David Realty Group - https://www.davidrealtygroup.com/about (31 agents; Barbosa direct line + email) - re-verified first-hand
20. Michelle David Realty Group - https://www.michelledavidgroup.com/team (8 licensed) - **could not be re-fetched by me, self-signed certificate**
21. Aliano Real Estate - https://www.alianorealestate.com/ (33 agents)
22. Leesa Byrnes Realty - https://www.leesabrealty.com/ (27 counted; Hauppauge branch per DOS)
23. Ramsay Realtors - https://www.ramsayrealtors.com/ (21 counted)
24. Cornerstone Properties of Long Island - https://www.cornerstonepropertiesli.com/ (31 counted)
25. Kerrigan Country Realty - https://www.kerriganrealty.com/ (18 counted; Exec. Assistant JoAnne Tufano)
26. Northshore Properties Realty - https://www.northshorepropertiesrealty.com/ (15 counted)
27. Hamptons Realty Associates - https://www.hamptonsrealtyassoc.com/ (8 counted)
28. Jolie Powell Realty, Hampton Estates Realty, Simon Harrison Real Estate - **no firm roster published**; headcount for all three is NY DOS registry-sourced (12 / 23 / 10).
29. Ed Ryan Real Estate Group - **no website exists**; sourced entirely from NY DOS (#10991203878, 145 Higbie Lane, West Islip) plus the LIBOR directory, which independently publishes the same address and the phone 631-647-4100.

### Trade press / industry confirmations

1. **HGAR - "Rey Hollingsworth Falu Installed as 2026 HGAR President; McCann Named REALTOR of the Year"**, 2026-02-02 (primary/association) - https://www.hgar.com/rey-hollingsworth-falu-installed-as-2026-hgar-president-mccann-named-realtor-of-the-year-montalenti-tabbed-as-affiliate-of-the-year - **the top signal in this batch.**
2. **Rockland County Business Journal - People on the Move**, 2026-01-29 (trade) - https://rcbizjournal.com/2026/01/29/community-foundation-of-orange-sullivan-orange-bank-people-on-the-move/ - Joyce Realty + QuestStar Mortgage HQ relocation, with Kevin Joyce quoted.
3. **RISMedia - Elisa Cho, 2026 Real Estate Newsmaker** (trade) - https://www.rismedia.com/newsmaker/elisa-cho-2026/ - supports the Echo Realty flag in Uncertainty; firm cut on size.
4. **PRNewswire - "Fast-Growing New Jersey Independent Real Estate Brokerage Makes Significant Personnel Changes"**, 2018-12-11 (trade) - https://www.prnewswire.com/news-releases/fast-growing-new-jersey-independent-real-estate-brokerage-makes-significant-personnel-changes-300763687.html - The Gallery's 2018 exec bench incl. Director of Operations; used as the *baseline* for the contraction read, explicitly not as a current signal.
5. **PRWeb - The Gallery Residential Brokerage new Spring Lake location, opening 2020-01** (trade) - https://www.prweb.com/releases/The_Gallery_Residential_Brokerage_Announces_New_Location_in_Spring_Lake_New_Jersey_Opening_January_1_2020/prweb16760786.htm
6. **Long Island Press - "Corcoran expanding Syosset"**, 2026-05-28 (trade) - https://www.longislandpress.com/2026/05/28/corcoran-expanding-syosset/ - SRG Residential converted to a Corcoran affiliate; cut.
7. **The Real Deal - Long Island agent licenses revoked after Newsday expose**, 2024-02-15 (trade) - https://therealdeal.com/new-york/tristate/2024/02/15/long-island-agent-licenses-revoked-after-newsday-expose/ - basis for the finding that DOS discipline hit individual agents, not boutique firms.

### Job-board signal sources (scraped)

1. None productive. Indeed, ZipRecruiter and Glassdoor were checked for NJ/NY brokerage "Director of Operations" and "transaction coordinator" postings and returned only salary-aggregator pages and enterprise CRE roles - no in-cohort brokerage hire postings surfaced. This is consistent with the segment being press-dark and hiring by word of mouth.

### Email pattern verification (scraped)

1. HomeQuest - pattern `first+last@homequestgrp.com` and `finitial+last@homequestgrp.com` confirmed across the roster (daskew@, jthomas@); Jeanlouis's own address observed directly.
2. DeFino Realtors - firm pattern `first@definorealtors.com` (tony@, marisa@) observed, but the principal himself publishes a Gmail, which is what shipped.
3. Q Home Sales - pattern `First.Last@qhomesales.com` proven live by Shai.Dahan@qhomesales.com; Wiederman's own address **not observed**, shipped as `pattern-matched`.
4. Breyer Realty - pattern `finitial+lastname@breyerrealty.com` observed via sbreyer@ (the son's); Walter's own address not published, so the email field ships blank.
5. GoodBuy Homes - **no corporate domain exists**; every agent uses gmail/aol/yahoo. Crichlow's Gmail is published and observed.

### LinkedIn (scraped, profile-level)

Six personal `/in/` profiles confirmed: Carole McCann (carole-mccann-a351277), Kevin Joyce (kevin-joyce-59a48624), Amy Werner (amy-werner-a9307b1a), Ronald Pruiksma (ronpruiksma, secondary DM), Kayla Wiederman (kayla-wiederman-a2666516b), John Meechan (johnmeechan).

Deliberately **not** shipped: Adam DeFino and Bill Hussung (URLs seen only in search snippets, LinkedIn returns HTTP 999 to fetch - unverified); Ridgeco (only `/in/` on the site belongs to Michael Broderick, a Senior Associate who is not the named BOR); Briante (profile exists but is near-dormant at ~1 connection); Connolly, Tarvin, Special Properties, V&N, River Realty (company pages only, no `/in/` - a company page is dropped at apex ingest and is worth nothing).

### Notes on data hygiene

- **The session-wide WebSearch budget (200 calls) was exhausted roughly halfway through this run**, and every fallback engine - DuckDuckGo, Bing, Brave, Mojeek, Ecosia, Yahoo - returned CAPTCHAs or unrelated results (Bing returned Rhode Island results for a Wayne NJ query). **All of that output was discarded; none of it is in this brief.** Everything shipped was read off a live page via direct fetch or `r.jina.ai` proxy. This is the main reason the list is 17 and Bergen is under-covered.
- **LinkedIn returns HTTP 999 to all automated fetches**, so no `/in/` URL could be opened directly; the six shipped were confirmed via links published on the firms' own sites or via result-title binding of person to firm.
- **NJ DOBI / NJ Real Estate Commission licensee lookup and the GSMLS broker search both require POST form submission** with an exact office name, so neither worked as a directory or as a bulk liveness check. NJ-side license liveness therefore rests on firm-published license numbers (Fischer #7843008, GoodBuy #0791869) and active-site evidence. NY-side liveness is stronger - NY DOS records were reachable via the opengovny mirror.
- **Name/entity corrections made this run:** "Xavier Vargas" of Group Twenty Six is published by NJMLS as **Romulo X. Vargas** (firm cut as a duplicate regardless). **J. Philip Faranda** is now at Howard Hanna | Rand Realty, not his own independent - his firm was absorbed May 2023. **Mark Seiden Real Estate Team** likewise joined Howard Hanna | Rand in 2024. **Grand Lux Realty**'s site now renders as eXp Realty. All four were cut on franchise affiliation after correction.
- **Liveness correction worth carrying forward:** **Hollingsworth Real Estate Group** (White Plains) - Rey Hollingsworth Falu is the sitting **2026 HGAR President**, which would have been the single best signal available in the NY ring, but no Hollingsworth domain resolves (seven variants probed; the primary returns an "expired site" landing page). Cut on the actively-operating test. Her HGAR direct dial is 914-730-4238 if Kenneth wants to confirm by phone that the firm is still trading.
- **Prior-run record correction:** **Ragette Real Estate** was independently re-verified this run and its published HQ is now **44 S Broadway, Suite 100, White Plains** - not Scarsdale, as carried in the 2026-06-05 CSV. Nine agents; Ralph Ragette Sr. "Broker / Owner." Not re-shipped (duplicate), but the address in the master record is stale.
- **Dedup method:** all 31 companies were checked against a normalized index of **784 distinct company names** extracted from every prior BMW CSV in `JARVIS/wiki/raw/agents/bmw/`, plus the run log at `areas/auctus/bmw/state.md`. Eleven candidates were cut as duplicates. `River Realty Services` (New Windsor NY) was initially flagged by fuzzy match and confirmed **distinct** from the prior-run `Hudson River Realty` (Hoboken NJ). None of the 14 late Union/Suffolk additions collided with the duplicate set.
- **One inter-sweep conflict adjudicated.** Two Long Island sweeps read **Ed Ryan Real Estate Group** in opposite directions - one cut it as "no reachable website found," the other passed it at 19 DOS licensees and treated the absent web presence as the buying signal. **I passed it.** No website is a sourcing obstacle, not a liveness disqualifier; NY DOS shows an active principal office and LIBOR independently publishes the same address plus a working phone. **Netter Real Estate** was cut consistently by both sweeps at 67-80 agents (over ceiling) - no conflict there. **Special Properties** (Christie's affiliate) and **Daunno** (too large) were independently re-cut by the Union sweep, matching my original calls.
- **Suffolk signal caveat, restated because it changes how the rows should be worked:** the Suffolk sweep exhausted its search budget before signal hunting and declined to invent any. Its 11 rows ship as structural-fit leads with empty signal fields. That is honest, but it means those blanks are *unknown*, not *tested and absent*.
