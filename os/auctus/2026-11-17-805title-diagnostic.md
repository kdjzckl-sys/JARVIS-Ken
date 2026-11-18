# 805title / 805escrow: diagnostic research report

2026-11-17 · TORQUE · prepared for Kenneth's callback with **Sergio Gonzalez**, President & CEO of 805title.

- **Lead record:** `805title-805escrow`, stage `contacted`.
- **Kenneth's call note:** "already pretty much set, run a diagnostic on his business he uses groq and claude".
- **Scope:** internal call prep, not a client deliverable. A client-facing version would drop sections 8 and 10.

---

## 0. Bottom line

1. **He's right that he's "set" on the front office.**
   - He owns a software company, 805TECHNOLOGIES LLC.
   - It has shipped 17 iOS releases since July.
   - It built four in-house products: 805close (agent app/portal), TitleKing (CRM), LYTI (analytics) and 805TitleIQ (AI title research).
   - Pitching him tools, apps, CRM or content loses the call.
2. **The gap is behind the officers, and his own hiring is widening it.**
   - The combined firm runs **5 escrow officers, 2 junior officers and 3 assistants**. The one title officer is also one of the 5 escrow officers.
   - Against that: **7 AEs, plus 8 sales seats posted Oct 30–Nov 4.**
   - No ops roles are posted. The brand promises one officer per file with no handoffs, so every new AE adds files to the same 5 people.
3. **The AI he already runs needs paperwork he probably hasn't written.**
   - 805escrow is a real-estate settlement provider, which the FTC Safeguards Rule names as a financial institution.
   - The rule requires choosing, contracting and **periodically assessing** every service provider that touches customer information. Groq and Anthropic qualify the moment a prelim, vesting or borrower name goes in.
   - Nothing public shows an AI-use policy, a vendor assessment, or which plans they're on.
4. **Pitch:** the $2,499 diagnostic, scoped to two things:
   - **(a)** officer capacity: where AI takes work off the officers without breaking one-officer-per-file;
   - **(b)** AI governance for Groq and Claude.
   - Retainer follow-on only if (a) finds hours.

---

## 1. Sources (all read 2026-11-17)

- **805title.com:** home, about, for-agents, order, careers, journal, locations, services (residential, commercial, business), contact, prop-19 calculator, robots.txt, post sitemap (62 post URLs).
- **805escrow.com:** home, about (the full escrow team), for-agents, order, robots.txt.
- **DNS:** MX/TXT for both domains.
- **Certificate transparency:** crt.sh, every hostname ever issued a certificate under both domains.
- **App Store:** "805title Close", id6766831258: description and full version history.
- **Ashby job board API:** `api.ashbyhq.com/posting-api/job-board/805title`, 8 postings with descriptions and pay. Also Built In's company page.
- **Santa Barbara Independent release**, 2026-10-25: "805title Inc. Expands to Three-State Footprint…"
- **SG Associates team page** (sgassociatesre.com) and the licensee.io DRE record for Sergio.
- **DFPI accusation** against two former 805escrow employees, 2021-01-11 (PDF).
- **Regulation:** eCFR, 16 CFR Part 314 (FTC Safeguards Rule), current text.
- **Vendor terms:**
  - Groq, "Your Data in GroqCloud" (console.groq.com/docs/your-data).
  - Anthropic, "API and data retention" (platform.claude.com/docs).
- **Market data:**
  - C.A.R. September 2026 sales release, as reported by National Mortgage Professional (2026-10-20).
  - CertifID's article index for its Q3 2026 fraud data.
- **FinCEN Residential Real Estate Rule status:** law-firm alerts (Davis Wright Tremaine 2026-05; others).

**Not readable:**
- The ClosE Simple profile ("Slaying giants: how Sergio Gonzalez built 805title…") 301s to CertifID's index since CertifID bought CloseSimple.
- app.805title.com did not answer from outside.
- Birdeye shows only 5 reviews and no text.
- We deliberately did not probe the `remote.` and `pbx.` hosts. Certificate records are public; touching a prospect's remote-access server is not.

