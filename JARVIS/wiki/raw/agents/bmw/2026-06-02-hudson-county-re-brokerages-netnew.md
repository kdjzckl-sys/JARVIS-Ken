---
agent: bmw
query: Hudson County NJ real estate brokerages — strict in-county geo gate; net-new vs all prior Hudson runs
date: 2026-06-02
industry: Real Estate
sub_segment: Residential/local brokerages, owner-operator + small franchise offices
geo: Hudson County, NJ (Jersey City, Hoboken, Bayonne, Union City, West New York, North Bergen, Weehawken, Secaucus, Kearny, Harrison, Guttenberg, East Newark) — STRICT, physical in-county office required
size_band: flex-down per brokerage rule — 5–60 agents, ops-heavy, judged on deal volume not revenue band
pitch: AI infrastructure for brokerage ops drag (lead intake/routing, transaction coordination, listing/marketing ops, agent onboarding) — SMB ops-automation, ~$8K–$40K build + retainer
leads_delivered: 1
top_signal: SEGMENT SATURATION — after six prior Hudson runs (400+ companies), the in-county brokerage universe is functionally exhausted; the only ship-ready net-new entity (Harrison Realty) is name-only/no-signal. The real signal is upstream: stop re-running Hudson geo and switch to tech-stack-cohort or out-of-county passes.
csv: 2026-06-02-hudson-county-re-brokerages-netnew.csv
---

# Hudson County RE brokerages lead list: net-new sweep (geo-strict)

## Scope
- **Industry / sub-segment:** Real estate brokerages — owner-operator independents + small franchise offices, residential-led.
- **Geo:** Hudson County, NJ. **Hard in-county gate** — physical office inside the 12 municipalities. Any firm HQ'd across the county line (Bergen, Essex, Newark-proper, NYC) is an automatic cut even if it lists Hudson agents.
- **Size band:** Flexed down per the brokerage rule — judged on ops-heaviness and deal volume, not the $5M–$250M default. 5–60 agents in scope.
- **DM title family:** Broker/Owner, Managing Broker, Designated Broker, Broker of Record, Principal, Team Lead, Director of Operations, Office Manager.
- **Pitch framing:** Brokerage ops drag — lead intake/routing, transaction coordination, listing/marketing ops, agent onboarding.
- **Requested vs delivered:** Open-ended ("ship only what clears the gate, do not pad"). **Delivered: 1.** This is the honest output, not a shortfall to apologize for — see the funnel.

## Verification funnel
- **Candidates surfaced this run: ~14.** Disposition:
  - **Cleared the gate and shipped: 1** — Harrison Realty (Harrison).
  - **Cut — DUPLICATE of prior Hudson runs (largest bucket): 6+** — Exit On The Hudson, The Property Shop, Weichert Bayonne, Mid-Realty, Coccia/Kwapniewski, C21 Semiao, Exit Elite (Harrison), Victory Linked, Great Realty, Karen DeMarco, Madison Adams, American Foreclosures Network, Realty Collective, Del Forno, Sutherlin, C21 Viewpoint, Bussel Realty, RE/MAX Select Secaucus, Boutique Realty — all already shipped across the 5/20, 5/21, 5/22, 5/26 runs.
  - **Cut — DUPLICATE (entity collision): 1** — *Integrated Real Estate & Management, LLC* (Maria Batista / John Batista; "Droyers Point Sales & Rentals" is a marketing brand, not a separate brokerage; office line 201-369-0099, 120 Mallory Ave JC). Already shipped 2026-05-26. Maria + John Batista share that office — same legal entity.
  - **Cut — LIVENESS FAIL (acquired/absorbed): 1** — *PRIME Real Estate Group* (Hoboken, 98 Park Ave, ~60 agents, founder Jesse Halliburton / managing broker Marco Tartaglia). **Acquired by Coldwell Banker Realty, Sept 2025** and folded under the CB banner [Anywhere IR press release]. Gate check 6 = automatic cut. (CB Hoboken already in prior lists.)
  - **Cut — GEO FAIL: 1** — *Cooper & Cooper Real Estate* (surfaced in a WNY agent search). HQ 1 Penn Plaza, Fl 53, Manhattan NY. Across the county AND state line. Automatic geo cut.
  - **Cut — NO VERIFIABLE PHONE + NO NAMED DM: 1** — *Bautista Real Estate Ventures LLC* (1214 Bergenline Ave, Union City). Real entity (D&B), but no published phone and no resolvable named broker — fails gate checks 1 and 3. Never pattern-guess a number. Cut, not shipped-with-a-fabricated-number.
  - **Cut — WRONG SHAPE (appraisers/vendors, not brokerages): 3+** — Liberty Board "affiliates" directory turned out to be appraisal/valuation/vendor members (Cole Moskal–North Bergen, Smart Value Solutions–Union City, Stack Coolahan & Stack–Hoboken, Realty Works/Marc Roberts–JC). Not brokerages in the target shape; several also out-of-county. Cut.
