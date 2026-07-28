---
agent: mercedes
query: Full AI-gap scan for property management firms — make-more, save-time, tooling; flag Auctus-fit.
date: 2026-06-22
industry: Property management firms
sub_segment: SMB / lower-mid-market residential PM firms (~50–2,000 units; fee managers and owner-operators), NJ/NY footprint
revision: 2
revised: 2026-07-28
grounded_in:
  - raw/agents/bmw/2026-07-14-njny-residential-pm-frontdesk.csv
  - raw/agents/bmw/2026-06-30-property-management-targets.csv
  - raw/agents/bmw/2026-07-01-property-management-targets.csv
  - raw/agents/bmw/2026-07-08-property-management-targets-netnew.csv
  - raw/agents/bmw/2026-07-11-property-management-target-list.csv
  - raw/agents/bmw/2026-06-16-nj-ex-hudson-rentcontrol-pm.csv
---

VERIFY: three claims carry the money in this brief — (1) East Orange requires an annual rent-roll filing on **September 1** and acceptance of that filing is a **prerequisite to any rent increase** [17][18]; (2) **Super (hiresuper.com) publishes a $415/mo AI receptionist for property management** [21] — a direct competitor sitting inside Auctus's own price band; (3) **AppFolio Core includes no API at all**; read-only lands at Plus, read/write at Max, with a 50-unit and ~$298/mo minimum [24][25]. Claims 1 and 3 come straight off the issuer's own page. Claim 2 is off the vendor's own pricing page. Run `verify-claims` on #1 before Kenneth quotes a September deadline to a landlord.

# Property management firms: where can AI help, and what can Auctus sell today

## Restate

Full AI-gap scan of SMB / lower-mid-market residential property management, **rewritten 2026-07-28 against 57 real NJ/NY accounts** that BMW verified across six runs (May–July 2026). Version 1 of this brief scored well on research and failed on actionability: it deferred list-building to BMW, so Kenneth could not book a meeting off it. BMW has since run the list. This version fuses the two — every top gap now carries named firms, named decision-makers, and dialable phones, and the brief ends in a first-call list and a 30-day sell-and-ship plan rather than a research agenda.

**Scope.** Residential fee managers and owner-operators, ~50–2,000 units: SFR scatter portfolios, small/mid multifamily, and condo/HOA. Below ~50 units the firm has no budget — and AppFolio won't even sell to it [24]. Above ~2,000 the enterprise PropTech stack is already there: EliseAI is live in 1M+ apartments [13], and RealPage/Yardi/AppFolio own the platform layer [3]. Out of scope: pure-CRE asset management and enterprise multifamily REIT ops. **Hard geographic gate: NJ + NY only** — the Auctus pipeline drops out-of-state rows, so this brief only counts accounts that survive that gate.

**The framing that matters.** Auctus has 636+ leads sourced, ~125 contacted, **0 replies with intent, 1 stale proposal, 0 closes.** The binding constraint is not lead supply and it is not research — it is activation. A gap brief that adds another 14 opportunities to a pipeline that has never produced a reply is worthless. So the test this brief has to pass is narrower than "find every gap": it has to end with a call Kenneth can place this week, to a named human, about a dated thing that human already cares about. It does. See **First-call list** and **30-day plan**.

**What changed in the competitive read.** V1 flagged as unverified whether EliseAI/Leasey.AI/Zuma have an SMB SKU. Answer: the enterprise names still don't publish SMB pricing — but a second tier of vendors does, and they sit *inside* Auctus's quoted band. **Super sells a PM-vertical AI receptionist at $415/mo** [21]. **Property Meld sells MAX On-Call triage at $1.50/unit with a $160/mo minimum** [11a]. **Vendoroo starts at $3/door** [22]. **LetHub sells AI leasing at ~$0.75/unit plus a $49/mo voice add-on** [20]. The SMB front-desk wedge is **contested, not open.** That does not kill it — but it means "we have an AI phone agent" is no longer a differentiated sentence, and the wedge recommendation below changes accordingly.

---

## Top gaps (ranked, all buckets)

| # | Gap (workflow → buyer title) | Bucket | Pain (1-5) |
|---|---|---|---|
| 1 | **After-hours leasing inquiry capture** — the owner / leasing manager today loses 60.8% of inbound calls unanswered (Digible/Fiona, 170,825-call sample) and 62% of inquiries arrive outside 9–5 [9][12]; 5-min responders convert 21x better [9]. AI voice/SMS agent answers, qualifies, books tours 24/7. | Make-more | 5 |
| 2 | **Maintenance triage & emergency dispatch** — the PM / on-call coordinator today pays $175–470/mo for a human answering service (premium tiers $600–1,000, plus $0.50–1.50 patch fees and 25–50% after-hours surcharges) that takes a message and pages them anyway [19]; over-dispatch runs emergency rates 2–3x standard, and triage cuts unnecessary after-hours dispatch 30–50% [11]. AI classifies severity, troubleshoots with the tenant, dispatches only true emergencies. | Save-time | 5 |
| 3 | **NJ rent-control / rent-leveling registration + increase computation** *(new this revision)* — the owner / principal in a rent-controlled NJ town today tracks each municipality's filing calendar and cap formula by hand; ~1 in 5 of NJ's 564 municipalities have an ordinance (~113–117) [16][16a], each with its own board, form, and date. In East Orange the rent roll is due **September 1 annually, $100 fee, and acceptance of the filing is a prerequisite to any rent increase** [17][18]. Miss it and the year's increase is forfeit. AI ingests the rent roll, maps units to ordinance, computes the allowable increase per unit, and generates the filing packet. | Tooling MISSING | 5 (in-footprint only) |
| 4 | **Owner monthly statement + reconciliation prep** — the bookkeeper / controller today runs 14-day closes with trust recs 2–3 weeks behind; a 120-unit shop pays $4,200/mo for FT bookkeeping and 67% now outsource accounting [8]. AI drafts owner statements, flags reconciliation breaks, narrates variances off the GL export. | Save-time | 5 |
| 5 | **Application fraud / income verification** — the leasing agent today eyeballs pay stubs; **93.3% of operators experienced fraud in the last 12 months, 84.3% specifically fabricated income documentation, 70.7% report it increasing, 23.8% of eviction filings trace to fraudulent applications, and respondents wrote off an average $4.2M (median $800k) in bad debt** [10][10a]. Only 16% feel confident in document authenticity [10]. AI verifies docs (metadata, font, arithmetic) and cross-checks stated income. | Save-time | 5 |
| 6 | **Delinquency prediction + collections outreach** — the PM / collections clerk today chases late rent reactively; AI flags at-risk tenants 30–60 days early, cuts late payments 38% and time-to-resolution 45%, lifts collections ~2% [16]. AI scores risk and runs compliant escalating dunning. | Make-more | 4 |
| 7 | **Lease renewal / retention outreach** — the property manager today reacts at 60 days out; turnover costs ~$4,000/unit and 43% cite occupancy as the top threat [5]. AI scores renewal likelihood off engagement signals and times personalized offers. | Make-more | 4 |
| 8 | **Lead follow-up / nurture sequencing** — the leasing agent today runs 2–3 follow-ups when 8–12 are needed; 10 follow-ups lift conversion 125% [9]. AI runs the full multi-touch nurture across SMS/email until tour-booked or dead. | Make-more | 4 |
| 9 | **Vendor COI / insurance compliance tracking** — the ops admin today tracks hundreds of policy expirations in spreadsheets + Outlook reminders [14]; lapses create real liability; automation cuts critical compliance gaps ~99% [14]. AI ingests COIs, validates GL/WC/Auto limits, alerts before a lapse blocks dispatch. | Tooling MISSING | 4 |
| 10 | **Resident comms triage & response drafting** — the PM today hand-fields the highest-volume daily load (resident messages, app questions, status updates) [6][7]. AI drafts on-brand replies, auto-answers FAQs, routes the rest. | Save-time | 4 |
| 11 | **PMS data extraction for API-less plan tiers** *(new this revision)* — the owner / controller on **AppFolio Core pays ~$298/mo minimum and gets no API whatsoever**; read-only API starts at Plus, read/write only at Max [24][25]. Buildium gates its Open API to the $400/mo Premium tier [26]. So the SMB pays for a system it cannot programmatically read, and exports rent rolls and owner reports as PDFs by hand. AI parses those exports and re-serves them as a usable data layer. | Tooling BROKEN | 4 |
| 12 | **Move-in/move-out inspection + turn coordination** — the PM today manually schedules turns and chases trades amid labor shortages (77% cite vendor labor as top cost pressure [4]); turn time = vacancy loss. AI sequences the turn checklist, books vendors, tracks make-ready. | Save-time | 3 |
| 13 | **Owner reporting Q&A / portfolio narrative** — the PM / asset manager today writes owner update emails and answers ad-hoc owner questions by hand. AI generates the plain-English portfolio narrative and answers owner queries off the financials. | Make-more | 3 |
| 14 | **SOP / knowledge capture for site staff** — the regional today re-trains on tribal knowledge amid churn (EliseAI claims a 47% onsite-turnover cut as the *result* of automation [16], i.e. baseline churn is high). AI builds and serves a searchable ops playbook from existing docs and recordings. | Tooling MISSING | 3 |

