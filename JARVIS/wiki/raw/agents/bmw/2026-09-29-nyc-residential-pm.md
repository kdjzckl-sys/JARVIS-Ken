---
agent: bmw
query: NYC residential property managers (HPD managing agents, 10-99 buildings) for the Compliance Calendar wedge, opened with a free per-firm HPD "Lapse List"
date: 2026-09-29
industry: Real Estate
sub_segment: Residential property management (NAICS 531311), NYC HPD managing agents of record, 10-99 buildings, currently filing
geo: New York City (all 14 HQ in NY; Kaled HQ is Westbury, Nassau, with a Flushing office). NJ deliberately not led per Mercedes 2026-09-21.
size_band: 10-99 HPD-registered buildings per firm; fee managers only (owner-developers cut)
pitch: Compliance Calendar (HPD registration watch + Jan 1-16 annual notice cycle + vendor COI expiries). Open with a free Lapse List. $2,500 fixed first cycle, then $1,750-2,500/mo.
leads_delivered: 14
top_signal: Impact Real Estate Management (LIC) is HPD managing agent on 28 buildings, and 21 of them carry a registration that expired 2024-09-30 or 2025-09-01 and was never renewed (MDL s.325 rent-recovery bar)
csv: 2026-09-29-nyc-residential-pm.csv
---

# NYC residential property management lead list: Compliance Calendar via the HPD Lapse List

## Scope

- **Industry / sub-segment:** NYC residential fee managers that are HPD managing agent of record on 10-99 buildings and still filing, meaning at least one registration is current as of 2026-09-29.
- **Geo:** NYC first, per the Mercedes wedge. Every row is `hq_state = NY`.
- **Size band:** 10-99 HPD buildings. That counts HPD-registered multiple dwellings only, so firm-claimed totals (for example Gumley Haft at ~7,000 units) run higher because co-op and condo stock sits outside the HPD agent count.
- **Pitch:** the Compliance Calendar (Mercedes gaps 2 + 1 + 13), opened with a free, verifiable per-firm Lapse List. The close is timed to the January 1-16 notice window.
- **DM title family:** Owner, Principal, President, CEO, Founder, Partner, VP Operations, or the NY DOS corporate broker of record.
- **Requested vs delivered:** 25 requested, **14 shipped**. The list was not padded. The coordinator stopped the run at budget.
- **Run date:** 2026-09-29, autonomous Tuesday run.

## Verification funnel

- **HPD join:** re-derived with `areas/auctus/hpd-deliverable/hpd_lapse.py build --min 10 --max 99` from today's pull:
  - `tesw-yqqr`: 203,887 rows
  - `feu5-w2e2`: 161,136 Agent rows
- **In-band corporate firms:** 864.
- **Currently filing:** 285 of the 864. The Mercedes brief said 306 on 09-21; the file has shifted since.
- **After cutting servicers and dedupe:** 284.
- **DOS resolution:**
  - Exact name join to the NY DOS roster (`yg7h-zjbf`, 146,980 rows): 74 firms got a broker of record.
  - Matching the HPD agent contact to a DOS licence holder recovered about 20 more.
- **Dedupe:** against `deals.json` (1,256 deals) and every prior BMW CSV, by name plus normalised stem. It removed 10 firms: Gateway Arms, Landlord Management (x2), Carollo, EWC, Building Equity (x2), JP Management, David Associates and Parkview.
  - Sackman Realty and MIG (Marin Investment Group) in `deals.json` are different NJ firms, so they were not treated as duplicates.
- **Pre-cut before enrichment (out of shape or junk):**
  - Related / Related Affordable, AvalonBay, Winn / Twin Pines (Texas HQ), Extell, Greystar, Colliers, Equity Residential, Rose Associates (143 licensees) and Milford.
  - Nonprofit CDCs.
  - HPD "agent" strings like SELF / OWNER / NA / #.
- **Worked to a gate decision: 48** (ranked by 2023-25 lapses first) → **cleared: 14** → **shipped: 14**.

Cuts among the 48:

