# Reader council verdict, 2026-11-21-pass5

Three isolated reader seats per playbook (decision-maker, operator, skeptic), each graded alone against RUBRIC.md. Medians by code. Every fix below is the seat's own words.

| Playbook | Seats | Overall (median) | Book the call (yes/maybe/no) | relevance | accuracy | usefulness | credibility | clarity | length | design_structure | pull_to_call |
|---|---|---|---|---|---|---|---|---|---|---|---|
| accounting-firms | 3 | 6 | 0/1/2 | 8 | 7 | 7 | 6 | 7 | 7 | 6 | 4 |
| at-scale | 3 | 6 | 0/3/0 | 6 | 6 | 6 | 5 | 7 | 7 | 7 | 4 |
| construction | 3 | 6 | 0/3/0 | 8 | 7 | 7 | 6 | 6 | 8 | 7 | 5 |
| distribution | 3 | 7 | 0/3/0 | 8 | 7 | 8 | 6 | 8 | 7 | 7 | 5 |
| home-services | 3 | 6 | 0/1/2 | 7 | 7 | 6 | 6 | 6 | 8 | 7 | 4 |
| law-firms | 3 | 6 | 0/3/0 | 8 | 8 | 7 | 7 | 6 | 7 | 7 | 4 |
| property-management | 3 | 7 | 0/3/0 | 8 | 8 | 7 | 6 | 7 | 7 | 7 | 5 |
| real-estate | 3 | 6 | 0/3/0 | 8 | 7 | 7 | 6 | 7 | 7 | 7 | 5 |
| title-escrow | 3 | 6 | 0/2/1 | 7 | 7 | 7 | 5 | 8 | 7 | 7 | 4 |
| wealth-advisory | 3 | 7 | 0/2/1 | 8 | 8 | 7 | 7 | 7 | 7 | 7 | 5 |

## accounting-firms

### Seat A: Managing partner of a 55-person NJ accounting firm (tax, audit, advisory), about 8 weeks out from busy season

Overall 6 · book the call: **no** · stopped reading at: finished, but skimmed the Leak 1 split slide and the combined-cost statement slide

> This is the first vendor deck I've seen that knows what an 8879, an NJ-630, SQMS No. 1 and a WIP write-down are, and the Leak 3 slides describe my realization problem better than some of my partners do. But the call promises what the deck already handed me, the firm has no clients and says nothing about what it would touch on my side, and nothing can go live before April 15 anyway, so I'd give the scorecard to my COO and look again in May.

**Top fixes**

1. *The 20 minutes (closing)*: Make the call produce something this week. Before the December engagement-letter and fee round, we mark which fixed-fee engagements ran over last season and hand back the scope and fee language for this year's letters. (As written, the call repeats the deck's own cost table, and nothing goes live before April 15, so I have no reason to book now instead of in May.)
2. *Before you automate anything*: Add a second half on the vendor's side: what data you touch, where it's stored, that nothing trains on it, whether an LLM ever sees client data, your own WISP, and your insurance. (The deck makes me check my WISP and 7216 consent but is silent about the vendor. Security is the first question my partners will ask, and an unknown firm with no clients has to answer it first.)
3. *Statement slide with the Leak 1, 2 and 4 costs*: Replace the wall of numbers with one table, a row per leak, the same lifetime-value method for every lost client, and a total. Place it after Leak 4. (Right now Leak 4's cost shows up before Leak 4 is introduced, Leak 1 uses a different method, and I can't read that slide in the 10 seconds a slide gets.)
4. *The 20 minutes (closing)*: Replace 'we build the follow-up and status systems' with one named build inside CCH Axcess, Karbon or TaxDome, and give a rough price range. (That line is too vague for me to tell whether my IT provider or my firm administrator could do it with what we already pay for, and that's the straight answer the call promises.)
5. *Leak 1*: Cut Leak 1 to one slide and move it after Leaks 2 and 3. Fix the Circular 230 line and the 'unsigned letter after a week' sentence. (Leak 1 is my smallest leak, yet it sits right after the intro, and that is where I almost stopped. The two shaky lines are the only places the deck sounds unsure of my rules.)

**Wrong for my industry**

- "SQMS No. 1 ... firm policy and Circular 230 for tax work" -> Circular 230 doesn't set an acceptance step. For tax work, acceptance is firm policy plus conflicts under 10.29 and the SSTS. Citing it as the acceptance rule reads like it was looked up.
- "Nobody acts on an unsigned letter after a week" -> I can't tell what this means. In practice we start rollover 1040 work before the letter comes back every season. The real rule is no hours on new clients or attest work before the letter is signed.
- "Fees are the top reason clients switch CPA firms" -> the source is a survey of audit clients. My 1040 and small-business clients leave when their preparer leaves or nobody calls back, so the opening line overgeneralizes.
- Cost slide: Leak 1 counts one year of fee, while Leaks 2 and 4 count 8 years x margin for a lost client -> the leaks can't be compared, and Leak 1 looks smaller than it is.
- Leak 1 as the first leak -> a 55-person NJ firm is short on capacity. My problem is saying no well, not missed inquiries. The deck admits this in step 3, but it still leads with it.
- Advisory is barely there -> my CAS and outsourced-CFO engagements are where fixed-fee scope creep is worst, and the deck only talks about tax and audit.

**Missing**

- What Auctus actually builds and in which system: one concrete example, like an 80 percent budget alert in Karbon that creates a call task for the partner, or a status email sent off a CCH Axcess Workstream stage change.
- Auctus's own answers to the security questions it tells me to ask: what client data it touches during a build, where that data is stored, whether any AI or LLM sees it, the 7216 position, and insurance.
- Who is behind it beyond a name and Hoboken. Any accounting or practice-management background? Is there a team?
- A rough fee or engagement shape, so I can tell whether this is a $5k or a $50k decision.
- The staff-capacity angle. My binding constraint is people, and chasing hours are reviewer hours I don't have.
- The full 14-question scorecard, or a link to the playbook. The 30-day plan tells me to score 14 questions, but the deck shows 8.
- A timing hook for November and December: engagement letters and fee increases are being set right now.

**Keep:** Leak 3: 'A hallway yes never changes the engagement letter', the write-down review coded by reason (scope, error, estimate, client delay) and the profit table. That is my realization problem, and I could start coding write-downs Monday.
**Cut:** The Leak 1 quote slide and the split slide. Fold Leak 1 into a single slide.

### Seat B: COO and director of operations at a 55-person NJ CPA firm; runs the client portal, the tax-season workflow and billing.

Overall 6 · book the call: **maybe** · stopped reading at: finished; skimmed past the 'Same invented firm, the other leaks' slide and picked back up at the Leak 4 section

> It knows my world: unsigned 8879s, the NJ-630 80 percent rule, WIP and billing review, write-down reason codes. It's honest about composites and vendor claims, so I'll put the Leak 2 and Leak 3 steps into our season prep this week. But it's late November and the deck itself says nothing goes live from Jan 15 to Apr 15. There's no client, no peer who has used you, and not one line on how you handle our data, so I'd park the call until May, not book it this week.

**Top fixes**

1. *Closing statement slide (The 20 minutes)*: Add three lines on data handling: what you would see (stage names, counts, totals, no client files), where it is stored and for how long, that nothing trains a model, whether you need a login at all, and that your written security plan is available before the call. (Data security decides whether I take any AI vendor call. The 'Before you automate anything' slide lists my obligations but says nothing about yours.)
2. *Closing statement slide / Your first 30 days*: Give a November reader a reason to call now: 'Book before December 15 and leave with your Leak 2 chase cadence, extension payment note and 8879 tracker mapped to your Karbon, SafeSend or TaxDome stages, ready to load before January 15, with no access to client data.' (The deck says builds happen May to December and nothing ships in season. Read in late November, the logical move is to call in May.)
3. *'Same invented firm, the other leaks' statement slide*: Turn it into a table with one row per leak, one margin and one client-lifetime assumption for the whole firm, plus a total. Move it after Leak 4, since right now it shows Leak 4's cost before Leak 4 is introduced. (Mismatched margins and horizons are the first thing a billing person checks. It's also the densest slide in the deck and the one I skimmed.)
4. *Leak 3 (fix steps and the cost table)*: Extend Leak 3 to collection: reason-code write-offs as well as write-downs, track AR over 90 days by partner, and add a row to the cost table for fees billed but never collected. (Realization is billed and collected. Leaving out collection skips the half of realization the COO is measured on.)
5. *Opening @statement slide*: Either cite the first line as audit clients (Inflo 2025) or open with the 65.2 percent 'getting documents from clients' figure, and keep fees as the second line. (The first sentence I read rests on a survey of audit-client switching applied to the whole firm. That makes me question the rest before I reach the parts that are right.)

**Wrong for my industry**

- Opening slide, 'Fees are the top reason clients switch CPA firms' -> the source behind it is a survey of audit clients switching auditors. Our tax and advisory clients mostly leave over a retiring partner, a staff change on their account or a merger, so the first sentence overstates.
- Leak 1 split, 'Circular 230 for tax work' as the acceptance step -> Circular 230 covers practice before the IRS, conflicts and due diligence. It isn't a client-acceptance framework the way SQMS No. 1 is, and here it reads like padding.
- Leak 1 split, 'Nobody acts on an unsigned letter after a week' -> unclear whether this is a rule, an observation or a fix. Nobody on my team would know what to do with it.
- 'Same invented firm, the other leaks' slide -> Leak 1 uses a 35 percent margin on one year's fee. Leak 2 and Leak 4 use 30 percent over an 8-year lifetime, for the same firm. Anyone who runs billing catches that in a second and discounts the whole page.
- Leak 4 fix step 1, 'by portal and email, not text' -> no reason given. Plenty of firms already text status updates through TaxDome or Liscio with client consent.
- Closing slide, 'off season, May to December' -> the September 15 and October 15 extension deadlines, plus benefit-plan audits, make August to October our second season. May to December isn't all off season for a firm my size.
- Leak 2 is built almost entirely around individual returns (8879, NJ-630, IT-370). Our document crunch starts with the March 15 1065 and 1120-S deadlines and the K-1s that feed the individual returns, and that chain gets one bullet.

**Missing**

- What Auctus would actually touch: which systems, whether you need a login, where any data sits, that nothing trains a model, and your own WISP. Security is my first question and the deck puts the burden back on me.
- What a build is: scope, weeks and a price range or at least the shape of one.
- Collections. Realization is billed AND collected. Write-offs at collection and AR over 90 days are the half of realization I own, and Leak 3 stops at the billing write-down.
- Staff capacity. The chase and status leaks exist because the same few people prepare, review and answer the phone, and turnover makes it worse. Not mentioned.
- The portals and document tools a 55-person firm actually runs: ShareFile, SmartVault, Liscio, Practice CS, CS Professional Suite.
- What to do in the weeks before January 15. The 30-day plan has one line ('If busy season is six weeks out, start with Leak 2'), and for a November reader that's the whole question.
- Any proof: a pilot, a reference, or a peer or state-society connection to stand in for the client list you say you don't have.

**Keep:** The Leak 2 fix steps: chase by client on a set rhythm with a person on the third reminder, an extension note on what is still due, unsigned 8879s reviewed weekly and then daily with a name against each, plus the NJ-630 80 percent rule. It's specific to a New Jersey firm and I can use it this season.
**Cut:** The 'Same invented firm, the other leaks' number slide in its current form. Rebuild it as a table or cut it, and keep the Leak 3 worked example, which is clean.

### Seat C: Senior tax partner at a 40-person CPA firm who hates tech pitches, reading this the week of Thanksgiving with busy season six weeks out.

Overall 6 · book the call: **no** · stopped reading at: Same invented firm, the other leaks (the second cost statement slide)

> Whoever wrote this knows what an 8879, an NJ-630 and a WIP write-down are, which is more than most tech people who email me, and I'll hand the extension note and the weekly unsigned-8879 list to my managers. But it's a founder with no clients asking for my firm's realization number with season six weeks out, and the deck already told me how to fix it myself, so I don't need the call.

**Top fixes**

