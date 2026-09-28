---
agent: aston
query: NYC residential property management, Mercedes 2026-09-21 Gap 1 (annual window-guard notice cycle) - LinkedIn post + conservative/assertive cold outreach
date: 2026-09-28
platform: LinkedIn
audience: Principal / corporate broker of a NYC managing agent of record with 10-99 buildings on HPD's registration file, reading at 9pm in late September with January's notice mailing not yet on anyone's list
offer: Auctus Diagnostic, $2,500 fixed, scoped against the firm's own rent roll, credited toward the build (a unit-by-unit tracker for the January window-guard notice cycle)
cta: Comment "unit list" for the tracker layout (post). Reply with how last January's returns went (conservative email). Book 20 minutes Tuesday or Thursday (assertive email)
angle_picked: Angle 1 (The January 16 date)
angle_alternates: Angle 2 as the follow-up post the week of Dec 1, when last year's returns are worth pulling; Angle 3 as sponsored/ad creative and pinned reply under Angle 1; conservative email to the 306 currently-filing firms, assertive email to the corporate-broker subset
---

# NYC managing agents: the January window-guard cycle (Mercedes 09-21 Gap 1)

Platform: LinkedIn (organic, Kenneth's personal profile) + cold email x2
CTA: Comment "unit list" (post); one reply question (conservative); a named day (assertive)
Offer: $2,500 fixed Diagnostic, credited toward the build

## Gap selection

Excluded by dedup: **Gap 2** (HPD registration lapse / MDL §325), mined 09-22/23 in `2026-09-22-vendasta-pricing-reframe`. Also already shipped from the same PM gap inventory: **Gap 9 Bridge** (`2026-09-19-pm-appfolio-export-gate`) and **Gap 7 RentRoll Guard** (`2026-09-15-nj-pm-rent-leveling-filing`).

Picked: **Gap 1, the NYC annual notice cycle.** It is the only remaining pain-5 gap Mercedes marks both in-envelope and uncontested ("no vendor found selling the tracked cycle"), it carries a statutory date the buyer already dreads, it needs no PMS API (so the Buildium/AppFolio "we already have AI" objection never fires), and it is the gap the Auctus-fit wedge says actually gets bought. Gaps 3/4 are contested at $415/mo, Gap 8 is contested by BedbugOps, Gap 13 folds into Gap 1, and Gap 14 is the one Buildium's $62 Essential tier hits hardest.

Scope narrowed on purpose to the **window-guard** notice. It is the one piece of the cycle verified on a primary HTML page this run (see Constraints). Lead-paint and stove-knob notices ride along in the same mailing but stay out of the copy.

## Audience

The principal or corporate broker at a Brooklyn or Queens managing agent, late 40s to early 60s, 10-99 buildings on HPD's file, maybe 8-30 staff. He is reading on his phone at 9pm on a weeknight in late September. Registration renewals just went through. Nobody in the office has put January on a list yet, but he remembers last February: a stack of unreturned forms, a super with a clipboard, and an office manager rebuilding which apartments had been checked.

Dominant emotion: low-grade dread about a known deadline. Avoidance game. Frame: less February scramble, a file that is ready if HPD asks.

## Angle 1: The January 16 date

By January 16, every apartment in every New York City multiple dwelling has to have this year's window-guard notice. That date is in HPD's own owner bulletin.

Mailing the notices is the easy part. The work starts after, when some forms don't come back, and each missing one means a visit to that apartment to find out whether a child under 11 lives there and whether the guards are in, with a record of what the super found.

Your unit list already sits in the rent roll. The returned forms sit in a folder. Nothing connects the two, so in February somebody reconciles them by hand, building by building.

I build the connection. Every unit gets a row. A returned form checks it off. An unreturned one goes onto an inspection list sorted by building and floor, and the super's notes and photos get filed against that unit, so the file is ready if HPD asks for it.

It's a fixed $2,500 diagnostic to scope it against your rent roll, credited toward the build. January 16 is under four months away.

Managing agents in the five boroughs: comment "unit list" and I'll send you the layout, meaning the row for each unit, the follow-up dates, and the one-page inspection sheet the super fills in.

## Angle 2: Last year's non-returners

Pull last January's window-guard returns and mark the apartments that never sent the form back. Then do the same for the January before that.

If the same units show up both years, that's the list your super will be knocking on again this winter, and it has been sitting in a folder in your office the whole time.

Every NYC multiple dwelling owes each apartment the notice by January 16. Every form that doesn't come back turns into a visit to check for a child under 11 and for installed guards, and somebody has to write down what they found.

I set up the tracker for that off your rent roll. One row per unit, returns checked off as they arrive, and unreturned units on an inspection list by building and floor, with last year's non-returners at the top.

Fixed $2,500 diagnostic to scope it, credited toward the build. Managing agents in the five boroughs: comment "unit list" and I'll send the layout.

## Angle 3: Price first

$2,500 fixed, credited toward the build, and your January window-guard cycle runs off one list.

Who it's for: managing agents with roughly 10 to 99 buildings on HPD's registration file, where one person in the office owns the annual notices.

What it does: every apartment gets a row. Notices go out by January 16. Returned forms get checked off against the unit. Units that never answer go to the super as an inspection list by building, and what he finds is filed against the unit in case HPD asks.

What it leaves alone: your management software and your tenants. It runs next to the rent roll you already keep.

Comment "unit list" if you want to see the layout first.

## Cold outreach: conservative

**Subject:** window-guard notices at {{firm}}

{{first_name}}, HPD's registration file lists {{firm}} as managing agent on {{n_buildings}} buildings. Each one owes every apartment the window-guard notice by January 16, and each form that doesn't come back turns into an apartment visit somebody has to schedule and document.

I set up a tracker for that cycle off your existing rent roll: returns checked off per unit, non-returns sent to the super as an inspection list by building, notes filed against the unit.

How did last January's returns go?

*(72 words. No price, no meeting ask. One question he can answer from memory; the answer tells Kenneth whether the pain is live.)*

## Cold outreach: assertive

**Subject:** {{n_buildings}} buildings, one January 16

{{first_name}}, {{firm}} is managing agent of record on {{n_buildings}} buildings in HPD's file. That's {{n_buildings}} window-guard mailings due by January 16, then an inspection for every apartment that doesn't send the form back.

If that runs today off a printed tenant list and a folder of returns, I'd replace it before January: one row per unit, returns checked off, open units routed to the super by building, notes and photos kept per unit for HPD.

$2,500 fixed to scope it against your rent roll, credited to the build. Twenty minutes next Tuesday or Thursday?

*(89 words. Price disclosed, named days. Send only to the corporate-broker subset from the HPD + DOS join, where the addressee is the signer.)*

Merge fields: `{{firm}}`, `{{first_name}}`, `{{n_buildings}}` come straight from HPD `feu5-w2e2` joined to `tesw-yqqr` (Mercedes [1][2]). `{{first_name}}` should be the DOS corporate broker where the join resolves one, otherwise the HPD agent contact. Use the count of **currently registered** buildings, not all buildings ever registered, or a stale 2024 row inflates the number and the prospect catches it.

## Why these work

- **Angle 1: loss aversion on a fixed statutory date (avoidance).** Line 1 is a date plus "every apartment," which fits the ~210-char preview. Citing HPD's bulletin is authority the reader can check. The "rent roll / folder / nothing connects them" beat names the artifact where the data already sits (les-00015), so the fix reads as wiring rather than new data collection, and the February reconciliation blames the process timing, not the office manager (les-00010).
- **Angle 2: self-audit plus repetition.** Asking him to check two Januaries turns a vague chore into a competence question (les-00013). The recurring non-returners in the same apartments rule out the "bad luck" excuse (les-00016 applied to units, not a counterparty). It asks more of the reader than Angle 1 does, which is why it follows rather than leads.
- **Angle 3: price-first qualification.** Putting the $2,500 up front screens out the sub-10-building owner who would anchor against Buildium's $62 tier (Mercedes' stated kill signal). "What it leaves alone" answers the "do I have to switch software" objection before it comes up.
- **CTA token "unit list"** echoes the piece's own mechanism (les-00009), and the promised layout names its parts: row per unit, follow-up dates, inspection sheet (les-00008).
- **Mechanism, not category.** The word "AI" appears nowhere. The pitch is a row per unit and a list for the super, because a Buildium shop already believes it pays for "AI."

