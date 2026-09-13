---
source_type: agent_brief
agent: spotter
query: Pricing benchmark run — defensible price band for Auctus build + managed tiers, grounded in competitor published pricing, adjacent SMB vendor spend, and price-retention data
date: 2026-09-12
standing_target: sureflow
rotating_peer: pricing-benchmark run (multi-peer — Cleverly, Artisan AI, Vendasta, GoHighLevel, Morningside AI, LeftClick/Nick Saraev, 54-operator rate card)
top_finding: A 20-seat NJ professional-services firm already pays $1,700-$3,500/mo to its managed-IT vendor alone (verified, NJ-specific); Auctus's stated $1,750-2,500/mo retainer prices AI operations at or below the helpdesk line, which is the single strongest argument for a $2,500 floor and a $2,500-4,000 managed band
threat_level: medium
counts:
  threats: 3
  tactics: 3
  signals: 4
partial: false
---

VERIFY: (1) **NJ/NY managed-IT per-user pricing $85-$175/user/mo** — the load-bearing ceiling anchor; sourced from two NJ/NY MSP marketing pages, which have an incentive to quote high. Worth an adversarial pass. (2) **betonai "54 operators, Jan-Jun 2026" rate card** — the only quasi-survey in the category and the sole source for delivery-hours-per-retainer (6-10 hrs/mo); the article publishes **no methodology section**, no sample composition, no response rate. Treat every figure from it as unverified. (3) **"AI tools under $50/mo retained only 23% of gross revenue"** — this figure appeared in a search summary and I could **not** locate it in either cited source on direct fetch. It is **dropped from this brief** and should not be repeated. The Stripe/ChartMogul figures below replace it and are properly attributed.

# Auctus Pricing Band — Benchmark Run

## Recommended band (lead)

**Diagnostic: hold at $2,500** fixed, one week, credited to build (already live — no change).
**Build: $6,000–$12,000 fixed**, published as "from $6,000."
**Managed: $2,500–$4,000/mo, floor $2,500, 6-month initial term.**

**Hard floor $2,000/mo. Soft ceiling $5,000/mo** until Auctus has a named or metric-carrying public case study.

**Sequencing, given zero closed deals:** quote the **bottom of the band ($2,500/mo)** for the first three clients and hold it there. Not as a discount — as the *published* price, with the concession taken in **term and proof rights** instead of dollars: 6-month term, and written permission to publish an anonymized outcome with a metric. Kenneth is not short of price; he is short of evidence, and evidence is the only thing that unlocks the top of the band. Buy it with contract structure, never with the number.

**The trap to name out loud:** a founder with no closed deals feels the missing proof as a pricing problem and reaches for a discount. It is not a pricing problem. Cutting to $1,500 does not make an unproven vendor safer — the Stripe and ChartMogul panels below say the cheap tier is where churn concentrates, so the discount buys a client who leaves before producing the case study that was the entire point. **No proof is an argument for proof, not for a lower number.** The one lever that genuinely should move on zero deals is the *intake* (Threat 3), not the price.

**The single strongest piece of evidence:** a 5–60 person NJ/NY professional-services firm already pays its managed-IT provider **$85–$175 per user per month** (SeedTech, NJ-specific, 2026) — corroborated independently at **$109–$225 per workstation per month** for the NY/NJ market (Sage Solutions, 2026). For a 20-seat title agency or brokerage that is **$1,700–$3,500/month to the IT vendor alone**, for a service the owner considers plumbing. Kenneth's stated $1,750–$2,500/mo retainer band prices *AI operations* at or below the *helpdesk* line. That is not a discount — it is a category statement, and it is the wrong one. Every other budget line in the same buyer's P&L (marketing retainer, fractional COO, vCISO) starts at $2,500–$3,000/month. **Verified — two independent NJ/NY sources for the MSP figure; three independent categories for the cluster.**

The second-strongest: price and retention are **monotonically correlated** in the only large-panel data available. Stripe's churn benchmark panel (monthly-billed subscriptions, Sep 2024–Aug 2025) shows **annual churn of 40% under $10 order value falling to 15% above $10,000** — a 25-point spread, wider than the 15-point spread across ten entire industries. ChartMogul's 2,100+ SaaS panel shows **top-quartile annual retention of 64.7% under $25 ARPA vs 85.8% above $1,000 ARPA.** **Verified — two independent secondary sources citing the same Stripe panel; ChartMogul attributed with panel size.** Cheap does not buy loyalty in subscription businesses. It buys churn.

---

## Restate

**Founder state this brief is priced against: solo, full-time Math Finance sophomore, NJ/NY only, no employees, no capital to hire, and zero closed deals.** (An earlier framing of this run cited one closed deal at $3,000; that is wrong and was corrected mid-run. It matches the repo ground truth — the pipeline note records 0 won deals and the closed-client line was pulled from the resume on 2026-09-02.) The correction changes the *sequencing* of the recommendation and the urgency of the intake fix. It does not change the band — see the lead.

