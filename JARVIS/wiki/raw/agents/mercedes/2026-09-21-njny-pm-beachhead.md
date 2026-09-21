---
agent: mercedes
query: Residential property management (NJ/NY, 5-49 staff) — BEACHHEAD ENTRY pass. Find the free public file that names principal + phone, the reachable sub-segment, the post-rent-control cold open, and whether the budget line is contested.
date: 2026-09-21
industry: Residential property management (NAICS 531311), NJ + NY
sub_segment: Fee managers and managing agents of record, 5-49 staff / ~10-99 buildings, NYC five boroughs + NJ Hudson-Essex-Bergen corridor
---

VERIFY: three claims carry this brief. (1) **The NYC HPD file is the PM analogue of the DOBI title registry — with one defect: it has no phone and no email.** It names 34,469 distinct managing-agent firms and 306 in-band firms with a *current* registration, free, primary, API-reachable from this box, 296 of them net-new to the Auctus pipeline — but the contact block is name + business street address only [1][2]. (2) **As of 2026-09-21, 180,251 of 203,811 NYC multiple dwellings (88%) carry an expired HPD registration, and 49,561 have been expired more than a year** [2]. MDL §325 bars rent recovery while unregistered [7]. The 88% is inflated by the normal post-Sept-1 renewal backlog; the 49,561 is not, and that is the number to quote. (3) **The AI budget line in PM is contested by the PMS itself, not by point tools** — Buildium bundles an AI Assistant at the $62/mo Essential tier and a full "AI Workforce" at the $400/mo Premium tier [9]; AppFolio gates Realm-X Flows at Plus [8]. That is a *harder* competitive read than the 06-22 brief had.