- **Net result: 14 sourced → 1 cleared → 1 shipped.** The dominant cut reason is **duplication** — the segment has been swept six times. This is a saturation signal, not a sourcing failure.

## Top leads (ranked by fit x signal x reachability)
1. **Harrison Realty** (Harrison, NJ) — Independent residential brokerage at 111 Frank E Rodgers Blvd N, Harrison 07029; ~5 agents; operating since 1993; active NJMLS member (office line 973-484-8100). **Net-new — not in any prior Hudson run.** Ops-heavy small shop = textbook fit. **No named Broker of Record could be confirmed across two sources** (Anthony Marino and Vilma Doran are Sales Associates, not the BoR) — ships `(no DM identified)` with the firm main line, honest per the gate. — **fit 4 / signal 1 / reach 2**

## Signals worth a same-day touch
- **None this run.** The single shipped lead is `name-only (no signal)` — it ranks last by definition. There is no dated buying trigger (no funding, no exec change, no job posting naming the ops pain) attached to Harrison Realty. It is a name, not a meeting. Do not lead Kenneth's same-day dials with it.
- **The real same-day signal is upstream and segment-level:** the Coldwell Banker → PRIME acquisition (Sept 2025) is a *consolidation* signal for Hudson — it removes a ~60-agent independent from the board and proves the small-independent tier is getting rolled up. That's a Mercedes/compass note, not a lead.

## Patterns I noticed
- **Hudson County is mined out for this segment.** Six prior runs (2026-05-20 → 2026-06-02) shipped 400+ companies: the franchise rosters (Compass/CB/KW/Corcoran/RE/MAX/C21/EXIT), the RMLS-NJ FindOffice independent sweep (~140 shops), the commercial brokers, and the title/mortgage/PM adjacencies. A 7th geo-only pass returns almost entirely duplicates. **Recommendation: stop re-running the Hudson geo gate cold.** The marginal net-new yield is ~1 lead per full run now.
- **Consolidation is live.** PRIME (60 agents) absorbed by Coldwell Banker, Sept 2025. Combined with the Corcoran/Liberty/SS Liberty mergers logged in the 5/21 run, the independent mid-tier in Hudson is contracting. The window to sell ops-automation to *independents* is closing as they get acquired into franchise tech stacks — which both shortens the runway and sharpens the pitch ("automate before you're forced to standardize on a franchise platform").
- **The Liberty Board of Realtors agent directory is machine-enumerable** (`libertyboardofrealtors.com/NET/Agents/Agent.aspx?id=N`, sequential integer IDs). That's a canonical per-agent roster with office + phone — worth a structured pull on a *tech-cohort* pass, not another geo pass. The public-facing `.org/private/FindAffiliate/ListOfAffiliates.asp` page is affiliates/vendors only, not brokerages — don't mistake it for the broker roster.
- **NJDOBI/NJREC has no bulk county export** — only the per-name JSP search (`www-dobi.nj.gov/DOBI_LicSearch/recSearch.jsp`). It verifies a known name's license/liveness; it does not enumerate a county. For roster-building, Liberty Board + RMLS-NJ FindOffice remain the canonical primary sources.

