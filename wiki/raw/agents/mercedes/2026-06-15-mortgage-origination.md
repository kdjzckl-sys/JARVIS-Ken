---
agent: mercedes
query: Full AI-gap scan for mortgage lending / loan origination — surface every workflow-grade gap across make-more, save-time, tooling.
date: 2026-06-15
industry: Mortgage lending / loan origination
sub_segment: Small-to-mid independent mortgage banks (IMBs) and broker shops, retail purchase/refi origination
---

# Mortgage lending / loan origination: where can AI help, and what fits Auctus?

## Restate
A full AI-gap scan of the residential mortgage **origination** workflow — from lead intake through clear-to-close and post-close QC. I anchor on **small-to-mid independent mortgage banks (IMBs) and broker shops** (roughly <$2B annual volume, 5–150 employees) doing retail purchase and refi. Why this segment: IMBs originate the majority of US single-family mortgages, they run on thin and volatile margins ($785 average profit per loan in 2025, less than half the historical average [1][2]), their per-loan production cost hit $11,094 in 2025 with labor at 55–70% of that cost [1][7], and — critically for Auctus — they lack in-house AI teams and live inside one dominant LOS (ICE Encompass) that is mid-forced-migration and widely complained about [4][6]. Large banks and the megalenders (Rocket, UWM) are building this in-house and are out of scope as buyers. **In scope:** the origination value chain (lead → application → processing → underwriting support → conditions → close → post-close QC). **Out of scope:** loan servicing, securitization, secondary marketing desks, and commercial/multifamily (a different workflow). Gaps here extend cleanly to **credit unions and community-bank mortgage desks** (same workflow, same LOS, same labor problem) and partially to **consumer/auto lending** where document-collection and income-verification gaps rhyme.

## Top gaps (ranked, all buckets)

| # | Gap (workflow → buyer title) | Bucket | Pain (1-5) |
|---|---|---|---|
| 1 | **Document chase & condition-clearing** — processors/LOs today phone and email borrowers for missing docs ("the most time-consuming part of mortgage operations"), calls go to voicemail, emails get buried; condition management is where workflows "frequently stall" [3][8]. | Save-time | 5 |
| 2 | **Income calculation & doc-to-data extraction** — processors hand-key paystubs, W-2s, bank statements, and self-employed tax returns into the LOS; manual data-entry error rate is 1–4% and a single miskeyed income figure cascades into compliance reviews and underwriting delays [3]. | Save-time | 5 |
| 3 | **Speed-to-lead / borrower follow-up** — LOs lose deals because <2% of leads are called within an hour and average response time is ~6 hours; "someone else gets your commission if you're not following up in under 5 minutes" [10]. | Make-more | 5 |
| 4 | **Application abandonment recovery** — ~68% of online loan applications are abandoned and ~48% of consumers who hit digital friction go elsewhere; app-start-to-submission conversion sits at only 60–70% [9]. No one systematically re-engages the drop-offs. | Make-more | 5 |
| 5 | **Borrower status communication ("where is my loan?")** — borrowers call and email constantly for status; these interrupt processors and inconsistent communication is a top driver of borrower dissatisfaction and fallout [12]. | Save-time | 4 |
| 6 | **Information scatter across systems** — LOs spend **27% of their time** searching for and consolidating information across disconnected systems [bls/propair, 8]. | Save-time | 4 |
| 7 | **Post-close QC / compliance audit** — every funded loan gets a manual QC review against RESPA/TILA/HMDA/TRID; specialists hand-check docs, signatures, and fee tolerances; "manual review is still required" even with validation tools [post-close QC refs]. | Tooling MISSING | 4 |
| 8 | **Pre-submission underwriting pre-check** — processors double-check DTI, employment, and file completeness before submitting to an underwriter; experienced underwriters are scarce and spend time fielding scenario inquiries [3, ice]. | Save-time | 4 |
| 9 | **Refi/recapture & equity-event prospecting** — closed-loan books aren't systematically mined for rate-trigger refi or HELOC opportunities; "Capture for Originators" exists but is incumbent-priced and Encompass-bound [ppe refs]. | Make-more | 4 |
| 10 | **Pricing / scenario quoting for small shops** — LOs hand-compare rate sheets and run product-eligibility scenarios; PPEs (Optimal Blue, ICE PPE) solve this but are enterprise-priced and Encompass-native, leaving brokers and small IMBs underserved [ppe refs]. | Tooling BROKEN | 3 |
| 11 | **LOS itself (Encompass) is broken for small lenders** — "crashes on an almost weekly basis," lacks AutoSave ("dangerous system when work vanishes"), and is forcing a costly SDK→API migration through Dec 2026 [4][6]. | Tooling BROKEN | 4 |
| 12 | **Disclosure & document QA pre-close** — TRID fee-tolerance and disclosure-timing checks are manual and error-prone; a tolerance bust eats lender margin [post-close QC refs]. | Tooling MISSING | 3 |

