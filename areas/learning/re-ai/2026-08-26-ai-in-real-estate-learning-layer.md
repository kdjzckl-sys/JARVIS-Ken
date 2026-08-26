---
layer: re-ai
run: 2026-08-26
scope: AI in real estate — use cases and implementation, joined against the live Auctus pipeline
store: areas/auctus/lambo/deals.json (860 deals, updated 2026-08-26)
labels: 0 (see §5)
status: features-only — measured, not validated
---

# AI in real estate: use cases & implementation — learning layer, 2026-08-26

## 0. The finding

**The residential side of the industry adopted AI almost universally and got
almost nothing for it. The operations side adopted it later, at half the rate,
and got measurable P&L movement.** Same industry, same eighteen months, opposite
outcomes. The variable is not the model, the vendor, or the budget. It is whether
the AI was pointed at *content* or at *a workflow with a deadline and a penalty
attached*.

That is the whole thesis, it is entirely supported by third-party published data,
and it is the only asset Auctus currently has that can carry a newsletter —
because Auctus has **zero closed clients to cite** (`deals.json`: 860 deals,
1 won, 1 meeting) and the marketing site already says so in its own words
("No client list *yet*. So here's the machine.").

**Second finding, and the one that costs money:** the pipeline's own signal
distribution **disagrees with the wedge order Mercedes recommended**. See §4.

---

## 1. Adoption is settled. Impact is not.

| Measure | Value | Source |
|---|---:|---|
| Agents currently using AI | **82%** | RPR survey, 2026-02-12, n=225 NAR members |
| Using now **or** planning to | 92% | same |
| Using daily / several times weekly | 68% | same |
| Brokerage leaders saying their agents use AI | **97%** (was 80% in 2024) | RPR via HousingWire, 2026-06-15 |
| Brokerages with no plan to adopt in 2026 | 2% (was 10.6% in 2024) | same |
| **Agents reporting *no noticeable impact*** | **46%** | NAR 2025 Realtors Technology Survey |
| Agents reporting *significant* positive impact | 17% | same |
| Moderate positive impact | 33% | same |

NAR's survey is the one with weight: 49,233 active Realtors invited in July 2025,
1,241 usable responses. Its adoption figure (68%) is lower than RPR's 82% because
it is older and broader — the direction is not in dispute, and neither is the
impact split.

**Read the two tables together.** Near-total adoption. Half the users report the
tool changed nothing. That gap is the market.

## 2. What they actually bought it for

| Use case | Share of agents | Change |
|---|---:|---|
| Writing listing descriptions | **82%** | up from 58% in 2024 |
| Blogs, social posts, email campaigns | 74% | — |
| Social media planning | 49% | — |
| Chatbots / AI assistants (lead engagement) | ~47% | — |

Every leading use case is content generation. Listing descriptions grew 24 points
in two years — the fastest-adopted application in the industry is the one with the
lowest switching cost, the lowest defensibility, and no measurable effect on a
closing. This is the mechanical explanation for §1's 46%: the industry deployed AI
where it was easiest to deploy, not where the money leaks.

The stated concerns confirm it — agents trust AI least exactly where the value is
highest. Accuracy of outputs **63%**, compliance or legal issues **49%**,
misinterpretation of market data **47%**, Fair Housing **28%**. Nobody is worried
about a bad listing description. They are worried about the compliance-shaped work
they have *not* automated.

## 3. The counter-example, in the same industry

Property management deployed into operations instead of marketing:

| Measure | Value | Source |
|---|---:|---|
| PM firms using AI | **20% → 58% in one year** | Buildium 2026 industry trends |
| Multifamily orgs running AI somewhere | 93% | industry reporting, 2026 |
| AI-using operators that **reduced opex** | **77%** | EliseAI, State of AI in Multifamily 2025 |
| Operators that improved lead-to-lease conversion | 85% | same |
| Projected 2026 portfolio growth, adopters | **31%** vs **12%** non-adopters | AppFolio 2026 Benchmark Report |

Half the adoption rate of brokerage. Roughly the inverse impact profile.

**And the general-economy control:** MIT Project NANDA, *The GenAI Divide: State
of AI in Business 2025* (July 2025; 150 executive interviews, 350 employee
surveys, 300 public deployments) — **95% of enterprise GenAI pilots produced zero
measurable return** against $30–40B of spend. The stated cause was not model
quality. It was data readiness, workflow integration, and no defined outcome
before the build started. The surviving 5% share three traits: **they bought
externally rather than building in-house, they attacked back-office friction
rather than customer-facing flash, and they measured workflow change rather than
licence adoption.**

That is a third-party description of the Auctus delivery model, published by MIT,
and Kenneth has never cited it.

## 4. Join: what the live pipeline actually contains

531 of 860 deals (**61.7%**) are real-estate-side. Signal frequency, parsed from
BMW's own note text:

| Signal present in notes | Deals | Share of RE cohort |
|---|---:|---:|
| Licensing / permit | **57** | 11% |
| Rent control / stabilization | **44** | 8% |
| FARE Act (NYC broker-fee law) | 17 | 3% |
| Agent headcount stated | 14 | 3% |
| Hiring / ops expansion | 6 | 1% |
| FinCEN / AML | 2 | 0.4% |
| LL97 / climate | 2 | 0.4% |
| **NAR settlement** | **1** | **0.2%** |

Geography (323 geo-tagged): Jersey City 65, Hoboken 50, Bayonne 20, North Bergen
10, New York 10, West New York 8, Brooklyn 7, Union City 7.

**The disagreement.** The 2026-05-20 Mercedes brief names two bundles and puts
"Broker Back Office" — Deal Desk plus the **NAR-settlement Compliance Co-Pilot** —
in the high-ACV slot at $2–4k/mo. The pipeline BMW subsequently built contains
**one** NAR-settlement deal. It contains **101** deals carrying a licensing,
permit, or rent-control signal. The sourced list voted for the Landlord-Ops /
filing-clock wedge by a hundred to one, and the wedge order was never updated to
match.

Not proof the Mercedes ranking is wrong — BMW's sourcing queries shape what gets
found, so this is partly the instrument measuring itself. But it is the strongest
available read on which door actually opens, and **content should lead with the
filing clock, not with NAR.**

## 5. What this layer cannot tell you, and why

**There are no labels.** 860 deals: 689 sourced, 169 contacted, **1 meeting, 1
won.** Zero losses ever marked. Intent > 0 on 8 of 531 RE deals. Every number in
§4 is a *feature*; not one is joined to an outcome.

This is precisely the anatomy `docs/learning-layers-audit.md` describes — features
recorded, labels absent, and a learner that returns a clean, plausible, green
result while starving. The Auctus intent layer's first genuinely powered
comparison (`regulatory`, 313/297) does not mature until **2026-09-12**. Until
then, §4 is a description of what was *sourced*, never of what *converts*.

**Say the quiet part:** this layer is currently measuring BMW's search queries as
much as the market.

## 6. Addressability — the finding that changes the deliverable

Kenneth asked for a newsletter to send to "my leads." The store does not hold that
audience:

| Email field state | Deals |
|---|---:|
| Absent, malformed, or a status word ("guessed", "verified") | **607** |
| Pattern-guessed (`firstname@`, `firstinitial+lastname@`) | 69 |
| **Deliverable, deduped** | **176** |
| — of which person-addressed (not `info@` / `leads@`) | **102** |
| — of which person-addressed **and** real estate | **66** |

Segments, person-addressed: **3 hot · 27 warm · 72 cold.**

The 69 pattern-guessed rows are a deliverability liability, not an audience —
sending to them risks the domain that the other 176 depend on. Cleaned list:
`areas/auctus/newsletter/send-list-2026-08-26.csv`.

## 7. What to do

1. **Send to 176, not 860.** Suppress every pattern-guessed row. Warm the domain:
   hot and warm first (70), the 106 cold in batches after.
2. **Lead with the filing clock, not NAR** (§4). Licensing/permit and rent-control
   outnumber NAR settlement 101 to 1 in his own pipeline.
3. **Argue from published data, never from results.** Zero closed clients and a
   site that says so. The MIT 5%-profile is the strongest third-party validation
   of the Auctus model available and costs nothing to cite.
4. **Do not touch the intent taxonomy before 2026-09-12.** A mid-flight edit
   invalidates the `regulatory` arm split — the first real conversion evidence
   this business will ever have.
5. **Re-read §4 on 2026-09-12** with labels attached. Everything above is a
   hypothesis until then.

## Sources

- RPR, *82% of Real Estate Agents Use AI. The Real Gap Is Confidence*, 2026-02-12 (n=225) — https://blog.narrpr.com/tips/real-estate-agents-use-ai/
- HousingWire (Darryl Davis), *Brokerages say 97% of real estate agents use AI, the results tell a different story*, 2026-06-15 — https://www.housingwire.com/articles/real-estate-ai-adoption-gap/
- NAR, *2025 Realtors Technology Survey*, Sept 2025 (49,233 invited / 1,241 responses) — https://cms.nar.realtor/sites/default/files/2025-09/2025-realtors-technology-survey-report-09-18-2025.pdf
- MIT Project NANDA, *The GenAI Divide: State of AI in Business 2025*, July 2025 — https://www.forbes.com/sites/jasonsnyder/2025/08/26/mit-finds-95-of-genai-pilots-fail-because-companies-avoid-friction/
- Buildium 2026 industry trends; EliseAI *State of AI in Multifamily 2025*; AppFolio *2026 Benchmark Report* — via https://www.resident360.com/multifamily-ai-property-management and https://www.realpage.com/blog/ai-in-property-management-use-cases/
- NYC DCWP, *FARE Act now in effect* (Local Law 119 of 2024, effective 2025-06-11) — https://www.nyc.gov/site/dca/news/018-25/dcwp-the-fare-act-now-effect
- Internal: `areas/auctus/lambo/deals.json`, `JARVIS/wiki/pages/sources/2026-05-20-mercedes-real-estate.md`, `docs/learning-layers-audit.md`