---

## 2. The company

### 2.1 Entities and licenses

| Entity | What | License / ID | Evidence |
|---|---|---|---|
| **805escrow** | Independent escrow company, est. 2018, 1 office (Westlake Village, Ste 105) | **DFPI #96DBO-89529** | 805escrow footer |
| **805title Inc.** | Title insurance + escrow, est. 2022; underwriters **First American** and **Westcor** | **CA DOI U6382**; DOI licensing in **every CA county**; **Arizona** title + escrow license (new) | 805title footer; 10-25 release |
| **805title of Nevada** | Las Vegas office (9205 W Russell Rd, Ste 240), operating since **June 2025** | — | 10-25 release; locations page |
| **805TECHNOLOGIES LLC** | Their software company; publisher of the iOS app | App Store developer | App Store listing |
| **SG Associates, Inc.** | **Sergio's real estate brokerage**, 31320 Via Colinas #117 (same business park) | Brokerage DRE #01525655; Sergio Broker/Realtor DRE #01360748 | sgassociatesre.com/team |

### 2.2 Owners

- **Sergio Gonzalez:**
  - President & CEO of 805title; VP & co-founder of 805escrow.
  - Licensed CA broker; still lists himself as Broker/Realtor at SG Associates.
  - A profile summary (secondary, the ClosE Simple piece) says he and his wife launched 805escrow in 2018 during the refi boom. Having been a realtor and brokerage owner, he "understands the journey from freshman to senior agent".
  - **Read:** an agent-turned-owner who builds for agents. That's why the front office is so strong.
- **Galen Callahan:**
  - Sergio's wife and business partner.
  - President & CEO of 805escrow; VP of 805title.
  - The escrow side is hers, so she's the **second decision-maker**, not an "alt" contact.
- **Positioning:** both sites and the release lead with "Latino-founded and owned", "family-owned, privately held" and "no committees, no delays". Decisions are fast and made by two people.

### 2.3 Timeline (sources in brackets)

| When | Event |
|---|---|
| 2018 | 805escrow founded, Westlake Village [805escrow about]. First certificate for 805escrow.com, Dec 2018 [crt.sh]. |
| 2019-05 | `remote.805escrow.com` certificate issued [crt.sh]. A "remote" host usually fronts remote access to an on-prem system, which fits on-prem escrow software. **Inference; ask.** |
| 2019 | DFPI special exam begins in Oct 2019. It finds $100,721.54 of unauthorized disbursements in 6 escrows (Apr–Aug 2019) by two employees [DFPI accusation]. |
| 2021-01 | DFPI files to bar those two individuals. The company was not a respondent [DFPI accusation]. |
| 2022 | 805title founded [805title about]. |
| 2023 | Santa Barbara office opens [about]. `catalog.` and `propertyprofileapp.` hosts appear [crt.sh]: the property-profile tool predates the app. |
| 2024 | Commercial and trust desks formalized [about]. `webinar.` and `present.` hosts appear in Dec 2024 [crt.sh]: agent education / listing-presentation tools. |
| 2025 | Nevada launches in June [release]. `pbx.805escrow.com` appears in Apr 2025 [crt.sh]: a self-hosted phone system. |
| 2026-07 → 11 | iOS app v1.0.4 (Jul 17, Farming module) → v1.0.6 (Aug 12, net sheet rebuilt, LA Measure ULA) → v1.0.11 (Aug 31, Nevada) → v1.0.17 (Nov 5) [App Store]. |
| 2026-10-25 | Release: statewide CA licensing, Arizona approval, 30%+ YoY combined growth [release]. |
| 2026-10-30 → 11-04 | 8 sales roles posted [Ashby]. |

### 2.4 People: 21 named across both sites