## Recommended pick

**Lead: Angle 1** (The January 16 date). It hooks on a verified primary-source date in the first seven words and asks the 9pm reader for the least effort.

**Alternate use:**
- **Angle 2**: second organic post in the first week of December, when pulling last year's returns is timely and the bed-bug filing window (Dec 1-31) already has the office thinking about HPD.
- **Angle 3**: sponsored/ad creative targeted at NYC property-management titles, and the pinned first comment under Angle 1 for readers who scroll for price.
- **Conservative email**: the full list of 306 currently-filing in-band firms (Mercedes), first touch.
- **Assertive email**: only the corporate-broker subset from the DOS join, or as touch 2 to conservative non-responders 5-7 business days later.

## Constraints that shaped the draft

- **Gap 2 / §325 / registration lapse kept out entirely** per the dedup instruction. No "HPD" CTA token either, since the 09-22 brief used it.
- **Dates: only January 16 is quoted.** Verified today on HPD's December 2025 owner bulletin (HTML, primary): "BY JANUARY 16: Window Guard annual inquiry regarding the presence of a child under 11 must be delivered to all tenants in multiple dwellings." The Feb 15 return and March 1 inspection dates Mercedes cites come from PDFs read via search summary. This run confirmed them only on secondary sites (vendor blogs quoting Health Code §131.15); the amlegal statute host returned 403. The copy says "in February" and "after" and never quotes either date.
- **Found a discrepancy in Mercedes' brief:** HPD's lead-based-paint page tells tenants to return the lead notice by **February 16**, not February 15. That is one more reason the lead notice stays out of the copy.
- **Refused the "~320 forced inspections" figure.** It is Mercedes' illustration built on an assumed 40% non-return rate, which has no source. The copy asks the reader for his own return count instead.
- **No client name.** Stanton is a brokerage, not a PM reference, and naming a client publicly needs permission anyway.
- **No build-time claim.** "About a week to set up" was cut because no Auctus build of this tracker exists to time.
- **Countdown written as "under four months away,"** which stays true from Sept 16 to Jan 16, so the post doesn't expire on a day count.
- **Slop gate:** `bin/slop/score.py` on all five pieces of copy (667 words): **0.0, clean, p5 vs fleet**, no tells, 1 wordiness hit ("your office", not scored, kept).
- **Lessons ledger:** les-00008/09/10/13/15/16 applied as noted above. Two entries are corrupted and should be pruned: **les-00012** is a spend-limit error message and **les-00003** is a reflector prompt echo, neither of them a lesson. **les-00001/02** are Remotion render rules and don't apply to copy.