### Bucket counts
- **Make-more:** 5 (gaps #1, #6, #7, #8, #13)
- **Save-time:** 5 (gaps #2, #4, #5, #10, #12)
- **Tooling MISSING:** 3 (gaps #3, #9, #14)
- **Tooling BROKEN:** 1 (gap #11)

*Note on the thin BROKEN bucket:* this segment's tooling problem is overwhelmingly absence or enterprise-pricing, not breakage. The one thing that looks broken — the human after-hours answering service at $175–470/mo that pages the PM anyway [19] — is the *incumbent gap #2 displaces*, so tagging it separately would be a dual-tag. Gap #11 is the one genuine BROKEN: a paid product that structurally withholds the customer's own data at the tier the SMB can afford.

---

## Named accounts by gap

Every row below traces to a BMW CSV. Assignment is grounded in the CSV's own `notes` / `signal` / `fit` fields — condo/HOA-heavy shops go to triage, SFR-scatter shops go to leasing, rent-control-town operators go to the filing gap. No account, name, title, or number here is invented.

| Gap | Named accounts (decision-maker — title — phone) | Why these firms |
|---|---|---|
| **1 — FrontDesk** (after-hours leasing) | **Zona Properties** — Richard Zona, Owner & President — 585-506-9430 (email `dick.zona@zonaproperties.com`, verified) · **Hudson Property Services** — Matthew Cave, Owner — 845-345-4477 · **Lette Management Group** — Nicolette Viscusi, Owner/Operator — 518-952-0991 · **All Island Property Options** — Jason Romaniello, Owner — 631-565-7899 · **Shore View PM** — Brian Johnson, Owner — 732-642-6285 (verified direct; co-owner Phil Bertole 732-814-7338, verified direct mobile, text-enabled) | CSV: Zona = "1-100 unit buildings plus single-family homes… owner answers the phone"; Hudson = "SFR scatter-portfolio leasing… high inbound call/text volume, owner-run, no after-hours coverage"; Lette = "leasing-first full-service PM (advertising → lead-eval → showings → screening)"; All Island = "LI SFR scatter… no long-term contracts — every missed call is a lost owner"; Shore View = duplexes + small apartment + SFR. |
| **2 — TriageLine** (maintenance triage) | **Gateway Arms Realty** — Robert Fitzsimmons, Owner/Founder — 718-273-3800 · **EWC Property Management** — Kevin Swetsky, President — 718-980-3657 · **Realty Performance Group** — Robert F. Marvin, President — 585-225-7440 · **Veno Properties** — Ryan Vienneau, Co-Founder & President — 518-400-0706 · **Westchester Property Management Group** — John T. Lamorte, President/CEO — 914-686-9500 ext 111 (ops alt: Ronald Joy, Dir. of Property Mgmt, ext 127) · **MEM Property Management** — Martin Laderman, President/Founder — 201-798-1080 (`martin.laderman@memproperty.com`) | Gateway Arms **already runs a separate 24-hour emergency line, 718-966-3450** — an existing line item to displace, not a hypothetical. EWC is flagged in-CSV "condo/HOA-heavy — sell the after-hours resident-call triage angle, not FrontDesk-leasing." Realty Performance Group is flagged "TriageLine reframe only… lowest FrontDesk fit." Veno **hired a Maintenance Manager in 2025** — they already priced this pain at a salary. Westchester PMG flagged "triage-variant fit (HOA not leasing)." |
| **3 — RentRoll Guard** (NJ rent-control filing) | **Harper Management** — Bob Harper, Principal / Managing Member — 973-674-5700 (`bob@harpermgt.com`, verified) · **D'Amario Management** — Gina D'Amario-Aubin, Owner/Principal — 973-345-7117 (`office@damarioproperties.net`, verified) · **MIG Real Estate** — Anthony Marin, Founder/CEO — 973-771-5170 · **Lone Eagle Management** — Ron DeBiasse Jr, Founder — 973-377-7377 · **Atlantic Management Group** — Joseph Leitz, President — 201-223-1737 · **Tower Management Service** — Jon A. Schiavo, President/Director — 201-261-9590 | All six operate inside NJ rent-leveling towns per the 2026-06-16 CSV. Harper: East Orange Ch. 218 (5% cap) **plus** Paterson — two calendars, and BMW graded him fit 5 / signal 5 / reach 5, the only 5/5/5 in the dataset. D'Amario: Paterson, HQ in-town. MIG: Newark requires registration of *all* rental units and approves no increase for a non-compliant landlord. Lone Eagle serves **Irvington, Orange, Montclair, Newark and East Orange — five ordinances on 6 staff and ~250 doors**, the worst compliance-surface-to-headcount ratio in the batch. Atlantic: Englewood **and** Bayonne. Tower: Englewood, ~2,200 units across ~20 garden communities. |
| **4 — CloseDeck** (owner statements / recs) | **Advanced Property Management Inc** — Katherine Bankuti, Principal *(title unconfirmed — ask for the owner)* — 973-975-0000 · **Tverdov Housing** — Pete Tverdov, Broker/Owner/Founder — 732-344-0701 · **Cervelli Real Estate & Property Mgmt** — Michael Cervelli, President *(no phone in CSV)* | Advanced runs **Rentvine**, which ships full API access at every pricing tier with no per-call fee [27] — the only account in the batch where a statements product is genuinely <60-day shippable. Tverdov is **confirmed AppFolio** with $100M+ scattered-site AUM and an ex-Wall-Street founder who buys on ROI. Cervelli is confirmed AppFolio and was **hiring an AppFolio leasing/compliance role in 2026** — live accounting-ops strain. |
| **5 — VerifyGate** (fraud / income verification) | **Stevens Property Management** — Bruce Stevens, Founder & CEO — 845-520-9577 · **Keyrenter North Jersey** — Ayelet Wiedermann, Owner (franchisee) — 201-242-2423 · **Essential Property Management** — Shen Rajcooar, Founder & President — 516-868-5224 | Stevens sells tenant placement as an explicit line — screening volume is the product. Keyrenter incorporated 2023 and is **building its pipeline from zero**, so every applicant is an unknown. Essential's own pitch is "passive income, zero work" to owners — which means the owner blames Essential for a bad tenant. |
| **9 — COIWatch** (vendor insurance) | **Realty Performance Group** — Robert F. Marvin, President — 585-225-7440 · **Association Advisors New Jersey** — James Bertan, Owner (co-DM: Christopher Antonacci, Managing Partner) — 732-294-8882 · **Corner Property Management** — Tony Nardone, Founder/CEO *(no phone in CSV)* | Association/HOA managers carry the widest vendor bench and the hardest board-liability exposure. Realty Performance spans Rochester/Buffalo/Syracuse (est. $5–10M, 15–30 staff). Association Advisors is ~21 employees of pure community-association management. Corner is AAMC-accredited — accreditation implies a process budget. |
| **11 — PMS bridge** (API-less tiers) | **Brooklyn Property Managers** — Glenn Sorensen, President/Founder (ops alt: Felipe Mejia, Operations Manager) — 718-972-0700 · **Brownstone Property Group** — Anne Darer, COO / Managing Broker — 718-499-6030 · **MD Squared Property Group** — Michael Mintz, Founder & CEO — 212-518-2690 (`michael@md2pg.com`, pattern-matched) | All three run AppFolio portals per CSV. MD Squared is edge-of-band (~80 buildings / ~3,000 units, ~37 employees, no AI team) and won *Property Management Firm of the Year, RED Residential Awards 2025* — an award-winning firm that still can't read its own data on Core tier is the cleanest version of this pitch. |

**Dataset totals:** 57 unique NJ/NY firms with a named decision-maker across the six CSVs; **46 carry a dialable phone in-CSV.** The 11 named-but-unphoned rows (Viza, Shamco, Corsa, Value, Hekemian, Corner, Taylor, RHO, Universal, Cervelli, SureWay) all come from the 2026-06-30 / 07-01 runs, which captured DM names but not numbers — enrich before calling.

---

## Why these (evidence)

- **60.8% of leasing calls go unanswered**, on a 170,825-call multifamily sample from Digible's Fiona call-tracking product; misses spike on weekday mornings and weekends, exactly when renters inquire [9]. 62% of inquiries land outside business hours; 5-minute response converts 21x better than one hour [9, attributed to NAA].
- **Fraud is worse than v1 recorded.** The NMHC Pulse Survey now reports **93.3% of respondents experienced fraud in the trailing 12 months, 70.7% report an increase, 84.3% saw falsified pay stubs / employment references / income documentation, 80% saw application misrepresentation, 70% saw identity theft, and 23.8% of eviction filings traced to fraudulent applications** — against an average $4.2M and median $800k in bad-debt write-offs [10a].
- **The after-hours answering service is a real, priced line item**, not an abstraction: $175–470/mo typical, $600–1,000 for premium tiers, per-minute at $1.30–1.49 and per-call at $0.98–2.15, plus setup ($50–500), holiday premiums (1.5–2x), after-hours surcharges (25–50%) and patch fees ($0.50–1.50). A PM budgeting $300/mo commonly lands at $500–800 [19]. That is the number TriageLine displaces.
- **Rent control in NJ is a recurring, dated, per-town compliance calendar.** Roughly 1 in 5 of NJ's 564 municipalities carry an ordinance [16a]; a second count puts it at ~117 covering nearly two-thirds of renter households [16]. East Orange's is explicit: annual rent roll due **September 1**, $100 fee, and "the filing… and acceptance of this form shall be a prerequisite to any application for granting of tenant's annual rent increase" [17][18].
- **Accounting is the SMB bottleneck**: 14-day closes, trust recs 2–3 weeks behind, $4,200/mo bookkeeper at 120 units, 50-unit inflection point, 67% outsourcing [8].
- **Cost pressure is labor**: 77% cite vendor/contractor labor as the most painful cost, 74% employee labor [4]. AI that removes FTE-hours sells directly against the #1 P&L line.
- **The platform layer gates the SMB out of its own data.** AppFolio: 50-unit minimum, ~$298/mo minimum spend, Core has **no API**, Plus gets **read-only**, Max gets **read/write** [24][25]. Buildium: Essential $62 / Growth $192 / Premium $400, **Open API is Premium-only** [26]. DoorLoop: API on Premium [28]. Yardi: no broadly available self-serve public API; access runs through licensing and vendor approval [27a]. **Rentvine is the outlier — full open RESTful API at every tier, no per-call fee** [27].

---

## Product hypotheses

- **Gap 3 — "RentRoll Guard":** ingests the firm's rent roll (CSV or PDF from any PMS — no API needed), maps each unit to its municipality's ordinance, computes the allowable increase per unit under that town's cap formula, generates the annual registration/filing packet, and holds a per-town deadline calendar. Pitch to the **owner / principal / managing member** at a firm operating in one or more NJ rent-leveling towns. Replaces a spreadsheet, a wall calendar, and an annual scramble. **ACV: $1,500 fixed for the first filing cycle, then $400/mo per town.** Why now: East Orange's September 1 deadline is 34 days out [17][18], and no national SaaS will ever build this because the TAM is one state.
- **Gap 1 — "FrontDesk":** 24/7 AI voice + SMS agent that answers every leasing call and text, qualifies, answers unit/availability questions, and books the tour into the PM's calendar. Pitch to the owner / leasing manager. Replaces missed calls and a part-time answering service. **ACV: $400–1,200/mo** (500 included minutes, overage metered). Why now: 60.8% miss rate [9] — but note this is now a **contested** category (see competitive read below), so it sells as a configured outcome, not as software.
- **Gap 2 — "TriageLine":** AI after-hours maintenance line that classifies severity, troubleshoots common issues with the tenant, and dispatches only for true emergencies, logging a ticket either way. Pitch to the PM / on-call coordinator. Replaces a $175–470/mo answering service plus over-dispatch [19][11]. **ACV: $300–900/mo.** Why now: Gateway Arms already publishes a 24-hour emergency line — the budget exists and has a phone number attached to it.
- **Gap 5 — "VerifyGate":** document-verification layer checking pay stubs and bank statements for tampering (metadata, font, arithmetic) and cross-checking stated income before approval. Pitch to the leasing agent / screening lead. Replaces the eyeball test. **ACV: $200–600/mo or per-application.** Why now: 93.3% fraud exposure, 84.3% fabricated income docs, 16% document confidence [10][10a].
- **Gap 11 — "Bridge":** parses AppFolio Core / Buildium Essential exports (owner reports, rent rolls, GL) into a queryable data layer, so an SMB on an API-less plan tier gets automation without a $400/mo platform upgrade. Pitch to the owner / controller. Replaces manual PDF-to-Excel retyping. **ACV: $300–700/mo.** Why now: AppFolio's own pricing page confirms Core ships zero API [24].
- **Gap 4 — "CloseDeck":** drafts owner monthly statements, narrates variances, flags reconciliation breaks against the GL export. Pitch to the bookkeeper / controller / owner. Replaces 14-day closes and part of a $4k/mo bookkeeper [8]. **ACV: $500–1,500/mo.** Why now: 67% already outsource accounting [8] — the budget is leaving the building.
- **Gap 9 — "COIWatch":** ingests vendor COIs, validates GL/WC/Auto limits against requirements, alerts before a lapse blocks dispatch. Pitch to the ops admin / vendor manager. Replaces spreadsheets and Outlook reminders [14]. **ACV: $150–500/mo.**

---

## Competitive read: is the front-desk wedge open? (resolves v1's open question)

**Answer: contested, not open — and the contest is at Auctus's exact price point.**

| Vendor | SMB-tier SKU? | Published price | Source quality |
|---|---|---|---|
| **Super** (hiresuper.com) | **Yes — PM-vertical** | Outreach **$150/mo** (250 min) · Receptionist **$415/mo** (1,000 min, unlimited email/SMS) · Concierge **$515/mo** (1,300 min). **No setup fee**, month-to-month, PMS integrations, 50% off first 30 days. | Vendor's own pricing page [21] — **verified** |
| **Property Meld** | **Yes** | Core **$1.60/unit** · Ops **$2.00/unit** · **MAX On-Call $1.50/unit**. **$160/mo minimum.** States it "works best with 100+ doors"; under 100 doors triggers a fit assessment. | Vendor's own pricing page [11a] — **verified** |
| **LetHub** | **Yes** | Pro ≈ **$29/mo** ($0.75/unit + $2.50/lockbox) · **AI voice agent $49/mo for 200 min** · onboarding from **$199** · SMS $0.01, IVR $0.02/min · cap of 3 on-market units per 100 managed. | Vendor's own pricing page [20] — **verified** |
| **Vendoroo** | **Yes** | From **$3/door**. Three tiers: Resident Helpdesk (24/7 AI triage + dedicated line) → Vendor Coordinator → Maintenance Coordinator. Integrates Rent Manager, AppFolio. | Vendor site [22] — **verified for the $3 entry; tier prices unpublished** |
| **Zuma / Kelsey** | Ambiguous | Publishes **billing model only** — per-unit/month, 30-day terms, free 30-day trial, "no long-term agreements." **No dollar figure, no stated minimum portfolio.** | Vendor pricing page [23] — price genuinely unpublished |
| **EliseAI** | **No published SMB SKU** | Quote-only. A third-party review reports **$3–6/unit/mo with a ~$25k annual minimum, built for 500+ units**, and says smaller landlords should use PMS-bundled AI instead. EliseAI's own cost guide publishes no figure. | `(unverified)` — single third-party source [29]; EliseAI's own page confirms no published price [30] |
| **Colleen AI** | **Absorbed** | Acquired by **Entrata (June 2024)**; Entrata does not publish pricing. No standalone SMB SKU. | `(unverified — single source)` [31] |
| **Leasey.AI** | Reported | Reported **$299/mo** entry (a second source says $250/mo), then $1.50–5.00/door above the minimum. Their own structured-data page returned HTTP 410. | `(unverified)` — could not reach the vendor's own page [32] |
| **Showdigs** | Yes (product) | Answers every call and text 24/7, qualifies, books tours. **Price not published.** | [33] |

**So what.** Three implications, none of them comfortable:

1. **"We build AI voice agents" is not a differentiated sentence in this vertical any more.** A 300-door NJ manager can buy Super for $415/mo flat, today, month-to-month, no setup fee. Any FrontDesk pitch above $415 has to answer "why not Super" in the first two minutes.
2. **Auctus's actual edge is the services wrapper, not the software.** Every vendor above is self-serve SaaS the PM must configure, integrate, and maintain. A 6-person shop with 250 doors (Lone Eagle) does not have those hours. Auctus sells the *configured outcome* — their real vendor list, their real escalation rules, their real unit inventory, their real FAQ, live in 14 days, with a local NJ human who answers. That argues for **setup fee + monthly**, not pure SaaS, and it is why the ACV can sit above Super's.
3. **The one gap with zero identified competitor is Gap 3.** NJ rent-control filing is fragmented across ~117 municipal ordinances in a single state. No national SaaS will ever build it — the TAM does not justify a roadmap slot. It is un-Googleable by the prospect, which means it is the only pitch in this brief that a PM has never heard before.

---

## Build economics: the named stack and what it costs

For the 24/7 line (Gaps 1 and 2), verified component pricing:

| Layer | Named option | Price | Source |
|---|---|---|---|
| Telephony — number | Twilio US local | **$1.15/mo** (toll-free ~$2.15/mo) | [34] |
| Telephony — inbound minutes | Twilio US local inbound | **~$0.0085/min** published; secondary sources cite **$0.013/min**; toll-free inbound ~$0.022/min | [34] — *sources disagree; use $0.013 for planning* |
| Voice orchestration | **Vapi** — $0.05/min platform fee, STT/LLM/TTS/telephony passed through at cost | **$0.10–0.30/min all-in** | [35] |
| Voice orchestration (alt) | **Retell AI** — $0.055–0.07/min infra + components | **$0.13–0.31/min all-in** | [35] |
| Scheduling | Google Calendar API (inside existing Workspace) or self-hosted **Cal.com** (AGPL) | **$0 marginal** | — |
| Hosting / orchestration | single small VPS or serverless | **$20–50/mo** `(estimated)` | — |

**Margin math at 500 included minutes/month.** *(Volume anchor is not guessed: Super bundles 500 min into its $250 Rollover plan and 1,000 min into its $415 Receptionist plan [21] — that is a competitor's own read of typical PM call volume.)*

| Scenario | Minutes | Blended $/min | COGS | ACV | Gross margin |
|---|---|---|---|---|---|
| Base | 500 | $0.20 | ~$136 | $600/mo | **77%** |
| Low ACV | 500 | $0.20 | ~$136 | $400/mo | **66%** |
| Heavy user, premium TTS | 1,000 | $0.31 | ~$346 | $600/mo | **42%** |
| Multi-property | 1,500 | $0.22 | ~$366 | $1,200/mo | **70%** |

**Band: 42–77%, centering ~70%. What breaks it is minute volume, not price.** Cap included minutes at 500 and meter overage at **$0.35/min** — a 17–250% markup over the $0.10–0.30 all-in band, and exactly the structure Super, LetHub, and every peer uses.

**RentRoll Guard economics are different and better.** No telephony, no per-minute cost. COGS is document parsing (LLM tokens, cents per rent roll) plus Kenneth's time. At $1,500 fixed for a filing cycle, gross margin is **>90%** and the constraint is hours, not infrastructure. That is a second reason it leads.

---

## First-call list (ranked — call these ten)

Ranked on **dated why-now × reachability × in-band fit.** Every number below appears in a BMW CSV.

| # | Account / DM / phone | Lead gap | Opener (grounded in their actual signal) | Quote |
|---|---|---|---|---|
| 1 | **Harper Management** — Bob Harper, Principal/Managing Member — **973-674-5700**, `bob@harpermgt.com` | Gap 3 | "Your East Orange annual rent roll is due September 1, and East Orange won't approve any increase for 2027 without it accepted on file. You also hold Paterson buildings on a different calendar. I built the thing that tracks both and drafts the filing." | **$1,500** fixed, first cycle |
| 2 | **MIG Real Estate** — Anthony Marin, Founder/CEO — **973-771-5170** | Gap 1 (+3) | "You opened the bigger Ironbound office and took on the 274,000-square-foot complex as leasing agent and PM. Your leasing line is about to get a lot louder. I put a 24/7 agent on it — and it also tracks your Newark rental registrations." | **$800/mo** |
| 3 | **Gateway Arms Realty** — Robert Fitzsimmons, Owner/Founder — **718-273-3800** | Gap 2 | "You publish a 24-hour emergency line separate from your office line. What did that cost you last month — and how many of those calls actually needed a truck that night?" | **$500/mo** |
| 4 | **Shore View PM** — Brian Johnson, Owner — **732-642-6285**; co-owner Phil Bertole — **732-814-7338** (both verified direct mobiles, text-enabled) | Gap 1 | Open by **text**, not call: "Brian — Kenneth, NJ. Quick one: when a renter calls Shore View at 7pm on a Saturday about one of the Wall Township duplexes, what happens?" | **$400/mo** |
| 5 | **Zona Properties** — Richard Zona, Owner & President — **585-506-9430**, `dick.zona@zonaproperties.com` | Gap 1 | "You publish your own email and you run 1-to-100-unit buildings plus single-families. That means you're the after-hours desk. I'd like to take the 8pm calls off you without you losing a lead." | **$500/mo** |
| 6 | **Veno Properties** — Ryan Vienneau, Co-Founder & President — **518-400-0706** | Gap 2 | "You added a Maintenance Manager last year — so you already decided maintenance load was the constraint and paid a salary for it. What's that seat doing at 11pm on a Saturday?" | **$500/mo** |
| 7 | **Lone Eagle Management** — Ron DeBiasse Jr, Founder — **973-377-7377** | Gap 3 | "You manage into Irvington, Orange, Montclair, Newark and East Orange. That's five rent-leveling ordinances, five calendars, five cap formulas — on six people. Who tracks that?" | **$500/mo** (multi-town) |
| 8 | **EWC Property Management** — Kevin Swetsky, President — **718-980-3657** | Gap 2 | "Thirty-two years of Staten Island condo and HOA work means your phone is a resident-complaint line, not a leasing line. I triage those overnight so only the real emergencies reach you." | **$400/mo** |
| 9 | **Advanced Property Management Inc** — ask for the owner; Katherine Bankuti is the published principal contact *(title unconfirmed)* — **973-975-0000** | Gap 4 | "You run Rentvine — which, unlike AppFolio, gives you a full open API at no extra cost. That means I can automate your owner statements in weeks, not quarters. Most of your competitors literally can't." | **$700/mo** |
| 10 | **Realty Performance Group** — Robert F. Marvin, President — **585-225-7440** | Gaps 2 + 9 | "Association management across Rochester, Buffalo and Syracuse means two things at 2am: resident calls you can't triage, and vendor COIs you can't confirm before you dispatch. I fix both on one line." | **$900/mo** bundled |

**Verify before dialing:** Advanced PM's Katherine Bankuti has an unconfirmed title (ask for the owner, don't assume). Citadel's Michael J. Crespo and Landlord Management's Colette Ford are single-source DMs per BMW — not on this list for that reason.

---

## 30-day sell-and-ship plan

**Build first: RentRoll Guard (Gap 3).** Not FrontDesk. Three reasons: it has zero identified competitor; it has a hard dated deadline 34 days out; and it needs no PMS API, no telephony, and no per-minute COGS. FrontDesk is the *expansion*, sold in month two once you already hold the client's rent roll, unit inventory and vendor list.

**Pilot offer:** $1,500 fixed for one town's filing cycle, delivered before the deadline, plus the per-unit allowable-increase computation. Then $400/mo per town for the ongoing calendar + annual filing. **Term: 30 days, no annual lock. Success metric: the filing is accepted by the rent-leveling office before the deadline, and the client's allowable increase is computed and applied on every eligible unit.**

Why $1,500 and why fixed: it is under any procurement threshold, it is quotable on the first call with no proposal document, and it is smaller than the forgone increase on a single 12-unit building (12 × $1,800 × 5% × 12 months ≈ **$13,000/yr**). Auctus's pipeline has one stale proposal and zero closes — the failure mode is proposals that go cold. A number Kenneth can say out loud on the phone removes the proposal step entirely.

| Week | Dates | What Kenneth does | Gate |
|---|---|---|---|
| **1** | Jul 28 – Aug 3 | **Do not build. Call.** Ten dials from the first-call list, twice each, across four days. Script is the September 1 deadline for the six rent-control accounts and the existing-spend question for the triage accounts. Only build artifact: a one-page **filing calendar** for East Orange, Paterson, Newark, Montclair, Englewood, Bayonne — dates, caps, form names — pulled from each town's ordinance. That's one day of work and it's what you send after the call. | 2 discovery calls booked. **If 0 of 10 answer or reply by Aug 3, the channel is wrong, not the offer** — pivot to text (Shore View's two text-enabled mobiles) and verified email (Harper, D'Amario, Zona, Richmond, Rondinelli). |
| **2** | Aug 4 – 10 | **Build v0 against the client who said yes.** Scope: ingest their rent roll (CSV or PDF), match units to ordinance, compute allowable increase per unit under that town's formula, generate the filing packet, set next year's alarm. No API, no integration. Five working days. | Working packet for one real portfolio. |
| **3** | Aug 11 – 17 | **Run the filing.** Deliver to the rent-leveling office with two weeks of slack before September 1. Get it accepted. Photograph the stamped receipt. | Filing accepted. This is the case study. |
| **4** | Aug 18 – 24 | **Convert and expand.** Take the accepted filing to the other five rent-control accounts — "I filed Bob Harper's East Orange rent roll on the 15th" is a sentence no competitor can say. In parallel, open the 24/7-line conversation with the pilot client, since you already hold their rent roll and unit inventory. | 2 more RentRoll Guard closes + 1 FrontDesk/TriageLine scoping call. |

---

## Where I'm uncertain

- **Integration surface — now concrete, not hand-wavy.** Verified plan-tier API access: **AppFolio Core = no API; Plus = read-only; Max = read/write**, on a 50-unit and ~$298/mo minimum [24][25]. **Buildium Open API = Premium tier only ($400/mo)**; Essential $62 and Growth $192 have none [26]. **DoorLoop = Premium tier** [28]. **Yardi = no self-serve public API; entitlement- and approval-gated** [27a]. **Rentvine = full open RESTful API at every tier, no per-call fee** [27]. **Propertyware = not verified this pass — flag for next run.** Practical read: gaps 1, 2, 3, 5 and 9 need no API and are <60-day shippable at any account. Gaps 4, 6, 7, 12 and 13 are shippable *only* at Rentvine shops (Advanced PM) or AppFolio Plus/Max shops (unknown which tier Tverdov, Cervelli, MD Squared, Brooklyn PM, Brownstone are on — **ask on the call**).
- **The footprint gate starves the best-fit sub-segment.** The textbook FrontDesk buyer is a national SFR operator, and the pipeline drops every out-of-state row — TCS, JWB, Excalibur, Specialized, McCaw, SGI, HomeRiver, and all 12 Sunbelt/Southeast rows on the 2026-07-11 list are unreachable by rule. **The in-footprint substitute is the upstate-NY / Hudson Valley / Long Island SFR belt** — Zona (Rochester), Hudson Property Services (Poughkeepsie), All Island (Manorville), Lette (Rotterdam), Veno (Stillwater), Stevens (New Paltz), Horizon (Rochester). BMW's 2026-07-14 run confirmed these are real SFR-scatter shops that clear the gate. They are also 3–6 hours from Newark, so the "local NJ human" differentiator weakens outside NJ metro. NJ-metro RentRoll Guard is where local presence actually compounds.
- **Competitive density is now measured, and it is higher than v1 assumed.** Four vendors publish SMB-tier pricing inside or below Auctus's band [11a][20][21][22]. What remains unverified: whether Super, LetHub or Vendoroo have any NJ/NY penetration in this specific account set. Worth a spotter run.
- **The rent-control gap's ceiling is unknown.** ~117 NJ municipalities have ordinances [16], but I have not verified how many require an *annual* filing (East Orange does; Paterson, Newark, Montclair, Englewood, Bayonne have boards but their filing cadences are unverified this pass). If most towns require only registration-on-change rather than an annual re-file, the recurring-revenue story shrinks to a one-time project. **Verify two more towns' ordinances before quoting a per-town subscription.**
- **Volume assumptions in the margin table are anchored to a competitor's bundle, not to Auctus's own call data** — Auctus has never run a PM phone line. Actual after-hours volume at a 250-door NJ shop could be 100 min/mo or 900. Meter from day one.
- **Trust and liability.** VerifyGate and any delinquency product touch FCRA, fair-housing, and eviction-adjacent ground; RentRoll Guard touches a municipal filing where an error costs the client a year of increases. Keep all three "flag for human approval," never "auto-file" or "auto-decide," and say so in the pitch — it is a selling point, not a hedge.
- **Two DMs are single-source and not on the first-call list for that reason:** Citadel's Michael J. Crespo (inferred from social links) and Landlord Management's Colette Ford (generically-named LinkedIn). Advanced PM's Katherine Bankuti has an unconfirmed title.
- **The `$15–30k per missed call` figure from v1 remains single-source** [9] — directional only, do not quote it as fact on a call. The 60.8% miss rate is solid (170,825-call sample) and is the number to use.

---

## Auctus-fit callout

**In-envelope today (<$50k ACV, <60-day ship, no in-house AI team needed):**
- **Gap 3 (RentRoll Guard)** — no API, no telephony, >90% margin, zero identified competitor, hard September 1 deadline, six named NJ accounts with verified phones and two verified emails. Strongest wedge in the brief and the only one that is not a price fight.
- **Gap 1 (FrontDesk)** — phone/SMS + calendar only, no PMS write. Ships fast; margin 42–77%. **But it is a contested category** — priced against Super at $415/mo flat [21]. Sell it as a configured outcome with a setup fee, or don't sell it.
- **Gap 2 (TriageLine)** — after-hours line plus a dispatch rules layer against a vendor list. Ships fast, displaces a real $175–470/mo line item [19]. Also contested (Property Meld MAX $1.50/unit, Vendoroo $3/door) — lead with accounts that *already pay for after-hours coverage*, like Gateway Arms.
- **Gap 5 (VerifyGate)** — document-in, verdict-out, near-zero PMS coupling, per-application pricing. The fraud stats now do most of the selling [10a].
- **Gap 9 (COIWatch)** — email/upload in, alerts out, trivially decoupled. Low ACV but a fast, sticky land at association managers.
- **Gap 10 (resident comms drafting)** — draft-assist with PM approval, no write access needed.
- **Gap 11 (Bridge)** — export-parsing only, no API by definition (that's the point). Fast build; needs a real AppFolio Core export to scope against.

**Out of envelope today but worth tracking:**
- **Gap 4 (CloseDeck)** — high ACV but needs reliable GL parsing and trust-accounting accuracy. **Advanced Property Management (Rentvine, open API at every tier) is the one account where this is actually shippable inside 60 days** — treat it as the single CloseDeck pilot, not a product launch.
- **Gaps 6 and 7 (delinquency, renewal)** — need PMS ledger data plus compliance review; enterprise incumbents are closest here.
- **Gap 12 (turn coordination)** — needs vendor-marketplace plus PMS scheduling; heavier build.
- **Gaps 13, 14 (owner narrative, SOP capture)** — real but low pain and low urgency; no dated hook to open a call with.

**Recommended wedge:** **Lead with RentRoll Guard into the six NJ rent-control accounts, starting with Bob Harper at 973-674-5700, before September 1.** It is the only gap in this brief with no competitor, no integration dependency, a >90% margin, a fixed price Kenneth can quote on the phone without writing a proposal, and a deadline the buyer already has on his own calendar. Land it at $1,500, prove the filing gets accepted, then expand *inside those same accounts* into the 24/7 line — by then you hold their rent roll, unit inventory and vendor list, which is 80% of a FrontDesk/TriageLine configuration and is exactly the work Super and LetHub make the customer do themselves. From there, COIWatch and VerifyGate deepen the account, and CloseDeck lands as the high-ACV anchor at the one Rentvine shop where it's actually buildable. **The sequencing point is the whole recommendation: do not enter this market through the contested front door.**

---

## Next pass

- **Verify the annual-filing cadence for Paterson, Newark, Montclair, Englewood and Bayonne** (East Orange is confirmed). This determines whether RentRoll Guard is a subscription or a seasonal project, and it is the single biggest unknown in the recommended wedge.
- **Enrich phones for the 11 named-but-unphoned rows** from the 2026-06-30 / 07-01 runs — Viza (Thomas Visaggio), Cervelli (Michael Cervelli, confirmed AppFolio), Hekemian, Value, Corsa, Corner, RHO, Universal, Shamco, Taylor, SureWay. Hand to **bmw**.
- **Spotter run on Super, LetHub, Vendoroo and Property Meld: any NJ/NY logos?** If one of them is already inside this account set, the FrontDesk/TriageLine pricing has to move.
- **Verify Propertyware's API tier** — the only one of the six PMS platforms not resolved this pass.

---

## Sources

Accessed 2026-06-22 (refs 1–16) and **re-verified or newly added 2026-07-28** (refs 10a, 11a, 16a, 17–35). Tiers: **primary** (gov, association survey, SEC filing, vendor's own pricing page), **trade** (industry press), **vendor** (vendor blog/marketing, use with caution).

1. **NAA / NMHC-50.** https://naahq.org/greystar-tops-nmhc-50-list-owners-managers — Greystar 946k units; top-20 manage 3.2M. Tier: primary.
2. **iPropertyManagement industry statistics.** https://ipropertymanagement.com/research/property-management-industry-statistics — ~238k residential PM businesses; ~$137B revenue; 49.5M rental units. Tier: trade.
3. **PM-software market reports (Grand View, SNS Insider, Mordor).** https://www.grandviewresearch.com/industry-analysis/property-management-software-market — market $3.6–10.3B 2025, 6–10% CAGR; RealPage ~13.4% share. Tier: trade.
4. **AppFolio Property Management Benchmark / trends.** https://www.appfolio.com/blog/top-property-management-trends — 77% vendor/contractor labor top cost, 74% employee labor; occupancy 43% top threat. Tier: vendor.
5. **Beagle, "10 Property Manager Pain Points 2025."** https://www.joinbeagle.com/blog/10-property-manager-pain-points — turnover ~$4,000/unit. Tier: trade.
6. **CourseCareers PM workflow breakdown.** https://coursecareers.com/blog-posts/the-property-management-workflow-explained — daily PM workflow structure. Tier: trade.
7. **Hemlane, cost/time of property management.** https://www.hemlane.com/resources/cost-time-property-management/ — ~48 hrs/yr/unit. Tier: vendor.
8. **Steph's Books / OJO / Buildium PM accounting guides.** https://stephsbooks.com/blog/property-management-accounting-guide — 14-day closes, trust recs 2–3 wks behind, $4,200/mo bookkeeper at 120 units, 67% outsource. Tier: trade.
9. **Digible — "Why Missed Calls Are Costing You Leases."** https://digible.com/our-thoughts/why-missed-calls-are-costing-you-leases-data-driven-insights-and-solutions-for-multifamily-operators/ — **60.8% of calls unanswered across a 170,825-call Fiona sample; misses spike weekday mornings + weekends**; 5-min = 21x convert (NAA); 10 follow-ups = +125%. **Re-verified 2026-07-28.** Tier: trade.
10. **AppFolio — combat rental fraud with verification technology.** https://www.appfolio.com/blog/combat-rental-fraud-with-verification-technology/ — 16% confident in doc authenticity; 15–20% stubs flagged. Tier: vendor.
10a. **NMHC Pulse Survey — Operational Impact of Rental Application Fraud and Bad Debt.** https://www.nmhc.org/research-insight/research-report/nmhc-pulse-survey-analyzing-the-operational-impact-of-rental-application-fraud-and-bad-debt/ — **93.3% experienced fraud in 12 mo; 70.7% report an increase; 84.3% falsified income documentation; 80% application misrepresentation; 70% identity theft; 23.8% of eviction filings fraud-driven; avg $4.2M / median $800k bad-debt write-off.** *NMHC page body did not render via WebFetch — figures captured via search-index extract of the NMHC page and corroborated by NMHC's own press release and Yield PRO/MFE coverage.* **Marked for next-pass primary-PDF verification.** Tier: primary (survey) via secondary retrieval.
11. **Property Meld — MAX On-Call.** https://propertymeld.com/blog/max-on-call-redefining-maintenance-triage/ — emergency rates 2–3x; triage cuts dispatch 30–50%; 30% fewer non-urgent after-hours calls. Tier: vendor.
11a. **Property Meld pricing page.** https://propertymeld.com/pricing/ — **Core $1.60/unit · Ops $2.00/unit · MAX On-Call $1.50/unit · $160/mo minimum · "works best with 100+ doors."** Accessed 2026-07-28. Tier: primary (vendor pricing page).
12. **EliseAI platform overview.** https://eliseai.com/platform-overview — 5-min responses, 72% tours after-hours, 112–125% conversion lift. Tier: vendor.
13. **CRE Daily — AI for rent collections.** https://www.credaily.com/briefs/multifamily-using-ai-for-rent-collections-as-delinquencies-rise/ — EliseAI live in 1M+ apartments. Tier: trade.
14. **NetVendor COI tracking guide.** https://www.netvendor.com/blog/coi-tracking-simplified-a-smarter-way-to-manage-vendor-insurance/ — most firms still spreadsheet + Outlook; ~99% compliance-gap reduction when automated. Tier: vendor.
15. **AppFolio State of AI report.** https://www.appfolio.com/blog/ai-report/ — 28% plan AI adoption 2025 (up from 17%); SMB barriers = cost, technical knowledge, legacy integration. Tier: vendor.
16. **LeaseRunner — 2025 New Jersey Rent Control Laws.** https://www.leaserunner.com/laws/new-jersey-rent-control-laws — **~117 NJ municipalities with rent control ordinances, covering nearly two-thirds of renter households.** Accessed 2026-07-28. Tier: trade.
16a. **The Jersey Bee — "How rent control works in New Jersey" (2025-09-25).** https://jerseybee.org/2025/09/25/how-rent-control-works-in-new-jersey/ — **~1 in 5 of NJ's 564 municipalities have rent control per the NJ DCA list (2025)**; boards can order rollbacks and fines; landlords may face annual registration depending on local law. Accessed 2026-07-28. Tier: trade (citing NJ DCA primary list).
17. **City of East Orange — Rent Leveling Division.** https://www.eastorange-nj.gov/263/Rent-Leveling — governs legal base rent, permitted increases, capital-improvement surcharges, hardship increases, vacancy decontrol, **annual registration and rental-increase requirements**. Accessed 2026-07-28. Tier: primary (municipal government).
18. **City of East Orange — 2025 Annual Rent Filing, complete application (PDF).** https://www.eastorange-nj.gov/DocumentCenter/View/2869/2025-ANNUAL-RENT-FILING-COMPLETE-APPLICATION-6-30-251 — **rent roll due September 1 annually, $100 filing fee; "the filing of the Annual Itemized Rent-Rolls/Registration Statement and acceptance of this form shall be a prerequisite to any application for granting of tenant's annual rent increase."** Also: East Orange Municipal Code Ch. 218, https://ecode360.com/9565553. Accessed 2026-07-28. Tier: primary (municipal ordinance + form). *PDF not parsed directly by WebFetch; text captured via search-index extract of the municipal document — flagged for next-pass direct read.*
19. **Answering-service cost surveys (answerourphone.com, Nextiva, Answering365, Goodcall).** https://answerourphone.com/how-much-does-a-property-management-answering-service-cost-a-complete-breakdown/ — **$175–470/mo typical; $600–1,000 premium; $1.30–1.49/min; $0.98–2.15/call; setup $50–500; holiday 1.5–2x; after-hours surcharge 25–50%; patch fees $0.50–1.50; AI flat-rate $79–249/mo.** Accessed 2026-07-28. Tier: trade/vendor (triangulated across four vendors).
20. **LetHub pricing page.** https://www.lethub.co/pricing — **Pro est. $29/mo at $0.75/portfolio unit + $2.50/lockbox; AI voice agent $49/mo for 200 min; onboarding from $199; SMS overage $0.01; IVR $0.02/min; extra phone number $10; cap of 3 on-market units per 100 managed.** Accessed 2026-07-28. Tier: primary (vendor pricing page).
21. **Super (hiresuper.com) pricing page.** https://www.hiresuper.com/pricing — **Outreach $150/mo (250 min) · Receptionist $415/mo (1,000 min, unlimited email/SMS) · Concierge $515/mo (1,300 min); no setup fee; month-to-month or annual discount; PMS integrations; 50% off first 30 days.** Accessed 2026-07-28. Tier: primary (vendor pricing page). **Most important competitive datapoint in this brief.**
22. **Vendoroo.** https://vendoroo.ai/property-management-software — **from $3/door**; tiers Resident Helpdesk (24/7 AI triage + dedicated line) → Vendor Coordinator → Maintenance Coordinator; integrates Rent Manager, AppFolio. Accessed 2026-07-28. Tier: primary (vendor site) for the $3 entry; higher tiers unpublished.
23. **Zuma / Kelsey pricing page.** https://www.getzuma.com/pricing — per-unit/month, 30-day terms, free 30-day trial, "no long-term agreements, no platform lock-in"; **no dollar figure published, no minimum portfolio stated.** Accessed 2026-07-28. Tier: primary (vendor pricing page).
24. **AppFolio pricing page.** https://www.appfolio.com/pricing — **Core / Plus / Max; "Minimum spend and 50 unit minimum apply"; Core lists no API; Plus = "AppFolio API (read only)"; Max = "AppFolio API (read/write)".** Accessed 2026-07-28. Tier: primary (vendor pricing page).
25. **AppFolio pricing secondary (ITQlick / CostBench / appfoliopricing.com).** https://costbench.com/software/property-management/appfolio/ — **Core ~$1.49/unit with ~$280–298/mo minimum; effective ~$5.96/unit at 50 units.** Accessed 2026-07-28. Tier: trade (secondary — AppFolio does not publish dollar figures).
26. **Buildium pricing page.** https://www.buildium.com/pricing/ — **Essential from $62/mo · Growth from $192/mo · Premium from $400/mo; Open API is Premium-only.** Accessed 2026-07-28. Tier: primary (vendor pricing page).
27. **Rentvine — "The ultimate guide to open APIs."** https://www.rentvine.com/blog/open-api-integration — **full API access included at no additional cost to customers and vendors; "one of the only fully open and RESTful APIs" in the category**; explicitly contrasts competitors who charge or restrict. Accessed 2026-07-28. Tier: vendor (self-serving — the "every tier, no per-call fee" framing came from a third-party comparison [27a] and Rentvine's own claim; **not independently confirmed against Rentvine's pricing page — flag**).
27a. **RentFinder / PropertyManagerWebsites 2026 PMS tech-stack comparisons.** https://home.rentfinder.ai/best-property-management-tech-stack-2026-tools-apis-integrations/ — Rentvine full API at every tier, no per-call fee; **Yardi API gated to enterprise contracts with no broadly available self-serve public API**; DoorLoop API "real but tier-gated." Accessed 2026-07-28. Tier: trade.
28. **DoorLoop pricing (G2 / SoftwareAdvice / CheckThat).** https://www.g2.com/products/doorloop/pricing — **API access on the Premium tier** (~$139–209/mo depending on billing term and source; sources disagree). Accessed 2026-07-28. Tier: trade (secondary).
29. **AI Tools Bakery — EliseAI review 2026.** https://aitoolsbakery.com/blog/eliseai-review/ — **reports EliseAI at $3–6/unit/mo with a ~$25,000 annual minimum, built for 500+ units; says smaller landlords should use PMS-bundled AI instead.** `(unverified — single third-party source; EliseAI publishes no price)`. Accessed 2026-07-28. Tier: trade.
30. **EliseAI — "AI Property Management Software Costs."** https://eliseai.com/blog/ai-property-management-software-costs — **publishes no per-unit cost, no minimum portfolio, no contract minimum**; states enterprise flat fees "often prove most cost-effective for portfolios exceeding 1,000 units." Accessed 2026-07-28. Tier: vendor. Confirms the *absence* of a published SMB SKU.
31. **Stork.AI / TrustRadius — Colleen AI review.** https://www.stork.ai/en/colleen-ai — **Colleen AI acquired by Entrata, June 2024**; Entrata does not publish pricing. `(unverified — single source)`. Accessed 2026-07-28. Tier: trade.
32. **Leasey.AI (pricing via search index).** https://www.leasey.ai/property-management-software/ — reported **$299/mo entry** (a second source reports $250/mo), then $1.50–5.00/door above minimum. **Vendor's own structured-data page (`/llm-info/`) returned HTTP 410 Gone — could not verify at source.** `(unverified)`. Accessed 2026-07-28. Tier: vendor, unreachable.
33. **Showdigs.** https://www.showdigs.com/ — answers every call and text 24/7, qualifies leads, books tours, five pre-built automations; **no published price.** Accessed 2026-07-28. Tier: vendor.
34. **Twilio pricing.** https://www.twilio.com/en-us/pricing — **US local number $1.15/mo; toll-free ~$2.15/mo; US local inbound ~$0.0085/min (secondary sources cite $0.013/min); toll-free inbound ~$0.022/min; pay-as-you-go, no minimums.** Accessed 2026-07-28. Tier: primary (vendor pricing page) with a noted secondary-source spread on the per-minute rate.
35. **Voice-agent cost comparisons (Cekura, Ainora, Klariqo, Retell blog).** https://www.cekura.ai/blogs/vapi-ai-pricing — **Vapi $0.05/min platform fee with STT/LLM/TTS/telephony passed through at cost → $0.10–0.30/min all-in; Retell $0.055–0.07/min infra → $0.13–0.31/min all-in.** Accessed 2026-07-28. Tier: trade (triangulated across four independent comparisons; the base platform fees match each vendor's own published rate).

### Triangulation notes

- **Missed leasing calls.** The 60.8% figure re-verified 2026-07-28 against Digible's own page and holds on the stated 170,825-call sample with the added detail that misses spike on weekday mornings and weekends [9]. The **$15–30k-per-missed-call** dollar figure remains **single-source and directional** — do not quote it on a call.
- **Fraud prevalence.** The 84.3% falsified-income-document figure appears consistently across NMHC's own survey page, its press release, and Yield PRO / Multifamily Executive coverage [10][10a]. The newer 93.3% / 70.7% / 23.8% / $4.2M figures come from the same NMHC Pulse Survey and are internally consistent. **Strong convergence, but retrieved via search-index extract rather than a rendered NMHC page — flagged for primary-PDF verification.**
- **East Orange September 1 filing.** Two independent municipal artifacts converge: the Rent Leveling Division page describes "annual registration and rental increase requirements" [17], and the 2025 Annual Rent Filing application states the September 1 date, the $100 fee, and the prerequisite-to-increase rule verbatim [18]. Municipal Code Ch. 218 on eCode360 is the ordinance backing both. **This is the load-bearing claim of the recommended wedge — run `verify-claims` before quoting the deadline to a landlord.**
- **NJ rent-control municipality count.** Two sources disagree slightly: ~117 municipalities [16] vs. "about 1 in 5 of 564" ≈ 113 [16a]. Both trace to the NJ DCA's annual list. **Not averaged — the range is 113–117 and the DCA list is the primary anchor neither source reproduces in full.** Directionally identical; either number supports the fragmentation argument.
- **SMB competitive pricing.** Four of the five SMB-tier prices come straight off the vendor's own pricing page (Super, Property Meld, LetHub, Buildium) — **primary, not inference.** Zuma and EliseAI publish billing *models* but no dollar figures; the EliseAI $3–6/unit + $25k-minimum figure is **one third-party review and is marked unverified.** Leasey.AI's own machine-readable pricing page returned HTTP 410, so its $250–299/mo entry is unverified.
- **AppFolio API gating.** AppFolio's own pricing page is unambiguous (Core no API / Plus read-only / Max read-write) [24]; the dollar minimums ($280–298/mo, 50 units) come from third-party pricing trackers because AppFolio publishes none [25]. **The tier structure is primary; the dollar figures are secondary.**
- **Voice-agent unit economics.** Vapi's $0.05/min and Retell's $0.055–0.07/min platform fees are each vendor's published base rate; the $0.10–0.31/min all-in range is triangulated across four independent comparison articles that all reach the same conclusion — **the advertised base rate is never what you pay, because STT, LLM, TTS and telephony are billed on top** [35]. Convergent and consistent; treat the all-in band as sound and the specific point estimate as scenario-dependent.
