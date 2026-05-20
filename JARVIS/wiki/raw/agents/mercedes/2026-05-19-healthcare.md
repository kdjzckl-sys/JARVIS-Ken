---
agent: mercedes
query: Where does Auctus's offer beat the status quo in healthcare?
date: 2026-05-19
industry: healthcare
sub_segment: small-to-mid-market independent physician practices (1–25 providers, PCP / specialty / FQHC)
---

# Healthcare: Where does Auctus's offer beat the status quo?

## Restate

**Sub-segment chosen: small-to-mid-market independent physician practices (1–25 providers), including primary care, specialty groups, and FQHCs.** Healthcare is too broad to sweep usefully — hospitals have in-house data teams and Epic relationships that put Auctus's <$50k ACV / <60-day envelope out of reach. Independent practices match Auctus's buyer profile: no in-house AI, an office manager or practice administrator with budget authority, payer-pressed margins, and a ~12-month sales cycle compressed by burnout. Where a gap obviously extends to dental, home health, or ambulatory surgery, I flag it. Where a hospital-only gap surfaced, I dropped it.

---

## Top gaps (ranked, all buckets)

| # | Gap (workflow → buyer title) | Bucket | Pain (1-5) |
|---|---|---|---|
| 1 | **Denial appeals letter generation** — Billing manager / RCM lead today re-keys denial codes + clinical notes into Word templates; <10% of denials get appealed even though most appeals win [4][7]. | Save-time | 5 |
| 2 | **Prior-auth packet assembly** — MA or PA coordinator today pulls chart notes, labs, formulary policy, and writes the medical-necessity narrative; 13 hrs/wk/physician, 40 PAs/wk [3]. | Save-time | 5 |
| 3 | **Payer enrollment / re-credentialing tracker** — Credentialing specialist today manages 90–180 day enrollment cycles in Excel; practices lose $6–8k/month per un-enrolled provider [10]. | Save-time | 5 |
| 4 | **EHR inbox triage (portal + refill + results)** — Physician today processes refills (327/provider/month, 6.8 min each = 37 hrs/mo) and portal messages (2.3 min each, 57% volume increase post-COVID) [11][13]. | Save-time | 5 |
| 5 | **Specialty referral packet automation** — PCP MA today faxes referrals; 25–50% never complete, 3–7 day processing lag at receiving end [14]. | Save-time | 4 |
| 6 | **No-show recapture / waitlist fill** — Front desk today calls a static list when slots open; no-show rate 20–30% costs independent practices >$150k/yr [8]. | Make-more | 4 |
| 7 | **After-hours call deflection (refills, scheduling, billing FAQ)** — Front desk today fields 53 calls/physician/day; 23% go unanswered; 67% of patients still prefer phone [9]. | Make-more | 4 |
| 8 | **Patient intake form pre-fill from insurance card + prior records** — Front desk today re-keys demographics and insurance; complex intake forms have ~25–30% abandonment [15]. | Save-time | 3 |
| 9 | **UDS+ data prep for FQHCs** — Quality director today reconciles patient-level data for the 2026 UDS+ restructuring [18]. | Tooling MISSING | 4 |
| 10 | **Quality reporting (MIPS / HEDIS / UDS) measure-chasing** — Quality lead today builds patient gap lists from EHR exports; 86% of practices say quality reporting increases admin burden [2]. | Save-time | 4 |
| 11 | **Eligibility verification + benefits explanation pre-visit** — Front desk today calls payer IVRs; eligibility errors drive ~22% of preventable denials [4]. | Save-time | 4 |
| 12 | **Home health OASIS coding cross-check** — Coder today reconciles OASIS-E1 to ICD-10; PDGM grouping errors trigger downcoding under the 2026 -1.023% permanent + -3.0% temp adjustment [17]. | Tooling MISSING | 4 |

### Bucket counts