## Blockers before posting or sending

1. **Build the "unit list" layout before the post goes live.** The CTA promises it and it doesn't exist yet. It should be one sheet: a row per unit, the follow-up dates, and an inspection sheet.
2. **Confirm Feb 15 / March 1 on the primary text** (Health Code §131.15 on nyc.gov's health-code PDF, or 24 RCNY) before anyone says either date on a call.
3. **Confirm "child under 11" wording on the 2026-27 notice form.** DOHMH amended Ch. 12 window-guard rules on 2025-07-23 (Mercedes [19]); the Dec 2025 bulletin says under 11.
4. **Run the merge fields off the current-registration filter and the servicer exclusion** (Shellpoint, Fay, Selene, Mr. Cooper per Mercedes) before any email goes out.
5. **Confirm the $2,500 Diagnostic is still the live price card** and that "credited toward the build" matches what the portal/Stripe checkout actually says.

Nothing was posted or sent.

## Sources

Accessed 2026-09-28.
1. **Mercedes, 2026-09-21 NJ/NY PM beachhead.** `JARVIS/wiki/raw/agents/mercedes/2026-09-21-njny-pm-beachhead.md`. Gap 1, Auctus-fit callout, HPD/DOS join, 306 in-band firms.
2. **NYC HPD, December 2025 Bulletin to Property Owners.** https://www.nyc.gov/site/hpd/services-and-information/property-owner-bulletins/december-2025.page. Jan 16 window-guard delivery and "child under 11" (verified verbatim); Dec 1-31 bed-bug filing.
3. **NYC HPD, Lead-Based Paint.** https://www.nyc.gov/site/hpd/services-and-information/lead-based-paint.page. Tenant return "by February 16th" (conflicts with Mercedes' Feb 15).
4. **Secondary, unverified at primary:** precisionwindowsnj.com/blog/nyc-window-guard-law; hpdfiling.nyc/131-15-window-guards. They quote §131.15 on Feb 15 return, inspection of non-returning units, and the March 1 escalation. Not used in copy.
