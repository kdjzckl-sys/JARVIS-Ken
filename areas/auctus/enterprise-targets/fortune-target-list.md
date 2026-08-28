# Fortune 100 / 500 / 1000 Target List — PropSignal & Wall Street OS

> Built 2026-08-27 · Deadline 2026-08-28 09:00 · Owner: Kenneth
> Verified against the **2026 Fortune 500** (published 2026-07-28; revenue cutoff **$7.4B**).
> `#N` = rank verified this pass. `F1000*` = Fortune 1000 tier, exact rank NOT verified — verify before it goes in an email.
> **2026-08-27 evening verification pass (BMW):** every `F1000*` row below was checked against current SEC filings / earnings releases / press coverage. Where a numbered Fortune rank could be confirmed from a free source it's shown as `#N`. Where only revenue could be confirmed, the row now shows the revenue and the tier it implies against the 2026 cutoffs (**Fortune 500 ≈ $7.4B**, **Fortune 1000 ≈ $2.0B** — the 1000th company on the 2026 list reported roughly $2B). Fortune's own ranked table sits behind an interactive JS dashboard with no free full listing, so several rows carry a confirmed tier without a confirmed ordinal — flagged individually. Rows that turned out to be off-list (too small, private with no disclosed revenue, or foreign-domiciled — Fortune 500/1000 only ranks US-domiciled companies) are marked accordingly with the reason.
>
> **2026-08-27 late pass (BMW) — Tier 4/5 rows closed out.** The five remaining `F1000*` rows (43, 44, 47, 49, 52) are now resolved against Fortune's own per-company ranking data (embedded JSON on each `fortune.com/company/<slug>/` profile page, which carries the exact ordinal even past #500 under the same `fortune500` list, plus each prior year the company was ranked). All checked previous years back to 2020 to confirm current absence, not just current-year silence.

---

## 0. Read this before the list

**The premise needs one correction.** Neither product can be *sold* to a Fortune 500 company today, and the blocker is not the pitch.

- Most Fortune 500/1000 procurement makes **SOC 2 Type 2 a contract prerequisite** — many RFPs state it explicitly as a condition of signature.
- Enterprise cycles run **~170 days at $100k ACV** and **270+ days at $500k ACV**. A list delivered today converts in Q2 2027 at the earliest.
- **PropSignal** currently runs every request as Supabase `service_role` with RLS bypassed and no application auth in front of the URL (Ultron, 7 P0s, 2026-05-22). It fails a vendor security questionnaire on the first question.
- **Wall Street OS** is iteration-0 on a local JSON store with no database, and its **cross-layer join has never fired** — join rate 0%, so 65% of DPI weight is unreachable by construction. The headline score does not yet do what the pitch says it does.

**So the list below is built for the motion that actually works at your stage: the business-unit pilot.** Large companies decentralize budget. A homebuilder's division land-acquisition office and an insurance broker's corp-dev team can both buy a $15–40k tool on departmental authority, under the threshold that triggers corporate procurement and the security review. That is the door. Corporate-wide is the 2027 door, and it opens only after SOC 2 + two references.

Every row below therefore names **the business unit, not the company.**

---

## 1. WALL STREET OS

The product sources private companies, scores them (DPI), matches them to buyers, and runs a 7-stage origination pipeline with draft-first outreach. The enterprise buyer is anyone whose job is **finding private companies nobody else has found yet.**

### Tier 1 — Serial acquirers of small private companies (best fit in the entire exercise)

These are the highest-fit accounts because their corp-dev teams do *by hand, in Excel*, exactly what WSOS automates — and they do it dozens of times a year, so the ROI arithmetic is trivial.

| # | Company | Fortune | Business unit to hit | Why it fits | Disqualifier / risk |
|---|---|---|---|---|---|
| 1 | **Arthur J. Gallagher** | **#305** ($13.94B) | Corporate M&A / Merger & Acquisition group | **48 acquisitions in 2024 alone** — the most acquisitive Fortune 500 firm by deal count. They source independent insurance agencies whose principals are aging out with no succession plan. That is *literally* DPI's OwnershipReadiness component (20% weight). | Just digested AssuredPartners ($13.8B, Aug 2025) + Woodruff Sawyer ($1.2B) — integration may freeze tooling spend |
| 2 | **Brown & Brown** | F1000 ($5.9B FY2025 rev., SEC 10-K — clears the ~$2.0B cutoff, well below the $7.4B F500 line; ordinal rank unconfirmed) | M&A / Corporate Development | Same agency-rollup motion, ~30–40 tuck-ins/yr. Closed the $9.8B Accession Risk deal in 2025 | Smaller corp-dev bench; may run sourcing through bankers |
| 3 | **Marsh & McLennan** | **#157** ($26.98B) | **Marsh McLennan Agency (MMA)** — not corporate | MMA is the tuck-in vehicle; corporate MMC is not. Sourcing sub-$50M agencies at volume | MMC corporate IT governance is heavy — stay inside MMA |
| 4 | **Republic Services** | **#252** ($16.59B) | Corporate Development / area tuck-in teams | Rolls up independent local haulers — private, owner-operated, no banker, invisible to Capital IQ. The single best "companies nobody has found" use case outside insurance | Long-cycle industrial buyer; slow procurement |
| 5 | **Waste Management** | **#168** ($25.2B) | Corporate Development | Same motion at larger scale | More centralized than Republic; higher bar |
| 6 | **Roper Technologies** | **#460** ($7.9B) | Corporate Development | The canonical serial acquirer — corp dev *is* the company | Buys $1B+ assets, all banker-intermediated. They are not origination-starved. **Deprioritize** |
| 7 | **Danaher** | **#175** ($24.57B) | Corporate Development | DBS-driven acquirer, disciplined repeatable process | Large-cap targets only; same banker-intermediated problem as Roper |
| 8 | **Emerson Electric** | **#229** ($18.02B) | Corporate Development | Industrial tuck-ins in automation | Post-AspenTech digestion |
| 9 | **Parker Hannifin** | **#213** ($19.85B) | Corporate Development | Long history of industrial tuck-ins | Conservative IT |
| 10 | **HCA Healthcare** | **#59** ($75.6B) | Physician practice / ASC acquisition teams | Buys physician groups and surgery centers — small, private, owner-run | Healthcare compliance overlay on any vendor |

### Tier 2 — Middle-market investment banks (the ICP the README already names)