| Reason | N | Firms |
|---|---|---|
| Owner-operator / owner-developer, not a fee manager | 15 | Lemor, Sackman Enterprises, Lisa Mgmt (captive to Hudson Cos.), ICON Realty, Marin Mgmt, Waterstone Group, Chartered Properties, Pristine Property Solutions, CLS Professional, Turf Co., Arya Mgmt, Aras Properties, Brickwork Mgmt, Synoptic Mgmt, Napco Realty |
| Out of shape (enterprise, in-house tech, or brokerage affiliate) | 3 | Canvas Property Group (in-house proptech, national expansion), Wavecrest (~23,000 units), New York City Management (Besen Partners brokerage affiliate, mixed commercial) |
| Firm exists but no senior DM named, or HPD identity unresolved | 7 | Rialto Mgmt, D&D Mgmt (only a site-manager name), Silver Brick (DM "Leo", surname and title unconfirmed), Del Mar, COE, ABC Realty (link to ABCNY unconfirmed), Monarch Realty Group (name collision) |
| Unfindable / liveness unconfirmed | 9 | NYRET, Apex Mgmt Group (Mineola), Bethel Mgmt, MCS Properties, Corbel, Lone Peak, JSAF, Narrows Mgmt, JLP Metro (web trail ends 2011) |
| No phone (DM found) | 0 | none |
| Duplicate | 0 inside the 48 | 10 removed upstream |

**The phone gate:** all 14 shipped phones are `main-line`, meaning the firm's published office number. None is a direct dial. No lane found a DM direct line on a primary page. One aggregator-only cell (Robb Pair) was deliberately not shipped. Kenneth dials a switchboard on every lead and asks for the DM by name.

## Top leads (ranked by fit x signal x reachability)

1. **Impact Real Estate Management** (Long Island City, NY): 21 of 28 HPD buildings lapsed 2024-09-30 / 2025-09-01. It is a co-op/condo/rental fee manager whose site address matches the HPD agent record exactly. Contact: Gregory Cohen, President. **fit 5 / signal 5 / reach 3**
2. **TKR Property Services** (Brooklyn, NY): 13 recent lapses across 90 buildings (16 total). Fee manager claiming 5,000+ apartments. Contact: Howard Mandel, President and DOS corporate broker. **fit 5 / signal 5 / reach 3**
3. **Kaled Management** (Westbury, NY; Flushing office): 2 lapses (58 and 64 Third Ave, both ended 2024-09-30). VP Ops Jordan Platt has a published email, which is the operator seat for this pitch. **fit 4 / signal 3 / reach 4**
4. **Harlem Property Management** (New York, NY): 85-building co-op/condo/HDFC fee manager with 3 recent lapses on HPD. Contact: founder Robb Pair. Runs FrontSteps. **fit 5 / signal 3 / reach 3**
5. **J & M Realty Services** (New York, NY): 40+ building fee manager with 3 recent lapses. Contact: founder Jerry Edelman. Runs **Rent Manager**. **fit 5 / signal 3 / reach 3**
6. **Cobble Hill Management** (New York, NY): 3 lapses, all ended 2025-09-01 (Bushwick / Clinton Hill). Contact: Partner Alex Horn, who is also the HPD agent contact. **fit 4 / signal 3 / reach 3**
7. **Blue Owl Management** (Long Island City, NY): 46 HPD buildings, 1 lapse (49 W 24th St, ended 2024-09-30). Principal Dion Fotopoulos has a published email. **fit 5 / signal 2 / reach 4**
8. **Gumley Haft** (New York, NY): CEO Daniel Wollman, published email. 1 lapse (325 E 72nd St). Already runs BCS COI, so lead with the registration and notice calendar, not COIs. **fit 4 / signal 2 / reach 4**
9. **Matthew Adam Properties** (New York, NY): President Ira Meister, published email. 1 lapse (12 W 18th St, ended 2023-09-01). **fit 4 / signal 2 / reach 4**
10. **Choice New York Management** (New York, NY): 3 recent lapses. At the upper edge of the band (250+ buildings, acquisitive). Contact: Principal Adam Lichtenstein. **fit 3 / signal 3 / reach 3**
11. **R.A. Cohen & Associates** (New York, NY): 2 lapses (107 and 111 W 10th St, ended 2023-09-01), plus an $18.7M acquisition in Aug 2026. Hybrid owner/manager. Contact: President Ralph Della Cava. **fit 3 / signal 3 / reach 3**
12. **Sunrise Real Estate Corp** (Brooklyn, NY): boutique no-contract fee manager with 58 HPD buildings and 1 recent lapse (45 Hinsdale St, ended 2024-09-30). Contact: Jon Poler, broker of record. **fit 5 / signal 2 / reach 3**
13. **Dawning Real Estate** (Staten Island, NY): 1 lapse (1241 67th St, Brooklyn, ended 2025-09-01). Contact: Dawn Carpenter, 2025 IREM global President, so a credibility-sensitive buyer. **fit 4 / signal 2 / reach 3**
14. **Dome Property Management** (Staten Island, NY): 24 SI buildings, 1 lapse (53 Seth Ct, ended 2025-09-01). Contact: Michael Motelson, broker of record. **fit 4 / signal 2 / reach 3**