## Where I'm uncertain
- **Harrison Realty's Broker of Record is unconfirmed.** Two named people surfaced (Anthony Marino, Vilma Doran) but both present as Sales Associates, not the BoR. Before Kenneth calls, a 30-second NJDOBI licensee search on "Harrison Realty" (officeid 1409 on NJMLS) would return the BoR name to ask for by name. I did not fabricate one.
- **Bautista Real Estate Ventures** is a real Union City entity but I could not find a published phone or resolvable broker — it's parked, not dead. If a future run finds a number + named DM, it's a clean net-new add.
- I did **not** re-walk every franchise office in the smaller municipalities (Guttenberg/East Newark/Weehawken) agent-by-agent — prior runs already enumerated those at the producer level. Re-doing it would have produced duplicates, which the no-pad rule forbids.

## Sources

Accessed 2026-06-02. Tiers: **primary** (state regulator, official org/MLS, leadership page), **trade** (industry press/IR release), **scraped** (third-party aggregator).

### Primary directories and registries
1. NJDOBI / NJ Real Estate Commission licensee search (per-name only, no bulk export) — https://www-dobi.nj.gov/DOBI_LicSearch/recSearch.jsp
2. Liberty Board of Realtors (Hudson County local association) — https://www.libertyboardofrealtors.com/ ; affiliate (vendor) directory https://www.libertyboardofrealtors.org/private/FindAffiliate/ListOfAffiliates.asp ; enumerable agent directory pattern https://www.libertyboardofrealtors.com/NET/Agents/Agent.aspx?id=N
3. NJMLS office search — Harrison Realty officeid 1409 — https://www.njmls.com/members/index.cfm?action=dsp.results&officeid=1409&officename=HARRISON+REALTY
4. RMLS-NJ (Hudson County MLS) FindOffice — https://www.rmlsnj.com/FindOffice (canonical independent roster; already swept 2026-05-26)

### Brokerage leadership / contact pages (primary)
1. Harrison Realty — https://harrisonrealtynj.com/ (agents page; office 111 Frank E Rodgers Blvd N, Harrison 07029)
2. Integrated Real Estate & Management / Droyers Point (Batista) — https://www.droyerspoint.com/ourcompany.html (DUP — confirms entity = prior-run lead)
3. PRIME Real Estate Group — https://www.primereg.com/ (now operating under Coldwell Banker)

### Trade press / industry confirmations
1. Anywhere Real Estate IR — "Coldwell Banker Realty acquires PRIME Real Estate Group, expanding presence in Hudson County" (Sept 2025) — https://ir.anywhere.re/news/news-details/2025/COLDWELL-BANKER-REALTY-ACQUIRES-PRIME-REAL-ESTATE-GROUP-EXPANDING-PRESENCE-IN-HUDSON-COUNTY-2025-iFigdPlFLL/default.aspx
2. HousingWire — "Coldwell Banker Realty acquires Prime Real Estate Group" — https://www.housingwire.com/articles/coldwell-banker-realty-acquires-prime-real-estate-group/

### Scraped (aggregators, for liveness/address corroboration)
1. Yelp — Harrison Realty, 111 Frank E Rodgers Blvd N — https://www.yelp.com/biz/harrison-realty-harrison
2. Chamber of Commerce dir. — Harrison Realty (973-484-8100) — listing returned HTTP 403 on fetch; phone corroborated via search snippet + Yelp + NJMLS
3. D&B — Bautista Real Estate Ventures LLC, 1214 Bergenline Ave, Union City — https://www.dnb.com/business-directory/company-profiles.bautista_real_estate_ventures_llc.8b5d1b5104af4315720aba5cfdedc7f3.html
4. Rivirtual — Vilma Doran (Harrison Realty, agent, 973-484-8100) — https://rivirtual.com/agents-public-profile/vilma-doran-539108-Harrison

### Notes on data hygiene
- chamberofcommerce.com and realty.com both returned **HTTP 403** to WebFetch; Harrison Realty's address/phone corroborated across Yelp + NJMLS + search snippets instead.
- **Entity-collision resolved:** "Maria Batista / Droyers Point" and "John Batista / Integrated Real Estate & Management" are the same brokerage (shared office line 201-369-0099, 120 Mallory Ave JC) — already shipped 2026-05-26 as "Integrated Real Estate and Management LLC." Cut as duplicate.
- **Liveness correction:** PRIME Real Estate Group is no longer an independent — Coldwell Banker absorbed it Sept 2025. Cut.
- **Geo correction:** Cooper & Cooper is Manhattan-HQ'd (1 Penn Plaza), not a WNY brokerage despite appearing in a West New York agent search. Cut.
