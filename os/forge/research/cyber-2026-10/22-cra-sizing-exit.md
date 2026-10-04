---
owner: forge (ANVIL)
date: 2026-10-04
type: sizing + exit sheet
subject: WARRANT CRA wedge (the "actively exploited AND in our build" judgment inside the Art. 14 clocks, plus fix with proof of closure for the 14-day final report), held to the test that killed maritime in 17-berkshire-diligence.md
answers: Board Unresolved #3, decisions/2026-10-04-warrant-kill-condition.md
run_by: Vision (desk research, zero Kenneth-hours, no external contact)
evidence: learning/inbox-T08.jsonl (pass 2026-10-04T08; H16 and H18)
class: A (proprietary startup thesis; nothing sent)
---

VERIFY:
1. The Commission's impact assessment SWD(2022) 282 costs CRA reporting to ENISA at **EUR 4,410 one-off plus EUR 630 a year per manufacturer**, about EUR 0.39bn a year across 615,272 manufacturers. I read this from the PDF myself, Table 11, section 8.2.
2. The Commission FAQ (July 2026) says an exploited vulnerability in a third-party component must be reported **only if it is exploitable in, and has been exploited in, the maker's own product**. I have this only through Kirkland, not from the FAQ itself. Ireland's NCSC words it more broadly: report "once you confirm your product is affected".
3. Services firms under $1M revenue sell at **0.7-1.2x revenue**. That figure is from one broker report (CT Acquisitions, July 2026).

# WARRANT (CRA): a market a bit bigger than maritime, the same services exit