## Signals worth a same-day touch

Every signal below is the firm's own lapsed HPD registration. The prospect can check it on HPDONLINE while still on the phone.

- **Impact Real Estate Management:**
  - HPD registrations expired, not renewed: 87-02 57th Ave (reg 422409), 87-03 57th Rd (reg 422565), 87-04 57th Ave (reg 422410), all Elmhurst 11373 and ended 2024-09-30.
  - Also 189-30 37th Ave, Queens (reg 430371, ended 2025-09-01).
  - 21 of 28 buildings in total.
  - Reach Gregory Cohen at (718) 898-0190 (main-line; site toll-free (877) 898-0190).
- **TKR Property Services:**
  - 3178 Nostrand Ave (reg 365550), 53 Boerum Pl (reg 378887) and 75 Poplar St (reg 376339), all ended 2025-09-01.
  - 13 recent lapses of 90 buildings.
  - Reach Howard Mandel at (718) 788-7900 (main-line).
- **Kaled Management:**
  - 58 Third Ave (reg 136898) and 64 Third Ave (reg 141592), both ended 2024-09-30.
  - Reach Jordan Platt at 516-876-4800 (main-line) or jordan@kaled.com (verified).
- **Cobble Hill Management:**
  - 298 St Nicholas Ave (reg 822127), 414 Linden St (reg 389753) and 451 Classon Ave (reg 852067), all ended 2025-09-01.
  - Reach Alex Horn at (917) 464-7353 (main-line).
- **Harlem Property Management:**
  - 170 Duane St (reg 140829) and 2305 Adam Clayton Powell Blvd (reg 121329), both ended 2025-09-01.
  - Reach Robb Pair at (212) 280-6823 (main-line).
- **J & M Realty Services:**
  - 705 Ninth Ave (reg 118531, ended 2025-09-01) and 135 W 17th St (reg 140106, ended 2024-09-30).
  - Reach Jerry Edelman at (212) 721-0424 (main-line).

Source for all of the above: NYC Open Data `tesw-yqqr` joined to `feu5-w2e2`, pulled 2026-09-29. The per-firm building list is reproducible with `python areas/auctus/hpd-deliverable/hpd_lapse.py firm "<firm>" --expired-only`. That output is the Lapse List artefact to hand over on the call.

## Patterns I noticed

- **Most of the 10-99 band are owners, not fee managers.**
  - 15 of the 48 enriched firms turned out to be owner-operators filing as their own "managing agent". OpenIgloo labels most of them "corporate owner".
  - Their stale registrations are self-inflicted, and they are a worse buyer for a done-for-you calendar than a fee manager, who carries the lapse as a client-service failure.
  - Next run should apply the owner filter **before** enrichment. The cheap proxy: the HPD agent name also appears as owner (`type=CorporateOwner`) on the same registrations in `feu5-w2e2`.
- **The recent-vs-ancient split matters for the pitch.**
  - Across the band, a large share of the ">1 year expired" count is 2006-2016 end dates. Those are most likely buildings the firm stopped managing (Marin: 12 lapses, only 1 recent; ICON: 7, zero recent).
  - Only the 2023-25 lapses were counted as signal here. Quoting a 2009 lapse to a firm that sold the building in 2012 burns the call.
