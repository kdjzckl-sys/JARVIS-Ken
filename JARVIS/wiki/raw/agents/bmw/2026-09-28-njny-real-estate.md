---
agent: bmw
query: NJ/NY independent non-franchise brokerages and rental-heavy shops (8-60 agents) sold on the 2026 rental-compliance wave (NYS Lead Rental Registry, Good Cause Eviction, village/town rental-permit laws)
date: 2026-09-28
industry: Real Estate
sub_segment: Independent non-franchise brokerages 8-60 licensees with a rental / property-management book
geo: New Jersey / New York only (hard gate). This run shipped entirely NY (Westchester, Hudson Valley, Rockland, Nassau); NJ produced zero shippable net-new leads, see Verification funnel
size_band: 8-60 licensees (Kenneth's 2026-08-27 override); judged on rental/ops load, not revenue
pitch: Automate the new recurring rental-compliance workload (lead-registry certificates every 3 years, annual rental-permit renewals, registration filings, GCE notices) for the landlords these firms serve. Mid four figures.
leads_delivered: 14
top_signal: Westchester County (2026-08-12) told landlords in Mount Vernon, Yonkers and New Rochelle to register every pre-1980 2+ unit rental in the NYS Lead Rental Registry and pass a lead inspection every 3 years. Fleetwood Realty (Mount Vernon) lists its own rental complexes and its broker publishes a cell and a direct email.
csv: 2026-09-28-njny-real-estate.csv
---

# NJ/NY Real Estate lead list: the 2026 rental-compliance wave

## Scope

- **Industry / sub-segment:** independent, non-franchise residential brokerages with 8-60 active licensees and a visible rental or management book.
- **Geo:** NJ/NY hard gate. **All 14 shipped leads are NY.** They span Westchester (5), Mid-Hudson (6), Nassau (2) and Rockland (1). The NY side of the corpus is Manhattan-heavy (146 NYC rows versus 6 White Plains, 2 Poughkeepsie, 0 Beacon, Kingston, Newburgh or Mount Vernon), so this was open ground. The NJ ordinance sweep produced real signals, but every in-town brokerage it pointed at was already in the corpus, too small, or had no named DM (see funnel).
- **Size band:** 8-60 licensees per the 2026-08-27 override. Headcount on every row is the **NY DOS active-licensee count** for that business name, pulled today. That is a hard number, not a website estimate.
- **Pitch:** new, recurring, deadline-driven landlord compliance lands on the brokerages and property managers that carry those landlords' rentals:
  - the **NYS Lead Rental Registry**: pre-1980 2+ unit rentals, lead-safety certificate every 3 years starting 2026;
  - **Good Cause Eviction** opt-in cities;
  - village and town **rental-permit** laws: New Hyde Park's new annual renewal, and Stony Point's draft registry that forces out-of-county owners to name a local managing agent.
- **Requested vs delivered:** up to 15 requested, **14 shipped**. Not padded.
- **Run date:** 2026-09-28 (Monday rotation).

## Verification funnel

- **Primary-source pre-screen:** the NY DOS active salespersons + brokers roster, 146,995 rows, gave **671 net-new, non-franchise business names with 8-60 active licensees** in the target NY counties (Nassau, Suffolk, Westchester, Rockland, Orange, Dutchess, Putnam, Ulster, NYC boroughs). Those were deduped against all 50 corpus CSVs plus the 1,242 deals in deals.json, using exact-name + normalized-stem + whole-word-subset matching.
- **Candidates worked to a gate decision: 31** → **cleared the gate: 14** → **shipped: 14**.

Cut, and why:

| Reason | N | Names |
|---|---|---|
| **Corpus duplicate** (exact or normalized stem) | 6 | Hallmark Realtors, TPG Management, SureWay Property Management and Realty (stem → SureWay Property Management), Juba Team Realty (→ The Juba Team Realty), Jamie Pavlis Real Estate (→ Jamie Pavlis Real Estate, Inc.), Real Property Management Performance (franchise + stem hit) |
| **Franchise / identity ambiguous** | 3 | Apartment Finders (DOS name, but trades as **ERA Insite Realty** at the same address, so it's a franchise); VIP Realty Inc (the address and principal resolve to an **insurance agency**); Americas Group Realty (NJ 201 number + multi-state agent network, HQ ambiguous) |
| **Out of shape (below 8 agents / size unconfirmed)** | 2 | Legendary Realty LLC, Edison (~5 agents listed); Cappiello Real Estate Services, Lyndhurst (site lists the broker only) |
| **No named DM** | 1 | Bergenfield Realty |
| **Liveness** | 1 | Oliver Brothers Realtors (DNS does not resolve) |
| **Address conflict / no town signal** | 1 | Rodeo Realty (DOS says New City; site and Yelp say Monsey/Spring Valley) |
| **Wrong asset class** | 1 | Commercial Realty Partners (industrial) |
| **Not worked (budget stop)** | 3 | Pilgrim Realty (New Hyde Park), Melrose Realty, Schecher Realty (Tinton Falls) |

**Ordinance channel funnel (primary source #1 and #2):**
- **NJ:** 510 munis swept. The first pass hit ecode360 429 rate-limits past ~190 munis; a backoff retry completed all 510. 32 munis carried a post-2026-07-01 housing-flavored law, and 10 full ordinance PDFs were read.
  - **Real signals:** Edison O.2285-2026, Bergenfield 26-2673, Tinton Falls 2026-1551, Hopatcong 25-2026, Lyndhurst 3271-26 and Beachwood 2026-20.
  - **Mis-sells:** Dunellen 2026-18 and Englewood Cliffs 26-15 are both **bamboo**; Milltown 26-1590 is a TCO fee cut; Aberdeen 18-2026 is nuisance abatement.
- **NY:** 120 target-town names mapped to ecode codes. 39 were other-state name collisions (e.g. "City of Hempstead" is Texas) and were title-checked out. Only New Hyde Park and Town of Poughkeepsie had post-May hits. NY villages codify too fast for `/laws` to hold much.

## Top leads (ranked by fit x signal x reachability)

1. **Fleetwood Realty** (Mount Vernon, NY): 15-licensee independent that advertises its own rental complexes, sitting inside a lead-registry city. Linda Rose publishes her cell and email next to "Principal Broker". **fit 5 / signal 4 / reach 5**
2. **Shaw Properties** (Yonkers, NY): 13 licensees, office in covered ZIP 10705. Duwayne Shaw is Broker/Owner with a decoded personal email. **fit 4 / signal 4 / reach 4**
3. **Double C Realty** (Yonkers, NY): 19 licensees with MLS and office rentals, and 25 years in Yonkers. Carmela Ceraolo, Broker/Owner, is on the office line. **fit 4 / signal 4 / reach 4**
4. **John J. Lease Realtors Inc** (Newburgh, NY): the biggest ops load on the list. 33 licensees across a brokerage AND a separately licensed management company, three offices, and both home cities (Newburgh, Middletown) sit in the lead registry and are GCE opt-ins. Only the main line was found. **fit 5 / signal 4 / reach 3**
5. **Dalling & Dalling Real Estate** (Mount Vernon, NY): office in covered ZIP 10550, with Trevor Dalling's mobile and email on the firm site. At the 8-licensee floor. **fit 3 / signal 4 / reach 5**
6. **JonCar Realty** (Beacon, NY): 14 licensees; the Principal Broker lists property management and landlord work as specialties. Direct line + email. Signal is only GCE (Beacon is not in the lead registry). **fit 5 / signal 2 / reach 5**
7. **KFortuna All Aspects Realty** (Poughkeepsie, NY): 23 licensees in a lead-registry + GCE city; Shawn Pitcher's direct number is on the firm site. **fit 4 / signal 3 / reach 4**
8. **Berardi Realty** (Kingston, NY): 13 licensees, residential + commercial rentals, Kingston lead registry + GCE; Greg Berardi's email verified. **fit 4 / signal 3 / reach 4**
9. **First Flag Realty Inc** (New Hyde Park, NY): 38 licensees, two offices. New Hyde Park made every rental permit annual on 2026-08-20. John Varghese's cell is on the VLS broker page. **fit 4 / signal 3 / reach 4**
10. **Artisan Realty Inc** (Stony Point, NY): the in-town brokerage for Stony Point's draft rental registry (managing-agent designation for out-of-county owners). Site says "We're Hiring". The signal is a **draft**. **fit 3 / signal 4 / reach 4**
11. **McNiff Real Estate Ltd** (Poughkeepsie, NY): est. 1978, sells and rents across Poughkeepsie; main line only. **fit 4 / signal 3 / reach 3**
12. **Connie Francisco Real Estate Group** (New Hyde Park, NY): 27 licensees, second office in Jackson Heights; New Hyde Park annual permit law; main line only. **fit 4 / signal 3 / reach 3**
13. **Amodio Real Estate and Properties** (Kingston, NY): 11 licensees, Kingston registry + GCE, email verified; rental volume unconfirmed. **fit 3 / signal 3 / reach 4**
14. **Jane Mosello Real Estate** (Yonkers, NY): 9 licensees, sales + rentals; office ZIP 10704 is not a covered ZIP; main line, no email. **fit 3 / signal 3 / reach 3**

## Signals worth a same-day touch

- **Westchester lead-registry push, 2026-08-12.** The county press release names Mount Vernon (10550), New Rochelle (10801) and Yonkers (10701, 10705). Every pre-1980 building with 2+ units must register at Lead Safe NY and get a visual + dust-wipe lead inspection every three years. Owners must also notify tenants and give inspectors access. [source](https://www.westchestercountyny.gov/all-press-releases/westchester-county-urges-landlords-in-southern-westchester-to-register-with-new-york-state-lead-rental-registry)
  - Reach **Linda Rose at (914) 447-2975**, **Trevor Dalling at (914) 525-2777**, **Duwayne Shaw at (914) 377-2371**, **Carmela Ceraolo at (914) 776-1670**.
- **NYS Lead Rental Registry communities of concern.** Launched 2025-12-03; certifications run on a three-year cycle starting 2026. The list includes Kingston, Middletown, Newburgh and Poughkeepsie in the Hudson Valley, and Spring Valley in Rockland. [source](https://www.health.ny.gov/press/releases/2025/2025-12-03_lead_rental_registry_program.htm)
  - Reach **John J. Lease III at (845) 565-2800**, **Shawn Pitcher at (845) 453-6486**, **Greg Berardi at (845) 201-1111**.
- **Village of New Hyde Park L.L. 4-2026 + 5-2026, passed 2026-08-20.**
  - Section 196-5 now refuses any rental occupancy permit to a transient rental property.
  - Section 196-9 makes every permit valid for one year and renewable annually, with re-inspection against section 196-8.
  - I read both filed local-law PDFs; this is not a title guess. [L.L.4](https://ecode360.com/NE1037/laws/LF2796028.pdf) / [L.L.5](https://ecode360.com/NE1037/laws/LF2796029.pdf)
  - Reach **John Varghese at (347) 247-2011**.
- **Town of Stony Point draft Ch. 162 Property Rental Registration (draft dated 2026-08-31, not adopted).**
  - Every rental unit needs a certificate of registration and inspection.
  - Owners who don't live or keep an office in Rockland must **designate a local managing agent**. That is a new line of business for the in-town brokerage.
  - Fines run from $500 up to $5,000; units can't be offered for rent after day 60.
  - [source](https://www.stonypointny.gov/userfiles/20260831_draft_for_public_rental_registration_3965.pdf)
  - Reach **Erin Connolly at (845) 721-2058**. Confirm adoption status first.

## Patterns I noticed

- **The NY DOS licensee roster is the NY equivalent of the NJ REC PDF, and it is open.** `data.ny.gov` dataset `yg7h-zjbf` returned all 146,995 active salespersons and brokers (business name, office address, county, holder, licence type) in one unauthenticated CSV. It was updated today. Grouping by business name gives a true headcount and names the broker of record for every NY firm at once. The 09-21 run logged NY as "zero" because `appsext.dos.ny.gov` is unreachable; this sidesteps that entirely. **Canonicalize it for every NY run.** Companion sets: `9twf-9yig` (active brokers), `6tja-6vdt` (salespersons with associated broker).
- **In NY the rental-compliance signal is state- and county-level, not ordinance-level.** NY villages codify too fast for ecode360's `/laws` ledger to hold anything (2 hits across 81 valid NY munis). The dated, citable signals came from the NYS Lead Rental Registry, DHCR's GCE notice and county health departments. **Sell NY by registry-community ZIP, not by ordinance.**
- **The NJ ordinance channel still works for signals, but NJ brokerage discovery is exhausted for these towns.**
  - Edison O.2285-2026 (final reading 2026-09-09) rewrote Ch. 17. Every landlord files a sworn registration by **January 15 every year**. Rental facilities with 5+ units get **annual** Township inspections. Registration changes must be amended within 45 days. Fines of $200/$500 apply per day to "owner, agent, landlord".
  - Bergenfield 26-2673 (2026-09-01) now requires a **resale or new-tenant certificate on every sale, transfer or lease**, gated by a zoning certificate of continued compliance.
  - Both towns' independents are already in the corpus. **Re-touch existing deals with the new signal instead of sourcing:** Edison (Fox & Foxx Realty, On Track Realty, Legacy Realty Group, Bussel Realty Corp) and Bergenfield (Pflieger Realty Group).
- **The mis-sell rate held.** 4 of 10 NJ PDFs read were not what their chapter title implied: two bamboo bans filed as "Property Maintenance", a fee cut filed as "Building and Housing", and a nuisance-lien procedure. That makes 40% again, matching 09-21 (2/5) and 08-12 (8/20).

## Where I'm uncertain

- **8 of 14 phones are `main-line`.** In every such case the number is printed next to the DM's name on the firm site, but it is also the firm's contact number. Only Fleetwood, Dalling, JonCar, Artisan, KFortuna and First Flag have a number that is clearly the DM's own.
- **The GCE leg is a standing regime, not a 2026 event.** Most opt-ins were passed in 2024-25; 2026-05-04 is the date of DHCR's updated notice. That is why JonCar (GCE only) scores signal 2. The lead-registry leg is the real timing hook for the Hudson Valley rows.
- **Stony Point is a draft.** Do not tell Erin Connolly it is law; ask whether she's watching it.
- **KFortuna All Aspects** shares a brand with Kevin Fortuna's KFortuna entities. Confirm it is independently owned before pitching it as an independent.
- **Shaw Properties** is a former Coldwell Banker franchisee. Its site and DOS tradename now read independent, but confirm.
- **John J. Lease Realtors'** own site returned 403 to both fetch methods. Liveness rests on active DOS licences (22 + 11 holders), Yelp "Updated January 2026" and MLS listings.
- **Connie Francisco:** one aggregator still lists her as a salesperson, but DOS shows an LLC broker licence in her name. DOS wins.
- **Emails:** 7 of 14 carry a first-party-verified address (several are generic or gmail). The other 7 ship `(no email found)` for bosch. Search-snippet addresses (McNiff, Connie Francisco) and a masked ZoomInfo address (First Flag) were deliberately **not** shipped.
- **Footprint balance:** 14/14 NY is a function of corpus saturation in NJ, not of NJ being empty. Next NJ pass should go to the under-worked counties the sweep flagged (Sussex/Hopatcong, Monmouth south of Route 36, Atlantic/Cape May) and use All Jersey MLS Broker Search for DM rosters.
- **Data hygiene in the corpus:** "Fox & Foxx Realty" (Robert Foxx) and "Fox and Foxx Realty, LLC" (Donald Weingart) are both in prior CSVs as separate companies. That is the same firm with two DMs; Lambo should merge them.

## Sources

Accessed 2026-09-28. Tiers: **primary** (state regulator directory, official org leadership page, government filing), **trade** (industry press), **scraped** (third-party aggregator).

### Primary directories and registries
1. NY DOS Active Real Estate Salespersons and Brokers (data.ny.gov `yg7h-zjbf`, updated 2026-09-28): https://data.ny.gov/resource/yg7h-zjbf.csv
2. NYS DHCR Good Cause Eviction required notice, updated 2026-05-04 (opt-in list + FMR thresholds): https://hcr.ny.gov/system/files/documents/2026/07/gce-fact-sheet-05.04.26-update.pdf
3. NYSDOH Lead Rental Registry launch, 2025-12-03: https://www.health.ny.gov/press/releases/2025/2025-12-03_lead_rental_registry_program.htm
4. Westchester County press release, 2026-08-12 (Mount Vernon / New Rochelle / Yonkers lead registry): https://www.westchestercountyny.gov/all-press-releases/westchester-county-urges-landlords-in-southern-westchester-to-register-with-new-york-state-lead-rental-registry
5. Dutchess County Rental Registry Program (City of Poughkeepsie 12601): https://www.dutchessny.gov/Departments/DBCH/Rental-Registry-Program.htm
6. Village of New Hyde Park L.L. 4-2026 and 5-2026 (NY DOS local-law filings via ecode360): https://ecode360.com/NE1037/laws/LF2796028.pdf , https://ecode360.com/NE1037/laws/LF2796029.pdf
7. Town of Stony Point draft Ch. 162 Property Rental Registration (2026-08-31): https://www.stonypointny.gov/userfiles/20260831_draft_for_public_rental_registration_3965.pdf
8. NJ ordinances read in full (ecode360):
   - Edison O.2285-2026: https://ecode360.com/ED0440/laws/LF2815275.pdf
   - Bergenfield 26-2673: https://ecode360.com/BE1383/laws/LF2804148.pdf
   - Tinton Falls 2026-1551: https://ecode360.com/TI0772/laws/LF2806212.pdf
   - Hopatcong 25-2026: https://ecode360.com/HO0258/laws/LF2816742.pdf
   - Lyndhurst 3271-26: https://ecode360.com/LY4106/laws/LF2784122.pdf
   - Beachwood 2026-20: https://ecode360.com/BE0372/laws/LF2815115.pdf
   - Mis-sells: Dunellen 2026-18 https://ecode360.com/DU0547/laws/LF2804362.pdf ; Englewood Cliffs 26-15 https://ecode360.com/EN4071/laws/LF2804653.pdf ; Milltown 26-1590 https://ecode360.com/MI0642/laws/LF2757117.pdf ; Aberdeen 18-2026 https://ecode360.com/AB4052/laws/LF2818006.pdf
9. Sweep artifacts: `areas/auctus/bmw/_ecode_sweep_0928_out.json` (NJ, 510 munis), `_ecode_sweep_0928_ny_out.json` (NY, 120 mapped), `_ecode_retry_0928.py`

### Practice / org leadership pages (primary)
1. Fleetwood Realty: https://www.fleetwoodrealty.com/
2. Double C Realty: https://www.doublecrealty.com/
3. Shaw Properties team: https://shawmetro.com/team
4. Dalling & Dalling, Trevor Dalling: https://dallingrealestate.com/agent/trevor-dalling
5. Jane Mosello Real Estate contact: https://janemosellorealestate.com/contact/
6. John J. Lease agent page (403 on fetch; URL + title via search): https://www.johnjleaseonline.com/agent/8455652800/john-lease
7. JonCar Realty, Jonathan Miller: https://www.joncarrealty.com/agents/jonathan-miller/
8. Artisan Realty, Erin Connolly: https://www.artisanrealtyny.com/agents/1338964/Erin+Connolly
9. KFortuna All Aspects Realty: https://www.kfortunaallaspectsrealty.com/
10. Berardi Realty, Greg Berardi: https://berardirealty.com/agents/greg-berardi ; team: https://berardirealty.com/team
11. First Flag Realty broker page (VLS): http://www.vlshomes.com/brokers/FIFL/?show_agents=true
12. McNiff Real Estate contact: https://mcniffrealestate.com/contact
13. Amodio Real Estate: https://www.amodiorealestate.com/
14. Connie Francisco Real Estate Group contact: https://www.connierealestategroup.com/contact/

### Trade press / industry confirmations
1. NYSAR Lead Rental Registry page: https://www.nysar.com/advocacy/new-york-state-lead-rental-registry/

### Job-board signal sources (scraped)
1. Artisan Realty "We're Hiring" nav link (first-party, undated). No job-board posting naming the compliance pain was found for any shipped firm.

### Email pattern verification (scraped)
1. Shaw Properties, Dalling and Berardi addresses decoded from Cloudflare `data-cfemail` on the firms' own pages. JonCar's from its own obfuscated `(at)`/`(dotted)` text. Fleetwood and Amodio in plain text on-site. Double C `doublecrealty@aol.com` plain text on-site.

### LinkedIn (scraped, profile-level)
1. Linda Rose, Broker/Owner at Fleetwood Realty: https://www.linkedin.com/in/linda-rose-31908a21/
2. Carmela Ceraolo, owner/broker at Double C Realty: https://www.linkedin.com/in/carmela-ceraolo-8a208689
3. Erin Connolly, Broker/Owner of Artisan Realty: https://www.linkedin.com/in/erin-connolly-artisanrealty/
4. John Varghese, Licensed Real Estate Broker at First Flag: https://www.linkedin.com/in/john-varghese-11a578190
5. Shawn Pitcher, KFortuna All Aspects Realty: https://www.linkedin.com/in/shawn-pitcher-370a1a16

### Notes on data hygiene
- **ecode360 rate-limits at ~190 sequential requests** (HTTP 429). The original sweep script records a 429 as `n_rows: 0`, which looks like a real zero; 247 NJ munis had to be re-pulled. The retry script (`_ecode_retry_0928.py`) backs off on 429 and stores the status. **Future sweeps must store HTTP status or they'll silently undercount.**
- `_gc_codes.json` has no state field. Matching NY town names returned 39 out-of-state collisions (City of Hempstead TX, City of Brentwood, City of Monroe...). The NY sweep filters on the page `<title>` containing ", NY".
- WebFetch cannot parse PDFs from `hcr.ny.gov` or `stonypointny.gov`. Both were read from the saved binary with pypdf.
- johnjleaseonline.com and health.ny.gov (property-owner page) 403'd both WebFetch and requests.