This run is a pricing-benchmark run, not a standard peer diff. Standing target Sureflow was re-pulled and its published tiers are unchanged for the sixth consecutive run. Instead of one rotating peer, this run pulled published pricing across seven verifiable operators plus four adjacent SMB budget categories, and cross-checked against price-retention panel data. The material change this run is **on Auctus's side, not a competitor's**: auctussystemsops.com now publishes a three-stage Diagnostic → Build → Managed ladder with a $2,500 paid diagnostic — the paid-intake mechanic this lane proposed on 2026-08-24, shipped at 5–10× the proposed price.

---

## What changed since last run

- **Auctus itself changed, and it is the biggest delta in the file.** The site now publishes **01 Diagnostic $2,500** (one week, fixed fee, *credited to the build if started within 30 days*) → **02 Build** (scoped fixed fee, "never hourly," price approved before execution) → **03 Managed** (monthly, "priced against actual volume produced"). Headline: *"Growth and operations, engineered."* **Build and Managed carry no published number.** That is the open question this brief answers. [auctussystemsops.com, accessed 2026-09-12. Tier: primary.]
- **The 08-24 steer landed at 5–10× the proposed price.** This lane proposed a "$250–$500 AI Systems Audit" as a paid intake test. Auctus shipped a **$2,500** diagnostic. Directionally correct, and defensible (see Threat 3), but it is now a materially higher intake wall than any peer in the coverage set, and it should be measured as such.
- **Sureflow: no material change, sixth consecutive run.** Funnel pricing identical — Single Agent Build **$2,500–$5,000** one-time + optional **$250/mo** hosting & support; Custom Multi-Agent System **$8,000–$15,000** + optional **$750–$1,000/mo**; Full Business Automation Sprint **$45,000–$70,000** (5-week). ICP floor unchanged at **$5k/month revenue** and "ready to invest minimum $2.5k." Four anonymous case studies unchanged. CTA still the **free** "Custom Agent Map 30-min call." Homepage remains a one-line shell ("Agentic Marketing Engines for B2B Services") with no pricing. [sureflowautomation.com + info.sureflowautomation.com/agency, accessed 2026-09-12. Tier: primary.]
- **Note the Sureflow retainer reality.** The $1,000–$1,500/mo + revenue-share figures in `reference_sean_purvis_sureflow` are **stale as a description of the published funnel.** What Sean publishes today is **$250–$1,000/mo as an optional add-on to a build**, not a standalone retainer. The reference page should be corrected.

---

## Section 1 — Verified competitor pricing

**Published = a number on the operator's own public page. Reported = third-party/trade/testimonial.**

| Operator | Offer shape | Price points | Contract | Included | Evidence |
|---|---|---|---|---|---|
| **Sureflow Automation** (Sean Purvis) | Setup + optional retainer | **$2,500–$5,000** single agent / **$8,000–$15,000** multi-agent / **$45,000–$70,000** 5-week sprint; retainer **$250/mo** (single) or **$750–$1,000/mo** (multi) | Not stated | One workflow (tier 1); coordinated agents + shared KB + dashboard (tier 2); embedded senior team (tier 3) | **Published** (own funnel page) |
| **Cleverly** | Pure monthly retainer, no setup | **$397 / $697 / $997 per month** (Silver/Gold/Platinum) | **90-day minimum** | 600 prospects messaged/mo, DFY copy, list build, sequences, dedicated AM, CRM integration; Platinum adds a human appointment setter. **LinkedIn Sales Navigator ($99/mo) required and not included** → true entry ≈ **$496/mo** | **Published** tiers (via multiple independent reviews); the $99 exclusion is **reported** |
| **Artisan AI** ("Ava" AI BDR) | SaaS seat + credits | **$280/mo** Intern, **$660/mo** Employee published; real deals **reported at $1,500–$3,000/mo** for one seat + data, **$2,000–$5,000/mo** at meaningful volume | **Annual, paid upfront** (reported) | AI SDR seat, credit-based data allotment | Entry tiers **published**; the $1,500–$5,000 real-deal band is **reported** across 4+ trade reviews — treat as directional |
| **Vendasta** | Platform minimum + separately-priced DFY | **$99 / $499 / $999 per month** minimum qualifying product spend, same figure as platform fee at signing | **1-year contract** on Professional and above | 1/5/10 seats; white-label + API from Professional. **"AI Implementation & Setup Services… purchased separately"** — DFY onboarding is an add-on with **no published price** | **Published** |
| **GoHighLevel** | Pure SaaS (the infrastructure layer under most peers) | **$97 / $297 / $497 per month** | Month-to-month or annual (2 months free) | Unlimited contacts/users; sub-accounts; SaaS-mode resale at Agency Pro | **Published** |
| **Morningside AI** (Liam Ottley) | Project fee, enterprise | **$10,000+ project minimum**; diagnostic-led model taught at **$45K**, development deals **$60K–$250K+** | Project | Identify → Develop → Adopt; named clients (BarkBox, Milwaukee Bucks) | **Reported** (trade + community teaching pages) — not a published rate card |
| **LeftClick / Nick Saraev** | Fixed-price project | **$5,000–$50,000** per project | Project | n8n/Make builds | **Reported** (prior brief 2026-07-06) |

