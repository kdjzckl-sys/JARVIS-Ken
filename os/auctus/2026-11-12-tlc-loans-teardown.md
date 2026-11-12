# TLC Loans (Trinity Lending Company): teardown + AI map

2026-11-12 · TORQUE · for John Fornino's callback (Keith picked up 11-12 and said John will call back)

Sources: tlc-loans.com (home, about-us, realtors-hub, contact, news), the borrower-app JS bundle at tlc-loans.my1003app.com, the site's form-widget config, DNS (MX/TXT), ARIVE support docs and pricing page, SocialJack case study, prior bmw/cruise/apex records in areas/auctus/. NMLS Consumer Access sits behind a captcha, so it was not read.

## What they are

- **A mortgage broker, not a lender.** Their own FAQ: "a mortgage broker helps you compare loan programs from lenders." They shop wholesale lenders and earn broker comp; they don't fund loans.
- Legal name Trinity Lending Company, brand TLC Loans, company NMLS #2762052. HQ is 1501 Hamburg Tpke Ste 303, Wayne NJ 07470. Main line (973) 453-5692, info@tlc-loans.com.
- Licensed in NJ, FL, CO and PA.
- Products: conventional, FHA, VA, first-time buyer, jumbo, refi. No non-QM, DSCR or commercial is advertised.
- **New shop.** Site assets are dated 2025/09. John Fornino was the #1 LO at HQM (High Quality Mortgage, Fairfield, est. 2015) and brought the team over: Corsi and Elkhatibe were on HQM's roster in our June records. hqmloans.com resolves but doesn't respond as of 11-12.
- John has 25 years in the business and $1B+ funded. His pitch is personal: "if you ever did a loan with HQM, you worked directly with him."
- Team of 8 on the About page:
  - John Fornino, Owner
  - Rick Patane, VP / Chief Processing Officer
  - **Keith Corsi, VP / Head of Loan Operations** (almost certainly the "Keith" who answered on 11-12)
  - Vincent Fornino, Director of Growth & Partnerships
  - Jose Diego Lopez, Sr Loan Advisor (Spanish)
  - Abed Elkhatibe, Sr Loan Advisor (Arabic)
  - Nancy Zarzar, Client Relationship Manager
  - Kenneth Abel, Mortgage Lending Specialist
- Growth channels:
  - Realtor partnerships. The Realtors Hub promises a direct line to John, co-branded marketing, "weekly loan status updates, no chasing needed", pre-approvals in about 24 hours, and weekend/after-hours support.
  - Past-client relationships.
  - A weekly SEO blog, posted every Monday, agency-produced.
  - Facebook, Instagram and YouTube.

## The stack, as seen from outside

| Layer | What they run | Evidence |
|---|---|---|
| LOS + POS + pricing engine | **ARIVE** (all-in-one broker platform: LOS, borrower app, pricing engine, wholesale lender marketplace) | Every "Apply Now" opens tlc-loans.my1003app.com. Its bundle carries ARIVE's terms text and support@arive.com. |
| Seats | About 6 originator seats | Per-LO ARIVE apps for johnfornino, vfornino, keithcorsi, rickpatane, diego-lopez and abed. Nancy and Kenneth Abel have none. ARIVE lists about $70-80 per originator per month, so roughly $500/mo all-in. |
| Web lead capture / CRM | **Vendasta** forms, white-labelled by the agency | The contact form posts to forms-prod.apigateway.co with an "AG-" account-group id. That is Vendasta's API gateway. |
| Website / SEO / social | SocialJack Media (NJ agency; same agency did HQM's "10x growth" case study) | "Created by SocialJack Media" in the footer. Custom React build, Google Translate widget. |
| Analytics | GA4 (two properties), GTM, CrazyEgg heatmaps, tel:/mailto: click events | Page source. |
| Email / office | **Microsoft 365** | MX = *.mail.protection.outlook.com, SPF includes outlook, MS= TXT. |
| Not visible | Credit/VOE vendor, e-sign, doc vendor, phone system, any CRM beyond Vendasta | Ask on the call. |

**The seams:**
1. Web leads land in an agency-owned Vendasta account, and borrower apps land in ARIVE. Nothing visible connects the two.
2. The **"Realtor Referral Form" on the Realtors Hub is a dead tile.** It is not a link and not a form. Their #1 partner channel has no intake.
3. "Weekly status updates, no chasing" is a promise made on the site. Someone types those by hand, or they don't go out.
4. An ops VP picked up the main line, so there's no front desk. That matters given "weekend or after-hours support" is promised.

ARIVE facts that matter for a build:
- Zapier integration is on the Pro plan and above, at company/branch or user level.
- Triggers include New Loan, New Lead and Loan Status Updated, and status is two-way.
- One CRM vendor (Shape) says Zapier access is invite-only via ARIVE. Confirm with ARIVE.
- Late-2025 releases added configurable automation rules and task templates. Those are rules-based, not AI.

## Where AI goes, ranked for TLC

1. **Realtor loop (wedge).**
   - Build the missing referral form so each referral lands in ARIVE as a lead and the right LO gets an instant text.
   - On every ARIVE status change, generate the realtor update and the borrower update automatically, via email or SMS from M365.
   - Why it's the wedge: it delivers a promise already printed on their site, it's the channel Vincent's title exists for, there's zero credit-decisioning surface, and it's buildable on ARIVE's existing triggers, so days not months.
   - Buyer: John, with Keith and Vincent.
2. **Doc chase and condition clearing (Rick Patane).**
   - Read uploaded docs against the conditions list, chase missing items by text/email, and flag stale paystubs and statements before submission.
   - Highest hours saved, deeper build. Make it project two.
3. **After-hours and overflow phone agent.**
   - Answers (973) 453-5692 when nobody can, in English, Spanish and Arabic (they staff all three).
   - Captures the scenario and books the LO. Backs the "weekend/after-hours" promise.
4. **Lender-scenario desk.**
   - The broker's core job is "which wholesale lender takes this file?"
   - AI over lender guideline PDFs and overlays answers that before the LO runs pricing in ARIVE. Internal advice only; the LO decides.
5. **Past-client book: refi and equity radar.**
   - The biggest revenue lever: 25 years of HQM borrowers and rate-drop triggers.
   - Gated on one question: **who owns the HQM client data?** Ask; don't pitch it until answered.
6. Content: skip. SocialJack already ships a weekly blog; don't compete with the incumbent agency.

## Call notes

- **Opener:** your realtor page promises weekly status updates with no chasing, and its referral form isn't clickable. You're on ARIVE, which fires an event on every status change. Auctus wires that so every realtor gets their update and every referral lands in ARIVE without Keith or Nancy typing. Ask for a specific slot (Fri/Sat).
- **Ask on the call:**
  - Loans per month.
  - Realtor share of volume.
  - ARIVE plan tier (Pro is needed for Zapier).
  - Whether anyone uses the Vendasta CRM.
  - Who processes (Rick alone?).
  - How status updates go out today.
  - Whether John has the HQM past-client list.
- **Keith is a second buyer, not a gatekeeper.** He runs loan operations. If John doesn't call back by Saturday, ask Keith for 15 minutes on how status updates go out today.

## Pipeline hygiene (flag, not fixed)

deals.json holds three rows for one man:
- `tlc-loans`: sourced, wrong email john@tlcloans.com (the real domain is tlc-loans.com).
- `tlc-loans-trinity-lending-company`: contacted, carries the 11-12 note. Its note says "phone not on site", which is stale: (973) 453-5692 is on every page.
- `hqm-loans-high-quality-mortgage`: contacted, email at hqmloans.com, a dead domain.

Merge into the TLC row.