- **Web footprint splits the band cleanly.** Fee managers with a Habitat / Cooperator resource listing (Gumley Haft, Matthew Adam, Blue Owl, Kaled, Impact) resolved to a named DM plus a published email every time. Firms with only an OpenIgloo page never resolved. Habitat's management-company directory is the best secondary source for this segment and should be canonicalized next to HPD and DOS.
- **Tech-stack cohorts are visible.**
  - **Rent Manager:** J & M (portal subdomain `*.twa.rentmanager.com`), and possibly Monarch.
  - **ClickPay:** TKR and RA Cohen.
  - **Resident portals / other:** FrontSteps (Harlem PM), Concierge Plus (TKR), Domecile + BCS COI (Gumley Haft).
  - No AppFolio or Buildium surfaced in this band. (inference) Manhattan and Brooklyn fee managers in the 10-99 band skew to Rent Manager / Yardi-class tools, not the entry-tier SaaS the Bridge (gap 9) hypothesis assumed.

## Where I'm uncertain

- **Every phone is a switchboard.** The gate held (a published main line, marked `main-line`), but reachability is capped at 3-4 across the list. Four leads carry a published DM email: Kaled, Gumley Haft, Matthew Adam and Blue Owl.
- **Dome's phone** came from the Staten Island Chamber listing via search, because a direct page fetch redirect-looped. The address matches HPD, but confirm the number on the first dial.
- **Titles to confirm on the call:**
  - Jon Poler (Sunrise) and Michael Motelson (Dome): DOS broker of record only, no published title.
  - Adam Lichtenstein (Choice): title dated 2020.
  - Dion Fotopoulos (Blue Owl): title inferred.
  - Gregory Cohen (Impact): title rests on Habitat plus a dated Cooperator profile.