| Function | People | Count |
|---|---|---|
| Owners | Sergio Gonzalez, Galen Callahan | 2 |
| Escrow officers | **Michael Walker** (Escrow Officer & Branch Manager), **Keith Fowler**, **Myra Cuevas**, **Veto Ruiz**, **Jonathan Mayberry** | 5 |
| Title officer | **Jonathan Mayberry**: the *only* title officer, also listed as an escrow officer | (1, shared) |
| Junior escrow officers | Shawna Grey (asst. to Walker), Hillary Herrera | 2 |
| Assistants | Lupe Cazares (to Fowler), Theresa Porsche (to Cuevas), Shannon Callahan (Title Officer Assistant) | 3 |
| Sales (AEs) | Kristina Isdahl, Tressa Golden-Mills, Sydney Vroman, Eric Pucci, Kane Alger, Harrison Koenig, Kenny Novak | 7 |
| Front desk | Johannah Concepcion | 1 |
| Office of the CEO | **Deborah Kang**, Executive Assistant: the gatekeeper | 1 |

Notes:
- No Nevada or Arizona staff are listed.
- Officer names in the app screenshots (Maren Holcomb, "T. Holcomb", "M. Reyes", "Eliot") are mock data.

### 2.5 What they claim (unaudited; don't quote back)

| Claim | Where | Note |
|---|---|---|
| $1.085B escrow transaction volume **since 2018** | 805escrow about | Cumulative over 8 years, roughly $136M a year on average |
| $1.085B+ "insured transaction volume" | 805title home | The same number reused for the title side |
| **$4.2B "policy premiums issued, 2025"** | 805title about | Can't be premiums at this size. Probably total policy liability. Inconsistent with $1.085B. |
| 94% of files close on the original date | Both | — |
| Median **41 min** to open; file issued in under 2 hrs (M–F 9–5) | Both | Opened from a web form, so a person keys it (section 4) |
| $0 claims paid; $0 client funds lost or misdirected | Both | — |
| 5.0 Google rating | Both | Birdeye shows 5 reviews |
| "94 agents in beta · 2.4k files opened in-app · 2025 · 41s median to property profile" | 805escrow for-agents (app section) | May be mockup copy. **Ask.** |
| 30%+ YoY combined growth since 2022; 805escrow 20%+ a year | 10-25 release | — |

### 2.6 What they sell

- **Residential:** resale and new construction, trust and probate, refi and HELOC, mobile and manufactured, ranchettes and small-ag.
- **Commercial:** multi-tenant retail, office condos, hospitality, farms and ranches, ALTA extended coverage, 1031 coordination, construction and development, land and subdivision.
- **Business escrow:** entity sales, bulk-sale escrows and notices, holding escrows, **liquor license transfers**.
- **Footprint:** coverage pages list 12+ counties (SB, SLO, Ventura, LA, Orange, San Diego, Riverside, San Bernardino, Kern, Monterey, Santa Clara, Alameda), plus Clark County NV and now Arizona.
- **Pricing published in their own app copy:** escrow fee "$2/$1,000 plus $250 base, split half on file". At the September 2026 CA median of $899,720, that's a **$2,049 escrow fee** per sale before title premium.

---

## 3. Market context

- **Fewer deals statewide.** C.A.R., September 2026 (released Oct 19; NMP, 2026-10-20):
  - Existing single-family sales are **down 6.5% YoY** and 3.4% MoM.
  - The annualized pace is **260,410**, the **48th straight month below 300,000**.
  - The median is **$899,720**, up 1.7% YoY.
  - Unsold inventory is 3.7 months.
  - C.A.R.'s chief economist blames rate lock-in for constraining new listings.