Prior work this run carries forward rather than re-derives: [[2026-06-22-property-management]] (rev. 2026-07-28; 14 gaps, 57 BMW-verified accounts, RentRoll Guard wedge), [[2026-09-12-title-beachhead]] (ranked PM #1 and stopped at the ranking), [[2026-07-28-resi-brokerage-fresh-geo]].

# NJ/NY residential property management: the entry file exists, it is in New York, and it has no phone number

## Restate

This is an **entry pass**, not a gap re-scan. The 2026-09-12 beachhead brief ranked NJ/NY residential PM the #1 entry market for Auctus — 2,046 establishments in the 5-49 staff band across both states, 5.6× title's 363, with no NPI, no escrow trust account and no 16 CFR 314.4(f) vendor-assessment paper for a solo to clear [5] — and then named no firms. Four questions were put to this run: where is the free public file naming principal and phone; which sub-segment a solo with one independent-brokerage reference can actually reach; what the cold open is now that East Orange's September 1 rent-roll date has passed; and whether an incumbent PM platform contests the budget line the way an MSP contests title.

**Scope.** Residential fee managers and managing agents of record, roughly 10-99 buildings under management (the observable proxy for the 5-49 staff band), NYC five boroughs plus the NJ Hudson-Essex-Bergen corridor. In: small/mid multifamily, co-op and condo managing agents, mixed SFR-plus-small-multi fee managers. Out: enterprise multifamily (EliseAI, RealPage, Yardi own it), sub-50-unit owner-operators with no budget, pure-CRE asset management.

**The honest headline.** The file Kenneth wants exists and it is a **two-file join, both free, both primary, both reachable from this box** — but it is a *New York City* file, not a New Jersey one, and it does not carry a phone number. NJ does not publish a bulk equivalent at any level of government. If the beachhead is defined by "where can I get a named principal for free," the beachhead is **New York City, not New Jersey** — which is the opposite of where every prior Auctus PM brief pointed, and it is the single most consequential finding here.

**The adjacent segments a gap extends to.** Every compliance-calendar gap below extends cleanly to NYC co-op/condo boards and to third-party affordable-housing managers; the maintenance and leasing gaps extend to NJ/NY small-multifamily owner-operators outside the fee-management trade.

---

## The four steer questions, answered

### (1) The free public file: NYC HPD, joined to NY DOS. No phone.

**Answer: yes for New York City, no for New Jersey.** The PM analogue of the DOBI Daniel's Law registry is a join of two free primary files:

| File | ID / host | What it gives | What it does not |
|---|---|---|---|
| **NYC HPD Registration Contacts** | `feu5-w2e2`, data.cityofnewyork.us (Socrata) [1] | 161,136 rows typed `Agent` (the managing agent of record); 34,469 distinct firm names; first + last name of the human contact; business house number, street, city, state, zip | **No phone. No email.** |
| **NYC Multiple Dwelling Registrations** | `tesw-yqqr`, same host [2] | 203,811 distinct buildings, one current row each; `registrationid` (the join key), boro, zip, block/lot/BIN, `lastregistrationdate`, `registrationenddate` | no owner contact directly |
| **NY DOS licensee file** | `yg7h-zjbf`, data.ny.gov [3] | the **corporate broker** — the licensed principal who legally signs — plus associate brokers, business address, licence number and expiry | **No phone. No email.** |

The DOS file matters because it closes the "who signs" question the HPD file leaves half-open. Worked example, verified live this run: HPD names **GATEWAY ARMS REALTY CORP, agent contact ROBERT FITZSIMMONS, Staten Island, 42 buildings, 34 currently registered** [1][2]; the DOS file returns `FITZSIMMONS ROBERT J JR — CORPORATE BROKER — licence expires 2027-07-11`, alongside two associate brokers [3]. Same for Wavecrest: HPD gives agent contact Christina Pimentel across 83 buildings; DOS gives `CAMERATA JOSEPH M — CORPORATE BROKER` [1][3]. **The join upgrades a staff contact into the signer.**

**Critical host note.** `data.ny.gov` is the Socrata open-data host and returned clean JSON on every call this run. It is **not** `appsext.dos.ny.gov`, the licence *search* front-end that the 2026-09-21 BMW note recorded as Imperva-blocked from this box [26]. The structural NY footprint cap that note describes does **not** apply here — the data is available through the open-data API even though the search UI is blocked. That is a live correction to a standing constraint.

**Size banding, computed from the join** [1][2]:

| Buildings under agency | Firms (corp-named) |
|---|---|
| 1 | 28,701 |
| 2-4 | 3,856 |
| 5-9 | 891 |
| **10-24** | **612** |
| **25-49** | **245** |
| **50-99** | **98** |
| 100-249 | 48 |
| 250+ | 18 |

**940 corporate-named firms sit in the 10-99 building band**, plus 1,487 individually-named agents in the same range. Of the 940, **306 have filed at least one registration for the current 2026-27 cycle** — i.e. they are demonstrably active and demonstrably filing. Name-normalised against `deals.json`, **only 10 of those 306 are already in the Auctus pipeline. 296 are net-new, each with a named human.** [1][2][25]

**The defect, stated plainly: neither file carries a phone or an email.** This is the one place the PM file is worse than the DOBI title registry, which shipped 136 emails and 135 phones [5]. But it changes the shape of the 23-of-25 blocked-email defect rather than solving it: the hard problem in that defect was never "find a phone for a known firm," it was "find a named human at an unknown firm." HPD + DOS solves the naming problem at zero marginal cost for ~300 in-band NYC firms, and leaves a **single-field enrichment** — firm name + named principal + street address + zip → phone — which is the cheapest possible input to the bosch/bmw lane. (inference) Expect materially higher hit rates than the current lane produces from a firm name alone.

**New Jersey: no bulk file exists. Say it plainly.**

- **NJ DCA Bureau of Housing Inspection** registers every hotel and multiple dwelling of 3+ units and its registration form *does* require the managing agent's name and address [11]. The public surface is a **per-property lookup** on the DCA Service Portal — searchable by registration number, block and lot, or street address and municipality [12][13]. There is no bulk export, no API, and no feature service; the datahub "Housing Inspection Database" entry is a document pointing back at the lookup portal, not a downloadable layer [12].
- **Landlord registration under N.J.S.A. 46:8-28** legally requires the managing agent's name, address **and telephone number**, plus an emergency contact [14]. For 1-2 unit non-owner-occupied dwellings it is filed with the **municipal clerk** — 564 separate offices — and for 3+ units with DCA. The phone number Kenneth wants is statutorily collected and is not published anywhere in bulk.
- **Rent-control registration** is worse: ~113-128 NJ municipalities, each with its own ordinance, form, deadline and portal (Jersey City has moved to a Tyler portal; New Brunswick mails paper) [15][16][17]. No centralised registry.
- **Best available NJ substitutes**, in order: (a) the 672 HPD `Agent` rows with an NJ business address — small, but they are NJ firms with named principals already in the file [1]; (b) county clerk / municipal rent-leveling board OPRA requests, one town at a time; (c) the CAI-NJ chapter management-company directory for the condo/HOA sub-segment (trade tier, free, carries phones — unverified field coverage this run).

### (2) The reachable sub-segment: NYC managing agents of record, 10-99 buildings. Not SFR-scatter, not HOA-first.

Three filters, applied in order:

- **Enumerable.** Only the managing-agent-of-record population is enumerated for free with a named human. SFR-scatter portfolios do not appear in HPD at all (1-2 unit buildings are not multiple dwellings), and NJ HOA/condo managers appear in no free government file. That alone eliminates SFR-scatter as a *cold* segment — it can only be worked off purchased lists, which is what the current pipeline already does badly.
- **Budget.** The 10-99 building band maps to roughly 200-2,000 units, which is the band where a $1,750-2,500/mo retainer is a real line item and where AppFolio will actually sell (50-unit minimum) [8].
- **Reference transfer.** Kenneth's one close is **Stanton Company REALTORS — an independent residential brokerage in Essex County, independent since 1922, $3,000** [25]. That reference travels to firms that think of themselves as *brokerages that also manage*, and it travels badly to the CAI / community-association world, which is a separate trade with its own credentialing (AMS, PCAM) and its own vendor gatekeeping. The DOS join makes the transferable segment identifiable: **an HPD in-band firm whose principal appears in the DOS licensee file as a corporate broker is, definitionally, a brokerage that manages** — Gateway Arms and Wavecrest both are [3].

**Verdict: lead with NYC managing agents of record, 10-99 buildings, whose principal appears in the DOS licensee file as a corporate broker.** Co-op/condo is the *expansion*, not the entry — those firms sit in the same HPD file and can be worked once there is a PM reference, not a brokerage one. Multifamily 50-2,000 units is the same population described in unit terms; the building count is the better filter because it is the observable one.

### (3) The cold open, now that September 1 has passed: the January annual-notice cycle, opened in Q4 by the December bed-bug filing.

East Orange's September 1 rent-roll date is spent for 2026 and the next one is eleven months out. Three dated triggers replace it, and all three are NYC:

**The lead: the annual notice cycle.** NYC owners of multiple dwellings must **deliver** the lead-based-paint and window-guard annual inquiry to every unit **between January 1 and January 16**, plus a separate annual stove-knob-cover availability notice [18][19][20]. Occupants must **return** completed notices by **February 15**. Where a notice is not returned, **the owner must physically inspect the unit before March 1** to determine whether a child under 11 (window guards) or under 6 (lead) resides there, and whether approved guards are installed [20][21]. For a firm holding 40 buildings at ~20 units, a 40% non-return rate is **~320 mandatory physical inspections inside a two-week window**, on top of 800 outbound notices and 800 returns to reconcile. That is a distribute → track → escalate → inspect → document workflow with a statutory clock and a violation at the end of it, and I found no vendor selling it as a tracked cycle [18][19][20][21].

**The Q4 door-opener: the Annual Bed Bug Report.** Every NYC multiple dwelling must file electronically with HPD **between December 1 and December 31**, covering the November 1 - October 31 reporting period; failure to file timely is a violation, and the receipt must then be served with every new lease and renewal or posted in the building [18][22]. It is free to file and takes five fields — **per building**. A 40-building agent does it 40 times in December. **This one is contested**: BedbugOps sells exactly this, priced per building [23]. Use it as the reason for the call in Q4, not as the product.

**The hardest lever: registration currency and MDL §325.** As of 2026-09-21, **23,560 of 203,811 NYC multiple dwellings carry a registration valid past September 1, 2026; 130,690 last registered for the cycle that ended September 1, 2026; and 49,561 have been expired since September 1, 2025 or earlier** [2]. The 130,690 is mostly the normal renewal backlog twenty days after the deadline and should not be quoted as delinquency. **The 49,561 should.** Multiple Dwelling Law §325 provides that in a city over one million requiring registration, "no rent shall be recovered by the owner of a multiple dwelling who fails to comply with such registration requirements until he complies" [7]; HPD adds that an unregistered building cannot certify violations, cannot request a Code Violation Dismissal, and cannot commence a nonpayment proceeding [6][7]. The case law reads this as a stay on rent recovery rather than a permanent dismissal [7] — still, the money stops until the filing lands. The join in item (1) produces, per firm, the exact list of buildings where that is true: **2,635 buildings more than a year expired sit under firms in the 5-99 band** [1][2].

That is the opening line. Not "do you use AI." It is: *"Nine of the buildings you are the registered managing agent on have had no valid HPD registration since 2024. On those nine you cannot bring a nonpayment case and you cannot certify a violation. Here is the list."*

### (4) Is the budget line contested? Yes — by the PMS, and more aggressively than the 06-22 brief knew.

The 06-22 brief found the *front-desk* tier contested by point tools and treated the platform layer as neutral. That has changed. **The incumbent PMS now bundles AI into the base subscription**, which means "AI" is a line item the buyer believes they already pay for:

| Vendor | Entry price | Where AI sits | Where the API sits |
|---|---|---|---|
| **Buildium** (RealPage) | Essential **$62/mo** | "Basic Communications & Buildium's AI Assistant" at **Essential**; "AI-enhanced Communications" at Growth **$192/mo**; "Full AI and Automations suite" + Lumina AI Workforce + AI Bill Scan at Premium **$400/mo** [9] | Open API **Premium only** [9] |
| **AppFolio** | Core (quote; 50-unit minimum, minimum spend) | **Realm-X Flows at Plus**, not Core; Core explicitly excludes workflow automation and API [8] | read-only at **Plus**, read/write at **Max** [8] |
| **Propertyware** (RealPage) | — | same corporate parent as Buildium | — |
| **Super** | **$415/mo** inbound (1,000 min), $150/mo outbound, $515/mo both [10] | the whole product | PMS integrations included |

AppFolio did $950.8M of revenue in FY2025 against $794.2M in FY2024 — a 19.7% year on a company whose entire pitch is now AI-first [4]. This is a well-capitalised incumbent moving into the same sentence Auctus uses.

**So what.** Two consequences, and they set the wedge. First, **do not sell "an AI assistant" into a Buildium or AppFolio shop** — the buyer will answer that their software already has one, and at the Essential tier they are not wrong. Second, and more usefully: **every one of those AI features is gated behind a tier the target cannot reach, and the same tier gates the API.** A 10-99 building firm on Buildium Essential at $62/mo is paying for a product whose automation and whose data access both live at $400/mo. The 06-22 brief's Gap 11 ("Bridge") was right and is now *more* right: the entry tier is deliberately built to not let the customer read their own data. That is the structural opening, and it is not a feature fight.

---

## Top gaps (ranked, all buckets)

Gaps 3-6 and 10-17 are carried forward from [[2026-06-22-property-management]] rev. 2026-07-28 and are **not re-derived here**; the *Changed* note is what this run adds. Gaps 1, 2 and 8 are new.

| # | Gap (workflow → buyer title) | Bucket | Pain (1-5) |
|---|---|---|---|
| 1 | **NYC annual notice cycle** *(new)* — the compliance admin / principal today mails lead-paint, window-guard and stove-knob annual inquiries to every unit Jan 1-16, chases returns to Feb 15, then must **physically inspect every non-returning unit before March 1** [18][19][20][21]. At 40 buildings × 20 units and a 40% non-return rate that is ~320 forced inspections in a fortnight. No vendor found selling the tracked cycle. AI runs the distribution, reconciles returns per unit, generates the inspection worklist and the evidence file. | Tooling MISSING | 5 |
| 2 | **HPD registration currency / §325 rent-bar watch** *(new)* — the principal today does not know which of his buildings has lapsed; **49,561 NYC multiple dwellings are >1 year expired, 2,635 of them under 5-99-band firms** [2]. MDL §325 bars rent recovery until compliance, and HPD blocks violation certification, CVD requests and nonpayment filings [6][7]. AI watches the public registration file per portfolio, alerts before `registrationenddate`, and produces the renewal packet. | Tooling MISSING | 5 |
| 3 | **After-hours leasing inquiry capture** — leasing manager loses 60.8% of inbound calls (170,825-call sample); 62% of inquiries arrive outside 9-5; 5-min responders convert 21× better [24]. *Changed: still contested — Super confirmed at $415/mo this run [10].* | Make-more | 5 |
| 4 | **Maintenance triage & emergency dispatch** — on-call coordinator pays $175-470/mo for an answering service that pages them anyway; triage cuts unnecessary after-hours dispatch 30-50% [24]. *Changed: unchanged; Property Meld / Vendoroo still contest.* | Save-time | 5 |
| 5 | **Owner statement + reconciliation prep** — bookkeeper runs 14-day closes with trust recs 2-3 weeks behind; a 120-unit shop pays $4,200/mo for FT bookkeeping [24]. *Changed: Buildium gates Open API to Premium $400/mo, so on Essential/Growth this is export-parsing, not integration [9].* | Save-time | 5 |
| 6 | **Application fraud / income verification** — 93.3% of operators saw fraud in 12 months, 84.3% fabricated income docs, 23.8% of eviction filings trace to fraudulent applications, mean $4.2M written off [24]. *Changed: unchanged.* | Save-time | 5 |
| 7 | **NJ multi-town rent-registration calendar (RentRoll Guard)** — principal tracks each municipality's form, cap formula and date by hand across ~113-128 ordinances [15]. *Changed: the East Orange Sept 1 key has **expired**; live replacements are **Bayonne annual tenant registration, December 1** [16] and **Hoboken, June 30** [17]. Downgraded 5→4: the trigger survives but **NJ publishes no file to work it against**, so this gap can only be sold into accounts already in hand.* | Tooling MISSING | 4 |
| 8 | **NYC Annual Bed Bug Report bulk filing** *(new)* — the compliance admin files electronically with HPD **per building, Dec 1-31**, covering Nov 1-Oct 31; late = violation; receipt must then be served with every lease and renewal or posted [18][22]. A 40-building agent repeats it 40 times. *Contested: BedbugOps sells per-building plans [23].* | Save-time | 4 |
| 9 | **PMS export bridge for API-less tiers (Bridge)** — the controller on an entry tier pays for a system he cannot programmatically read and re-keys PDF exports. *Changed and strengthened: AppFolio Core excludes API and Realm-X; read-only at Plus, read/write at Max [8]. Buildium Open API is **Premium $400/mo** against an Essential price of $62/mo [9]. The gate is now confirmed at both vendors.* | Tooling BROKEN | 4 |
| 10 | **Delinquency prediction + collections outreach** — collections clerk chases late rent reactively; AI flags at-risk tenants 30-60 days early [24]. *Changed: unchanged.* | Make-more | 4 |
| 11 | **Lease renewal / retention outreach** — manager reacts at 60 days; turnover ~$4,000/unit [24]. *Changed: unchanged.* | Make-more | 4 |
| 12 | **Lead follow-up / nurture sequencing** — agent runs 2-3 follow-ups where 8-12 are needed; 10 follow-ups lift conversion 125% [24]. *Changed: unchanged.* | Make-more | 4 |
| 13 | **Vendor COI / insurance compliance tracking** — ops admin tracks hundreds of policy expirations in spreadsheets and Outlook [24]. *Changed: pairs naturally with gaps 1 and 2 as one "calendar" product.* | Tooling MISSING | 4 |
| 14 | **Resident comms triage & response drafting** — the PM hand-fields the highest-volume daily load [24]. *Changed: now directly contested by Buildium's AI Assistant at the $62/mo Essential tier [9] — this is the gap the PMS bundling hits hardest.* | Save-time | 4 |
| 15 | **Move-in/move-out inspection + turn coordination** — manual turn scheduling amid vendor labour shortage [24]. *Changed: unchanged.* | Save-time | 3 |
| 16 | **Owner reporting Q&A / portfolio narrative** — owner update emails and ad-hoc owner questions written by hand [24]. *Changed: unchanged.* | Make-more | 3 |
| 17 | **SOP / knowledge capture for site staff** — regional re-trains on tribal knowledge amid churn [24]. *Changed: unchanged.* | Tooling MISSING | 3 |

### Bucket counts
- **Make-more:** 5 (gaps #3, #10, #11, #12, #16)
- **Save-time:** 6 (gaps #4, #5, #6, #8, #14, #15)
- **Tooling MISSING:** 5 (gaps #1, #2, #7, #13, #17)
- **Tooling BROKEN:** 1 (gap #9)

---

## Why these (evidence)

- **34,469 distinct managing-agent firms, 940 in the 10-99 building band, 306 of those currently filing, 296 net-new to Auctus** — computed live from HPD `feu5-w2e2` joined to `tesw-yqqr` on `registrationid`, then name-normalised against `deals.json` [1][2][25].
- **Neither the HPD file nor the DOS licensee file carries a phone or an email** — confirmed by direct API pull of every published column on both [1][3].
- **The DOS join returns the licensed signer**: Gateway Arms → `FITZSIMMONS ROBERT J JR, CORPORATE BROKER, exp. 2027-07-11`; Wavecrest → `CAMERATA JOSEPH M, CORPORATE BROKER` [3].
- **`data.ny.gov` is reachable from this box; `appsext.dos.ny.gov` is not.** The standing "NY zero structural cap" note applies to the search UI, not the open-data API [3][26].
- **49,561 NYC multiple dwellings have been HPD-unregistered since at least 2025-09-01**; 2,635 of them sit under 5-99-band agents [2].
- **MDL §325**: "no rent shall be recovered by the owner of a multiple dwelling who fails to comply with such registration requirements until he complies" [7].
- **Annual notices: deliver Jan 1-16, collect by Feb 15, inspect non-responders before March 1** [18][19][20][21].
- **Annual Bed Bug Report: file electronically with HPD Dec 1-31, per building; late filing is a violation** [18][22].
- **Bayonne annual tenant registration is due December 1**; Hoboken's rent registration statement is due June 30 [16][17]. East Orange's September 1 is spent for this cycle.
- **Buildium bundles an AI Assistant at $62/mo Essential and gates Open API to $400/mo Premium** [9]. **AppFolio Core excludes Realm-X and API entirely** [8]. **Super is $415/mo inbound** [10].
- **AppFolio FY2025 revenue $950.8M vs FY2024 $794.2M** (+19.7%), from SEC XBRL company-concept data [4].
- **NJ publishes no bulk file**: DCA BHI is a per-property lookup [12][13]; N.J.S.A. 46:8-28 collects the agent's phone but files it with 564 municipal clerks [14]; rent-control registration is ~113-128 separate municipal systems [15][16][17].

## Product hypotheses

- **Gaps 1 + 2 + 13 — "Compliance Calendar (NYC)"**: one system that holds a NYC portfolio's statutory clock. It watches `registrationenddate` per building off the public file and alerts before lapse; it runs the January notice distribution, reconciles returns per unit, and emits the pre-March-1 inspection worklist; it tracks vendor COI expiries on the same calendar. Pitch to the **principal / corporate broker** of a 10-99 building managing agent. Replaces a spreadsheet, a wall calendar, and a bookkeeper's memory. ACV: **$1,750-2,500/mo**, or a **$2,500 fixed first-cycle diagnostic** matching the current price card. Why now: the January window is 102 days out, and the registration-lapse list is a free, verifiable, per-firm artefact that can be handed over on the first call.
- **Gap 2 alone — "Lapse List"**: a free, one-page, per-firm artefact naming every building where the firm is registered agent and the registration is expired, with the §325 consequence stated. Not a product — **a door opener**, generated at zero marginal cost for all 306 in-band firms from data already downloaded. Pitch to the same buyer. ACV: $0. Why now: it is the only asset in the Auctus corpus that a prospect can verify himself in ninety seconds against a government website.
- **Gap 9 — "Bridge"**: parses the PDF and CSV exports an entry-tier PMS will produce and re-serves them as a queryable layer, explicitly because the API is gated. Pitch to the **controller / owner** on Buildium Essential-Growth ($62-192/mo) or AppFolio Core. Replaces manual re-keying of rent rolls and owner reports. ACV: **$1,750/mo**. Why now: both vendors have now moved their AI *and* their API behind the same paywall, so the entry-tier customer's data is getting less accessible, not more [8][9].
- **Gap 8 — "December Filing Run"**: bulk-prepares and files the HPD Annual Bed Bug Report across a portfolio, then distributes receipts. Pitch to the **compliance admin**. Replaces 40 manual filings. ACV: **$750-1,500 one-time, seasonal**. Why now: the window opens December 1, 71 days out. Contested by BedbugOps [23] — sell it as the Q4 reason for the call, then land the Compliance Calendar.

## Where I'm uncertain

- **The phone problem is reduced, not solved.** HPD + DOS gives name, firm and street address. The enrichment step from there to a dialable number is untested at volume in this lane; the bosch/bmw hit rate on a *named-principal-plus-address* input is unknown. (inference) It should beat the current firm-name-only input materially, but that is a hypothesis, not a measurement.
- **Agent staleness.** HPD holds one row per building — the *latest* registration. Where that registration expired in 2024, the named agent is the agent as of 2024 and may no longer hold the account. The 306 currently-filing firms are clean; the 2,635-stale-building list is inherently less so, which slightly weakens the strongest cold open.
- **Servicer contamination.** The stale-registration ranking is topped by mortgage servicers and REO holders (Shellpoint, Fay, Selene, Mr. Cooper) that are not fee managers [1][2]. The list needs a servicer exclusion before it is dialled.
- **NJ is genuinely dark.** No bulk file, no API, no registry. Everything NJ in this brief is either an OPRA request, a per-town portal, or the 672 NJ-addressed rows inside a New York file. If Kenneth wants NJ, he is buying lists or knocking on municipal clerks — and that is a strategic fact, not a research gap.
- **CAI-NJ / CAI-NY directory field coverage was not verified this run.** It is named as a substitute on reputation, not on inspection.
- **The Bayonne December 1 date is single-sourced** to the city's own rent-control page, which still displays the 2025 date [16]; whether it recurs on December 1 for 2026 is unconfirmed. Do not quote it to a landlord without checking the ordinance.
- **No price test has been run.** The $1,750/$2,000/$2,500 card is untested in PM; the 09-12 brief's own kill signal was three owners in a row anchoring against a $1.50/unit tool, and Buildium's $62/mo Essential tier now makes that anchor cheaper still.

## Auctus-fit callout

**In-envelope today (<$50k ACV, <60-day ship, no in-house AI team needed):**
- **Gap 2 (Lapse List / §325 watch)** — pure public-data work. No PMS integration, no telephony, no client data to receive, no vendor paper. The artefact for all 306 firms can be generated from files already on disk. Ships in days, not weeks.
- **Gap 1 (annual notice cycle)** — mail-merge plus a reconciliation table plus a worklist. No API dependency. The only PM gap found this run with a statutory clock and no identified competitor.
- **Gap 9 (Bridge)** — export-parsing by definition; the absence of an API is the product. Needs one real Buildium Essential or AppFolio Core export to scope against.
- **Gap 8 (bed-bug filing run)** — five fields per building, free to file, seasonal. Trivially shippable; contested by BedbugOps, so price it as labour, not software.
- **Gap 13 (COIWatch)** — email/upload in, alerts out. Folds into Gap 1 as one calendar rather than standing alone.
- **Gap 6 (VerifyGate)** and **Gap 14 (comms drafting)** — both still in envelope, both now sitting closer to what the PMS bundles [9].
- **Gaps 3, 4 (FrontDesk, TriageLine)** — technically in envelope, commercially contested at $415/mo and $1.50/unit [10][24]. Unchanged from 06-22: sell as a configured outcome with a setup fee, or don't sell.

**Out of envelope today but worth tracking:**
- **Gap 5 (CloseDeck)** — needs trust-accounting accuracy and reliable GL parsing; only shippable where an open API exists at the entry tier.
- **Gaps 10, 11 (delinquency, renewal)** — need PMS ledger data behind the exact paywall described in Gap 9, plus FDCPA-adjacent review.
- **Gap 7 (RentRoll Guard, NJ)** — the *product* is in envelope; the *market* is not reachable cold, because NJ publishes no file. It becomes in-envelope again the moment Auctus holds NJ PM accounts by another route.
- **Gaps 15, 16, 17** — real, low urgency, no dated hook to open a call with.

**Recommended wedge:** **Generate the Lapse List for the 306 currently-filing NYC in-band firms, dial the subset whose principal appears in the DOS file as a corporate broker, open on their own expired registrations, sell the Compliance Calendar (gaps 2 + 1 + 13) at $2,500 fixed for the first cycle, and time the close to the January 1-16 notice window.** The sequencing is the recommendation. The Lapse List costs nothing, is verifiable by the prospect against a `.gov` site while he is still on the phone, and solves the trust problem a solo operator with one reference actually has — it proves competence before it asks for money. December's bed-bug filing is the reason the call happens in Q4; January's notice cycle is what gets bought. Expand inside those accounts into Bridge (gap 9), because by then Auctus holds the portfolio's building list, unit counts and vendor roster, which is most of a Bridge configuration. **Do not lead with an AI phone agent, and do not lead with New Jersey.**

## Next pass
- **Measure the enrichment lift.** Run 50 of the 306 in-band firms through bosch/bmw with the full HPD+DOS input (firm, named principal, street address, zip) and compare the phone hit rate against the current firm-name-only baseline. That single number decides whether NYC HPD is the source-level fix for the 23-of-25 defect or only half of one.
- **Verify the NJ HOA/condo substitute.** Pull the CAI-NJ management-company directory and report actual field coverage — firm, named principal, phone, email — against the DOBI benchmark. If it carries phones, NJ stops being dark for the condo sub-segment.

## Sources

Accessed 2026-09-21. Tiers: **primary** (gov, association survey, SEC filing), **trade** (industry press), **vendor** (vendor blog/pricing, use with caution).

1. **NYC HPD, Registration Contacts (`feu5-w2e2`).** https://data.cityofnewyork.us/Housing-Development/Registration-Contacts/feu5-w2e2 — managing agent of record per registration; 161,136 `Agent` rows, 34,469 distinct firms; full column set pulled and aggregated live via the SODA API. Tier: **primary**.
2. **NYC HPD, Multiple Dwelling Registrations (`tesw-yqqr`).** https://data.cityofnewyork.us/Housing-Development/Multiple-Dwelling-Registrations/tesw-yqqr — 203,811 distinct buildings; `registrationenddate` distribution computed live (23,560 current / 130,690 ending 2026-09-01 / 49,561 older). Tier: **primary**.
3. **NY Department of State, licensed real estate salespersons and brokers (`yg7h-zjbf`).** https://data.ny.gov/resource/yg7h-zjbf.json — corporate broker, associate brokers, business address, licence number and expiry; no phone, no email. Tier: **primary**.
4. **AppFolio Inc., SEC XBRL company-concept data (CIK 0001433195).** https://data.sec.gov/api/xbrl/companyconcept/CIK0001433195/us-gaap/RevenueFromContractWithCustomerExcludingAssessedTax.json — FY2025 $950,822,000; FY2024 $794,202,000. Tier: **primary**.
5. **Mercedes, 2026-09-12 title-beachhead brief.** `JARVIS/wiki/raw/agents/mercedes/2026-09-12-title-beachhead.md` — CBP 2022 establishment counts (2,046 PM establishments in the 5-49 band, NJ+NY); DOBI registry field coverage (136 emails, 135 phones). Tier: **primary (internal, citing Census CBP)**.
6. **NYC HPD, Register Your Property.** https://www.nyc.gov/site/hpd/services-and-information/register-your-property.page — annual registration duty; unregistered buildings cannot certify violations, request a CVD, or commence a nonpayment proceeding. Tier: **primary**.
7. **NY Multiple Dwelling Law §325, Registry of owner, agent and lessee.** https://codes.findlaw.com/ny/multiple-dwelling-law/mdw-sect-325/ — "no rent shall be recovered … until he complies"; case law treats it as a stay, not a dismissal. Tier: **primary (statute, secondary host)**. *Next-pass verification: pull from the NY Senate/Legislature text directly.*
8. **AppFolio, Property Manager pricing.** https://www.appfolio.com/pricing — Core / Plus / Max; Realm-X Flows and read-only API at Plus, read/write API at Max; 50-unit minimum and minimum spend; per-unit prices not published on the page. Tier: **vendor**.
9. **Buildium, pricing.** https://www.buildium.com/pricing/ — Essential $62/mo (AI Assistant included), Growth $192/mo, Premium $400/mo (full AI suite, Lumina AI Workforce, AI Bill Scan, Open API). Tier: **vendor**.
10. **Super (hiresuper.com), pricing.** https://www.hiresuper.com/pricing — Outbound $150/mo, Inbound $415/mo (1,000 min), Both $515/mo. Confirms the 06-22 figure unchanged. Tier: **vendor**.
11. **NJ DCA, Bureau of Housing Inspection — registration instructions.** https://www.nj.gov/dca/codes/publications/pdf_bhi/bhi_reg_instr.pdf — registration form requires managing agent name and address. Tier: **primary**. *PDF; read via search summary — marked for next-pass verification.*
12. **NJ DCA Data Hub, Housing Inspection Database.** https://datahub.dca.nj.gov/datasets/housing-inspection-database — searchable by registration number, block/lot, or address and municipality; no bulk export or feature service found on probe. Tier: **primary**.
13. **NJ DCA Service Portal, Housing Inspection.** https://njdcaportal.dynamics365portals.us/ultra-bhi-home/ — per-property lookup front end; confirmed live, no list endpoint. Tier: **primary**.
14. **N.J.S.A. 46:8-28 / 46:8-29, landlord registration.** https://www.nj.gov/dca/codes/codreg/pdf_regs/46_8_28%20and%2029.pdf — requires managing agent name, address and telephone; filed with the municipal clerk (1-2 units) or DCA (3+). Tier: **primary**. *PDF; marked for next-pass verification.*
15. **Rutgers Ralph W. Voorhees Center, "Rent Control in New Jersey."** https://rwv.rutgers.edu/wp-content/uploads/2024/03/Rent-Control-in-NJ-2024-FINAL-.pdf — municipality-by-municipality ordinance count. Tier: **primary (academic)**. *PDF; marked for next-pass verification.*
16. **City of Bayonne, NJ, Rent Control.** https://www.bayonnenj.org/Page/rent-control — "Annual Tenant Registration forms due by December 1"; 2023 ordinance and fee schedule linked. Tier: **primary**. *Single-sourced and displaying a 2025 date — VERIFY before quoting to a landlord.*
17. **City of Hoboken, Rent Leveling and Stabilization / eCode360 registration requirements.** https://ecode360.com/15252567 — annual rent registration statements due not later than June 30. Tier: **primary**.
18. **NYC HPD, December 2025 Bulletin to Property Owners.** https://www.nyc.gov/site/hpd/services-and-information/property-owner-bulletins/december-2025.page — Annual Bed Bug Report Dec 1-31; window guard annual notice by Jan 16; stove knob cover annual notice; indoor allergen inspection; natural gas detectors Jan 1, 2027; rent-stabilization posting Jan 26, 2026. Tier: **primary**.
19. **NYC DOHMH, window guard rule (Health Code Ch. 12) notice of adoption, 2025-07-23.** https://www.nyc.gov/assets/doh/downloads/pdf/notice/2025/noa-ch12-window-guards-072325.pdf — annual inquiry and inspection duties. Tier: **primary**. *PDF; marked for next-pass verification.*
20. **NYC HPD, ABCs of Housing (owners).** https://www.nyc.gov/assets/hpd/downloads/pdfs/services/abcs-of-housing-owners.pdf — annual notice distribution Jan 1-16, return by Feb 15, inspection of non-returning units before March 1. Tier: **primary**. *PDF; marked for next-pass verification.*
21. **NYC DOH, lead-based paint annual notice.** https://www.nyc.gov/assets/doh/downloads/pdf/lead/lead-annual-notice.pdf — the notice instrument itself. Tier: **primary**.
22. **NYC HPD, Bedbug Annual Report FAQ.** https://www.nyc.gov/assets/hpd/downloads/pdfs/services/bedbugs-annual-report-faq.pdf — Nov 1-Oct 31 reporting period, Dec 1-31 filing window, electronic filing for corporate owners, receipt service and posting duty. Tier: **primary**. *PDF; marked for next-pass verification.*
23. **BedbugOps.** https://www.bedbugops.com/ — per-building plans for NYC bedbug reporting and HPD annual filing readiness. Establishes gap 8 as contested. Tier: **vendor**.
24. **Mercedes, 2026-06-22 property-management brief (rev. 2026-07-28).** `JARVIS/wiki/raw/agents/mercedes/2026-06-22-property-management.md` — the 14-gap inventory carried forward, with its own underlying citations (Digible/Fiona call sample, NMHC/Snappt fraud survey, answering-service pricing, Property Meld / Vendoroo / LetHub pricing); 57 BMW-verified NJ/NY accounts. Tier: **primary (internal)**.
25. **Auctus pipeline, `areas/auctus/lambo/deals.json`.** 1,242 rows; 289 PM-ish rows of which 65 carry an email and 215 a phone; Stanton Company REALTORS the single `won` row at $3,000. Name-normalised match against the 306 in-band HPD firms returned 10. Tier: **primary (internal)**.
26. **Auctus state note, 2026-09-21 (BMW RE run).** `areas/auctus/state.md` — records `appsext.dos.ny.gov` as Imperva-blocked from this box and calls it a structural NY footprint cap. This brief narrows that finding to the search UI. Tier: **primary (internal)**.

### Triangulation notes
- **"The free file has no phone"**: triangulated across [1] (HPD contacts column set, pulled directly), [3] (DOS licensee column set, pulled directly) and [12][13] (NJ DCA has no bulk surface at all). All three converge: **no NJ/NY government file publishes a PM principal's phone in bulk.** The one statute that collects it, [14], files it with 564 municipal clerks. There is no disagreement to reconcile — there is an absence, and it is reported as one.
- **NYC registration delinquency**: [2] gives the raw distribution; [6] and [7] give the consequence. The 88%-expired figure and the 49,561 figure come from the same query and mean different things — the first folds in a normal three-week renewal backlog, the second does not. **They are not averaged, and the brief quotes only the second.**
- **"The budget line is contested"**: triangulated across [9] (Buildium bundles AI at the $62/mo entry tier), [8] (AppFolio gates Realm-X at Plus) and [4] (AppFolio's FY2025 growth on an AI-first positioning). [8] and [9] **disagree** on *where* AI sits — Buildium puts an assistant at entry, AppFolio puts none at entry. That disagreement is itself the finding: the competitive threat is vendor-specific, so the qualifying question on every call is "which PMS and which tier," not "do you use AI."
- **Annual notice timeline**: [18], [19], [20] and [21] converge on Jan 1-16 distribute / Feb 15 return / March 1 inspect. Three of the four are PDFs read via search summary rather than parsed directly — **marked for next-pass verification before the date is quoted to a buyer.**
- **The DOS join resolving the signer**: [1] and [3] independently name Fitzsimmons at Gateway Arms, and [24]/[25] record him from a separate BMW sourcing run with a phone. **Three independent paths to the same human** — the strongest single validation in this brief that the file is the right one.