- **The HPD file lags filings.** A registration can be renewed and not yet reflected. Before quoting a specific building, check it live on HPDONLINE. The Mercedes brief makes the same point.
- **MDL s.325 statute text** is still read from a secondary host (FindLaw). It has not been pulled from the NY Legislature. Say "HPD says an unregistered owner can't bring a nonpayment case" (HPD's own page, primary) rather than quoting the statute.
- **No LinkedIn /in/ profiles** were confirmed for any DM, so `linkedin_url` is blank on all 14. apex has nothing to route on; bosch should pick these up.

## Sources

Accessed 2026-09-29. Tiers: **primary** (state/city regulator data, official org page), **trade** (industry press / directories), **scraped** (third-party aggregator).

### Primary directories and registries
1. NYC HPD Multiple Dwelling Registrations (`tesw-yqqr`): https://data.cityofnewyork.us/resource/tesw-yqqr.json. 203,887 rows pulled 2026-09-29.
2. NYC HPD Registration Contacts (`feu5-w2e2`), type=Agent: https://data.cityofnewyork.us/resource/feu5-w2e2.json. 161,136 rows pulled 2026-09-29.
3. NY DOS Active Real Estate Salespersons and Brokers (`yg7h-zjbf`): https://data.ny.gov/resource/yg7h-zjbf.csv. 146,980 rows pulled 2026-09-29.
4. NYC HPD, Register Your Property (the registration duty and the nonpayment bar): https://www.nyc.gov/site/hpd/services-and-information/register-your-property.page
5. Join script: `areas/auctus/hpd-deliverable/hpd_lapse.py` (build output `hpd_lapse_summary.json`, as-of 2026-09-29, band 10-99).

### Practice / org leadership pages (primary)
1. Impact Real Estate Management: http://www.impactremgt.com (address and main line)
2. TKR Property Services: https://tkrmgmt.com/
3. Kaled Management team page: https://www.kaled.com/about
4. Harlem Property Management: https://www.harlempm.com
5. J & M Realty Services: https://jmrealty.org
6. Cobble Hill Management: https://www.cobblehillmanagement.com/who-we-are/
7. Choice New York Management: https://www.choicenewyork.com
8. R.A. Cohen & Associates team page: https://racohen.com/team/ ; contact page: https://racohen.com/contact-us/
9. Sunrise Real Estate Corp: https://sunriserealtyny.com/
10. Gumley Haft: https://www.gumleyhaft.com
11. Matthew Adam Properties: https://www.matthewadam.com
12. Dawning Real Estate: https://www.dawningrealestate.com
13. Dawn Carpenter IREM bio: https://www.irem.org/file%20library/utilitynav/leadershipandstaff/2024/dawn-carpenter-bio-with-logo-2024.pdf
14. IREM 2025 leadership announcement: https://www.irem.org/about-irem/media/irem-announces-2025-leadership-team-and-board-of-directors
15. Staten Island Chamber, Dome Property Management: https://web.sichamber.com/Real-Estate-Property-Management/Dome-Property-Management,-Inc-59

### Trade press / industry confirmations
1. Habitat resource listings:
   - Impact: https://www.habitatmag.com/resource/impact
   - Gumley Haft: https://www.habitatmag.com/resource/gumleyhaft
   - Matthew Adam: https://www.habitatmag.com/resource/matthewadam
   - Blue Owl: https://www.habitatmag.com/resource/blueowl
   - Kaled: https://www.habitatmag.com/resource/kaled
2. Habitat management roundtable (Howard Mandel, TKR): https://www.habitatmag.com/Publication-Content/Management-Roundtables/Why-Management-Transitions-Fail-and-How-to-Avoid-Disaster
3. Cooperator profiles:
   - Impact: https://cooperatornews.com/article/impact-real-estate-management
   - Gumley Haft: https://cooperatornews.com/article/gumley-haft
4. Mann Report, Choice New York (2020): https://www.mannpublications.com/mannreportmanagement/2020/02/10/choice-new-york-finds-new-ways-to-grow/
5. NYREJ on Matthew Adam: https://nyrej.com/print/27144
6. NYREJ, IREM NYC 2024 awards (Dawning): https://www.nyrej.com/irem-nyc-2024-annual-dinner-awards-to-honor-dawning-re
7. Pincus Co, R.A. Cohen profile and Aug 2026 purchase: https://www.pincusco.com/company/r-a-cohen-associates/
8. Sunrise press release, 2025-06-16: https://business.sherbrookerecord.com/sherbrookerecord/article/abnewswire-2025-6-16-sunrise-real-estate-corp-transforms-property-management-in-brooklyn-with-a-no-contract-model-and-100-customizable-services

### Job-board signal sources (scraped)
1. None found dated 2025-26 for any shipped firm. The buying signal on every row is the HPD registration record, not a job post.

### Email pattern verification (scraped)
1. Published DM addresses:
   - kaled.com/about: jordan@kaled.com, ed@kaled.com
   - Habitat: dwollman@gumleyhaft.com, imeister@matthewadam.com, dion@blueowlglobal.com
2. No pattern-inferred addresses were shipped.

### LinkedIn (scraped, profile-level)
1. None confirmed. `linkedin_url` is blank on all rows.

### Other scraped / aggregator (used for cuts and sizing only)
1. OpenIgloo landlord profiles, used to classify corporate owner vs manager and for unit counts. Examples:
   - https://www.openigloo.com/contact/nyc/3b13e01d-f100-4ad8-8662-672e373e0538/waterstone-group-llc
   - https://www.openigloo.com/contact/nyc/782f2af9-24ad-44f2-8949-54bc20455bcc/blue-owl-management-llc
2. Crunchbase and StreetEasy (Robb Pair): https://www.crunchbase.com/person/robert-pair ; https://streeteasy.com/profile/884558-robb-pair

### Notes on data hygiene
- **Identity resolved by address:** Impact, Cobble Hill, Choice, Sunrise, Kaled, Dome and Blue Owl were matched by comparing the firm's own or listed address against the HPD agent business address in `feu5-w2e2`.
- **Name collisions rejected:**
  - iconrealty.com (Florida)
  - Waterstone Properties Group (MA)
  - Rialto Capital (Miami)
  - Blue Owl Capital (NYSE: OWL)
  - Apex Management Group (New England)
  - Mark Levine (the NYC Comptroller, not the Apex DOS broker)
- **Fetch failures:**
  - blueowlglobal.com and LoopNet returned 403.
  - sichamber.com redirect-looped.
  - Canvas and Pincus article pages 404'd.
  - The Harlem PM cell (917) 791-6986 and robert.p@harlempm.com appeared only on an aggregator and were NOT shipped.
- **Drift from Mercedes:** the currently-filing count is 285 today versus 306 on 09-21. This is the same method on a newer file.