## What this could not resolve (read first)
- **Willingness to pay.** No buyer has stated a price. Every ACV (annual contract value) below is an assumption, bracketed by public anchors: CVD Portal at EUR 1,188-3,588 a year, the HackerOne median of $41.5k a year, and one fractional security hire.
- **Finite State's managed CRA price.** It isn't published. The press release names one customer (Quectel). It doesn't say whether Finite State's own staff make the 24-hour judgment, or only maintain the SBOM and the drafts. (An SBOM is a software bill of materials: the list of components inside a product.)
- **How many non-EU makers are bound.** I found no count from the Commission, the industry bodies (DIGITALEUROPE, Orgalim, ZVEI, Bitkom) or anyone else. A US Census size table wouldn't download. The non-EU row below is a stated multiplier, not data.
- **Industry-body estimates of the bound population.** None of the four bodies published a count that I could find. They publish positions, not sizing.
- **Expected report volume.** Neither ENISA nor the Commission publishes a forecast of notifications per year. ENISA's SRP FAQ has no volume figure, and no post-launch count had been published as of 2026-10-04. (The SRP is the Single Reporting Platform, ENISA's filing portal.)
- **Which reading of the third-party-component rule wins.** Kirkland quotes the Commission FAQ (exploited *in the maker's product*). Ireland's NCSC says "once you confirm your product is affected". Report volume per maker differs by up to 5-10x between the two. I couldn't read the FAQ itself.
- **The true PSIRT gap.** A PSIRT is a product security incident response team. No source counts makers that have one. I use two proxies:
  - ETSI (early 2022, quoted in the impact assessment): only about 20% of ICT/IoT companies had a public way to report a vulnerability.
  - ENISA's SME survey (Feb-Mar 2026, n=194, which ENISA says is not representative): 48% of medium firms are at maturity level 4-5 on vulnerability tracking.

  The share without a PSIRT is my inference from those two.
- **Delivery cost.** Hourly cost, hours per customer and E&O insurance premiums (errors and omissions cover) are all assumptions. Kenneth's hours aren't logged. Nobody has run an R1 triage.
- **Reliance liability (Board Unresolved #4).** Still unresolved. Counsel is deferred.

## Verdict (5 lines)
1. **Size: bigger than maritime, but not a different class.** The bottom-up ceiling is about **EUR 400M a year (~$460M)** if every medium and large bound maker without a PSIRT bought a done-for-you service. Maritime's ceiling was ~$200M. Then the same check that sank maritime: the Commission's own model says the reporting duty costs a maker **EUR 630 a year**. After that check, the realistic slice is about **$115-290M**, which is maritime-sized (section 3).
2. **Direct sales pay back only on the non-EU software archetype.**
   - The EU device maker (50-250 staff) pays back in about **4 years at base**, which fails.
   - The non-EU software maker (250-1,000 staff) pays back in about **1.9 years**, which is borderline.
   - Both beat maritime's US fleets (5-10 years). Both are worse than maritime's deep-sea fleets (0.7-1.5 years).
3. **Exit: no better than maritime.** A founder-led CRA service reaches roughly **$0.75M revenue by year 3**. Services firms under $1M sell for 0.7-1.2x revenue. That gives an EV (enterprise value) of **~$0.5-2.5M, centre ~$1.5M**, against kenny's ~$2.2M for maritime. Only a software product (R4) changes the outcome. Software is exactly where ArmorCode, Finite State and CVD Portal already sit, and Chainguard's capital sits next door.
4. **Demand per customer is low-frequency.** CISA KEV (the US list of known exploited vulnerabilities) added **245 entries in 2025, across 99 vendors**. A typical bound maker files **0-5 Art. 14 reports a year**, and must judge perhaps 5-30 component hits (inference). The buyer is purchasing standby insurance, not throughput. That is why the Commission prices reporting at EUR 630, and why CVD Portal can sell the workflow for EUR 99 a month.
5. **Conviction: watch.** CRA fails the maritime test on exit, passes size only at the ceiling, and is mixed on payback. It doesn't earn venture treatment. As a services business it would be a second cashflow consultancy next to Auctus, which already holds that seat (inference). **The Board's 2026-12-15 kill condition stands unchanged.** Nothing here argues for loosening it.

---

## 1. Who's bound, and how many

**The rule [primary].** Regulation (EU) 2024/2847 binds "manufacturers" of products with digital elements made available on the EU market, wherever the maker is based.
- **Art. 14 reporting** has applied since 2026-09-11: a 24h early warning, a 72h notification, and a final report within 14 days of a fix being available.
- **Full application** is 2027-12-11.
- **Out of scope:** SaaS without a product, and sectors with their own rules (medical devices, vehicles) [primary, IA §5; trade, 18-].

**The Commission's number [primary, SWD(2022) 282 §5.1.1.3 and §6.1]:**
- **615,272 manufacturers/products**, with EUR 1,485bn turnover (2019). That is 249,513 hardware plus about 365,759 software, using the IA's one-product-per-manufacturer assumption.
- **99.58% are SMEs.** That leaves ~2,584 large firms (my arithmetic, 0.42%).
- 94% of software SMEs are micro; 82% of hardware SMEs are micro.
- The IA itself says the count "may be overestimated", because it uses digital-intensity proxies.

**Bottom-up from Eurostat SBS** [primary; Eurostat API `sbs_sc_ovw`, EU27, enterprises by size, 2022; C26 is 2023 because the 2022 large-firm cell is suppressed]. The "digital share" column is my **assumption** for the share of each sector that ships a product with digital elements.

| NACE | 10-49 staff | 50-249 | 250+ | Digital share [inference] |
|---|---|---|---|---|
| C26 computer, electronic, optical | 5,761 | 2,120 | 685 | 80-100% |
| C27 electrical equipment | 6,873 | 2,626 | 981 | 30-60% |
| C28 machinery | 20,024 | 7,100 | 1,960 | 30-60% |
| J582 software publishing | 2,347 | 764 | 140 | 90-100% |
| J62 programming/consultancy (mostly services) | 36,429 | 8,117 | 1,754 | 10-25% |

**Bound EU makers by size band [inference: Eurostat × digital share]**

| Band | Range | Base | Notes |
|---|---|---|---|
| Micro (0-9) | ~156k-318k | n/a | No fine for missing the 24h early warning (Art. 64(10)) [primary]. No budget. Not a market for WARRANT |
| Small (10-49) | 18,400-33,400 | ~26,000 | Same 24h fine relief. The 72h and 14-day duties still apply [primary, Art. 64(10) text] |
| **Medium (50-249)** | **6,100-10,700** | **~8,400** | **No fine relief. This is WARRANT's first target** |
| Large (250+) | 1,700-3,000 | ~2,400 | Cross-check: the IA implies ~2,584 large firms. Consistent. I assume 60-75% are under 1,000 staff, so ~1,600 base [inference] |

**SME relief in the regulation [primary].** Art. 64(10): administrative fines "shall not be applied" to micro or small enterprises for missing the Art. 14(2)(a) or 14(4)(a) deadline (the 24h early warnings). They also don't apply to open-source stewards for any infringement. **Medium firms get no relief.**

The fine ceiling for breaching Annex I, Art. 13 or Art. 14 is **EUR 15M or 2.5% of worldwide turnover**, whichever is higher [primary, Art. 64(2)]. This fine risk, not reporting labour, is the only real lever on willingness to pay (inference).

**Non-EU makers (US, UK, CN, TW, JP, KR) [inference, no data found].**
- They are bound the same way. Their reports go to the CSIRT of the member state where their authorised representative or importer sits [trade, NCSC IE / law-firm alerts].
- There is no count. The IA only notes that nearly half of global software revenue is US [primary, IA §5.1].
- I assume non-EU medium and large makers selling into the EU equal **0.5-1.5x the EU count (base 0.75x)**. This is the single weakest input in the sheet.

**How many have no dedicated PSIRT [inference on primary proxies].**
- ETSI, early 2022: "only about 20% of ICT and IoT companies have a publicly identifiable dedicated means to notify" them of a security issue [primary, quoted in IA §2]. So about 80% lacked even an intake channel four years ago.
- ENISA SME survey, 2026:
  - 41% of respondents run a vulnerability-management process;
  - **48% of medium firms** are at maturity level 4-5 on vulnerability tracking;
  - 57% of microcompanies have no one responsible for cybersecurity;
  - 36% of micros have no incident response plan.

  The sample is small and self-selected [primary].
- A *dedicated PSIRT* is a stricter bar than "has a process". My assumptions:
  - medium: **70-90% have no PSIRT (base 80%)**, which is **~4,300-9,700, base ~6,700**;
  - large: **30-60% have none (base 45%)**, which is **~500-1,800, base ~1,070** (~730 of them under 1,000 staff);
  - small: 85-95%, but they have fine relief and small budgets.

## 2. Reporting volume: what R1 demand looks like per customer

**The catalogue [primary, CISA KEV JSON feed, catalogVersion 2026.10.02, counted by me]:**
- additions per year:

  | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 to 10-02 |
  |---|---|---|---|---|---|
  | 311 | 555 | 187 | 186 | 245 | 249 |

- **2025: 245 entries across 99 vendors and 151 products**, Microsoft 39 of them.
- A keyword pass for widely embedded OSS and third-party components (Linux, Apache, OpenSSL, BusyBox, Realtek and so on) tags about **38 of 245 (2025)** and **41 of 249 (2026 YTD)**. That's a heuristic, so treat it as inference.
- VulnCheck counted **422 of 40,000+ newly published CVEs exploited in 2025**, hitting 672 products. KEV listed only 23.7% of the exploited edge-device bugs [trade, CyberScoop on the VulnCheck report].

**What triggers a report.** Art. 3(42) defines "actively exploited" as reliable evidence that a malicious actor exploited the vulnerability in a system without the owner's permission [primary, via ENISA SRP FAQ]. For third-party components, the two readings again:
- Commission FAQ (July 2026), via Kirkland: report **only if exploitable in and exploited in the maker's own product** [trade].
- Ireland's NCSC: report "once you confirm your product is affected" [primary, national authority].

**Per-maker volume [inference]**

| Event | Medium device maker | 250-1,000 software maker | Basis |
|---|---|---|---|
| A KEV entry in the maker's own code | ~0.5-3% chance a year | ~1-5% chance a year | 99 KEV vendors in 2025, against a bound pool of tens of thousands; mostly big platforms |
| Exploited component hits needing an "in our build?" judgment | ~2-15 a year | ~5-40 a year | ~38-41 OSS-ish KEV entries a year, plus VulnCheck's extra ~1.7x; a large dependency tree matches more |
| Art. 14 filings, strict FAQ reading | ~0-1 a year | ~0-2 a year | Exploitation must be shown *in their product* |
| Art. 14 filings, broad NCSC reading | ~1-5 a year | ~2-10 a year | "Affected" is enough |
| Commission cross-check | | | EUR 630 a year recurring ≈ **~22 hours a year** at the IA's ~EUR 29/h staff rate [primary IA §8.2 + inference]. That only fits 0-2 filings a year |

**What this means for demand [inference].**
- R1 is a **standby contract**: a handful of judgment calls a month at most, and a filing or two a year.
- The value is being ready at 2am and making the right call, not volume. Real buyers will measure that against a EUR 99/month workflow tool plus an hourly incident retainer.
- This is the CRA version of maritime's "the rule doesn't prescribe the tool".

## 3. Bottom-up money

**Price anchors**

| Anchor | Price | Unit | Tier |
|---|---|---|---|
| CVD Portal Free | EUR 0 | 1 seat, intake portal, 48h SLA tracking | primary (own pricing page) |
| CVD Portal Reporting | **EUR 99/mo (EUR 1,188/yr)** | Art. 14 workflow, SRP-ready package, SBOM registry, CSAF; no AI triage | primary |
| CVD Portal Compliance | **EUR 299/mo (EUR 3,588/yr)** | 3 products, then EUR 99/mo each; Annex I checklist, DoC draft; no AI triage | primary |
| CVD Portal Enterprise | quote | 25 products, AI triage, notified-body evidence, API/SSO, dedicated account manager | primary |
| Finite State managed CRA service | **not public** | SBOM upkeep, monitoring, disclosure drafts, documentation package | trade (vendor PR reprint) |
| HackerOne (all programmes) | **$41,500/yr median**, $19.8k-$129.9k | 316 purchases, Feb 2026; Vendr puts VDP platform fees at $20-50k | scraped (procurement aggregator) |
| Bugcrowd VDP | $10-30k/yr | platform fee | scraped |
| Fractional CISO | **$200/h median** ($174-250 IQR); retainers $3k-25k/mo | | scraped |
| Commission IA, reporting | EUR 4,410 one-off + **EUR 630/yr** per maker | | primary |
| Commission IA, all admin + documentation | EUR 25,060 one-off; EUR 37,600 total per maker | ~26% of a EUR 140k average product-development cost | primary (the table's aggregates don't reconcile to its per-company figures; see Uncertain) |
| One FTE (NIS2 IA, quoted in CRA IA) | EUR 66,560/yr | | primary (2022 euros) |
| "CRA cost calculator" | vulnerability handling + monitoring EUR 6,000/yr; reporting setup EUR 2,000 one-off | at EUR 45/h | scraped (independent guide site) |
| TÜV / SGS / DEKRA / Big 4 CRA services | **no public price found** | TÜV NORD offers process assessments | trade |

**ACV assumptions [inference, tested against the anchors above]:**
- **Archetype A (EU device maker, 50-250 staff): EUR 15-40k, base EUR 25k.** That's above the CVD Portal ladder, near the HackerOne median, and well under the cost of building 24/7 cover in-house (several FTEs).
- **Archetype B (non-EU software maker, 250-1,000 staff): $40-100k, base $60k** (~EUR 52k at an *assumed* 1.15 USD/EUR, not looked up).

**SAM: annual spend if every no-PSIRT target bought [inference; every input tagged above]**

| Segment | Units (low-base-high) | Price (low-base-high) | SAM (low-base-high) |
|---|---|---|---|
| EU medium, no PSIRT | 4,300 / 6,700 / 9,700 | EUR 15k / 25k / 40k | EUR 64M / **169M** / 387M |
| EU large, no PSIRT | 500 / 1,070 / 1,800 | EUR 40k / 55k / 100k | EUR 21M / **59M** / 182M |
| Non-EU medium + large selling into EU | 0.5x / 0.75x / 1.5x of the EU subtotal | same | EUR 43M / **171M** / 854M |
| **Total** | | | **EUR ~130M / ~400M / ~1.4bn** (~$150M / **~$460M** / ~$1.6bn) |
| *Not in SAM:* EU small, no PSIRT (~23k) | | at CVD-Portal prices of EUR 1.2-3.6k | EUR ~28-83M. That is the workflow-tool market, not WARRANT's |

**The sanity check: same move as 17- against the USCG's $138.7M [primary + inference].**
- **Reporting.** The Commission prices recurring reporting at **EUR 630 × 615,272 ≈ EUR 0.39bn a year, for every manufacturer of every size**. My base SAM (EUR 400M) would equal 100% of that. As with maritime's 63%, that isn't credible as rule-driven spend.
- **Vulnerability handling.** The wedge also sells Annex I Part II vulnerability handling. That sits inside the IA's EUR 13.13bn "secure product development" adjustment cost, with one-off and recurring not split.
  - If 5-15% of that recurs each year as vulnerability handling (assumption), it's EUR 0.7-2.0bn a year across all makers.
  - Medium and large firms carry roughly two-thirds or more of it (large firms alone hold ~65.6% of turnover; IA §5.1.1.3).
  - An *outsourced judgment-and-fix* service capturing 10-30% of that pool gives **~EUR 100-250M (~$115-290M)**.
- **Bottom line.** The rule-anchored realistic market is **maritime-sized ($200M), give or take 50%**. The EUR 400M base is a ceiling that assumes buyers pay 40x the Commission's reporting cost for insurance. The regulation alone does not fund that.

**SOM: what a founder-led start could actually win in 36 months [inference]**
- Year 1 (2027), assuming the gate clears 12-15: 2-4 paid customers, ARR EUR 50-150k.
- **Year 3 (2029) base:** 10 Archetype A customers at EUR 25k plus 5 Archetype B at ~EUR 52k is **~EUR 510k ARR**. Add EUR 100-200k of R0/R2 project work: **~EUR 0.65M revenue (~$0.75M)**.
- Range: 5-30 customers, **EUR 0.15-1.3M**.
- Delivery for 15 customers is ~180-300 hours a month, so 1.2-2 FTE of senior product-security time.
- Maritime's year-3 SOM was "under $1M". **CRA comes out at about the same.**

## 4. Unit economics: two archetypes [all inference unless tagged]

| | **A: EU device maker, 50-250 staff** | **B: non-EU software maker, 250-1,000 staff, selling into EU** |
|---|---|---|
| ACV | EUR 15-40k (base 25k) | $40-100k (base 60k) |
| What's delivered | R1 "exploited and in our build?" calls; R3 report drafts; R2 = a backport or patch proposal, its verification, and the closure record. **The maker's own engineers merge and ship the firmware**, because WARRANT has no access to their build | Mostly "not affected" calls on a large dependency tree, published as VEX (machine-readable "not affected" statements); EU report packs. Their AppSec team fixes the code; WARRANT verifies closure |
| Delivery hours/month | 6-25 (base 12): SBOM upkeep 3-6; 1-3 triage events × 1-3h; R2 2-4 events a year × 10-30h amortised; on-call share | 10-35 (base 18) |
| Who does it | The PSIRT/AppSec co-founder confirms every call; AI drafts. 24/7 needs a rota of about 4-5 people, which a 2-person team can't provide (so expect best-effort "next morning" plus a pager) | Same |
| Loaded cost/h | EUR 90-150 (base 110), unverified | $100-170 (base 130), unverified |
| **Gross margin, as a service** | base 12h × EUR 110 × 12 = EUR 15.8k against 25k = **~37%**; ~32% after E&O and tooling (unknown, assumed EUR 1-2k a customer). If AI halves hours to 6/mo: **~65%** | base 18h × $130 × 12 = $28k against 60k = **~53%**; ~75% if AI halves hours |
| Gross margin, as software (R4) | 75-80% (cyber SaaS norm, 17-) | 75-80% |
| Sales cycle | 3-9 months; trade fairs (embedded world, Hannover Messe), travel, plus a free R0 review (~15-25h) | 6-12 months; competes with an existing SCA/ASPM stack (Snyk, ArmorCode) |
| CAC, founder-led direct | EUR 20-50k (base 35k) | $40-90k (base 60k) |
| **Payback** | base 35k / (25k × 0.35) = **~4.0 years: fails**. At 65% GM: ~2.2 years. Range ~1-10 years | base 60k / (60k × 0.53) = **~1.9 years: borderline**. Range ~0.7-5 years |
| Churn | 15%/yr (low event frequency makes renewal hard to justify) | 10%/yr |

**Where direct sales fail:**
- **Archetype A below about EUR 20k ACV or 100 staff.** Payback runs past 5 years.
- **All small firms (10-49).** They have no 24h fine exposure and their budgets match CVD Portal.
- **Any maker already on ArmorCode, Finite State or CVD Portal Enterprise.** WARRANT becomes a feature on top of their stack.
- **Archetype B where AppSec already owns SCA and VEX.** The only thing left to sell is EU packaging, which is a EUR 1-4k tool.

**Possible channels (all unverified):**
- **Embedded OS and component vendors** (Wind River and embedded Linux distributions), who already ship CVE feeds to these makers.
- **Industry associations** (ZVEI, VDMA).
- **EU authorised representatives.**
- **CVD Portal itself**, as a human tier behind its workflow.
- **Notified bodies, probably not.** Independence rules likely stop them from consulting for clients they certify.

As with maritime, the channel partner is also the most dangerous competitor.

## 5. Exit math

**Comps: services vs software kept separate**

| Deal / data point | Date | Price | Revenue basis | Multiple | Type | Tier |
|---|---|---|---|---|---|---|
| Accenture: Dragos (majority) + runZero + **NetRise** | ann. 2026-06-18 | $4.175bn combined | ~$208M ARR | ~20x ARR | software, scale | primary (17-, Dragos PR); NetRise price not disclosed separately |
| Drata: SafeBase | 2025-02 | $250M | undisclosed; 1,000+ customers | unknown | GRC software tuck-in | trade, search summary (unverified) |
| LG Electronics: Cybellum (~64%) | 2021-09 | ~$140M for ~64% (reported ~$220M+ company value) | undisclosed; ~50 staff | unknown | product-security software | trade, search summary (unverified) |
| C2A Security: Vigilant Ops (SBOM, MedTech) | 2025-10 | undisclosed | ~$2M raised before | unknown | SBOM software | scraped |
| Sophos: Secureworks | closed Feb 2026 per report | $859M | ~$330-366M | 2.3-2.6x trailing revenue | MDR/services | trade (CT Acquisitions). The close date may be Feb 2025 (LLM-only, unverified) |
| Chainguard Series D | 2025-04 | $356M raised at $3.5bn | n/a | n/a | adjacent software (prevention, not handling) | trade |
| Finite State, total raised | latest $20M, 2024-03 | ~$69.5M over 6 rounds | n/a | n/a | the direct incumbent | scraped |
| CRACI pre-seed | 2026-05 | EUR 1.4M | n/a | n/a | CRA-native | trade (18-) |
| **Cyber M&A median, 2015-2025** | | | 64 deals; median deal $40-42M | **2.1x revenue** (IQR 1.1-3.4x); 12.8x EBITDA | mixed | trade (Aventis) |
| **Services by revenue band** | 2026-07 | | <$1M: **0.7-1.2x** revenue (3-5x SDE); $1-3M: 1.0-1.8x; $3-10M: 1.5-2.5x | compliance/GRC services 7-11x EBITDA; vCISO/advisory 4-7x (the deepest discount) | services | trade/scraped (CT Acquisitions broker report) |
| **Small SaaS M&A** | 2026-03 | | $0-5M band | **3.3x revenue** (3.1x all) | software | trade (Berkshire 2026-08-15, via 17-) |
| Public cyber | 2026E | | >20% growth: 8.6x; <10% growth: 4.2x EV/revenue | | software, public | trade (search summary) |

**Kenny-style arithmetic, year 3 [inference]**
- **Base case: services.** Revenue ~$0.75M, ~70% recurring.
  - At the services band multiple (0.7-1.2x revenue): **EV ≈ $0.5-0.9M**.
  - If an acquirer treats the recurring $0.55M as small SaaS (3.1-3.3x): **~$1.7-1.8M**.
  - Applying 3.3x to all $0.75M: ~$2.5M. That's generous, because a third of the revenue is project work.
  - **Centre: ~$1.5M. Maritime was ~$2.2M.**
- **Software upside: R4 ships by year 3.**
  - 60 customers × $40k gives $2.4M ARR, growing >50%, at 4-9x: **EV ≈ $10-22M**.
  - That needs 4x the base customer count, plus a product that beats funded incumbents (Finite State, ArmorCode, CVD Portal Enterprise) on the one slice they don't document. Probability is low (inference).
- **Venture scale.** $100M ARR at a $30-60k ACV means ~1,700-3,300 customers. That's **12-25% of the base EU and non-EU no-PSIRT pool (~13,700)**. It's reachable only as software, and only if incumbents leave the judgment slice open for years. Nothing in 18- suggests they will.

## 6. Verdict against the maritime test

| Test | Maritime (17-) | CRA (this sheet) | Pass? |
|---|---|---|---|
| Is it bigger than maritime's ~$200M slice? | ~$200M, range $100-380M; USCG check says it's overstated | Ceiling ~$460M (range $150M-1.6bn); after the Commission check ~$115-290M | **Partly.** About 2x at the ceiling, about equal after the regulator's own cost check |
| Does direct sales pay back? | US fleets 5-10 years (fail); deep-sea 0.7-1.5 years (work, but off-mandate) | EU device makers ~4 years (fail); non-EU software makers ~1.9 years (borderline) | **Mixed.** The forced segment (EU medium makers, no fine relief) is the one that fails |
| Is the realistic exit materially better than a ~3x tuck-in? | ~$2.2M EV (kenny) | ~$0.5-2.5M EV, centre ~$1.5M; services trade at 0.7-1.2x under $1M | **No** |

**Conviction: watch.** CRA fails the same test maritime failed, on the same leg (exit), for the same reason. The rule creates a duty, not a budget, and a founder-led service trades at services multiples.

**Bear case.**
- **Low event rate.** Art. 14 is low-frequency for almost every maker: 0-5 filings a year, which the Commission prices at EUR 630.
- **A cheap substitute already exists.** The rational buy is a EUR 1-4k workflow tool plus an incident retainer.
- **Liability for a 24/7 promise.** The done-for-you judgment is standby insurance with reliance liability attached (Unresolved #4).
- **No 24/7 cover.** A two-person team can't staff a 24/7 rota.
- **The forced segment pays back too slowly.** EU medium makers have no fine relief, so they're the ones forced to act, but they pay back in about 4 years.
- **Funded incumbents.** Four of them already ship most of the workflow (18-), and one (Finite State, ~$69.5M raised) already sells a managed tier.
- **Services exits are small.** Years 1-3 trade at 0.7-1.8x revenue.
- **No team yet.** It still has no co-founder, and the CEO is a part-time freshman with two other ventures.

**What flips it to research-deeper:**
1. **Priced LOIs.** Two or more signed LOIs at **EUR 25k or more** from medium EU makers, with a past-tense spend above CVD Portal's EUR 299 tier. This is already the Board's leg (b); it would also set the real ACV.
2. **Event-rate evidence.** Pilot logs showing **≥20 "in our build?" judgments a year per maker**, with at least one near-miss on the 24h clock. That turns R1 from insurance into throughput.
3. **A channel.** An embedded-OS vendor, an industry association or CVD Portal agrees to resell, bringing CAC below EUR 10k.
4. **AI holding delivery to ≤6 hours per customer per month in a real pilot.** That lifts services GM to ~65% and makes R4 plausible.
5. **Enforcement.** Early 2027 fines or published enforcement against a medium maker for a missed 24h warning. That would turn the EUR 15M / 2.5% ceiling into a felt risk.

**What kills it faster:**
- ENISA ships an SRP API, so any scanner can file (18-). That removes the workflow edge. The judgment slice stays, but incumbents will automate it.
- The Commission's strict reading (exploited *in your product*) is confirmed in the FAQ text. That pushes filings to near zero.
- Finite State, ArmorCode or CVD Portal documents staff-delivered 24h triage with closure evidence (H16 weakens).

**For the Board.** Unresolved #3 is answered: CRA is not a materially better business than maritime on sizing-and-exit. Read with Unresolved #1, this supports ratifying the decision as *default-park with an escape hatch*. The escape hatch is the priced LOIs at EUR 25k or more. A free acceptance tells us nothing.

## Where I'm uncertain
- **Every ACV, hour, hourly cost, CAC and churn figure is an assumption.** The hard anchors are CVD Portal's ladder, the IA's per-maker costs, and one procurement aggregator's HackerOne median.
- **The digital-share percentages per NACE sector are assumptions.** The medium-band count (6,100-10,700) moves with them almost one for one.
- **Some bound makers aren't in my Eurostat sectors** (consumer electronics sold under other NACE codes, toys, some vehicle components). That could add 10-30% (inference).
- **The non-EU multiplier (0.5-1.5x) is invented scaffolding** with no data behind it. It drives up to 60% of the high-case SAM.
- **The IA's administrative-cost table doesn't reconcile.** EUR 1.3bn recurring aggregate ÷ 615,272 is ~EUR 2,100, not the EUR 12,540 per company printed beside it. The reporting row does reconcile: EUR 4,410 × 615,272 = EUR 2.7bn; EUR 630 × 615,272 = EUR 0.39bn. The IA's data is 2019 and its costing is 2022.
- **The Commission FAQ was read only through Kirkland.** Ireland's NCSC says something broader. The difference is up to 5-10x in report volume.
- **The KEV OSS-component share (~16%) is my keyword heuristic**, not a classification.
- **Services multiples are mostly North American** (CT Acquisitions). EU compliance consultancies may trade differently. I found no EU-specific source.
- **Deal records are thin.** The Drata/SafeBase, LG/Cybellum and Chainguard figures came from search summaries, not the primary releases. The Sophos/Secureworks close date is inconsistent across sources.
- **The ENISA SME survey is n=194, self-selected**, and ENISA says it isn't representative.

## Sources
Accessed 2026-10-04. Internal: 17-berkshire-diligence.md, 18-cra-and-cicd-teardown.md, 20-products-and-services-cra.md, decisions/2026-10-04-warrant-kill-condition.md.

1. **European Commission, Impact Assessment, Cyber Resilience Act, SWD(2022) 282 final, Part 1/3 (15.9.2022).** https://eur-lex.europa.eu/resource.html?uri=cellar:af2401a4-34e9-11ed-9c68-01aa75ed71a1.0001.02/DOC_1&format=PDF. Read in full text:
   - §5.1.1.3: 615,272 manufacturers, 99.58% SMEs, EUR 1,485bn;
   - §6.1: one product per maker, 50% BaU, EUR 140k development cost;
   - §6.2: EUR 29bn, EUR 13.13bn;
   - §8.2, Table 11: reporting EUR 4,410 one-off / EUR 630 recurring;
   - §2: the ETSI 20% figure;
   - footnote 165: 249,513 hardware products.

   Tier: primary.
2. **Eurostat SBS, `sbs_sc_ovw`, EU27, ENT_NR by size class, NACE C26 (2021/2023), C27, C28, J582, J62 (2022).** https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/sbs_sc_ovw?format=JSON&lang=EN&geo=EU27_2020&nace_r2=C28&indic_sbs=ENT_NR&time=2022. Some cells are rounded estimates. Tier: primary.
3. **ENISA, SME CRA Survey Report (June 2026).** https://www.enisa.europa.eu/sites/default/files/2026-06/SME%20CRA%20survey%20report.pdf. n=194; §3.1, §4, §5.3, §5.4. Tier: primary.
4. **Regulation (EU) 2024/2847, Art. 64 (via the SpringLex consolidated text).** https://www.springlex.eu/en/packages/cra/cra-regulation/article-64/. Fines EUR 15M/2.5%, 10M/2%, 5M/1%; para 10 relief for micro/small on the 24h deadline. Tier: primary (mirror).
5. **ENISA, SRP FAQ.** https://www.enisa.europa.eu/topics/product-security/single-reporting-platform-srp/frequently-asked-questions. Q14 defers to the Commission FAQ on third-party components; Q15 no API; no volume figure. Tier: primary.
6. **Kirkland & Ellis, "The EU Cyber Resilience Act" (2026-09).** https://www.kirkland.com/publications/kirkland-alert/2026/09/the-eu-cyber-resilience-act. Quotes the Commission FAQ (July 2026) on third-party components. Tier: trade.
7. **NCSC Ireland, EU Cyber Resilience Act.** https://ncsc.gov.ie/cra/. "Report once you confirm your product is affected." Tier: primary (national authority).
8. **CISA, Known Exploited Vulnerabilities JSON feed (catalogVersion 2026.10.02).** https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json. Counts and vendor/product spread computed by me. Tier: primary.
9. **CyberScoop on the VulnCheck 2025 exploitation report.** https://cyberscoop.com/vulncheck-exploited-vulnerabilities-report-2025/. 422 exploited CVEs; 672 products; KEV covers 23.7% of edge. Tier: trade.
10. **SecurityWeek (Cyble), "CISA KEV catalog expanded 20% in 2025".** https://www.securityweek.com/cisa-kev-catalog-expanded-20-in-2025-topping-1480-entries/. Tier: trade.
11. **CVD Portal, pricing.** https://cvdportal.com/pricing. Tier: primary.
12. **01net (Finite State press release reprint), "Finite State customers are ready for CRA's September 11 reporting deadline".** https://www.01net.it/finite-state-customers-are-ready-for-cras-september-11-reporting-deadline/. Tier: trade.
13. **Vendr, HackerOne pricing (updated Feb 2026).** https://www.vendr.com/marketplace/hackerone. Tier: scraped.
14. **Bugcrowd VDP pricing, aggregator summaries.** https://www.spendhound.com/marketplace/bugcrowd-pricing. Tier: scraped.
15. **GoFractional, fractional CISO rates.** https://www.gofractional.com/insights/rates/ciso. Tier: scraped.
16. **CRA cost calculator (independent guide).** https://cyberresilienceact.eu/cost-calculator.html. Tier: scraped.
17. **TÜV NORD, vulnerability management under the CRA.** https://www.tuev-nord.de/en/knowledge/explore/vulnerability-management-under-the-cyber-resilience-act-what-manufacturers-need-to-know-and-implement-now/. No price. Tier: trade.
18. **Aventis Advisors, cybersecurity valuation multiples.** https://aventis-advisors.com/cybersecurity-valuation-multiples/. Tier: trade.
19. **CT Acquisitions, MSSP and cybersecurity services M&A multiples report (2026-07-03).** https://ctacquisitions.com/?p=45100. Tier: trade/scraped (broker).
20. **TechCrunch, Drata acquires SafeBase for $250M (2025-02-12).** https://techcrunch.com/2025/02/12/security-compliance-firm-drata-acquires-safebase-for-250m. Search summary only. Tier: trade.
21. **Algemeiner / Globes, LG acquiring Cybellum (2021-09).** https://www.algemeiner.com/2021/09/24/lg-acquiring-israeli-vehicle-cybersecurity-startup-cybellum-for-at-least-140-million/. Search summary only. Tier: trade.
22. **Fortune, Chainguard $356M Series D at $3.5bn (2025-04-23).** https://fortune.com/2025/04/23/exclusive-chainguard-secures-356-million-series-d-as-valuation-soars-to-3-5-billion. Search summary only. Tier: trade.
23. **CB Insights, Finite State financials.** https://www.cbinsights.com/company/finite-state/financials. Search summary only. Tier: scraped.
24. **CB Insights, Vigilant Ops (C2A acquisition).** https://www.cbinsights.com/company/vigilant-ops. Tier: scraped.
25. **Eurostat news, EU enterprises by size (2022: medium 0.8%, large 0.2%).** https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20250318-1. Search summary. Tier: primary (summary only).