1. *Closing slide (The 20 minutes)*: Replace 'we have no client list or results to show, so the call is the offer' with something a partner can check: a named peer or society contact who has seen the work, or a fixed-scope, fixed-price setup of the extension note and 8879 escalation inside the firm's existing system before January 15, paid only if it works. (I shortlist through peers. A free call from a founder with no clients is the thing I delete in November.)
2. *Precall line (frontmatter)*: Drop realization percent and write-down dollars. Ask for one number a tax partner knows from memory, like how many returns went on extension last season and how many 8879s were still unsigned a week before October 15. (Firm financials go to a vendor only with the managing partner's sign-off, and I'm not asking him for that to take a sales call.)
3. *Before you automate anything*: Add one slide or four lines on Auctus itself: what data it touches, where it is stored, no model training on client data, its WISP, and that it signs a Safeguards-compliant contract and handles 7216 before any return data moves. (Data security is the first thing I ask any tool. You told me to vet you and then gave me nothing to vet.)
4. *Closing slide and Your first 30 days*: Change 'off season, May to December' to 'May to July and November to mid-December; nothing goes live January 15 to April 15 or September 1 to October 15.' (Knowing about extension season is the cheapest proof that you understand a tax practice. Missing it tells me you don't.)
5. *The two 'invented firm' statement slides after Leak 3*: Collapse into one table, one row per leak, one total, and use the same client-value method for every leak. Move it after Leak 4, not before I've read Leak 4. (Two walls of numbers in prose, mixed one-year and lifetime math, and a Leak 4 cost before Leak 4 exists. That is where I stopped reading.)

**Wrong for my industry**

- "off season, May to December" -> a tax practice has a second season. September 15 and October 15 extension deadlines make August to mid-October as bad as March, and December is year-end planning and organizer push. Off season is May to July and early November.
- "Fees are the top reason clients switch CPA firms" -> the 35 percent communication stat is from an audit-client survey. My tax clients leave over fees, sure, but also when the business sells, the parent dies or the kid takes over. Don't generalize audit switching data to the whole firm.
- Leak 2 and Leak 4 costs at $65 an hour -> the status call is taken by 'the one person who knows where a return is', which is a senior or reviewer. In March that hour is billable at $150 to $250, and the real cost is the return that didn't get reviewed. You understated it.
- Leak 1 cost uses a one-year fee, Leak 2 and Leak 4 use an 8-year lifetime -> pick one method. Mixed math on an 'invented' example reads as sloppy to anyone who signs off on numbers for a living.
- "Your Section 7216 consent is settled against what the tool receives" -> disclosure to a provider helping prepare the return generally doesn't need client consent under the regs; consent is the issue for other uses and anything offshore. Close enough to be prudent, loose enough that my partner who reads the regs will notice.
- "Nobody acts on an unsigned letter after a week" -> I can't tell if that means nobody chases it or nobody should start work. In my firm the actual problem is staff rolling the prior-year file before the letter is back.
- Precall asks for firm realization percent -> that is a managing partner number. A tax partner doesn't send it to a vendor, and almost no firm keeps a count of 'fixed-fee jobs that ran over the letter'.

**Missing**

- Any firm like mine that has done this with them: no reference, no peer, no society or IT-provider tie.
- Auctus's own data statement: what it touches, where it sits, that nothing trains on it, its own WISP, and that it signs a Safeguards-compliant contract. The deck tells me to run tools through my WISP but never says how they pass it.
- What a build actually is: weeks, price range, how many hours of my staff it eats in November and December.
- Why I can't just have my Karbon or CCH rep, or my IT provider, turn these automations on for free.
- IRS and state notice handling, which is where a lot of my 'nobody called first' bills come from.
- Staff capacity. The chase slips in March because there is nobody free to make the third call, not because nobody wrote the rule down.

**Keep:** Leak 2: the weekly unsigned-8879 list with a name on each, the extension note that says what is still due, the NJ-630 80 percent rule and the reminder that interest runs during an extension. That is my world and I can use it Monday.
**Cut:** The composite quote slides. Invented quotes from invented clients add nothing a partner believes, and the disclaimer under them makes the point for me.


## at-scale

### Seat A: CEO of a 30-location residential HVAC and plumbing platform, about $120M revenue, PE-backed, NJ/NY/PA; ServiceTitan, a central contact center, and acquired brands still on their own setups.

Overall 6 · book the call: **maybe** · stopped reading at: Fill this in once per location (the worksheet's wall of letters). I skimmed from there to the dollar example and the who-we-are slide.

> The shape fits a roll-up: measure by location, start with the acquired brands, pilot against control locations with the go/no-go number set first. The admission that the numbers are invented and there are no case studies reads straight. But half the steps are clinic boilerplate, it skips the leaks I actually lose money on (booking rate on answered calls, unsold replacement estimates, membership renewals, peak capacity), and an unknown firm with zero home-services proof gets forwarded to my COO, not booked into my calendar.

**Top fixes**

1. *Kenneth Lionel runs the call, and will say if you do not need us*: Add one piece of home-services proof: a single-location pilot result against control, or a reference operator I can call. On the same slide, state the terms plainly: term length, no per-location fee, no hardware, works inside ServiceTitan. (I do not give my time or my call data to a firm nobody I know has used. 'No case studies' is honest, but on its own it is a reason to delegate.)
2. *Every @steps slide (Leaks 1-4) and the 90-day plan*: Cut the clinic lines from the home-services reader's version, or split it into a home-services deck and a clinic deck. (Every 'in a clinic' line reads as a template, and I stop believing it was written for a platform like mine.)
3. *Pull these numbers before you fix anything*: Lead with booking rate on eligible calls, by location and by CSR, against a published ServiceTitan benchmark (typical versus top performers), with abandonment next to it. Keep missed-call rate as the second line. (That is the number my contact center director and my operating partner already argue about. Missed-call rate on its own is what a five-truck shop tracks.)
4. *Leak 3 and Leak 4 steps*: Name unsold-estimate follow-up (open replacement quotes chased at set intervals) and membership renewal rate as metrics, each with its own line on the worksheet. (Those are where the dollars sit in residential HVAC. Leaving them out makes me doubt the author knows the trade.)
5. *Fill this in once per location / Invented example across 40 locations*: Add a capacity cap: recovered leads count only up to open tech hours, and peak weeks are priced separately from shoulder season. (My CFO's first objection to the $2M line will be 'we couldn't have run those calls in July anyway.' Answer it on the slide, before he asks.)

**Wrong for my industry**

- @note 'The FTC Cooling-Off Rule can apply' -> In NJ, NY and PA the rules that actually bind me are the state home-improvement laws: a written contract, a 3-day right to cancel, and contractor registration in NJ and PA. The federal rule is the footnote, and the slide gives it top billing.
- Leak 3 'Hold the work until the new price is approved' -> In a flat-rate ServiceTitan shop the tech already presents options and gets a tablet signature before any work starts. My price complaints come from the jump from a $79 tune-up to a $9,000 replacement. That is a sales-process and trust problem, not unapproved invoices.
- Worksheet 'Leak 1 costs M x R x C x J' -> This ignores capacity. In the first heat wave I am booked out, so a recovered call either slides to next week or goes nowhere. The value of a missed call at peak is capped by open tech hours.
- 'Missed-call rate by location' -> At 30 locations most of my calls route to a central contact center. The leak there is booking rate on eligible calls, by CSR, and abandonment by queue. Location-level missed calls only matter for acquired brands still on their own lines.
- Clinic lines ('Clinics verify insurance first', BAA, plan of care, 'Monday referral rush') -> Not my world. Each one tells me this is one deck written for everybody.

**Missing**

- Unsold estimate follow-up: open replacement quotes chased on a cadence. In residential HVAC that is the biggest known revenue leak, and it is not here.
- An industry benchmark for booking rate on eligible calls (typical shop against top performers), so I know whether my 40-something percent is bad.
- Membership and maintenance-agreement renewal rate as its own number, not a line buried in Leak 4.
- Terms: contract length, whether anything is billed per location, whether it runs inside ServiceTitan or adds another tool on top.
- Any proof from home services: one operator, one pilot, one before-and-after number.
- How much of my team's time the 90-day pilot takes, and who on my side owns it.
- How the result rolls into the annual operating plan number my sponsor asks for.

**Keep:** The 90-day plan: baseline per location, starting with the acquired brands, then a pilot against similar locations that wait, with the go/no-go number set first. Also the 'automation multiplies a process that exists in 40 versions' slide. That is how my operating partner thinks, and it names exactly what roll-ups get wrong.
**Cut:** The three composite-quote slides. Labeled 'not real reviews', they cost a slide each and prove nothing. Use real public review lines from Tri-State HVAC shops, or drop them.

### Seat B: COO of a 14-clinic outpatient physical therapy group, about $60M revenue, owns the front desks and scheduling.

Overall 5 · book the call: **maybe** · stopped reading at: Leak 3 (the FTC Cooling-Off slide); skimmed back in at the scorecard

> Half of this is written for an HVAC owner (dispatch, heat waves, a $9,000 system, the FTC door-to-door rule), and the clinic parts are one-line add-ons that value a lost patient at one visit instead of a whole episode of care. The measure-first pilot against control clinics and the counts-only precall with a BAA on offer are the most honest pitch I have seen this month, but with no clinic proof, no terms and no named PT systems, it goes in the folder, not on my calendar this week.

**Top fixes**

1. *Fill this in once per location, then add it up / Invented example*: Build a clinic version of the worksheet and example. Set J to net revenue per episode (visits per plan of care x net per visit) for missed new patients and plan-of-care dropouts, and add referral-to-scheduled conversion by referral source. Run a 14-clinic PT example in place of the 40-location $850 HVAC one. (Priced per visit, my leak looks 10x smaller than it is. I can't take an HVAC example to my CEO or board.)
2. *Whole deck (Leak 1 steps, Leak 2 steps, Your tools already do part of this, FTC note)*: Split the clinic edition from home services. Cut ServiceTitan, dispatch, on-my-way texts, heat wave and freeze, the $9,000 system and the FTC slide. Speak in arrival rate, plan-of-care completion, days to first visit and referral conversion, and fix the 'clinics verify insurance first' line in the missed-call step. (Half the slides are for someone else. That tells me you don't specialize in clinics, and every AI front-desk vendor pitching me this month does.)
3. *Kenneth Lionel runs the call, and will say if you do not need us*: State the terms on the slide: no multi-year contract, not billed per location, no hardware, what a pilot costs, BAA signed by default. Name the systems you configure (WebPT, Raintree, Prompt, Weave). (I have been burned by 36-month per-location phone contracts. In healthcare the BAA and the data question come before anything else.)
4. *Opening statement and the three quote slides*: Replace the composite quotes with one or two sourced clinic numbers, such as the share of medical groups missing 11%+ of calls at peak and patient-access survey findings, and source the opening claim about reviews. (An unsourced claim backed by invented quotes is honest about being invented, but it gives me nothing to believe. One real number would.)
5. *Leak 3 and Leak 4 steps*: For clinics, make Leak 3 benefits verification, a patient-share estimate, the Good Faith Estimate for self-pay patients, visit-limit and prior-auth tracking, and collection at time of service. Make Leak 4 a plain summary at eval, progress note and discharge under HIPAA, plus outreach after two missed visits and a re-engagement list for unfinished plans of care. (That is where my patients get the surprise bill and where the drop-offs happen. 'Report invoices above the quote' doesn't exist in my billing.)

**Wrong for my industry**

- 'Average revenue per job, or per visit in a clinic (J)' -> a missed new-patient call or a plan-of-care dropout loses the remaining episode (8 to 12 visits), not one visit. Per-visit J undercounts Leak 1 and Leak 4 by roughly 10x for outpatient PT.
- 'In a clinic, price a no-show at one visit' -> the real cost is the visit plus the dropout risk that follows it. Price it at the remaining authorized visits, and track arrival rate and plan-of-care completion, which are the KPIs I actually report.
- 'Text the caller automatically... Clinics verify insurance first' -> nobody verifies insurance before texting a missed caller back. Verification happens before visit one. This line reads like nobody who has run a front desk wrote it.
- 'Send after-hours emergencies to on-call dispatch' -> outpatient PT has no emergencies and no dispatch.
- 'Draft it from the tech's notes and photos... after every job' -> in a clinic that is the therapist's clinical note, which is PHI. A patient summary belongs at eval, re-eval or progress note and discharge, not after each of 12 visits, and it needs HIPAA handling.
- 'Your worst week: the first heat wave, the first freeze, a flu surge' -> my peaks are the January deductible reset and new plan year, the Monday referral fax pile, and fall sports injuries. December is when patients who have met their deductible rush to use it.
- Leak 3 'Report every invoice above the approved quote' and the FTC Cooling-Off slide -> PT price shock is patient responsibility after the EOB: deductible, coinsurance, visit-limit denials and lapsed prior auths. The rule I'd expect named is the No Surprises Act Good Faith Estimate for self-pay patients, not FTC door-to-door sales.
- The worked example ($850 average job, 40 locations, 8x multiple) -> I can't translate an HVAC ticket into my clinics or take it to my CEO.

**Missing**

- A clinic worked example: 14 clinics, about $110 net per visit, about 10 visits per episode, arrival rate and plan-of-care completion
- One real clinic benchmark on the slides (for example, the share of medical groups that miss 11%+ of calls at peak) instead of composite quotes
- Referral leakage from physician offices, meaning faxed or e-referrals that never get scheduled, broken out by referral source. For a PT group that is the biggest Leak 1, and the deck gives it half a line
- The systems you work inside: WebPT, Raintree, Net Health, Prompt, Weave, RingCentral. Do you configure what I own, or add another tool?
- Terms: contract length, whether anything is billed per location, any hardware, and what a pilot costs
- HIPAA posture: BAA signed by default, who touches PHI, where data lives
- Prior auth, visit-limit and authorization tracking under the price leak
- Front desk staffing: turnover, calls per FTE, and centralized call center versus per-clinic desks
- Any proof at all, even one anonymized clinic pilot with a before and after

**Keep:** The 90-day plan: baseline every location, name one owner per leak, pilot the worst clinics against similar ones that wait, and set the go/no-go number before the pilot starts. That is how I'd want to run it, and it answers pilot purgatory.
**Cut:** The FTC Cooling-Off Rule slide, and the home-services example table in the clinic edition.

### Seat C: Operating partner at a middle-market PE firm with home-services and clinic platforms; gets three vendor decks a week and reads them looking for a reason to delete.

Overall 6 · book the call: **maybe** · stopped reading at: Skimmed from the Leak 2 quotes to the scorecard, then read the worksheet, the 40-location example and the 90-day plan closely.

> The worksheet speaks my language: missed calls by location, contribution margin, the sponsor's multiple, and a 90-day pilot against control locations with the go/no-go number set in advance, which is more discipline than most of the three decks I get a week. But it comes from an unknown firm with no case studies, no terms and no sourced benchmark, and it asks for portfolio data before a first call, so I'd forward the scorecard to a platform COO and not book the call myself this week.

**Top fixes**

1. *Kenneth Lionel runs the call, and will say if you do not need us*: Add one line of terms: a price range for the pilot, term length, no per-location multi-year contract, no hardware, cancel any time after the pilot. (The vendors that burned us did it with 36-month per-location contracts and termination fees. With no terms on the page, I delete the deck by default.)
2. *Kenneth Lionel runs the call, and will say if you do not need us*: Replace 'No case studies' with the strongest proof you actually have: one pilot result with its control group, one operator who will take a reference call, or the systems you configure named as partners. (I buy from firms I know or that someone I trust vouches for. An unknown firm that offers nothing I can check doesn't get a meeting, however honest it is.)
3. *Pull these numbers before you fix anything*: Put one sourced benchmark next to each metric: for example, the typical ServiceTitan shop books about 42% of calls and the top quartile about 62%, and more than one in three medical groups miss 11% or more of calls at peak. (A number I can check against my locations today is the only reason I'd keep reading past slide 5. Right now every number in the deck is invented.)
4. *Invented example, not a client: the worksheet's letters across 40 locations*: Add a base-case column with R at 40-50%, beside the 100% upper bound, and show run-rate EBITDA before applying any multiple. Retitle the slide to say what it proves, e.g. 'Ten weak locations can cost about $700k a year in profit'. (The upper bound gets dismissed by the first associate who reads it. A defensible base case survives my deal team and a QoE.)
5. *Closing slide precall line*: Name the three numbers (locations, inbound calls last month, missed calls last month) and make the data ask go to the platform COO, not to me. (I won't send portfolio company data to a vendor I've never met, but I'll pass three named numbers to a COO, and that's how this gets into the portfolio.)

**Wrong for my industry**

- "Text the caller automatically, inside a minute, with a callback time. Clinics verify insurance first." -> You can't verify insurance on an unidentified missed caller before an automatic text goes out. In a clinic, eligibility is checked at booking, not before the callback. As written, this step reads like the author hasn't run a front desk.
- "Leak 4 is L x J" -> A lost membership renewal or a plan-of-care dropout is worth the membership's value or the remaining visits, not one average job. Using J misprices the leak I care most about in a roll-up, because recurring revenue is what gets the multiple.
- "At 35% margin (K), then 8x (X) ... $5,712,000 value" -> Capitalizing a run-rate lift at the full exit multiple is exactly what a buyer's QoE haircuts. You do say 'apply a multiple only after a pilot proves the lift,' but with R at 100% my deal team stops believing the number at this row.
- "Total of 16 ... Skip any that do not fit" -> If a location skips questions, the 0-4 / 5-10 / 11-16 bands stop meaning anything. Score it as a percentage of the questions answered.
- Leak 3 for clinics -> You cite the FTC Cooling-Off Rule for home services, but for clinics you skip the No Surprises Act good-faith-estimate rule for self-pay patients, which is the price-change rule that actually binds a clinic platform.

**Missing**

- Commercial terms: a price range, term length, whether you bill per location, whether hardware is involved, and how I exit. I've been burned by 36-month, per-location contracts.
- Any proof at all: one client, one pilot result, one reference, or the named tools you configure as partners.
- How this works when acquired brands run different stacks (ServiceTitan at some, Housecall Pro or FieldEdge at others, different phone systems).
- Who owns and maintains it after you leave, and what that costs every month.
- A sourced benchmark for missed-call rate and booking rate, so I can tell whether a location is bad before any call.
- What the 'three numbers' are if I don't send the full location list.
- Whether the 20 minutes is meant for me or for the platform CEO/COO. Operating partners don't run the phones.

**Keep:** The worksheet-to-value chain together with the 90-day plan: baseline every location, pilot the worst locations against similar ones that wait, set the go/no-go number before starting, and apply a multiple only after the pilot proves the lift. That's how I want every portco initiative run.
**Cut:** The three composite-quote slides (Leaks 2, 3 and 4). Invented reviews labeled as invented add nothing for an operating partner. Fold one line from each into the leak's section slide.


## construction

### Seat A: Owner of a $60M commercial and residential general contractor in NJ, on Procore.

Overall 6 · book the call: **maybe** · stopped reading at: Skimmed Leak 1; attention dropped at the 'Invented example, a $70M firm' slide; finished on a skim.

> Whoever wrote this knows a directive from a change order and knows what unpriced changed work does to my WIP, and my controller can pull the three numbers out of Procore in five minutes. But it opens on bids instead of the change orders that actually cost me, and nothing tells me you have done this for a GC or whether my supers will need another app, so it gets forwarded to my controller, not booked.

**Top fixes**

1. *Four leaks, in contractor words*: Reorder so changed work is Leak 1. Open with 'extra work done without a signed change order' and one sourced industry number on how long COs take to get signed or how much gets written off. Move the bid leak last and shrink it. (Change orders are the leak I lose sleep over. Opening on bids made me think this was an estimating pitch, and I nearly skimmed to the end.)
2. *Closing statement (Kenneth Lionel, founder of Auctus Systems & Ops)*: Add one proof slide before the close: a GC on Procore, before and after on pending CO aging and dollars recovered. If there is no GC client yet, say that plainly and say what you have done instead. (I hang up on vendors. A founder in Hoboken with no construction result is a stranger asking for my CO log.)
3. *Before you automate anything*: Say in one line what the build is: reports and follow-ups inside our Procore and Sage or Foundation, no new field app, our data stays in our systems, and a PM approves anything that goes to an owner. (The burn every GC remembers is software the field won't use and paid training. If I can't picture the fix, I won't spend 20 minutes on it.)
4. *Tell the owner the day you know (Leak 2 steps)*: Replace the two-way slip code with three: owner-caused (time and money), excusable (time only), ours or a sub's (backcharge the sub). Cut 'A late start rarely ends in a cancellation.' (One wrong line about delay claims and my PMs stop trusting the A201 and Prompt Payment slides that are actually right.)
5. *Invented example, a $70M firm*: Turn it into a table, one row per leak, with the inputs shown. Show where Leak 2's $169,920 and the $67,200 carry come from, and keep the carry saving apart from the unrecovered loss. (Precise numbers with no math behind them read as made up, and the slide already says they are made up. It is the densest slide in the deck and I stopped following it.)

**Wrong for my industry**

- "Code every slip as owner-caused or your own. Only the first can be recovered." -> There are at least three buckets: owner-caused (time and money), excusable like weather, utilities or permits (time, no money), and sub-caused, which I backcharge to the sub. Concurrent delay is its own fight. My PMs would catch this in a second.
- "A late start rarely ends in a cancellation." -> Nobody on a GC job thinks in cancellations. Reads like it was carried over from a service-business template.
- "Name one owner per leak" / "Put an owner and a date on the punch list" / "a named owner for each release" -> On a job, 'owner' is the client. Using it for the responsible person in the same deck as 'Owners left in the dark' is confusing; the punch list line reads as if the client owns it. Say 'a named PM' or 'who owns it'.
- "Residential flips it: New Jersey home improvement changes go in writing first" -> As I understand it, the home improvement rules cover work on existing homes. On ground-up residential or multifamily the contract governs, so this is too broad for a GC doing new residential.
- Leak 1 "A sub never answers your ITB, an owner invitation sits in an inbox" -> Two different problems run by different people: sub coverage on my bids, and my go/no-go on owner invitations. Mixing them blurs the leak.
- "The chief estimator makes bid or no-bid within two working days" -> At my size go/no-go on an owner invitation is preconstruction plus me, not the estimator alone. Minor.

**Missing**

- Any proof: a GC client, a before and after, a reference I can call.
- What you actually build and where it lives: custom Procore reports and alerts, a sync with Sage 300 CRE or Foundation, or a new app my supers have to learn.
- A line on data and accuracy: where my job data goes, and that a PM approves anything an owner sees.
- What it costs or what happens after the 20 minutes.
- An industry number on change order lag or write-offs. The deck has contract deadlines but no benchmark for how much this costs a GC.
- The sub side of change orders: passing a sub CO through when the owner rejects or cuts the prime CO, and backcharges.
- NJ lien law deadlines next to the retainage and pay app slides.
- More than one line on the residential side of my business.

**Keep:** The Procore change event split: nothing flags a change event with no PCO after seven days or a sub CO with no matching prime CO, and unpriced work shows up on the WIP as fade and underbilling. That is the report I would actually have my controller build this week.
**Cut:** Shrink Leak 1 to two slides (merge the capacity statement into the split) and move it to the end.

### Seat B: Director of operations and project executive at a $60M NJ general contractor who runs the PMs, RFIs and change orders.

Overall 6 · book the call: **maybe** · stopped reading at: Finished. I skimmed the Leak 1 slides and glazed over on the invented-example math slide.

> This is one of the few vendor decks I've read that knows a PCO from a commitment CO, and I can run the day-20 Prompt Payment calendar and the change-event-with-no-PCO filter in Procore on Monday without anyone's help. But I already know my pending CO number, and the deck never says what you'd actually build, whether my supers need another app, or which GC you've done it for. So I'd keep it and maybe send the three numbers, but I wouldn't book this week.

**Top fixes**

1. *Four leaks, in contractor words (and the leak order)*: Open with Leak 3, changed work, headlined in our words ('extra work with no signed change order'). Then slips, then pay apps, RFIs and retainage. Cut the bid leak to one slide at the end. (Changed work is where I lose money and what I run. Four slides on estimating's problem come first, and that is where an ops reader starts skimming.)
2. *Closing statement (Kenneth Lionel, founder...)*: Replace 'we build the follow-up and status systems in this deck' with one concrete line, for example: flags inside your existing Procore and Sage/Foundation for change events with no PCO after 7 days, sub COs with no prime CO, and pay apps at day 20. No new platform, no field app, a PM approves anything a client sees, and your data stays in your system. Then add one proof point from a GC. (I've been burned by software the field wouldn't use and by paid training. 'Follow-up and status systems' could be anything, so I can't tell whether the call is worth 20 minutes.)
3. *Invented example ($70M firm) statement slide*: Make it a table with one row per leak, showing each input and the math, including where $67,200 carry and $169,920 come from. Or cut the slide down to the Leak 3 line alone. (Right now it's a cramped wall of numbers, and two of them have no derivation. Numbers I can't check, I don't trust, even when they're labeled invented.)
4. *Leak 2: Tell the owner the day you know*: Change step 5 to four codes: owner-caused (time and money), excusable (time only), sub-caused (backcharge the sub), ours (recover in the look-ahead). Rewrite the scorecard question to say 'owner-caused slip'. ('Only the first can be recovered' is wrong as written. It's the one line that makes a project exec doubt the rest.)
5. *Leak 1 split: Your tools track bids*: Drop the claim that nothing shows a trade with no sub quote. Say BuildingConnected shows bidder status, but nobody is assigned to chase the silent trades before bid day, so the number gets plugged. (Anyone who runs bids in BuildingConnected knows it shows coverage. Getting the tool wrong is how a vendor loses the room.)

**Wrong for my industry**

- Leak 2 steps: 'Code every slip as owner-caused or your own. Only the first can be recovered.' -> It isn't two buckets. A sub-caused delay gets backcharged to the sub, and weather or force majeure gets you time but no money. A project exec catches this on the first read.
- Leak 1 split: 'Nothing says ... that a trade has no sub quote, unless someone builds that report.' -> BuildingConnected and Procore Bid Management already show each bidder's status per package (undecided, bidding, declined, submitted). The real gap is that nobody acts on it before bid day.
- Scorecard: 'Does the owner hear about a slip the same day you know?' -> Same-day notice is right for owner-caused delay, because it protects the claim. When the slip is ours, we work to recover it in the look-ahead before we tell the client a contract date moved. Read literally, the question is naive.
- Leak 3 note: 'Residential flips it: New Jersey home improvement changes go in writing first' -> This is noise for a commercial GC. It belongs in a residential edition.
- Leak 4 title: 'The owner nobody updated' -> The slides under it are about RFIs, retainage, pay apps and closeout, which is cash and closeout, not owner updates. 'Owner' also means three things in this deck: the client, the person accountable, and you, the reader.
- First 30 days: 'Week 2, fix the biggest leak with your two worst PMs' -> Change-order discipline across PMs doesn't take hold in one week. Call week 2 a start, not a fix.

**Missing**

- Who you are in construction terms: a GC you've done this for, one result, or anyone on the team who has run a job.
- What you would build and where it lives: inside Procore, Sage 300 CRE or Foundation, or a new tool, and who keeps it running after you leave.
- Where my change order log goes, and a line saying nothing reaches a client without my PM signing off on it.
- A benchmark to check my numbers against, such as industry days from field work to signed CO, or what a normal pending CO aging looks like.
- The sub side of changed work and delay: backcharges, and sub COs that come in after I've already closed the prime CO.
- What happens after the 20 minutes: a project, a retainer, a rough size of engagement.

**Keep:** The Leak 3 Procore split: 'Nothing flags a change event with no PCO after seven days, or a sub CO with no matching prime CO. Unpriced work shows up on the WIP as fade and underbilling.' That line shows you know how my month-end actually breaks. The NJ day-20 pay app slide is a close second.
**Cut:** Leak 1, from four slides down to one, and the residential home-improvement sentence in the Leak 3 note.

### Seat C: Controller of a $70M commercial and residential contractor who judges everything by margin and cash.

Overall 6 · book the call: **maybe** · stopped reading at: Skimmed Leak 1's steps (Decide on purpose, and log why), picked back up at Leak 2, then finished.

> This is the first vendor deck that talks my language: WIP fade and underbilling, A201 directives, the NJ 20-day clock, Procore next to Sage and Vista, and I could put the pay-app clock and a weekly aged pending-CO report to work Monday. But it never shows me what you would actually build, whether it touches my ERP or puts another app in front of PMs who already ignore Procore, and two of the example numbers can't be rebuilt from the slide, so I would send three numbers if a peer vouched for you, not off this deck alone.

**Top fixes**

1. *Closing statement (Kenneth Lionel, founder...)*: Replace 'We build the follow-up and status systems in this deck' with a picture of the deliverable: a mock weekly exception report (change events with no PCO past 7 days, sub COs with no matching prime CO, pending COs aged by job, pay apps past day 20) and one line that it runs on read-only Procore and ERP data, adds no field app, and a PM approves anything the owner sees. (I am the gatekeeper for job cost data and the last software buy died because the field would not use it. Show me the output and the data boundary or I won't send even three numbers.)
2. *Invented example statement slide*: Show the derivation for Leak 2 ($169,920) and the $67,200 carry the same way Leak 3 and Leak 4 are shown, put it in a table instead of a run-on sentence, and change 'Realized' to 'Recoverable'. (Two unexplained numbers to the dollar make the whole example look generated, and the example is the slide I would actually show my CFO.)
3. *Leak 2: Tell the owner the day you know*: Replace the owner-caused vs your-own binary with four codes: owner-caused (time and money), excusable (time only), sub-caused (backcharge to the sub), ours. (Sub delay is recoverable from the sub. Getting this wrong in front of a controller kills trust in every other step.)
4. *Procore tracks change events. Your WIP shows what it misses.*: Finish the chain: unpriced work shows as fade and underbilling, the surety and the bank read the WIP, and that costs bonding capacity and covenant room. Add a benchmark for pending CO age next to it. (Margin, cash and bonding in one line is what gets a controller to act. 'Fade and underbilling' is the best line in the deck; take it one step further.)
5. *Four leaks, in contractor words (order of the leaks)*: Lead with changed work, retitle Leak 4 as cash ('The pay app nobody chased'), and move the bid leak to last and cut it to one slide. (Changed work and the 20-day clock are where the money is. Bid coverage is estimating's problem and it is the weakest run of slides for anyone in finance.)

**Wrong for my industry**

- Leak 2 steps: 'Code every slip as owner-caused or your own. Only the first can be recovered.' -> Wrong binary. Sub-caused delay gets backcharged under the subcontract, excusable delay (weather, force majeure) gets time but not money, and concurrent delay muddies both. That is four codes, not two, and telling me sub delay is unrecoverable costs me money.
- Invented example: 'Realized: $621,120' -> In my world realized means it already hit the P&L. This is recoverable margin, not realized margin.
- Invented example: 'Leak 2 $169,920' and 'plus $67,200 carry saved' -> no derivation on the slide. Leak 3 and Leak 4 show the math, these two don't, and a number I can't rebuild is a number I throw out.
- Procore split: 'Nothing flags a change event with no PCO after seven days' -> overstated. A Procore custom report can filter change events by status and age. The gap is that nobody builds it or reads it, which is what the Leak 1 split already says correctly.
- Leak 3: the steps slide titled 'No work without a signed written directive' followed by the note ''no change order, no changed work' is the wrong rule' -> reads as a contradiction on a fast pass. On A201 work the CCD is the directive; say that on the first slide.
- Leak 4 titled 'The owner nobody updated' -> the content is cash: the pay-app approval clock, retainage release, lien waivers and COIs at cutoff. Framing it as owner communication undersells the strongest cash lever in the deck.
- A201 cited from a 'Univ. of Wisconsin copy' and 'a modified copy' -> cite the standard AIA form section. A modified copy is by definition not the standard I sign.

**Missing**

- What Auctus actually builds and where it sits: read-only or write access, which systems (Procore, Sage 300 CRE, Vista, Foundation), any new app for the field, who sees my job cost data.
- Any proof: one contractor client, one before-and-after number on pending CO age or days to collect.
- The surety and bank angle: unpriced changed work shows as underbilling and fade on the WIP, the surety and the bank read that WIP, and it costs bonding capacity and covenant room. That is the chain that moves a controller.
- A benchmark for pending CO age so my oldest-age number means something (good, typical, bad).
- 0/1/2 anchors on the scorecard; without them every PM scores himself a 2.
- Retainage beyond carry cost: retainage that is never collected or held to final completion is the real exposure, and $24,000 of interest understates it.
- A rough range for what the fix costs after the free call, so I know if this is a $5k or a $50k conversation before I spend 20 minutes.

**Keep:** The NJ 20-day deemed-approved slide with its step: date-stamp every pay app on receipt, put day 20 on the calendar, chase any withholding with no written statement. That is cash I can go get this week.
**Cut:** Leak 1, the bid leak: cut its four slides to one. It is estimating hygiene and reads like filler before the money leaks.


## distribution

### Seat A: Owner and GM of a $35M industrial supply distributor in NJ, running Epicor Prophet 21.

Overall 7 · book the call: **maybe** · stopped reading at: What the quote leak costs you (by the second cost calculator I was skimming)

> Whoever wrote this knows a distribution floor: ship-tos not linked to the contract, vendor increases never loaded so cost-plus bills off a stale cost, SPA claims never filed. I could hand the price fix list to my pricing manager Monday without paying anybody. But I've never heard of Auctus, there's no distributor you've done this for and nothing on how you touch my P21 data, and the call ask is about quote speed when my real fight is passing through vendor increases. So I'd forward the deck before I'd book.

**Top fixes**

1. *Opening @statement and the leak order*: Lead with the price leak. Open on the Baird-MDM pricing share of growth, retitle Leak 3 as 'Vendor increases you never passed through' using replacement cost and surcharges, and make it Leak 1. Quote chasing moves to second. (Passing through vendor and tariff increases is the fight I have every day. Opening on quote speed reads like a deck written for someone else.)
2. *The free 20-minute call, what you get*: Add one real result from a real distributor on P21 or Eclipse, anonymized if needed: what the export showed and the monthly dollars. Say who has actually built this before. (Invented examples and composite quotes are honest, but they aren't proof. I don't give 20 minutes to a name I don't know without one.)
3. *New slide before 'Software reads the acknowledgments. A person decides what to do.'*: State the data terms plainly: read-only on my P21 data, no new Epicor seats or add-on module, and my contract prices and rebates are never visible to anyone else or in anyone else's quote. (Sending a pricing export to an outside firm is the thing that stops me. Masked SKUs don't hide my margins.)
4. *Precall line on the closing slide*: Ask for numbers I actually have: override lines last month, contracts expiring in the next 60 days, and the date the last vendor increase was loaded. Or ask for the override report instead of the quote export. (I can pull those in ten minutes from P21. 'Share sent late' I would have to guess, and that kills the ask.)
5. *Your customers do not review you. They move the next order.*: Replace the three composites with real verbatims or drop the table, and cut the unsourced claim that order status is the call a rep takes most. (The second slide is where I decide whether to trust the rest. Made-up quotes there cost you the credibility the fix lists earn later.)

**Wrong for my industry**

- "'Where is my order' is the call a service rep takes most" -> no source given, and in industrial supply my inside reps take more price-and-availability calls than status calls.
- "900 unapproved overrides at $30" -> this counts every override as lost margin. Plenty of overrides are deliberate matches that win the order. The leak is below-floor lines with no reason or approver, not every override.
- Precall "three numbers: quotes a month, share sent late, win rate" -> nobody in my shop tracks share sent late. Your own split slide says the hour the RFQ arrived sits in a rep's inbox, not the ERP, so I can't bring that number.
- "In their words" table -> three of the four lines are composites. They're labeled, but a table of invented quotes isn't my customers' words, and it's the second slide I see.

**Missing**

- Tariffs, surcharges and replacement cost: the 2026 pass-through problem in the words I use for it.
- Any proof: one distributor you've done this for and the number you found.
- What 'we build the systems in this deck' means on P21: read-only off the database or an add-on? New Epicor seats? Epicor middleware or API licensing on my bill?
- How my customer prices, contracts and rebates are handled once they leave my building, beyond masking names and SKUs.
- Inventory: dead stock, min/max nobody reviews, branch transfers. For an industrial house that's the other big margin drain.
- Even a rough range on what a build costs. 'Quoted on the call' tells me nothing about whether this is a $5k or a $50k decision.

**Keep:** The price fix list: a weekly override report with a reason and approver on each line, contracts ending in 60 days, open quotes and orders priced below a new vendor cost, and SPA and rebate claims filed checked against qualifying sales. I'd hand that to my pricing manager as is.
**Cut:** The counsel slide on UCC 2-205 and TCPA. It's accurate, but it's a detour in a 10-minute deck. Put an expiry and an escalation clause on quotes in the quote fix steps instead.

### Seat B: VP of operations and inside sales manager at a $35M NJ industrial distributor who owns quotes, order status and backorders

Overall 7 · book the call: **maybe** · stopped reading at: The third cost table, 'What the date and status leaks cost you'. I skimmed from there to the call slide.

> This is the first outside deck that knows a vendor acknowledgment with a later date sits in a buyer's inbox while my rep has already promised Thursday, and I can run the 20-RFQ timestamp sample and the open-PO-no-ack list myself this week. It stays a maybe because nothing shows you have ever built this on a Prophet 21 or Eclipse shop like ours, or what access you would need to our pricing, and I am not walking a stranger's tool past my owner on a deck alone.

**Top fixes**

1. *The free 20-minute call, what you get*: Add one proof line before the steps: a described distributor (for example 'a $40M NJ electrical house on Prophet 21') where the ack checker or open-quote queue ran, and what it flagged in week one. (Every AI vendor in my inbox says they build it. 'We build the systems in this deck' with no example reads like every other pitch.)
2. *New slide before 'Software reads the acknowledgments. A person decides what to do.'*: State the access and data rules: read-only, works on your P21, Eclipse or NetSuite data, no new seats or module, customer prices and SPA costs never leave your control. (It is my owner's first question and IT's veto. Without it I cannot even forward the deck upstairs.)
3. *What the quote leak costs you, in gross margin dollars*: Ask for the hit rate on prompt quotes and on late quotes, and compute late quotes x (prompt rate minus late rate) x margin. Rework the $56,000 example the same way. (The current upper bound assumes every late quote is lost. It is labeled 'at most', but the inflated number makes me doubt the other two cost tables.)
4. *Cost tables after Leak 4*: Put each cost table right after its leak, or at least order them quote, date, price to match the leaks. Give the date and status table a worked example like the other two. (Price math comes first even though the quote was Leak 1, and the date table is the one I own but it is the only one without an example.)
5. *The free 20-minute call, what you get, step 5*: Say plainly what 'the fee' is for: is the call free and the build priced after, or is there a paid assessment between them? ('The fee is quoted on the call and credited to the build' makes me wonder if the free call turns into a paid diagnostic pitch.)

**Wrong for my industry**

- 'Monthly upper bound, multiply the four' and '700 sent a day late, 20 percent win rate... At most $56,000 a month' -> it treats every late quote as a lost quote. Late quotes still win at some rate, so the number my owner will accept is late quotes x (prompt hit rate minus late hit rate) x margin. As written he knocks the whole figure down in a minute.
- 'A buyer works a daily list of open POs with no acknowledgment' -> at a $35M house the buyers report to purchasing, not to me. The fix is right, but the deck never says who owns the promise date when purchasing and inside sales disagree, which is where it actually breaks.
- 'Two rules to check with counsel' (UCC 2-205) -> not wrong, but almost all our quotes are unsigned 'valid 30 days, subject to change' boilerplate, so firm-offer risk is rare in industrial and does not earn a slide.

**Missing**

- Any proof: one distributor where Auctus built the quote queue or the ack checker, and what changed.
- What access you need to our ERP: read-only or not, who installs it, whether it needs new P21 seats or an add-on module.
- Data handling: our customer prices, contract pricing and SPA costs never leave our control or show up anywhere else.
- Backorder allocation: when the PO lands, which backordered customer gets the stock first. That is half my backorder day and the deck skips it.
- Whether the ack reader handles PDF acknowledgments emailed to a buyer, not just EDI 855s. Most of my vendors still email PDFs.
- Who makes the second touch on an open quote, inside or outside sales. That fight is why the second touch never happens.
- A real customer-side line in place of the composites (the contractor who sent an RFQ to three supply houses and one never answered would land harder than an invented quote).

**Keep:** Leak 2: 'The vendor's acknowledgment lands with a later date and sits in an inbox,' the 'Fix the date leak in this order' steps, and the split 'Software reads the acknowledgments. A person decides what to do.' That is my actual day, and keeping the expedite, split-ship or re-source call with a person is the right line.
**Cut:** The 'Two rules to check with counsel' slide. Make it a footnote on the quote slide.

### Seat C: CFO and controller of a $50M wholesale distributor who judges everything by gross margin dollars and cash.

Overall 6 · book the call: **maybe** · stopped reading at: Finished, but I skimmed Leak 2 and Leak 4 (ops territory) and only fully re-engaged at the cost tables.

> This is the first AI-consulting deck I've seen that talks about override lines, unloaded contracts and unfiled SPA claims instead of 'transformation', and my pricing analyst can run the price-leak worksheet on Monday. But it shows no proof you've recovered a dollar for a distributor and gives no fee range. The call also asks for my quote export when your own math says price is the bigger leak, so I'd run the worksheet myself first and only call if the number embarrasses me.

**Top fixes**

1. *The free 20-minute call, what you get*: Add one real distributor result (gross margin or claim dollars recovered in 90 days, against what it cost them) and a fee range or pricing model. (I don't give 20 minutes to a firm with no track record whose price is 'quoted on the call'. Without proof it's a pitch, and I already have plenty of those.)
2. *Frontmatter precall / closing slide*: Let me send a masked 90-day override and credit-memo export, or three price numbers (unapproved overrides a month, lines billed off ended contracts, claims filed vs qualifying sales), instead of the quote export. (Your own math makes price the bigger leak ($374,400 vs $179,200 a year), and your quote slide admits the ERP export can't show when the RFQ arrived. As it stands, you'd spend the call on the smaller leak with data that can't measure it.)
3. *What the quote leak costs you*: Replace 'multiply the four' with late quotes x (prompt hit rate minus late hit rate) x margin per won order, and add a row for the late hit rate. (A late quote still wins sometimes. When one formula is visibly inflated, I discount the whole worksheet, including the good price math.)
4. *Four places the price slips / price-leak cost table*: Add credit memos and rebills as where price errors show up, SPA claim submission windows, and unbilled freight as dollars collectible, with a cash line next to the margin line. (That's where I see the leak on my books and in DSO. It turns the deck from a margin story into a cash story, which is what gets my owner's attention.)
5. *New slide before the closing steps*: Add one data-handling slide: read-only, runs on my P21, Eclipse or NetSuite with no new seats, and my customer prices and rebate terms never leave my control or reach anything serving another customer. (The first question my owner and my vendors will ask is who can see contract prices and rebates. If you don't answer it up front, I won't send even a masked file.)

**Wrong for my industry**

- "SPA cost-down claims and vendor growth rebates you earned and never filed" -> SPA claims are filed by us, but growth and volume rebates are mostly calculated and paid by the vendor from its own purchase data. The leak there is not reconciling our accrual against what the vendor paid, not a missing filing. SPA claims also have submission windows, so a monthly compare catches some only after they've expired.
- "'Where is my order' is the call a service rep takes most" -> on my inside-sales desk the top call is price and availability. Order status is common, but calling it the most frequent is an unsourced claim stated as fact.
- "Monthly upper bound, multiply the four" (quote leak) -> this counts every late quote as a guaranteed loss. Late quotes still win, just at a lower rate. The leak is late quotes x (prompt hit rate minus late hit rate) x margin per won order. As written, the $56,000 overstates it.
- Precall "a 90-day quote export... or share sent late" vs the slide "The hour the RFQ arrived sits in an inbox, not in the ERP" -> the export you ask for can't measure lateness. It shows quote aging and conversion, not response time.
- "Four places the price slips" -> no mention of credit memos and rebills, which is where a controller actually sees pricing errors land, along with the invoice disputes that stretch DSO.

**Missing**

- Credit memo and rebill volume as the measured symptom of the price leak, and its drag on DSO.
- A cash view, not only margin: SPA claims receivable and their deadlines, unbilled freight as collectible dollars, customer short-pays and deductions, and special orders that become returns or dead stock when a date slips.
- Proof: one real distributor engagement, with dollars recovered in 90 days set against the fee.
- A fee range or pricing model (fixed, retainer, share of recovery). 'Quoted on the call' reads as a sales call.
- Data handling: read-only access, where my contract prices and rebate terms go, and whether any model sees them.
- Confirmation that it runs on my existing Prophet 21, Eclipse or NetSuite with no new seats or add-on modules.
- Replacement-cost language: selling against replacement cost versus average cost when vendor costs move.
- What the 'systems' you build actually are: a report, an alert, an integration, or a person.

**Keep:** The price-leak cost slide plus its worked example: overrides with no approver, lines billed off ended contracts and unfiled claims, costed in gross margin dollars. The numbers tie out ($27,000 + $2,700 + $1,500 = $31,200 a month, $374,400 a year, 3.4% of $11M), and it labels the example as invented. That honesty is why I kept reading.
**Cut:** The 'Your customers do not review you' table. Three of the four quotes are admitted composites, so the first content slide tells me the voice of the customer is made up. Keep the Baird-MDM line and fold it into the opener. Collapse the four section-divider slides too.


## home-services

### Seat A: Owner of a $45M residential HVAC, plumbing and electrical company, 4 NJ branches on ServiceTitan, with a call center manager, branch GMs and a coach who already preaches booking rate and unsold estimates.

Overall 6 · book the call: **no** · stopped reading at: finished, because it's short, but skimmed from the $36,000 invented example on

> It's written for my world: it knows ServiceTitan, flue liners, panels a heat pump can't live on and the cooling-off rule, and nothing in it is wrong enough to toss. But every fix in here is something my call center manager and my coach already push, and the last slide tells me you have no result to show me, so a free call means I teach you my business; I'd forward the scorecard to my CSR manager and not book.

**Top fixes**

1. *Before you automate anything (Who we are)*: Give "Who we are" its own slide. Replace "I have no result to show you" with a concrete proof you run before the call, such as mystery-shop after-hours calls to each branch line and send the recordings and booking outcome. State in one line what you build, that it runs inside ServiceTitan with no second login, a price range, and the term in plain words. (At $45M I get pitched daily, and I've been burned by auto-renewing software terms. No proof plus no stated price or term is an automatic pass.)
2. *The call leaks four ways*: Use the size split from the same ServiceTitan data: 59% for 25+ tech shops against 24% under 5, labeled 2022. Tell a multi-branch shop to benchmark against 59% and against its own best branch. Fix the "four ways" title over five bullets. (38% flatters me and signals the deck is aimed at a smaller shop. The best-branch-against-worst-branch gap is the number I'd actually act on.)
3. *Opening statement (add one slide after it)*: Pay off "nobody sees all of them at once" with one slide: four branches side by side on booking rate, open estimates over 7 days, replacement close rate and member renewal. Name the ServiceTitan reports that feed each column. (That rollup is the problem I actually have with four GMs. It's the one thing in here my coach doesn't already hand me.)
4. *Leak 3 / Leak 4*: Make the cross-trade lead a headline: the tech-generated lead for the other trade that never gets entered or booked. Name the report to pull: leads by business unit, tech-sourced leads, booked or not. (It's the leak only a three-trade shop has, and nobody pitches it. It would tell me you understand a multi-trade operation and didn't just read the ServiceTitan blog.)
5. *$36,000 and $21,600 number slides*: Merge the two invented examples into one slide built from public benchmarks at four-branch scale, and add the financing and four-options close-rate lever plus a lapsed-membership dollar line. (Two invented numbers in a row read as filler. A benchmark-based range plus a lever I can test this week would actually move me.)

**Wrong for my industry**

- "ServiceTitan's own 2022 data from 3,000+ shops: HVAC booking rate 38%" -> that is the all-sizes average from 2022. The same data puts shops with 25+ techs at 59%. A four-branch shop is in that bucket, so 38% makes me look fine and tells me this was written for a six-truck shop.
- "The call leaks four ways" -> the slide lists five. Small, but it's the slide you open on.
- "Its practice rules are said to reach licensed HVACR, plumbing and electrical contractors" -> "said to" reads like the author doesn't know NJ. Our licensed trades already run contracts past counsel; either state the rule or drop the hedge and just say ask your attorney.
- "a $9,200 changeout" -> fine for a furnace, light for a full system in North Jersey. It's consistent with the $12,000 average later, so it's a nit.
- Closing slide precall line: "Strip the client names first" -> we have customers, not clients, and it repeats "customer names stripped" from the sentence before. On the one slide that asks me for something, it reads unedited.

**Missing**

- The cross-trade lead as its own leak. In a three-trade shop the HVAC tech sees a 60-amp panel or a 15-year water heater and the electrician or plumber never hears about it. The deck gives it half a bullet.
- A payoff for "with several branches, nobody sees all of them at once." It's the best line in the deck, and no slide shows four branches side by side or says which ServiceTitan reports feed that view.
- What Auctus actually builds, where it runs (inside ServiceTitan or a second login), what it costs and the contract term.
- Any proof: one shop, one number, or a no-risk proof you run before the call.
- Size-appropriate benchmarks: 59% booking for 25+ tech shops, and replacement close rate with and without financing and with four or more options.
- Financing as a close-rate lever on Leak 4. My comfort advisors skip asking about it, and that's real money.
- A rule for anything AI or automated that touches my customers: a person approves it, and my customer list stays in my system.
- A dollar line for lapsed memberships. The cost table asks for members and renewal rate but never prices them.

**Keep:** The cooling-off note on Leak 3: a repair the customer asked for is excluded, but anything extra you sell at the home is not, and an emergency waiver has to be the buyer's own dated, handwritten statement. My install leads and comfort advisors get that wrong, and it's accurate.
**Cut:** Cut the two invented-dollar slides down to one, or replace them with benchmark ranges.

### Seat B: GM over the call center, dispatch and the install schedule at a 4-branch NJ HVAC/plumbing/electrical shop on ServiceTitan, in peak heating season

Overall 6 · book the call: **maybe** · stopped reading at: finished; skimmed the cooling-off-rule note

> It talks my language: CSRs, bookable calls, the Saturday-night after-hours test, unsold estimates by advisor, every branch measured against my own best branch, and it doesn't pitch AI at me, which is why I kept reading. But the deck already hands me the cost table I'd fill in on the call, and the closing says 'I have no result to show you' without saying what you'd do afterward inside my ServiceTitan, what it costs or what the term is, so in the middle of heating season it doesn't earn 20 minutes this week.

**Top fixes**

1. *Before you automate anything (Who we are)*: Add one line on what you build after the call and how: inside my ServiceTitan or Housecall Pro, no second login, a person approves anything a customer sees, my customer list stays in my system. Add the price range and the term ('month to month, no annual contract'). (Every owner and GM I know has been stung by an undisclosed auto-renewal or by features they pay for and never use. If the terms aren't stated I assume the worst and don't book.)
2. *Closing call offer / precall line*: Make the call deliver something the deck doesn't. For example: 'From your unbooked-call export we come in with the three CSR, hour and reason cells losing the most bookings, and the dollar figure for each branch.' Drop the full 90-day estimates export as the default ask. (The cost table already lets me work out my biggest leak myself. The call has to add analysis I wouldn't get to in heating season.)
3. *Leak 1: The call leaks four ways*: Say that ServiceTitan's 38% is over all lead calls, not bookable ones. Add the 24% (under 5 techs) vs 59% (25+ techs) split, fix the four-versus-five count, and move 'no truck free' to a one-line footnote. (A call-center GM spots a denominator mix-up instantly. It's the first number in the deck, so it sets whether I trust the rest.)
4. *Leak 3: The leak is any job where the scope changes*: Split the overloaded first bullet. Move the cross-trade panel lead to Leak 4, change 'install lead' to 'lead installer', and add this month's equipment price increases as why a signed quote goes stale before install. (As written it's the hardest slide to read and mixes two leaks, and that slide is about the install schedule I own.)
5. *Opening @statement and the two $ slides*: Rewrite the opener plainly ('Most days you have the trucks. In a cold snap you may not, so count no-capacity calls separately.') and add a slide showing the four-branch weekly view it promises. Merge the two invented dollar slides into one. ('Count apart' and 'nobody sees all of them at once' raise my real multi-branch problem and then leave it, and two made-up figures in a row read as filler.)

**Wrong for my industry**

- 'ServiceTitan's own 2022 data from 3,000+ shops: HVAC booking rate 38%' placed next to 'Define bookable once... Rank CSRs by booking rate on it' -> ServiceTitan's 38% is booked jobs over all lead calls, not over bookable calls. My rate on bookable calls runs far higher, so putting the two side by side sets the wrong benchmark and tells me the writer mixed the denominators.
- 'The call leaks four ways' -> the slide lists five bullets, and the deck itself says the fifth (no truck free) is not a call leak. Either retitle it or move capacity off the slide.
- 'The install lead agrees on site' -> in this trade 'lead' means a sales opportunity. Say lead installer or crew lead.
- Leak 3, first bullet: 'So is an HVAC call that finds a panel the other trade never hears about' -> that is a cross-trade lead that never got handed off (Leak 4), not a price that moved on the job.
- 'Its practice rules are said to reach licensed HVACR, plumbing and electrical contractors' -> 'said to' reads like the writer doesn't know. Cite the rule or just say 'ask your attorney'.

**Missing**

- What Auctus actually does after the call, inside ServiceTitan or Housecall Pro, with no new platform or second login
- Price range and contract term in plain words. I've been burned by ServiceTitan auto-renewals and add-on fees.
- A rule that a person approves every customer-facing text and that my customer list stays in my system
- A single weekly one-page view across all four branches (booking rate, late arrivals, unsigned changes, open estimates). The opening names it as the real problem and then never shows it.
- Close-rate levers for replacements: options shown (4+ options close far better) and financing offered, not just a day-5 financing check
- This month's manufacturer price increases as the reason open quotes go stale
- Cross-branch call handling: a shared CSR pool, overflow between branches, and which branch owns a border zip
- Any peer proof at all: one shop like mine, a reference, or a named person besides the founder

**Keep:** Benchmarking each branch against my own best branch rather than an industry average, together with the concrete weekly moves: classify every unbooked and abandoned call, test the after-hours path on a Saturday night, and run a Monday list of estimates over 7 days by advisor.
**Cut:** The second invented dollar slide ($21,600). Merge it into the $36,000 slide or replace both with the formula on my own numbers.

### Seat C: PE operating partner who has rolled six residential HVAC and plumbing shops onto ServiceTitan and has heard every software pitch

Overall 5 · book the call: **no** · stopped reading at: Leak 2 (skimmed it, because my dispatch already owns window slips). Attention came back at the cooling-off note.

> It's written in my language and it's honest. The cooling-off slide alone is worth forwarding to the GM of a new add-on, but every fix in here is something my platform already runs off ServiceTitan dashboards. A free call that tells me my biggest leak is a diagnosis I already have, from a founder who says he has no result, with no price, no term and no pilot on the table.

**Top fixes**

1. *Before you automate anything / closing call slide*: Replace "I have no result to show you, so the free call is the proof" with a priced one-branch pilot: fixed fee, 60 days, one named metric, and no fee if the metric doesn't move. (With no case study, skin in the game is the only proof a PE buyer accepts. A free diagnosis is worth nothing to me because I already have the dashboards.)
2. *The call leaks four ways*: Fix the count (four or five), state the denominator behind the 38%, and give a bookable-call benchmark next to it. (It's the first number I check. If the denominator is fuzzy I stop trusting the $36,000 math two-thirds of the way in.)
3. *New slide before the 30-day plan*: Say what gets built and where it lives: inside ServiceTitan or Housecall Pro, no second login, a person approves every customer-facing message, data stays in my system, and the price and term in plain words. (Every vendor I've fired buried the auto-renewal or the term. Leaving it out reads like the same play.)
4. *What the leaks cost, on your own numbers*: Break memberships out as recurring revenue with renewal rate by branch, and convert the leak dollars to gross margin or EBITDA. (That's how I value the platform and how I'd justify the spend to my investment committee.)
5. *Give every open estimate one owner*: Add options presented (three to four tiers) and financing offered on every replacement visit as the close-rate fix, and add re-quoting open estimates after manufacturer price increases. (Close-rate gaps between my branches come from the kitchen table. Fixing only the follow-up misses the bigger lever.)

**Wrong for my industry**

- "ServiceTitan's own 2022 data ... HVAC booking rate 38%" next to "booking rate on bookable calls" -> 38% can't be a bookable-call rate. My call centers run 75 to 85% on bookable. Say which denominator the 38% uses, or the benchmark and the $36,000 gap math blur together.
- "The call leaks four ways" -> the slide lists five. It's the first slide with a number on it, and that's where I check whether the author is careful.
- Leak 4, "the membership lapses" -> treated as a follow-up chore. In a roll-up the membership base is recurring revenue and part of the exit multiple. It needs its own number by branch.
- "$21,600 ... a 3-point close-rate gap" paired only with a follow-up cadence -> branch close-rate gaps mostly come from how many options get shown and whether financing gets offered at the kitchen table, not from the day-2 call.
- "Its practice rules are said to reach licensed HVACR, plumbing and electrical contractors" -> "said to" is weak. Cite it or drop it.

**Missing**

- What you actually build, what it costs, the contract term and how I get out
- Any result, pilot or reference from a multi-branch operator
- The roll-up reality: acquired shops on different platforms (ServiceTitan, FieldEdge, Housecall Pro, paper), and normalizing KPI definitions before comparing branches
- Good-better-best options and financing as the close-rate levers
- Membership base as recurring revenue and what it does to exit value
- Manufacturer price increases making open estimates stale and needing a re-quote
- A plain statement that whatever gets built runs inside ServiceTitan, with no second login and a person approving anything a customer sees
- Leak dollars translated to gross margin or EBITDA, not just revenue

**Keep:** The cooling-off rule note (16 CFR Part 429) and the matching scorecard question. It's correct and specific, and it's a compliance exposure most shops I've diligenced didn't know they had.
**Cut:** Collapse the two invented-number slides ($36,000 and $21,600) into one slide that shows the formula. Two slides of made-up math don't earn their space.


## law-firms

### Seat A: Managing partner of a 60-lawyer New Jersey firm (litigation and corporate), buys on peer references, wary of any vendor near client data

Overall 7 · book the call: **maybe** · stopped reading at: Leak 3, same invented example (attention dropped at the variable-letter math, then came back for 'Before you automate anything')

> This is the first vendor deck I've read that knows a conflicts hit sits on a partner's desk, that an NJ RPC 1.10(c) screen is narrow, and that a missed date goes to our carrier before the client, so it goes to my firm administrator. But the last slide says you have never done this for a law firm and gives me nobody my size to call, and the deck already hands me the steps, so I'd have my administrator pull the four medians in-house before I give a Hoboken shop twenty minutes.

**Top fixes**

1. *New slide before the closing slide*: Show a sample one-page readout built on dummy dates: the four stage medians, the slowest stage, conflicts-hit aging by reviewing-partner initials, and the dollar line from the cost table. (I know what I'd get out of the 20 minutes only if I can see it. Right now my administrator could run the same aging report in Intapp in an afternoon, and I don't know what you would add.)
2. *Closing statement (Kenneth Lionel, founder...)*: Keep 'we have not built this for a law firm yet' but put next to it what you have built and for whom, with one number. Offer the first two NJ/NY firms a reference arrangement instead of leaving the gap bare. (I buy on peer feedback. An honest admission with nothing next to it reads as 'you would be the guinea pig', and no managing partner volunteers for that.)
3. *Closing statement / Before you automate anything*: Add one line on the engagement after the call: how it is priced, a short term, work inside our Intapp, Aderant or CompuLaw with nothing replaced, no lock-in, and no client data until Opinion 512 consent is in place. (Cost and lock-in are the first two questions any firm my size asks a vendor. Answering them before the call removes the reason to say no.)
4. *Opening @statement*: Back the opener with the corporate-counsel data: BTI's 'hard to work with' over matter setup, conflict waivers and clearance delays, and the drop in clients who would recommend their primary firm. Put the budget statistic on Leak 3. (An unsourced line about why clients leave reads like a consultant's opinion. My own clients' general counsel saying it is what gets my partners' attention.)
5. *The two invented-example @statement slides*: Merge them into one small table with plain labels instead of M, N, L and J, and put the 'requests withdrawn while a search sat' count first. (Variable letters that never appear on the worksheet slow me down. The matter that walked is the number a managing partner feels, and the write-off math hides it.)

**Wrong for my industry**

- Leak 1 section: 'A deal that does not clear ends in a letter too' -> we open matters, not deals; on a litigation-heavy floor it reads like transactional vocabulary.
- Scorecard: 'Does the client hear about a moved date the same business day?' -> contradicts 'Closing the date gaps', which leaves whether and how to tell the client to the responsible attorney and logs it within one business day. Not every moved date goes to the client, and same-day notice on all of them is not the standard I'd hold my litigators to.
- Holding-message note cites only '[NY Rule 1.18]' -> I practice in New Jersey and the note itself says each state has its own rule; cite NJ RPC 1.18 next to it.
- Cost table and invented example: 25 percent of pre-open time 'written off at transfer' -> at a firm my size most of that time moves over from a pending number. The real cost of a slow open is the matter that walks to another firm, and the model leaves that out of the sum.

**Missing**

- A sourced number from the client's side inside the deck itself, such as BTI's corporate counsel calling mid-size firms 'hard to work with' over matter setup and conflict clearance, or that only about 1 in 5 matters stays inside its budget range. The opener is an unsourced assertion.
- Any proof of past work: a reference at any firm, or a result from a comparable professional-services client.
- What the 20-minute readout actually looks like, even a sample on dummy dates.
- What happens after the call: how it is priced, the term, who touches Intapp or Aderant, and that we are not locked in.
- Who on my side does the precall pull, which report it is in Intapp, Aderant or Clio, and how long it takes my administrator.
- The relationship partner who leaves or retires, after which the firm goes quiet on the client. That is the update leak I actually lose clients to.

**Keep:** The 'Where your system stops' split on Leak 1: 'A partner sits on a hit for four days. Audit who acts on each alert. Do not buy a new alert.' It names my systems, tells me not to buy anything, and is exactly right.
**Cut:** The second invented-example slide (Leak 3, M/N/L/J). Fold it into one table with the Leak 1 example or drop it, since the worksheet already gives me the formula.

### Seat B: COO of a 110-lawyer NYC firm who doubts any consultant understands law-firm intake and conflicts.

Overall 6 · book the call: **maybe** · stopped reading at: The two invented-example math slides after the Leak 1 calculator; I skimmed from there to the founder slide.

> This is the first consultant deck I've seen that knows about a same-day non-engagement letter, Rule 1.18 and New York's dislike of lateral screens, and conflicts-hit aging by reviewing partner is the one cut of data I'd actually want to see. But 'we have not built this for a law firm yet' with no peer I can call means I forward the scorecard to my conflicts manager and GC, and I don't put 20 minutes on my calendar this week.

**Top fixes**

1. *Closing founder slide ('We have not built this for a law firm yet')*: Keep the honesty, but put proof next to it: a same-size firm reference, or a redacted sample of the conflicts-aging-by-reviewing-partner output run on a real or synthetic Intapp-style export, so I can see what the 20 minutes produces. (I buy on peers. Admitting no law-firm work with nothing next to it confirms the exact doubt I started with.)
2. *Leak 1: The chain from request to matter number / Where your system stops*: Name what actually stalls at a 100+ lawyer firm: the hit partner's sign-off, business conflicts, and a lateral group's batch of hits. Drop Tabs3 and Clio from the mid-size version, and add NY Rule 1.10(e)'s conflicts-system requirement. (This is where I decide whether you understand conflicts or read a textbook. Right now it is close, but generic.)
3. *Founder slide / Before you automate anything*: Say in one line what you would build, where it sits (for example, read-only on Intapp and 3E reports), that the term is short with no lock-in, and what vendor security review you can pass. (My next question after 'free call' is what touches our systems and whether InfoSec and our clients' guidelines will let it. If you don't answer it, the call isn't worth my time.)
4. *The two invented-example statement slides*: Merge them into one table with every variable defined. Add the Leak 3 inputs table so M, N, L and J mean something, and lead with the Leak 3 number because it is the bigger one. (I lost the thread on the math. Undefined letters on a statement slide read like a spreadsheet pasted into a deck.)
5. *Leak 2: Closing the date gaps and the scorecard*: Reconcile 'same business day' client notice with 'the attorney decides, logged within one business day', and limit attorney acknowledgment to critical and jurisdictional dates. (My GC will catch the contradiction, and attorneys will ignore a control that fires on every entry.)

**Wrong for my industry**

- 'Intapp, Elite, Aderant, ProLaw, Tabs3, Clio or the conflicts module' -> at 110 lawyers in NYC this is Intapp Open and Conflicts on 3E or Aderant. Putting Tabs3 and Clio in the same list tells me the author is writing for small firms.
- 'An analyst runs the conflicts search, then a partner reviews each real hit' -> at our size, conflicts analysts and a conflicts attorney clear most hits. What stalls is the partner who runs the other matter signing off, plus the business-conflict review. The deck folds those into one step.
- 'the responsible attorney acknowledges every new docket entry, or it goes on a daily exception list' -> at our docket volume, acknowledging every entry turns into click-through noise. The control that holds is an exception list limited to critical and jurisdictional dates.
- Scorecard 'Does the client hear about a moved date the same business day?' -> this contradicts the deck's own Leak 2 step 4, where the attorney decides whether to tell the client and the notice is logged within one business day. Not every docket move should go to the client the same day.
- Leak 1 calculator (pre-open time written off at transfer) -> most firms move pre-open time onto the new matter instead of writing it off, so this is a small number. The real cost of slow intake is the matter that walks to another firm, and the deck leaves that out of the sum.
- NJ RPC citations on nearly every legal point -> for a New York-only firm, half the rule references are noise. The New York hook is Rule 1.10(e) and (f), which require a conflicts-checking system and lateral checks, and it is absent.

**Missing**

- A peer reference at a 50-200 lawyer firm, or any law-firm engagement at all.
- What exactly you would build, what it reads or writes in Intapp and 3E, and how it gets through our InfoSec vendor review and the vendor clauses in our bank clients' outside counsel guidelines.
- Data from the client side: BTI's 'hard to work with' (slow matter setup, conflict waivers) and Gartner's finding that about 1 in 5 matters stays in budget. Without it, the opening line reads like a consultant's line.
- Business and positional conflicts, and a lateral group's onboarding wave that brings hundreds of hits at once.
- A Leak 3 calculator table. M, N, L and J are referenced but never defined in the deck.
- A plain statement on term length and no lock-in.

**Keep:** The Leak 1 intake chain and the holding-message note: NY vs NJ screening, the Rule 1.18 warning not to imply representation, the same-day non-engagement letter and Part 1215. Also 'A partner sits on a hit for four days. Audit who acts on each alert. Do not buy a new alert.'
**Cut:** The two back-to-back invented-example math slides. Fold them into one defined table or cut them.

### Seat C: General counsel and risk-management partner at a 75-lawyer NJ/NY firm who reads anything touching client confidentiality, engagement letters and AI use for ethics problems.

Overall 6 · book the call: **maybe** · stopped reading at: finished; skimmed the two invented-example math slides

> This is the rare vendor deck that gets the NJ and NY rules mostly right, sends a missed date to me and the carrier instead of into a template, and offers a medians-only precall so nothing confidential has to leave the building. But the vendor says it has never built this for a law firm, names no peer I can call, asks for reviewing-partner initials I would never hand an outside consultant, and says nothing about what an actual build would touch, so I would clear the COO to take the call on medians only rather than book it myself.

**Top fixes**

1. *Closing slide and precall line*: Drop the reviewing-partner initials and the promise to show conflicts-hit aging by reviewing partner. Make 'bring your four median stage times' the default ask and the dated file the option. (A GC will not send partner-level performance data to an outside consultant; it is discoverable and it is a personnel issue. Medians-only is the version I can approve without a meeting.)
2. *Before you automate anything*: Add one data-handling box for the build itself: which systems you connect to, who at Auctus sees client information, where it runs, that nothing client-facing sends without attorney review, and that nothing goes into a model without Rule 1.6 and Opinion 512 consent and client guideline clearance. (The precall answers the call. It does not answer the engagement, and the engagement is what lands on my desk.)
3. *Scorecard, 'Does the client hear about a moved date the same business day?'*: Change it to 'Is the decision whether to tell the client logged within one business day, with any error routed to GC first?' (As written it rewards the templated client notice your own malpractice note says never to send.)
4. *Leak 1, 'The chain from request to matter number'*: Split lateral conflicts out of the intake chain as a pre-offer, limited-disclosure check, fix 'deal' to 'matter', and fix 'six things happen in order'. (Conflating lateral clearance with new-matter intake tells a risk partner the author has not run either.)
5. *Opening statement*: Source the claim with BTI's corporate counsel finding that firms are 'hard to work with' (slow matter setup, conflict waivers, clearance delays) and the roughly 1-in-5 budget figure. (An unsourced opening claim reads as a pitch to a lawyer. Every later slide is carefully cited, and the first one should be too.)

**Wrong for my industry**

- "New matters for an existing client and a lateral hire's former clients go through the same chain" -> Lateral conflicts are cleared before the offer, from the limited disclosure the lateral is allowed to make, and end in a screen-or-decline decision on the hire, not an engagement letter and a matter number. It is not the same chain.
- "show conflicts-hit aging by reviewing partner if you sent initials" -> A partner-by-partner conflicts delay analysis prepared by an outside non-lawyer consultant is not privileged. It is discoverable in a disqualification motion or a malpractice case, and it is a personnel matter. I would not send initials; any partner-level view runs internally under my direction.
- Scorecard "Does the client hear about a moved date the same business day?" -> It contradicts your own steps ("The responsible attorney decides whether and how to tell the client") and your missed-date note (GC and carrier first, never a templated client notice). A same-day client notice is the wrong thing to reward when the moved date is our error.
- "NYC Bar 2024-5 is the New York guidance" -> It is a city bar opinion. The NYSBA Task Force on AI report, adopted by the state bar in April 2024, is the state-level guidance. Cite both.
- "A deal that does not clear ends in a letter too" and "Six things happen in order" -> It is a prospective matter, not a deal, and step 6 is a scope note, not a sixth step. Small, but a risk partner notices who has run intake and who has read about it.

**Missing**

- What a build would touch: which systems Auctus would connect to (conflicts database, DMS, email, billing), who at Auctus could see client information, where it runs, subprocessors, and your own insurance. The precall is clean; the build is what I would actually be approving under RPC 5.3 and the confidentiality duty in Rule 1.6(c).
- Client outside counsel guidelines: many restrict vendor access to their data and require consent before any AI use, not only 'AI clauses'.
- A plain statement that no client-facing message, including holding messages and status updates, goes out without attorney review, not only messages that interpret a legal position or a fee.
- After a missed date, the firm's own-interest conflict (Rule 1.7(a)(2)) and whether the responsible lawyer stays on the matter.
- Named notice sources for my courts: NJ eCourts, NYSCEF and CM/ECF NEFs, in the docketing routing step.
- A source for the opening claim that clients leave over service, not law (the BTI 'hard to work with' finding would do it).
- Any reference or prior work at a professional-services firm with confidentiality obligations.

**Keep:** The holding-message note: say you do not represent them until the search clears and a letter is signed, ask them not to send confidential documents, and treat pre-open work as a conflicts risk first. That is exactly what I would tell our intake team, and it is labeled honestly as practice advice drawn from Rule 1.18, not the rule's text.
**Cut:** Collapse the two invented-example math slides into one table with labeled inputs, and drop the unexplained L and J letters. Invented numbers do no work for me.


## property-management

### Seat A: Owner of a NJ property management firm: 2,400 residential doors plus 30 HOAs, on AppFolio.

Overall 6 · book the call: **maybe** · stopped reading at: What the leaks cost, and whose money it is (skimmed the lettered formulas, picked back up at the 2,400-door example)

> This is the first AI-ops deck I've seen that knows NJ deposit law and the source-of-income rule, names AppFolio and Property Meld, and runs the math at my exact door count, and I'd hand the scorecard to my director of maintenance tomorrow. But nobody my size vouches for these people, the payoff it shows is about $72K on a firm doing roughly $4.6M in fees with no line at all for losing a board, and I'm not exporting 90 days of vendor and staff data to a stranger before a first call.

**Top fixes**

1. *The free 20-minute call*: Add one named peer proof: firm (or region and type if it must be anonymous), door count, system (AppFolio or Yardi), and a before/after on one leak, plus a line saying a reference call is available. (At 2,400 doors I take calls from people who've done it at my size. A founder name and a Hoboken address isn't enough.)
2. *What the leaks cost, and whose money it is / Invented example, 2,400 doors*: Add an association line (contracts at risk x annual contract value). Value lost doors at contribution margin, and include leasing, renewal and markup revenue per door. Re-run the 2,400-door example with an HOA line. (My money is in owners and boards leaving. Showing $71,900 against roughly $4.6M in fees tells me this isn't worth a meeting.)
3. *Opening statement and 'Four leaks do most of the damage'*: Put the owner-churn figure on slide 2 (owners who fired a manager named communication, labeled as one broker's interviews). Pair the 61% same-day expectation with the gap between how long managers say repairs take and what residents accept. (A gap between what my team thinks and what owners and residents accept is a hook. A renter expectation on its own is just a target.)
4. *Closing slide pre-call ask*: Lead with the three numbers and make the export optional. Say how the export is handled: who sees it, where it's stored, that no AppFolio login is needed, and that it's deleted after the call. (A 90-day export with manager and vendor columns is my staff's and vendors' performance record. I won't send that to someone I've never met just to get a first call.)
5. *Leak 3 - The bill that changed*: Add the 'where it breaks' slide the other three leaks get (phone approvals, no dollar figure on the approval, invoice never shown to the owner, undisclosed markup). Note what AppFolio's estimates and per-property maintenance limit already cover. (It's the leak owners complain about most, and it's the only one that jumps straight to fixes without showing me where my team fails.)

**Wrong for my industry**

- 'Lost fees: O 40 x F $160 x 12 = $76,800, about $26,900 at a 35% margin' -> losing 40 doors doesn't shrink my payroll, so nearly the whole fee drops to the bottom line. A door is also worth more than its management fee: leasing fees, renewal fees, maintenance markup, plus what it costs me to win a replacement door. The deck undersells its own case by applying net margin.
- 'Doors lost to service (O) x fee per door a month (F) x 12' -> there's no line for an association contract. With 30 HOAs, one board that doesn't renew can cost more than the entire $71,900 example, and associations are priced per association or per unit, not as a percent of rent.
- 'Your system ages work orders, but nobody is alerted on a weekend' -> a lot of AppFolio firms my size already pay for an after-hours contact center or answering service with emergency paging. The real gap is the misclassified 'routine' that nobody re-reads, which the deck reaches in step 4. Lead with that.
- 'In NJ, a pre-1978 unit also needs a lead-safe certificate at tenant turnover' -> roughly right, but there are exemptions (certified lead-free, seasonal rentals, some DCA-registered multiple dwellings), and a still-valid two-year certificate covers the turnover. Say 'unless exempt or already certified' or a NJ operator will think you read the headline and not the rule.

**Missing**

- Any proof at my size: a client firm, its door count, its system, and one number that moved.
- The owner-churn number. Owners fire managers over communication, not fees, and that is my fear. The deck opens on the idea but never gives me the number.
- HOA specifics: a scorecard question on board and unit-owner requests, the cost of losing an association contract, and board communication around NJ's newer condo structural-inspection and reserve-study requirements.
- What Auctus actually builds after the call: the deliverable, how long it takes, and how it's priced (not per unit, please).
- How you touch my AppFolio data: report exports or API, read-only or not, who sees it, where it's stored.
- Leak 3 in owners' words: a copy of every invoice, a dollar figure on every approval, any markup disclosed.
- A written AI-use policy for my staff, given that the deck says 'software drafts, a person sends.'

**Keep:** The table 'Your system covers part of each leak' alongside the 0-2 scorecard. It names AppFolio and Property Meld, says what's already switched on and what's still a person's job, and gives me something my COO can score this week.
**Cut:** The NJ deposit-rules note. Every NJ manager knows 46:8-21.1, and it isn't one of the four leaks. Use the slide for an HOA cost line or for proof.

### Seat B: VP of operations at a 2,400-door NJ property management firm; owns maintenance dispatch, vendors and the after-hours line.

Overall 7 · book the call: **maybe** · stopped reading at: What the leaks cost, and whose money it is (the formula table with worksheet letters). I picked back up at Your first 30 days.

> Whoever wrote this knows what a no-access close and a 9:40 p.m. 'water stain' look like, and I'd hand the scorecard and the never-close-a-no-access-visit rule to my maintenance manager on Monday. But I already know where my after-hours line leaks, and nothing here shows you've fixed it at a firm my size on my system, so I'm not sending a 90-day work-order export to a founder I've never heard of yet.

**Top fixes**

1. *The free 20-minute call*: Add one real result from a firm over 1,000 doors on AppFolio or Yardi: the metric, before and 30 days after, and whether someone there will take a reference call. If there isn't one yet, say plainly how many firms you've done this for. (Every vendor in my inbox says they understand maintenance. What gets me to send an export is someone my size who already did it.)
2. *Your system covers part of each leak, AppFolio, Yardi or another*: Say exactly what you build and touch. Do you read from the export or API, and do you write anything back? How does it reach vendors who never open the portal, and how does it work with my answering service? Also say the fee is not per door. (A missing integration or a per-unit price kills it after the call, so I'd rather know before I spend the 20 minutes.)
3. *Fixing unreturned requests*: Cover the other half of the after-hours line: routine calls paged as emergencies. Add a step (the triage questions and the 9 a.m. review also flag over-paged calls) and a cost line: non-emergency after-hours dispatches a month x the after-hours premium. (Under-triage costs me owners. Over-triage costs me overtime and vendor premiums every weekend, and that's the number finance asks me about.)
4. *Fixing missed visits*: Add a monthly vendor scorecard: arrival in window, no-access rate, recalls and invoices over estimate, broken out by vendor. Move work away from the bottom two. (I own vendors. The deck tells me to record arrival times but never tells me what to do with them.)
5. *What the leaks cost, and whose money it is / the invented 2,400-door example*: Define the worksheet letters on the slide or drop them. Show the vacancy inputs the way the other lines are shown. Let the fee per door be either a percent of rent or a flat fee, so a multifamily-heavy book isn't priced at $160 a door. (I stalled at the formula table. Letters from a worksheet I can't see read as homework, and an inflated fee makes me distrust the total.)

**Wrong for my industry**

- Leak 2: 'In NJ, a pre-1978 unit also needs a lead-safe certificate at tenant turnover' -> broadly right, but a valid certificate covers two years of turnovers and some units are exempt (certified lead-free, some DCA-registered multiple dwellings), so 'needs one at turnover' overstates it for a multifamily-heavy book. It's also a compliance gate, not a cause of missed windows.
- Cost table, Leak 3 'Whose money: Yours' -> most overages get passed through to the owner, and I only eat the ones I can't defend. The real cost of the bill leak is owner trust and churn, which is already counted in the Leak 4 line, not a dollar-for-dollar cost to me.
- Invented example, 'F $160' fee per door a month -> that's a single-family fee. On a book that's mostly multifamily, fees run closer to 3-5% of rent, so the lost-fees line is inflated for a firm my size.

**Missing**

- The over-triage side of the after-hours line: routine calls paged as emergencies, which burn after-hours vendor premiums and on-call techs every weekend.
- Performance by vendor: arrival in window, no-access rate, recalls and invoices over estimate, and what to do with the bottom of the list.
- A measured response gap (what my team thinks is fast enough versus what residents accept), not only a resident expectation stat.
- Proof: any firm at my door count where this was done, and what moved.
- What the work reads and writes in AppFolio, Yardi or Rent Manager, how it reaches vendors who never open the portal, and whether it's priced per door.
- Vendor markup disclosure in Leak 3. My owners ask about it before they ask about overages.
- The NJ heating-season standard as the line between 'no heat' as an emergency and 'heat is weak' as routine.

**Keep:** The Leak 1 and Leak 2 steps: re-read every after-hours 'routine' by 9 a.m., and never close a no-access visit, reschedule it. My coordinators break both rules, and I'd post them this week. The 0-2 scorecard comes a close second.
**Cut:** The two compliance note slides (TCPA and 'no vouchers', and the NJ deposit rules). Both are correct, but they're about leasing and move-out, not maintenance, and they break the flow of the leaks. One line each in the full playbook is enough.

### Seat C: Seasoned regional property manager, a couple thousand doors across NJ/NY, who thinks most 'AI for property management' is a chatbot that annoys residents.

Overall 7 · book the call: **maybe** · stopped reading at: What the leaks cost, and whose money it is (skimmed the letter formulas and the example, picked back up at the call slide)

> This is the first AI-for-PM deck I've read that doesn't pitch me a resident chatbot. The after-hours triage, the no-access rule and the not-to-exceed fixes are what I'd tell a new regional, and the NJ and NY legal notes are right. But it never shows one firm my size where you did this, or how you sit on top of AppFolio or Yardi. The deck already hands me the scorecard and the math, so I'd run it myself before I sent a stranger my work-order export.

**Top fixes**

1. *The free 20-minute call*: Add one proof point: a firm's door count and system, what changed, and the before and after on one number. If there's no client yet, say so and offer a one-portfolio pilot against a control portfolio, like the 30-day plan already describes. (I take calls from people who've done it at my size. Right now 'invented example, not a client' is the only evidence, and it tells me there's no track record.)
2. *Your system covers part of each leak, AppFolio, Yardi or another*: Add one line under the table: what Auctus plugs into in AppFolio and Yardi, what it reads, what it never writes, and no migration. (Every vendor that burned me failed on the integration I found out about during onboarding. 'On top of the system you already run' is a claim, not an answer.)
3. *Four leaks do most of the damage (move up from the last slide)*: Put 'Software drafts, a person sends. No bot talks to your residents on its own' near the front. In the Leak 1 fix, say the after-hours acknowledgment is a fixed template with a tiered time promise, not a chatbot. (That's my first objection to anything with AI in it, and the deck doesn't answer it until slide 25.)
4. *What the leaks cost, and whose money it is / the invented example*: Drop the worksheet letters from the deck and write one plain-English line per leak. Re-run the lost-door math on contribution, not a 35% net margin, and add the cost to replace a door. (I can't read 'W x X x 12' in a meeting. And $72k a year on 2,400 doors reads like it isn't worth 20 minutes, even though owner churn is the leak that actually costs me.)
5. *Leak 3: The bill that changed*: Write it in the owner's words: a copy of every invoice, a dollar figure on every approval, markups and coordination fees disclosed. Open the deck with the owner-side number that communication, not fees, is why owners fire managers. (That's what my owners say when they leave, and it's the number I could resell to my own owners.)

**Wrong for my industry**

- Invented example: 'Lost fees: O 40 x F $160 x 12 = $76,800, about $26,900 at a 35% margin' -> losing 40 doors doesn't cut my payroll, so most of that fee comes straight off contribution, not net margin. It also ignores the leasing and renewal fees on those doors and what it costs me to win replacement doors. That understates the one leak that really hurts.
- 'Acknowledge every request on arrival' and 'acknowledgment within minutes, day and night' vs. 'No bot talks to your residents on its own' -> at 9:40 p.m. on a Saturday no person is sending that. Say it's a fixed template with a time promise, not a conversation, or it reads as a contradiction.
- Leak 3, 'The bill that changed' -> it leaves out markups and maintenance coordination fees, which is what owners actually suspect when a bill moves. The owner's ask is a copy of every invoice and a dollar figure on every approval.
- Leak 1 mixes the maintenance request queue and the leasing inbox under one clock, and the cost formula only prices the leasing side as vacancy days. A slow maintenance reply costs me a renewal, not a vacancy day.

**Missing**

- Any firm at any door count where this was done, with before and after numbers.
- How you connect to AppFolio or Yardi (report export, partner API, inbox parsing or someone re-keying), what you read and what you never write.
- The pricing shape or a range, and a promise it isn't per door.
- The measured gap between how fast my team thinks repairs happen and what residents accept, not just what residents expect.
- Owner-side numbers on why owners fire managers. Communication beats fees, and the deck cites renter surveys from software vendors.
- A written resident-communication or AI-use policy I'd get out of the work, so I can show owners and my staff where the software stops.
- One line on who Kenneth is and why a regional PM should trust a Hoboken founder with portfolio data.

**Keep:** The after-hours fix: a written emergency list and triage questions for the answering service, plus someone re-reading every after-hours 'routine' by 9 a.m. And 'Never close a no-access visit. Reschedule it.' I'd put both in front of my maintenance director Monday.
**Cut:** The NJ deposit-rule note. Every regional PM in NJ already knows the 30-day rule. It isn't one of the four leaks, and it slows the deck down right when it should be building to the cost.


## real-estate

### Seat A: Owner and broker of record of a 160-agent, 5-office residential brokerage in North Jersey.

Overall 6 · book the call: **maybe** · stopped reading at: What a late lead costs you: one worksheet (skimmed the tables, then read the $98,000 line and the bio)

> It's the first vendor deck I've seen that knows about the CIS, attorney review and the seller now paying the over-$1M fee, and it leaves my agents' sphere alone, so I'd hand the scorecard to my COO tomorrow. But it comes from a Hoboken shop nobody's heard of, with no brokerage result, nothing on what it installs or how it bills, and an example that tops out at $39k of profit, so I'd want to see my own number before I give it 20 minutes or a lead export.

**Top fixes**

1. *Leak 1 / the quote slide*: Replace the composite quotes with a sourced outside secret-shop number. Then offer to run a small test on my own five offices before the call: a few inquiries on my listings, with each office's time to answer. (Made-up client quotes cost trust with a broker of record. My own offices' response times are the one number that gets me on the phone.)
2. *Who is behind this, and what the 20 minutes are*: Add one line each: it runs inside the CRM and transaction system we already pay for, with no new agent login; it's priced per office or per file, never per seat; there's no annual lock-in. (Every vendor I've cancelled added a login my agents ignored and a contract I couldn't get out of. Not saying it makes me assume you're the same.)
3. *What a late lead costs you: one worksheet*: Say how many company leads it takes before the prompt-vs-late close-rate gap means anything. Pool 24 months or all offices, and show a range instead of one point. (At a 1% close rate, a 5-office firm's prompt bucket is a few deals. I'd discount the whole Leak 1 math, and Leak 1 is the biggest row.)
4. *The invented example / the $98,000 statement*: Make Q agent commission cuts only, with seller concessions dropped. Replace '40% margin' with the margin on one extra closing after the split, E&O and transaction fees. (Those two lines are where an owner who knows his P&L stops believing the $98k, and then he stops believing the rest.)
5. *Your first 30 days*: Rewrite week 4 in plain words: what gets compared to what, and what result means it worked. Then add one slide showing the one-page leak report I'd leave with. ('One office compares teams or weeks' doesn't read, and I want to see the deliverable before I spend 20 minutes on it.)

**Wrong for my industry**

- "Cuts or concessions at the table a month (Q), and dollars each (D)" -> seller concessions to the buyer don't come out of my company dollar. Only agent commission cuts do. Lumping them together inflates the Numbers leak.
- "About $39,000 reaches profit at an assumed 40% margin" -> no brokerage I know runs a 40% margin. If you mean the margin on one extra closing, where the split is already paid, say that. It's actually higher, so the line reads wrong either way.
- "Lead-to-closed rate, prompt (C) and late (Cl)" with a 5-minute cutoff -> company leads close around 1%, so one brokerage's prompt bucket is a handful of closings a year. The 0.8-point gap is noise unless you pool 24 months or every office, and the deck doesn't say so.
- "Files a year cancelled after attorney review (F) x J" -> in North Jersey, most deals that die after attorney review die on inspection, the mortgage commitment or the appraisal, not on a client who wasn't updated. Pricing every cancellation at full company dollar overstates what silence costs, even marked soft.
- "Name the coordinator as file owner" -> plenty of North Jersey offices have no in-house TC. The agent or an outside per-file TC runs the file, so this step needs an 'if you have one', like the ISA line got.

**Missing**

- What you actually build and where it lives: inside Follow Up Boss or BoldTrail, or another login my agents will ignore.
- How it's priced, per office or per file, and whether there's an annual contract. I've been locked into one already.
- One sourced outside number on lead response, like a secret-shop study of the big brands, instead of composite quotes.
- Agent usage visibility: which agents actually work the CRM. I can't see that today, and it's what I'd pay for.
- A sample of the one-page leak report I'm promised I'll leave the call with.
- Who at Auctus I'd be talking to and who touches my export: one founder or a team, and where the data sits until it's deleted.

**Keep:** 'Re-route company leads only... Agents keep their own sphere on their own phones.' It answers the first thing my agents would throw at me, and it tells me whoever wrote this has sat in a brokerage.
**Cut:** The composite quotes slide. Invented client complaints, labeled as invented, take up a slide and cost trust.

### Seat B: Director of operations at a 160-agent, 5-office NJ brokerage; I run the CRM, lead routing and the transaction coordinators.

Overall 7 · book the call: **maybe** · stopped reading at: finished (skimmed the worksheet table)

> This is the first vendor deck I've seen that names my actual setup: FUB claim timers, ShowingTime reports, NJ attorney review, the CIS, the seller-paid mansion tax, and an example brokerage my exact size, so I read every slide. I'd spend 20 minutes to get our prompt-vs-late close-rate gap, but I can't tell if this is one more login I'd have to push on 160 agents, there's no proof and no pricing shape, and the export they ask for can't actually produce the close rate they promise, so it's a maybe.

**Top fixes**

1. *Closing slide / precall line*: Add the lead stage or closed outcome (or a lead ID we can match to closed deals in Brokermint/Lone Wolf) to the masked export spec, and say the close-rate gap needs it. (As the CRM owner I'd notice right away that the export can't produce the close rate they promise. That kills trust right at the ask.)
2. *Who is behind this, and what the 20 minutes are*: Add one line: any build runs inside your existing CRM and transaction system, with no new agent login, priced per office or per transaction, with no annual contract. (My real fear is another tool that 160 agents won't use and another contract I can't get out of. Answering that turns a sales call into a low-risk one.)
3. *Leak 1 quote slide*: Replace or follow the composites with one dated outside measurement of brokerage response times, e.g. a 2026 secret-shopper test across large brands, with the source on the slide. (Composites written to show the pattern prove nothing. One real third-party number on the lead leak would make me show the deck to my CEO.)
4. *Leak 4: Silence after accepted offer reads as trouble*: Say the milestone status messages trigger off dates already keyed into SkySlope/dotloop, as templates the coordinator approves, not hand-written per file. (My coordinators are at capacity. A step that adds five messages per file gets ignored by week two.)
5. *What a late lead costs you / The invented example*: Limit Q to commission cuts that reduce company dollar, and drop seller concessions from the Numbers row, or price them separately as a client-experience cost. (Seller credits aren't our money. A row I can poke a hole in makes me doubt the $98,000 total.)

**Wrong for my industry**

- precall: 'a masked export of company leads with created time, first-contact time, source and an agent ID' -> with no lead stage or closed outcome (or a lead ID I can match to closed deals in the back office), you can't work out a lead-to-closed rate at all, prompt or late. I'm the one who pulls this export, and I'd catch it right away.
- Worksheet / example: 'Cuts or concessions at the table a month (Q)... from closing statements', priced as Q = 4 x $500 = $24,000 -> seller credits for inspection or repairs come out of the seller's proceeds, not our company dollar. Only commission cuts hit company dollar, so this row mixes two things and overstates the brokerage's loss.
- Example: 'Quiet: F = 4 files a year x J of $4,200' -> in NJ, deals that die after attorney review mostly fail on inspection, appraisal or the mortgage contingency, not on the client not hearing from us. It is labeled soft, but charging full company dollar for each one still overstates it.
- Week 1: 'The COO and office managers pull reports' -> in a shop like mine the office managers are producing managers who won't pull CRM reports. Ops and the TC lead do. Minor.

**Missing**

- Any outside proof that the lead leak is real, e.g. a dated secret-shopper test of big brands' response times. The only proof here is composites.
- Whether the build runs inside our existing Follow Up Boss / BoldTrail and SkySlope/dotloop, or is a new tool agents have to log into.
- Pricing shape and terms: per office or per transaction vs per seat, and whether there's an annual contract. I've been burned by annual CRM lock-ins.
- How the Leak 4 milestone messages fire from dates already in the transaction system, so my coordinators aren't hand-sending another message on every file.
- Agent adoption and usage visibility: who is actually working the CRM, by office. That's the number my CEO asks me for.
- A sample of the one-page leak report I'd leave the call with.

**Keep:** Leak 1's framing that the CRM already alerts and the leak is nobody reading the exceptions, plus one queue owner per office, company leads only, and agents keeping their own sphere. That's the actual fight I have with agents, and it names my tools.
**Cut:** The NAR settlement note in Leak 3. Every NJ agent sat through that training in 2024, and it pulls the net-sheet section off topic.

### Seat C: Managing broker of a 40-agent North Jersey office who has sat through every proptech pitch since 2015 and trusts none of them.

Overall 6 · book the call: **maybe** · stopped reading at: Since August 17, 2024, buyer agreements go in writing before touring (known news, so I skimmed), and I picked back up at the scorecard

> This is the first pitch in years that admits my Follow Up Boss already alerts, keeps company leads apart from my agents' sphere, and gets the NJ net sheet, the CIS and attorney review right, so I kept reading. But it never says whether this is one more login for my agents or one more annual contract, it has zero outside proof, and the pre-call export it asks for can't produce the close-rate gap it promises, so I'm not giving up 20 minutes yet.

**Top fixes**

1. *Who is behind this, and what the 20 minutes are*: Add one line: the fix is built inside the Follow Up Boss / BoldTrail / Lofty and transaction system you already pay for, there's no new login for agents, no annual contract, and it's priced per office or per file, never per seat. (Every proptech pitch since 2015 ended in another login nobody used and a contract I couldn't exit. Without this line I assume this one does too.)
2. *Precall line and 'What a late lead costs you: one worksheet'*: Ask for an outcome field in the export (closed yes/no or a transaction-system export keyed by lead), or say plainly how you match leads to closings. If you can't, say the gap is estimated. (I spotted in ten seconds that created time plus first-contact time can't give a close rate. Once one number is unbuildable, I stop trusting the $98,000.)
3. *Leak 1 quote slide*: Keep the composites, but add one dated, sourced secret-shopper result across big brands: share unanswered in 24 hours, sample size, date. (A brand-level test I can't argue with is what makes me pull my own speed-to-lead report. Composites alone read like marketing.)
4. *The invented example, Numbers row*: Define Q as commission cuts only, the company dollar actually given up. Move seller concessions to client experience, not the dollar total. (Putting the seller's repair credits on my P&L inflates the total and tells me you don't know where company dollar comes from.)
5. *Audit the rule first, then name who reads the exceptions*: Cut it to four short lines, move the portal referral-fee caveat to a footnote, and add the adoption rule: what happens to an agent who misses the claim window three times. (It's the densest slide in the deck, and it skips the real problem, which is agents who ignore any system, not the alert setting.)

**Wrong for my industry**

- Precall line: 'a masked export of company leads with created time, first-contact time, source and an agent ID ... We work out prompt against late close rates ourselves' -> that export has no outcome field. You can't get lead-to-close rates from created and first-contact times. Closed status lives in the transaction system or in FUB deal stages that agents rarely update, and you'd have to match the two.
- Worksheet: 'Cuts or concessions at the table a month (Q), and dollars each (D)', counted toward the $98,000 company-dollar total -> repair credits and price concessions come out of the seller's pocket, not my company dollar. Only commission cuts hit my P&L, so the Numbers row overstates what I lose.
- Your first 30 days: 'The COO and office managers pull reports' and 'The CEO compares...' -> a 40-agent office has no COO or CEO. The managing broker and one admin do all of it. The single-office line ('One office compares teams or weeks') is there but buried.
- Leak 1 steps: 'Company leads go to agents whose client messages the CRM can see' -> it's legally fine, but it's the one policy that makes producers threaten to leave. Saying it with no plan for the top-producer pushback is naive about how independent-contractor offices work.

**Missing**

- One dated outside test of how many brokerage inquiries go unanswered. Labelled composites are honest, but I can wave them off.
- Whether my agents have to log into anything new, and the contract terms: per seat or per office/file, annual lock-in or month to month.
- What 'we build the follow-up and status systems' actually is: inside my FUB, a bot, Zapier? And who maintains it when the CRM changes its API.
- Adoption: what happens to the third of agents who ignore the claim window no matter what you build.
- Any number on how far a typical net sheet misses at closing. Leak 3 has rules but no stakes.
- A version of the 30-day plan written for a single office, not a five-office rollout.

**Keep:** The 'What your system does / Where it stops' splits. They name my actual CRM and showing tool, admit those tools already alert and report, and put the leak where it really is: nobody checks. Add the line that company leads get re-routed and the agent's sphere stays the agent's.
**Cut:** The @number slide on 3 business days of attorney review. Every NJ broker has lived it for twenty years. It's a fact, not a leak, and it spends a slide I'd rather see a quiet-file number on.


## title-escrow

### Seat A: President and owner of a 25-person NJ title agency, 3 offices, on SoftPro, mix of North Jersey attorney closings and settlement-agent closings

Overall 6 · book the call: **maybe** · stopped reading at: finished, but skimmed from 'Invented numbers, to show the arithmetic only' through 'Your first 30 days'

> Whoever wrote this knows a Jersey closing: CCOs, discharges, water and sewer readings, attorney offices versus settlement-agent offices, the fee sheet to the lender before CD prep. I'd hand the scorecard to my three closing managers Monday. But it never says SoftPro, it shows no title agency you've done this for, and the price of the call is my source list or my closing board, so it's a maybe until I can check a reference.

**Top fixes**

1. *Closing slide pre-call ask (frontmatter precall)*: Ask only for counts I can run from a SoftPro report: files opened and closed per month by source TYPE (attorney, lender, agent), with no source names, addresses, loan numbers or borrower names. Drop 'bring this week's closing board'. Keep 'NDA if you want one' and 'we delete it'. (My referrer list and my closing board are the two things I'd never give a vendor I haven't vetted. The ask as written makes me close the deck.)
2. *What happens in the 20 minutes*: Add one proof line: a title or settlement agency you've worked with and a reference I can call. If you have none yet, say so plainly. Name what you build on SoftPro. ('Founder in Hoboken' is a name, not a track record, and references are the first thing I check on a vendor.)
3. *Opening @statement*: Put a sourced referrer number on slide one, such as an agent survey that ranks the title officer's responsiveness above the accuracy of the title work. Keep the three-leak line under it. (The whole deck rests on referrers leaving over communication. Slide one asserts it and never proves it.)
4. *The four 'What your system can do / Where it usually stops' splits*: Name SoftPro, Qualia, RamQuest and ResWare. For each leak, say what is out of the box and what is a custom report or rule, for example a variance report or an inactivity flag. ('Check your setup' tells me you don't know my system. Naming it tells me you do.)
5. *Leak 1, 2 and 4 @quote slides*: Replace the composite quotes with real, attributed lines from public seller or referrer reviews, or cut the quote slides. (Made-up quotes in a deck that asks me to trust you with my data cost more credibility than they add, even with the label on them.)

**Wrong for my industry**

- Pre-call line 'bring this week's closing board' -> my closing board has buyer and seller names, property addresses, lenders and loan amounts. That is NPI under GLBA and my own Pillar 3 security program, and I don't put it on a screenshare with a vendor I haven't vetted.
- Pre-call line 'Strip the client names first, we only need the dates' -> the summary is 'by source', so what you're really asking for is my attorney and lender list, which is my book of business. Names also aren't the only NPI: a SoftPro order report carries property addresses and loan numbers too.
- 'Answer in minutes and copy the attorney', step 1 'Message within minutes of every order' -> attorneys email orders at 10pm and on weekends, so 'minutes' isn't the standard. Your own scorecard says 'named same-day reply'. Pick one.
- Leak 2 section 'It is usually the lender's package, not the closing table' -> on my files a slip is just as often a CCO inspection that failed, a payoff letter that never came, or an open judgment. Your steps slide gets this right, so the headline undersells your own point.
- The 'What your system can do' splits ('Check your setup', 'can flag a file with no activity') -> you hedge because you don't know my system. In a SoftPro shop, whether an attorney gets milestone notices and whether there's an inactivity alert depends on how we configured it. Say SoftPro, and say what's built in versus custom.

**Missing**

- SoftPro (or Qualia, RamQuest, ResWare) named anywhere, and what you would actually build on top of it
- Any proof you've done this for a title agency: a client, a before-and-after, or a reference I can call. ALTA tells me to check references before I take on any vendor
- What Auctus builds and roughly how an engagement works after the call. 'We build the systems in this deck' doesn't tell me what the systems are
- A sourced referrer number behind the opening claim that referrers leave because information didn't move
- Where AI fits: what it drafts, what a person signs off on, and that it's read-only with no NPI. One line about the inbox and the security program isn't a data answer
- Real referrer or seller review lines instead of composites

**Keep:** The scorecard, with nine questions scored per office 'since attorney and settlement-agent closings run differently'. That's exactly how my three offices split, and I can run it this week without anyone's help.
**Cut:** The three composite quote slides. They're labeled as made up, so they only slow the deck down.

### Seat B: Closing and escrow operations manager at a 25-person NJ title agency who schedules closings and chases lender conditions.

Overall 6 · book the call: **maybe** · stopped reading at: Invented numbers, to show the arithmetic only

> Whoever wrote the seven-day board slide has seen a closing slip at 9 a.m. CCO, discharge, water and sewer reading, fee sheet before CD prep and the original closing date as its own field are my world, and I could start that board Monday. But I can't tell what you would build on our SoftPro, the call's payoff is referrer-loss math my owner cares about more than I do, and I am not sending our source list to a Hoboken firm with no title references during the year-end rush without his sign-off, so this gets forwarded to him and doesn't get booked by me.

**Top fixes**

1. *What happens in the 20 minutes*: Add one slide before it showing the deliverable: a morning board built from the SoftPro/Qualia/RamQuest/ResWare export with missing CTC, lender package not received, and payoff good-through before the closing date flagged, plus a drafted status note that the closer sends. State plainly that nothing touches wire instructions or payoff figures. (Right now I can't tell what you do, so I can't explain to my owner why to give you 20 minutes.)
2. *Precall line and the closing ask*: Make the default ask something an ops manager can send without the owner: file numbers, opened, scheduled, original and closed dates, and source type only. No referrer names, no borrower names, no loan numbers, read-only. Offer to answer our vendor questionnaire first. Put this on a slide, not only on the close. (Our source list is the book. I won't export it to an outside vendor without the owner and our Pillar 3 vendor vetting.)
3. *Leak 2 steps: Watch the next seven business days every morning*: Add a step that re-checks the payoff good-through date and per diem against the new date whenever a closing moves, and a line for open lender title conditions (CPL, updated commitment, endorsements, insured closing letter) with an owner on each. (A moved date plus a lapsed payoff is the slip that turns into a shortage we absorb, and conditions are what I actually chase.)
4. *The four split slides (Your system can do / Where it usually stops)*: Name the four TPS and say where each fix lives, for example 'In SoftPro, a custom field on the order; in Qualia, a task date that won't overwrite.' (Naming our system proves you have been inside one, and that one change does more for credibility than any composite quote.)
5. *Leak 1, 2 and 4 quote slides*: Cut at least two of the three composite quotes. Replace them with a sourced referrer stat (responsiveness ranked above accuracy) and one line on who you have done this for. Also fix the CCO gloss and drop it from the commitment-requirements list. (Three invented quotes, a slide of invented numbers and one real stat make me wonder whether you have ever worked a title file.)

**Wrong for my industry**

- "CCO (continued certificate of occupancy)" -> in NJ it is the Certificate of Continued Occupancy. The day-before scramble is just as often the smoke/CO/fire extinguisher certificate, and the reversed gloss reads like someone translating our terms rather than using them.
- "open commitment requirements first (payoff, discharge, CCO, judgments)" -> the CCO is a municipal and contract item the seller or seller's attorney clears. It is not a Schedule B-I requirement on the commitment. Putting it in that list makes it look like title owns it.
- "Answer in minutes" / "Message within minutes of every order" vs the scorecard's "named same-day reply" -> pick one. An auto-acknowledgment goes out in minutes. A named processor at a 25-person shop replies the same day. Minutes from a person is not what any NJ agency actually runs.
- "Your software holds the dates" (all four split slides) -> none of SoftPro, Qualia, RamQuest or ResWare is named. A real order-entry system has specific places for the original closing date and the variance check, so "your software" reads generic.

**Missing**

- The payoff good-through date lapsing when a closing moves. That is the real link between Leak 2 and Leak 3, and it is the one that costs us money.
- The lender-conditions chase: CTC conditions, CPL, an updated commitment after a loan amount or vesting change, endorsements, the insured closing letter. That is half my day, and the deck only says to call the lender.
- What Auctus actually builds or runs after the call. "We build the systems in this deck" gives me no example, no tool and no picture.
- Any reference, any title or escrow client, any proof you have done this in a shop like mine.
- Data handling up front: no NPI, read-only export, a vendor questionnaire answered before we send anything. Our ALTA Pillar 3 vendor vetting applies to you.
- A sourced number on referrers, such as agents ranking title-officer responsiveness above accuracy of the title work. The opening claim is unsourced and the three quotes are labeled composites.

**Keep:** The seven-business-day board slide: the original closing date kept as its own field, open requirements first, then the lender's package, CTC and CD with an owner on each, and a call to the lender that morning when there is no CTC at five business days. That is right, and I can run it Monday.
**Cut:** The three composite quote slides. They're labeled not real, so each one costs a slide and buys nothing. Keep one at most.

### Seat C: Agency-compliance rep at a title underwriter who audits issuing agents on ALTA Best Practices and strikes every claim that isn't sourced or isn't right.

Overall 5 · book the call: **no** · stopped reading at: finished

> This is more careful than most vendor decks that reach my desk: it labels its composite quotes and its invented math, gets Pillars 3, 5 and 7 right, and keeps wire callbacks with a person. But it averages the wire-callback control into a leak score, tells an agent to 'measure for two weeks, change nothing', and asks for an order export with only client names stripped, sent to a vendor nobody has vetted, so I wouldn't book it and I'd flag it if one of my agents did.

**Top fixes**

1. *Score your agency before you spend a dollar / Your first 30 days*: Take the wire-callback question out of the averaged Figures score and out of the 'measure two weeks, change nothing' plan. Any 0 or 1 on it is a fix-today item, with the procedure written into the file and the underwriter told if money moved without a callback. (As written, an agent with no callback procedure averages to 'a pattern' and is told to wait two weeks. That's an audit finding and a likely claim.)
2. *Precall line / What happens in the 20 minutes*: Name the exact fields (anonymized file ID, source type, opened and closed dates), and rule out names, property addresses, loan numbers and NPI. Say where the data is stored, who sees it and how deletion is confirmed in writing, and offer to complete the agent's vendor questionnaire before anything is sent, instead of 'ask us our data questions in writing'. (Pillar 3 requires oversight of any vendor that touches NPI. Asking the agent to write the questions puts the burden on the wrong side and reads as unprepared.)
3. *Opening @statement and the Leak 2 section subtitle*: Source or soften every 'usually': 'it is usually because information did not move' and 'It is usually the lender's package, not the closing table'. Open on a sourced referrer number instead. (Unsourced generalizations are the first thing I strike. Only one number in the whole deck carries a source.)
4. *40% @number slide*: Give the report title, publication date and link, and define what 'at least one email a month trying to change wire or payoff instructions' counted (attempts received, or attempts that got through). (One sponsored, self-selected survey carries the deck's whole evidentiary weight, and I can't check it from the slide as written.)
5. *Four leaks table and Leak 2 steps; the 'What your system can do' splits*: Write 'Certificate of Continued Occupancy (CCO)' and move it out of the commitment-requirements list. Keep payoff, discharge and judgments there. Name SoftPro, Qualia, RamQuest and ResWare in the split slides, with what each one actually does. (Getting an NJ term backwards in a deck aimed at NJ agents tells me the rest wasn't checked by someone who works files.)

**Wrong for my industry**

- "CCO (continued certificate of occupancy)" -> the NJ term is Certificate of Continued Occupancy. It is a municipal and contract item, not a title commitment requirement, yet Leak 2 step 2 lists it under 'open commitment requirements first (payoff, discharge, CCO, judgments)'.
- Scorecard: 'Under 0.8: measure for two weeks before you change anything', and 30-day plan: 'Weeks 1 and 2: measure... change nothing yet' -> wrong for wire verification. A missing callback procedure is a Best Practices failure you fix the same day, not a baseline you measure.
- Scorecard: 'Average each leak' -> the Figures leak averages the wire-callback question with the variance check, so a 0 on wire verification hides behind a 2 on variance and the agency reads 'a pattern' instead of an exposure.
- Leak 3 split: 'nobody checks your title lines on the lender's CD against your own quote' -> every agency I audit balances its CD with the lender before closing. The gap is documenting the reason for each moved line, not doing the check at all.
- Precall: 'Strip the client names first, we only need the dates' -> not an NPI scrub. Property addresses, file numbers and loan numbers still tie the export to consumers, and sending it to an unvetted vendor is a Pillar 3 vendor-oversight finding.
- Title says 'Title and Escrow', but the content is NJ attorney-state practice only (CCO, water and sewer readings, attorney copies). An escrow-state reader gets nothing on escrow instructions, demands or the escrow officer's workflow.
- 'We build the systems in this deck' -> the deck lays out procedures and controls, not systems. Nothing says what Auctus actually builds or runs.

**Missing**

- The title production systems by name (SoftPro, Qualia, RamQuest, ResWare) and what each can and can't do on each split slide. 'Your system' is generic.
- Where automation or AI stops: what the tool touches (a drafted status note a closer sends) and what it never touches (wire instructions, payoff figures, NPI).
- Pillar 2: a payoff shortage the agency absorbs is an escrow-account event. I expected three-way reconciliation and notice to the underwriter, not only 'price it as exposure'.
- Vendor vetting answers: insurance, a security summary, data retention, references. ALTA's own selection list puts reviews and references on it.
- Which Best Practices version the pillar numbers refer to, now that 5.0 is out.
- One real, sourced referrer number up front, such as responsiveness versus accuracy of title work, instead of an unsourced 'usually' opening.
- A full citation for the only statistic: report title, date and link.

**Keep:** The slide 'Wire instructions are escrow-loss risk, not a service issue': call back on every instruction and change, payoffs and seller proceeds included, at an independently verified number, log it on the file, a person does it and no tool does. Close behind it is the scorecard line tracking days to policy issued against the remittance window.
**Cut:** The four composite quote slides. They're labeled honestly, but invented quotes add four slides and no evidence. Use real sourced lines or drop them.


## wealth-advisory

### Seat A: Founder and CEO of a $1.4B AUM independent RIA with 9 advisers and 2 offices in NJ/NY

Overall 7 · book the call: **maybe** · stopped reading at: What the leaks cost you, from your own records. Attention drops at the ten-input table; I'd skim the invented example and jump to the close.

> This is the first vendor deck I've read that gets the Marketing Rule, books-and-records and the billing sample right, and the fee leak alone is worth handing to my CCO. But an unknown shop with no RIA client, no price range and no word on where my client data would sit gets forwarded to my COO, not twenty minutes of my own calendar this week.

**Top fixes**

1. *Who is asking, and what the 20 minutes are*: Add one line my CCO can file: what client data Auctus touches, where it is stored, named sub-processors, 72-hour breach notice under amended Reg S-P, and no model training on client data. Claim no attestation you don't hold. (It's my CCO's first question about any AI vendor, and the deck has just spent two slides telling me to vet outside parties.)
2. *Who is asking, and what the 20 minutes are*: Replace the bare 'no RIA case study' with the best proof you have: a before-and-after reply-time or NIGO number from any regulated client, or one reference COO. Add a price range for the fix-it-with-help path. (RIAs buy on trust transfer. Without a reference or a number, a careful deck still lands in my COO's inbox rather than on my calendar.)
3. *What the leaks cost you, from your own records*: Cut the table from ten inputs to the four I actually have (R, L, T, C) and move the introduction-conversion formula (P x W x 12 x M x D x A) to the playbook. (Ten blanks plus a formula line reads like homework, and two of the inputs (W, D) aren't tracked anywhere in my firm.)
4. *Close the gap between what was told and what was billed*: Quote the SEC's finding that fee percentages were entered by hand, add prepaid-fee refunds and proration to the four errors, and change 'AI flags the variance' to a rules check against the agreement, with AI only drafting the client note. (Billing is where my CCO wants reproducibility, not a model, and the SEC's own phrasing makes the leak undeniable.)
5. *Fix the introduction first*: Split step 2: web inquiries get an automated acknowledgment within minutes, and a CPA introduction gets a same-day call from the lead adviser, never an auto-reply. (CPA relationships are personal and are our top professional referral source. Automating the first touch to a CPA is the fastest way to lose the next introduction.)

**Wrong for my industry**

- Fix the introduction first, step 2: 'For a CPA or web inquiry, send an acknowledgment within minutes' -> a CPA introducing a mutual client expects a call from the lead adviser, not an automated acknowledgment. An auto-reply to a CPA reads like a marketing funnel and cheapens the relationship that sends us our best clients. Fine for a web inquiry, wrong for a CPA.
- Close the gap between what was told and what was billed, step 5: 'AI flags the variance' -> comparing an invoice to the signed fee schedule is a deterministic rules check my CCO needs to be able to reproduce. Putting AI on billing is exactly what makes a CCO nervous after the SEC's AI-washing cases.
- What the leaks cost you: 'D. Signing rate on time minus signing rate late, in points' -> no RIA tracks conversion split by response time, and at about a dozen introductions a month the sample can't resolve a 10-point gap. That input will be a guess, and it drives a headline number.
- What the leaks cost you: 'L. Households lost last year citing service' -> departing clients almost never cite service. They say they're consolidating or a family member has an adviser, so this tag is mostly the CCO's judgment call, and the deck should say so.

**Missing**

- Auctus's own Reg S-P answer: what client data you touch, where it sits, who sub-processes it, 72-hour breach notice, no model training on our data. The deck tells me to vet every outside party and then never vets itself.
- How it plugs in: does this run inside our Wealthbox or Redtail and Schwab Advisor Center, or is it one more tool and a migration? No line says 'no migration, no new portal.'
- Any proof at all: a pilot with before-and-after reply times from any regulated firm, or a reference. 'No RIA case study' is honest, but it leaves nothing in its place.
- A price range or engagement shape. A 9-adviser firm wants to know whether 'with help' means $5k or $50k before giving it 20 minutes.
- The SEC's own words that billing errors trace to fee percentages entered by hand into the billing system. That's the line that would make my COO nod.
- Prepaid fees not refunded at termination, and proration on mid-quarter funding or termination, in the billing test list. The SEC fee alert flagged both.
- Schwab's move to DocuSign-only for new accounts this month. It's the obvious timely hook for the NIGO leak.

**Keep:** The Leak 3 billing slides: Orion, Tamarac and Black Diamond bill from their own setup rather than the signed agreement, the fix is a quarterly invoice sample by team testing breakpoints, householding, excluded assets and valuation date, and it's framed as what the 206(4)-7 review should already be doing. I would forward that slide to my CCO today.
**Cut:** The ten-row cost table and its formula line. Shrink it to the four inputs a firm actually has and leave the rest to the playbook.

### Seat B: COO of a $1.4B AUM NJ/NY RIA who owns onboarding, transfers, the CRM and service requests

Overall 7 · book the call: **maybe** · stopped reading at: Three more rules that bite (skimmed the cost table, then read the invented example and the last slide)

> This is the first vendor deck I've seen that knows an ACATS reject from a non-ACATS rollover, and 'AI drafts it, a person sends it from an archived channel' is exactly what my CCO needs to hear. But my team already reads the Schwab NIGO report every morning, you have no RIA client, and nothing here says how your system gets custodian status into our CRM or what my CCO's Reg S-P vendor file would say about you, so the call looks like a cost calculation I can run myself from your own table.

**Top fixes**

1. *Who is asking, and what the 20 minutes are*: Add a two-line vendor answer for my CCO: what client data the system touches, where it sits, which AI provider sub-processes it, never trained on our data, 72-hour breach notice under amended Reg S-P, and no SOC 2 claim you don't hold. (Amended Reg S-P has applied to firms my size since June 2026. My CCO's first question about any AI vendor is the vendor file, and if the deck doesn't answer it, the call never gets onto my calendar.)
2. *Tell the client before they ask*: Say how status gets from Schwab, Fidelity or Pershing into the CRM task and the draft. Is it a custodian integration, a file feed, or Orion? Make clear the AI is reading data the firm already gets, not a screen someone retypes. (Drafting a one-sentence status takes my associate 30 seconds. The real cost is moving custodian data into the CRM, and the deck skips that step.)
3. *What the leaks cost you, from your own records*: Use the three precall numbers as inputs in the cost formulas (NIGO rate and transfers open past 10 days drive T, reply time drives W). Cut the table to the inputs I can actually pull, and move D and M to the playbook. (You ask for three numbers and promise a cost 'on your numbers', but none of the three appears in the math. That makes me doubt the call output is real.)
4. *Leak 1 / Fix the introduction first*: Lead Leak 1 with the existing client's service request sitting in the shared inbox. Keep the CPA introduction as a second case. (At my firm CPA intros don't sit, but client requests do. Leading with the version I recognize keeps me past slide 3.)
5. *Three kinds of transfer, three different clocks*: Add one line on Schwab's DocuSign-only new-account switch (2026-11-02) and what it does to first-pass NIGO and time to funded. (It's the onboarding change my team is living with this month. Naming it shows you're current and not working from a generic RIA template.)

**Wrong for my industry**

- Leak 1, 'A CPA's introduction waits two days. It sits in the shared inbox' -> CPA introductions come to the adviser directly by phone or email, and advisers jump on them the same day because they're the best leads we get. What actually sits in the shared service inbox is an existing client's request: an RMD question, a distribution, an address change. Opening with the CPA case reads like a guess about my firm.
- 'FINRA Rule 11870 binds your custodian, and you too if you are a dual registrant' -> the rule binds the receiving and carrying member firms. For accounts custodied at Schwab or Fidelity, having a BD affiliate doesn't put the ACATS clock on my firm. The line is muddled.
- Cost table, 'D. Signing rate on time minus signing rate late, in points | CRM' -> no Redtail, Wealthbox or Salesforce setup I've run tracks signing rate by response time. That number is an assumption, and the deck shouldn't say it's in a record I own.
- Leak 2 step 3, 'Each morning, read the NIGO and pending-transfer report' -> presented as a fix, but any custodial ops team at my size already does this every day. It's the baseline, not the leak. The leak is the chasing after that: hold times, re-papering, re-keying status.

**Missing**

- Schwab's switch to DocuSign-only new-account paperwork on 2026-11-02, the onboarding change on my desk right now
- How custodian status actually reaches our CRM: an Advisor Center or Wealthscape integration, an Orion feed, or a person copying it across
- Auctus's own Reg S-P answer: data touched, where stored, sub-processors including the model provider, no training, 72-hour breach notice
- Any reference at all, even outside RIAs, and how many people would build and support this
- A ballpark of what a fix costs, or how an engagement is structured after the call
- The SEC's 'fee percentages manually entered' finding, the line that would make me pull an invoice sample today
- How the three precall numbers turn into a dollar cost, since reply time, NIGO rate and open transfers aren't inputs to any of the cost formulas

**Keep:** Leak 2: open transfers split into ACATS in good order, rejects and non-ACATS with the 11870 clock, plus the wire-callback and address-change-then-money-request red-flag lines. That's an operations person talking, and it's why I trusted the rest.
**Cut:** 'Three more rules that bite'. Fold the Reg S-P and Form ADV/CRS line into the records slide and leave the testimonial and endorsement citations to the playbook, since Leak 1 step 5 already covers the CPA endorsement point.

### Seat C: Chief compliance officer at a $3B SEC-registered RIA who reads every vendor document for Marketing Rule and Reg S-P problems before the COO is allowed to take a call.

Overall 6 · book the call: **no** · stopped reading at: What the leaks cost you, from your own records

> This is the cleanest vendor deck I have read on the Marketing Rule and books and records: the 204-2(a)(7) and (a)(11) cites are right, the CPA endorsement and paragraph (b) line is right, and it admits its premise is unmeasured and it has no RIA case study. But it puts AI in the middle of every client message and never says which model, where our data sits, who sub-processes it or whether they will sign a 72-hour breach notice, so I will forward it to the COO marked 'cleared to read, not cleared to engage' and I am not booking an ops call myself.

**Top fixes**

1. *Who is asking, and what the 20 minutes are*: Add one vendor line for the CCO: the AI provider and model, where data sits, named sub-processors, no training on client data, deletion on request, a 72-hour breach notice written into the contract, and a plain statement of whether you hold a SOC 2. (I cannot clear an AI vendor without those six facts, and the deck already cites 248.30(a)(5) for everyone else. Answer it for yourself and the COO's call gets cleared before it is booked instead of stalled after.)
2. *Who is asking, and what the 20 minutes are*: Say who touches our numbers and what RIA operations experience sits behind the firm, and offer one reference I can call. Keep the honest 'no RIA case study' line. (Unknown founder plus no case study plus AI in every client message is three strikes for a CCO. One named reference turns it into one strike.)
3. *Close the gap between what was told and what was billed*: Add prepaid-fee refunds at termination and pro-rating of new accounts and flows to the error list, and quote the SEC's 'fee percentages manually entered' finding on the 130-exams slide. (Billing is where my exam risk lives. Use the SEC's exact words and I run the test this quarter whether or not I call you, and that is the part that makes me want to talk.)
4. *Treat every one of these messages as a firm record*: Add one line on how your system writes every AI-drafted message and its human approval into the firm's archive, and name the archive tools you integrate with. (The deck tells me to send only from archived channels but never says your own system does. The exam question is 'show me the record and who approved it', and the deck stops short of answering it.)
5. *Three kinds of transfer, three different clocks*: Change the 11870 line to 'binds the carrying and receiving FINRA members, including your BD affiliate if it is one of them', and on the cost slide source L from termination letters and client service notes, not the complaint log. (Two loose statements in an otherwise precise deck are what a CCO remembers. Fix them and nothing in the deck reads as a guess.)

**Wrong for my industry**

- "FINRA Rule 11870 binds your custodian, and you too if you are a dual registrant" -> 11870 binds the FINRA member firms that carry and receive the account. Being dually registered does not put my RIA on that clock; only a BD affiliate that is itself the carrying or receiving member is. One loose cite makes me re-check the others.
- "L. Households lost last year citing service | Complaint tags, exit calls" and "the CCO tags the complaint log" -> most service-driven departures never produce a written complaint, so the complaint log undercounts L badly. Exit reasons live in termination letters and client service notes, and tagging them is client service's job, not compliance's.
- "A CPA's referral is an endorsement [(e)(5)]" -> only when the CPA is not a current client. A CPA who is also our client is giving a testimonial under (e)(17). An unpaid one-to-one referral we never adopt or distribute is not an advertisement at all, which the steps slide gets right and the rules slide blurs.
- "Test at least these four errors: breakpoints, householding, excluded or cash assets, valuation date" -> leaves out prepaid fees not refunded at termination and pro-rating of new accounts and flows, both called out in the same November 2021 SEC alert the deck cites.
- "Put a plain summary on top of each report: what changed, why, what next" -> 'what next' on a performance report is forward-looking and drifts into advice, and if that report is ever shown to a prospect it becomes an advertisement subject to the performance presentation requirements. The template needs compliance review before any AI drafts into it, not after.

**Missing**

- A vendor data line for Auctus itself: which AI provider and model drafts the messages, where client data is stored, named sub-processors, no training on our data, retention and deletion, and a contractual 72-hour breach notice under amended Reg S-P 248.30(a)(5). The deck cites the rule for everyone except itself.
- Whether Auctus holds a SOC 2 or any attestation, said plainly either way, and whether it will complete our vendor due diligence questionnaire.
- How AI-drafted text gets into our archive (Smarsh, Global Relay, or the CRM's own capture) and how our human-in-the-loop sign-off is documented for an exam. That is what the SEC will ask me.
- Who is behind Auctus: team size, anyone with RIA operations or compliance experience, and one reference I can call even if it is not an RIA.
- The custody rule cite for the compare-your-statements legend, 206(4)-2(a)(2). 'Ask your CCO' is fine, but give me the rule.
- The SEC's own words on the cause of fee errors, 'fee percentages manually entered', which is the line that would make me run the billing test this quarter.

**Keep:** The 'Treat every one of these messages as a firm record' slide, together with the rule that a person sends from an archived channel and compliance approves the template once and then samples it. It is the first vendor deck I have read that puts the off-channel and advertisement-recordkeeping risk ahead of the pitch.
**Cut:** The ten-input 'What the leaks cost you' table. It is a worksheet, not a slide. Keep the three precall numbers and the invented example and move the rest to the playbook.

