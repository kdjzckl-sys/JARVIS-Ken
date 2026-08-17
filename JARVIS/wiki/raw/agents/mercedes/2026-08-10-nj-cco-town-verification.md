---
agent: mercedes
query: Verify which NJ municipalities require a full Certificate of Continued Occupancy vs smoke/CO cert only across Bergen, Morris, Essex, Union, Middlesex, Monmouth, Passaic, Somerset — then run the standard AI-gap pass on NJ residential brokerage
date: 2026-08-10
industry: Residential real estate brokerage (New Jersey)
sub_segment: Independent/boutique brokerages, 8–60 agents, 8-county NJ ex-Hudson footprint (Bergen, Essex, Morris, Union, Middlesex, Monmouth, Passaic, Somerset)
partial: true
---

# NJ residential brokerage: which towns require a full CCO vs smoke/CO cert only

`VERIFY: (1) Aston's 2026-08-07 TownDesk post says "We built the list." That is NOT true as of today — 22 of 267 towns are verified. The post cannot go live on that sentence. (2) The county municipality counts DO hold: Bergen 70, Morris 39, Essex 22, and the 267 total, all confirmed against official sources. (3) Morris County — the second county Aston names by number — has ZERO town-level CCO determinations verified in this pass.`

## Restate

Two jobs, in order. **First (primary): a data-verification pass** — re-verify the municipality counts Aston published (Bergen 70, Morris 39, Essex 22) and build the per-town split between towns requiring a full resale Certificate of Continued Occupancy and towns requiring only the statewide smoke/CO/fire-extinguisher certificate, across the 8-county NJ ex-Hudson footprint. **Second: the standard three-bucket AI-gap pass** on NJ residential brokerage, which runs after the table.

Scope in: 1–2 family residential **resale** (transfer of title). Scope explicitly **out**: rental turnover / change-of-tenancy CO, commercial CCO, and new construction CO. This distinction is the single biggest trap in the dataset — a large share of the towns that appear to "have a CCO ordinance" have one that fires on **tenancy change or non-residential use only**, and quoting it at a listing appointment would be wrong. Franklin Township (Somerset) is the clean example: it has a Certificate of Continued Building Compliance ordinance, and that ordinance applies to non-residential structures only [12].

**Honest headline: this pass is partial. 22 of 267 municipalities (8.2%) carry a determination I would stand behind. It is not a sendable rule sheet yet.** Frontmatter carries `partial: true`.

---

# Part 1 — Verification results (primary deliverable)

## 1a. County municipality counts — ALL THREE ASTON FIGURES HOLD

| County | Aston's claim | Verified count | Source | Status |
|---|---|---|---|---|
| Bergen | **70** | **70** | Bergen County official municipalities page, enumerated and counted [2] | **CONFIRMED** |
| Morris | **39** | **39** | Morris County official Cities & Towns page [3] | **CONFIRMED** |
| Essex | **22** | **22** | "The 22 municipalities of Essex County are represented by five separate legislative districts" [4] | **CONFIRMED** |
| Union | (not claimed) | **21** | Enumerated list, 21 named [5] | Confirmed |
| Middlesex | (not claimed) | **25** | "The 25 municipalities of Middlesex County…" [6] | Confirmed |
| Monmouth | (not claimed) | **53** | "The 53 municipalities of Monmouth County…" [7] | Confirmed |
| Passaic | (not claimed) | **16** | Enumerated list, 16 named [8] | Confirmed |
| Somerset | (not claimed) | **21** | Enumerated list, 21 named [9] | Confirmed |
| **Total** | **267 (estimated)** | **267** | Sum of the above | **CONFIRMED — the estimate was right** |

**So what:** the sizing half of Aston's copy is clean. 70 / 39 / 22 all hold, and the "267 municipalities" figure that was carried as `(estimated)` in the 07-28 brief can be promoted to confirmed. Cross-check: NJ has 564 municipalities statewide [1]; 267 across these 8 counties is 47.3% of the state's municipal count — plausible, since this is the dense northern/central corridor. **The counts are not the problem. The per-town rules are.**

## 1b. The statewide baseline — CONFIRMED

Every NJ resale of a one- or two-family or attached single-family structure requires a **CSACMAPFEC** (Certificate of Smoke Alarm, Carbon Monoxide Alarm and Portable Fire Extinguisher Compliance) from the local enforcing agency, under **N.J.A.C. 5:70-2.3**: "Before any one- and two-family or attached single family structure is sold, leased, or otherwise made subject to a change of occupancy for residential purposes, the owner shall obtain a certificate…" The certificate expires if the change of occupancy doesn't occur within six months [10][11].

The **resale CCO is not state law.** The state imposes no resale certificate of occupancy; that decision is left entirely to the municipality [13][14]. **This is the whole basis of the TownDesk thesis and it is confirmed.** Three independent legal sources converge on it and no source disputes it.

**So what:** the baseline is universal, so the sheet's only real content is the CCO delta — which towns add a full CCO on top. That is exactly the 267-row unknown.

## 1c. Per-town determinations — 22 CONFIRMED