**Two reference distributions, both weak sourcing, both labeled:**

- **"54 operators, Jan–Jun 2026" rate card (betonai.net)** — *(unverified: article publishes no methodology, no sample composition, no response rate; claims to draw on "real invoices and Upwork escrow data")*. Flat-fee builds: lead-capture **$650–$1,400**; multi-channel intake **$1,800–$3,200**; full RevOps rebuild **$8,500–$18,000** (Zapier/Make) or **$12,000–$26,000** (n8n). Retainers: Care & Feeding **$650–$1,200/mo**; Standard Ops **$1,200–$2,400/mo**; AI-Agent Integration **$2,500–$6,000/mo**. Senior n8n self-hosted hourly **$180–$260** with an **+$55/hr AI-agent premium**.
- **Category SEO guides (thecrunch.io, ciela.ai, taskip, evolvaiagents, digitalapplied)** — *(all unverified: none cite a survey, a panel, or any external source; these are agencies publishing their own rate opinions as market data)*. The band they converge on is **setup $1,500–$15,000** and **retainer $1,000–$8,000/mo** for SMB, with a "median SMB/mid-market retainer of $2,800–$7,000." The convergence is real; the independence is not — these pages cite each other.

---

## Section 2 — The three archetypes, and where the money is

**(a) One-off build / project fee.** Sureflow $2,500–$70,000; LeftClick $5K–$50K; Morningside $10K+. Highest headline numbers, worst business. Every project ends in a resell. No operator in the set runs project-only *and* is a one-person shop — LeftClick and Morningside both have teams to keep the pipeline fed.

**(b) Monthly retainer / "AI ops" subscription.** Cleverly $397–$997 with a 90-day floor; Sureflow $250–$1,000 as a build add-on; the unverified rate cards put the real SMB retainer at $1,200–$6,000. **This is where the money compounds but not where the headline is.**

**(c) Productized SKU per workflow.** The ciela.ai deliverable card *(unverified, no sources)* is the clearest articulation: chatbot $2,000–$5,000 setup + $500–$1,500/mo; voice agent $3,000–$8,000 + $1,000–$3,000/mo; lead qualification $2,500–$6,000 + $800–$2,000/mo; **full operations stack $8,000–$20,000 setup + $3,000–$8,000/mo.** Note that the per-workflow SKUs are individually too small to build a solo business on — only the bundled stack clears.

**The 2026 default is the hybrid**, and this is the one claim that appears in every independent source pulled: a **fixed-fee build for a defined first workflow, followed by a monthly retainer**. Sureflow runs it. The rate cards recommend it. Auctus's Diagnostic → Build → Managed ladder already *is* it. The structure is settled; only the numbers are open.

**Observed floor — below which these businesses die.** The best-attributed floor logic is a formula, not a number: `(hours per client × target hourly rate) + tool costs + 30% margin = minimum monthly price`, with tool costs at $100–$400/mo *(ciela.ai, unverified, no sources)*. Applied to Auctus: 8 hrs/mo × $150/hr + $300 tools + 30% = **~$1,950/mo minimum** — and $150/hr is well under the $180–$260 senior n8n self-hosted rate the same category quotes. **Round the floor to $2,000/mo.** The frequently-quoted line that *"the agency charging $500 per month for chatbot management… will burn out, deliver poor results, and exit the market within a year"* is **unverified opinion with no source citation** — it is directionally consistent with the Stripe/ChartMogul retention data but is not itself evidence.

**Observed ceiling — above which SMB buyers refuse.** Not a hard wall, a **comparison switch**. Above roughly **$5,000/mo** the 5–60 person buyer stops comparing Auctus to software and starts comparing it to a **fractional COO at $3,000–$6,000/mo for 20–40 hours** (light retainer) or **$6,000–$12,000/mo for 40–80 hours** (standard) *(unverified — fractional-exec marketing pages, no survey)*, and to a part-time hire. Auctus currently loses that comparison on one axis only: **zero public proof.** The ceiling is not set by the buyer's wallet. It is set by Auctus's evidence.

---

## Section 3 — What the buyer already pays (the real ceiling-setters)

For a 5–60 person NJ/NY title agency, brokerage, property manager, or accounting firm:

| Budget line | Monthly | Source quality |
|---|---|---|
| **Managed IT / MSP (NJ)** | **$85–$175 per user** (SeedTech, NJ); **$100–$250 per user** national; **$109–$225 per workstation** (Sage Solutions, NYC/NJ). Tiered: basic monitoring $75/user, standard+security $120–$150, premium+compliance $170–$210. **NJ quotes sit in the middle-to-upper half of national ranges** — higher labor cost, more on-site expectation, and legal/healthcare/finance clients needing tighter controls. **→ 20 seats = $1,700–$3,500/mo** | **Verified** — two independent NJ/NY MSP sources agree on the band. Both are vendor marketing pages (incentive to quote high) → flagged in VERIFY. |
| **Marketing agency retainer** | **$2,500–$5,000/mo** typical small-business engagement; **$1,500–$5,000** for one or two services run well; **$2,500–$10,000** for local businesses broadly. SBA-cited survey: businesses spend ~**7.9% of revenue** on marketing | **Unverified** — agency blog aggregation; the 7.9% SBA figure is second-hand |
| **Fractional COO** | Light **$3,000–$6,000/mo** (20–40 hrs) · Standard **$6,000–$12,000/mo** (40–80 hrs) · hourly **$150–$375** | **Unverified** — fractional-exec marketing pages |
| **vCISO / compliance** | Small business **$3,000–$5,000/mo**; typical small-business band **$4,000–$8,000/mo**; advisory retainer (1–2 days/mo) **$3,000–$6,000** | **Unverified** — vCISO vendor pages |

**The cluster is the finding.** Four independent vendor categories, none of which cite each other, all land the *entry* line for this buyer at **$2,500–$3,500/month**. A firm that pays its IT vendor $2,400, its marketing agency $3,000, and is quoted $4,000 by a vCISO does not read $1,750/mo for "AI operations" as a bargain. It reads it as a category signal: *this is smaller than my helpdesk.*

---

## Section 4 — Solo-operator economics

This is the weakest-sourced section in the brief and I am not going to dress it up.

**Delivery hours** — the only figures available: a retainer consumes **6–10 hours/month**; a **$2,800 build takes 8–12 hours**; median time to $10K/mo is **7 months**; discovery-to-client conversion **~55%**. All four come from the **same single unverified source** (betonai 54-operator rate card, no methodology). I found no second source. **Do not build a capacity model on these numbers without testing them against Kenneth's own first three engagements.**

**Client count before hiring** — *(unverified; every source is an unattributed agency blog)*: solo benchmark **4–7 clients** across active builds and retainers; realistic ceiling **10–20 retainer clients**; "at 5 clients × $2,000/mo you are maxed out — you cannot build and sell at the same time"; first hire is a Make/n8n builder at **$3,000–$5,000/mo**. The consistent theme is that **the constraint binds at 5–7 clients, not at a revenue number**, because coordination overhead compounds.

**What this means for Kenneth specifically.** He is a full-time Math Finance sophomore with no employees and no capital to hire. Even taking the optimistic 6–10 hrs/month-per-retainer figure at face value, the binding constraint is not delivery — it is that **selling and delivering compete for the same evenings**. If his realistic ceiling is **4–6 concurrent clients**, the price per client is not a preference, it is the entire revenue model:

| Price/mo | 4 clients | 6 clients |
|---|---|---|
| $1,750 | $7,000 | $10,500 |
| $2,500 | $10,000 | $15,000 |
| $3,500 | $14,000 | $21,000 |

A capacity-constrained operator monetizes **per client**, not per volume. The volume strategy requires a hire he cannot make.

---

## Section 5 — The "too cheap" trap

**The verified evidence:**

- **Stripe churn panel** (monthly-billed subscriptions, Sep 2024–Aug 2025): annual churn **40% under $10 order value → 15% above $10,000**. The 25-point spread across price is **wider than the 15-point spread across ten entire industries** — price predicts retention better than sector does. **Verified: two independent secondary sources citing the same panel.**
- **ChartMogul**, 2,100+ SaaS businesses: top-quartile annual retention **64.7% under $25 ARPA vs 85.8% above $1,000 ARPA**. **Verified with panel size stated.**
- **MIT, "The GenAI Divide: State of AI in Business 2025"** (July 2025; 52 executive interviews, 153 leader surveys, 300 public deployments): **95% of GenAI pilots delivered no measurable P&L impact** — and, load-bearing for Auctus, **tools built by external vendors succeeded roughly twice as often as internal builds.** **Verified: multiple independent outlets (Forbes ×2, Yahoo Finance, trade) report the same methodology and figures.**

**What could not be verified and is therefore excluded:** the widely-repeated claim that *"budget AI tools under $50/month retained only 23% of gross revenue in 2025 while premium tools above $250/month retained 70–85%"* and the *"AI tools have 90-day cancellation rates above 40%"* figure. Both surfaced in search summaries; on direct fetch of both cited pages **neither figure exists in the source.** They are excluded from this brief and should not be repeated in Auctus materials.

**What price signals to an owner-operator.** The mechanism is not that expensive things are better. It is that **at $2,500–$4,000/mo the buyer assigns an internal owner, schedules the check-ins, and defends the line item in a budget review.** At $500/mo nobody owns it, nobody adopts it, and it gets cancelled in the first cost sweep — which is precisely the MIT failure pattern. The price *is* the adoption mechanism. Given that 95% of AI pilots produce nothing measurable, **the buyer's real fear is wasted effort, not wasted money** — and a cheap price confirms the fear rather than relieving it.

---

## Findings (sorted by bucket)

### Competitive threats