- **Implication:** in a flat-to-shrinking unit market, 30% growth comes from **taking share**. That's exactly what eight AE territories posted in one week is for (Ventura, SB, SLO, San Diego, Orange County, Beverly Hills, Pasadena, plus an inside closer). Share gains arrive as **more files on the same officers**.
- **Fraud pressure is rising.** CertifID's Fraud Recovery Services tracked **$50.3M at risk across 274 submissions in Q3 2026**, with submissions up nearly 50%. Mortgage-payoff fraud was 15.9% of accepted cases but more than half of losses. 805escrow sells "wire fraud defense" as a headline feature.
- **FinCEN Residential Real Estate Rule:**
  - It took effect March 1, 2026. A federal district court **vacated it and enjoined enforcement on March 19, 2026**. It's on hold, and could return on appeal.
  - If reinstated, the filing duty for non-financed transfers to entities and trusts lands mostly on the settlement agent, through FinCEN's cascade.
  - 805 does trust, probate and entity work, so it's a watch item, not a pitch.

---

## 4. The stack, as seen from outside

| Layer | What they run | Evidence |
|---|---|---|
| **Agent / lender app + client portal** | **805close** / "805title Close" (iOS) and web portals at app.805title.com and app.805escrow.com. Features: buyer and seller net sheets (CLTA tiers, county and city transfer tax, LA Measure ULA, CA fiscal-year and NV quarterly proration, HOA credits), property profiles, plain-English prelims, Farming radius/boundary search, file chat with the AE, push notifications. The client side has tasks: verify identity, buyer info sheet, send cash-to-close, wire-verification tracker. | App Store (developer 805TECHNOLOGIES LLC; no ratings yet); for-agents pages on both sites; 10-25 release |
| **Sales CRM** | **TitleKing**, in-house | 10-25 release; Ashby OC posting: "In-house CRM (TitleKing), analytics (LYTI), and AI-powered research (805TitleIQ), your competition is still using spreadsheets" |
| **Analytics** | **LYTI**, in-house | Ashby OC posting |
| **AI** | **805TitleIQ**, "AI-powered title research", named in every AE posting. Groq + Claude (Kenneth, from the call) almost certainly sit under 805TitleIQ and the prelim summaries. | Ashby postings; Kenneth's note |
| AE sales kit | "805title listing presentation, market intelligence, open house closing station, buyer and seller conversion assets"; `present.` and `webinar.` hosts | Ashby; crt.sh |
| Website | WordPress, custom "805title" theme with a design system shared by both domains, NitroPack CDN. GA4 on both; Facebook pixel; LinkedIn Insight tag and CookieYes on 805escrow. **robots.txt explicitly allows GPTBot, ChatGPT-User, ClaudeBot, anthropic-ai, PerplexityBot, Google-Extended and CCBot** ("805 Schema & Performance"), so they optimize for AI search. | Page source; robots.txt |
| Content engine | Journal: 62 post URLs; recent posts Nov 16, Nov 13, Nov 12, Oct 26, Sep 28, Sep 24… SEO explainers with a consistent voice. Most likely AI-assisted. | Post sitemap; journal page |
| **Order intake** | **Contact Form 7** on /order/: role, name, email, phone, borrower, loan amount, property address. This lands in an inbox and someone keys the file. | `wpcf7` in /order/ source |
| Email / office | **Microsoft 365** on both domains. 805escrow SPF also allows **ActivePipe** (real-estate email marketing) and a static IP. | MX + SPF |
| Phones | Self-hosted PBX (`pbx.805escrow.com`, 2025) | crt.sh |
| Remote access | `remote.805escrow.com` since 2019: likely remote access to an on-prem escrow/title production system | crt.sh. **Inference.** |
| Hiring | Ashby ATS | careers page links to jobs.ashbyhq.com/805title |
| **Unknown: ask** | Title/escrow **production system** (SoftPro, Qualia, ResWare, RamQuest, Escrow Plus?); title plant / search data source; e-sign and RON vendor; wire-verification vendor (CertifID?); trust accounting; who codes 805TECHNOLOGIES (employees or a contractor); **which Groq and Anthropic plans, and what data goes in** | — |

---

