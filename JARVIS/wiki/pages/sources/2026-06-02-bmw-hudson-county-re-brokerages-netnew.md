---
title: BMW — Hudson County RE brokerages (geo-strict net-new sweep: 1 shipped, saturation signal)
type: source
created: 2026-06-02
last_updated: 2026-06-02
sources: []
raw: raw/agents/bmw/2026-06-02-hudson-county-re-brokerages-netnew.md
source_id: 2026-06-02-bmw-hudson-county-re-brokerages-netnew
author: bmw (Auctus lead-gen agent)
published: 2026-06-02
tags: [auctus, real-estate, lead-gen, hudson-county, broker-back-office, saturation]
status: mature
---

# BMW — Hudson County RE brokerages (geo-strict net-new sweep)

Seventh Hudson run. Requested an open-ended pre-qualified brokerage list under a **hard in-county geo gate** (physical office inside the 12 Hudson municipalities; any cross-line HQ an automatic cut). **Delivered 1 net-new firm.** The headline output is not the lead — it's the saturation signal: after six prior runs (400+ companies shipped), a geo-cold sweep now returns almost entirely duplicates. The marginal yield of another geo pass is ~1 lead.

## Key claims

- **load-bearing** — **Hudson County is mined out for the brokerage segment.** Six prior runs (2026-05-20 → 2026-05-26) shipped 400+ firms across the franchise rosters, the RMLS-NJ FindOffice independent sweep (~140 shops), commercial brokers, and title/mortgage adjacencies. A 7th geo-only pass returned ~14 candidates → 1 cleared → 1 shipped; the dominant cut reason was duplication. **Stop re-running the Hudson geo gate cold.** Next pass should be tech-stack cohort or out-of-county, not geography. (source: 2026-06-02-bmw-hudson-county-re-brokerages-netnew)
- **load-bearing** — **Consolidation is live in Hudson.** [[prime-real-estate-group]] (Hoboken, ~60 agents, founder Jesse Halliburton / managing broker Marco Tartaglia) was **acquired by Coldwell Banker Realty in Sept 2025** and folded under the CB banner (Anywhere IR press release; HousingWire). Combined with the Corcoran SS / Liberty merger logged in the 5/21 run, the **independent mid-tier in Hudson is contracting** — which both shortens the runway to sell ops-automation to independents and sharpens the pitch ("automate before you're forced to standardize on a franchise platform"). This is a [[nar-settlement]]-adjacent structural signal, not a lead. (source: 2026-06-02-bmw-hudson-county-re-brokerages-netnew)
- **The Liberty Board of Realtors agent directory is machine-enumerable** — `libertyboardofrealtors.com/NET/Agents/Agent.aspx?id=N`, sequential integer IDs, each with office + phone. That's a canonical per-agent roster worth a **structured pull on a tech-cohort pass**, not another geo pass. The public `.org/private/FindAffiliate/ListOfAffiliates.asp` page is affiliates/vendors only (appraisers, valuation, title) — not the broker roster; don't mistake it.
- **NJDOBI/NJREC has no bulk county export** — only the per-name JSP search (`www-dobi.nj.gov/DOBI_LicSearch/recSearch.jsp`). It verifies a known name's license/liveness; it does **not** enumerate a county. For roster-building, **Liberty Board + RMLS-NJ FindOffice remain the canonical primary sources**; NJDOBI is the per-name liveness/BoR-confirmation tool.

## The one shipped lead

- **Harrison Realty** (111 Frank E Rodgers Blvd N, Harrison 07029) — independent residential brokerage, ~5 agents, operating since 1993, active NJMLS member (officeid 1409), office line **973-484-8100**. Net-new — not in any prior Hudson run. Ops-heavy small shop = textbook [[broker-back-office-bundle]] fit. Ships `(no DM identified)` + main line: no Broker of Record confirmed across two sources (Anthony Marino and Vilma Doran are both Sales Associates). **fit 4 / signal 1 / reach 2.** No dated buying trigger — it's a name, not a meeting; ranks last by definition. A 30-second NJDOBI search on "Harrison Realty" would return the BoR name to ask for before dialing. BMW did not fabricate a BoR.

## Verification funnel (the honest output)

~14 sourced → 1 cleared → 1 shipped. Cut breakdown:
- **6+ duplicates** of prior Hudson runs (Exit On The Hudson, Property Shop, Weichert Bayonne, Mid-Realty, Coccia, C21 Semiao, etc. — all shipped 5/20–5/26).
- **1 entity-collision dup** — Integrated Real Estate & Management LLC (Batista; "Droyers Point" is a marketing brand, not a separate brokerage; already shipped 5/26).
- **1 liveness fail** — PRIME Real Estate Group (acquired by Coldwell Banker, Sept 2025).
- **1 geo fail** — Cooper & Cooper (Manhattan HQ, 1 Penn Plaza — across both county and state line).
- **1 no-phone/no-DM** — Bautista Real Estate Ventures LLC (Union City; real entity, no published phone, no resolvable broker — parked, not dead; never pattern-guess a number).
- **3+ wrong-shape** — Liberty Board "affiliates" turned out to be appraisers/valuation/vendors, several out-of-county.

## Connections

- [[auctus-systems-and-ops]] — the venture this list feeds (mandatory venture link, §7a)
- [[hudson-county-real-estate]] — the sub-vertical this list serves; this run closes the Hudson-geo chapter of it
- [[broker-back-office-bundle]] — the W2 pitch the one shipped lead (Harrison Realty) fits
- [[prime-real-estate-group]] — the consolidation signal (acquired by Coldwell Banker, Sept 2025)
- [[nar-settlement]] — the regulatory backdrop driving the independent-tier consolidation
- Extends/dedupes against: [[2026-05-26-bmw-hudson-county-re-brokerages-200]], [[2026-05-22-bmw-hudson-county-re-brokers-full]], [[2026-05-21-bmw-hudson-county-real-estate-call-ready]] (all prior Hudson runs)

## Next-pass actions (flagged by the agent)

1. **Stop geo-cold Hudson sweeps.** Marginal yield is ~1 net-new/run.
2. **Switch axis to tech-stack cohort** — structured pull of the enumerable Liberty Board agent directory (`Agent.aspx?id=N`), sort by CRM/transaction stack (Lofty / dotloop / Skyslope / kvCORE), build the integration once.
3. **Or expand out-of-county** — Bergen/Essex, where the 5/26 run already proved title/mortgage have high named-DM density.
4. **Confirm Harrison Realty's BoR** via NJDOBI per-name search before any dial.