1. **The closest mirror has priced ongoing support as a cheap add-on, not a product — Sureflow's retainer is $250–$1,000/mo, 3–10× below Auctus's defensible managed band.** Sureflow publishes $250/mo hosting & support on a single-agent build and $750–$1,000/mo iteration & support on a multi-agent system. A prospect who shops both sees the mirror asking $250 and Auctus asking $3,000 for what sounds like the same noun. The threat is not that Sean will win on price — his retainer is too small to fund real service and his build tiers ($8K–$15K) are *above* the Build number recommended here. The threat is **anchoring**: he is training the shared buyer pool to expect that "monthly" is a hosting fee. [info.sureflowautomation.com/agency, accessed 2026-09-12. Tier: primary.] → **Auctus move:** Never let Managed be read as hosting. Rename the line item on the site from "Managed" to something that names the labor, and put the *deliverable* in the price — "daily curation, signal monitoring, deliverability, qualified handoff" is already the site copy and is far more than hosting. Publish the hours or the volume commitment next to the number. Queue to aston.

2. **Published sub-$1,000/mo prices from funded, at-scale operators set the SMB's default expectation for "AI that finds me customers."** Cleverly publishes $397/$697/$997/mo with a 90-day minimum and 10K+ clients of scale behind it; Artisan publishes $280 and $660/mo entry seats on $35M+ of VC. A NJ brokerage owner who Googles before the call arrives anchored at $400–$1,000. This was flagged 2026-08-17 and has not improved — it has hardened, because both prices are still live. [cleverly.co pricing via multiple independent reviews; artisan.co/pricing + trade reviews; accessed 2026-09-12. Tier: published + trade.] → **Auctus move:** Put the anchor break *in the sales conversation*, not on the site. One line, tested on the next three calls: *"Cleverly and Artisan sell you a tool and a seat — you still run it. We run it. Their price is a software line; ours is an operations line."* If the prospect still anchors at $997 after that line, they are not the ICP. Track how many times it comes up.

3. **Auctus's $2,500 diagnostic is now the highest intake wall in the entire coverage set — every peer, including the closest mirror, offers a free first call.** Sureflow: free 30-min Custom Agent Map. Morningside, LeftClick, Cleverly, Artisan: free call or free demo. Auctus: $2,500 before anything. This is defensible — it is the paid-diagnostic mechanic the category's top operators are teaching, it pre-qualifies hard, and it is credited to the build within 30 days. But with **zero closed deals and zero case studies**, a $2,500 wall in front of a vendor with no track record is the single largest suppressor of the north star (qualified discovery calls per week) in the current funnel. This is the one place where the zero-proof position genuinely should change behaviour — and it argues for moving the gate, not for moving the price. [auctussystemsops.com + all peer sites, accessed 2026-09-12. Tier: primary.] → **Auctus move:** Do not drop the $2,500. Add a **free 20-minute qualifying call in front of it** — the diagnostic stays $2,500, but it is sold *on* the call rather than gating it. This preserves the price signal and the credit mechanic while restoring the discovery-call metric. If calls-per-week is the north star, the intake cannot be the paywall.

### Tactics to steal

1. **Publish the disqualifier block — Sureflow's "not a fit" list does more selling than his "ideal fit" list.** Verbatim structure on his funnel: *Ideal fit* — at least $5k/month revenue with a proven offer; repeatable workflows consuming significant weekly hours; ready to invest minimum $2.5k. *Not a fit* — pre-revenue or under $5k/month; no repeatable processes; **"seeking chatbots or courses instead of implementation."** The last line is the whole trick: it disqualifies the tire-kicker and simultaneously positions the seller above the category's two cheapest competitors. Auctus's site has a clean ladder and no qualification criteria at all. [info.sureflowautomation.com/agency, accessed 2026-09-12. Tier: primary.] → **Auctus move:** Add a "Who this is for / who this isn't" block above the pricing ladder. Auctus version, NJ/NY-specific: *For — 5 to 60 person professional-services firms in NJ/NY with repeatable client intake, already paying for managed IT and a marketing vendor. Not for — pre-revenue, one-person shops, or anyone looking for a chatbot.* The "already paying for managed IT" line does double duty: it qualifies *and* it plants the price anchor before the buyer sees a number. Queue to aston.

2. **Publish the contract term as a field, not as a negotiation — Cleverly's 90-day minimum is printed on the pricing page.** Cleverly states a 90-day minimum commitment publicly; Vendasta states a 1-year contract on Professional and above; Artisan reportedly runs annual paid upfront. Every operator at scale in this set publishes a term. Sureflow publishes none. Auctus publishes none. An unstated term means the term gets negotiated down by the first buyer who asks, and month-to-month is the structure with the worst retention in the Stripe data. [cleverly.co via reviews; vendasta.com/pricing; accessed 2026-09-12. Tier: published.] → **Auctus move:** Print **"6-month initial term"** next to the Managed price. Six, not twelve — twelve is unsellable without proof, three does not cover the ramp. Six months × $2,500 = $15,000 of contracted revenue per client, which makes 4 clients a real business.