## 5. Operating model and capacity

- **The model is the moat.** "Every transaction is handled by a single escrow officer who remains responsible throughout… No handoffs." "We don't introduce systems that distance the work from the people responsible for it." Any proposal has to make the **officer** faster. It can never insert a new person, queue or bot between the officer and the client.
- **The officer does everything.** Per their own process page: opens the file within the hour, reviews the contract, sets the disbursement schedule, runs conditions, drafts prorations, phone-verifies every outgoing wire, identity-checks every signer, sits at the signing table, disburses on recording day, and archives.
- **The ratio is moving the wrong way.**
  - Today: 7 AEs for 5 escrow officers.
  - With the 8 posted seats filled: 15 sales seats for the same 5 officers. That's 3 per officer, up from 1.4.
- **Scenario (labelled, not measured):**
  - If the in-app figure of 2.4k files in 2025 is real, the 5 officers carry about **480 files a year each (~40 a month)**.
  - If each new AE seat brings only 5 closed files a month once ramped, the 8 seats add **~40 files a month**. That's **one officer's entire load**, with no ops hire posted.
  - Question 2 below replaces this with real numbers.
- **Title concentration.** One title officer (Mayberry), who is also an escrow officer, plus one assistant and 805TitleIQ's AI research. The brand promises "$0 claims" and prelims "read by the officer on your file, not outsourced".
  - That's **key-person risk**: vacation, illness or departure.
  - It's also an **AI-in-the-exam-path** question. Who checks the AI's read of vesting, liens and exceptions, and is that check logged?

---

## 6. Diagnostic findings

**F1. Officer capacity is the binding constraint, and their growth plan tightens it.**
- *Evidence:* section 2.4 headcount; 8 sales postings, 0 ops postings (Ashby); one-officer model (both about pages).
- *Why it matters:* the 94% on-time rate and the 41-minute open are the brand. They degrade first when files per officer climb.
- *AI move:* an officer-side assistant (see O1). Measure files per officer per month and hours per file, before and after.

**F2. Intake is form → inbox → re-key.**
- *Evidence:* the Contact Form 7 order form on both sites. Their own copy promises "no rekeyed figures, no version drift".
- *Why it matters:* every order is typed twice. Typos in vesting, loan amounts or addresses propagate.
- *AI move:* parse the order email or form, plus the attached contract, into a draft file opening in the production system. The officer confirms it.

**F3. The AI they run touches regulated customer information, and nothing shows governance.**
- *The rule (16 CFR 314):*
  - It names "an entity that provides real estate settlement services" a financial institution.
  - **§314.4(f)** requires "(1) Taking reasonable steps to select and retain service providers that are capable of maintaining appropriate safeguards for the customer information at issue; (2) Requiring your service providers by contract to implement and maintain such safeguards; and (3) Periodically assessing your service providers based on the risk they present and the continued adequacy of their safeguards."
  - **§314.4(j)(1):** a notification event involving **500+ consumers** must be reported to the FTC "as soon as possible, and no later than 30 days after discovery".
  - **§314.6** exempts firms holding information on **fewer than 5,000 consumers** from (b)(1), (d)(2), (h) and (i). Those are the written risk assessment, pen testing and vulnerability scans, the incident-response plan and board reporting. After 8 years of buyers, sellers and borrowers, 805escrow is very likely past 5,000. **Ask.**
  - The title-insurance side answers to the CA insurance regulator and its underwriters' ALTA Best Practices reviews. The escrow work is settlement services.