| # | Company | Fortune | Business unit | Why it fits | Disqualifier / risk |
|---|---|---|---|---|---|
| 11 | **Houlihan Lokey** | F1000 ($2.39B FY2025 / $2.62B FY2026 rev., co. earnings releases — clears cutoff; ordinal rank unconfirmed) | Corporate Finance / sponsor coverage | #1 in US mid-market M&A by deal count; $2.39B advisory fees. Widest private-company coverage universe of any bank | Has a mature internal CRM; you are displacing, not filling a gap |
| 12 | **Jefferies** | **#377** ($10.82B) | Sector coverage teams | Aggressive growth, less legacy tooling than bulge bracket | Sophisticated buyer — will interrogate the DPI methodology |
| 13 | **Raymond James** | **#264** ($15.91B) | Investment banking / private client coverage | Deep mid-market and private-company relationships | Conservative vendor-risk posture |
| 14 | **Stifel Financial** | F1000 ($5.53B FY2025 net revenue, SEC 8-K — clears cutoff. One secondary source claims Fortune 500 #582, but that's internally inconsistent with the $7.4B F500 floor against this revenue figure and is UNCONFIRMED — do not cite the #582 externally until checked against the primary Fortune list) | Investment banking (KBW, Miller Buckfire) | Mid-market coverage; acquisitive itself | — |
| 15 | **Piper Sandler** | Sub-cutoff ($1.9B FY2025 net revenue, co. release — below the ~$2.0B F1000 line; likely OFF-LIST but GAAP total revenue vs. net revenue wasn't cross-checked, so this isn't definitive) | Healthcare / financial services coverage | Deal-count heavy, mid-market native | Small IT budget per team |
| 16 | **Nasdaq** | **#443** ($8.26B) | **Nasdaq Private Market / corporate solutions** | Sells workflow software *to* the buy-side — potential OEM channel | More likely a partner or acquirer than a buyer |

**Explicitly killed — bulge bracket.** Goldman **#35**, Morgan Stanley **#38**, JPMorgan **#12**, Bank of America **#20**, Citigroup **#24**, Wells Fargo **#37**. Two independent walls, either one sufficient:

- **Fit.** Their IB coverage universe is large-cap and already-known. The small private companies this product is good at surfacing sit *below the floor they cover at all*. The only unit inside JPM where private-company origination genuinely matters is **Commercial Banking / Middle Market Banking & Specialized Industries** (~$20M–$500M revenue coverage) — that is the sole theoretical door, and it is still inside JPM.
- **Procurement.** JPMorgan co-founded **TruSight**, the shared utility that assesses financial-services suppliers and syndicates the assessment across banks. Its supplier KPIs name **financial viability** explicitly — a single-founder pre-revenue company fails that screen on its own merits before anyone opens the code. JPM additionally requires AI suppliers to document training data, model development, fairness assessments and ongoing monitoring; that review surfaces the unfired DPI join immediately.

Do not spend a day on these in 2026.

### Tier 3 — Alternative asset managers

| # | Company | Fortune | Business unit | Note |
|---|---|---|---|---|
| 17 | **KKR** | **#145** ($28.89B) | Sourcing / origination | Has in-house origination; buys large |
| 18 | **Apollo Global Management** | **#132** ($32.1B) | Direct origination (credit) | Their entire differentiation is proprietary origination — real thesis alignment, very high bar |
| 19 | **Blackstone** | **#289** ($14.45B) | Sourcing / BXG | Same; also owns Tricon (see §2 Tier 4) |
| 20 | **Carlyle / Ares / TPG / Blue Owl** | Ares $5.60B FY2025 (F1000 tier, confirmed) · TPG $4.67B FY2025 (F1000 tier, confirmed) · Blue Owl $2.87B FY2025 (F1000 tier, confirmed) · Carlyle — no single "total revenue" line found in its FY2025 release; income-before-tax $1.2B at a 24.3% margin implies ~$4.9B but that's a derived estimate, not a reported figure — UNCONFIRMED | Deal origination | Honest note: the *real* WSOS ICP is lower-middle-market PE and search funds, and **those firms are not Fortune-anything.** The Fortune-scale alts have already built this internally |

### Tier 4 — Acquirers and competitors, not customers

| # | Company | Fortune | Why it's here |
|---|---|---|---|
| 21 | **S&P Global** | **#274** ($15.34B) | Owns Capital IQ + Preqin. This is an **exit**, not a customer |
| 22 | **Intercontinental Exchange** | **#324** ($12.64B) | Owns Black Knight + data infrastructure; buys workflow software |
| 23 | **Moody's** | **#465** ($7.72B) | Private-company data (Orbis/BvD). Competitor on the data layer |
| 24 | **MSCI / FactSet / Thomson Reuters** | MSCI $3.13B FY2025 (F1000 tier, confirmed) · FactSet $2.32B FY2025 (F1000 tier, borderline — near the cutoff) · Thomson Reuters $7.47B FY2025 (clears the F500 revenue line by revenue alone, but it's Toronto-domiciled — **OFF the US Fortune list entirely**, same as Colliers below) | Same category — partner or acquirer |

---

## 2. PROPSIGNAL

The product turns distress and ownership signals into a scored "who to call first" list. The enterprise buyer is anyone who **acquires or brokers property at volume and needs to know which owner to touch first.**

### Tier 1 — Production homebuilders → **division land acquisition** (the best door in this document)

Highest-conviction path in the whole list, for one structural reason: **homebuilders decentralize land buying to ~100 division offices, each with its own budget and its own land-acquisition manager.** You are not selling to D.R. Horton. You are selling to the Dallas–Fort Worth division. That is a business-unit sale under the procurement threshold — and if it lands you hold a Fortune 124 logo plus an internal champion who can walk it to the next division.

| # | Company | Fortune | Business unit | Why it fits | Disqualifier / risk |
|---|---|---|---|---|---|
| 25 | **D.R. Horton** | **#124** ($34.25B) | Division land acquisition managers | Purchased **$5.9B of land and finished lots in FY2025**; controls **$26.0B** of lots under contract. #1 builder for 20+ years, 87,000+ closings in 2025. Land teams hunt off-market parcels, entitled land, and distressed developers — the signal engine maps to land sourcing far better than to resale leads | Highly decentralized = 100 separate sales. Also means no single "no" kills you |
| 26 | **Lennar** | **#125** ($34.19B) | Division land teams + Millrose land-banking | 82,500+ closings in 2025. Land-light strategy post-Millrose spin makes *sourcing* the constraint | Millrose structure may move land decisions off-platform |
| 27 | **PulteGroup** | **#239** ($17.31B) | Division land acquisition | #3 builder, diversified across product types | — |
| 28 | **NVR** | **#384** ($10.44B) | Land development / lot-option teams | Pure lot-option model — sourcing *is* the business model | Deliberately asset-light; may see land data as a partner's job |
| 29 | **Toll Brothers** | **#374** ($10.97B) | Land acquisition (luxury) | Luxury/infill land is exactly where off-market distress signal has edge | Smaller land volume |
| 30 | **Taylor Morrison** | **#456** ($8.12B) | Division land teams | Same motion | — |
| 31 | **Meritage · KB Home · Tri Pointe · Century Communities · M/I Homes · LGI · Dream Finders** | Meritage **#554 F1000** (confirmed) · KB Home **#526 F1000** (confirmed) · Tri Pointe $3.4B FY2025 (F1000 tier) · Century Communities $4.1B FY2025 (F1000 tier) · M/I Homes $4.4B FY2025 (F1000 tier) · Dream Finders $4.1B FY2025 (F1000 tier) · **LGI Homes $1.7B FY2025 — below the ~$2.0B cutoff, likely OFF-LIST, not confirmed on the 2026 Fortune 1000** | Division land teams | Same motion, smaller. **Better first customers than the top five** — faster decisions, less procurement | Smaller budgets |

### Tier 2 — Commercial brokerage and investment sales

| # | Company | Fortune | Business unit | Why it fits | Disqualifier / risk |
|---|---|---|---|---|---|
| 32 | **Marcus & Millichap** | **OFF-LIST, definitively.** $755M TTM revenue — public (NYSE: MMI) but roughly a third of the ~$2.0B Fortune 1000 floor. Not Fortune-anything. The `F1000*` tag on this row was simply wrong; correcting it here. **This does not change the priority ranking below** — the fit case for M&M was always the productivity-multiplier argument, not Fortune status — but the "Fortune-scale proof point" framing implicit in calling it an enterprise target needs to drop out of any pitch | Private client group / research | **The best pure CRE fit in the list.** ~1,700 agents whose entire job is cold-calling private middle-market property owners. Owner-intent scoring is a direct productivity multiplier | Thin margins, tight tech budget; already runs proprietary owner databases |
| 33 | **CBRE Group** | **#109** ($40.55B) | Investment Properties / Valuation & Advisory | Largest CRE firm on earth at $40.55B | Large internal data-science org; long enterprise cycle. **Not a 2026 target** |
| 34 | **JLL** | **#164** ($26.12B) | Capital Markets | Same scale case | JLL Technologies builds in-house |
| 35 | **Cushman & Wakefield** | **F500, not F1000.** $10.3B FY2025 revenue (SEC 10-K) clears the $7.4B Fortune 500 floor — the original `F1000*` tag undersold this one; it's a Fortune 500 company. Ordinal rank unconfirmed | Capital Markets | Rebuilding after a lean cycle; more open to outside tooling than CBRE/JLL | Cost discipline is the current mandate |
| 36 | **Newmark** | F1000 ($3.3B FY2025 rev., SEC 10-K — clears cutoff; ordinal rank unconfirmed) | Capital Markets | $70.4B investment sales in 2025 (#4 nationally) | — |
| 37 | **Colliers** | **OFF-LIST — confirmed foreign-domiciled.** $5.56B FY2025 revenue would clear the cutoff on revenue alone, but Colliers is Toronto-headquartered and not eligible for the US Fortune list, same issue as Thomson Reuters above | Capital Markets | $69.5B investment sales 2025, up from $59.8B | Canadian-domiciled — not on the US Fortune list |

### Tier 3 — Residential brokerage platforms (sell as a *channel*, not as seats)

The play is not selling 340,000 seats. It is licensing PropSignal as an agent-facing add-on the platform resells.

| # | Company | Fortune | Business unit | Why it fits | Disqualifier / risk |
|---|---|---|---|---|---|
| 38 | **Compass International Holdings** (Compass + Anywhere, closed Jan 2026) | Standalone Compass FY2025 revenue was ~$1.6–1.69B — below cutoff alone. Post-merger pro-forma quarterly run-rate (Q1 2026 combined ~$2.7B/quarter) implies the combined entity will clear Fortune 500 revenue going forward, but a Fortune list is built off *prior full-year* actuals, so the combined entity won't appear on a ranked Fortune list until 2027 (off FY2026 results). Moot either way — row is killed below on product-conflict grounds, not Fortune status | Product / agent tools | ~340,000 agents, enormous distribution — **but Compass already ships "Likely-to-Sell,"** an in-house model flagging homeowners with listing intent inside 12 months, and as of July 2026 is deploying that platform across the acquired Anywhere brands | **KILLED. They built the product.** No standalone subscription, no API license, no per-seat pricing for non-Compass agents — it is a recruiting moat, not a product line, so they neither license it out nor license one in. Revisit trigger and current check: see §8 Trigger 2 (not fired as of 2026-08-28) |
| 39 | **eXp World Holdings** | F1000 ($4.8B FY2025 rev., co. release — clears cutoff comfortably on commission pass-through volume; ordinal rank unconfirmed) | Agent services | Cloud-native, buys agent-facing tools, moves fast | Agent-funded tooling model — they will want it free to them |
| 40 | **Keller Williams** | **UNVERIFIABLE — treat as off-list.** Private, does not disclose consolidated annual revenue (only sales-volume/transaction-count metrics are public); Fortune requires public financial disclosure to rank a company. No revenue figure exists to check against the cutoff | KW Labs / Command | Builds in-house but partners at the data layer | Private; build-first culture |
| 41 | **RE/MAX Holdings** | **OFF-LIST, definitively.** $291.6M FY2025 revenue (SEC/co. release) — franchise-royalty model, not eXp's commission-pass-through model, so revenue stays tiny despite brand scale. Far below the ~$2.0B cutoff | Booj / agent tech | Franchise model = fast distribution once signed | Small revenue base, tight budget |
| 42 | **HomeServices of America** (Berkshire **#7**) | via BRK | Brokerage operations | Berkshire subsidiary autonomy — the operating company decides, no Omaha approval needed | Conservative operator |

### Tier 4 — **Explicitly deprioritized: institutional single-family rental**

The target set that looks perfect and is actually dead in 2026. **Do not spend a week here.**

| # | Company | Fortune | Why it's killed for 2026 |
|---|---|---|---|
| 43 | **Invitation Homes** | F1000 **#990** (confirmed — Fortune's 2026 company-ranking data; FY2025 total revenue $2.729B, co. Q4/FY2025 earnings release) | Guiding to **$250M of wholly-owned acquisitions against $550M of dispositions in 2026** — turning **net seller**. They do not need more acquisition leads |
| 44 | **AMH (American Homes 4 Rent)** | **OFF-LIST, confirmed.** FY2025 total revenue $1.85B (co. 10-K/earnings release) — below the ~$2.0B F1000 cutoff. Fortune's own ranking data carries zero `fortune500`-list entries for AMH at any point 2020–2026 (only a "Best Large Workplaces" entry) | Shifted off scatter-site buying to build-to-rent — **92% of Q3-2025 acquisitions came from its own in-house homebuilder**. There is no sourcing problem to sell into |
| 45 | **Progress Residential** (Pretium) | Private | 90,000+ homes across 30 metros, same industry-wide shift away from scatter-site |
| 46 | **Tricon Residential** (Blackstone **#289**) | via BX | Same |

*Revisit only if the scatter-site acquisition cycle turns — watch INVH quarterly guidance as the trigger. See §8 Trigger 1 for the current-quarter check (not fired as of 2026-08-28).*

### Tier 5 — Data and servicing incumbents: partners, competitors, or acquirers

| # | Company | Fortune | Relationship |
|---|---|---|---|
| 47 | **CoStar Group** | F1000 **#879** (confirmed — Fortune's 2026 company-ranking data; FY2025 revenue $3.2B, +19% YoY, co. earnings release) | **The acquirer, not the customer.** Owns Homes.com / Apartments.com / LoopNet; buys exactly this category |
| 48 | **Fidelity National Financial** | **#290** ($14.45B) | Title + property data — competitor on the data layer |
| 49 | **First American Financial** | F1000 **#504** (confirmed — Fortune's 2026 company-ranking data; sits just outside the top-500 cutoff despite FY2025 revenue of $7.5B, +22% YoY, co. earnings release — Fortune's ranking evidently uses a slightly different revenue definition than the headline figure) | Same; also runs a data-licensing business you could *buy from* |
| 50 | **ICE (Black Knight)** | **#324** ($12.64B) | Owns the mortgage-servicing data spine. Competitor or supplier |
| 51 | **Cotality (ex-CoreLogic)** | Private | Property-data incumbent — supplier or competitor |
| 52 | **Rocket · UWM · Mr. Cooper · PennyMac** | Rocket **#527 F1000** (confirmed; FY2025 GAAP total revenue $6.7B, incl. ~3 months of the $14.2B Mr. Cooper acquisition that closed Oct 2025) · PennyMac Financial Services **#751 F1000** (confirmed; FY2025 total net revenue $2.0B) · UWM Holdings — **OFF-LIST currently.** Last appeared on Fortune's list in 2022 (#840); absent 2023–2026 despite $3.2B reported FY2025 revenue — Fortune's revenue definition (likely ex-gain-on-sale marks) evidently diverges from UWM's headline figure, not independently resolved here · Mr. Cooper Group — **OFF-LIST / absorbed.** Last appeared 2023 (#992), absent 2024–2026, and moot going forward: acquired by Rocket for $14.2B in Oct 2025, no longer an independent filer | **They own delinquency data — they ARE the distress signal.** Data-partnership conversation, not a software sale |

---

## 3. The five accounts to actually work first

Everything above is the map. This is the route — ranked by *probability of a signed pilot before 2026 year-end*, which is a different ranking than company size.

1. **Arthur J. Gallagher — Corporate M&A** (WSOS). 48 deals a year, an aging-principal sourcing problem, and DPI's OwnershipReadiness component is a literal description of their thesis. Best ROI arithmetic in the document.
2. **D.R. Horton — one division land-acquisition office** (PropSignal). $5.9B of land bought last year, decentralized budget, business-unit decision. Pick a division in a metro you can drive to.
3. **Marcus & Millichap — private client group** (PropSignal). 1,700 agents cold-calling owners; direct productivity multiplier, and the company is small enough to decide quickly.
4. **Republic Services — corporate development** (WSOS). Rolling up invisible owner-operated haulers. Nobody is selling them origination software.
5. **A Fortune-1000 builder** — Century Communities, Dream Finders, or M/I Homes — **land acquisition** (PropSignal). Deliberately smaller: the first reference logo should be winnable, and a Fortune 1000 builder still reads as an enterprise proof point.

## 4. What has to be true before any of this converts

Ordered, because they gate each other:

1. **PropSignal P0-1 / P0-2 closed** — real Supabase Auth, per-user JWT, RLS enforced. Until then no enterprise link can leave your hands and no security questionnaire can be answered honestly.
2. **Wall Street OS cross-layer join fires** — DPI currently sorts by which connector found the row. Selling a proprietary index that doesn't compute is the one failure mode that ends a relationship permanently.
3. **SOC 2 Type 2** — roughly a 6-month observation window. Start the clock now or every 2027 conversation stalls in the same place.
4. **Two named reference customers**, ideally from the existing Auctus pipeline. Enterprise buyers do not go first.
5. **A one-page security summary** you can send *before* the questionnaire arrives. Cheapest item on this list, biggest cycle-time saving.

---

## 5. Decision-maker research — the five priority accounts (IN PROGRESS, 2026-08-27)

Goal checklist requires, per priority account: a named decision-maker with title, and a direct
phone or verified email, cleared through the normal BMW verification gate (no fabricated
contacts, no padding). **4 of 5 found so far — one F1000 builder remains for a future run.**

### Arthur J. Gallagher — Corporate M&A — FOUND, confidence: MODERATE, not outreach-ready

**David Bauer** — Vice President, Mergers & Acquisitions, Northeast & Mid-Atlantic Regions,
Arthur J. Gallagher & Co. Based in the NYC / Albany, NY corridor.

- **How found:** founded and ran Capital Bauer Insurance Agency (Albany, NY) for 30+ years;
  Gallagher acquired it Jan 2012 and he stayed on inside Gallagher's regional M&A sourcing
  organization — the exact "we buy independent agencies" motion Tier 1 #1 above describes.
- **Title confidence: MODERATE.** Sourced from ZoomInfo + RocketReach listings (aggregator
  data, not a primary Gallagher source). His public LinkedIn profile (linkedin.com/in/davidrbauer)
  confirms current employer "Gallagher" and location "New York City Metropolitan Area" but the
  logged-out public page does not surface a title, so the specific M&A title is **unconfirmed
  as of today** — verify he still holds it before using it in a pitch.
- **Phone — best available, verified live:** (518) 869-3535 — the Capital Bauer Gallagher
  branch office, 500 New Karner Rd, Albany, NY 12205. Confirmed as an active listing as of
  July 2026 (Yelp). This is a branch line, not a personal direct extension — ask for David
  Bauer by name.
- **Email — NOT verified.** Gallagher's dominant email pattern is `first_last@ajg.com` (per
  Clay/LeadIQ pattern data, ~84% of the domain), implying `david_bauer@ajg.com` — this is a
  pattern guess, not a confirmed mailbox. Do not use in outreach until deliverability-checked.
- **Gate status: PARTIAL.** Name + a live, publicly-confirmed branch phone clears the "direct
  phone" bar at branch-line resolution; title and email do not yet clear verification. Log as
  a lead, not as outreach-ready.

### D.R. Horton — one division land-acquisition office — FOUND, confidence: MODERATE, not outreach-ready

**Sarah Rietmulder, MSF** — Director of Land Acquisition, D.R. Horton **Eastern Pennsylvania
Division**. Region covers the Philadelphia suburbs (Bucks/Montgomery County corridor),
NJ/NY/PA-reachable per the goal's radius, and sits one tier below the Tier-1 #25 D.R. Horton
national entry — exactly the decentralized business-unit door the strategy calls for.

- **How found:** a LinkedIn promotion post ("D.R. Horton Eastern Pennsylvania" company page)
  announcing her promotion to Director of Land Acquisition for the division, cross-confirmed
  by a ZoomInfo listing titled "Director, Land Acquisition at D.R. Horton." Two independent
  sources agreeing on name + title.
- **Title confidence: MODERATE.** Both sources are aggregator/social listings, not a primary
  D.R. Horton org chart or press release. LinkedIn's logged-out public page blocks direct
  fetch (HTTP 999 — same bot wall hit on the Gallagher pass), so the title could not be
  re-confirmed against her live profile today.
- **Phone — best available, verified live:** (215) 375-5075 — the Eastern Pennsylvania
  Division office, 2060 Detwiler Rd Suite 103, Harleysville, PA 19438. Confirmed via two
  independent directory listings (Yellow Pages + a second aggregator) returning the identical
  address and number. One of those listings mislabels the same office "Central Pennsylvania"
  — a naming inconsistency in the source data, not a different office (same street address).
  This is a branch line, not a personal direct extension — ask for Sarah Rietmulder by name.
- **Email — NOT verified.** ZoomInfo shows a masked address (`s***@drhorton.com`) behind its
  paywall — confirms the domain pattern, not a usable mailbox. Do not use in outreach until
  deliverability-checked.
- **Gate status: PARTIAL.** Name + a live, publicly-confirmed branch phone clears the "direct
  phone" bar at branch-line resolution; title and email do not yet clear verification — same
  bar and same limitation as the Gallagher lead above. Log as a lead, not as outreach-ready.

### Marcus & Millichap — Private Client Group / Research — FOUND, confidence: MODERATE-HIGH, not outreach-ready

**John Chang** — Senior Vice President, Chief Intelligence & Analytics Officer (formerly SVP /
National Director, Research & Advisory Services), Marcus & Millichap. Based in Phoenix, AZ;
company HQ in Calabasas, CA. He owns exactly the "research" half of row 32's entry-point
rationale — runs the firm's research and market-intelligence platform that feeds the ~1,700
private-client-group agents doing the cold-calling this deal thesis targets.

- **How found:** Marcus & Millichap's own official leadership bio page
  (marcusmillichap.com/about-us/leadership/john-chang) — a **primary source**, stronger than the
  aggregator-only title confirmation on the two prior entries. A 2025-04 company press release
  ("Senior Management Reorganization") independently confirms he was promoted from National
  Director of Research Services to Chief Intelligence & Analytics Officer, and TheOrg's public
  org chart cross-confirms the research-leadership title.
- **Title confidence: MODERATE-HIGH.** Confirmed on the company's own site, unlike Gallagher/D.R.
  Horton above which relied solely on aggregator listings. The one open question is whether the
  April 2025 promotion changed his day-to-day authority over the Private Client Group specifically
  (the title is now analytics-wide, not PCG-specific) — verify current scope before pitching.
- **Phone — best available, verified live, primary-source-confirmed:** (818) 212-2250 — Marcus &
  Millichap corporate HQ, 23975 Park Sorrento Suite 400, Calabasas, CA 91302. Confirmed directly
  from marcusmillichap.com's own office-directory page (primary source, not just an aggregator),
  AND independently listed by a people-data aggregator (success.ai) as John Chang's own contact
  number — two independent sources landing on the identical number is a stronger cross-check than
  either prior entry got. This is the corporate main line, not a personal direct extension — ask
  for John Chang by name.
- **Email — NOT verified.** success.ai lists `john.chang@marcusmillichap.com` (first.last pattern)
  — plausible and consistent with the domain, but aggregator-sourced and not deliverability-checked.
  Do not use in outreach until verified.
- **Gate status: PARTIAL.** Name + title clear at a higher confidence than the two prior entries
  (primary-source bio, not aggregator-only); phone clears at HQ-line resolution with unusually
  strong cross-confirmation. Email still fails verification. Log as a lead, not as outreach-ready.

### Republic Services — Corporate Development — FOUND, confidence: MODERATE-HIGH, not outreach-ready

**Brian Bales** — Executive Vice President, Chief Development Officer, Republic Services, Inc.
Corporate HQ: 18500 N Allied Way, Phoenix, AZ 85054. He is the company's own named owner of the
exact function row 4's thesis targets: per his official bio, he is responsible for "maximizing
the Company's external growth opportunities" — recycling centers, landfill gas/renewable energy
projects, and **~$100 million in tuck-in acquisitions each year**. That last figure is a direct,
primary-source confirmation of the deal thesis ("rolls up independent local haulers ... no
banker") — this isn't an inferred fit, Republic Services itself describes the exact motion.

- **How found:** Republic Services' own investor-relations management bio page
  (investor.republicservices.com/management/brian-bales) — a **primary source**, same tier as the
  Marcus & Millichap leadership-page confirmation and stronger than the two aggregator-only
  entries (Gallagher, D.R. Horton). Independently cross-confirmed by Crunchbase, TheOrg, and
  Comparably, all agreeing on "EVP, Chief Development Officer." Career history checks out: VP
  Corporate Development 1998–Dec 2008, EVP Business Development Dec 2008–Feb 2015, EVP Chief
  Development Officer since Feb 2015 — 20+ years in the same functional lineage, not a lateral
  guess.
- **Title confidence: MODERATE-HIGH.** Primary-source company bio plus three independent
  aggregator cross-confirmations (Crunchbase, TheOrg, Comparably) all agree. One data-quality flag
  worth logging: a LeadIQ contact-directory listing mislabels him "Chief Executive Officer" (wrong
  — Jon Vander Ark is CEO) — a reminder that aggregator data on this account is noisy and the
  primary-source title is the one to trust.
- **Phone — best available, verified live, primary-source-confirmed:** (480) 627-2700 — Republic
  Services corporate headquarters, 18500 N Allied Way, Phoenix, AZ 85054. This is the telephone
  number listed on the cover page of Republic Services' own SEC 10-K filings (a regulatory
  primary source, the strongest phone provenance of any of the four entries so far), independently
  matched by the investor-relations site and multiple business directories. This is the corporate
  main line, not a personal direct extension — ask for Brian Bales by name.
- **Email — NOT verified, and pattern itself is ambiguous.** Unlike the prior three entries where
  aggregator data agreed on one dominant pattern, LeadIQ's own data here is split between two
  competing domain patterns (`LastF@repsrv.com` and `FLast@republicservices.com`) with no clear
  majority — too unreliable to state a specific guessed address without risking a bounce. Do not
  guess an email for this account; verify domain pattern from a paid seat or direct outreach
  response before attempting email.
- **Gate status: PARTIAL.** Name + title clear at the same higher confidence tier as Marcus &
  Millichap (primary-source company bio, multi-source corroborated); phone clears at HQ-line
  resolution with regulatory-filing-grade provenance. Email fails verification — worse than the
  other three entries, since even the pattern is contested. Log as a lead, not as outreach-ready.

### M/I Homes — Land Acquisition — FOUND, confidence: MODERATE, not outreach-ready

**Thomas S. Lofquist** — Vice President, Land, M/I Homes, Inc. Corporate HQ: 4131 Worth Ave
Suite 500, Columbus, OH 43219. He is the company-wide head of land acquisition — a stronger
entry point than a single division office, since it's one call reaching the person who owns the
function nationally rather than guessing which division to approach first.

- **How found:** Two independent aggregators (ZoomInfo, and a LinkedIn public-post snippet
  titled "Thomas Lofquist — Vice President Land — M/I HOMES OF...") agree on the title. Tried
  M/I Homes' own investor-relations "Officers & Directors" page first (the primary-source
  approach that worked for Chang and Bales) — it did not surface him, because VP-Land is a
  corporate operational role, not an SEC Section 16 executive officer, so it never appears in
  proxy/10-K officer listings. Also tried SEC EDGAR full-text search for "Lofquist" — no hits.
  No primary-source confirmation exists for this title; this is aggregator-tier confidence, the
  same tier as the Gallagher and D.R. Horton entries above.
- **Title confidence: MODERATE.** Two independent aggregator sources agree, but neither is the
  company itself, and his career background (prior Division Manager / Regional Sales Manager at
  Ryan Homes, Division President at Drees Homes) is consistent with a senior land role but does
  not itself confirm current scope.
- **Phone — best available, verified live:** (614) 418-8000 — M/I Homes corporate headquarters,
  4131 Worth Ave Suite 500, Columbus, OH 43219. Confirmed via five independent sources (BBB,
  corporateoffice.com, corporateofficehq.com, GlobalData, Yellow Pages) all returning the
  identical number — the strongest phone cross-confirmation of any entry in this section, though
  it is a corporate main line, not a personal direct extension. Ask for Thomas Lofquist by name.
- **Email — NOT verified.** ZoomInfo shows a masked address (`t***@mihomes.com`) behind its
  paywall, consistent with a first-initial-last domain pattern (`tlofquist@mihomes.com`) — a
  plausible guess, not a confirmed mailbox. Do not use in outreach until deliverability-checked.
- **Region note:** unlike D.R. Horton's Eastern PA division, M/I Homes does not currently operate
  in NJ, NY, or PA (confirmed markets: OH, IN, IL, MN, MI, FL, TX, NC, TN, plus Austin/Charlotte/
  Raleigh/San Antonio metros) — checked against the company's own market list. This does not
  disqualify the account for a national SaaS product (PropSignal isn't a regional D2D lead), but
  it does mean there is no regionally-local branch office to fall back on if the corporate line
  doesn't connect — HQ is the only verified number for this account.
- **Gate status: PARTIAL.** Name + a live, multi-source-confirmed HQ phone clears the "direct
  phone" bar at HQ-line resolution; title carries aggregator-only confidence (tried and failed to
  find a primary source) and email does not clear verification. Log as a lead, not as
  outreach-ready.

---

## 6. Warm-path mapping — the five priority accounts (2026-08-28)

Cross-referenced all five named decision-makers (David Bauer/Gallagher, Sarah Rietmulder/
D.R. Horton, John Chang/Marcus & Millichap, Brian Bales/Republic Services, Thomas Lofquist/
M/I Homes) and all five company names against both CRMs Kenneth actually has:

- `areas/network/contacts/` (extro — 137 individual contact files, personal 1:1 network)
- `areas/network/alumni/pipeline.md` + `unverified.md` + `events.md` (pirate — Seton Hall
  alumni CRM, ~2,300 lines combined)

**Method:** grepped both trees for each of the five full names, each of the five company
names (plus common variants — "DR Horton," "MI Homes," "Marcus and Millichap"), and a set
of industry-adjacent keywords (insurance brokerage, homebuilder/land acquisition, commercial
real estate brokerage — CBRE/Cushman/JLL/Colliers — waste/environmental services, corporate
development).

**Result: zero direct hits.** No contact in either CRM works at, or is named alongside,
any of the five companies. No contact shares a name with any of the five decision-makers.

**Closest adjacent contacts found (NOT warm paths — logged so nobody re-derives this):**

| Contact | Firm/role | Why it's adjacent, and why it doesn't count |
|---|---|---|
| Andrew Mancini | President of Development & Construction, Greek Real Estate Partners; 2026 President, NJ CREDA | NJ real-estate development, but Greek REP is a private developer, not a public homebuilder — no link to D.R. Horton or M/I Homes |
| Emily Wood | COO, Trivium Real Estate Advisors | Real estate advisory, not brokerage-of-record — no link to Marcus & Millichap |
| Daniel Kennedy | President & CEO, Colliers Engineering & Design | Same brand family as Colliers (CRE brokerage) in name only — Colliers Engineering & Design is a separate, independent engineering firm, not the Colliers brokerage house, and has no relationship to Marcus & Millichap |
| Ayisha Miles | CEO, NAIOP New Jersey / NJ CREDA | Runs the NJ commercial real estate trade association — a plausible *future* door into the broader CRE developer/broker community, but not a hop to any of the five named accounts |
| Matt Schlindwein | Director of Operations, CREDA NJ | Same association, same caveat as Miles |
| Mark Kuehn | Principal, The DAK Group; Founding Chairman, ACG NJ | NJ middle-market M&A convening node — closest thing to a corp-dev hop, but DAK and ACG NJ have no documented tie to Gallagher's or Republic Services' M&A teams specifically |

None of the six clears "inside the account or one hop away" — they are same-industry, not
same-company or same-deal. Recording them here (rather than silently dropping the search)
so a future pass doesn't re-run this exact grep sweep from zero.

**Conclusion:** no warm path exists today for any of the five priority accounts. The two
CRMs that exist are NJ real-estate-development and Seton Hall alumni networks — neither
has organic reach into insurance-brokerage M&A (Gallagher), production homebuilder land
teams (D.R. Horton, M/I Homes), national CRE brokerage research/PCG (Marcus & Millichap),
or a waste-services corp-dev office (Republic Services). This is a genuine gap, not a
search failure — extending it would require either (a) LinkedIn 2nd-degree search against
Kenneth's own connections (outside CRM scope, would need Kenneth or extro's LinkedIn access
directly), or (b) treating the NJ CREDA/NAIOP relationship (Miles, Schlindwein, Mancini) as
a long-horizon door into the broader CRE community that might eventually produce one indirect
intro — not a near-term warm path to any of the five named individuals.

**Recommendation:** the next unchecked objective (draft first-touch outreach for the top two
accounts) should proceed as a cold approach, not a warm intro — there is nothing to route
it through.

---

## 7. First-touch outreach drafts — top two accounts only (2026-08-28)

Goal checklist's next objective, scoped exactly as written: **top two accounts only**
(§3 ranking — #1 Gallagher, #2 D.R. Horton), **draft-only, never send.**

**Reachability constraint that shapes both drafts:** per BMW's lesson ledger
(`bin/loops/lessons/bmw-sourcing.md`, les-00003), an unreachable channel should not be
treated as if it clears the gate. Both accounts carry a **verified phone** (branch/HQ
main line, confirmed live, ask for the person by name) but an **unverified email**
(pattern guess in both cases — Gallagher's is a guessed pattern off aggregator data,
D.R. Horton's is a masked ZoomInfo address implying a pattern). That makes **phone the
primary channel for both** — the call script below is the actual first touch. The email
draft is included as a queued backup only, explicitly marked not to send until the
address clears deliverability verification (a paid data seat, or a reply-derived address
from the call).

No warm path exists for either account (§6) — both proceed cold.

### Account 1 — Arthur J. Gallagher, Corporate M&A / Wall Street OS

**Target:** David Bauer, VP M&A, Northeast & Mid-Atlantic Regions. **Phone (primary
channel):** (518) 869-3535 — Capital Bauer Gallagher branch office, Albany, NY. Branch
line, not a direct extension — ask for David Bauer by name.

**Call script — cold open (~30 sec), if he answers or a gatekeeper puts you through:**

> "Hi, this is Kenneth Lionel calling for David Bauer. I'll be quick — I work with corp-dev
> teams that run a high-volume acquisition motion, and Gallagher's regional M&A group is
> doing something like 48 deals a year company-wide. The pain point I solve is finding the
> next proprietary agency — the ones where the principal is aging out with no succession
> plan — before it goes to auction and the multiple gets bid up. Is that still the kind of
> sourcing gap on your desk, or has that moved to someone else on the team?"

**If voicemail (~20 sec):**

> "David, Kenneth Lionel calling. I work with acquisitive corp-dev teams on proprietary deal
> sourcing — specifically surfacing agencies with a succession gap before they hit a
> competitive process. Given Gallagher's pace of tuck-ins, thought it was worth a fifteen-
> minute conversation. My number is [Kenneth's outbound line] — or I'll try again in a few
> days. Thanks."

**The number he'll ask "so what":** don't lead with it on the call, have it ready if asked.
One incremental proprietary agency sourced per year, avoiding a one-turn-of-EBITDA auction
premium on a $10M-EBITDA target at the evidenced ~9–11x range, is worth roughly $10M. A
$60–120k software license is rounding error against that — cite the AJG's-own-CFO figures
(Q2 2026 earnings call) if pressed on the multiple, not the modelled savings mechanic, which
stays labeled an assumption (per the pressure-test note in deals.json).

**Backup email (queued, NOT verified, do not send):**

Subject: proprietary agency sourcing ahead of the auction

David — Kenneth Lionel here. I work with acquisitive corp-dev teams on one specific gap:
finding the next independent agency with an aging, unsuccessioned principal before it goes
to a competitive process. At Gallagher's pace — every incremental proprietary find avoids a
full-turn EBITDA premium versus an auctioned deal — the arithmetic works even at a modest
hit rate. Worth 15 minutes? I'll follow up by phone either way.

Kenneth Lionel
Auctus Systems & Ops
[physical mailing address]
Reply STOP to opt out.

> **DO NOT SEND.** Address is `david_bauer@ajg.com` — a pattern guess (Clay/LeadIQ ~84%
> domain pattern), not a confirmed mailbox. Title itself is aggregator-sourced, not
> primary-confirmed (see §5). Hold until the phone call either confirms the address or
> produces a reply-derived one.

### Account 2 — D.R. Horton, Eastern PA Division / PropSignal

**Target:** Sarah Rietmulder, Director of Land Acquisition, D.R. Horton Eastern
Pennsylvania Division. **Phone (primary channel):** (215) 375-5075 — Eastern PA Division
office, Harleysville, PA. Branch line, not a direct extension — ask for Sarah Rietmulder by
name.

**Call script — cold open (~30 sec):**

> "Hi, this is Kenneth Lionel calling for Sarah Rietmulder. I'll be brief — I work with
> division-level land acquisition teams at production homebuilders, specifically on
> surfacing off-market and distressed parcels before they hit MLS or a broker list. D.R.
> Horton's Eastern PA division is obviously buying at real volume — is finding parcels
> earlier still something your team is chasing manually, or has that changed?"

**If voicemail (~20 sec):**

> "Sarah, Kenneth Lionel calling. I work with division land teams on surfacing off-market
> parcels and owner-intent signals ahead of the broker list — something worth a short call
> given the volume your division is running. My number is [Kenneth's outbound line], or
> I'll try again in a few days. Thanks."

**Framing note, keep to the call:** the pitch leans on the evidenced spend base — $8.5B
FY2025 land investment across 92 divisions, ~$92M/division/year (D.R. Horton's own FY2025
10-K + Q4 earnings call) — not on the 2% price-edge figure, which stays an explicit
assumption on this call, never attributed to D.R. Horton. Frame it as "if this shaves even
a small percentage off sourcing cost or timeline" rather than citing a number DHI never
disclosed.

**Backup email (queued, NOT verified, do not send):**

Subject: off-market parcels ahead of the broker list

Sarah — Kenneth Lionel here. I work with division-level land acquisition teams at
production homebuilders on one specific gap: surfacing off-market and distressed parcels —
with an ownership/intent read — before they reach a broker's list. Given the volume your
division is running, even a modest edge on timing or price is worth real dollars. Worth 15
minutes? I'll follow up by phone either way.

Kenneth Lionel
Auctus Systems & Ops
[physical mailing address]
Reply STOP to opt out.

> **DO NOT SEND.** Address pattern is unconfirmed — ZoomInfo shows only a masked
> `s***@drhorton.com`, so even the domain pattern (first-initial-last vs. first.last) isn't
> established. Title is aggregator/social-only, not primary-confirmed (see §5). Hold until
> the phone call either confirms the address or produces a reply-derived one.

### What this does not do

This does not mark either account outreach-ready — that status still requires a verified
email or a completed call. It gives Kenneth a script to place two verified-reachable calls
today. Both scripts avoid citing any unevidenced figure as if D.R. Horton or Gallagher
disclosed it (the 2% land edge and the EBITDA-avoidance mechanic stay framed as the caller's
assumption, per the pressure-test flags already logged in `deals.json`).

---

## 8. Trigger watch — revisit conditions on the two killed rows (2026-08-28)

Two rows in this list are killed for 2026, not permanently. Each carries a named,
checkable trigger. Checked both this pass against the most recent primary source
available; **neither has fired.** Re-check on the cadence noted per trigger, not every
night — this is a quarterly-cycle watch, not a daily one.

### Trigger 1 — INVH flips to net buyer (unkills Tier 4, rows 43–46: Invitation Homes,
AMH, Progress Residential, Tricon)

**Status: NOT FIRED, and moved further from firing this quarter.** Invitation Homes' Q2
2026 earnings call (2026-08-07) left full-year 2026 acquisition guidance **unchanged** at
$250M wholly-owned (homebuilder-sourced) + $100M via JV, while **raising** full-year
disposition guidance by $300M at the midpoint to $850M — a wider net-seller gap than the
$250M/$550M figure this list was built on, not a narrower one.

One forward-looking data point worth tracking, not acting on: management said on the same
call it expects a **"thaw" in the acquisition market** — more sellers and smaller
portfolios coming to market as regulatory uncertainty settles. That is a stated
expectation, not a guidance change. The check that actually fires this trigger is a future
quarter where **acquisition guidance is raised or disposition guidance is cut** —
watch the Q3 2026 print (due ~early November 2026) for that, not the "thaw" language
itself.

**Next check:** INVH Q3 2026 earnings release, ~2026-11.

### Trigger 2 — Compass opens the "Likely-to-Sell" / Home Platform stack to non-Compass
agents (unkills row 38, Compass International Holdings, Tier 3)

Correction to the goal checklist's own numbering: this list's current row count has
Compass at **#38** (Tier 3), not #50 — #50 is ICE/Black Knight (Tier 5), an unrelated
row. Logging the correct row rather than silently matching a wrong number.

**Status: NOT FIRED.** Compass's Q2 2026 materials (earnings slides, 2026-08) show the
platform rollout is still expanding **internally** — nearly 50,000 more owned-brokerage
agents get access by end of September 2026 (~80,000 total), with **franchise agents**
(still Compass-affiliated, not outside brokerages) slated for **early 2027**. No
disclosure of an API, license, or per-seat product for agents outside the Compass/Anywhere
network. The kill reason from row 121 — "no standalone subscription, no API license, no
per-seat pricing for non-Compass agents" — still holds exactly as stated.

The real thaw signal to watch for is not "more Compass agents get the tool" (that's the
status quo direction) but **Compass or Anywhere announcing any external licensing,
franchise-outside, or API surface** for Likely-to-Sell / Make-Me-Sell. Nothing in the
2026-08 materials points that direction.

**Next check:** Compass Q3 2026 earnings call (~2026-11) and any product/press
announcement in between — this one can move on non-earnings news, so a quarterly-only
check could miss it; a standing WebSearch for "Compass Likely to Sell license API" is
cheap enough to run at each monthly BMW pass on this goal, if the goal is reactivated.

---

## Sources

- [Fortune Announces 2026 Fortune Global 500 List](https://fortunemedia.mediaroom.com/2026-07-28-Fortune-Announces-2026-Fortune-Global-500-List)
- [List of Fortune 500 Companies (2026) — US500](https://us500.com/fortune-500-companies)
- [Builder 100 — the builders leading the nation in closings](https://www.builderonline.com/builder-100/the-5-home-builders-leading-the-nation-in-closings)
- [D.R. Horton FY2025 land purchases — SEC DEF 14A](https://www.sec.gov/Archives/edgar/data/882184/000088218425000114/dhi-20251210.htm)
- [Arthur J. Gallagher FY2025 annual report — acquisition counts](https://www.sec.gov/Archives/edgar/data/354190/000035419026000103/ajg014803-ars.htm)
- [Gallagher $1.2B Woodruff Sawyer acquisition](https://www.insurancebusinessmag.com/us/news/breaking-news/gallagher-pushes-out-wtw-brown-and-brown-with-1-2-billion-broker-acquisition-527262.aspx)
- [Invitation Homes 2026 acquisition/disposition guidance — CoStar](https://www.costar.com/article/2124697328/nations-largest-single-family-rental-landlord-changes-tack)
- [AMH build-to-rent acquisition shift — HousingWire](https://www.housingwire.com/articles/road-act-btr-deal-flow/)
- [Compass–Anywhere merger close, January 2026](https://247wallst.com/investing/2026/08/18/opendoor-is-down-42-in-2026-how-does-it-compare-to-housing-competitors-like-offerpad-and-compass/)
- [2026 Top CRE Brokerage Firms — Commercial Property Executive](https://www.commercialsearch.com/news/top-commercial-real-estate-brokerage-firms/)
- [US M&A activity insights, June 2026 — EY](https://www.ey.com/en_us/insights/mergers-acquisitions/m-and-a-activity-report)
- [Navigating the Fortune 500 procurement process for enterprise SaaS vendors](https://www.getmonetizely.com/articles/how-to-navigate-the-fortune-500-procurement-process-for-enterprise-saas-vendors)
- [SOC 2 for enterprise clients — sales-cycle impact](https://www.brightdefense.com/resources/soc-2-for-enterprise-clients/)
- Internal: `JARVIS/wiki/pages/entities/propsignal-ai.md` (Ultron audit, 7 P0s) · `Downloads/wall-street-os/SPEC.md` (DPI weights, iteration-0 status)
- [Invitation Homes Q4/FY2025 results](https://www.businesswire.com/news/home/20260218809149/en/Invitation-Homes-Reports-Fourth-Quarter-and-Full-Year-2025-Results) · [Fortune company profile: Invitation Homes](https://fortune.com/company/invitation-homes/)
- [American Homes 4 Rent FY2025 earnings release](https://s29.q4cdn.com/671712101/files/doc_financials/2025/q4/AMH-Fourth-Quarter-2025-Earnings-Release-and-Supplemental-Information-Package.pdf) · [Fortune company profile: American Homes 4 Rent](https://fortune.com/company/american-homes-4-rent/)
- [CoStar Group Full Year 2025 results](https://investors.costargroup.com/news-releases/news-release-details/costar-group-full-year-2025-revenue-increased-19-year-over-year) · [Fortune company profile: CoStar Group](https://fortune.com/company/costar-group/)
- [First American Financial Q4/FY2025 results](https://www.firstam.com/news/2025/fourth-quarter-full-year-2025-results-20260211.html) · [Fortune company profile: First American Financial](https://fortune.com/company/first-american-financial/)
- [Rocket Companies Q4/FY2025 results](https://ir.rocketcompanies.com/news-and-events/press-releases/press-release-details/2026/Rocket-Companies-Announces-Fourth-Quarter-and-Full-Year-2025-Results/default.aspx) · [Fortune company profile: Rocket Companies](https://fortune.com/company/rocket-companies/)
- [UWM Holdings Q4/FY2025 results](https://investors.uwm.com/news-and-events/news/news-details/2026/UWM-Holdings-Corporation-Announces-Fourth-Quarter--Full-Year-2025-Results/default.aspx) · [Fortune company profile: UWM Holdings](https://fortune.com/company/uwm-holdings/)
- [PennyMac Financial Services Q4/FY2025 results](https://www.businesswire.com/news/home/20260129293884/en/PennyMac-Financial-Services-Inc.-Reports-Fourth-Quarter-and-Full-Year-2025-Results) · [Fortune company profile: PennyMac Financial Services](https://fortune.com/company/pennymac-financial-services/)
- [Invitation Homes (INVH) Q2 2026 Earnings Call Transcript](https://www.fool.com/earnings/call-transcripts/2026/08/07/invitation-homes-invh-q2-2026-earnings-call-transcript/) — unchanged $250M/$100M JV acquisition guidance, disposition guidance raised $300M to $850M, management's "thaw" comment (§8 Trigger 1)
- [Compass Q2 2026 slides: AI tools drive agent productivity](https://www.investing.com/news/company-news/compass-q2-2026-slides-record-ebitda-ai-tools-drive-agent-productivity-93CH-4836223) — Home Platform rollout still internal-only, franchise agents not until early 2027 (§8 Trigger 2)
- [Fortune company profile: Mr. Cooper Group](https://fortune.com/company/mr-cooper-group/) · [Rocket Companies closes $14.2B Mr. Cooper acquisition](https://ir.rocketcompanies.com/news-and-events/press-releases/press-release-details/2025/Rocket-Companies-Closes-14-2-Billion-Acquisition-of-Mr--Cooper/default.aspx)