3. **Use close rate as the price instrument, not a gut check.** The cleanest calibration heuristic in the category: *"If you're closing more than 70% of proposals, your prices are too low. If you're closing less than 30%, either your prices are too high or your sales process needs work. The sweet spot is 40–60%."* *(unverified — ciela.ai, no source cited)*. It is unsourced, but it is a **falsifiable instrument** and Auctus has the data plumbing to run it. Paired with the floor formula — `(hours × rate) + tools + 30% margin` — it converts pricing from an argument into a measurement. → **Auctus move:** Log proposal-sent and proposal-won on every Auctus engagement starting now. **The baseline is currently zero on both counts**, so this instrument produces nothing for the first several months — which is exactly why the Section 3 anchors, not internal data, are carrying this price decision today. Review after 8 proposals. Above 70% → raise Managed by $500 on the next quote. Below 30% at $2,500 → the problem is proof, not price, and the answer is the case-study page, not a discount. Queue the tracking to bmw/lambo alongside the existing pipeline fields.

### Market signals

1. **The hybrid — fixed-fee build for a defined first workflow, then a monthly retainer — is the settled 2026 default across every independent source pulled.** Sureflow runs it. Morningside runs a diagnostic-first variant. Every rate card recommends it. The structural debate in this category is over; Auctus's Diagnostic → Build → Managed ladder is already the winning shape. **Only the numbers are contested, and the numbers are where the remaining margin is.** Notably, the category advice has converged on *lowering* setup to win the deal and monetizing the run phase — the opposite of Sureflow's $8K–$15K-setup / $750-retainer shape.

2. **Adjacent SMB vendor spend clusters at $2,500–$3,500/month entry across four independent categories.** Managed IT (~$1,700–$3,500 for 20 seats, NJ), marketing retainer ($2,500–$5,000), fractional COO light retainer ($3,000–$6,000), vCISO small-business ($3,000–$5,000). None of these categories cite each other and all four land in the same place. This is the buyer's mental price for "a vendor who owns a function." Any AI-ops price materially below it is read as a tool, and tools get cancelled. The **NJ/NY premium is real and documented** — NJ quotes sit in the middle-to-upper half of national ranges because of labor cost, on-site expectation, and the legal/finance/healthcare client mix. Auctus's geography is a pricing asset it is not currently using.

3. **Price predicts retention better than industry does.** Stripe's panel: 25-point churn spread across price bands vs 15 points across ten industries. ChartMogul: 21 points of annual retention between sub-$25 and $1,000+ ARPA on a 2,100-business panel. For a solo operator whose capacity caps him at 4–6 clients, this compounds twice — the cheap client is both less valuable *and* more likely to leave, and a replacement costs selling hours he does not have.

4. **MIT's "GenAI Divide" gives the DFY model its one genuinely defensible moat, and nobody in the coverage set is using it.** 95% of GenAI pilots produced no measurable P&L impact — but **externally-built tools succeeded about twice as often as internal builds.** That is an independent, citable, academic finding that says *hire someone to build it* outperforms *build it yourself*, which is the entire Auctus thesis. Sureflow, Cleverly, Artisan, Morningside and LeftClick all sell against AI ignorance or AI hype. None of them sell against the 95% failure rate with the 2× vendor statistic in hand. **This is an open positioning lane with a peer-reviewed-adjacent citation behind it.**

---

## Steers I'm proposing

- **Set Managed at $2,500/mo floor, $2,500–$4,000 band, 6-month initial term — and publish "from $2,500/mo" on the site.** Raise from the stated $1,750 floor. The justification is one sentence Kenneth can say out loud on a call: *"you already pay your IT vendor more than that, and they don't touch revenue."* Do not publish a ceiling. Queue the site copy to aston; the number is Kenneth's call.

- **Trade proof rights for the first-client concession, never dollars.** With zero closed deals the first three engagements are being bought for evidence, not margin. Quote $2,500/mo, then concede on *terms* — a named reference call, or written permission to publish an anonymized outcome with a real metric, in exchange for a locked 6-month rate. This is the only steer in the brief that exists purely because of the zero-deal position, and it is the one that unlocks the top of the band six months out.

- **Publish Build as "from $6,000," fixed fee, never hourly.** This sits deliberately under Sureflow's $8K–$15K multi-agent tier while sitting far above the $1,400–$3,200 freelancer band — the position is "cheaper than the agency, categorically different from the freelancer." With the $2,500 diagnostic credited, the buyer's real first-year outlay is **$6,000 build + 6 × $2,500 = $21,000**, which is inside what the same firm pays its marketing agency annually. Lead with the annual number when the monthly one stalls.

- **Add a free 20-minute qualifying call in front of the $2,500 diagnostic.** The north star is qualified discovery calls per week and the current funnel has a $2,500 wall where the call should be. Keep the price, move the gate. This is the highest-leverage change in this brief for the actual north-star metric.

