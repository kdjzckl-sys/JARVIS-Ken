---
agent: mercedes
mode: consultant
query: What additional data sources/feeds should PropSignal add to produce higher-quality, more-qualified leads?
date: 2026-06-01
client: PropSignal AI (Kenneth / Auctus)
industry: Real-estate lead-generation / off-market seller signal engines
---

# PropSignal data-source strategy: add a *deeds-and-life-events* layer, not more list vendors — the lift is in the stack, not the source count

## Executive summary

PropSignal's accuracy thesis is correct and unusual: a lead is qualified by the **stack** of converging signals on one parcel (NOD + high equity + absentee + long tenure = Tier A), not by any single feed (SIGNAL_ENGINE_SPEC §2, §5.3). That makes the right data question not "which list do I buy" but "which signal *axis* is currently dark, and what's the cheapest source that lights it on a join key I can stack."

Today the engine runs effectively on **RentCast only** (exclusion gate + AVM + rent comps) with PropertyRadar/BatchData wired but key-gated and DataTree a stub (`connectors/registry.py`, `datatree.py`). RentCast carries the *capacity* axis (value, rent) and the *gate* (listing status) — but it is structurally blind to the two axes that actually predict a sale: **distress events** (NOD, tax delinquency, probate, code violations) and **ownership/equity structure** (mortgage balance → equity %, entity ownership, tenure). The scoring code already *defines* 22 signal types (`signals.py`), but most have **no live source feeding them**. The engine is scoring a form it can't fill in.

The recommendation, in priority order: **(1) one nationwide assessor+deed+foreclosure API to light distress + equity + ownership in a single integration** — ATTOM is the lead candidate at ~$95-several-hundred/mo, CoreLogic the enterprise alternative; **(2) probate as a discrete daily feed** (ProbateData / US Probate Leads, ~$80-150/mo) because probate is the highest-conversion motivation in the space and no general property API delivers fresh court filings; **(3) skip-trace/contact enrichment** (BatchData, already wired, ~$0.07-0.18/record) gated to Tier A/B only so the qualified lead becomes *actionable*; **(4) USPS-CASS/NCOA vacancy + move signals** as a cheap distress amplifier; **(5) county code-violation / tax-delinquency open data** as a free, high-effort long tail. The sequence is deliberate: ATTOM alone closes ~70% of the dark signal map in one connector and immediately unlocks the stacking logic the whole architecture is built around. Everything after it is incremental sharpening.

Two things I am **not certain of and have flagged inline**: exact ATTOM/CoreLogic contract pricing at PropSignal's volume (both gate real numbers behind sales), and whether ATTOM exposes a *real-time* listing-status flag good enough to replace RentCast as the gate (the spec already doubts this — §6.2 v2). Verify both before signing.

## Governing question

**Which data sources should PropSignal add next to raise lead quality (precision + qualification), and in what order?** The decision riding on it: where the next data-integration budget and engineering sprint go — and whether the spend is one consolidated API or several point feeds. Wrong answer = paying four vendors for overlapping coverage, or buying volume that lowers precision (the exact failure mode the spec warns against, §5.3).

## Issue tree (MECE)

The "motivation/qualification signal space" a lead-gen engine like this can draw on decomposes into **six mutually-exclusive axes**. Every candidate source maps to one or more. Verdict = is the axis adequately covered *today*?

1. **Distress / financial-stress events** (NOD, foreclosure, tax lien/delinquency, bankruptcy, code violation) — *motivation, time-sensitive.* **Verdict: NO** (defined in scoring, no live source).
2. **Life-event triggers** (probate, divorce, death/inheritance, eviction) — *motivation, durable.* **Verdict: NO.**
3. **Ownership & equity structure** (mortgage balance → equity %, absentee/out-of-state, entity vs individual, tenure/last-sale) — *qualification: can they transact.* **Verdict: PARTIAL** (RentCast gives value, not mortgage/equity or owner mailing address reliably).
4. **Property physical / valuation** (AVM, beds/baths, condition proxy, rent comps) — *qualification: is it worth pursuing.* **Verdict: YES** (RentCast covers this).
5. **Market timing / exclusion** (on-market vs pre-MLS, days-on-market, withdrawn listing) — *the gate.* **Verdict: YES, with a known caveat** (RentCast gate live; lag unverified, §6.2/O-7).
6. **Contactability / enrichment** (phone, email, mailing address, DNC status) — *actionability, not a signal per se but the bridge to revenue.* **Verdict: PARTIAL** (BatchData wired, not turned on).

