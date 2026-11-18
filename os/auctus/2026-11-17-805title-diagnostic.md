# 805title / 805escrow: diagnostic + AI map

2026-11-17 · TORQUE · for Sergio Gonzalez (CEO & President). Kenneth's note on the lead: "already pretty much set, run a diagnostic on his business he uses groq and claude".

Sources:
- 805title.com: home, about, for-agents, order, careers, journal, locations.
- 805escrow.com: home, about, for-agents, order.
- Page source and DNS (MX/TXT) for both domains.
- App Store listing for "805title Close" (id6766831258).
- Santa Barbara Independent release, 2026-10-25.
- Built In company page (open roles).
- DFPI accusation PDF, 2021-01-11.

The ClosE Simple profile cited in the BMW record now 301s to CertifID's article index (CertifID bought CloseSimple), so it was not read. app.805title.com did not answer from outside.

## What they are

- **Two companies, one owner couple.**
  - **805escrow:** founded 2018, DFPI licensed (#96DBO-89529).
  - **805title:** founded 2022, CA DOI U6382. Underwritten by First American and Westcor.
  - Sergio runs 805title. Galen Callahan, his wife and co-founder, is VP of 805title and President & CEO of 805escrow.
  - Latino-founded and owned, and they lead with it.
- **Footprint:**
  - Offices: Westlake Village HQ (31344 Via Colinas, Ste 105/106), Santa Barbara (1117 State St) and Las Vegas (9205 W Russell Rd, opened June 2025).
  - Per the 10-25 release: CA DOI licensing in every county, plus a new Arizona title and escrow license.
- **Growth (their claims):** 805escrow grew 20%+ a year. The combined companies have grown 30%+ YoY since 2022.
- **Site claims (unaudited):**
  - $1.085B+ insured transaction volume.
  - 94% of files close on the original date.
  - Median 41 minutes to open a file; file issued in under 2 hours.
  - $0 claims paid.
  - 5.0 Google rating.
  - The About page also says "$4.2B policy premiums issued, 2025", which doesn't square with $1.085B of volume. Probably total policy liability. Don't quote either number back to him.
- **Model: one officer owns the file from open to close.** "No handoffs." "We don't introduce systems that distance the work from the people responsible for it." That's the brand, and it's the constraint on anything we pitch.
- **Practice:** three desks:
  - Residential, including trust/probate, mobile homes and ag parcels.
  - Commercial, including 1031 coordination, ALTA extended and construction.
  - Business escrow: bulk sales, holding escrows, liquor license transfers.
- **People on the About page (17):**

| Group | Names |
|---|---|
| Leadership | Sergio Gonzalez, Galen Callahan |
| Title | Jonathan Mayberry (Title Officer); Shannon Callahan (Title Officer Assistant) |
| Escrow | Myra Cuevas (Escrow Officer, WLV + SB, 805-568-6005); Theresa Porsche (her assistant); Veto Ruiz (Escrow Officer, WLV + SB, 805-880-2556); Hillary Herrera (Escrow Assistant) |
| Sales | 7 Account Executives: Kristina Isdahl, Tressa Golden-Mills, Sydney Vroman, Eric Pucci, Kane Alger, Harrison Koenig, Kenny Novak |
| Front desk / CEO's office | Johannah Concepcion (front desk, 805-568-7601); **Deborah Kang, Executive Assistant, Office of the CEO** (the gatekeeper for Sergio) |

  - Officer names in the app screenshots (Maren/T. Holcomb) are mock data, not staff.
- **Hiring: 7 open roles on Built In, every one of them sales.**
  - Account Executive roles in Ventura, San Diego, San Luis Obispo, Orange County (2 locations), Beverly Hills and Pasadena.
  - An Inside Sales Closer in Westlake Village.
  - No ops roles posted.

## The stack, as seen from outside

| Layer | What they run | Evidence |
|---|---|---|
| Agent / lender app | **805close**: built in-house. Net sheets (CLTA tiers, county and city transfer tax, LA Measure ULA, CA/NV proration), plain-English prelim summaries, property profiles, a "Farming" radius/boundary search, file chat with the AE, push notifications | For-agents page; App Store "805title Close", developer **805TECHNOLOGIES LLC**, v1.0.17 (Nov 5). 17 releases since ~July, with Nevada added Aug 31. The 10-25 release names it. |
| Sales CRM | **TitleKing CRM**: built in-house, "powers its internal sales team" | 10-25 release |
| AI | **Groq + Claude** (Kenneth, from the call). Most likely behind the prelim summaries and the journal. Which plan and what data goes in are unknown. | Kenneth's note. The journal publishes SEO explainers several times a month (11-12, 11-13, 11-16…). |
| Website | WordPress, custom "805title" theme shared across both domains, NitroPack CDN, GA4, Facebook pixel. 805escrow adds a LinkedIn Insight tag and a CookieYes consent banner. | Page source |
| Order intake | **Contact Form 7** on /order/: role, name, email, phone, borrower name, loan amount, property address. It goes to email, so someone re-keys it into the production system. | `wpcf7` form in /order/ source |
| Email / office | **Microsoft 365** on both domains. 805escrow's SPF also allows **ActivePipe** (real-estate email marketing) and a static IP. | MX + SPF records |
| Not visible | The title/escrow production system (SoftPro, Qualia, ResWare, RamQuest?), wire verification vendor (CertifID?), e-sign, trust accounting | Ask on the call |

## What "already pretty much set" actually means

He's right about the front office, and pitching him "AI tools" loses the call. Compared with a typical independent title company of 17 people, they already have:

- their own software company,
- an App Store app on a weekly release cadence,
- an in-house CRM,
- AI-written plain-English prelims,
- an AI-assisted content engine.

**The gap is behind the officer's desk, and the hiring makes it worse every month.**

- The production side, as listed, is **1 title officer and 2 escrow officers**, each with one assistant.
- The sales side is **7 AEs, with 7 more sales seats posted**.
- The model promises one officer per file, no handoffs.
- So every new AE pours files onto Myra Cuevas and Veto Ruiz. Nothing in the visible stack makes those two faster.
- The 94% on-time rate and the 41-minute open are what break first as volume climbs.

## The seams

1. **Order intake is a web form to email.** "41 minutes to open" is a person reading an email and keying a file. At 2x volume that's a full-time job.
2. **Two built systems, one unknown core.**
   - 805close and TitleKing are theirs, but the production system that holds the file isn't visible.
   - If 805close and the production system don't share data, someone re-keys every number. Their own copy promises "no rekeyed figures, no version drift."
3. **The AI they run touches customer data with no visible governance.**
   - Prelims, vesting, borrower names, loan amounts and uploaded documents are customer information.
   - 805escrow, a non-insurance escrow company, falls under the FTC Safeguards Rule. Its 16 CFR 314.4(f) requires choosing and overseeing every service provider that touches that data. The title side answers to ALTA Best Practices Pillar 3 reviews from its underwriters. (Both citations come from the 2026-08-29 Keel research.)
   - Groq and Anthropic become service providers the moment a prelim goes in. Nothing public shows an AI-use policy, a vendor assessment, or which plan they're on: consumer, Team, or API with zero retention.
4. **Multi-state, single team.**
   - Arizona is newly licensed.
   - The app's net sheets cover CA and NV only (the v1.0.11 notes added NV).
   - AZ fee, tax and proration rules and AZ recording practice are new knowledge for the same 3 officers.
5. **Trust money is the brand.**
   - 805escrow sells "wire fraud defense", "wire verification on every disbursement" and "daily trust-account reconciliation".
   - Context only, never raise it: a DFPI accusation dated 2021-01-11 sought to bar two former 805escrow employees (an escrow officer and the escrow manager). A DFPI special exam in Oct 2019 found $100,721.54 of unauthorized disbursements across 6 escrows (Apr–Aug 2019). The respondents were the individuals, not the company. It explains why disbursement controls are so loud on the site today.

## Where AI goes, ranked for 805

1. **Officer capacity (the wedge): an assistant on the officer's own desk, not a handoff.**
   - Order email or form parsed into a draft file opening.
   - Payoff and demand requests drafted and chased.
   - The lender CD reconciled against the escrow ledger, with mismatches flagged.
   - Missing documents chased by email from M365.
   - The status update drafted for the AE to send.
   - The officer approves every step, so the "one officer owns the file" promise holds. That's the line to use.
   - Measure: files per escrow officer per month, before and after.
   - Buyers: Sergio and Galen.
   - Why it's the wedge:
     - Their hiring creates the pain on a schedule they control.
     - It fits their brand instead of fighting it.
     - It sits in the one part of the business 805TECHNOLOGIES hasn't touched.
2. **Governance for the AI they already run.**
   - Map which data goes to Groq and Claude.
   - Move it onto the right plans (API, zero retention).
   - Write the AI-use policy and the two vendor assessments.
   - Put a redaction layer in front of anything carrying customer data.
   - Log every call.
   - It's cheap and fast, and it's the kind of paper a builder-CEO doesn't want to write himself. It's also the answer the next First American / Westcor review, or a DFPI exam, will ask for.
   - This is what Auctus signs that a $20/mo tool won't (the Keel finding).
3. **Disbursement exception watch.** A daily pass over the trust ledger that flags:
   - a payee not on the signed instructions,
   - a disbursement before funds clear,
   - a payee name that doesn't match the account,
   - a changed wire instruction.

   It backs up the reconciliation they already advertise. If CertifID already does verification, this only covers the ledger side. Ask before pitching it.
4. **Multi-state rules desk.** An officer-facing assistant over AZ/NV/CA fee schedules, recording requirements and underwriter bulletins (First American, Westcor). Lower priority, because their dev shop could build it.

**Don't pitch:**
- sales CRM, agent app, net sheets, property data or content. They built all of it.
- anything that sounds like "AI talks to your clients". It breaks the no-handoffs promise.

## Questions that finish the diagnostic (ask on the call)

1. What production system holds the file? Does 805close read from it, or is it re-keyed?
2. How many files open a month, and how many does each escrow officer carry?
3. Groq and Claude: which plans, and what goes into them (prelims, borrower names, documents)? Is there a written AI-use policy?
4. Have First American or Westcor asked about AI or vendors in an ALTA Best Practices review?
5. Wire verification: CertifID, or in-house?
6. Who builds 805close: in-house devs or a contractor? (That's their capacity, and our partner-or-compete question.)
7. When does the first Arizona file open?

## Call line

"You've built more on the agent side than any title company your size I've seen. What I'd look at is behind the officer's desk. You've got seven AEs and seven more seats posted, all feeding Myra and Veto. I can show you two or three places AI takes work off the officers without breaking the one-officer-per-file promise. Do you have 20 minutes one afternoon this week?"

## Record fixes for deals.json (not applied)

- The BMW flag "confirm 805escrow holds DFPI escrow license" is **resolved**: DFPI #96DBO-89529 is in the 805escrow footer.
- Galen Callahan is not an "alt" contact. She's co-owner and CEO of 805escrow, and the second decision-maker.
- Gatekeeper: Deborah Kang, Executive Assistant, Office of the CEO.
- Footprint is CA + NV + **AZ** (newly licensed).