### Bucket counts
- **Make-more:** 3 (gaps #3, #4, #9)
- **Save-time:** 5 (gaps #1, #2, #5, #6, #8)
- **Tooling MISSING:** 2 (gaps #7, #12)
- **Tooling BROKEN:** 2 (gaps #10, #11)

## Why these (evidence)
- Per-loan production cost was **$11,094 in 2025**; labor is **55–70% of origination unit cost** — so any FTE-hour cut drops straight toward the $785/loan margin line [1][7].
- Profit per loan ($785) is **less than half the 2008-onward historical average**; small IMBs are the most margin-stressed and most motivated to cut cost-to-originate [1][2].
- **Document chasing is named "the most time-consuming part of mortgage operations"** [3][8] — the single clearest save-time wedge.
- LOs spend **27% of their time** searching across disconnected systems [bls/propair, 8].
- Manual data-entry error rate **1–4%**, and each error multiplies through the loan lifecycle (compliance review → underwriting delay → rework) [3].
- **~68% online application abandonment** and **60–70% app-to-submission conversion** mean nearly a third of started apps never finish — a direct revenue leak [9].
- **<2% of leads called within an hour; ~6-hour average response** — the speed-to-lead gap is quantified and large [10].
- Why-now: capital is validating the thesis — **Tomo $20M Series B (Mar 2025, 250% YoY growth), Tidalwave $22M (Nov 2025), Balerion $6M seed**, all building agentic origination automation [funding refs]; Salesforce is publicly pitching Agentforce against the "$11,500 to originate" number [fortune]. The category is real, but the funded players target enterprise/direct-lender buyers — leaving the small-IMB/broker segment open.

## Product hypotheses
- **Gap 1 — "Condition Clearer"**: an AI agent that reads each underwriter condition, drafts the borrower-facing request in plain language, sends it over SMS+email, chases on a cadence, ingests the returned doc, validates it against the condition, and updates the LOS. Pitch to the **processing manager / branch ops lead**. Replaces manual call-and-email chasing and stalled condition queues. ACV: **$1.5–4k/mo** per shop. Why now: agentic doc-handling is exactly what Tidalwave/Balerion raised on — but they aren't selling to 20-person broker shops.
- **Gap 2 — "Income Engine"**: doc-to-data extraction tuned for paystubs, W-2s, bank statements, and self-employed returns, outputting a structured income worksheet (with Fannie B3-3.5-01 logic flags) into the LOS instead of hand-keying. Pitch to the **processing lead / underwriter**. Replaces manual data entry (1–4% error rate). ACV: **$2–5k/mo**. Why now: income calc is the named hard part of self-employed files and the #1 source of cascading errors.
- **Gap 3 — "5-Minute LO"**: an AI speed-to-lead responder that texts/calls inbound leads in under a minute, qualifies, books the LO, and runs a 7-touch nurture. Pitch to the **branch manager / producing LO**. Replaces the 6-hour-average human follow-up. ACV: **$800–2k/mo per branch**. Why now: leads are expensive and the <2%-in-an-hour stat is a direct commission leak.
- **Gap 4 — "App Rescue"**: monitors started-but-abandoned applications and runs personalized AI re-engagement (what's missing, why it matters, one-tap resume). Pitch to the **ops/marketing lead**. Replaces nothing — this revenue is currently lost. ACV: **$1–3k/mo**. Why now: 68% abandonment is an un-owned workflow.
- **Gap 5 — "Loan Concierge"**: borrower-facing status agent answering "where is my loan?" over SMS, pulling live milestone data from the LOS, so processors stop fielding interruptions. Pitch to **ops lead**. Replaces manual status calls/emails. ACV: **$1–2.5k/mo**. Why now: communication is a top fallout driver and the interruption tax on processors is real.
- **Gap 7 — "QC Co-Pilot"**: post-close audit assistant that pre-screens each funded file against RESPA/TILA/HMDA/TRID checklists and flags defects + fee-tolerance busts for the QC specialist to confirm. Pitch to the **compliance/QC manager**. Replaces 100%-manual checklist review with a hybrid. ACV: **$2–6k/mo** (note: borders enterprise compliance-tool pricing — Optimal Blue compliance starts ~$15k/yr).

## Where I'm uncertain
- **FTE-per-loan and hours-per-task numbers are thin** — MBA gives cost ($11,094/loan) and labor share (55–70%) but I could not triangulate a clean "hours per condition" or "processors per 100 loans" figure to a primary source; the time-savings ROI math is directional, not bottoms-up. Flagged for next-pass verification (MBA detailed performance report PDF, and OpsDog benchmark products that sit behind paywalls).
- **LOS integration friction is the gating risk.** Every gap touches Encompass, and ICE is mid-migration from SDK to API (legacy off Dec 31, 2026) [4][6]. A wedge that requires deep LOS write-access is harder to ship in <60 days than one that operates alongside the LOS (SMS, email, doc intake, status read).
- **Competitive density is rising fast** — Tomo, Tidalwave, Balerion, Friday Harbor, nCino, Salesforce Agentforce are all in. Auctus's defensible space is the **under-served small-IMB/broker tier** and **service-led implementation**, not competing on model quality.
- **Borrower-facing AI carries compliance exposure** (ECOA/UDAAP, fair-lending in any qualifying/scoring logic). Speed-to-lead and status concierge are lower-risk; anything touching credit decisioning is not in-envelope.
- Segment sizing (count of small IMBs / broker shops in NJ-NY metro vs nationally) not pulled — hand to bmw for the target list.

## Auctus-fit callout

**In-envelope today (<$50k ACV, <60-day ship, no in-house AI team needed):**
- **Gap 1 (Condition Clearer)** — operates alongside the LOS via doc intake + messaging; no credit decision; clear daily pain. Strongest fit.
- **Gap 3 (5-Minute LO)** — speed-to-lead responder is a known, shippable pattern; per-branch pricing lands under envelope; low compliance surface.
- **Gap 4 (App Rescue)** — re-engagement messaging on abandoned apps; no LOS write-back required; pure upside revenue, easy to pitch on ROI.
- **Gap 5 (Loan Concierge)** — status SMS reading milestone data; light integration, no decisioning; reduces the processor interruption tax.

**Out of envelope today but worth tracking:**
- **Gap 2 (Income Engine)** — high value but needs reliable LOS write-back and accuracy guarantees on self-employed math; closer to a 90-day build and higher liability. Track; partner-or-build once Auctus has LOS API muscle.
- **Gap 7 (QC Co-Pilot)** — borders enterprise compliance pricing and carries regulatory weight; worth it later, not the first wedge.
- **Gap 11 (replace/wrap Encompass)** — out of scope to replace; but the SDK→API migration (Dec 2026) is a *door-opener* — small lenders need help re-integrating, and an Auctus tool built API-native lands clean while incumbents scramble [4][6].

**Recommended wedge:** Lead with **Gap 1 (Condition Clearer)** as the anchor, bundled with **Gap 5 (Loan Concierge)** — together they own the entire processor-to-borrower communication loop (chase docs out, push status back) and share one SMS/email + LOS-read integration, so they ship as one project. Land it on a margin-stressed small IMB or broker shop on a "cut cost-to-originate and stop the interruption tax" pitch. **Expand into Gap 3 (5-Minute LO) and Gap 4 (App Rescue)** on the same account once trust is established — that moves Auctus from the back-office ops loop into the revenue/top-of-funnel loop, which is where renewal and expansion ACV lives. Time the outreach to the **Encompass SDK→API migration deadline** as the why-now hook.

## Next pass
- Pull MBA's detailed Quarterly Performance Report and OpsDog benchmarks to get bottoms-up **hours-per-condition / processors-per-100-loans** and harden the time-savings ROI math.
- Size the **NJ/NY-metro small-IMB + broker-shop population** (NMLS Consumer Access count by state) and hand to bmw for a target list against the Condition-Clearer + Loan-Concierge wedge.

## Sources
Accessed 2026-06-15. Tiers: **primary** (gov, association survey, SEC filing), **trade** (industry press), **vendor** (vendor blog, use with caution).

1. **MBA — IMB Quarterly/Annual Performance Reports (2025).** https://www.mba.org/news-and-research/newsroom/news/2025/11/18/imbs-report-production-profits-in-third-quarter-of-2025 — per-loan cost $11,094 (2025), profit $785/loan, Q-by-Q production cost. Tier: primary (association survey).
2. **National Mortgage News — "IMB profitability hits 4-year high in 2025."** https://www.nationalmortgagenews.com/news/imb-profitability-hits-4-year-high-in-2025-mba-finds — profit context, <half historical average. Tier: trade.
3. **Lender Toolkit — Encompass workflow bottlenecks; Cflow / Rishabh — AI workflow automation.** https://lendertoolkit.com/the-biggest-workflow-bottlenecks-in-encompass-and-how-lenders-are-solving-them/ — 1–4% data-entry error rate, condition-management stall, doc volume. Tier: vendor (corroborated by trade).
4. **HousingWire — "What ICE's Encompass change means."** https://www.housingwire.com/articles/what-ices-encompass-bombshell-means-for-the-mortgage-industry/ — SDK→API sunset, Dec 31 2026 extension, migration cost. Tier: trade.
5. **MortgagePoint — "How to Combat Loan Application Abandonment" (Aug 2025); ResolvePay abandonment stats.** https://themortgagepoint.com/2025/08/11/how-to-combat-loan-application-abandonment/ — ~68% abandonment, 60–70% app-to-submission, digital-friction churn. Tier: trade / vendor.
6. **TrustRadius / Software Advice — Encompass reviews 2026.** https://www.trustradius.com/products/encompass-ellie-mae/reviews — weekly crashes, missing AutoSave complaints. Tier: vendor-aggregator (user reviews).
7. **OpsDog — Production Labor Expense per Mortgage benchmarks.** https://opsdog.com/products/production-labor-expense-per-mortgage-originated — labor 55–70% of unit cost, redundant-role note. Tier: vendor (benchmark).
8. **ProPair — "5 Workflow Automation Wins"; BLS Loan Officers OOH.** https://www.propair.ai/insights/5-workflow-automation-wins-that-transform-mortgage-operations-overnight/ — LOs spend 27% of time consolidating info; doc-chasing named most time-consuming. Tier: vendor / primary (BLS).
9. **OpsDog — % of Mortgage Loans Abandoned by Borrower; pull-through benchmarks (TopOfMind, FundMore, iJungo).** https://opsdog.com/products/percentage-of-mortgage-loans-abandoned-by-borrower — pull-through high-60s to mid-70s. Tier: vendor (benchmark, corroborated).
10. **Aloware / HighLevel / BuyRefiLeads — mortgage speed-to-lead.** https://aloware.com/ai-voice-agent/mortgage-lending — <2% leads called within an hour, ~6-hr average, 5-minute rule. Tier: vendor (corroborated across three).
11. **Tomo / Tidalwave / Balerion funding; Fortune on Agentforce.** https://www.housingwire.com/articles/tomo-mortgage-series-b-funding-round-progressive-nfx-ai/ — $20M / $22M / $6M raises; "$11,500 to originate." Tier: trade.
12. **Optimal Blue / ICE PPE; ICE breaking-down-underwriting.** https://www2.optimalblue.com/product-and-pricing-for-mortgage-lenders — PPE landscape, enterprise pricing, Encompass-native lock-in. Tier: vendor.

### Triangulation notes
- **Per-loan cost / margin**: MBA primary [1] + National Mortgage News [2] + American Banker converge on $11,094 cost / $785 profit / <half historical average. No disagreement; American Banker and NMN both restate the MBA release.
- **Application abandonment**: 68% figure originates in ResolvePay/cross-industry credit data [5] while mortgage-specific app-to-submission (60–70%) and pull-through (high-60s–mid-70s) come from MBA-adjacent benchmarks and CRM vendors [9]. These measure *different funnel stages* — I did not average them; the 68% is online-application abandonment (top of funnel), the 60–70% is start-to-submission. Both point the same direction (large top-of-funnel leak) without contradiction.
- **Labor share / data-entry error**: OpsDog 55–70% labor share [7] is consistent with MBA's labor-cost commentary [1]; the 1–4% manual error rate [3] is single-sourced to vendor content and is **flagged for next-pass verification** against a primary QC/defect survey (e.g. ACES/Aces Quality Management defect index).
- **LOS dysfunction**: HousingWire trade coverage of the SDK→API migration [4] + independent user reviews on TrustRadius/Software Advice [6] independently corroborate that Encompass is both technically frustrating and in costly transition — converging from a market-structure source and a user-experience source.