- **Put the MIT 2× statistic on the site and in the outreach hook.** *"95% of AI pilots produce nothing measurable. The ones built by outside vendors succeed twice as often. — MIT, 2025."* It is the only citable third-party evidence in this entire category that argues for done-for-you over DIY, no peer is using it, and it simultaneously justifies the price and neutralizes the "I'll just use ChatGPT" objection. Queue to aston for the site block and one LinkedIn post.

---

## Where I'm uncertain

- **The NJ/NY MSP per-user figures are the load-bearing anchor of this entire brief and both sources are MSP marketing pages** with a structural incentive to quote high. The two sources agree closely ($85–$175/user and $109–$225/workstation), which is reassuring but not independent — both are selling the same service in the same market. **Recommended adversarial check:** one real quote from a NJ MSP for a 20-seat firm would settle it.
- **Every solo-operator economics figure in Section 4 is single-source or unattributed.** Delivery hours per retainer (6–10), build hours (8–12), client ceiling (4–7), and time-to-$10K (7 months) all trace to blog content with no methodology. The capacity model built on them is a hypothesis, not a finding. Test against Kenneth's first three engagements.
- **The 54-operator rate card publishes no methodology.** It claims invoices and Upwork escrow data. It may be entirely fabricated SEO content. I used it only where its figures were corroborated in direction by other sources, and labeled it everywhere.
- **Two widely-circulated "cheap AI tools churn" statistics could not be located in their cited sources** and were removed rather than hedged. If either appears in an Auctus deck, it came from somewhere else and should be re-sourced.
- **The category SEO guides cite each other.** thecrunch.io, taskip, ciela.ai, evolvaiagents, digitalapplied and monetizebot converge on the same bands, but that convergence is a citation ring, not independent confirmation. Only Sureflow, Cleverly, Vendasta, GoHighLevel and Artisan's entry tiers are genuinely published prices.
- **Sureflow's non-indexed activity remains invisible for the sixth run.** "No material change" holds for public surfaces. Sean may be running IG/DM/paid motions that never index. The `reference_sean_purvis_sureflow` memory page's $1,000–$1,500/mo + rev-share description is now stale versus his published funnel and should be corrected.
- **Auctus's true delivery cost per client is unknown, and with zero closed deals there is no internal data at all.** The floor formula is only as good as the hours input, and Kenneth has never logged a delivery month. Every capacity and margin number in this brief is therefore borrowed from the category, not measured. The $2,000 hard floor must be re-derived after three months of actual logged delivery time on the first real engagement — if a retainer turns out to consume 25 hours/month rather than the borrowed 6–10, the floor moves to roughly $4,000 and the whole band shifts up, not down.
- **Zero closed deals means zero price-test data.** The 40–60% close-rate instrument in Tactic 3 has no baseline and cannot calibrate until roughly 8 proposals have gone out. Until then the anchors in Section 3 are doing 100% of the work of setting this price. That is defensible — they are the best-sourced material in the brief — but it is inference from the buyer's other vendor lines, not evidence from Auctus's own funnel.

---

## Sources

Accessed 2026-09-12.