- **Make-more:** 2 (gaps #6, #7)
- **Save-time:** 8 (gaps #1, #2, #3, #4, #5, #8, #10, #11)
- **Tooling MISSING:** 2 (#9 UDS+, #12 home-health OASIS cross-check)
- **Tooling BROKEN:** the 8 save-time gaps all have tools that exist but price out the <25-provider segment.

---

## Why these (evidence)

- 95% of medical group practices report regulatory burden has increased over three years; 40% now hire multiple FTE admins per physician [1][2].
- Prior auth: 13 hrs/wk/physician, 40 PAs/wk, 94% say it causes burnout; survey of 1,000 physicians in Dec 2025 [3].
- Initial claim denial rate hit 11.8% in 2024, projected 12–15% in 2025; ~41% of providers report >10% denial rate; only ~10% of denials get appealed but most appealed denials are overturned [4][7].
- Credentialing delays: 90–180 day cycle, $6–8k/month lost revenue per un-enrolled provider, 60% of execs say slow enrollment hurts revenue [10].
- Refills: 327/provider/month at 6.8 min each = 37 hrs/provider/month; 80% are stable-chronic where decision is straightforward [13].
- Patient portal messages: 57% volume increase vs. pre-pandemic; 2.3 min/message physician time [11][12].
- Specialty referrals: 25–50% never complete; 3–7 day fax processing lag at receiving end; avg specialist wait now 31 days [14].
- No-shows: average 20–30%, costing independent practices >$150k/year; 42% of practices now charge no-show fees [8].
- Phone calls: 53 calls/physician/day primary care, 23% unanswered, solo practices miss 30%+ [9].
- CAQH Index 2025: $21B remaining savings opportunity in fully automating manual transactions; only 25% of provider orgs use AI in admin workflows vs. 50%+ of plans [6].
- Ambient scribe pricing collapsed: $49–99/mo for small practices (Freed, HealOS) vs. $600–700 for Nuance DAX; >40% of US physicians used one in 2025 [5]. **Implication: the scribe category is taken; do not pitch it.**

---

## Product hypotheses

- **Gap 1 — "Appeal Engine"**: Ingest 837/835 + EOB PDFs, classify denial by CARC code, draft a payer-policy-cited appeal letter for billing manager to review and sign. Pitch to Billing Manager / Practice Administrator. Replaces Word templates + 48-hr review SLA. ACV target: $1.5–3k/mo for a 5–10 provider group. Why now: denials up 16% since 2018, <10% appealed [4][7].
- **Gap 2 — "PA Packet Builder"**: Voice or chart-trigger workflow that pulls labs, notes, and the payer's own medical-necessity policy language into a draftable packet for the PA coordinator. Pitch to Practice Administrator. Replaces the MA's 13-hr/wk task. ACV: $2–4k/mo per 5-provider group. *(inference: the ambient-scribe vendors will encroach on this in 12–18 months; window is open now.)*
- **Gap 3 — "Credentialing Watchtower"**: CAQH-connected tracker that auto-fills delegated-credentialing applications, surfaces missing docs, and pings the payer rep on day-30/60/90. Pitch to Credentialing Specialist or Office Manager. ACV: $500–1,500/mo per practice. Competes with Medallion (enterprise) on price.
- **Gap 5 — "Referral Packet Out + In"**: For a primary care group, auto-builds the outbound referral packet from the chart; for a specialty group, parses inbound faxes into structured intake. Pitch to Office Manager. ACV: $1–2k/mo.
- **Gap 6 — "Waitlist Filler"**: When a cancellation hits the schedule, text-cascade a ranked waitlist with one-tap confirm; ties into the existing scheduler (Tebra, athenaOne, NextGen). Pitch to Front Office Lead. ACV: $300–800/mo. Easiest ship.
- **Gap 8 — "Intake Pre-Fill"**: Patient photographs insurance card + driver's license; system fills the intake form from the card, public records, and the patient's prior payer data exchange. Pitch to Office Manager. ACV: $200–500/mo. Bundle-able with Gap 6.
- **Gap 11 — "Eligibility Sentinel"**: Runs 270/271 eligibility checks 72 hrs and 24 hrs pre-visit, flags coverage changes to the front desk with a scripted patient-call template. Pitch to Office Manager. ACV: $300–700/mo.

---

## Where I'm uncertain

- **Phone/voice scheduling AI (Gap 7) is crowded.** Hyro, Notable, Retell AI, Synthflow, plus 8+ others targeting practices in 2025–26. Auctus enters here only as a systems-integrator wrapping someone else's voice agent — not as a builder. Re-rank if Kenneth wants margin-only plays.
- **Ambient scribe is gone.** Abridge, Freed, HealOS, DAX have the segment. Do not pitch.
- **Credentialing (Gap 3) may be too regulated.** Some payers require physical signatures or notarized attestations — verify the legal envelope before pitching.
- **Home health / OASIS (Gap 12) and FQHC UDS+ (Gap 9) are niches.** Higher pain but smaller TAM. Worth a separate scoping pass.
- **Buyer fragmentation.** Office Manager controls some buys; Billing Manager controls others; physician-owners control >$10k decisions. Sales motion may need two personas per deal.

---

## Auctus-fit callout

**In-envelope today (<$50k ACV, <60-day ship, no in-house AI team needed):**

- Gap 1 (Appeal Engine) — best fit. Bounded inputs, clear ROI math (overturn rate × claim $).
- Gap 6 (Waitlist Filler) — fastest ship, lowest-stakes, can be the wedge.
- Gap 8 (Intake Pre-Fill) — bundles with Gap 6.
- Gap 11 (Eligibility Sentinel) — bundles with Gap 1.
- Gap 5 (Referral Packet) — moderate complexity, strong pull.

**Out of envelope today but worth tracking:**

- Gap 2 (PA Packet) — scribe vendors will encroach; pick now or skip.
- Gap 3 (Credentialing) — long ship, regulatory friction.
- Gap 4 (EHR inbox triage) — needs EHR write-access; partner motion, not Auctus solo.
- Gaps 9, 12 — niche, regulated, smaller TAM.

**Recommended wedge:** lead with Gap 6 (Waitlist Filler) + Gap 8 (Intake Pre-Fill) as a single front-office bundle priced at $800–1,200/mo. Once in, expand to Gap 1 (Appeal Engine) for the billing side.

---

## Next pass

- Scope Gap 1 (Appeal Engine) deeper: pull a sample of 10 real denial letters by CARC code, estimate per-claim recovered dollars, and size the addressable claim volume for a 10-provider primary care group.
- Map Auctus's current tech stack against EHR-vendor APIs (athenaOne, Tebra/Kareo, eClinicalWorks, NextGen) — which of these expose write APIs cheaply, and which require a Redox/Particle middle layer that blows the <$50k envelope?

---

## Sources

Accessed 2026-05-19. Tiers: **primary** (gov, professional association survey, SEC filing), **trade** (industry trade press), **vendor** (vendor blog, use with caution).

1. **MGMA 2026 Regulatory Burden Report (PDF).** https://www.mgma.com/getkaiasset/8c7263b8-882d-4f6a-8d6c-48180fba72c9/MGMA%202026%20Reg%20Burden%20Report%20.pdf — 230+ practice respondents; 95% report rising burden over 3 yrs; 40% hire multiple FTE admins per MD. Tier: **primary**.
2. **MGMA 2026 Regulatory Burden — press release (PR Newswire).** https://www.prnewswire.com/news-releases/new-mgma-2026-burden-report-finds-increased-regulatory-and-administrative-burden-drive-physician-burnout-threatening-patient-access-302738505.html — 77% cite regulatory burden as a burnout driver; 86% say quality reporting adds admin burden. Tier: primary (association release).
3. **2025 AMA Prior Authorization Physician Survey (PDF, 1,000 physicians, Dec 2025).** https://www.ama-assn.org/system/files/prior-authorization-survey.pdf — 13 hrs/wk/physician on PA, 40 PAs/wk avg, 94% say PA contributes to burnout, 40% employ dedicated PA staff. Tier: **primary**.
4. **OS Healthcare — Denial Rates Are Climbing, 2025.** https://www.os-healthcare.com/news-and-blog/denial-rates-are-climbing-what-healthcare-revenue-cycle-leaders-should-be-watching-in-2025 — Initial denials at 11.8% in 2024, projected 12–15% in 2025; ~22% of preventable denials are eligibility-driven. Tier: trade.
5. **Orbdoc Best AI Medical Scribes 2026 — pricing & feature comparison.** https://orbdoc.com/compare/ai-medical-scribe-comparison-2025/ — Pricing: Nuance DAX $600–700/seat/mo; Freed $99/mo; HealOS $49/mo; Abridge enterprise-only. >40% of US physicians used AI documentation in 2025. Tier: vendor/trade.
6. **CAQH 2025 Index — press release.** https://www.caqh.org/blog/2025-caqh-index-shows-u.s.-healthcare-avoided-258-billion-and-accelerated-automation-interoperability-and-ai-adoption — $258B avoided in 2024; $21B remaining savings opportunity; 50%+ of plans use AI in admin vs. only 25% of providers. 600+ org sample, 63% of insured lives. Tier: **primary** (industry association).
7. **MD Clarity — Claim Denial Rate metric definition + appeal sample letter.** https://www.mdclarity.com/rcm-metrics/claim-denial-rate / https://www.mdclarity.com/blog/provider-appeal-letter-sample — Benchmarks: target <5%, best-in-class <3%; appeal-letter structure for billing teams. Tier: trade/vendor.
8. **Curogram — Average Patient No-Show Rate 2025 Guide.** https://curogram.com/blog/average-patient-no-show-rate — No-show rate 20–30% avg, up to 40% specialty, ~$150k/yr loss per independent practice. Tier: vendor (triangulated against MGMA stat #9 below).
9. **MGMA Stat — Patient no-shows in 2025.** https://www.mgma.com/mgma-stat/patient-no-shows-in-2025 — 73% of practices say no-shows stable or down; 42% now charge no-show fees ($25–75). Tier: **primary**.
10. **TechTarget — Physicians lose the most from provider credentialing delays.** https://www.techtarget.com/revcyclemanagement/news/366620979/Physicians-lose-the-most-from-provider-credentialing-delays — Cites Medallion 2025 State of Payer Enrollment: 90–180 day cycles, $6–8k/mo lost revenue per un-enrolled provider, $1k–5k/provider/day enrollment delay cost. Tier: trade (citing primary survey).
11. **AMA — Phone calls stable, but patient portal messages keep piling up.** https://www.ama-assn.org/practice-management/digital-health/phone-calls-stable-patient-portal-messages-keep-piling — Portal volume 57% above pre-pandemic baseline; 2.3 min avg per physician portal message. Tier: **primary**.
12. **AMA — Small steps add up to much less pajama time.** https://www.ama-assn.org/practice-management/physician-health/small-steps-add-much-less-pajama-time-physicians — Confirms inbox-burden concentration on primary care, oncology, female physicians. Tier: **primary**.
13. **US Tech Automations — Prescription Refill Automation guide (cites MGMA 2025 Practice Operations Report).** https://ustechautomations.com/resources/blog/prescription-refill-automation-how-to-guide — 327 refills/provider/month, 6.8 min each, 80% stable chronic. Tier: vendor (cites MGMA primary). *(inference: confirmed only via vendor citation; verify against MGMA Practice Operations Report PDF in next pass)*.
14. **AMN Healthcare 2025 Survey of Physician Appointment Wait Times (cited via Documo & MedCity).** https://www.documo.com/blog/day-in-the-life-of-a-faxed-referral/ and https://medcitynews.com/2025/12/the-referral-is-broken-why-healthcares-last-bottleneck-still-lacks-innovation/ — Avg specialist wait 31 days (+19% vs 2022); 25–50% of referrals never complete; 3–7 day fax processing lag. Tier: trade (citing primary survey).
15. **DialogHealth — 50+ Digital Patient Intake Forms Statistics.** https://www.dialoghealth.com/post/digital-patient-intake-forms-statistics — Long forms 70–75% completion vs 90%+ for short; 60% of patients use smartphones; conditional logic cuts time 20–30%. Tier: vendor.
16. **AgentZap — Medical Practice Phone Statistics.** https://agentzap.ai/blog/medical-practice-phone-statistics — 53 calls/MD/day primary care, 25–75 specialty range, 23% unanswered, solo practice miss rate 30%+. Tier: vendor (triangulated against Fierce/dialoghealth).
17. **Red Road — Home Health Coding & OASIS Review Guide 2025 + Simitree PDGM guide + 3Gen 2026 OASIS prep.** https://www.redroadhbs.com/post/home-health-coding-oasis-review-the-complete-guide-for-agencies-in-2025 / https://www.3genconsulting.com/blogs/home-health-quality-reporting-oasis-data-what-to-expect-in-2026-and-how-to-prepare/ — Confirms CY2026 HH PPS Final Rule (-1.023% permanent + -3.0% temp); PDGM coding errors drive denials. Tier: vendor/trade.
18. **Healthcare Innovation — Community Health Centers Face Huge Lift in UDS Reporting Upgrade.** https://www.hcinnovationgroup.com/analytics-ai/dashboards-reporting/article/55039218/community-health-centers-face-huge-lift-in-uds-reporting-upgrade — UDS+ mandatory 2025–26 transition; patient-level reporting. Tier: trade.
19. **AJMC — AMA Survey Highlights Growing Burden of Prior Authorization on Physicians, Patients.** https://www.ajmc.com/view/ama-survey-highlights-growing-burden-of-prior-authorization-on-physicians-patients — Triangulates source #3. Tier: trade.
20. **AJMC — Prior Authorization in 2026: CMS Is Rebuilding the Operating Model.** https://www.ajmc.com/view/contributor-prior-authorization-in-2026-cms-is-rebuilding-the-operating-model — Context on CMS rulemaking direction (interoperability + PA standards). Tier: trade.

### Triangulation notes

- **Denial rate** (claim #4 above): triangulated across OS Healthcare [4], MD Clarity [7], MGMA [2]. All converge on initial-denial rate ~11–12% trending up.
- **Prior auth hours**: AMA direct PDF [3] + AJMC summary [19] + AHA News confirm 13 hrs/wk.
- **Credentialing $/day loss**: TechTarget [10] cites Medallion's 2025 report; cross-confirmed by HOMRCM and Distilinfo (both vendor-tier). Numbers consistent within range.
- **Refill volume**: only one citation path (US Tech Automations → MGMA 2025 Practice Operations Report). Marked for next-pass verification against the actual MGMA PDF.
- **No-show rate**: MGMA Stat [9] (primary) + Curogram [8] (vendor) + Tebra agree on 20–30% band.