- *Vendor facts (from each vendor's own docs):*
  - **Groq:** "By default, Groq does not retain customer data for inference requests." It may log inputs and outputs for up to 30 days to troubleshoot or investigate abuse, unless the customer opts out in Data Controls. Batch files are kept 30 days.
  - **Anthropic API:** retained data "is never used for model training without your express permission".
  - Zero data retention is an **org-level arrangement through Anthropic sales**. It **does not cover the Claude Team/Enterprise chat interfaces**.
  - Claude **Fable 5.x and Mythos 5.x require 30-day retention** and can't run under ZDR.
  - So the exposure depends entirely on *which interface and plan* they use. A title officer pasting a prelim into a Claude Team chat is a different exposure from 805TitleIQ calling the API from a back end with ZDR on.
- *Why it matters:* this is precisely the "service provider" paper an FTC inquiry, a DFPI exam or an underwriter review asks for. They're a firm that sells "technology that protects".
- *AI move:* the governance package (see O2).

**F4. Title examination rests on one person plus an AI tool.**
- *Evidence:* section 5.
- *AI move:* a logged second-read checklist on every prelim the AI summarizes. Exceptions are diffed against the source documents, and the officer's sign-off is recorded. Pair it with a cross-trained backup.

**F5. Disbursement safety is manual, and money is the brand.**
- *Evidence:* "Every wire we send is verified with the receiving party by phone before it leaves our trust account." "Daily trust-account reconciliation." "Wire verification on every disbursement."
- *Context only:* the 2019 DFPI exam found unauthorized disbursements by two former staff. That's why these lines are loud today.
- *Why it matters:* phone verification on every wire is officer time that scales with files. Payoff fraud is the biggest loss driver in CertifID's Q3 data.
- *AI move:* a daily exception watch over the trust ledger. It flags payees not on the signed instructions, disbursements before funds are good, name/account mismatches and changed wire instructions. **Ask first** whether CertifID or similar already covers verification; this only adds the ledger side.

**F6. Three states, one officer team.**
- *Evidence:* Arizona is newly licensed; the app's net sheets cover CA and NV only (v1.0.11); no NV or AZ staff are listed.
- *AI move:* an officer-facing rules desk over AZ/NV/CA fee schedules, recording requirements and First American / Westcor underwriter bulletins. Lower priority, because 805TECHNOLOGIES can build it.

**F7. Regulatory watch: FinCEN.** The residential rule is vacated but could return (section 3). It needs a two-page readiness note, not a project.

**F8. What's already strong. Do not pitch any of these:**
- agent app, net sheets, property data, farming
- CRM (TitleKing), analytics (LYTI), content and SEO (journal, AI-search robots)
- the AE sales kit, client portal UX

---

## 7. Opportunity map (ranked)

| # | Engagement | Scope | Data needed from them | Effort | Risk | Buyer |
|---|---|---|---|---|---|---|
| **O1** | **Officer desk assistant** | Intake parse → draft opening; payoff/demand request drafting and chase; lender CD vs. escrow-ledger reconciliation with mismatches flagged; missing-document chase from M365; AE/agent status drafts. **The officer approves every action.** | Production-system access or export; 20 closed files to benchmark; officer time study (1 week) | 2–6 weeks after the diagnostic | Production-system API limits; on-prem host (`remote.`) may need a connector | Sergio + Galen |
| **O2** | **AI governance pack** | Data-flow map for Groq, Claude and 805TitleIQ; plan/interface review (API + ZDR vs. chat seats; Covered-Model retention); written AI-use policy; §314.4(f) vendor assessments for Groq and Anthropic; redaction layer before customer data leaves; call logging; FTC 500-consumer/30-day notice runbook | Their prompts and data flows; current contracts | 1–2 weeks | Low | Sergio (builder) + Galen (escrow license holder) |
| **O3** | **Disbursement exception watch** | Daily ledger pass with flags (F5) | Trust-ledger export; disbursement instructions | 1–2 weeks | Must not duplicate CertifID | Galen |
| **O4** | **Title second-read + backup** | Logged QC on AI-assisted prelims; exception diff; sign-off trail | 805TitleIQ outputs + source docs | 1–2 weeks | Touching their own product. Frame as QC, not replacement. | Sergio + Mayberry |
| **O5** | **AZ/NV rules desk** | Officer-facing Q&A over fee schedules and bulletins | Rate manuals, bulletins | 1 week | They may prefer to build it | Sergio |

**Price fit:**
- Entry is the **$2,499 diagnostic** (the price on the site).
- The diagnostic delivers the O1 time study plus the O2 gap list.
- Follow-on is the **$1,750–2,500/mo retainer band** for O1 build-and-run, with O2 as a fixed-fee add.

**Alternative play: partner, not compete.** 805TECHNOLOGIES is a product company in the making. Ask whether they plan to license 805close to other independents. If yes, Auctus could be their implementation partner. Speculative; only if he raises it.

---

## 8. Sensitivities (internal; never on the call)

- **The DFPI 2021 accusation.** It named former employees, not the company. Never raise it. It explains why money controls are their identity.
- **The one-officer model** is sacred. Never say "automate the officer", "AI talks to clients" or "handoff". Say "**take work off the officer**" and "**the officer approves every step**".
- **Builder pride.** He built more than his competitors. Lead with respect for that, then go where he hasn't built.
- **SG Associates.** He owns a brokerage that likely refers business to his title/escrow companies (RESPA affiliated-business disclosure territory). Not our business; don't touch it.
- **Unverified numbers** in section 2.5. Don't quote them back.

---

## 9. Call plan

- **Who:**
  - Main line **(805) 568-6006**. Ask for Sergio; **Deborah Kang** (Executive Assistant, Office of the CEO) will likely screen.
  - Galen is at 805escrow, **(805) 557-8069**.
  - Lead email on file: hello@805title.com (general inbox).
- **Opener (callback, since he already said he's set):**
  > "Sergio, Kenneth Lionel from Auctus. Last time you told me you're already set with Groq and Claude, and I looked: you've built more on the agent side than any title company your size I've seen. What I'd look at is behind the officer's desk. You've got seven AEs and eight more sales seats posted, all feeding five escrow officers. I can show you two or three places AI takes work off the officers without breaking the one-officer-per-file promise. Do you have 20 minutes one afternoon this week?"
- **If "we build our own":**
  > "That's why I'm not pitching software. Two things a builder usually doesn't want to own: the vendor paperwork the Safeguards Rule wants for Groq and Anthropic, and an officer time study that shows where your next 40 files a month go."
- **If "send me something":** offer a one-page version of section 7 (O1 + O2), then follow up on the call. Under the Keel Phase-0 scoring this counts as a no.
- **Questions that finish the diagnostic:**
  1. What production system holds the file, and is it on-prem (the `remote.` host)? Does 805close read from it, or is it re-keyed?
  2. Files opened per month, and per escrow officer? Is the 2.4k-in-app-2025 figure real?
  3. Groq and Claude: API with ZDR, or chat seats? Which models? What goes in: prelims, vesting, borrower names, documents?
  4. Is there a written AI-use policy and vendor assessments? Have First American or Westcor asked in an ALTA Best Practices review?
  5. Wire verification: CertifID or in-house? Who does the daily trust reconciliation, and how long does it take?
  6. Who codes 805TECHNOLOGIES: employees or a contractor? How big is the backlog?
  7. When does the first Arizona file open, and who works it?

---

## 10. Lead record corrections (not applied to deals.json)

- **Resolved:** the BMW flag "confirm 805escrow holds DFPI escrow license". It's DFPI #96DBO-89529.
- **Galen Callahan:** co-owner and President & CEO of 805escrow. Second decision-maker, not "alt".
- **Gatekeeper:** Deborah Kang, Executive Assistant, Office of the CEO.
- **Footprint:** CA (statewide DOI) + NV (since 2025-06) + AZ (new).
- **In-house tech:** 805close, TitleKing, LYTI, 805TitleIQ (805TECHNOLOGIES LLC).
- **Earlier brief error:** it said "1 title officer and 2 escrow officers". The combined firm has **5 escrow officers**, one of whom is the only title officer.