Legend: **CCO** = full resale certificate required on transfer of title. **SMOKE-ONLY** = statewide CSACMAPFEC only, no municipal resale CCO. **FIRE-CCO** = no building-department CO, but a Fire Prevention Bureau continuing certificate on top of the smoke cert (a real third category the copy currently doesn't have language for). Confidence: **A** = municipal .gov page or ordinance text I read directly; **B** = ordinance text via search snippet or municipal PDF I could not fetch in full.

### Bergen (12 of 70 determined)

| Town | Determination | Detail | Conf | Ref |
|---|---|---|---|---|
| Englewood | **CCO** | Ord. 85-40; "No person shall occupy or use any building… after such building has been vacated or sold… until such person shall have applied for and secured a Certificate of Continuing Occupancy." **Fee $150** (1–2 family), $250 multi. Not applicable to new construction. | A | [15] |
| Bergenfield | **CCO** | CO required on **all** resales (homes, condos, rentals, new business tenants). **Apply ≥2 weeks before closing.** | B | [16] |
| Wayne — *see Passaic* | — | — | — | — |
| Fair Lawn | **CCO** | "Certificate of Continued Occupancy for Resale" required on any transfer of title of a 1–2 family dwelling. | B | [17] |
| Upper Saddle River | **CCO** | Ch. 40: "No person shall change ownership or otherwise transfer title or lease a dwelling… unless and until that person shall have first obtained from the Construction Official a certificate of continued occupancy." | B | [18] |
| Lodi | **CCO** | Ch. 191: "Each time there is a transfer of ownership, rental, use and/or reuse of property… a seller of such property must obtain from the Construction Official a certificate of occupancy." Covers 1–4 family. | B | [19] |
| Paramus | **CCO** | Ch. 197 "Certificates, Resale of Property and Residential Tenancies Requirements"; borough page requires an application for Certificate of Compliance to sell or rent. | B | [20] |
| Woodcliff Lake | **CCO** | Ordinance 20-05 establishes a Certificate of Continuing Occupancy requirement including inspections on **re-sale** or other change of occupancy. | B | [21] |
| Palisades Park | **CCO** | Building Dept requires a CO for resale, in conjunction with the CSACMAPFEC. | B | [22] |
| Old Tappan | **CCO (scope unread)** | Art. III "Certificate of Occupancy, Resale and/or Rental Certificates" — a resale certificate chapter exists; operative sentence not read. | B | [23] |
| Cresskill | **CCO (scope unread)** | Art. III "Certificates of Occupancy and Resale/Rental Certificates" — same structure as Old Tappan. | B | [24] |
| Northvale | **CCO (scope unread)** | Art. III "Certificates of Continued Occupancy for **Residential Units**". | B | [25] |
| Maywood | **CCO (scope unread)** | Dedicated "Certificate of Continued Occupancy" chapter. | B | [26] |

Bergen towns I looked at and **could not** determine, listed so nobody assumes: **Mahwah** (its own page states the township does *not* require a CCO for a **tenant rental** — it says nothing about resale, and reading that as "smoke-only on resale" would be a fabrication) [27]; **Ridgewood** (fee schedule prices a CCO at $100, which proves the instrument exists but not that it is mandatory on resale) [28]; **Teaneck** (code language is the permissive UCC-style "**Upon request of the owner** of an existing building… the construction official shall issue a certificate of continued occupancy" — that is an *available* certificate, not a *required* one; leaning SMOKE-ONLY but I will not publish it on one reading) [29].

### Essex (5 of 22 determined)

| Town | Determination | Detail | Conf | Ref |
|---|---|---|---|---|
| West Orange | **CCO** | "A CCO is required when there is a change in tenant/occupancy of any residential property or commercial property for sale or re-rental." Two inspections: CCO Inspector + Property Maintenance Inspector. | A | [30] |
| Maplewood | **CCO** | Ch. 204 (Property, Transfer of): "Each time there is a transfer of ownership… a seller must obtain from the Construction Official a certificate of continued use and occupancy **prior to the transfer of ownership**." | B | [31] |
| Montclair | **CCO** | Required before title can transfer at resale. **Fee $175** (fee figure is trade-sourced — verify). | B | [32] |
| Bloomfield | **CCO** | Township CCO program keyed to property title transfers. | B | [33] |
| **Livingston** | **SMOKE-ONLY** | Municipal FAQ: a Certificate of Occupancy is **not** required for the sale of a home. (Building Dept still advises checking for open permits.) | A | [34] |

**So what — this one matters commercially.** Aston's persona is a broker of record in "Ridgewood, Livingston, Morristown, Westfield or Red Bank." **Livingston is a smoke-only town.** Of those five named towns, exactly zero are confirmed CCO towns and one is confirmed *not* one. If the free sheet goes to a Livingston broker and says "your town needs a CCO," the campaign dies on contact.

### Passaic (2 of 16 determined)

| Town | Determination | Detail | Conf | Ref |
|---|---|---|---|---|
| Wayne | **CCO** | "No residential premises may be changed in tenancy, use or ownership unless a Certificate of Continued Occupancy has been issued." **15 business days** for inspection after all open permits close; expedite fee if <10 days. **Immediate-family transfers exempt.** Separate **Fire Bureau CCO** also required. | A | [35] |
| Passaic (city) | **CCO (scope unread)** | Ch. 100 "Certificates of Occupancy and Tenancy". | B | [36] |

**Paterson: UNDETERMINED, and specifically do not assume.** The only source found is a 2016 trade report that the council was *considering* requiring a CCO before sale [37]. Considering ≠ enacted. Paterson is the largest municipality in the county.

### Union (2 of 21 determined)

| Town | Determination | Detail | Conf | Ref |
|---|---|---|---|---|
| Summit | **CCO** | CO required for the sale of a 1- or 2-family home. | B | [38] |
| Cranford | **FIRE-CCO** | Township "does not require a Certificate of Occupancy for the resale of a property, **but** you are required to contact the Fire Prevention Bureau for a Continuing Certificate of Occupancy and Smoke Detector Certification." | A | [39] |
| Union Township | (undetermined) | Art. I "Inspections; Certificates of Occupancy" chapter exists; scope unread. | — | [40] |

**So what:** Cranford breaks the binary. A sheet with two columns will mis-state Cranford in whichever direction it rounds. The data model needs three values, not two.

### Somerset (2 of 21 determined)

| Town | Determination | Detail | Conf | Ref |
|---|---|---|---|---|
| Hillsborough | **SMOKE-ONLY** | Township notice: "No C.O. Needed for Residential Resale" — the Building Department does not issue a CO for the resale of a residential property. | A | [41] |
| Franklin Twp | **FIRE-CCO** | A CCO inspection is **not** required when selling a residential home; a **Fire Prevention Department** inspection is. The township's Certificate of Continued Building Compliance ordinance applies to **non-residential** structures only. | A | [12] |

**Documented source conflict — Hillsborough.** The same municipal domain publishes both a "Certificate of Continued Occupancy — instructions" document [42] and a news item stating no CO is needed for residential resale [41]. I am *not* averaging these. Read together, the CCO instrument in Hillsborough almost certainly applies to non-residential or rental change-of-occupancy, not residential resale — same pattern as Franklin. Flagged for a phone confirmation before publication.

### Middlesex (1 of 25 determined)

| Town | Determination | Detail | Conf | Ref |
|---|---|---|---|---|
| Edison | **CCO** | CO required before a property is occupied or sold; township schedules building/safety, fire, and zoning inspections. Source is trade-tier, not the ordinance — **verify against Ch. 14 before publishing.** | B | [43] |
| East Brunswick | (conflicted) | The township's "Resale Certificate / New Tenant Certificate" page is scoped to **Commercial Properties** [44], and a general legal guide asserts East Brunswick by ordinance requires no residential resale certificate [14]. Consistent, but I did not read the ordinance. | — | [44][14] |
| Middlesex Borough | (undetermined) | Ch. 158 "Certificates, Sale/Lease" exists; scope unread. | — | [45] |
| Woodbridge, North Brunswick | (undetermined) | Flagged "CO confirmed" only by a vendor directory that explicitly does **not** distinguish rental CO from resale CO [46]. Not usable. | — | [46] |

### Monmouth (0 of 53 determined) and Morris (0 of 39 determined)

**Nothing publishable in either county.** For Monmouth I have one directional trade claim — that many Monmouth and Ocean County towns require a smoke certificate rather than a full CO on resale, with Wall Township named as a no-resale-CO town [13][47] — and one code chapter title (Eatontown, "Certificates of Occupancy") with unread scope [48]. For Morris, the county municipality count verified at 39 [3] and **not one town-level determination did**. Parsippany, Morristown, Randolph, Denville, Roxbury, Rockaway: all undetermined.

**So what:** Morris is one of the three counties Aston's post names by number, and Morristown is one of the five towns in the persona. The post implies a list that, for Morris, is empty.

## 1d. Coverage scorecard — the honest number

| County | Towns | Determined | Coverage | CCO | SMOKE-ONLY | FIRE-CCO | Undetermined |
|---|---|---|---|---|---|---|---|
| Bergen | 70 | 12 | 17% | 12 | 0 | 0 | 58 |
| Essex | 22 | 5 | 23% | 4 | 1 | 0 | 17 |
| Passaic | 16 | 2 | 13% | 2 | 0 | 0 | 14 |
| Union | 21 | 2 | 10% | 1 | 0 | 1 | 19 |
| Somerset | 21 | 2 | 10% | 0 | 1 | 1 | 19 |
| Middlesex | 25 | 1 | 4% | 1 | 0 | 0 | 24 |
| Monmouth | 53 | 0 | 0% | 0 | 0 | 0 | 53 |
| Morris | 39 | 0 | 0% | 0 | 0 | 0 | 39 |
| **Total** | **267** | **22** | **8.2%** | **20** | **2** | **2** | **245** |

(Of the 20 CCO rows, 5 are "chapter exists, operative sentence unread" — Old Tappan, Cresskill, Northvale, Maywood, Passaic City. Strip those and the hard count is **15 of 267 = 5.6%**.)

**Directional read, stated as inference not data:** (inference) among the towns where an answer surfaced at all, CCO-required outnumbers smoke-only roughly 4:1 — but that is textbook selection bias. Towns that require a CCO publish a page about it; towns that don't require one publish nothing, so they never surface in a search. **The true CCO share across 267 towns is more likely somewhere near half than near 80%, and I have no defensible number.** Anyone who quotes a percentage off this pass is quoting a search artifact.

## 1e. Why this took 22 towns and not 267 — and how to actually finish it

Three structural obstacles, each of which is also a product insight:

1. **No aggregated source exists.** Every legal guide, title resource, and municipal page arrives at the same sentence: "the only way to know is to call your municipal construction office" [13][14][49]. The one directory claiming all 564 towns [46] is landlord-registration scoped and states outright that it makes **no distinction between rental-turnover CO and resale CO** — which is the exact distinction the rule sheet is selling. **This absence is the moat.** It is also the reason the sheet is a build, not a lookup.
2. **eCode360 blocks automated fetching (HTTP 403).** eCode360 hosts the codified ordinances for most of these municipalities and it refused every direct fetch in this pass. Ordinance text was only obtainable through search snippets. **Any TownDesk ingestion pipeline has to route around eCode360** — municipal .gov pages and PDFs fetched fine (Bergen County, Englewood, Wayne, West Orange, Cranford, Hillsborough, Livingston all returned clean).
3. **Chapter titles lie about scope.** "Certificate of Continued Occupancy" in the table of contents can mean resale-mandatory, tenancy-only, or non-residential-only. Franklin Township and (probably) Hillsborough both have the chapter and neither requires it on residential resale. **Reading the operative sentence is mandatory per town — there is no shortcut.**

**Method to close the remaining 245 (costed):**
- **Tier 1 — municipal .gov sweep.** Fetch each town's building/construction department page. ~40% hit rate based on this pass. Est. 100 towns resolved.
- **Tier 2 — ordinance text.** eCode360 / Municode / General Code, via a fetch path that survives the 403 (headless browser, not plain HTTP). Read the operative sentence, not the chapter title. Est. 100 more.
- **Tier 3 — phone.** ~45 towns will require a call to the construction official. At 8 min/call including hold, that is **~6 hours of calling.** This is the irreducible floor.
- **Total realistic effort: 15–25 hours** to a complete, defensible 267-row sheet with form, fee, and lead time per town. Call it **two focused weeks part-time**, not an afternoon.

## 1f. Direct instruction on Aston's 2026-08-07 post

The post says, verbatim: **"We built the list."** [50] and offers a free per-town rule sheet to anyone commenting TOWNS. **That sentence is false today and the offer is unfulfillable at 8.2% coverage.** Aston's own brief already flagged this correctly — "the town data has to exist before this posts… a hard prerequisite for this campaign, not a parallel workstream" [50]. That gate is not cleared. Three options, in order of preference:

1. **Hold the post ~2 weeks**, run the Tier 1–3 sweep, publish on real data. Preferred.
2. **Ship a Bergen-only version now.** 12 of 70 Bergen towns are determined and Bergen has the strongest evidence base — but 17% is still not "the list." Only viable if the copy shifts from "we built the list" to a specific, true claim.
3. **Reframe to a true sentence** and post now: *"We're building it town by town — tell me your towns and I'll send back what we've confirmed for yours, plus what we haven't."* This is honest, it works at 8.2%, and it converts the comment into a discovery call. **Lowest risk, and the "here's what we haven't confirmed yet" line is itself credible in a way a polished list isn't.**

Also fix, regardless of option: the persona line names **Livingston**, a confirmed smoke-only town, and **Morristown**, in a county with zero verified rows. And the copy needs a **third category** — Cranford and Franklin Township are neither "full CCO" nor "smoke only."

---

# Part 2 — AI-gap pass (secondary)

## Top gaps (ranked, all buckets)

| # | Gap (workflow → buyer title) | Bucket | Pain (1-5) |
|---|---|---|---|
| 1 | **Municipal resale-requirement lookup** — Transaction coordinator / broker of record phones each town's construction or fire office per file to learn whether that town requires a full CCO, what the form and fee are, and the inspection lead time. No aggregated source exists in any form; every legal guide terminates in "call the municipal construction office" [13][14][49], and the sole 564-town directory doesn't separate rental CO from resale CO [46]. A shop working Bergen (70) + Passaic (16) + Essex (22) faces 108 independently-authored regimes [2][4][8]. | Tooling MISSING | 5 |
| 2 | **Lead-time collision against the closing date** — Coordinator books the municipal inspection with no model of the town's turnaround. Wayne allows the enforcement officer **15 business days** after all open permits close, and expedited requests inside 10 days carry a surcharge [35]; Bergenfield wants the application **2 weeks** before closing [16]. A file that reaches the coordinator 10 days out is already late and nobody flags it. | Save-time | 5 |
| 3 | **Open-permit discovery before listing** — Broker takes a listing without knowing there's an open permit on the property. Wayne's 15-day CCO clock doesn't even *start* until all open permits are closed [35]; Livingston, which requires no CO at all, still warns sellers that open permits "slow the process of selling your home" [34]. Discovered at contract instead of at listing, this is a 3–6 week delay. | Save-time | 5 |
| 4 | **Scope misclassification (CCO ≠ CCO)** — Coordinator reads a town's "Certificate of Continued Occupancy" chapter and assumes it applies to their resale. Franklin Township's CCBC ordinance is **non-residential only** [12]; East Brunswick's resale certificate page is scoped to **commercial** [44]; Teaneck's is permissive-on-request, not mandatory [29]. Getting this backwards means either an unnecessary inspection or a missed mandatory one. | Tooling MISSING | 4 |
| 5 | **Pre-listing closability sweep** — Listing agent takes a listing with no check on the municipal, permit, oil-tank, well, or septic conditions that will surface at inspection. Runs against a record 15.1% contract-cancellation rate, 70.4% of it inspection-driven [51]. | Make-more | 4 |
| 6 | **Attorney-review clock tracking** — Broker of record tracks the NJ 3-business-day attorney review window plus the indefinite-reopen rule across every live file, in a spreadsheet or in memory. | Save-time | 4 |
| 7 | **Municipal-rule change monitoring** — Nobody watches for ordinance changes. Woodcliff Lake introduced its CCO requirement by Ordinance 20-05 [21]; Paterson was weighing one as far back as 2016 [37]. A brokerage's institutional knowledge silently goes stale and nobody knows which rows rotted. | Tooling MISSING | 4 |
| 8 | **Municipal application prep** — Coordinator fills a different paper or PDF application per town, per file, by hand, re-keying the same property and party data every time. | Save-time | 4 |
| 9 | **Exemption handling** — Wayne exempts transfers between spouses, parent-child and siblings from the CCO [35]. Exemptions are buried in ordinance text, vary by town, and are missed, so the office runs inspections that weren't required. | Save-time | 3 |
| 10 | **Fee-and-cost disclosure at listing** — Seller isn't told the municipal cost at listing: Englewood $150 for 1–2 family and $250 multi [15], Montclair ~$175 [32], Ridgewood ~$100 [28]. Surfaces as a surprise line at closing. | Make-more | 3 |
| 11 | **Post-close CCO obligation on the buy side** — Buyer's agent has no view into whether the buyer inherits a conditional or temporary certificate with open conditions (Fair Lawn issues a conditional-transfer-of-title variant) [17]. Blows up 30–60 days after close, on the agent's referral reputation. | Make-more | 3 |
| 12 | **Fire-bureau vs building-dept split routing** — Two separate offices, two applications, two clocks. Wayne requires a Fire Bureau CCO in addition to the building CCO [35]; Cranford's certificate lives entirely with Fire Prevention, not the Building Department [39]. Coordinators call the wrong office first and lose days. | Tooling MISSING | 3 |

### Bucket counts
- **Make-more:** 3 (gaps #5, #10, #11)
- **Save-time:** 5 (gaps #2, #3, #6, #8, #9)
- **Tooling MISSING:** 4 (gaps #1, #4, #7, #12)
- **Tooling BROKEN:** 0 — nothing here is a bad tool being replaced. There is no tool.

## Why these (evidence)

- The resale CCO is municipal, not statewide; the smoke/CO/fire-extinguisher cert is statewide under N.J.A.C. 5:70-2.3 [10][11][13][14].
- 267 municipalities across the 8 target counties, confirmed: Bergen 70, Monmouth 53, Morris 39, Middlesex 25, Essex 22, Union 21, Somerset 21, Passaic 16 [2][3][4][5][6][7][8][9].
- No aggregated resale-CCO source exists. Every authority routes to "call the town" [13][14][49]; the one 564-town directory is landlord-scoped and doesn't split rental from resale [46].
- Lead times are real and quantified: Wayne 15 business days post-permit-closure [35]; Bergenfield 2 weeks pre-closing [16].
- Fees are quantified and vary: Englewood $150/$250 [15], Montclair ~$175 [32], Ridgewood ~$100 [28].
- The category is not binary: FIRE-CCO towns (Cranford [39], Franklin Twp [12]) are a genuine third state.
- 15.1% record contract-cancellation rate, 70.4% inspection-driven — the backdrop pain for gap #5 [51].

## Product hypotheses

- **Gap 1 + 2 + 12 — "TownDesk"**: address in, that town's resale regime out — CCO / smoke-only / fire-CCO, the correct office (building vs fire bureau) with phone, current form and fee, the inspection lead time, and a countdown against the scheduled closing date. Pitch to the broker of record / transaction coordinator at 10–60-agent NJ independents. Replaces institutional memory and phone tag. ACV: **$2.5–4k/mo**. Why now: nothing exists, and this pass proves the absence rather than asserting it — 267 towns, no aggregator, eCode360 blocks scraping, and the classification requires reading operative sentences instead of chapter titles. **Precondition: the 245 undetermined rows.**
- **Gap 3 — "Permit Sweep"**: at listing intake, pull the municipality's open-permit record for the address and hand the agent a pre-listing punch list. Pitch to the listing agent / broker of record. Replaces finding out at attorney review. ACV: **$800–1.5k/mo**, or per-listing. Why now: it's the *upstream* trigger on the CCO clock (Wayne's 15 days doesn't start until permits close [35]) and it sells even in smoke-only towns like Livingston, where the town itself names open permits as the delay risk [34] — meaning it works in the towns where TownDesk has nothing to say.
- **Gap 7 — "Rule Watch"**: monitor ordinance changes across the subscribed footprint and push a diff when a town changes its resale regime. Pitch to the broker of record as the renewal mechanic. Replaces nothing — the work isn't done today. ACV: **+$500/mo attach**. Why now: it converts a one-time data asset into a recurring obligation, which is the difference between a $5k project and a $3k/mo retainer.

## Where I'm uncertain

- **The CCO/smoke-only split itself.** 8.2% coverage. The apparent 4:1 CCO skew is selection bias and I won't quote a share.
- **Morris and Monmouth are empty.** 92 of the 267 towns — 34% of the footprint — have zero determinations. Monmouth may skew heavily smoke-only [13][47], which if true would shrink the sellable footprint materially. Unverified.
- **Fee and lead-time data is thinner than the required/not-required flag.** I have fees for 3 towns and lead times for 2. The copy promises both for every town.
- **Rental vs resale contamination** runs through most secondary sources. Every determination above was screened for it, but the B-confidence rows are screened on a snippet, not full ordinance text.
- **Competitive density unmeasured this pass.** Municipal-search vendors (Signature Information Solutions, Surety Title and peers) sell adjacent products to attorneys and title agents, not to brokerages. Whether one of them already holds a per-town resale dataset internally is unknown and is the real competitive question.
- **Hillsborough's internal conflict** [41] vs [42] is unresolved and is the template for a failure mode that likely recurs across dozens of towns.

## Auctus-fit callout

**In-envelope today (<$50k ACV, <60-day ship, no in-house AI team needed):**
- **Gap 3 (Permit Sweep)** — the only gap that ships in <60 days **without** the 267-row dataset. One workflow, per-town lookup at listing intake, no dependency on the CCO classification. It also works in smoke-only towns, which is where TownDesk is silent. **Given the data reality, this is the honest lead.**
- **Gap 6 (Review Clock)** — statewide rule, no municipal data dependency, ships fast, low ACV alone but a clean attach.
- **Gap 8 (application prep)** — form-fill and data re-keying; ships fast per town once a town's row exists. Scales only as fast as the dataset.

**Out of envelope today but worth tracking:**
- **Gap 1 (TownDesk)** — in-envelope on price and build complexity, **out of envelope on the data prerequisite.** 15–25 hours of sweep-and-call work stands between today and a sellable product. That's not a technical constraint, it's a labor one, and it's the single thing gating the entire wedge.
- **Gap 7 (Rule Watch)** — needs the baseline dataset before a diff means anything.
- **Gap 5 (Closability Sweep)** — multi-source (municipal, permits, tank registries, well/septic); >60 days.

**Recommended wedge:** **Do not lead with TownDesk this month — lead with Permit Sweep (Gap 3), and run the 267-town sweep behind it.** Permit Sweep is one workflow, ships inside 60 days, needs no municipal rules dataset, and sells into every town in the footprint including the smoke-only ones. It also puts Auctus in the same file, with the same buyer, at the moment the CCO question arises — which makes TownDesk the natural upsell the day the dataset lands. Then attach Review Clock, then TownDesk + Rule Watch at $3–5k/mo once coverage clears ~80%. **The cold hook survives intact and gets better:** *"Which towns in your footprint need a full CCO versus just the smoke cert, and who keeps that list current?"* — and now Mercedes can add the disarming true thing, that we're 22 towns into 267 and it's harder than it looks. Brokers believe that; they don't believe a finished list.

## Next pass

- **Run the Tier 1 municipal .gov sweep across all 245 undetermined towns** — highest-value single action in the Auctus pipeline right now, and it's mechanical, not analytical. Start with **Morris (39)**, since Aston's copy names it and it's at zero.
- **Resolve the Hillsborough conflict and the Teaneck permissive-vs-mandatory question by phone** — both are the template for a recurring classification failure.
- **Competitive check on municipal-search vendors** (Signature Information Solutions, Surety Title) — do they already hold a per-town resale dataset, and do they sell it to brokerages or only to title/attorneys?

## Sources

Accessed 2026-08-10. Tiers: **primary** (gov, municipal ordinance/official page, association survey, SEC filing), **trade** (industry press, law-firm guide), **vendor** (vendor blog, use with caution).

1. **Wikipedia — List of municipalities in New Jersey.** https://en.wikipedia.org/wiki/List_of_municipalities_in_New_Jersey — statewide total of 564 municipalities (253 boroughs, 52 cities, 15 towns, 240 townships, 4 villages). Tier: trade (secondary; cross-check for the 267 sum).
2. **Bergen County, NJ — Municipalities (official county site).** https://bergencountynj.gov/municipalities/ — full enumerated list, counted at 70. Tier: **primary**.
3. **Morris County, NJ — Cities and Towns (official county site).** https://www.morriscountynj.gov/Residents/Community-Information/Cities-and-Towns — 39 municipalities. Tier: **primary** (page returned HTTP 403 to direct fetch; count confirmed via search-indexed content — next-pass verification).
4. **Wikipedia — Essex County, New Jersey.** https://en.wikipedia.org/wiki/Essex_County,_New_Jersey — "The 22 municipalities of Essex County are represented by five separate legislative districts." Tier: trade.
5. **Wikipedia — Union County, New Jersey.** https://en.wikipedia.org/wiki/Union_County,_New_Jersey — 21 municipalities, enumerated. Tier: trade.
6. **Wikipedia — Middlesex County, New Jersey.** https://en.wikipedia.org/wiki/Middlesex_County,_New_Jersey — "The 25 municipalities of Middlesex County…" Tier: trade.
7. **Wikipedia — Monmouth County, New Jersey.** https://en.wikipedia.org/wiki/Monmouth_County,_New_Jersey — "The 53 municipalities of Monmouth County…" Tier: trade.
8. **Wikipedia — Passaic County, New Jersey.** https://en.wikipedia.org/wiki/Passaic_County,_New_Jersey — 16 municipalities, enumerated. Tier: trade.
9. **Wikipedia — Somerset County, New Jersey.** https://en.wikipedia.org/wiki/Somerset_County,_New_Jersey — 21 municipalities, enumerated. Tier: trade.
10. **N.J.A.C. 5:70-2.3 (Cornell LII).** https://www.law.cornell.edu/regulations/new-jersey/N-J-A-C-5-70-2-3 — CSACMAPFEC required statewide before sale/lease/change of occupancy; 6-month expiry. Tier: **primary**.
11. **N.J.A.C. 5:70-2.3 (Justia Regulations).** https://regulations.justia.com/states/new-jersey/title-5/chapter-70/subchapter-2/section-5-70-2-3/ — independent copy of the same regulation. Tier: **primary**.
12. **Franklin Township (Somerset) — CCO FAQ + ordinance doc.** https://www.franklintwpnj.org/Home/Components/FAQ/Faq/GetFaqAnswerPartial?id=226 / https://www.franklintwpnj.org/home/showdocument?id=3811 — no CCO on residential resale; fire prevention inspection required; CCBC ordinance is non-residential only. Tier: **primary**.
13. **Riley and Gutman — NJ Home Sales: Understanding CCO and Smoke/CO Inspections.** https://rileyandgutman.com/2025/11/06/new-jersey-home-sales-understanding-cco-and-smoke-co-inspections/ — resale CO is local not state; Monmouth/Ocean skew toward smoke certificate only. Tier: trade.
14. **Curbelo Law — Certificate of Occupancy in New Jersey (2026 guide).** https://curbelolaw.com/certificate-of-occupancy-in-new-jersey/ — state does not require a resale CO; left to the municipality; East Brunswick cited as not requiring one. Tier: trade.
15. **City of Englewood — CCO Letter to Sellers & Real Estate Agents.** https://cityofenglewood.org/1163/Certificate-of-Continued-Occupancy-Lette — Ord. 85-40 text; $150 / $250 fees; not applicable to new construction. Tier: **primary**.
16. **Borough of Bergenfield — Information for Residents.** https://bergenfieldnj.gov/information-for-residents/ — CO required on all resales; apply ≥2 weeks before closing. Tier: **primary**.
17. **Borough of Fair Lawn — CCO conditional transfer of title handout.** https://fairlawnnj.govoffice.com/uploads/dm/21095/Certificate_of_Continue_Occupancy_conditional_transfer_of_title_handout — CCO for Resale required on any transfer of title, 1–2 family. Tier: **primary** (PDF; content via search index — next-pass verification).
18. **Borough of Upper Saddle River, Ch. 40 — Certificates of Continued Occupancy.** https://ecode360.com/12199576 — operative prohibition on transfer without CCO. Tier: **primary** (eCode360 returned 403 to direct fetch; text via search snippet — next-pass verification).
19. **Borough of Lodi, Ch. 191 — Certificate of Occupancy or Continued Occupancy.** https://ecode360.com/13617905 — CO required on each transfer of ownership/rental/reuse, 1–4 family. Tier: **primary** (403; snippet).
20. **Borough of Paramus, Ch. 197 + Certificate of Occupancy page.** https://ecode360.com/8540928 / https://www.paramusborough.gov/187/Certificate-of-Occupancy-BusinessResiden — resale-of-property certificate chapter; Certificate of Compliance required to sell or rent. Tier: **primary** (403 on code; borough page indexed).
21. **Borough of Woodcliff Lake — Ordinance No. 20-05.** https://wclnj.com/meetings/meeting-documents/mayor-council-meeting/ordinances/2020-1/500-ordinance-no-20-05-ordinance-for-certificate-of-continued-occupancy/file — establishes CCO with inspections on re-sale or change of occupancy. Tier: **primary** (PDF; indexed).
22. **Borough of Palisades Park — Building Department.** https://palisadesparknj.org/departments/building-department/ — CO required for resale alongside the CSACMAPFEC. Tier: **primary**.
23. **Borough of Old Tappan, Art. III — Certificate of Occupancy, Resale and/or Rental Certificates.** https://ecode360.com/11278586 — chapter exists; operative scope unread. Tier: **primary** (403).
24. **Borough of Cresskill, Art. III — Certificates of Occupancy and Resale/Rental Certificates.** https://ecode360.com/41836408 — chapter exists; scope unread. Tier: **primary** (403).
25. **Borough of Northvale, Art. III — Certificates of Continued Occupancy for Residential Units.** https://ecode360.com/12515174 — residential-scoped CCO chapter. Tier: **primary** (403).
26. **Borough of Maywood — Certificate of Continued Occupancy.** https://ecode360.com/10328648 — chapter exists; scope unread. Tier: **primary** (403).
27. **Township of Mahwah — Certificate of Occupancy.** https://www.mahwahtwp.org/160/Certificate-of-Occupancy — states no CCO required for a tenant rental; silent on resale. Tier: **primary**.
28. **Village of Ridgewood — permit/fee schedule (via Jaspector permit guide).** https://www.jaspector.com/permits/new-jersey/bergen/ridgewood/ — $100 CCO fee listed; mandate scope unconfirmed. Tier: vendor.
29. **Township of Teaneck — Certificate of Occupancy.** https://www.teanecknj.gov/building-and-business/building-permits/certificate-of-occupancy/ — "Upon request of the owner… shall issue a certificate of continued occupancy" (permissive, not mandatory-on-sale). Tier: **primary**.
30. **Township of West Orange — FAQ: What is a Certificate of Continued Occupancy?** http://westorange.org/FAQ.aspx?QID=196 — CCO required on change in tenant/occupancy for sale or re-rental; two inspections. Tier: **primary**.
31. **Township of Maplewood, Ch. 204 — Property, Transfer of** + municipal CCO pages. https://ecode360.com/9420420 / https://www.maplewoodnj.gov/business/certificate-of-continued-use-occupancy — seller must obtain certificate of continued use and occupancy prior to transfer of ownership. Tier: **primary** (403 on code; municipal page indexed).
32. **Township of Montclair — Building Department CO notice** + Prodigy RE seller guide. https://www.montclairnjusa.org/News-articles/News/Building-Department-Notice-Certificate-of-Occupancy / https://prodigyre.com/blog/selling-a-home-in-montclair-nj — CCO required before title transfer; ~$175 fee (fee is trade-sourced). Tier: **primary** + trade.
33. **Township of Bloomfield — CCO program (form/instructions).** https://www.dochub.com/fillable-form/38299-bloomfield-nj-certificate-of-occupancy — CCO keyed to property title transfers. Tier: vendor (form mirror) — **needs primary re-verification**.
34. **Township of Livingston — FAQ: Is a C.O. required for the sale of a home?** https://www.livingstonnj.org/Faq.aspx?QID=65 — not required for sale; check open permits. Tier: **primary**.
35. **Township of Wayne — Continued Certificate of Occupancy.** https://waynetownship.com/continued-certificate-of-occupancy.html — mandatory on change of tenancy/use/ownership; 15 business days; family-transfer exemption; separate Fire Bureau CCO. Tier: **primary**.
36. **City of Passaic, Ch. 100 — Certificates of Occupancy and Tenancy.** https://ecode360.com/8635232 — chapter exists; scope unread. Tier: **primary** (403).
37. **Paterson Times — Paterson considers requiring sellers to obtain CCO (2016).** https://patersontimes.com/2016/12/06/paterson-considers-requiring-sellers-to-obtain-cco-before-selling-property/ — proposal only; enactment unconfirmed. Tier: trade.
38. **City of Summit — CO for sale of 1–2 family home** (via NJ CO requirements guides). https://www.gardenstatecashhomes.com/nj-certificate-of-occupancy/ — Summit named as requiring a CO for the sale of a 1–2 family home. Tier: vendor — **needs primary re-verification**.
39. **Township of Cranford — Do I need a Certificate of Occupancy to sell my home?** https://www.cranfordnj.org/building-department/faq/do-i-need-certificate-occupancy-sell-my-home — no building-dept CO on resale; Fire Prevention Bureau continuing certificate + smoke cert required. Tier: **primary**.
40. **Township of Union, Art. I — Inspections; Certificates of Occupancy.** https://ecode360.com/37570628 — chapter exists; scope unread. Tier: **primary** (403).
41. **Township of Hillsborough — "No C.O. Needed for Residential Resale."** https://hillsboroughnj.gov/news-announcements/708-no-c-o-needed-for-residential-resale — building dept does not issue a CO for residential resale. Tier: **primary**.
42. **Township of Hillsborough — Certificate of Continued Occupancy instructions.** https://hillsboroughnj.gov/government/documents/department-documents/construction/839-certificate-of-continued-occupancy-instructions-donna-daugherty/file — CCO instrument exists; scope not stated in the indexed excerpt. **Conflicts with [41] on its face.** Tier: **primary**.
43. **Township of Edison — CO process** (Ch. 14 Building and Construction + realtor guide). https://ecode360.com/34710550 / https://www.anilsellsnj.com/understanding-the-certificate-of-occupancy-co-and-how-to-obtain-it-in-edison-middlesex-county-township/ — CO required before occupancy or sale; building/fire/zoning inspections. Tier: **primary** (403) + vendor — **needs ordinance read**.
44. **Township of East Brunswick — Resale Certificate / New Tenant Certificate for Commercial Properties.** https://www.eastbrunswick.org/162/Continued-Certificate-of-Occupancy-Requi — page explicitly scoped to commercial. Tier: **primary**.
45. **Borough of Middlesex, Ch. 158 — Certificates, Sale/Lease.** https://ecode360.com/10334637 — chapter exists; scope unread. Tier: **primary** (403).
46. **NJ Landlord Forms — NJ Landlord Registration & Certificate of Occupancy Directory (All 564 Towns).** https://njlandlordforms.com/resources/landlord-registration — only 564-town directory found; landlord/rental-scoped and states it makes **no distinction** between rental-turnover CO and resale CO. Tier: vendor — **not usable for resale determinations**.
47. **Chamlin Law — Certificate of Occupancy in New Jersey.** https://chamlinlaw.com/real-estate/certificate-of-occupancy-in-new-jersey/ — Monmouth/Ocean smoke-certificate skew; Brick and Wall named as no-resale-CO towns. Tier: trade.
48. **Borough of Eatontown — Certificates of Occupancy.** https://ecode360.com/7639663 — chapter exists; scope unread. Tier: **primary** (403).
49. **Bronzino Law — Certificate of Occupancy in Real Estate Transactions in NJ.** https://www.bronzinolaw.com/real-estate-law/certificate-of-occupancy/ — third independent statement that resale CO is municipal and must be checked town by town. Tier: trade.
50. **Aston brief — 2026-08-07 NJ resale CCO TownDesk LinkedIn post.** JARVIS/wiki/raw/agents/aston/2026-08-07-nj-resale-cco-towndesk.md — the copy under verification; contains "We built the list," the 70/39/22 counts, and Aston's own prerequisite flag. Tier: internal.
51. **Mercedes brief — 2026-07-28 residential brokerage fresh-geo.** JARVIS/wiki/raw/agents/mercedes/2026-07-28-resi-brokerage-fresh-geo.md — origin of the 267-municipality estimate and the 15.1% / 70.4% cancellation figures. Tier: internal (the cancellation stats are carried forward, **not re-verified in this pass**).

### Triangulation notes
- **Resale CCO is municipal, smoke/CO cert is statewide**: triangulated across [10][11] (regulation text, two independent hosts) and [13][14][49] (three independent law-firm guides). Full convergence, zero dissent. **Confirmed.**
- **267 municipalities across the 8 counties**: each county count sourced independently [2]–[9], summing to 267, cross-checked against the statewide 564 [1] (47.3% — plausible for the northern/central corridor). Bergen [2] and Morris [3] are official county sources; the remaining six are single-source secondary but internally enumerated (the list itself is countable, not just an assertion). **Confirmed.**
- **Bergen = 70**: [2] is the county's own page and the enumerated list counts to 70. One secondary aggregator reported "69 cities," which is a classification artifact (it counts *cities* / incorporated places, not all municipality types). Not a real disagreement — surfacing it rather than averaging.
- **Hillsborough**: [41] and [42] conflict on the same municipal domain. **Not averaged, not resolved.** Most likely reading is that the CCO applies to non-residential or rental change-of-occupancy, mirroring Franklin Township [12], but that is inference and needs a call.
- **No aggregated resale-CCO dataset exists**: triangulated across [13][14][49] (three guides, all terminating in "call the town") plus [46] (the only 564-town directory, self-described as rental-scoped and CO-type-agnostic). Convergent. This is the load-bearing negative finding behind Gap 1.
- **Coverage at 8.2%**: not a triangulated claim — it's this pass's own count, 22 of 267, and it is the number that gates the campaign.
