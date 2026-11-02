---
agent: bmw
query: Nightly vertical rotation (Monday) - Real Estate, NJ/NY independent non-franchise brokerages 8-60 agents + PM/title/mortgage
date: 2026-11-02
industry: Real Estate
sub_segment: independent non-franchise brokerages 8-60 agents, property managers, title and mortgage shops
geo: NJ / NY HQ only (hard gate)
size_band: 8-60 agents (Kenneth's 2026-08-27 override); judged on ops-heaviness and deal volume
pitch: Auctus AI ops layer for boutique brokerages (transaction coordination, lead response, rental-book admin)
leads_delivered: 8
top_signal: Edna Mashaal Realty (Great Neck NY, 34 DOS licensees) ranked #1 residential brokerage in Great Neck for 2025, LI Press 2025-12-15 - Edna Mashaal, Broker/Owner, 516-504-8884
csv: 2026-11-02-njny-real-estate.csv
prompt_template: bmw-nightly-verticals.md
---

# Real Estate / NJ-NY independent brokerages: nightly vertical, Monday 2026-11-02

## Scope
- Industry: Real Estate. Sub-segment: independent, non-franchise brokerages with 8-60 agents, plus property managers, title and mortgage shops. Geo: NJ/NY HQ only. Size band: 8-60 agents.
- Requested: up to 15. **Delivered: 8, all NY. 0 NJ.** Run date 2026-11-02. This is the first Real Estate pass since 2026-09-28. The 10-05 run was blocked by the runner. The 10-12, 10-19 and 10-26 runs built a DOS pool and then shipped nothing.
- Run shape: three Sonnet workers. W1 took Long Island and the outer boroughs, W2 took NYC core and the Hudson Valley/Westchester, both working off tonight's NY DOS roster pool. W3 took NJ through the eCode360 ordinance channel. Workers were not shown bmw.md, so the gate below was re-applied at merge.

## Verification funnel
- **NY DOS pool:** data.ny.gov `yg7h-zjbf` returned 145,902 active licensee rows. 1,730 firms fell in the 8-60 band. 193 were cut as franchise or excluded and 157 as corpus duplicates, leaving **1,380 net-new in band**. From those, 62 firms were sliced to workers: 10-45 licensees, 3 offices or fewer, broker of record named.
- **Candidates worked: 33** (W1 14, W2 14, W3 ~5 NJ firms in ordinance towns). **Cleared the gate: 8. Shipped: 8.**
- Workers cleared 10. **I cut 2 at merge.** Stephen Joseph Properties: the DM seat is unresolved, because the DOS broker of record (Stephen J. Portelli) has no web corroboration, the shipped contact was an associate broker, and the firm has no site. Tungsten Property: the DM appears only on the DOS roster, and the firm also runs SF/LA offices.
- **Cuts (25), by reason:**
  - **Franchise or platform (6):** Madison Estates Sotheby's, Laffey Referral Network (BHHS Laffey affiliate), Revived Residential (Side-partnered team), Legends Realty Group (now Corcoran Legends, 100+ agents), Eastdil Secured and Cresa Global (institutional; skipped up front).
  - **Out of shape (5):** Charney Real Estate (developer arm), Crimmins Realty Referral (Tom Crimmins is about 120 agents), Find Real Estate LLC (multi-state; broker co-owns a ~450-agent firm), ABS Partners (multi-state commercial), Madison Allied (FL operation).
  - **Identity unresolved (4):** Realty Trends Corp (address conflict), Rent Own Sell LLC (web match is a Florida broker), CSA Realty Group (web match is in Texas), Ehomie New York (multi-city platform, no DM).
  - **No phone, no DM, or no site (7):** Home and Hearth of LI, Ashford Homes, Voro NYC (virtual), Mary Jane Pastor Realty, Patricia Forgione Realty Network, Iconic Pros (site 403), Atlantic Real Estate Pros NJ (broker shown only as initials).
  - **NJ, not an agent brokerage or single-source (3):** Stavola Realty (owner/developer), RE/MAX Select (franchise), Critelli Realtors (single-source, 403).
  - **Cut at merge (2):** Stephen Joseph Properties and Tungsten Property, as above.
  - **Duplicate (1):** Ramsay Realtors. The DOS legal name "Eric G Ramsay Jr Associates LLC" passed the stem check. The public name "Ramsay Realtors" caught it, matching the 2026-07-28 TownDesk file.
- **Clear rate: 24% of worked.** 6 of the 8 are `name-only (no signal)` or carry only a soft signal. **Only one lead has a hard dated signal tonight.**

## Top leads (ranked by fit x signal x reachability)
1. **Edna Mashaal Realty LLC** (Great Neck, NY): ranked #1 residential brokerage in Great Neck for 2025, a volume-heavy boutique with no named ops hire. Fit 4 / signal 3 / reach 2.
2. **NextStopNY** (Manhattan; Midtown East and UES storefronts): the founder reports 150+ deals a year, and the firm is actively recruiting agents. Soft signal. Fit 4 / signal 2 / reach 3.
3. **Silversons Realty LLC** (Scarsdale, NY): owner-run since 2005. **Direct cell and personal email are published on the firm site**, the best reachability on the list. Name-only. Fit 4 / signal 1 / reach 4.
4. **Homes By Mara Realty** (Syosset, NY): 40 DOS licensees, founder-run since 2010, published owner email. Name-only. Fit 4 / signal 1 / reach 3.
5. **The Bouklis Group Inc** (Manhattan + Astoria): 113 active Astoria rental listings on the firm site as of 2026-11-02, so the rental book carries a real admin load. Fit 3 / signal 2 / reach 2.
6. **Station Cities** (Manhattan HQ): relocation-heavy brokerage. The careers page says "growing team", and a named Director of Operations holds the HQ ops seat. Single-source DM. Fit 3 / signal 2 / reach 2.
7. **John Savoretti Realty** (Franklin Square + Smithtown, NY): owner-named email and Instagram are published. Name-only. Fit 3 / signal 1 / reach 3.
8. **S.I. Premiere Properties** (Staten Island, NY): 37 DOS licensees across 2 offices. The phone comes from the Staten Island Chamber listing, and there is no firm site. Name-only. Fit 3 / signal 1 / reach 1.

## Signals worth a same-day touch
- **Edna Mashaal Realty**: "Focus on the Great Neck Peninsula: the irrepressible Edna Mashaal", Long Island Press, 2025-12-15 (https://www.longislandpress.com/2025/12/15/focus-on-the-great-neck-peninsula-the-irrepressible-edna-mashaal). It names the firm #1 residential brokerage in Great Neck for 2025. Reach **Edna Mashaal** at **516-504-8884** (main line).
- **Silversons Realty**: no signal, but this is the one dial tonight that reaches the owner directly. Call **Michele Silverman Bedell** at **(914) 906-4376** (direct, published on silversons.com/agents) or email michele@silversons.com.
- **The Bouklis Group**: the rental-book volume (113 active listings, https://www.bouklisgroup.com/, checked 2026-11-02) is the opener. Reach **Tom Bouklis** at **212-402-7855** (main line).

## RE-TOUCH: new NJ ordinances landing on firms already in the pipeline (do not re-source)
W3 confirmed three NJ ordinances adopted since 09-01 by reading the PDFs. Every in-town independent it found is already in the corpus, so the value is a fresh reason to call existing deals:
- **Edison Ord. O.2285-2026, adopted 2026-09-09** (https://ecode360.com/ED0440/laws/LF2815275.pdf): every rental unit must be registered annually by Jan 15 at $10 per unit, with annual inspection, and the landlord's agent is bound. Existing deals: Fox & Foxx Realty (Weingart / Foxx), Legacy Realty Group (Anjum Razi), On Track Realty (Sanjeev Aneja), plus Greater NJ Mortgage (Shailesh Doshi) and Essex Abstracting (Michael Piperato) on the closing side. Bussel Realty is commercial.
- **Roselle Park Ord. 2871, adopted 2026-10-01** (https://ecode360.com/RO0437/laws/LF2845189.pdf): multiple dwellings must post a landlord, managing-agent and 24-hour emergency contact placard, due 90 days after final-adoption publication (**~early January 2027**). Existing deals: FloroStone Realty (Grisela Flores), Premier Homes (George Castro II).
- **Tinton Falls Ord. 2026-1551, adopted 2026-09-01** (https://ecode360.com/TI0772/laws/LF2806212.pdf): rentals under 30 days are banned, and so is advertising them. Existing deal: Priority Search Services (title; Clyde Kopchak). No independent residential brokerage in town cleared.

## Patterns I noticed
- **NY DOS is the only channel that produces net-new names in this lane now, but it produces names, not meetings.** Of 8 shipped, one has a hard dated signal. Owner-run brokerages of 10-45 licensees publish no press, no dated job posts, and almost no LinkedIn. Both NY workers said separately that a real signal for this band needs LinkedIn Jobs or Indeed access the search tools don't give.
- **Westchester and LI owner-operators beat Manhattan on reachability.** Silversons, Homes By Mara and Savoretti publish owner emails, and Silversons publishes a direct cell. Every Manhattan shop published only a main line. Given the GT ledger (unreachable is now the #1 dyno overrule cause, 435 of 840), **the next NY pass should go LI/Westchester first and rank by published-owner-contact before signal.**
- **DOS "independents" hide franchises and multi-state platforms.** 11 of 33 worked were franchise, platform or out-of-shape, and DOS licensee counts under-read multi-state firms (Find Real Estate, Station Cities, Tungsten). Run the website check for franchise marks and other states before any scoring.
- **NJ ordinance channel: the sources work, but the matching firms are mined out.** 250 munis returned 200 with zero 429s (1.2s pacing works). That gave 15 hits, and 3 were real once the PDFs were read. The mis-sells included bamboo again (Dunellen 2026-18), a construction fee schedule and mortgagee vacant-property registries. Every independent in the ordinance towns is already in the corpus. **NJ's yield is now RE-TOUCH, not sourcing.**

## Where I'm uncertain
- **Station Cities** operates in NY, NJ, CT and Chicago across 4 offices. HQ is 135 Madison Ave, so it passes the footprint gate, but the DM (Ben O'Connell, Director of Operations) comes from the firm site only. The DOS broker of record, Pamela Roman, is listed as NJ Principal Broker. Confirm the seat on the call.
- **NextStopNY**'s email is the generic firm inbox (LetsMeet@), not Craig Roth's. Its signal is a 2026-04-09 podcast profile plus an undated careers page, which is soft.
- **S.I. Premiere Properties** has no firm site. Liveness rests on the active DOS licenses plus a Staten Island Chamber listing (member since 2023). The chamber shows two addresses (62 Seguine Ave, 3007 Arthur Kill Rd). An older 718-408-1499 number was found and deliberately not used.
- **Edna Mashaal Realty**: sources put the agent count anywhere from 23 to 50. DOS shows 34 licensees.
- All phones are main lines except Silversons. **No phone was guessed or constructed.** No LinkedIn /in/ URL could be identity-matched for any DM, so `linkedin_url` is blank on all 8, and those go to bosch.
- **Jackson NJ** (landlord registration ord. 2026-26 of 09-08 and a short-term-rental ord. of 09-22) appeared in the 10-26 sweep but has rolled off the eCode360 /laws ledger, so the PDFs could not be read. They are unverified, not dropped.

## Sources

Accessed 2026-11-02. Tiers: **primary** (state regulator directory, official org page, municipal ordinance), **trade** (press), **scraped** (aggregator).

### Primary directories and registries
1. NY DOS Division of Licensing Services, active real-estate licensees, data.ny.gov dataset `yg7h-zjbf` (https://data.ny.gov/resource/yg7h-zjbf.csv), 145,902 rows, grouped by business name. Pool: `areas/auctus/bmw/_pool_1102.json`; script `_pool_1102.py`.
2. eCode360 /laws ledgers, 250 NJ municipalities. Sweep output: `areas/auctus/bmw/_ecode_sweep_1102_out.json`.
3. Edison O.2285-2026: https://ecode360.com/ED0440/laws/LF2815275.pdf
4. Roselle Park Ord. 2871: https://ecode360.com/RO0437/laws/LF2845189.pdf
5. Tinton Falls Ord. 2026-1551: https://ecode360.com/TI0772/laws/LF2806212.pdf

### Firm leadership pages (primary)
1. silversons.com/agents (Michele Silverman Bedell, Broker/Owner, direct phone and email)
2. homesbymara.com (Mara Navaretta, founder)
3. johnsavorettirealty.com (John Savoretti, Broker/Owner; Franklin Square and Smithtown offices)
4. nextstopny.com/contact and /careers (https://www.nextstopny.com/careers/)
5. bouklisgroup.com (https://www.bouklisgroup.com/)
6. stationcities.com/the-station-cities-leadership-team/ and https://stationcities.com/careers

### Trade press / industry confirmations
1. Long Island Press, 2025-12-15, Edna Mashaal profile: https://www.longislandpress.com/2025/12/15/focus-on-the-great-neck-peninsula-the-irrepressible-edna-mashaal
2. Talking Manhattan podcast, 2026-04-09, Craig Roth / NextStopNY: https://podcastaddict.com/talking-manhattan/episode/221260736
3. Staten Island Chamber of Commerce member listing (S.I. Premiere Properties, Gregory Diaz)

### Scraped (aggregators, corroboration only)
1. Long Island Board of REALTORS / OneKey MLS agent pages (Mashaal phone, Navaretta profile)
2. RateMyAgent, Homes.com, LoopNet, CityRealty, licensee.io (volume and title corroboration)

### Notes on data hygiene
- StreetEasy, Traded and RateMyAgent returned 403 to WebFetch on several pages, which is part of why NYC phones are main lines.
- The corpus stem check missed one DOS-legal-name vs public-name pair (Ramsay). Every shipped lead was re-checked under both its legal and public names (13 variants, all net-new), plus a DM-surname grep across all bmw CSVs and deals.json (no collisions).
- Worker CSVs: `runtime/bmw-nightly/re-1102-w1.csv`, `re-1102-w2.csv`, `re-1102-w3.csv` (W3 header only). Merge: `runtime/bmw-nightly/re_merge_1102.py`.