1. **Auctus Systems & Ops — homepage.** https://auctussystemsops.com/ — the live three-stage ladder: Diagnostic $2,500 (one week, credited to build within 30 days), Build (scoped fixed fee), Managed (monthly, volume-priced); headline "Growth and operations, engineered." Tier: primary.
2. **Sureflow Automation — intake funnel.** http://info.sureflowautomation.com/agency/ — full published tier card ($2,500–$5,000 / $8,000–$15,000 / $45,000–$70,000), retainer add-ons ($250 / $750–$1,000), ideal-fit and not-a-fit criteria, free Custom Agent Map CTA. Tier: primary.
3. **Sureflow Automation — homepage.** https://sureflowautomation.com/ — one-line shell, no pricing; sixth consecutive no-delta run. Tier: primary.
4. **Vendasta — pricing.** https://www.vendasta.com/pricing/ — $99/$499/$999 monthly minimums, 1-year contracts, AI Implementation & Setup Services sold separately with no published price. Tier: primary/published.
5. **GoHighLevel — pricing.** https://www.gohighlevel.com/pricing — $97/$297/$497 monthly; the infrastructure floor under most peers. Tier: primary/published.
6. **Cleverly pricing** via independent reviews — https://pipeline.zoominfo.com/sales/cleverly-review, https://www.salesforge.ai/directory/sales-tools/cleverly, https://leadhaste.com/blog/cleverly-review — $397/$697/$997 monthly, 90-day minimum, Sales Navigator $99 excluded. Tier: published tiers via trade.
7. **Artisan AI pricing** — https://www.artisan.co/pricing (tiers not exposed to fetch) plus https://www.landbase.com/blog/artisan-ai-pricing, https://www.11x.ai/guides/artisan-pricing, https://www.salesrobot.co/blogs/artisan-ai-review — $280 Intern / $660 Employee published; $1,500–$5,000/mo real deals reported; annual paid upfront. Tier: published + trade.
8. **SeedTech — NJ IT support cost per user.** https://seedtechllc.com/blog/what-should-it-support-cost-per-user and https://seedtechllc.com/blog/how-much-does-managed-it-cost-2026 — $85–$175/user/mo NJ; NJ sits mid-to-upper of national ranges. Tier: trade (vendor page).
9. **Sage Solutions — managed IT cost NYC & NJ 2026.** https://sagesolutionsllc.net/blog/managed-it-services-cost-nyc-nj/ — $109–$225/workstation/mo, NY/NJ market. Tier: trade (vendor page).
10. **Fractional COO rate guides.** https://scaleupexec.com/fractional-coo-rates/, https://fractionalchiefs.com/blog/fractional-coo-cost, https://www.getsyspro.com/newsroom/affordable-fractional-coo-options/ — $3,000–$6,000 light / $6,000–$12,000 standard / $150–$375 hourly. Tier: trade, unverified.
11. **Marketing agency retainer guides.** https://clicksgeek.com/marketing-agency-retainer-cost/, https://resgato.com/blog/how-much-do-marketing-agencies-charge, https://peloramarketing.com/blog/marketing-agency-cost-per-month.html — $2,500–$5,000/mo typical SMB; SBA-cited 7.9% of revenue. Tier: trade, unverified.
12. **vCISO pricing guides.** https://sidechannel.com/blog/the-ultimate-guide-to-vciso-pricing-everything-you-need-to-know/, https://www.zipsec.com/blog/vciso-pricing, https://atlantsecurity.com/learn/vciso-cost — $3,000–$8,000/mo small business. Tier: trade, unverified.
13. **SubJolt — churn rate benchmarks by price and size.** https://www.subjolt.com/guides/churn-rate-benchmarks/ — Stripe panel (Sep 2024–Aug 2025): 40% annual churn under $10 order value → 15% above $10,000; ChartMogul 2,100+ SaaS panel: 64.7% vs 85.8% top-quartile annual retention by ARPA. Tier: trade citing named primary panels.
14. **Churnkey — voluntary churn benchmarks.** https://churnkey.co/blog/voluntary-churn-benchmarks/ — independent corroboration of the Stripe order-value churn spread and the 15-point industry spread. Tier: trade.
15. **MIT "The GenAI Divide: State of AI in Business 2025"** via https://www.forbes.com/sites/jasonsnyder/2025/08/26/mit-finds-95-of-genai-pilots-fail-because-companies-avoid-friction/, https://www.forbes.com/sites/jaimecatmull/2025/08/22/mit-says-95-of-enterprise-ai-failsheres-what-the-5-are-doing-right/, https://finance.yahoo.com/news/mit-report-95-generative-ai-105412686.html — 95% no measurable P&L impact; external-vendor builds succeed ~2× internal builds; 52 interviews / 153 surveys / 300 deployments. Tier: trade reporting a named primary study.
16. **Bet on AI — AI automation rate card 2026 ("54 operators").** https://betonai.net/ai-automation-rate-card-2026-what-to-charge-for-n8n-make-and-zapier-builds-real-rates-from-54-operators/ — hourly/flat-fee/retainer bands, 6–10 delivery hrs per retainer, 8–12 hrs per $2,800 build, 7-month median to $10K/mo, ~55% discovery conversion. **No methodology published — unverified throughout.** Tier: trade.
17. **Ciela AI — AI agency pricing guide.** https://ciela.ai/blogs/ai-agency-pricing-guide-retainers-projects — per-deliverable SKU card, three-tier template, floor formula `(hours × rate) + tools + 30% margin`, 40–60% close-rate heuristic, the "$500/month chatbot agency" burnout line. **No sources cited — unverified throughout.** Tier: trade.
18. **The Crunch / Digital Applied / Taskip / Lets-Viz / Monetizebot — category pricing guides.** https://thecrunch.io/ai-automation-agency-cost/, https://www.digitalapplied.com/blog/ai-agency-services-pricing-strategies-2026, https://taskip.net/ai-automation-agency-pricing/, https://lets-viz.com/blogs/ai-automation-agency-pricing-2026-what-buyers-pay, https://monetizebot.ai/blogs/ai-automation-agency-pricing-2026 — convergent $1,500–$15,000 setup / $1,000–$8,000 monthly SMB bands, hybrid-model default. **Citation ring; none cite external data.** Tier: trade, unverified.
19. **Solo-operator capacity guides.** https://aibusiness.vc/solo/ai-agency-owner-100k, https://money-lab.app/blog/how-to-start-ai-automation-agency-2026, https://duet.so/blog/turn-ai-agent-builds-into-recurring-retainers — 4–7 client solo benchmark, first hire at $3,000–$5,000/mo. **Unattributed — unverified.** Tier: trade.
20. **Prior Spotter briefs (internal).** 2026-08-24-sureflow-diff-liam-ottley-morningside-ai.md; 2026-08-17-sureflow-diff-artisan-ai.md; 2026-07-06-sureflow-diff-nick-saraev-full-offer-decode.md — Sureflow delta continuity and peer pricing baselines. Tier: internal.