So: **two of six axes are entirely dark (distress, life-event), two are partial (ownership/equity, contact), two are covered.** The dark and partial axes are exactly where the spec's stacking logic creates the most precision — you cannot build a Tier-A "≥2 independent distress signals" lead (§5.3) when you have *zero* live distress sources. That is the headline finding: **today the engine literally cannot produce its own definition of a Tier-A lead.**

## Findings

### Axis 1 + 3 — Distress + ownership/equity (the consolidation play)

**Hypothesis (to confirm):** a single nationwide assessor/recorder/foreclosure API closes most of the dark map in one integration, which beats stitching point vendors. **Confirmed.**

The reason is the join key. The spec's entire value comes from stacking signals on one parcel via APN (§4, "APN spine"). A source that delivers assessor (ownership, tenure, mailing address → absentee), recorder/deed (mortgage balance → equity, sale history → tenure), *and* foreclosure (NOD, auction date) **on the same parcel record** lights axes 1 and 3 *and* arrives pre-joined. That's the difference between one connector and three plus a reconciliation problem.

- **ATTOM Data** — ~158-160M properties, 3,000+ counties (~99% of addresses), assessor + deed + foreclosure/pre-foreclosure + AVM, REST API JSON/XML, 30-day free trial, entry pricing cited at ~$95/mo with enterprise tiers above [ref 1, 4, 5, 7]. Foreclosure depth includes auction dates, opening bids, foreclosing lender. Also ships a "Propensity to Default" predictive score [ref 5] — a *pre*-distress signal nothing else in the stack has. **This is the single highest signal-to-integration-cost source on the board.**
- **CoreLogic** — deeper (5.5B records, claims 99.9% coverage, 24h refresh vs ATTOM's 48h, default-propensity scores, building-permit/renovation data) but enterprise-priced ("tens of thousands/year"), heavier sales motion [ref 5, 6]. Right answer *later*, at scale, if ATTOM coverage proves thin in PropSignal's target counties. **Not the v1 pick** — too heavy for a pre-PMF engine.
- **Regrid** — 160M parcels, 3,229 counties, strong on parcel *boundaries/geometry* and APN — useful as the **APN-spine backstop** (§4 fallback key) more than as a distress source [ref 8]. Cheaper, GIS-flavored.
- **TaxNetUSA** — tax assessor + **delinquent tax bills** via API [ref 9]. Narrower than ATTOM but the cleanest single source for the *tax-delinquency* signal specifically if ATTOM's delinquency coverage is weak in target counties (needs-verification).

**So-what:** Buying ATTOM is not "adding a source," it's switching the engine on. It moves axes 1 and 3 from NO/PARTIAL to YES in one connector following the existing `connectors/base.py` pattern (O-6), inheriting the §8 sanitizer for free.

### Axis 2 — Life-event triggers, probate especially (the conversion play)

**Hypothesis:** probate deserves a *dedicated* feed even though it overlaps "distress," because (a) it converts best and (b) general property APIs don't carry fresh court filings. **Confirmed.**

Probate is filed at the county clerk of court, not the recorder/assessor — so ATTOM/CoreLogic catch it late or not at all. Dedicated providers do daily court-filing pulls:

- **ProbateData** — nationwide, all 50 states, **daily-updated filings**, CoreLogic-integrated property enrichment, entry ~$147/mo for 100 leads/3 counties [ref 2].
- **US Probate Leads** — every US county, ~$80/mo floor, 20-year operator [ref 2].
- **All The Leads** — $249-$1,099/mo, county-dependent [ref 2].

Industry sources claim probate's appeal is conversion: trade citations put close rates dramatically above generic leads (one source cites up to 67% close, 23% ROI — **(treat as vendor marketing, not verified)** [ref 2]). Even discounting heavily, the directional point holds: an estate that *must* settle is a structurally motivated seller. Divorce/eviction (the other axis-2 signals in `signals.py`) are messier — county-by-county court access, weaker nationwide vendors — so **defer them** behind probate.

**So-what:** Probate is a cheap, discrete, daily feed that fills the second-highest-value motivation axis and stacks cleanly (probate + high equity + long tenure + absentee heir = textbook Tier-A on the spec's own model). Buy it second.

### Axis 6 — Contactability (the actionability play, already half-built)

**Hypothesis:** enrichment isn't a "signal" but is the difference between a qualified lead and a *workable* one; it's wired and cheap, so turn it on — gated. **Confirmed.**

- **BatchData skip-trace** (already a connector, `batchdata.py`) — $0.07-$0.18/record bulk, 75-85% phone hit, 60-70% email [ref 3, 10]. The spec already mandates gating skip-trace to **Tier A/B only** (PROPSIGNAL_AI.md enrichment agent, "Cost discipline") — correct: never spend contact dollars on noise.
- **PropStream** — $99/mo, 70-80% phone hit [ref 10] — more an analyst's all-in-one desktop than an API; **not the integration pick** for a programmatic pipeline, but a useful manual fallback.

**So-what:** This is the cheapest win to *operationalize* the leads ATTOM+probate produce, but it's downstream — it makes a good lead callable, it doesn't make a lead good. Sequence it third, strictly gated.

### Axis 1 amplifier — Vacancy & move signals (USPS NCOA/CASS)

**Hypothesis:** USPS change-of-address + vacancy is a cheap distress *amplifier*. **Confirmed, with a licensing caveat.**

NCOALink is ~160M permanent change-of-address records; CASS/DPV vacancy flags identify likely-vacant addresses [ref 11]. Vacancy is already a defined signal (`signals.py` "Vacant Rental"; spec §3 vacancy, 60d decay). You can't hit USPS directly — you go through a **licensed provider** (TrueNCOA, BCC, Experian Data Quality, PostGrid, Anchor) [ref 11]. **(needs-verification: API ergonomics and per-record cost vary widely by provider; TrueNCOA is the usual low-friction pick — confirm a programmatic API exists, not just batch upload.)**

**So-what:** Vacancy rarely makes a lead alone but is a strong *multiplier* on a distress lead (vacant + NOD = abandoned, highly motivated). It's a stacking accelerant, not a primary axis. Buy fourth.

### Axis 1 long tail — Free county open data (tax-delinquency, code violations)

**Hypothesis:** county open-data portals give free distress signals. **Confirmed, but they're an effort sink.**

Tax-delinquency lists and code-violation records are public, often downloadable, and free — the spec already routes these through Firecrawl/Analyze-CSV against **government sites only** (§3, §9, the bright-line ToS rule). The catch: every county is a different schema/portal, so this is N integrations with high drift surface (§7 schema-drift risk). **So-what:** Real signal, lowest marginal cost, highest *labor* cost. Worth it only for the 5-10 counties a design-partner customer actually works — not a nationwide build. Buy last, county-scoped.

## Market & economics

Sizing here is the *data-cost stack per customer*, not a TAM. The spec's own cost model assumes ~$933/mo data+infra at 100 customers (~90% gross margin at $99/seat) (PROPSIGNAL_AI.md cost model). The additions below must respect that envelope.

| Source | Axis lit | Access / tier | Rough cost (needs-verification where noted) | Pipeline role |
|---|---|---|---|---|
| **ATTOM Data** | Distress + equity + ownership (1,3) | Paid API, 30-day trial | ~$95/mo entry; enterprise tiers higher — **verify at volume** [1,4,7] | **Score** (feeds distress + capacity) |
| **CoreLogic** | Same, deeper + fresher | Enterprise API, sales-gated | "tens of $k/yr" — **defer** [5,6] | Score (v2 at scale) |
| **Regrid** | APN/parcel spine (3 backstop) | API + bulk | Mid (GIS-tier) — verify [8] | Normalize (dedup key, §4) |
| **TaxNetUSA** | Tax delinquency (1) | API | Verify — narrower than ATTOM [9] | Score (gap-fill) |
| **ProbateData / US Probate Leads** | Probate (2) | Subscription, daily | ~$80-$150/mo entry [2] | Score (distress stack) |
| **BatchData skip-trace** | Contact (6) | API, already wired | $0.07-0.18/record bulk [3,10] | Enrich (Tier A/B only) |
| **USPS NCOA/CASS via TrueNCOA/Experian** | Vacancy + move (1 amplifier) | Licensed provider | Per-record, **verify API** [11] | Enrich/score (multiplier) |
| **County open data** | Tax-delinq + code violation (1) | Free, scrape gov sites | $0 + heavy eng | Score (county-scoped) |
| RentCast *(have)* | Value, rent, gate (4,5) | Free→$100/mo | Already in stack | Gate + enrich |
| PropertyRadar *(wired, off)* | Distress + absentee (1,3) | $199-499/mo | Already wired — **turn on or cut** | Score (overlaps ATTOM) |

**Reconciliation / so-what:** ATTOM and PropertyRadar *overlap heavily* on distress + absentee. Running both is the "paying twice for coverage" trap. Decision point: **pick one as the primary distress engine.** ATTOM wins on breadth + price + the default-propensity score + clean API-first integration; PropertyRadar's edge is its on/off-market filtering (a gate cross-check, §6.2). Recommendation: **ATTOM primary; keep PropertyRadar only as the high-value-lead gate cross-check, or cut it to save $199-499/mo.**

## Strategic options

| Option | Case for | Case against | What must be true | Cost / risk |
|---|---|---|---|---|
| **A. Consolidate on ATTOM (one API, axes 1+3) + probate feed** | Lights 3 of 4 dark/partial axes in 2 integrations; pre-joined on APN; respects margin envelope; matches O-6 connector pattern | Vendor concentration; ATTOM listing-status may be too stale to ever replace RentCast gate | ATTOM county coverage strong in target markets; entry pricing holds at volume | Low $ / low eng — **recommended** |
| **B. Best-of-breed point feeds** (ProbateData + TaxNetUSA + a foreclosure feed + skip-trace) | Each axis gets the deepest source | 4+ integrations, 4 schemas, 4 drift surfaces (§7), reconciliation on APN is now *your* problem | Eng capacity to build + monitor 4 connectors | Higher eng / higher drift risk |
| **C. Go enterprise (CoreLogic) now** | Deepest data, 24h fresh, default-propensity | Cost blows the $933 envelope; sales cycle; over-built pre-PMF | PropSignal has paying customers funding it | High $ — **premature** |
| **D. Stay RentCast-only, sharpen scoring** | Zero new spend | Engine can't produce a Tier-A lead by its own definition (§5.3); thesis unrealized | The pitch doesn't actually need distress signals | Zero $ / **fails the product promise** |

## Recommendation

**Run Option A.** Add sources in this order, and stop after each to measure lift on the A1 precision harness (§1) before buying the next:

1. **ATTOM Data API (now).** One connector, distress + equity + ownership + foreclosure on the APN spine. This is the single move that activates the entire stacking architecture. Start on the 30-day trial; measure county coverage in your design-partner's markets *before* committing to a tier. **First move:** build `connectors/attom.py` on the `base.py` pattern, map fields to the §3 signal matrix, run the §7 schema test against a known-distressed county.
2. **A probate feed — ProbateData or US Probate Leads (next).** Highest-conversion motivation, daily court filings ATTOM misses, ~$80-150/mo. **Second move:** ingest as distress signals that stack on the ATTOM equity/tenure data already present.
3. **Turn on BatchData skip-trace, gated to Tier A/B (third).** Already wired. Makes qualified leads callable without spending on noise. **Third move:** wire the enrichment trigger the spec already designed, enforce the Tier A/B gate.

Then evaluate **USPS NCOA vacancy (4)** as a stacking multiplier and **county tax-delinquency/code-violation open data (5)** only for the specific counties a customer pays for. Hold **CoreLogic** as the explicit scale-up trigger and **PropertyRadar** as a cut-or-keep decision once ATTOM coverage is measured.

The reasoning for the sequence: ATTOM converts the largest dark area (two full axes) per dollar and per integration; probate adds the best-converting motivation that ATTOM structurally can't reach; skip-trace turns the now-qualified leads into revenue. Each step is independently measurable on the existing accuracy harness, so you buy precision you can prove rather than coverage you hope for.

## Risks & what would change our mind

- **ATTOM county coverage is thin in target markets** → the consolidation thesis weakens; signal would be a sub-50% non-empty rate on the §3 distress schema test in your actual counties → fall back to PropertyRadar primary or county open-data for those markets.
- **ATTOM listing-status proves real-time enough** → it could *replace* RentCast as the gate (§6.2 v2), collapsing two vendors to one → re-run the A2 lag harness (§1, O-7) before assuming it.
- **More sources lower precision** (the core spec warning, §5.3) → if Tier-A volume jumps but A1 hit-rate drops after adding a source, the stacking thresholds are being bypassed → enforce "≥2 independent distress signals" gate, don't loosen it to absorb new volume.
- **TCPA/DNC exposure scales with skip-trace** (§9) → before turning on contact enrichment at volume, confirm DNC scrub + consent logging is owned somewhere.

## Next diligence

- **Pull real ATTOM and CoreLogic contract quotes** at PropSignal's expected request volume — both gate pricing behind sales; the ~$95/mo figure is the published floor, not the working-volume price.
- **Verify ATTOM's listing-status freshness** against the A2 harness before deciding it can or can't replace RentCast as the gate.
- **Confirm a true programmatic NCOA/CASS API** (not batch-file-only) from TrueNCOA or Experian, with per-record cost, before counting vacancy as an easy add.

## Sources

Accessed 2026-06-01. Tiers: **primary** (gov, SEC, association), **trade** (industry press / comparison), **vendor** (provider site — use with caution).

1. **ATTOM Data — homepage / property API.** https://www.attomdata.com/ — coverage (~158-160M properties), API/Bulk/Cloud delivery, 2026 AVM launch. Tier: vendor.
2. **Probate leads landscape (ProbateData, US Probate Leads, All The Leads, ProbateData 2026 platform roundup).** https://www.probatedata.com/ , https://bulk.usprobateleads.com/pricing/ , https://www.alltheleads.com/ , https://www.probatedata.com/blog/property-insights-platforms-the-most-comprehensive-u-s-data-sources-for-agents-and-investors-2026 — probate pricing, daily-filing cadence, conversion claims (conversion stats = vendor marketing). Tier: vendor.
3. **BatchData — skip-tracing + best real-estate APIs 2026.** https://batchdata.io/skip-tracing , https://batchdata.io/blog/best-real-estate-data-apis-2026-complete-comparison-guide — skip-trace per-record pricing + hit rates. Tier: vendor.
4. **ATTOM API developer docs.** https://api.developer.attomdata.com/home — endpoints, JSON/XML REST, trial. Tier: vendor.
5. **CoreLogic vs ATTOM comparisons.** https://bizaigpt.com/blog/corelogic-vs-attom-real-estate-ai-data , https://homesage.ai/best-real-estate-data-providers-2026/ — coverage depth, refresh cadence, default-propensity scoring, relative pricing. Tier: trade.
6. **Top real-estate data providers 2026 (PropertyShark / Datarade).** https://www.propertyshark.com/Real-Estate-Reports/top-10-real-estate-data-providers/ , https://datarade.ai/data-providers/attom/profile — provider comparison, ownership-accuracy rates. Tier: trade.
7. **ATTOM foreclosure & assessor data pages.** https://www.attomdata.com/data/foreclosure-data/ , https://www.attomdata.com/data/property-data/assessor-data/ — foreclosure field depth, assessor/tax coverage (3,000+ counties). Tier: vendor.
8. **Regrid — parcel data / API.** https://regrid.com/ , https://regrid.com/api — 160M parcels, 3,229 counties, APN/boundary spine. Tier: vendor.
9. **TaxNetUSA — property tax API + delinquent collector data.** https://www.taxnetusa.com/data/web-service-api/ , https://www.taxnetusa.com/data/collector/ — delinquent tax bills via API. Tier: vendor.
10. **Skip-trace / PropStream pricing comparisons.** https://batchdata.io/blog/best-skip-tracing-services-real-estate-investors-2026-rankings , https://realestatebees.com/software/batchskiptracing/ — PropStream $99/mo + hit rates, BatchData tiers. Tier: trade/vendor.
11. **USPS NCOALink + licensed providers.** https://postalpro.usps.com/mailing-and-shipping-services/NCOALink , https://truencoa.com/ncoa-processing/ , https://www.experian.com/data-quality/national-change-of-address — ~160M COA records, vacancy flags, provider list. Tier: primary (USPS) + vendor.
12. **PropSignal internal — SIGNAL_ENGINE_SPEC.md, PROPSIGNAL_AI.md, connectors/registry.py, signals.py, scoring.py.** Local repo `C:\Users\lionelke\Downloads\Prop-Signal-AI\`. — current signal taxonomy, gate logic, cost model, wired connectors. Tier: primary (internal).

### Triangulation notes
- **ATTOM coverage (~158-160M properties, 3,000+ counties):** triangulated across [1, 4, 5, 6, 7] — figures converge tightly (158M vs "160M" rounding). Foreclosure-field depth and default-propensity score appear in [5, 7]. High confidence on capability; **pricing at volume not triangulated** — only the published ~$95/mo floor [1, 6], flagged needs-verification.
- **CoreLogic deeper/fresher but pricier:** [5, 6] agree (5.5B records, 24h refresh, "tens of $k/yr"). One source [5] asserts "ATTOM undercuts CoreLogic ~50%" — directional, single-source, treat as estimate.
- **Probate conversion rates:** [2] only, and it's the vendor's own blog — **do not cite the 67% / 23% figures as fact.** The directional claim (probate = structurally motivated seller) is logically sound independent of the stat.
- **Skip-trace economics ($0.07-0.18/record, 75-85% phone hit):** [3, 10] converge across BatchData's own pages and a third-party review — medium-high confidence; per-record price varies by volume tier.
- **NCOA = ~160M COA records, must go through licensed provider:** [11] USPS primary source + multiple provider corroboration — high confidence on the data, **API ergonomics per provider not verified.**
