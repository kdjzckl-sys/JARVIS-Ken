---
date: 2026-10-16
author: hunter (OUTCRY dispatch)
ask: "do the main tasks: job applications, early insights programs."
mode: packet + scan (insight sweep #3)
supersedes: os/career/2026-10-15-apply-board.md
rule: hunter never submits, never creates an account, never fills a portal. Every row is a copy-paste packet; the submit click is Kenneth's.
rulings: "2026-10-16 (Kenneth): NY-only seats; unpaid is fine for insight programs. Applied below and enforced by bin/career/seat_gate.py"
---

# Apply board, 2026-10-16

## Rulings 10-16

Kenneth, verbatim: **"ok I'm only looking at NY, unpaid is fine for insights"**. Both rulings are applied to every role file, to the
queue and to this board, and they are now code. `bin/career/seat_gate.py --check` runs inside `queue_query.py --check`. Its tests are in
`bin/career/test_seat_gate.py`, and the ROLE-SPEC has a new "Seat gate" section. Score can't buy past it.

**1. Location = NY.** An in-person or hybrid seat counts only in the NYC metro: the boroughs, plus Jersey City and Hoboken. Remote stays
eligible. Every seat city was read from the posting, not the firm's HQ.
- **Killed on location (21), each logged `killed: location (Kenneth 10-16, NY only)`:**
  - **Chicago (10):** Group One (CBOE floor; its NY office isn't this seat), Gelber, Geneva, Belvedere, Transmarket, Maven, Akuna QD&S, Akuna Sneak Peek, IMC Launchpad, Old Mission.
  - **Elsewhere:**
    - RBC GM SA Origination, Wilmington DE
    - Voloridge Quant Trading, Jupiter FL
    - Garda Trading Assistant, Wayzata MN
    - Aquatic QR, Chicago/London
    - Kleiner Perkins Fellows, SF Bay Area
    - Affirm SWE and SWE-ML, San Francisco
    - SF Fed, SF/LA
    - Richmond Fed, Richmond VA
    - T. Rowe Equity Research, Baltimore MD
    - Stryker Finance, Mahwah NJ
- **Expected kills that the postings overturned:**
  - **DV Trading.** Greenhouse 4722749005 reads "Location: New York Office". Kept.
  - **Garda Rates, Credit and Mortgages.** All three name their desk "in New York" (4934006004, 6163540004, 6179468004). Kept.
  - **Graham Capital.** Applicants pick "Rowayton, CT or New York, NY". Kept: select New York. Graham assigns the office, so New York is a preference, not a guarantee.
  - **SIG Discovery.** Capital Markets 11259 and Quant Trading 11148 are both New York. Kept. Don't pick the Operations track (Bala Cynwyd).
  - **Brownstone.** 505 Fifth Avenue. Kept.
  - **Loop Taxable** is New York. **Loop Municipal** lists Chicago and New York: select New York.
- **Multi-office, kept with "select New York":** Loop Municipal, Graham, Capula, Citadel Discover, Point72, Tower, Verition, xAI, Figma, Stripe, Santander 2028 and McKinsey. For Uline, use the NYC req R265815, not Paramus. For Trillium, use the NYC req only.
- **ASK (held at watch, not killed):**
  - Bridgewater Investment Associate, Westport CT
  - Tulane IMO, White Plains NY (Westchester)
- **City not stated first-party, so held at watch:** 8VC, Houlihan Lokey Corp Dev, Jefferies GM Insight Day, JPMorganChase Fellowship, Raymond James and RBC Sophomore Insights.
- **Fresh Prints Campus Manager** is on campus at Seton Hall, with no commute. It is tagged remote and stays on watch.
- **Not touched:** PGIM Newark. It was already submitted on 09-21, and the gate doesn't reach applied roles.

**2. Unpaid OK for insight programs only.**
- **Standard Chartered Spring Insight Programme 2027 - US: promoted from watch to open.**
  - The seat passes rule 1: the req's only location is "New York, USA".
  - It closes 11-15. The program is Feb 1-3 in person, and eligibility states "Sophomore students".
  - Re-scored 72 to 82, now that the class window is stated rather than inferred.
  - The packet is built Markets-only under the track gate. ATS pass on the S&T PDF.
  - Reviewer: blocked on 2 claims, both fixed. A present-tense Acquisition Network line was cut (the internship ended Mar 2026), and so was an invented order between the two Sep 2026 projects. **That's the fifth pass running with a rounded-up claim.**
- **Re-check of everything held or killed for pay:**
  - Citi Career Insights stays at watch on score: 58, a 45-minute info session. Pay wasn't what held it.
  - Voloridge Ascend stays killed on the track gate (buy-side, 10-11).
  - SIG Predictions Cup stays killed. It's a competition, not an insight program.
  - Citi Early ID, MS Early Insights, TD and SIG Discovery now count in the split whatever their pay.

**Split after the rulings:**
- **Queue (5):** 3 remote / 0 hybrid / 2 in-person.
- **SUBMIT-TODAY (17 roles across 14 rows):** 3 remote / 0 hybrid / 13 in-person. Brownstone is the only unverified-pay row.
- Hybrid is empty and remote is all insight programs. After NEA closes tonight, 2 remote are left.

**Incident:** C: ran out of space (0 bytes free) mid-pass and truncated `areas/career/apply-queue.md` to 0 bytes. It was rebuilt from the role files, which is the queue's defined method, and every check passes. Today's hand-written countdown notes for Citi, TD and MS were re-derived, not restored. The drive is still close to full.

## Counts

- **After Rulings 10-16: 17 live packets.** RBC, Voloridge, Group One and Gelber were killed on location, and Standard Chartered was added. The counts below are the pre-ruling pass, kept as the record.
- **21 ready-to-submit packets, all re-verified live first-party today (15:30-17:00 ET).**
  - **16 from the 10-15 board.** All still live.
  - **SIG Discovery.** Live, exact class match, packet reviewed 10-14. It was missing from the 10-15 board.
  - **4 new this pass:** RBC Global Markets SA (Delaware), Voloridge Quant Trading Intern, Trillium Equity Trader NYC and Capula Trading & Research.
- **New role files: 13.** 4 have packets, 3 are on watch and 6 are killed. Details below.
- **Closed or gone: 2.**
  - Bracebridge: the Greenhouse posting now returns 404 after its noon close. It stays killed per your 10-12 call.
  - NEA closes tonight.
- **Killed this pass: 6.** Walleye vol QR, Quantbot ML Research Engineer, Five Rings Trading Ops Engineer, Jain Global x2, and Voloridge Ascend (track gate).
- **Every new packet went through the ATS gate and one fresh-context reviewer, then was revised once.**
  - **Capula and Voloridge** were blocked on claims. Capula said "the market I've spent the most time on is rates" when the record is mostly equities. Voloridge had the benchmark finding the impact-rule bug, which reverses the resume's order. Both were fixed.
  - **RBC and Trillium** had no unsupported claims, but both letters were rebuilt once for weak bridges and generic lines.
  - **Recurring defect, now four passes running:** rounding a claim up past the record, here by reversing cause and effect or inflating "most time".
- **Split against your 50/25/25 paid rule, across the 21 packets:**
  - Paid and counted: **1 remote (NEA, dies tonight), 0 hybrid, 14 in-person.**
  - Unverified pay: Citi, MS, SIG, Voloridge, Brownstone. Group One and Gelber are held on the Chicago call.
  - **After tonight the paid-remote bucket is empty, and today's sweep found no paid remote or hybrid trading or AI-trading intern seat at any firm with 500 or fewer people.** That is a market fact, not a sourcing gap: about 400 ATS endpoints were probed. Remote 50% can't be filled from this lane.

## The two lanes, honestly

**Summer 2028 bank S&T: nothing to apply to this month.**
- **JPM first.** The Oracle HCM API (CX_1001) was queried on "2028", "Summer Analyst", "Sales and Trading", "Global Markets", "Markets Program", "sophomore" and "Asset Management Summer Internship".
  - Every req titled "2028" is a Tokyo full-time analyst role.
  - There is no US CIB Markets 2028 Summer Analyst and no JPMAM 2028 program.
  - The US 2027 Markets SA req is no longer listed either.
- **The same is true at the other 28 banks and asset managers checked:** GS, MS, BofA, Citi, Barclays, DB, WF, TD, BMO, Mizuho, MUFG, RBC, Jefferies, Nomura, Santander, Guggenheim, BlackRock, PGIM, Fidelity, T. Rowe, Neuberger, Invesco, Nuveen, Wellington, AQR and others.
- **Evercore ISI (on board) is still the only live 2028 S&T seat anywhere.**
- **Signal:** Piper Sandler posted a 2028 IB Summer Analyst req (Energy, Houston, R-100745, about 10-14). It's IB, so it wasn't filed. It is the second bank after Evercore to open a 2028 req, so the mid-market cycle is starting. Expect bulge-bracket 2028 S&T reqs from about December to Q1 2027.

**Summer 2027 small-firm lane: thin, and almost all class of 2028.**
- 9 net-new paid postings at firms with 500 or fewer people.
- **Only Voloridge clears a May-2029 grad as written.** Trillium, Capula, Walleye, Akuna and Quantbot ML all state 2027/2028 windows.
- Under your apply-anyway rule, Trillium (NYC cash equities, the #1 desk in your brief) and Capula got packets. The rest were watched or killed on fit, not on class year.
- **Quantbot is now live** with 3 NY seats (`firms.md` row 51 updated).

**One bank summer seat written for your class: RBC.**
- The insight sweep turned up RBC's "2027 Global Markets Summer Analyst, Origination - Delaware".
- Eligibility, verbatim: "(Sophomore status or rising Junior)". Paid, salaried. Closes 11-13, accepted until 11:59 PM on 11-12.
- It's a junior trader seat on the ABCP conduit desk in Wilmington, DE.
- It's the only Summer 2027 bank Global Markets seat on the board that names sophomores. Score 77, packet built.

## Insight sweep #3 (S&T-only gate)

- **Morgan Stanley Early Insights:** the posting text still states no close date.
  - MS's own careers feed (`morganstanley.com/web/career_services/webapp/service/careerservice/eventdetails.json?category=sg`, read today) carries **eventEndDate "Friday, October 30, 2026"** for opp 22166, against sessions starting 11-02.
  - On 10 of 10 feed events whose text states a registration deadline, that field equals the deadline.
  - Treat **10-30 as real and submit by 10-29.** It's ~12 min.
- **TD Invest in Success:** live, closes 10-28 11:59 PM ET, $30-45/hr stated.
- **Standard Chartered Spring Insight Programme 2027 - US: posted today.**
  - Closes **11-15**. Feb 1-3, 2027, NYC. "Sophomore students". Exposure to "Markets, Global Banking, Coverage Banking and Transaction Banking". Fast-track to the 2028 NY Summer Internship.
  - **Stated unpaid**: "an unpaid educational workshop".
  - Held at watch on your insight-exemption call (see the decisions list).
- **New info-only item (no seat, no queue slot):** BofA "The Power to Move Markets: Global Markets & Global Research", virtual, **Tue 10-20, 4-5pm ET**, "All are welcome". It's a 3-minute registration on bankcampuscareers.tal.net (opp 14981) if you want it.
- **New interest form, fails the gate:** IMC "2027 US Chess Academy Interest Form" (Chicago). No eligibility, dates or pay stated. Name and resume only. Not filed.
- **Status changes:**
  - Nomura: the URL on file is the 2021 edition, and only London editions are live.
  - Jefferies: the only insight day is "Class of 2029: Investment Banking Insight Day", which is IB-only, so nothing in Markets. Kill candidate after 11-15.
- **Not posted yet:** JPM Fellowship, Barclays Discovery, RBC Sophomore Insights, SMBC Launch, MUFG, Macquarie NY, DB Virtual Insight, UBS, Two Sigma, IMC Launchpad, HRT Inside HRT, and Jane Street Preview/SEE (notify-me forms only).
- **Could not verify:** Citadel and Citadel Securities (403), BNP, Stifel, Raymond James, Cantor, PIMCO, SocGen.
- **Killed under the gate:** Jefferies IB Insight Day, GS Possibilities (first-year only, closed), HRT WiTTI and Explore (wrong cohort), BMO DCM, and UK-only programmes.
- `track_gate.py` reports 0 violations, and `queue_query.py --check` passes.

## The board, by close date

"Days" counts from 10-16. Every packet is in `areas/career/roles/<slug>.md` under `## Packet`.

| # | Firm / seat | Close | Days | Elig. | Mode | Pay | Min | Slug |
|---|---|---|---|---|---|---|---|---|
| 1 | NEA Undergraduate Fellowship | **10-16 11:59pm PT** | **0** | yes | remote | paid | 20 | `nea-undergraduate-fellowship` |
| 2 | Citi Early ID, Markets (S&T) | 10-23 11:59pm ET | 7 | yes | remote | unverified | 20 | `citi-early-identification` |
| 3 | TD Invest in Success (Global Markets) | 10-28 11:59pm ET | 12 | yes | in-person | $30-45/hr | 15 | `td-securities-first-look-invest-in-success` |
| 4 | Morgan Stanley Early Insights (S&T) | 10-30 (MS feed field) | 14 | yes | remote | unverified | 12 | `morgan-stanley-early-insights` |
| ~~5~~ | ~~RBC 2027 GM Summer Analyst, Origination (DE)~~ **KILLED 10-16: location (Wilmington DE)** | ~~11-13~~ | | | | | | `rbc-2027-global-markets-summer-analyst-origination-delaware` |
| 5 | **Standard Chartered Spring Insight 2027 - US (NYC)** PROMOTED 10-16 | 11-15 | 30 | yes | in-person | unpaid (insight: exempt) | 15 | `standard-chartered-insight-program` |
| 6 | Evercore ISI 2028 Equities S&T | 11-15 | 30 | yes | in-person | $115k | 35 | `evercore-isi-equities-sales-trading-2028` |
| 7 | SIG Discovery, Capital Markets / QT (both NY) | 11259 none stated; QT 11148 11-16 | 31 | yes | in-person | unverified (insight: exempt) | 15 | `sig-discovery-program` |
| 8 | Garda Rates / Credit / Mortgages (NY desks, verified 10-16) | rolling | - | yes | in-person | $55/hr | 30 for 3 | `garda-*-trading-analyst-intern-s2027` |
| 9 | Graham Capital 2027 Summer (**select New York**) | - | - | yes | in-person | $40-55/hr | 15 | `graham-capital-summer-internship-2027` |
| 10 | Loop Capital Taxable (NY) + Municipal (**select New York**) S&T | - | - | yes | in-person | $22-30/hr | 25 for 2 | `loop-capital-*-sales-trading-intern-2027` |
| ~~11~~ | ~~Voloridge Quant Trading Intern~~ **KILLED 10-16: location (Jupiter FL)** | | | | | | | `voloridge-quantitative-trading-intern-2027` |
| 12 | **Trillium Equity Trader Intern (NYC)** NEW | - | - | no (Spring 2028) | in-person | $1,000/wk | 10 | `trillium-summer-2027-equity-trader-internship-nyc` |
| 13 | Five Rings LINK 2027 | - | - | yes | in-person | $2k stipend | 12 + transcript | `five-rings-link` |
| 14 | DV Trading F&O Intern | - | - | yes | in-person | $18.75/hr | 12 | `dv-trading-fo-trading-analyst-intern-s2027` |
| 15 | **Capula 2027 Trading & Research (NY)** NEW | rolling | - | no (2027/28) | in-person | "Competitive salary" | 25 | `capula-2027-trading-and-research-summer-internship` |
| 16 | Brownstone (email interns@) | rolling | - | yes | unverified | unverified | 10 | `brownstone-investment-group-internship-2027` |
| ~~17~~ | ~~Group One / Gelber~~ **KILLED 10-16: location (Chicago)** | | | | | | | `group-one-*`, `gelber-*` |
| w | Maxim (Not Open, apps through Dec), Academy (interest form, select New York), Quantbot Data Trading Analyst (64), Quantbot QR | | | | | | | watch |
| ask | Bridgewater IA (Westport CT), Tulane IMO (White Plains NY) | | | | | | | your call |

**Referrals.** The only warm thread is still Adeel Quraish at Morgan Stanley. Every other name is a cold contact who has never been messaged, so nothing in a form gets a referral name.
- **Voloridge:** `john-stein.md`, the CMO, whose remit includes firmwide recruiting. He's the right person if extro sends one note there.
- **RBC:** Blake Gwinn and Izaac Brook (US Rates Strategy) and Karmina Ayoub are on file, none in Conduit Finance.
- **Quantbot:** Paul White's first touch is drafted and unsent.

Extro is saturated, so no new asks were generated.

## Decisions only you can make (one line each)

1. ~~Insight programs and the paid rule~~ **RULED 10-16: exempt.** Standard Chartered is promoted with a packet.
2. ~~Florida~~ **RULED 10-16: NY only.** Voloridge is killed.
3. ~~Chicago~~ **RULED 10-16: NY only.** Group One and Gelber are killed.
4. ~~Wilmington~~ **RULED 10-16: NY only.** RBC is killed.
5. **Voloridge Ascend** stays killed on the buy-side track gate (10-11). The NY ruling doesn't reopen it.
6. **NEW, ASK:** Bridgewater (Westport CT) and Tulane IMO (White Plains NY) are commuter-ring seats. Yes or no on each? Both are held at watch until you answer.

## What only you can supply

- Workday, tal.net and iCIMS accounts.
- An unofficial transcript PDF (Five Rings).
- Cover-letter PDFs saved from each packet.
- EEO fields.
- Your high school (Trillium).
- Nationality and address (Capula).
- Comp range (Voloridge).
- SQL / Bloomberg / personal-trading answers: say yes only if it's true.
- Work authorization Yes and sponsorship No come from `profile.yml` (08-28).

---

## SUBMIT-TODAY

These can be pasted and submitted right now. Every answer is written in the role file's `## Packet`. Order is deadline first, then fit. **Re-cut after Rulings 10-16: every seat below is NYC or remote, verified from the posting.** Doing the first five takes about 1 h 40 min.

| # | Packet | Portal | Deadline | Est. min |
|---|---|---|---|---|
| 1 | **NEA Undergraduate Fellowship** (remote; read the Airtable questions first; you write the company pick and your spring hours) | https://airtable.com/appZW1wQIX9ki0dUE/pagtT0idgPmbZyNSY/form | **TONIGHT 11:59pm PT (2:59am ET)** | 20 |
| 2 | **Citi Early ID, Markets (S&T)** (virtual) | https://citi.wd5.myworkdayjobs.com/Citi_Early_Careers_Events_Site/job/New-York-New-York-United-States/Early-ID-Program---Markets--Sales---Trading---Fall-2026---New-York-City_261000166 | 10-23 11:59pm ET | 20 |
| 3 | **TD 2027 Invest in Success** (NYC; essay PDF already in `Downloads/applications-2026-10/`) | https://td.wd3.myworkdayjobs.com/TD_Bank_Careers/job/New-York-New-York/XMLNAME-2027-Invest-in-Success-Program--New-York-_R_1515362 | 10-28 11:59pm ET | 15 |
| 4 | **Morgan Stanley 2026 Early Insights**, S&T (virtual, opp 22166) | https://morganstanley.tal.net/vx/lang-en-GB/mobile-0/brand-2/candidate/so/pm/1/pl/2/opp/22166-Morgan-Stanley-2026-Early-Insights-Program/en-GB | 10-30 (feed field; submit by 10-29) | 12 |
| 5 | **Evercore ISI 2028 Equities S&T** (NYC; spends 1 of Evercore's 2 slots) | https://evercore.tal.net/vx/lang-en-GB/mobile-0/appcentre-1/brand-6/xf-99abffff1473/candidate/so/pm/1/pl/2/opp/3260-2028-Equities-Sales-Trading-Summer-Intern-Program-New-York/en-GB | 11-15 | 35 |
| 6 | **Standard Chartered Spring Insight 2027 - US** NEW 10-16 (NYC, Feb 1-3; Markets only; unpaid, insight-exempt) | https://jobs.standardchartered.com/job/Spring-Insight-Programme-2027-US/63952-en_GB | 11-15 | 15 |
| 7 | **SIG Discovery, Capital Markets 11259** (+ QT 11148 optional; both NY. Not the Operations track, which is Bala Cynwyd) | https://careers-sig.icims.com/jobs/11259/login | QT 11-16 | 15 |
| 8 | **Garda Rates, then Credit, then Mortgages** (all three NY desks) | https://job-boards.greenhouse.io/gardacp/jobs/4934006004 · /6163540004 · /6179468004 | rolling | 30 |
| 9 | **Graham Capital 2027 Summer** (**select New York, NY** as the preferred office) | https://job-boards.greenhouse.io/grahamcapitalmanagement/jobs/4721074005 | rolling | 15 |
| 10 | **Loop Taxable, then Municipal S&T** (one Paycor sitting; on Municipal, **select New York**) | https://recruitingbypaycor.com/career/JobIntroduction.action?clientId=8a7883d05ebffe4f015ec51feda94112&id=8a7887a19fd3ba9001a01ae5c98413e5&source=&lang=en | rolling | 25 |
| 11 | **Trillium Equity Trader, NYC req only** | https://www.trlm.com/apply/5076003007?gh_jid=5076003007 | rolling | 10 |
| 12 | **DV Trading F&O Intern** ("Location: New York Office") | https://job-boards.greenhouse.io/dvtrading/jobs/4722749005 | rolling | 12 |
| 13 | **Brownstone** (505 Fifth Ave; resume + letter to interns@brownstone.com) | mailto:interns@brownstone.com | rolling | 10 |
| 14 | **Capula Trading & Research** (**select New York**; stop if 2029 isn't in the grad-year dropdown) | https://apply.workable.com/capula-investment-management-ltd/j/A15A62A8BE/ | rolling | 25 |

**Not on the list:**
- Five Rings LINK (NYC, 12 min) needs your transcript first.
- Bridgewater (Westport CT) and Tulane IMO (White Plains NY) wait on your ASK call.
- Killed 10-16 on location: RBC (Wilmington), Voloridge (Jupiter), Group One and Gelber (Chicago).

## Verification record (first-party, 2026-10-16)

- **Greenhouse boards API, HTTP 200:**
  - Garda 4934006004, 6163540004 and 6179468004 ($55/hr)
  - Graham 4721074005 ($40-55/hr)
  - Five Rings 5394515008 ($2,000 stipend)
  - DV 4722749005 ($18.75/hr)
  - Gelber 4716779006 ($35/hr; "graduating in 2027 or 2028")
  - Voloridge 4405530009 and Ascend 4328356009 ("open until October 31, 2026")
  - Trillium 5076003007 ($1,000/week; "Spring 2028 graduation")
  - Quantbot 4299767009 ($70-95k prorated), 4299496009 and 4340833009
  - Walleye 4676334006
  - Five Rings 5420708008
- **Greenhouse API, HTTP 404:** Bracebridge 4729561005.
- **Paycor:** Loop 415 and 417 ($22-30/hr).
- **ApplicantPro:** Group One 4192883.
- **Workable:** Capula A15A62A8BE.
- **Workday CXS:**
  - Citi 261000166 (canApply true; "Applications close on October 23rd at 11:59 PM ET")
  - TD R_1515362 (endDate 10-28)
  - RBC R-0000188791 ("Application Deadline: 2026-11-13")
- **tal.net:**
  - Evercore opp 3260 ("close November 15, 2026")
  - MS opp 22166 (no close stated), plus MS eventdetails.json (eventEndDate 10-30)
- **careers.sig.com API:** 11259 and 11148 live.
- **Employer pages:**
  - Standard Chartered req 63952 (Posting End 15/11/2026; "unpaid educational workshop")
  - neafellowship.com ("open until Friday, October 16 at 11:59pm PT")
  - brownstone.com/join-us
  - Maxim careers API ("Summer 2027 Internship (Not Open)")
  - academysecurities.com/careers
- **Checks:** `queue_query.py --check` PASS (manifest NEA, Citi, TD, MS, RBC); `undated.py --check` PASS (26); `track_gate.py` 0 violations; `cv_route.py prose` clean; `drafts.py` 40 pending, 0 submitted.
- **Posting texts** for the new packets are saved in `areas/career/postings/<slug>.txt`. The ATS reads are recorded in each role file's `ats:` field.
