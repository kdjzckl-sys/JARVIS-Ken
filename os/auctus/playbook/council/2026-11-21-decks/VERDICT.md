# Reader council verdict, 2026-11-21-decks

Three isolated reader seats per playbook (decision-maker, operator, skeptic), each graded alone against RUBRIC.md. Medians by code. Every fix below is the seat's own words.

| Playbook | Seats | Overall (median) | Book the call (yes/maybe/no) | relevance | accuracy | usefulness | credibility | clarity | length | design_structure | pull_to_call |
|---|---|---|---|---|---|---|---|---|---|---|---|
| accounting-firms | 3 | 6 | 0/2/1 | 7 | 6 | 7 | 6 | 7 | 7 | 8 | 4 |
| at-scale | 3 | 6 | 0/3/0 | 6 | 6 | 6 | 6 | 8 | 7 | 7 | 5 |
| construction | 3 | 6 | 0/2/1 | 6 | 6 | 7 | 6 | 7 | 7 | 7 | 4 |
| distribution | 3 | 7 | 0/3/0 | 8 | 7 | 8 | 6 | 8 | 7 | 7 | 5 |
| home-services | 3 | 6 | 0/2/0 | 7 | 7 | 7 | 7 | 8 | 7 | 8 | 5 |
| law-firms | 3 | 6 | 0/3/0 | 7 | 6 | 7 | 6 | 7 | 7 | 7 | 4 |
| property-management | 3 | 6 | 0/3/0 | 7 | 6 | 7 | 6 | 7 | 7 | 7 | 5 |
| real-estate | 3 | 7 | 0/2/1 | 8 | 7 | 8 | 6 | 8 | 6 | 8 | 5 |
| title-escrow | 3 | 6 | 0/2/1 | 8 | 6 | 7 | 6 | 8 | 8 | 7 | 5 |
| wealth-advisory | 3 | 7 | 0/3/0 | 8 | 7 | 7 | 7 | 8 | 7 | 7 | 5 |

## accounting-firms

### Seat A: Managing partner of a 55-person NJ accounting firm (tax, audit, advisory), six weeks out from busy season.

Overall 6 · book the call: **maybe** · stopped reading at: What Leak 1 costs, on your numbers. Attention drops at the $14,175 example and I skim to the call.

> The Leak 2 slides are the first vendor material I've seen that knows what an unsigned 8879 and an unfunded extension do to a client relationship, and the honest labels on every vendor claim and composite earned some trust. But it reads like it was built for a small TaxDome shop, gets the realization benchmark wrong, and the call is a Google-review sort that cannot see my audit and advisory clients, so I would forward the scorecard to my COO and probably not book before busy season.

**Top fixes**

1. *What Leak 1 costs, on your numbers (and the invented example slide)*: Move the cost math to Leak 3: firm revenue x the realization gap between your best and worst partner, plus write-downs coded as scope. Keep the honest 'invented example' label. (A $14,175 upper bound tells a $9M firm this is rounding error. Realization is where I would feel it, and it is the slide I would forward.)
2. *The free 20-minute call*: For CPA firms, replace the Google-review sort with something that covers business clients, such as a one-page WIP and write-down export, or last season's extension and unsigned-8879 log. Make clear what 'send your office list' means. (My audit and advisory clients do not review us on Google, so the diagnostic would describe the smallest part of my firm.)
3. *A hallway yes never changes the engagement letter*: Delete 'No published benchmark for realization'. Cite the Rosenberg or AICPA PCPS MAP survey range, then say the spread between partners tells you more. (It is factually wrong, and any managing partner will catch it and discount everything after it.)
4. *Your system sends the letter. It does not decide who you take.*: Name the systems a 20 to 150 person firm actually runs (CCH Axcess, Practice CS/XCM, Ignition/Anchor, Caseware/Suralink) and tie the acceptance step to SQMS No. 1 acceptance and continuance. (Then it is about my firm and my new QM obligations, not a five-person TaxDome shop.)
5. *Fix Leak 4 in this order*: Mark each step as either automated off a workflow stage change or a staff task, and give a minutes-per-return estimate for the staff ones. Add the NJ-630 80 percent rule to the Leak 2 extension note. (In March I will not add any step I cannot see the staff cost of, and the NJ detail would show me this was written for a NJ firm.)

**Wrong for my industry**

- "No published benchmark for realization" -> wrong. The Rosenberg MAP Survey and the AICPA PCPS/TSCPA MAP survey publish realization every year, and every managing partner knows where he sits against it. This one line tells me the author has not sat in a partner meeting.
- "What Karbon, Canopy and TaxDome do" -> a 55-person firm with an attest practice runs CCH Axcess or Thomson Reuters Practice CS/XCM for workflow, Caseware and Suralink on audit, and Ignition or Anchor for proposals and engagement letters. Canopy and TaxDome read as small-firm tools.
- "Write down the acceptance step, with partner sign-off and the independence check for attest clients" -> this is already required acceptance and continuance under SQMS No. 1, which we just implemented. Presenting it as a new idea, without naming the standard, undercuts the author.
- "Counsel has read the return-information consent rules" -> it is IRC 7216 and the Rev. Proc. 2013-14 consent format. We handle it with our own consent forms, not outside counsel. Name it the way we name it.
- "A written security plan exists" -> it is the WISP, and it is mandatory (FTC Safeguards Rule, IRS Pub 5708, attested at PTIN renewal). "Exists" makes a legal requirement sound optional.
- "the difference is written off at the year-end partner meeting" -> write-downs happen at monthly WIP and billing review. Your own next slide says "decided at billing", so the deck contradicts itself.
- "Before the call, we sort your public Google reviews into the four leaks" -> audit and advisory clients do not post Google reviews. Our 20 to 30 reviews come from 1040 clients, so the diagnostic misses most of our fee base.

**Missing**

- Staff capacity. My real constraint is people. Five status touches per return across a few thousand returns in March only works if the workflow stage change sends them automatically, and the deck never says which steps are automation and which are staff hours.
- A cost slide for Leak 3. On roughly $9M of revenue, one point of realization is about $90k. That is the number that would make me pick up the phone, not $14,175 on inquiries.
- NJ specifics: an NJ-630 extension only holds if 80 percent of the NJ tax is paid by the original due date. That is the exact payment trap Leak 2 describes, and it is missing.
- Audit terminology: the PBC list, and tools like Suralink that already give clients a request list they can see.
- Remote 8879 signatures and the KBA identity check under Pub 1345, which is where unsigned 8879s actually stall.
- Client losses at partner retirement and after PE roll-up deals. That is where firms like mine are losing relationships right now.
- Any source for the opening claim that clients leave over silence rather than the work, and any sign that the author has done this for a CPA firm before.

**Keep:** The Leak 2 fix: every extension goes out with a note on what is still owed and who to call, the third reminder comes from a person, and unsigned 8879s are reviewed weekly with a name against each one. I could hand that to my tax director on Monday.
**Cut:** The three composite-quote slides. Labeled as not real, they add nothing I do not already hear from clients. Cut them to one, or replace them with a single sourced line.

### Seat B: COO and director of operations at a 55-person NJ CPA firm; runs the client portal, the tax-season workflow and billing.

Overall 6 · book the call: **maybe** · stopped reading at: Finished, but attention dropped at the $14,175 invented example. The 30-day plan and the call slide after it got a skim.

> This is the first vendor deck I've read that knows what an unsigned 8879 is. I could put the Leak 2 and Leak 3 steps into our practice system before the year-end write-off meeting. But the cost slide prices the smallest leak at $14k for a firm built like a ten-person shop, it says no realization benchmark exists when I quote Rosenberg every December, and it offers to read my Google reviews, which is not where my clients complain.

**Top fixes**

1. *What Leak 1 costs, on your numbers / Invented example*: Cost Leak 3 instead of Leak 1, or add it: annual fees x the realization gap between your best partner and your average. Run the example on a 50-person, $9M firm, where one point is about $90k. (A $14k upper bound tells a COO at my size to skip the call. A realization number in the high five figures gets the managing partner to put it on the agenda.)
2. *A hallway yes never changes the engagement letter*: Replace 'No published benchmark for realization' with the Rosenberg or AICPA MAP realization figure and its source. Then say the partner-to-partner spread is the number to act on. (I know those surveys exist. One false line in my billing lane makes me doubt the IRS and 8879 slides that are actually right.)
3. *The free 20-minute call*: Swap the Google-review sort for a read of data I already have: a SafeSend unsigned-8879 aging export, a write-down report by partner, or six months of the inquiry log. Also say what an 'office list' is. (I'd send a WIP or 8879 export for a straight answer. I won't book 20 minutes in late November so someone can read the 30 reviews we have.)
4. *Your system sends the letter. It does not decide who you take.*: Name the mid-size stack next to Karbon: CCH Axcess or UltraTax/Practice CS, SafeSend, Ignition or Anchor, Suralink. Drop Canopy and TaxDome, or move them to a footnote. (The tool names are how I can tell in three seconds whether this was written for a firm my size.)
5. *Fix Leak 2 in this order*: Make the 8879 review daily for the final two weeks before each deadline. Add one line to the extension note template on the NJ-630 80%-paid rule, or the client's state equivalent. (It turns a federal-generic slide into one my NJ preparers would print and pin up before February.)

**Wrong for my industry**

- "No published benchmark for realization" (Leak 3) -> Wrong. The Rosenberg MAP Survey and the AICPA PCPS / TSCPA National MAP Survey publish realization every year, and partners quote them at the write-off meeting. The spread between partners is the more useful number, but saying no benchmark exists costs the deck its credibility in my own lane.
- "What Karbon, Canopy and TaxDome do" -> Canopy and TaxDome are small-firm stacks. At 55 people we run CCH Axcess or UltraTax with Practice CS, SafeSend for 8879s and return delivery, Ignition or Anchor for proposals and engagement letters, and Suralink for audit PBC lists. Karbon fits; the other two tell me the deck was written for a smaller firm.
- "60 inquiries, 15 answered late, 30 percent convert at a $9,000 fee... $14,175" -> This is sized for a sole practitioner or a ten-person shop. We get several hundred inquiries a year on roughly $8-10M of revenue, so $14k reads as a rounding error and tells me the leak isn't worth a meeting.
- "Before the call, we sort your public Google reviews into the four leaks" -> CPA firms have thin review profiles, mostly five stars from friends of partners. Clients who leave over a silence don't post a review; they just don't return the organizer in January. Reviews are a weak signal for this industry.
- "Review unsigned 8879s weekly in season" -> That's the January-March cadence. In the last two weeks before April 15 and October 15 it has to be daily, or the returns miss transmission.
- "An extension to file does not give you more time to pay" -> This is the federal rule only. A New Jersey client also needs the NJ-630 point: the state extension is valid only if 80% of the liability is paid by the original due date. A NJ firm's extension note that leaves this out is incomplete.

**Missing**

- Cost math for Leak 3. Realization is where the money is at my size: one point of realization on about $9M is about $90k a year, far more than an unanswered inquiry costs.
- SQMS No. 1. The acceptance and continuance step in Leak 1 is a quality-management response, and our first annual QM evaluation is due by December 15. That's a hook sitting on my desk right now, and the deck never names it.
- Collections. A fee that moved shows up as aged AR and slow pay, not only as a write-down. There's nothing on retainers, card on file, or holding the return until the invoice is paid.
- The January price increase. The most common 'fee that moved without a call' is the annual increase letter, not scope creep on a rental property.
- Busy-season capacity as the root cause. In March, who actually makes the 80-percent budget call and the third-reminder call when every manager is in review?
- IRC 7216 named by name, and the IRS Pub 4557 / FTC Safeguards WISP requirement named on the 'Before you automate anything' slide. Those are the terms my IT provider and our risk partner use.
- A source for the opening claim that clients leave over a silence rather than over the work, or any retention number at all.
- Some idea of what the help actually looks like, since it comes from an AI firm. The deck stays so neutral that I can't tell what they would build for me.

**Keep:** Fix Leak 2. The first reminder comes from software and the third from a person, and the unsigned 8879s get reviewed with a name against each one. That's exactly where our season breaks, and I could assign it Monday.
**Cut:** Two of the three composite quote slides. They're labelled as invented, so they prove nothing and add three slides. Keep one, or replace them with a single real number.

### Seat C: Senior tax partner at a 40-person CPA firm who hates tech pitches, reading this in late November with busy season eight weeks out.

Overall 6 · book the call: **no** · stopped reading at: What Leak 1 costs, on your numbers

> Leak 3 is real money, and coding write-downs by reason is something I'd hand our firm administrator on Monday. But the deck only puts a number on the leak worth $14k, it tells me there is no realization benchmark when I read the MAP survey every year, and a call built on sorting my twenty Google reviews is a tech pitch I don't have time for before January.

**Top fixes**

1. *What Leak 1 costs, on your numbers*: Make the worked example Leak 3: fixed-fee overruns and write-downs as a share of revenue, from the firm's own WIP report. Keep Leak 1 as a one-line aside. (A $14,175 upper bound tells a partner the whole thing isn't worth an hour. I bill that in a week in March. The write-down number is the one that makes me pick up the phone.)
2. *A hallway yes never changes the engagement letter*: Cut 'No published benchmark for realization.' Cite the realization ranges from the Rosenberg MAP or AICPA PCPS MAP survey, then say the spread between partners is where the leak shows. (It's a factual error on the one metric every partner tracks, and it undercuts the credibility the honest labeling earned.)
3. *Your system sends the letter. It does not decide who you take.*: Say the firm already documents acceptance and independence for peer review, and make the leak the unanswered inquiry and the unsigned letter. Name the stack a mid-size firm runs: CCH Axcess / UltraTax / Lacerte, SafeSend, SurePrep, Suralink, alongside Karbon. (A partner who reads that 'nobody checks independence' decides the author doesn't know the profession and skims the rest.)
4. *The free 20-minute call*: Replace the Google-review sort with something a CPA firm actually has: last year's list of clients who didn't re-engage, or the write-down report. Explain 'office list.' Offer a slot after April 15 and say plainly whether there's software to buy. (I have twenty reviews and no time until May. The current offer reads like a restaurant marketing pitch at the worst possible time of year.)
5. *Fix Leak 1 in this order*: Add an in-season rule: during February to April, a fast, named 'not this season, here's who can help, call us in May' counts as a good reply. Separate capacity triage from leaks, and name Section 7216 and the WISP on 'Before you automate anything.' (It shows you understand the capacity squeeze and our compliance vocabulary, which is what would earn the right to pitch anything to a tax partner.)

**Wrong for my industry**

- 'No published benchmark for realization' -> Wrong. The Rosenberg MAP Survey and the AICPA PCPS / state society MAP surveys publish realization every year, and every partner knows where they sit against them. One false line on the metric I know best and I stop trusting the rest.
- 'Nobody checks independence for an attest client first' / 'Write down the acceptance step' -> Any firm with an A&A practice already documents acceptance, continuance and independence under quality management (SQMS No. 1) and peer review. The software doesn't do it, the firm does. As written, it reads like you've never sat through a peer review.
- 'What Karbon, Canopy and TaxDome do' -> Those are small-firm tools. At 40 people we're more likely on CCH Axcess, UltraTax or Lacerte for prep, SafeSend for 8879s and delivery, SurePrep for intake, and Suralink for audit PBC lists. Chasing 8879s is SafeSend's whole job, and the deck never mentions it.
- 'the difference is written off at the year-end partner meeting' vs 'The write-down is decided at billing' -> These two slides contradict each other. Write-downs get decided at WIP and billing review, monthly or when the engagement closes, not only at year end.
- 'Counsel has read the return-information consent rules' / 'A written security plan exists' -> Call them what we call them: Section 7216 consent and the WISP (FTC Safeguards Rule, IRS Pub 4557 and 5708). Paraphrasing them sounds like an outsider.
- 'They extend, and the client is left guessing about the payment' -> Overstated. Most firms calculate the extension payment and send vouchers with the 4868 or 7004. The real gap is the client who never sent the numbers in time for us to calculate it, plus state estimates.
- 'Before the call, we sort your public Google reviews into the four leaks' -> A CPA firm has a handful of reviews, mostly from friendly clients. An unhappy business client doesn't post a review. They just don't sign the engagement letter in May. A review-based diagnostic fits a restaurant, not my firm.
- Leak 1 treats every slow reply as a leak -> From February to April we turn away or defer new individual returns on purpose. A slow reply in season is often capacity triage, not a mistake.

**Missing**

- Capacity and staffing, the biggest problem in the profession. In season, every one of these leaks is a capacity problem first.
- A cost for Leak 3. Write-downs on fixed-fee work at a firm doing $6-8M are six figures, and that's the number that would make me read twice.
- Retention numbers: what share of clients a firm like mine loses a year, and how you'd know which ones left over a silence and which over price.
- Anything on tax-software status reports or SafeSend. That's where 8879 and e-file status already live.
- Who is sending this and what they've done for a firm my size. No case, no proof, no name.
- What 'send your office list' means. I have no idea what you want from me.
- What 'with help' costs, roughly, so I know whether this is a $5k or a $50k conversation.

**Keep:** Fix Leak 3: a budget set the day the letter is signed, an alert at 80 percent with the partner calling the client within a week, scope approved by email reply before the work, and write-downs reviewed monthly with a reason code (scope, error, estimate, client delay). That's the slide I'd forward to our firm administrator.
**Cut:** The three composite 'quote' slides. Invented quotes labeled as invented are honest, but they add no evidence and cost three slides. Keep one at most, or replace them with a real retention or realization figure.


## at-scale

### Seat A: CEO of a 30-location residential HVAC and plumbing company, about $120M revenue, PE-backed, NJ/NY/PA.

Overall 6 · book the call: **maybe** · stopped reading at: Leak 4: Nobody explained (skimmed the third composite quote slide, picked back up at the scorecard and finished)

> It's honest, and the roll-up point is right: the texting and reminder rules exist in our field-service software but are on at a few branches and off at the rest, and we still run more than one price book from acquisitions. But HIPAA, clinics and an invented 40-location example tell me this was written for every industry at once, and nothing in it speaks EBITDA to my sponsor, so I'd forward the free review sort to my VP of customer experience before I'd take the call myself.

**Top fixes**

1. *Fix the missed call with a fast text and one named owner (and every 'where your industry allows' hedge)*: Cut HIPAA and the clinic lines and write a home-services version: name the field-service platform, call center, booking rate, abandon rate, price book, change orders and peak days. (The HIPAA line is where I stopped believing this was written about my business.)
2. *Invented example statement slide ($1,224,000 / $428,400)*: Define 'its better rate' (answer rate? booking rate?) and redo the example at my scale in EBITDA, then times a typical sponsor exit multiple. Better yet, swap in one real anonymized client. (An invented number with an undefined rate doesn't move me, and EBITDA at exit is the only thing my operating partner reads.)
3. *Leak 1 / the 21x number slide*: Replace the 2007 B2B stat with abandon rate and booking rate by branch, broken out for peak-weather days. (My emergency callers are gone in minutes, not 30. The number I lose sleep over is abandon rate on the first 95-degree day, and I can pull it this week.)
4. *Spend the first 30 days measuring and naming owners*: Change 'best as control' to matched branches (similar size, market and season) or a staggered rollout, and define what 'the review sheet' is. (A pilot that compares the worst branches to the best can't attribute anything, and my sponsor's operating team would kill it on sight.)
5. *The free 20-minute call gives you a first view*: Add one line on who runs the call and one real home-services proof point, and say what happens after the 20 minutes. (I get pitched by AI and call-center vendors every week. The free review sort is a good hook, but with no proof I hand it down instead of booking it.)

**Wrong for my industry**

- "Check the Telephone Consumer Protection Act and HIPAA with counsel" -> HIPAA has nothing to do with HVAC or plumbing. TCPA is right for texting, but the HIPAA mention tells me this is a generic multi-industry deck.
- "Clinics start with scheduling" (30-day plan) -> clinic language in a deck aimed at me; it reads as copy-paste.
- "Pilot missed calls at the worst ten locations, best as control" -> your best branches are not a control for your worst ones; different markets, managers and demand. My operating partner would throw out any result. Use matched branches or a staggered rollout.
- "21x higher odds of qualifying a lead called in 5 minutes, not 30" -> this is a B2B web-lead number. A homeowner with no heat or a burst pipe doesn't wait 5 or 30 minutes to be 'qualified'; they call the next company on Google in 2. The measures that matter in my business are abandon rate and booking rate, and they spike on peak weather days.
- "Draft it from the tech's notes and photos, and have the office check it" -> at 30 branches we close thousands of jobs a week. Office review of every summary is a headcount line, not a fix; it needs exception-based review.
- "Leak 1 costs M x C x J" with J as average revenue per job -> one blended ticket mixes a few-hundred-dollar service call with a five-figure system replacement. Missed calls skew to demand service, so the math needs the service ticket plus the downstream replacement conversion, or it misstates the leak either way.

**Missing**

- My actual systems by name: a field-service platform like ServiceTitan, a central call center or answering service, the review tool we already pay for.
- Seasonality. The missed-call leak in HVAC is concentrated in the first heat wave and the first cold snap; a monthly average hides it.
- EBITDA and exit-multiple translation. Recovered profit times the multiple is the number my board and sponsor act on.
- NJ, NY and PA home-improvement contract rules named specifically (written contracts, written change orders, cancellation rights, contractor registration on the paperwork) instead of 'many states, check each one.'
- Maintenance agreements / memberships, which is where the post-job follow-up actually pays off in my business.
- Callbacks and first-time fix rate. Some of my worst reviews ARE about the work, and the deck waves that away on slide one.
- Any real proof: one home-services client, even anonymized with real numbers, or who is behind the deck and why I should trust them.

**Keep:** The roll-up insight: 'Your tools already do part of this... the rule is off, or set at one location' together with 'Automation multiplies a process that exists in 40 versions' and 'one price book and one approval rule across locations.' That is exactly what acquired branches look like, and it's the line I'd forward to my COO.
**Cut:** The three composite quote slides. They're labeled 'not real reviews,' so they prove nothing; cut them, or replace them with my own Google reviews, which is what the call promises anyway.

### Seat B: COO of a 14-clinic outpatient physical therapy group, about $60M revenue, who owns the front desks and scheduling.

Overall 5 · book the call: **maybe** · stopped reading at: Leak 3 (The price changed). The '$4,200 quote' told me this was written for home services, and I skimmed from there to the scorecard.

> The multi-site bones are right: missed calls counted by location, rules set at one site and not the others, alerts going to whoever is out, one named owner per leak. That is exactly how my 14 front desks drift apart. But nearly every example comes from a plumber's truck (arrival windows, quotes, change orders), while my real leaks are no-shows, referral faxes nobody works and surprise patient balances. I'd take the free review read, but nothing here shows me you know a PT clinic.

**Top fixes**

1. *Leak 2 / Nobody showed up on time*: Add the clinic version: patient no-shows and late cancels. Remind with confirm and reschedule, run a same-day waitlist by clinic, and add a no-show cost line to the worksheet. Cut the tech-ETA steps down to one line for field services. (For a PT group, empty slots are the biggest leak. A deck that frames Leak 2 as the provider being late reads as written for someone else.)
2. *Leak 3 / The price changed (and the FTC note)*: Pair the quote example with the healthcare version: benefits and auth verified, plus a patient-responsibility estimate before visit 1, and a Good Faith Estimate for self-pay. Drop the Cooling-Off slide when the reader is a clinic. (Surprise patient balances drive our one-star reviews and our write-offs, but nobody in my building writes a quote.)
3. *Fill this in once per location, then add it up*: For clinics, define J as the value of a new-patient episode (visits per plan of care x revenue per visit). Add a no-show line next to Leak 1 and Leak 3. (I can fill this in by Friday, but as written it gives me a number too small to bring to my CEO.)
4. *The free 20-minute call gives you a first view*: Say who is on the call and give one anonymized result. State that the review read uses public data only, and that a BAA comes before any PHI. (I won't send my location list to an unnamed 'we' with no track record, and Compliance will ask about PHI first.)
5. *Invented example statement (40-location group, $1,224,000)*: Show the arithmetic per location and define 'better rate': answer rate, booking rate, or both. Add a second example sized like a 14-location clinic group. (An unexplained seven-figure number on an invented margin reads like a pitch, and I can't map it onto my business.)

**Wrong for my industry**

- Leak 2 'Nobody showed up on time' / 'Window was 8 to 12. Nobody came.' / 'on my way text with an ETA' / 'two-tap running late for techs' -> patients come to us. In outpatient PT, Leak 2 is the patient who no-shows or cancels late, plus a therapist running 15 minutes behind in the waiting room. A tech missing an arrival window isn't our problem.
- Leak 3 'Quoted $4,200, invoiced $5,800' / 'Hold the work until the new price is approved' / 'one price book' -> nobody at my front desk quotes a price and then changes it mid-job. The payer sets our price surprise: deductible, coinsurance, a visit cap, a denied or expired authorization. The fix is to verify benefits and give a patient-responsibility estimate before visit 1. A change order doesn't fit.
- 'The FTC Cooling-Off Rule can apply' -> the slide itself admits it doesn't reach a clinic visit. The rule that does apply to us is the No Surprises Act Good Faith Estimate for uninsured and self-pay patients, and it isn't mentioned.
- Leak 4 step 2 'Draft it from the tech's notes and photos, and have the office check it' -> our notes are clinical documentation and PHI in the EMR. The therapist signs off on a visit summary, not the office, and it has to go out over a HIPAA-safe channel. And for us, 'what is next' means the home exercise program and the next visit in the plan of care.
- Worksheet 'Average revenue per job or visit (J)' used in M x C x J -> a missed new-patient call loses a whole plan of care, which is several visits, not one. If I enter per-visit revenue, I undercount Leak 1 badly and show my CEO a number that is far too small.
- Scorecard 'Is every quote approved in writing before the work starts?' and 'invoice beats the approved quote' -> neither applies to a PT clinic, so two of my eight answers are meaningless. The clinic version is: are benefits and auth verified, and is the patient's share explained, before the first visit?
- Vocabulary throughout ('customer and job records', 'techs', 'dispatch', 'price book') -> we say patients, visits, plan of care, front desk, EMR and practice management. The language tells me the deck was written for someone else.

**Missing**

- No-show and late-cancel rate by clinic and what it costs (empty slots x revenue per visit). For outpatient PT this is the biggest dollar leak, and the worksheet has no line for it.
- Physician referral intake: faxed and e-faxed referrals sitting unworked in an inbox. That is our version of 'the form sat in a queue'.
- Benefits verification, prior authorization and patient-responsibility estimates as the clinic version of Leak 3.
- Plan-of-care drop-off: patients who quit after visit three or four because nobody explained why the rest matter. That is the PT form of 'Nobody explained'.
- Named systems. 'Your tools already do part of this' never says which tools: the phone platform, or the EMR/PM scheduler with built-in reminders and waitlists.
- Any proof of who 'we' are: a name, a team, or one real result, even anonymized.
- The arithmetic behind the invented $1,224,000, and what 'its better rate' actually means.
- A HIPAA stance for working with a clinic group: whether a BAA is in place before any PHI changes hands.
- A clinic path through the deck. 'Clinics start with scheduling' is the only line written for me.

**Keep:** The 'Your tools already do part of this' split. 'The rule is off, or set at one location. Alerts go to someone who is out. Replies sit in a queue with no clock.' That is exactly how a 14-site front desk operation fails, and it sent me to check our phone settings clinic by clinic.
**Cut:** The FTC Cooling-Off Rule note. By its own wording it doesn't apply to a clinic visit, and it costs a full slide.

### Seat C: Operating partner at a middle-market PE firm who gets three vendor decks a week and opens each one looking for a reason to delete it.

Overall 6 · book the call: **maybe** · stopped reading at: Leak 3 quote slide (the second 'Composites written to show the pattern' disclaimer). I skimmed from there to the scorecard and worksheet, then re-engaged.

> It's honest, and the per-location worksheet is something I could send a portco COO tomorrow, but every proof point is a composite, an invented example or a 2007 stat, and none of it is in EBITDA or EV terms. I'd pass it to the COO of my worst-reviewed platform and let them take the 20 minutes. I won't take it myself until you show me one real multi-site before-and-after.

**Top fixes**

1. *Invented example statement slide*: Replace it with a worked example where every number comes from the worksheet letters (e.g. M = 60, C = 40%, J = $425 gives $10,200 a month per location; x10 locations x12 months = $1,224,000). Define 'better rate', apply K, then add one line on EV at a stated multiple minus implementation cost. (I can't reproduce $1,224,000 from what's on the slide, and I underwrite in EBITDA and EV, not revenue.)
2. *Leak 2, 3 and 4 quote slides*: Swap the composites for real public review excerpts with the business name removed and the star rating and date kept. If you can't, cut the three quote slides and fold one line into each section divider. (You promise to read my reviews before the call. Show me you can do it on someone's real ones. Made-up quotes in a vendor deck are my first reason to delete it.)
3. *Leak 1, the 21x number slide*: Lead with a phone-specific number or a multi-site benchmark range (share of calls missed, share of callers who never leave a voicemail), and move the 2007 InsideSales stat to a footnote. (Putting your weakest, oldest stat on the first data slide sets my credibility read for the rest of the deck.)
4. *Your tools already do part of this*: Name the platforms (ServiceTitan, Housecall Pro, RingCentral, Podium, Dentrix) and the exact setting that's usually off or set at only one location. (It's the one check I could run across a whole portfolio this afternoon, and it proves you know the stack my portcos actually run.)
5. *The free 20-minute call gives you a first view*: Add one line on who runs the call, one real result, and what comes after it (scope, timeline, rough price band). Keep 'send us your list of locations', which is the right low-friction ask. (Op partners don't take calls with vendors who have no visible track record. Give me a reason to forward it, not just permission to.)

**Wrong for my industry**

- Leak 1 '21x ... InsideSales/MIT 2007' -> that study timed responses to web leads, not missed inbound calls to a service branch. Someone whose call goes unanswered rings the next listing within minutes, so the stat backs the wrong behavior. Using a 2007 stat with six unnamed vendors on the first data slide tells me there's nothing better.
- 'Invented example ... moves ten locations to its better rate and recovers $1,224,000 a year' -> the deck never defines 'better rate', and no input on the worksheet produces it, so I can't reproduce the number. A number I can't trace in a vendor deck gets discounted to zero.
- Leak 3 relies on the FTC Cooling-Off Rule and state change-order law. Those fit field service, but for the clinics the deck keeps naming, the price-change rule that matters is the No Surprises Act good-faith estimate for self-pay patients, and the deck never mentions it.
- Leak 2 steps ('on my way' text, techs, dispatch) and Leak 3 (change orders, price book) are written for field service. Clinics get one clause ('Clinics start with scheduling'). A platform holding both kinds of business gets a deck that really fits only one of them.
- Leak 4 'Follow up a few days later and ask if everything works. Ask for a review then' -> carried out literally across 40 locations, that turns into review gating (asking only the happy customers). Google prohibits it and the FTC reviews rule creates exposure. It needs a line saying you ask everyone, not just the satisfied ones.
- The Leak 1 steps say text 'inside a minute', but the scorecard asks about a reply 'within 5 minutes'. Pick one standard, or location managers will grade themselves on the easier one.

**Missing**

- An EBITDA-to-EV bridge: what $428,400 of profit is worth at a stated exit multiple, net of implementation cost, with a payback period.
- Any real proof, even one anonymized multi-site client with real before-and-after numbers. 'Invented example, not a client' reads as an admission that there isn't one.
- Named systems and settings: ServiceTitan, Housecall Pro, RingCentral or Dialpad, Podium or Birdeye, Dentrix or Open Dental, and which missed-call or reminder setting is usually off.
- Benchmarks for multi-site operators (typical missed-call share, after-hours share of leads, answered-lead booking rate), so I know whether a portco is bad before anyone fills in a worksheet.
- The add-on integration angle: acquired locations sit on different phone, CRM and billing stacks, and there's no word on how this fits a 100-day plan for a roll-up.
- Who Auctus is, what happens after the call, and a rough cost range. Without that I can't tell whether this is a $5k project or a retainer.
- Any reason I wouldn't simply turn on the vendor features the portcos already pay for.

**Keep:** The per-location input table ('Fill this in once per location, then add it up'), especially missed leads net of repeat callers and spam, plus pilot-against-control on the worst ten locations. It's the one slide I'd forward to a portco COO as is.
**Cut:** The three composite-quote slides. They're invented, they repeat what the section dividers already say, and each one costs credibility.


## construction

### Seat A: Owner of a $60M commercial and residential general contractor in NJ, running Procore, mostly subbed-out work with some self-perform, controller and two senior PMs reporting to me.

Overall 6 · book the call: **no** · stopped reading at: Leak 4, at the California 5% retention slide. I skimmed the cost tables and the 30-day plan, and the Google-reviews call confirmed I wasn't the reader.

> Leak 3 is real money for me and the CCD slide is the first time an outside pitch showed it actually read A201, so I'd forward those three slides to my controller. But the rest reads like a roofer's playbook with a California law and a Google-reviews call bolted on, and nothing about reading my public reviews tells me anything about my change-order log, my WIP or my retainage.

**Top fixes**

1. *The free 20-minute call*: Replace the Google-reviews diagnostic with something a commercial GC already has. For example: 'Send a Procore export of your change events or PCO log and your retainage by job. We age them on the call and price the top leak on your numbers.' Drop 'send your office or location list'. (The call is the ask, and right now it measures the one thing that has nothing to do with my margin. Give me a call about my CO log and I'd book it today.)
2. *Leak 1: Answer fast, and make someone decide*: Split the steps. For commercial ITBs: a go/no-go within two working days by the chief estimator, against backlog, bonding capacity and PM availability, with the no-bid reason logged. Keep the instant reply and the 15-minute queue only for residential homeowner leads, and say so. Rewrite the capacity slide around PM and super bandwidth and bonding, not crew weeks. (Leak 1 is the first leak I read. As written it tells me the author thinks I'm a remodeler, and I almost stopped there.)
3. *Leak 4: the 5% number slide*: Swap the California retention cap for the New Jersey rule, either the NJ Prompt Payment Act retainage terms or the NJ public-works retainage rule, or for a number about my retainage cash. Drop JobNimbus, Buildertrend and JobTread from the split slides on the commercial track. (A wrong-state statute on a cash slide tells me nobody tailored this for a Tri-State GC, and it makes me doubt the A201 work that's actually good.)
4. *Leak 3: The changed work nobody priced*: Add the missing split slide. 'Procore tracks change events, PCOs and commitment COs. Nothing flags a change event with no PCO after seven days, or a sub CO approved with no matching prime CO.' Then add one line saying unpriced work shows up as fade and underbillings on the WIP. (This is the leak I'd pay to fix. Putting it in Procore and WIP terms is what gets my controller to read it, and gets me to forward it.)
5. *Leak 2: Tell the owner the day you know*: Replace 'remind the day before a start' with 'send written notice of delay and reserve the claim for time within the contract window,' and point back to the 21-day clock and to liquidated damages exposure. Keep the Friday three-week look-ahead and the slip-reason coding. (On commercial work an unannounced slip doesn't cost me goodwill, it costs me the time extension and puts LDs on me. That's the version of Leak 2 that would scare an owner.)

**Wrong for my industry**

- Leak 1, 'Route requests to a queue, not a person. Untouched for 15 minutes, it moves on.' -> A commercial ITB comes with a bid date two to four weeks out. My chief estimator makes the go/no-go on backlog, bonding capacity, PM availability and whether we know the owner. A 15-minute round-robin is a homeowner-lead rule, and the deck never says it only applies to the residential side.
- Leak 1, 'An unanswered bid costs money only when a crew had room to build it' and 'lay invitations over your crew schedule' -> As a GC I sub out most trades. What limits what I can take on is PM and super bandwidth and bonding capacity, not crew weeks.
- 'JobNimbus, Buildertrend and JobTread hold the lead' -> JobNimbus is a roofing CRM, and Buildertrend and JobTread are remodeler tools. A $60M GC on Procore runs BuildingConnected plus Sage 300 CRE or Vista for the books. Naming them tells me the deck was written for someone smaller.
- Leak 4, '5% California's cap on private-works retention' -> I build in New Jersey. A California statute on the one number slide in the leak that holds my cash reads like a template that didn't get swapped. Give me the NJ Prompt Payment Act or the NJ public-works retainage rule.
- Leak 4, 'Give RFIs and submittals an owner, a due date and an age alert' -> Procore RFIs and submittals already have ball-in-court, due dates and overdue emails. The problem is PMs ignoring them, not a missing setting. Telling me to turn on something I already have hurts credibility.
- Leak 2, 'Remind the day before a start, and confirm that morning' -> That's appointment-setting language. On commercial work, the notice that counts when a date moves is the written notice of delay and the claim for time under the contract. Miss it and I lose the time extension and eat liquidated damages. The deck never ties the slip to the same 21-day clock it cites in Leak 3.
- 'Get consent to text' -> Fine for homeowners. It's irrelevant to the owners, CMs and developers I work for on commercial jobs.
- Closing slide, 'We read your public Google reviews and sort them into the four leaks' -> My commercial clients don't leave Google reviews. What's there is a few homeowners, job applicants and a disgruntled sub. It can't show a pending CO, an aged RFI or a retainage release.

**Missing**

- The WIP schedule. Unpriced changed work shows up as fade and underbillings, and that's how my CFO, my surety and my bank actually see Leak 3.
- Procore's own change-order chain: change events to PCOs to prime contract COs, tied to commitment COs. That's exactly where step 2 of Leak 3 lives, and it gets no Procore split slide even though Leaks 1 and 4 do.
- A Leak 4 row in the 'What the leaks cost you' table, such as retainage outstanding times days past release times my LOC rate. Retainage is the biggest single cash number in my business, and it's the only leak with no input.
- How the $732,120 is built. One line per leak would do. A total with no arithmetic behind it is just a big number.
- The GC's two-sided position: lien waivers, sub pay apps and the retainage I'm holding on subs while the owner holds it on me.
- Any sign this has been done at a contractor my size. Even one anonymized before-and-after on pending CO aging.
- A clear split between which rules apply to commercial work and which to residential. I run both, and the deck mixes them without saying which is which.
- The 'eight prerequisites' the slide refers to. Only five bullets are shown, so I can't do the 'four or more false' test.

**Keep:** The Leak 3 note slide: "On commercial work, 'no change order, no changed work' is the wrong rule." It cites the CCD duty to proceed and bill pending final cost under A201 7.3.6 and 7.3.9. Together with 'track each sub's change order against your own submittal to the owner', it's the only part that sounds like someone who has sat in an OAC meeting.
**Cut:** Leak 1's 'Untouched for 15 minutes, it moves on' step, along with the JobNimbus, Buildertrend and JobTread line. Both belong to a residential lead funnel, not a $60M GC's bid board.

### Seat B: Director of operations and project executive at a $60M NJ general contractor; runs the PMs, RFIs and change orders.

Overall 5 · book the call: **maybe** · stopped reading at: Answer fast, and make someone decide (Leak 1); skimmed to Leak 3, read that closely, then skimmed to the end.

> The change order section is the first vendor material I've seen that gets the A201 21-day claim clock and the proceed-on-a-CCD-and-bill rule right, and I would forward those three slides to my controller. The rest reads like a roofer's deck with GC words swapped in (15-minute bid rerouting, Buildertrend, a California retention cap, a Google-review read), so I'd take the call only if it is about my PCO log, not my reviews.

**Top fixes**

1. *The free 20-minute call*: Drop the Google-review read and the location list. Ask for the open job list and the pending CO log (or last month's WIP) beforehand, and promise the top leak priced in margin points on that log. (My reviews say nothing about my business; my PCO log says everything. That is the only version of the call I would put on my calendar.)
2. *Leak 1: The bid nobody answered*: Rewrite for a GC: go/no-go discipline at the bid review, hit ratio and estimating hours per win, sub coverage on bid day, and capacity measured in PMs, supers and bonding, not crews. Kill the 15-minute rerouting and the residential tool names. (As written it is speed-to-lead for a roofer, and slide six is where I start skimming.)
3. *Leak 4: Procore holds the tools. Someone has to use them.*: Name the commercial stack, admit Procore already does RFI ball-in-court, and point at the real seam: approved COs and RFI-driven changes not reaching the pay app and the WIP in Sage or Vista. Swap the California 5% slide for NJ Prompt Payment Act retainage and list the closeout docs that hold a release. (A New Jersey GC reads a California statute and a Buildertrend portal and decides the deck is a template.)
4. *Leak 2: Tell the owner the day you know*: Reframe slip notice as protecting the time extension under the contract's notice clause, delivered through OAC minutes and the monthly schedule update. Keep the three-week look-ahead and delay coding; make the scheduler own the CPM baseline; drop the day-before reminder. (For me a slip notice is claims protection, not courtesy, and that framing would make the leak feel expensive.)
5. *What the leaks cost you, in your numbers*: Add a Leak 4 row (retainage outstanding, days past due) and a Leak 3 row for changed work written off or never recovered. Split the doubled-up rows, and show the invented total as margin points on revenue, not $732,120. (Carrying cost on pending COs is the small number; the write-off is the big one, and I think in fee points, not to-the-dollar totals.)

**Wrong for my industry**

- "Route requests to a queue, not a person. Untouched for 15 minutes, it moves on." -> A GC bid invitation is a go/no-go call made at a weekly bid review with a due date weeks out. Fifteen-minute rerouting is home-services speed-to-lead, and my chief estimator assigns bids, they don't float to whoever is free.
- "A request sits in an inbox while a crew with open weeks waits for work" -> At $60M we sub out most of the work. My capacity limit is PMs, supers and bonding capacity, not crews with open weeks.
- "JobNimbus, Buildertrend and JobTread hold the lead" and "Buildertrend and JobTread have client portals" -> Those are residential and roofing tools. A commercial GC runs Procore or Autodesk Build, P6 or MS Project for schedule, and Sage 300 CRE, Vista or Foundation for accounting.
- "5% California's cap on private-works retention" -> I build in New Jersey. A California statute tells me this wasn't written for me; I expected the NJ Prompt Payment Act.
- "Remind the day before a start, and confirm that morning" -> That is appointment logic for a homeowner. My owners get the schedule at the OAC meeting and in the monthly update, and the real risk on a slip is losing a time extension because we missed the contract's delay-notice window.
- "Keep one schedule that the office and the field both edit" -> The CPM baseline is owned by the PM or scheduler; the field owns the three-week look-ahead. Letting everyone edit the baseline wrecks the record you need for a delay claim.
- "Give RFIs and submittals an owner, a due date and an age alert" -> Procore already tracks ball-in-court, due dates and overdue RFIs out of the box. The money leak is an RFI answer that changes scope and never becomes a PCO.
- "Send a weekly update on every open job ... plus two photos" -> Commercial owners get OAC meeting minutes and a monthly report, not a two-photo homeowner update.
- "We read your public Google reviews and sort them into the four leaks" -> My clients are developers, institutions and school boards. Our Google reviews are a handful from subs and job applicants and say nothing about my leaks.
- "Get consent to text" -> Text consent is a homeowner-marketing issue, not how a GC talks to an owner's rep.
- "Send your office or location list beforehand" -> A GC has jobs, not locations. Ask for the open job list or the pending CO log.

**Missing**

- Anything New Jersey: the Prompt Payment Act, public work under the Local Public Contracts Law and DPMC classification, prevailing wage certified payroll.
- Delay notice as a claims issue: the notice clause for time extensions, and coding slips as excusable, compensable or ours.
- The OAC meeting and its minutes as the owner-update vehicle.
- WIP, cost-to-complete, profit fade and over/under billings, which is where unpriced changed work actually shows up month to month.
- The RFI-to-PCO link: an RFI response that changes scope should open a pending change order the day it lands.
- The closeout documents that hold retainage: lien waivers, consent of surety, as-builts, O&M manuals, warranties, punch sign-off.
- Retainage cuts both ways: what we hold on subs, sub pay apps and sub lien waivers.
- Bonding capacity and surety as the real capacity constraint on what we bid.
- OH&P markup on sub change orders per the contract.
- A Leak 4 row in the cost table (retainage outstanding and days past due), and a row for changed work written off, not just the carrying cost of pending COs.

**Keep:** Leak 3: the A201 21-day claim clock, the note that refusing a construction change directive can put you in default while you proceed and bill pending final cost, the weekly aged pending-CO report the controller also reads, and tracking each sub's CO against our submittal to the owner. That is my job and it is right.
**Cut:** The 'Before you automate anything' slide: it cites eight prerequisites but shows four, and text consent does not apply to a GC. Move its one useful line (a rate sheet and cost code for change work) into the Leak 3 steps.

### Seat C: Controller of a $70M commercial and residential contractor who judges everything by margin and cash.

Overall 6 · book the call: **maybe** · stopped reading at: finished, though attention dropped at Leak 1 'Answer fast, and make someone decide' and only came back at Leak 3

> Leak 3 is the first consultant material I've read that gets the CCD rule right and ties unpriced field work to a job that looks like it's losing margin, and I can have a pending-CO aging report by job on my desk Monday. But it never says WIP, fade, over/under billings, pay-app cutoff or how much of my AR is sitting in retainage, and a call that starts by reading our Google reviews tells me nothing about a commercial job that bleeds in the CO log, so I'd only take it if they asked for my CO log and last WIP instead.

**Top fixes**

1. *The free 20-minute call*: For commercial work, replace 'we read your public Google reviews' with 'send your pending CO log and your last WIP; we show you the fade and the cash tied up in 20 minutes.' Keep reviews for residential only, and drop the location list. (Those are the inputs that would get a controller on the phone. Google reviews tell me they're looking at the wrong half of the business.)
2. *What the leaks cost you, in your numbers*: Add a Leak 4 row (retainage receivable, average days past substantial completion, LOC rate). Add a Leak 3 row for the share of changed work never billed or written down at closeout, next to the carrying-cost row. (Right now the table puts no price on my biggest cash item and treats my biggest margin item as interest.)
3. *No work without a signed written directive*: Add one line: unpriced changed work is cost with no revenue, and it shows up as fade and underbilling on the WIP. Add a step to hit every pay-app cutoff with lien waivers and sub COIs in hand. (That's the language of my month-end close. It turns a field-process slide into a margin-and-cash slide I'd hand to the president.)
4. *Invented example. At made-up inputs, the four leaks add up to $732,120 a year*: Show the four lines of arithmetic that produce the total. Express it as a percent of revenue and a percent of gross profit on a $70M book. (A controller won't take a total to the dollar without the math behind it, and a share of gross profit is the figure I'd take upstairs.)
5. *Answer fast, and make someone decide*: Split it. Commercial: bid or no-bid within two working days, checked against PM bandwidth and bonding capacity. Residential: the fast reply and the 15-minute queue. (The 15-minute rule reads as residential lead-gen to anyone on the commercial side. It also contradicts the scorecard and makes me doubt the rest of the deck.)

**Wrong for my industry**

- Leak 1, 'Untouched for 15 minutes, it moves on' -> a commercial bid invitation has a bid date weeks out. Fifteen minutes is residential speed-to-lead, and it contradicts your own scorecard line of 'a logged decision within two working days'.
- Leak 1, 'Lay twelve months of invitations over your crew schedule' -> on the commercial side we sub most trades. Capacity there is PM and superintendent bandwidth and bonding capacity, not crew weeks.
- The free 20-minute call, 'We read your public Google reviews and sort them into the four leaks' -> commercial owners, developers and GCs don't leave Google reviews. Change-order capture and retainage never show up there. At best this works for the residential side.
- Leak 4, '5% California's cap on private-works retention' -> a statute from one state as the headline number for Leak 4. Unless I build in California it's trivia, and it isn't a cost. The number that matters is retainage receivable as a share of my AR and how long after substantial completion it actually comes in.
- Cost table, 'Pending change order value, average outstanding' plus 'Your line-of-credit rate' -> this prices the CO leak as carrying cost only. The real loss is changed work that's never billed, or that settles at a discount at closeout, and that comes straight out of gross profit.
- Leak 3, 'A directive is a change order, a construction change directive or a signed daily T&M ticket' -> a T&M ticket is backup, not a directive, unless the owner's authorized rep signs it and the contract treats it as one. Calling it a directive overstates what my PMs are holding.
- Leak 2, 'Remind the day before a start, and confirm that morning' -> that's residential appointment logic. On commercial work, the slip notice matters because it preserves the time-extension and delay claim, and the deck never connects it to the 21-day clock it cites in Leak 3.

**Missing**

- WIP schedule, job fade and over/under billings. That's how I see a leak every month, and the deck describes fade without ever naming it.
- Pay-app cutoff: a pay app that misses the owner's or GC's cutoff pushes cash 30 days. So do missing lien waivers and sub COIs that hold up the pay app.
- Retainage cash math: retainage receivable as a share of AR, and days from substantial completion to release.
- My accounting side named: Sage 300 CRE, Viewpoint Vista or Spectrum, Foundation, QuickBooks, and Textura or GCPay for pay apps. 'Retainage sits in the books' doesn't say which books.
- A Leak 4 row in the cost table. Retainage is the biggest cash item in the deck and it has no input line.
- The arithmetic behind the $732,120, and what it is as a percent of revenue and of gross profit for a contractor my size.
- Which steps are commercial and which are residential. The deck switches between Procore and A201 on one side and JobNimbus and Buildertrend on the other without saying so.
- Surety and bonding impact. Fade and underbillings on the WIP are what my bonding agent reads.
- What the call needs from me. A CO log and a WIP report would say they're serious. An 'office or location list' doesn't fit a contractor.

**Keep:** Leak 3, especially the note that 'no change order, no changed work' is the wrong rule on commercial work. Under a CCD you proceed promptly and bill the undisputed amount pending final cost. Paired with 'the cost lands on the base cost code. The job looks like it is losing margin,' it's exactly right.
**Cut:** The California 5% retention-cap number slide. Replace it with retainage receivable as a share of AR and the days it takes to collect.


## distribution

### Seat A: Owner and GM of a $35M industrial supply distributor in NJ, running Epicor.

Overall 7 · book the call: **maybe** · stopped reading at: finished (skimmed 'Two rules to check with counsel before you change anything': my notices go out by email, so the texting rule is a side case)

> It reads like someone who has stood at a distributor's order desk: special-order lines promised before the vendor acks, renewed contracts never loaded to the ship-to, quotes retyped from a spreadsheet, and I could hand that scorecard to my inside sales manager on Monday. But every number and every quote in it is invented, the biggest margin leak in my business (supplier rebates and SPAs nobody claims) isn't there, and nothing tells me who you are or what you would build on Epicor, so I'm a maybe on the call.

**Top fixes**

1. *Margin leaves a distributor on quotes nobody chased (opening statement) and each Leak section*: Give each leak one sourced number from distribution, or one anonymized result from a distributor you've worked with, e.g. 'quotes answered the same day convert at X versus Y'. (The quotes are composites and the worked example is invented. I believe the logic, but nothing tells me whether this is a $20k problem or a $400k problem in a shop my size.)
2. *Four places the price slips*: Add supplier rebates and SPA or ship-and-debit claims nobody files, and cost-plus contracts that don't update when vendor cost changes. Add a step for them on the price fix slide. (This is the biggest margin leak in industrial supply. Leaving it out makes me think the author hasn't sat in a distributor's pricing meeting, and the rest of the slide is good enough that it deserves to be complete.)
3. *What the quote leak costs you, in gross margin dollars / Invented example*: Say where each input lives: quote count and conversion in the Epicor quote reports, RFQ arrival time in the shared inbox. Replace 'answered after a competitor' with something I can measure. Explain where 'a third' comes from and what the 8 percent is. Better still, lead with the price-leak worksheet (override dollars, missed contract lines). (Week 1 tells me to pull four numbers, and I can't pull two of them from the ERP. A worksheet I can't fill in is a worksheet I throw away.)
4. *The four @quote slides after each Leak section*: Cut them. They repeat slide 2 word for word and say 'composites' every time. Use one of the freed slides to show what the fix looks like running on Epicor: what it reads, who gets alerted, what a person still approves. (Four slides of made-up customer lines make the deck feel padded, and I get to the end without knowing what you actually sell beyond 'automate'.)
5. *The free 20-minute call, what you get (and the closing slide)*: Promise something from my own system: 'Send us an export of your open quotes and last quarter's price overrides, and we'll come back with your top leak in dollars.' Drop the public-reviews line, since slide 2 says reviews aren't how B2B customers punish you. (A call built on my Epicor data is worth 20 minutes of my time. A call built on my Google reviews tells me you didn't read your own slide 2.)

**Wrong for my industry**

- 'Recover a third and pay 8 percent commission' -> my outside reps get paid on gross profit, and at a lot more than 8 percent, so the $51,520 looks better than it would be in my shop. If the 8 percent is your fee, say so. Right now I can't tell which it is.
- Leak 2 'Most ERPs record the slip. They rarely tell a person or the customer.' vs Leak 4 'Most ERPs and portals show status and send notices.' -> the deck contradicts itself. My Epicor can email acks and backorder notices. The real problem is nobody turned them on for each account, or the contact on file is wrong.
- 'Epicor says Prophet 21 applies contract pricing in quote and order entry (vendor brochure)' -> I know what my own ERP does, and a brochure is the weakest proof in the deck. Name the actual report or screen (open quotes by age, lost sales codes, the pricing override report) and it would read like you've worked in one. Also, Epicor sells more than one distribution ERP, so an Eclipse shop gets nothing from this line.
- Worksheet 'Share answered after a competitor, or after one business day' -> I never know when a competitor answered. The time an RFQ arrives sits in reps' inboxes and phones, not in the ERP. All Epicor has is the date the quote was entered. So Week 1's 'pull the four numbers' assumes a report that doesn't exist.
- Closing slide promise to read my public reviews before the call -> slide 2 just told me my customers don't review me, and that's true. My Google page is a dozen will-call counter reviews. That isn't where my margin goes.

**Missing**

- Supplier rebates, SPAs and ship-and-debit claims that never get filed. That's the margin leak every industrial distributor has, and it's not in Leak 3.
- Orders stuck on credit hold that nobody tells the customer or the rep about. In my place that breaks more promised dates than vendors do.
- Inventory accuracy: the ERP shows stock on hand, the bin is empty, and the date breaks at the pick.
- One sourced benchmark from distribution, like quote response time against win rate, or override leakage in margin points, so I know how big each leak is.
- Who you are, and one distributor (it can be unnamed) where you did this and what changed.
- What you would actually build on top of Epicor, and whether it only reads my ERP or writes to it.
- A worksheet for the price leak. That's where I'd expect the dollars to be.

**Keep:** The fix steps, especially 'No firm date on a special-order line until the vendor acknowledges it' and 'When a vendor cost rises, list the open quotes and orders priced below it.' Those are specific, they're right, and I can assign them this week.
**Cut:** The four @quote slides and the 'Composites written to show the pattern' line repeated under each one. They duplicate slide 2 and add about four slides of nothing.

### Seat B: VP of operations and inside sales manager at a $35M NJ industrial distributor; owns quotes, order status and backorders.

Overall 7 · book the call: **maybe** · stopped reading at: finished

> Whoever wrote this knows what an RFQ queue, a vendor ack that lands with a later date and a ship-to not linked to its contract look like, and I could run the override report and the ack-versus-promise check this week without hiring anyone. But it hands me the fix and gives me little reason to call: no proof it has worked at a distributor, nothing on what they would actually automate, no fee range, and the closing slide says they read public reviews right after the deck told me my customers don't write any.

**Top fixes**

1. *Leak 2: The promise is made before anyone confirms it*: Lead with stale lead times in the item/vendor master as cause #1. Make step 1 of the fix a daily 'open POs with no vendor ack, or ack date later than promise' report owned by a buyer. Reconcile the 'ERPs rarely tell anyone' line with the Leak 4 slide. (That is the root cause on my purchasing desk. Without it the date leak reads like it was written by someone who has never run one, and the two slides contradicting each other makes me doubt the rest.)
2. *What the quote leak costs you, in gross margin dollars (and the invented example)*: Replace 'RFQs per month' with 'quotes entered per month (from the ERP)' and 'share sent more than 1 business day after the request', drop 'after a competitor', and add one line on how to count RFQs that never get entered. In the example, state the commission base (share of gross profit). (If I can't fill line one, the worksheet dies, and the 8 percent number is the first thing my controller would challenge.)
3. *Closing slide (Book the free 20-minute call) vs 'Your customers do not review you'*: Swap 'we read your public reviews' for prep a distributor actually has: your website, portal and quote form, or a 90-day open-quote export and open-PO-without-ack list I send ahead. (As rendered, the close promises prep on reviews the deck just told me don't exist, which makes the call feel templated.)
4. *The free 20-minute call, what you get*: Add one concrete automation example tied to a leak, one proof point (distributor, before/after number), and a fee range or floor. (The deck already gave me the do-it-yourself steps. The call has to offer something I can't do myself, and right now it doesn't say what that is.)
5. *Leak 3: Four places the price slips*: Add unclaimed vendor rebates / SPA / ship-and-debit claims, plus a step: reconcile claims filed against eligible sales monthly. (That is real margin in industrial distribution and the one leak my owner would want a number on first. Leaving it out says the author doesn't know where distributor margin really sits.)

**Wrong for my industry**

- 'Your customers do not review you. They move the next order.' vs the closing slide's 'before the call they read your public reviews' -> the deck contradicts itself. A $35M industrial distributor has a handful of Google reviews, mostly about the counter or a driver, so the pre-call prep has nothing to read.
- Worksheet line 'RFQs per month' and 'Share answered after a competitor' -> I can't pull either. RFQs arrive in rep inboxes and on the phone, and the ERP only knows quotes once someone enters them. Nobody knows when a competitor answered.
- Invented example 'pay 8 percent commission' -> it doesn't say commission on what. My reps are paid on gross profit, and at well over 8 points of it, so the $51,520 net reads high to anyone who runs comp.
- 'Most ERPs record the slip. They rarely tell a person or the customer.' vs Leak 4's 'Most ERPs and portals show status and send notices.' -> two slides disagree. P21 can send backorder and ship notices. The gap is configuration and ownership, not capability, and the Leak 4 slide has that right.

**Missing**

- Stale supplier lead times in the item/vendor master, which is the real reason order entry promises a bad date. No mention of available-to-promise either.
- Unclaimed vendor rebates, SPAs and ship-and-debit claims: in industrial distribution that is often the biggest dollar leak on price, and Leak 3 skips it.
- The metrics I already run the business on: quote hit rate, quote turnaround, fill rate / OTIF, backorder aging, and open POs with no acknowledgment.
- What the 'five questions behind most status calls' actually are.
- Even one concrete example of what Auctus would automate (for example, reading vendor ack emails and comparing them to promise dates), plus one proof point from a real distributor.
- The difference between stock and non-stock / drop-ship lines on the date leak. The risk is very different.
- A fee range or starting point. 'Quoted on the call' makes me guess.

**Keep:** Fix the date leak in this order, specifically 'No firm date on a special-order line until the vendor acknowledges it' and 'alert a person that day' when the vendor's date beats our promise. That is my backorder pain exactly, and I could start it Monday.
**Cut:** The four @quote slides. They repeat the slide-2 table quotes word for word, each with the same 'composites' disclaimer. Fold the one new quote into each section slide and save four slides.

### Seat C: CFO and controller of a $50M wholesale distributor who judges everything by gross margin dollars and cash.

Overall 6 · book the call: **maybe** · stopped reading at: Leak 4, The order nobody could see (a service cost with no dollar on it). Attention came back at the gross margin worksheet.

> The price-leak fixes are the real thing: an override and below-floor report, contracts ending in 60 days, and open quotes priced below a new vendor cost are exactly where my gross margin dollars go, and I can run all three this week without hiring anyone. But the only dollar math is on the quote leak, the one I cannot measure from a report, it calls contribution 'bottom line', and it never mentions rebates or what a disputed invoice does to my DSO, so I'd book only if the call is about my override report, not my reviews.

**Top fixes**

1. *What the quote leak costs you, in gross margin dollars*: Add a price-leak worksheet next to it: override and below-floor lines per month, gross margin dollars given up per line, contract-price misses per month, and the monthly total. Run the invented example on that one too. (That is the leak I can measure to the dollar from my own report this week. The quote leak is a counterfactual I have to estimate.)
2. *Invented example (600 RFQs a month)*: Replace 'reaches the bottom line' with 'adds to contribution', and show each step on its own line: late RFQs x win rate x margin = upper bound, x one third recovered, less 8 percent commission, less freight and variable handling. (A controller rejects the whole number on the phrase 'bottom line'. Showing the subtraction makes it a number I can defend to my owner.)
3. *Four places the price slips*: Add two bullets: vendor rebate, SPA and ship-and-debit claims never filed, and vendor increases not loaded so cost-plus contracts bill off a stale cost. Add a matching fix step: a monthly rebate and claim reconciliation owned by AP or purchasing. (Those are the margin dollars a distributor CFO loses without seeing them, and leaving them out tells me the author has not sat in a distributor's finance seat.)
4. *Leak 3, The price that moved*: Add one line on cash: the invoice that does not match the quote becomes a deduction, a credit memo and extra days of DSO. Add one line on partials in Leak 2: double freight and invoices held until the order is complete. (I judge on gross margin dollars and cash. The deck covers the first and ignores the second, and a pricing dispute costs me both.)
5. *The free 20-minute call, what you get (and the rendered closing slide)*: Drop 'they read your public reviews' for this edition. Say instead: send one export before the call, your override report or open-quote aging, and we bring back your top leak in gross margin dollars. Add a fee range. (Reviews contradict slide 2 and mean nothing for a distributor. Looking at my own report is the one thing that would get me to book, because it is work I have not had time to do.)

**Wrong for my industry**

- "Recover a third and pay 8 percent commission, and $51,520 a year reaches the bottom line" -> that is incremental gross margin less commission, which is contribution. Freight out, picking and delivery labor, card fees and bad debt come off before anything reaches the bottom line. A controller stops trusting the slide on that word.
- Worksheet row "Share answered after a competitor, or after one business day" -> no report I own tells me when a competitor answered. Only the one-business-day test is measurable, from the quote entry and send timestamps.
- "A vendor cost rises between quote and ship. Margin shrinks unseen until month end." -> on average or replacement cost the hit shows on the invoice margin report the day it ships, if anyone reads it. The bigger blind spot is a vendor increase that was never loaded, so cost-plus contracts bill off a stale cost and the margin report looks fine while we under-bill.
- Slide 2 says "Your customers do not review you" but the closing call slide says they read my public reviews before the call -> a B2B distributor has a handful of Google reviews at most. The two slides contradict each other, and reviews are the wrong pre-call homework for my business.
- "Epicor says Prophet 21 applies contract pricing..." -> not wrong, but it is the only ERP named. Plenty of distributors my size run Eclipse, Infor CSD, NetSuite or Acumatica, and the slide reads like it was written for P21 shops only.

**Missing**

- Supplier rebates, special pricing agreement (SPA) and ship-and-debit claims not filed, and price protection on open orders. For a distributor CFO that is the first margin leak I would look for, and it is not here.
- Cash. An invoice that does not match the quote becomes a short-pay, a deduction or a credit memo and adds days to DSO. Partials mean extra freight and split invoices that customers hold until the order is complete. The deck never mentions AR.
- A dollar worksheet for the price leak: override and below-floor lines per month times the gross margin dollars given up per line. It is the easiest leak to put in exact dollars from my own report.
- A cost for the visibility leak in rep hours: status calls per day times minutes times loaded inside-sales cost.
- Freight given away, quoted free or never billed, as its own number.
- Bands on the 0-to-2 scorecard: what 0-6, 7-11 and 12-16 mean, and which leak to fix first.
- One sourced benchmark for how big any of these leaks typically runs. The only number is an invented example.
- A fee range. 'Quoted on the call' is fine for a GM. A CFO wants to know if this is a $5k or a $50k decision before giving it 20 minutes.

**Keep:** Fix the price leak in this order: a weekly override and below-floor report read by a named person, contracts ending in 60 days, and a list of open quotes priced below a new vendor cost. All three come out of the ERP I already own, and they turn straight into gross margin dollars.
**Cut:** The four @quote slides. Each one repeats the line already on the slide 2 table. Cut them and use the space for a price-leak dollar slide.


## home-services

### Seat A: Owner of a $45M residential HVAC, plumbing and electrical company with 4 NJ branches, running ServiceTitan, central call center, comfort advisors and install crews.

Overall 6 · book the call: **maybe** · stopped reading at: Leak 4. By then the section, fake quote, points, steps pattern is predictable and the follow-up cadence is what my coach already gave us, so I skimmed to the call slide.

> Whoever wrote this knows my world: flue liners, the panel a heat pump can't live on, booking rate on bookable calls, the Saturday-night after-hours test. But most of it is what my coach already drilled into my CSRs and comfort advisors, it never says ServiceTitan or points me to a report, and I'm not giving 20 minutes to someone who'd sort my Google reviews when my booking and close rates are sitting right there by branch.

**Top fixes**

1. *What the leaks cost, on your own numbers (and every leak's steps slide)*: Name ServiceTitan (and the other major platform) and swap 'Call metrics / Invoices / Estimates / Add-on log' for the actual reports and screens: call booking rate and abandoned calls, Dispatch Board arrival windows, unsold estimates by advisor, membership recurring service events. (My office can pull every input in an hour if you tell them where it is, and naming the screen is what makes me believe you've used it.)
2. *The free 20-minute call*: Offer to read my own numbers by branch (a booking-rate, unsold-estimate and membership export I send ahead) and use public reviews only as the cross-check. Add one line on who's on the call and what Auctus sells. (I already watch my reviews, and they lag and skew. My data across four branches is what would make the 20 minutes worth more than another vendor pitch.)
3. *$36,000 number slide*: Rebuild it on the value of a booked call (service ticket plus the share that turns into a replacement and a membership) at the size of a $10M+ branch, or show a range from a named public benchmark instead of an invented one. (A $450-ticket-only figure understates what a lost no-heat call costs me, and ending the money section on an invented number gives me nothing to take to my COO.)
4. *Leak 1-4 points slides*: Add a plumbing and an electrical example to each leak where it fits: emergency drain or sewer call rings out, water heater swap price changes on site, a panel upgrade found on an EV charger install, a generator estimate nobody follows up. (With three trades under one roof, an HVAC-only deck reads like it was written for a smaller single-trade shop.)
5. *A replacement sold on a service call has a three-day cancel right*: Add the buyer-initiated emergency waiver and when it does and doesn't apply. Move the permit and inspection step from Leak 2 into Leak 3, where installs live. (My winter replacements sit right in that exception, and getting the legal slide fully right is what earns trust on everything else.)

**Wrong for my industry**

- 'A replacement sold on a service call has a three-day cancel right' -> it leaves out the buyer-initiated emergency waiver (a signed, dated statement in the buyer's own words giving up the three days). That is exactly the no-heat replacement Leak 1 opens on, and my sales manager trains on when it applies and when it doesn't. A legal slide that skips it makes me question the rest.
- Leak 2 step 3, 'Give every install a permit and inspection date with an owner' -> permits and township inspections belong to my install coordinator's project schedule, not to the dispatch arrival window. It's real, but it's filed under the wrong leak.
- 'What the leaks cost' table, 'Where it lives: Call metrics / Invoices / Estimates / Add-on log' -> there's no 'add-on log' in my ServiceTitan. Changed install work sits as an estimate or change on the install job or project. Generic labels tell me you haven't sat in front of the screen.
- '$36,000 ... a $450 ticket' -> it prices a booked call at the service ticket alone. A booked no-heat call is also a replacement lead and a membership sale, so the example understates the leak and doesn't use the number owners think in, which is the value of a booked call.
- 'Your trucks are not the problem' -> in a heat wave or a cold snap, tech capacity often is the problem, and some of the 'unbooked' calls are no-capacity calls rather than CSR misses. The surge rule helps, but the opening line overstates it.

**Missing**

- ServiceTitan named, with each leak mapped to where it lives: calls and booking rate, Dispatch Board and on-the-way notifications, unsold estimate follow-up, membership recurring services.
- Plumbing and electrical. I run three trades and this reads HVAC-only: no water heater swap, sewer or drain emergency, panel upgrade on an EV charger or generator.
- The service-tech-to-comfort-advisor handoff (tech-generated leads), which is where most of my replacement revenue starts.
- Callbacks and recalls (first-time fix), which is a known leak in every shop my size.
- Who Auctus is and one real result, even anonymized. Right now there's no proof at all.
- What 'with help' actually means: what you would automate or build once the basics are in place.
- The cost per inbound call from marketing, which is the obvious way to make Leak 1 hurt.

**Keep:** Leak 3: the price that moves on installs, not service calls (flue liner, gas line upsize, the panel a heat pump can't live on), with photo, approval link and signature before the crew starts, plus the honest line that no verified figure exists, so use your own records. I'd send that slide to my install manager today.
**Cut:** The four composite-review quote slides. Keep one at most: made-up quotes with a disclaimer are filler, and the call already promises to read my real reviews.

### Seat B: GM running the call center, dispatch and install schedule at a 4-branch NJ HVAC/plumbing/electrical company

Overall 7 · book the call: **None** · stopped reading at: finished

> This is my actual week: booking rate by CSR, an after-hours path nobody has tested since last winter, dispatch not owning the slip, and an install lead agreeing to a liner on site with nothing signed. I'd take the call if I knew who was on the other end and that it isn't an answering-service pitch, and the legal slide needs the emergency waiver before I'd hand it to my comfort advisors.

**Top fixes**

1. *A replacement sold on a service call has a three-day cancel right*: Add one line on the bona fide emergency waiver (the customer's own signed, handwritten statement) and a rule: no crew starts on a covered sale before day three unless the waiver or the cancel notice is on file. (My winter install board runs on same-day no-heat changeouts. Without the waiver I either ignore this slide or think I can't install for three days, and either way I stop trusting the compliance part.)
2. *What the leaks cost, on your own numbers / Your first 30 days*: Reconcile 'pull the four numbers' with the six inputs in the table, and add a one-line formula per leak: calls x booking gap x ticket; open estimates x close-rate gap x replacement ticket; lapsed members x tune-up plus replacement value. (This is the slide I'd actually fill in this week, and right now I don't know which four numbers you mean or how to turn Leaks 3 and 4 into dollars.)
3. *The four @quote slides*: Cut to one composite slide for the whole deck, or replace them with a count of the pattern ('of the reviews we read, X mention a missed window'). (Four slides of invented quotes from people who say they'll read my real reviews on the call undercuts the one thing that makes the call interesting. I skipped all four.)
4. *The leak is on installs, not service calls / The proposal sits and the member lapses*: Add one plumbing and one electrical case to Leaks 3 and 4: a water heater replacement that turns into an expansion tank and a venting change, a sewer line found on camera, a panel upgrade waiting on the utility. (Half my calls are plumbing and electrical. As written it's an HVAC deck with the other trades named in the subtitle, and my plumbing manager won't read past slide 3.)
5. *The free 20-minute call*: Name who runs the call, and say what it is not: not an answering service, not a software demo, no contract on the call. List the two or three numbers I should bring for 'rough monthly cost on your numbers'. (I get pitched by answering services and marketing agencies every week. The reviews sorted by branch is a real hook, but I won't book a stranger without knowing it isn't one more of them.)

**Wrong for my industry**

- "A replacement sold on a service call has a three-day cancel right" -> true as far as it goes, but it leaves out the bona fide emergency waiver. A no-heat changeout in January does not sit three business days; the customer signs a handwritten waiver. Read as written, my install board stops every same-day replacement.
- "Give every install a permit and inspection date with an owner" (Leak 2 steps) -> permits and inspections move install dates, not the 8-to-12 arrival window on a service call. It belongs with install scheduling, or Leak 2 should split service windows from install dates.
- "Service calls usually hold. The customer signs the flat-rate estimate on the tablet." -> that is an HVAC truth. On plumbing, a drain or sewer call changes price the moment the camera goes in, and that is a service call, not an install.
- "$36,000 a month per branch" -> that is gross ticket revenue, and it assumes every extra booked call completes at the average ticket. My owner will ask what it is at margin after cancels and no-charge calls.

**Missing**

- The emergency waiver under the cooling-off rule, and what the crew can and cannot start before day three on a covered sale.
- Plumbing and electrical examples. The audience line names them (and roofing), but every example is HVAC: no-heat, flue liner, comfort advisor, tune-up. Water heater replacements, sewer lines found on camera, service upgrades waiting on the utility are where my other two trades leak.
- Cost math for Leaks 2 to 4. Only Leak 1 gets a worked number; there is no formula for open estimates or lapsed members.
- Membership inputs in the cost table: active members, renewal rate, tune-ups due versus booked. Leak 4 has no number at all.
- A key for the scorecard (what 0, 1 and 2 mean, what a total out of 16 says) and a column per branch, since I'd score four branches separately.
- Recalls: repeat visits within 30 days. For a dispatcher, that is a leak I watch every week, and it isn't here.
- Tech-generated leads handed to the comfort advisor. That's where most of my replacement estimates start, and the follow-up leak begins there.
- Who 'we' is on the call, and what happens if the answer is 'with help'.

**Keep:** The split slide: 'Your platform sends the text. Someone has to own the slip.' and 'Dispatch, not the tech, moves the window.' It's the first thing anyone has sent me that doesn't tell me to buy another tool, and it names the dispatch rule I don't have written down.
**Cut:** The four composite quote slides, one per leak. Cut them to one or none.

### Seat C: PE operating partner who has rolled up six residential HVAC and plumbing shops and has heard every software pitch.

Overall 6 · book the call: **maybe** · stopped reading at: finished, but skimmed every composite quote slide from Leak 2 on

> It talks like someone who has sat in a call center on a January night (booking rate on bookable calls by CSR, the comfort-advisor follow-up, the flue liner on a changeout), and it is honest about which numbers are invented, which is rare in what lands on my desk. But every step here is something I put in place in the first month after an acquisition, and a sort of my Google reviews is weaker data than the call and estimate reports I already have, so I would hand this to a newly acquired GM before I took the call myself.

**Top fixes**

1. *The free 20-minute call*: Offer to pull booking rate by CSR and the unsold-estimate aging report from their platform export, or listen to 25 recorded unbooked calls, instead of only sorting Google reviews. Name who runs the call and give one past result. (I already have better data than reviews. A review sort tells me what my angriest 2% think, not where my booking gap is, so as written the call offers me less than my own dashboards.)
2. *Leak 4: The proposal sits and the member lapses*: Tie memberships to value: membership count, conversion at the service call, renewal rate, and what each lapsed member costs in recurring revenue and in the multiple. (For any owner thinking about a sale or a recap, memberships are the multiple. That line is what would make me forward this to every GM in the portfolio.)
3. *Leak 3: The leak is on installs, not service calls*: Add the margin view: sold gross margin against job-costed gross margin by install lead, plus tech discounting and unpresented options on service calls. (The add-on dispute is real exposure, but most of the money lost on installs is margin erosion that never turns into a customer complaint or a review.)
4. *A replacement sold on a service call has a three-day cancel right*: Add the emergency waiver path (buyer-initiated emergency, handwritten signed statement) and a line that NY and CT have their own home-solicitation rules, not just NJ. (The deck opens on a 9 pm no-heat call. Tell a GM the three-day right applies with no emergency path and he will either stall a next-day install or ignore the slide.)
5. *$36,000 number slide*: Discount for booked-call cancellations and diagnostic-only tickets, use a mid-size branch (around 400 to 500 bookable calls), and show a low-to-high range instead of one invented point. (An operator does this math in his head. An inflated invented headline makes me discount everything after it, even though the label is honest.)

**Wrong for my industry**

- Frontmatter audience 'HVAC, plumbing, electrical and roofing' -> roofing runs on storm volume, insurance claims and canvassing, not no-heat calls, memberships or tune-ups. Nothing in the deck fits a roofer, and plumbing gets no example of its own (water heaters, drains, sewer).
- Leak 2 step 'Give every install a permit and inspection date with an owner' -> permits are an install scheduling and closeout problem, not a missed arrival window. It sits under the wrong leak.
- '$36,000 a month per branch: 800 bookable calls, a 10-point booking gap, a $450 ticket' -> counts every extra booked call as a completed $450 ticket. Booked calls cancel, and plenty end at a diagnostic fee, so the realized number is lower. 800 bookable calls a month is also a big branch, not a typical one.
- 'A replacement sold on a service call has a three-day cancel right' -> leaves out the emergency waiver (a buyer-initiated bona fide emergency with the buyer's own signed, handwritten statement), which is exactly the 9 pm no-heat changeout the deck opens with. It also cites only NJ, when NY and CT shops have their own home-solicitation rules.
- 'The leak is on installs, not service calls. Service calls usually hold.' -> in a flat-rate shop the service call leaks through techs discounting off the price book, options never presented, and tech-generated leads that never reach a comfort advisor. Saying service calls hold skips the biggest per-tech leak.

**Missing**

- Tech-generated leads: the handoff from the service tech to the comfort advisor, and the turnover rate on it.
- Memberships as the value driver: membership count, conversion on the service call, renewal rate. That is what a buyer pays the multiple for.
- Job costing on installs: sold gross margin against job-costed gross margin by install lead, with labor overrun and unbilled material.
- The roll-up reality: acquired shops on different field-service platforms and phone systems, so 'one source of truth' is the hard part, not a bullet.
- Callbacks and recalls, and first-time fix rate.
- Who 'we' are and one before-and-after result from a real shop.
- Seasonality: shoulder-season capacity and staffing for the first heat wave or cold snap, beyond one overflow line.

**Keep:** The Leak 4 estimate cadence: one owner per estimate, thank-you the same day, a call on day 2, a financing check on day 5, close-out on day 14, and a Monday list of estimates over 7 days old by advisor. I would hand that to a newly acquired shop's GM on day one.
**Cut:** The four composite-review quote slides. They are labeled as invented, so they carry no weight, and they repeat what the section slide before each one already says. Keep one at most, or replace them with counts from the prospect's real reviews.


## law-firms

### Seat A: Managing partner of a 60-lawyer New Jersey firm (litigation, corporate and insurance defense mix, institutional clients on outside counsel guidelines and e-billing).

Overall 6 · book the call: **maybe** · stopped reading at: The invented example slide ($8,748 a year for each of 20 equity partners). I skimmed the 30-day plan and the call slide after that.

> The intake and billing slides describe my firm uncomfortably well, and the conflict-escalation and weekly late-entry steps are things my firm administrator could start Monday without a vendor. But a date slide that promises three handoffs and shows two, a fees-at-risk formula that assumes we write off every pre-open hour, a New York cite for my New Jersey firm, and a call built on Google reviews my GCs and carriers never write make me doubt the diagnosis would actually fit us.

**Top fixes**

1. *Three handoffs where a date gets lost*: Add the third handoff: a court notice, e-filing or opposing counsel email into docketing, with the rule-based deadline calculation and a second-person check. Then add a 'where your system stops' split naming the docketing tools. (A missing bullet on the date slide, in a deck telling me dates get dropped, is the first thing my litigation chair would screenshot. It undercuts everything after it.)
2. *What the time worked before a matter opens costs you*: Add an input for the share of pre-open time actually written off or written down (declined, conflicted out, rejected as late by e-billing) and multiply by it. Then restate the invented example as realization points or total firm dollars, not $8,748 per equity partner. (We park pre-open time and transfer it, so a formula that counts every hour as lost tells me the authors don't know how we bill. And $8,748 per partner is too small to move a partnership meeting.)
3. *The free 20-minute call*: Don't make public Google reviews the input for a firm whose clients are GCs and carriers. Offer to read a redacted week of intake-log timestamps or a list of e-billing rejection codes instead, or say plainly what you do when a firm has under 20 reviews. (A diagnosis built on a dozen consumer reviews misses the institutional clients this whole deck is about, so as written I'd skip the call.)
4. *Score your firm, 0 to 2 each*: Reconcile the 8 questions shown with 'score the 15 questions' in the 30-day plan. Add a key that says what 0-6, 7-11 and 12-16 mean and which leak a low score points to first. (I can't act on a score without knowing what good looks like, and the 8-vs-15 mismatch makes me think I'm missing a page.)
5. *A holding message can imply you took the matter*: Cite NJ RPC 1.18 alongside the NY rule. Put RPC 1.4 on the Leak 4 steps and RPC 1.5(b) on the engagement-letter step, and reference ABA Formal Opinion 512 and the NJ Supreme Court AI guidelines on 'Before you automate anything'. (My general counsel reads the rule cites before the advice. New Jersey cites show the deck was written for a firm like mine, and the AI references answer the first objection my partners will raise.)

**Wrong for my industry**

- 'Associates often start work before the number exists. That time gets written off.' -> At most firms pre-open time is parked in a pending or new-business code and moved once the number issues. It is lost mainly when the matter is declined or conflicted out, or when it posts too late for the client's e-billing window. As written it is overstated, and my CFO would say so in the first minute.
- 'Monthly fees at risk: A x B x C x D' -> This counts every pre-open hour as lost. It needs a write-off or write-down share as a fifth input, or the number is inflated.
- '[NY Rule 1.18]' -> For a New Jersey firm, cite NJ RPC 1.18. The principle is the same, but my general counsel checks the jurisdiction before reading the advice.
- 'We read your public Google reviews and sort them into the four leaks.' -> General counsel, claims managers and corporate clients do not post Google reviews. At a 60-lawyer firm the reviews are a dozen consumer-side matters, a thin and skewed sample that misses the institutional clients the rest of the deck is about.
- 'Intapp, Elite and Clio' -> At 60 lawyers the usual stack is Aderant, Elite 3E, ProLaw, Tabs3 or PCLaw, with Intapp or a homegrown conflicts tool. Clio reads small-firm, and leaving out Aderant suggests the deck was not written with mid-size firms in mind.
- 'Three handoffs where a date gets lost' lists only two -> The missing one is how the date gets into the docket in the first place: a court notice, eCourts filing or opposing counsel email, then the rule-based calculation. That is the handoff behind malpractice claims, and it is the one left out.

**Missing**

- Docketing systems and the rule-calculation step (CompuLaw, CourtAlert, LawToolBox, NJ eCourts notices). Leak 2 has no 'where your system stops' slide, unlike Leaks 1 and 3.
- RPC 1.4, the duty to keep the client reasonably informed. Failure to communicate is the most common grievance complaint, and it is the strongest argument for Leak 4.
- Collections and A/R aging after the invoice. The bill leak stops at the pre-bill, but realization is lost after the bill goes out too.
- Who owns each fix at a firm my size: the firm administrator, conflicts analyst, docketing clerk or billing coordinator. Not just 'one person'.
- A key for the scorecard: what a total out of 16 means and which leak to start with.
- ABA Formal Opinion 512 and the New Jersey Supreme Court's 2024 preliminary guidelines on lawyers' use of AI, on the 'Before you automate anything' slide.
- Who the authors are and any evidence they have done this inside a law firm. Nothing tells me why I should give them my systems list.

**Keep:** The intake 'Where your system stops' split: 'A partner sits on a hit for four days. Audit who acts on each alert. Do not buy a new alert.' With the second-reviewing-partner escalation step, it names our real bottleneck (a partner sitting on a conflict hit), not a software gap, and it is the slide I'd forward to my COO.
**Cut:** The four composite-quote slides. They are invented, honestly labeled as such, and use four slides to repeat what each section title already says. Keep at most one, or fold one line into each section slide.

### Seat B: COO of a 110-lawyer NYC firm who doubts any consultant understands law-firm intake and conflicts.

Overall 6 · book the call: **maybe** · stopped reading at: Leak 4 (A client who has to ask for an update is already unhappy); generic client-service advice, so I skimmed it and picked back up at the cost table.

> Better than the usual consultant deck: whoever wrote it knows a conflicts hit sits in a partner's inbox for days and that a holding message can create a Rule 1.18 prospective-client duty. But the conflicts escalation path would not clear anything, the pre-open write-off number would not survive my CFO, the 'three handoffs' slide lists two, and the call is prepped on Google reviews my institutional clients never write, so I would only book if the call ran on my own intake timestamps.

**Top fixes**

1. *The free 20-minute call*: Drop the Google-review read. Ask instead for a 90-day anonymized export of new-matter requests with four timestamps (request, conflicts cleared, letter signed, matter opened), no client names, and promise back the median days per stage and the stage that holds the most. (My clients do not write reviews; my leak shows in intake timestamps, and an anonymized timestamp file is something my GC would actually let out of the building.)
2. *The chain from request to matter number / What the time worked before a matter opens costs you*: Replace 'That time gets written off' with the pending-matter reality, and add an input E for the share of pre-open time later written off or never entered, so the formula is A x B x C x D x E. (One overstated line gives my CFO the reason to throw out the whole cost slide, and that slide is the reason I would forward this deck.)
3. *Speeding up the intake chain*: Make step 3 escalate an aged hit to conflicts counsel, the GC or the intake committee, not 'a second reviewing partner', and add a waiver/consent-letter and ethical-screen step. (This is the exact place I am testing whether you have sat in a conflicts meeting; get the owner wrong and I stop believing the rest.)
4. *Three handoffs where a date gets lost / Your first 30 days*: Add the missing third handoff (court or opposing counsel to docketing is the obvious one), change '15 questions' to 8, define 'week 1', and add score bands under the scorecard. (A COO reads small errors as a preview of how you would handle my data and my partners.)
5. *Where your system stops / A holding message can imply you took the matter*: Name the stack a 50 to 200 lawyer firm runs (Intapp Open/Conflicts, Elite 3E or Aderant, iManage or NetDocuments, CompuLaw) and add the NY Part 1215 engagement-letter rule beside Rule 1.18. (The right vocabulary is the fastest proof you understand law-firm intake rather than small-office practice management.)

**Wrong for my industry**

- 'Associates often start work before the number exists. That time gets written off.' -> Most firms my size park pre-open time on a pending or holding number and transfer it once the matter opens; it is not written off by default. The real exposure is time that never gets entered, write-downs because the client never authorized pre-engagement work, and work done before conflicts clear, which is an ethics and disqualification problem, not only a revenue one.
- 'Monthly fees at risk: A x B x C x D' -> Treats 100 percent of pre-open hours as lost. Without an input for the share actually written off or never recorded, the number is inflated and my CFO discards it in one sentence.
- 'Move a hit to a second reviewing partner after a time you set.' -> A substantive hit is resolved by the relationship partner of the existing client together with conflicts counsel or the GC's office, often with a waiver or consent letter. Handing it to some other partner does not clear it; escalation goes to risk management or the new business intake committee.
- 'Conflicts search, then a partner clears each hit.' -> In a 110-lawyer firm a conflicts analyst runs and triages the search and partners only see the hits that matter. The chain also skips waivers, ethical screens and intake committee approval, which is where my real days go.
- 'We read your public Google reviews and sort them into the four leaks.' -> General counsel and institutional clients do not leave Google reviews. For a commercial firm this is close to empty data and reads as consumer-practice framing (PI, family, immigration).
- 'Intapp, Elite and Clio can route an intake form and flag a hit.' -> Clio is a small-firm tool. Firms my size run Intapp Open/Conflicts with Elite 3E or Aderant, and docketing on CompuLaw or Aderant calendaring, none of which is named on the dates leak.
- '# Three handoffs where a date gets lost' -> Only two handoffs are listed.
- 'Pull the four numbers and score the 15 questions.' -> The scorecard has 8 questions, and 'rerun week 1' refers to a week the plan never defines.

**Missing**

- New York's written engagement letter rule (22 NYCRR Part 1215) next to the Rule 1.18 note; that is the NY rule my intake team actually works to.
- Lateral partner and lateral hire conflicts, the intake that hurts most in a NYC firm.
- Conflict waivers and consent letters, and ethical screens in iManage or NetDocuments.
- New business intake committee or risk approval, plus credit and KYC checks, as steps in the chain.
- A turnaround benchmark for matter opening, e.g. median days from request to matter number and which stage holds the most days.
- Billing in billing-partner terms: pre-bill (proforma) review, realization and write-downs as the metric, LEDES/UTBMS and the e-billing platforms clients push us onto.
- Bands for the scorecard: what a 6 versus a 14 out of 16 means.
- What happens to my numbers on the call, who sees them, and that no client names are needed.

**Keep:** The 'Where your system stops' split: 'A partner sits on a hit for four days. Audit who acts on each alert. Do not buy a new alert.' That is the one line that sounds like someone who has watched a real intake queue, and the Rule 1.18 holding-message note right after it is a close second.
**Cut:** The '$8,748 a year for each of 20 equity partners' framing. At NYC profits per partner it reads as a rounding error and makes the problem look small; show the firm-level annual figure and the realization points instead.

### Seat C: General counsel and risk-management partner at a 75-lawyer NJ/NY firm; reads anything touching client confidentiality, engagement letters and AI use for ethics problems.

Overall 6 · book the call: **maybe** · stopped reading at: finished, but skimmed from Leak 3 through Leak 4; 'Before you automate anything' pulled me back in

> It knows what intake, conflicts, docketing and outside-counsel-guideline billing actually look like, and the holding-message note and the 'before you automate' slide are the first vendor material I've seen that raises the confidentiality problem before I have to. But it never says who is asking or what they would do with our data, it cites one NY rule for an NJ/NY firm, and its fee-at-risk math would not survive our CFO, so I'd forward it to the COO with an 'NDA first, and I see the data terms' note rather than book the call myself.

**Top fixes**

1. *Before you automate anything*: Name the authorities (ABA Formal Op. 512, NJ Supreme Court AI guidelines, NYSBA AI Task Force) and tie the checklist to Rules 1.6(c) and 5.3. Then add one line on your own terms: NDA before any data, no client data needed, nothing we send goes into a model or is retained past the engagement. (This is the first slide a GC checks. Right now it hands me a vendor-diligence checklist and doesn't answer it for the vendor that wrote it.)
2. *What the time worked before a matter opens costs you*: Change input C to 'average pre-open hours written off' (from write-off or transfer reports, not timekeeping), and say plainly that pre-open time is often transferred, not lost. Add one line that work before conflicts clear is a risk exposure on top of the fee loss. (An overstated number tells finance the author doesn't know how pending time works, and it loses the risk partner's support too.)
3. *Three handoffs where a date gets lost*: Add the missing third handoff: e-filing notices (NYSCEF, NJ eCourts) landing in one attorney's inbox instead of docketing. Add a 'where your system stops' split naming CompuLaw or LawToolBox, and one line that docket control is what malpractice carriers price. (The title promises three and shows two, in the leak where a mistake becomes a claim. Fixing it turns a client-service point into a risk point I can take to the executive committee.)
4. *A holding message can imply you took the matter*: Cite NJ RPC 1.18 alongside NY Rule 1.18. Add a sibling step for a non-engagement letter when the firm declines. In 'Speeding up the intake chain', note that the engagement letter is required under NY Part 1215 and NJ RPC 1.5(b), not just good practice. (This slide is the best thing in the deck. Making it bi-state makes it something I would hand to our intake team as-is.)
5. *The free 20-minute call*: Say who you are in one line. Replace 'we read your public Google reviews' with something a business firm actually has, such as e-billing rejection reports or a client-feedback survey we share under NDA. Keep 'Nothing else', and say how 'your numbers' get to you without us sending financials cold. (Google reviews don't reflect how a 75-lawyer business firm loses clients, so the hook reads as built for a consumer practice. An anonymous sender asking for numbers is a call I would block, not book.)

**Wrong for my industry**

- 'Associates often start work before the number exists. That time gets written off.' -> Most firms hold pre-open time on a pending or unopened-matter number and transfer it once the matter issues; only part of it is written off. The bigger problem is work done before the conflict clears, which is a disqualification and confidentiality exposure, not just a billing loss.
- 'Monthly fees at risk: A x B x C x D' -> Treats every hour worked before the open date as lost. The input should be pre-open hours actually written off, times realized rate. Our CFO would cut this number in thirty seconds and the deck would lose the room.
- '[NY Rule 1.18]' -> We are an NJ/NY firm; NJ RPC 1.18 governs half our intake and is not cited. The engagement-letter step also skips the reasons the letter is mandatory: NY 22 NYCRR Part 1215 and NJ RPC 1.5(b).
- 'Three handoffs where a date gets lost' -> Only two handoffs are listed. In the leak where the stakes are malpractice, a missing bullet reads as careless.
- 'Pull the four numbers and score the 15 questions' -> The scorecard shows 8 questions, and 'rerun week 1' refers to a week the plan never defines.
- 'We read your public Google reviews and sort them into the four leaks' -> A 75-lawyer business firm has a handful of Google reviews, mostly from individual clients. The corporate GCs who hire us do not post about conflict clearance or e-billing rejections, so this is a consumer-firm method.
- 'Intapp, Elite and Clio' -> Aderant, common at our size, is missing, and Leak 2 names no docketing system at all (CompuLaw, LawToolBox), even though docketing is where the system-versus-person gap matters most.

**Missing**

- Who 'we' are and what work they have done for law firms. No name, no credentials, no NJ/NY bar familiarity.
- How the sender handles our data: an NDA, retention, subprocessors, and whether anything we share is put into an AI model or used to train one.
- The actual AI-ethics authorities: ABA Formal Opinion 512 (2024), the NJ Supreme Court's preliminary guidelines on lawyers' use of AI (2024), and the NYSBA AI Task Force report (2024).
- Vendor due diligence framed as Rule 1.6(c) and Rule 5.3, plus when informed client consent is needed before confidential information goes into a self-learning tool.
- A non-engagement (declination) letter step for matters the firm turns down after a conflict hit. It is a core intake risk control and pairs with the holding message.
- The malpractice angle on Leak 2: missed and miscalendared deadlines are a leading claim category, and our carrier asks about docket control and second-check procedures on the application.
- How AI-assisted work gets billed, since outside-counsel guidelines and Opinion 512 both speak to it.
- A 'where your system stops' slide for docketing in Leak 2, matching Leaks 1 and 3.

**Keep:** The note 'A holding message can imply you took the matter': no representation until the search clears and a letter is signed, and don't send confidential documents yet. It's correct, it's the risk partner's own instinct, and it is the reason I read the rest.
**Cut:** The four composite-quote slides. However honestly they are labeled, invented quotes are not evidence and they take four slides. Fold one line of each into its section slide.


## property-management

### Seat A: Owner of a New Jersey property management firm running 2,400 residential doors plus 30 HOAs, on AppFolio.

Overall 6 · book the call: **maybe** · stopped reading at: finished

> The four leaks are real at my shop. My maintenance director could set up the not-to-exceed plus photo approval and the written emergency list for the answering service on Monday, and the deposit and source-of-income notes tell me somebody checked New Jersey law. But the deck never says AppFolio, gives my 30 associations one line, and every quote and dollar figure in it is invented, so I'd take the call to see how my Google reviews sort, not because I believe they've fixed this for a firm my size.

**Top fixes**

1. *Your system shows what happened, not why*: Name the systems. Add one slide that maps each leak to what AppFolio (and Yardi/Buildium) already does: auto-acknowledgment, maintenance limits, statuses, owner packet notes, and its built-in AI for maintenance triage and leasing replies. Then say exactly what is still left for a person. (I already pay AppFolio for AI. If the deck doesn't know that, I assume the call is a pitch for something I already own.)
2. *Leak 4: The person left in the dark*: Add an association version of the leaks. Board approval of repairs against the budget, violation and ARC letter turnaround, updates between meetings, plus a New Jersey PREDFDA/Radburn note the way the deposit note is done. (30 boards is a separate book of business. Each one votes on my contract every year, and that is the client I lose without warning.)
3. *What the leaks cost, on your own numbers*: Put the math on the slide and label whose money it is. Doors lost x fee x 12 = firm revenue. Extra vacancy days x leases x rent / 30 = owner loss, of which my fee is a percentage. Failed visits x cost per truck roll = my cost. Then give one total line. (A table of blanks isn't a calculator. I'll fill it in only if it gives me a number I can take to my partners.)
4. *Score yourself in ten minutes*: Define 0, 1 and 2 for each question. Add bands for the total (for example 0-6, 7-11, 12-16) and say which leak to start on when scores tie. (Without a key I score a 9 and have no idea whether that is good or bad, so the scorecard leads nowhere.)
5. *Leak 2: The visit that missed its window*: Replace the composite quotes with a measured number. Add the New Jersey turnover reality to the fixes: CCO and lead-safe inspection scheduling, and the one-day entry notice in the confirmation text. Also fix the 'three pieces' title and the 'new owner' wording in the 30-day plan. (Made-up quotes are a slide I skip. In New Jersey my vacancy days go to town inspection scheduling, and a deck that knows that would earn the call.)

**Wrong for my industry**

- 'Return the deposit with interest, or an itemized list of deductions, within 30 days' -> under N.J.S.A. 46:8-21.1 it is the balance with interest AND an itemized list of deductions, by personal delivery or registered/certified mail. 'Or' reads like I get to choose one. It also skips the 5-day rule after a fire, flood, condemnation or evacuation.
- New Jersey deposit note placed under Leak 3 (vendor bills) -> nothing on the slide connects it to move-out chargebacks, so it reads like it landed in the wrong section.
- 'Do not hold every vendor for the owner, build three pieces' -> the title is garbled, and it promises three pieces and then lists four steps.
- 'Week 3: a new owner takes the second leak' -> in this business 'owner' means the property owner. A staff lead or manager takes a leak. My COO would read this as a client.
- 'Tell the board the same plain way' -> running an association is not owner reporting. The board approves spend against a budget and contracts, under NJ PREDFDA/Radburn meeting and election rules, and it votes on my contract. One line on a step slide doesn't cover it.
- 'What the leaks cost' table -> it mixes owner money and firm money without saying which is which. Vacancy days cost the owner rent, and I lose my percentage and the leasing fee. Lost doors cost me the management fee. The table gives no formula to combine either.
- 'Residents and owners don't leave over the work' -> residents mostly leave over rent increases and life events. The churn that costs me is owner terminations and boards not renewing. The opening claims more than the deck can source.

**Missing**

- Anything about AppFolio, or Yardi, Buildium or Rent Manager: which of these fixes my system already does (portal auto-acknowledgment, property maintenance limits, work order statuses, owner packet notes, AppFolio's own AI triage and leasing tools) and what is still left for a person or an outside build.
- An association lane: what the four leaks look like for an HOA board, such as repair approvals against the budget, violation and ARC letters, resale certificates, and board updates between meetings.
- The New Jersey turnover items that actually cause my vacancy days and missed visits: the municipal Certificate of Continued Occupancy inspection, lead-safe certification at turnover, and the one-day entry notice rule for multiple dwellings.
- A key for the scorecard: what 0, 1 and 2 mean, and what a total out of 16 tells me.
- The formulas behind the cost table, so the blanks produce a number.
- Any proof the author has done this for a firm of several thousand doors: one anonymized before/after, or who is on the call.
- Repeat work orders and recalls, plus vendor scorecards, as part of Leak 2.

**Keep:** The Leak 3 fix: a not-to-exceed amount on every dispatch, stop and send the owner timestamped photos when the vendor finds more, an emergency carve-out in the management agreement, and the approved estimate beside the final invoice. That ends owner billing disputes, and I can put it into my agreement and my work orders this month.
**Cut:** The two composite-quote slides in Leaks 2 and 3. The deck admits the quotes are made up, so they add nothing. Replace each with one number or cut it.

### Seat B: VP of operations at a 2,400-door NJ property management firm; owns maintenance dispatch, the vendors and the after-hours line.

Overall 6 · book the call: **maybe** · stopped reading at: What the leaks cost, on your own numbers

> It's my world and it's honest: the water-stain call logged routine, the $400 estimate that lands at $900, the ticket closed on a no-access visit all happen in my shop every week. But at 2,400 doors I already run NTEs, a written emergency list and an emergency carve-out, the deck never touches my vendors or what the after-hours line actually costs, and the cost table hands me six blanks with no math, so the only reason I'd take the call is to see what my Google reviews say.

**Top fixes**

1. *What the leaks cost, on your own numbers*: Give each row its formula and carry the invented example through all of them: owner doors lost x fee x 12; extra vacancy days x leases per month x 12 x (rent / 30); failed visits x (trip charge + tech hour). Then total them. Drop the 'extra vacancy days from slow replies' input or say how to attribute it, because I can't split vacancy days by cause from inquiry timestamps. (Six blanks with no math gives me nothing to bring to my COO. The call promises 'rough monthly cost on your numbers,' so the deck should show me how that number is built.)
2. *Fixing unreturned requests*: Replace 'write the emergency list down' with the triage questions the answering service must ask (is water actively dripping, is it coming through a ceiling, is heat out or below the legal minimum, is power out, is there a gas smell) and one escalation rule: any water, heat, gas or power answer pages the on-call tech, whatever the resident chose as the category. Tie it to NJ heat season. (At 2,400 doors we already have a list. Your own water-stain example fails at triage, not at the list, and from now to May 1 'no heat' is most of my after-hours line.)
3. *Leak 2: The visit that missed its window*: Add one slide on vendors: response time, first-time fix and recall rate by vendor, COI on file, and days-to-pay. Add 'never close a ticket on a no-access visit, reschedule it' as a step. (Half my missed windows are a third-party vendor who never logs into our portal. A deck about dispatch that skips the vendor reads like it was written from the leasing office.)
4. *Do not hold every vendor for the owner, build three pieces*: Retitle it as a full sentence that says what it means, e.g. 'Cap every dispatch and get every overage approved in writing.' The title says three pieces and the slide has four steps, so make them match. Throughout the deck, swap 'owner' for 'a named lead' wherever it means an internal person. (I read the title three times and still wasn't sure what 'hold every vendor for the owner' means, and in my business 'owner' is the client.)
5. *The free 20-minute call*: Merge this slide with the closing call slide so the ask appears once. Add one line on who is on the call and what they've done for a property manager. Either drop 'send your portfolio manager names' or say why you need them. (Two call slides back to back feels like a pitch. I'd give 20 minutes to someone with proof, and asking for my PMs' names before I know who you are reads like you're prospecting my staff.)

**Wrong for my industry**

- "Name one owner and one backup per request type" and "Week 3: a new owner takes the second leak" -> in property management "owner" means the property owner, the client. It reads like you're handing a leak to a client. Say "a named lead" or "one person".
- "No clock runs on any of it" -> overstated for a firm my size. Anyone on AppFolio, Yardi or Rent Manager at 2,400 doors has work-order aging. The gap is that nobody gets alerted on it after hours or on weekends, not that no clock exists.
- "Return the deposit with interest, or an itemized list of deductions, within 30 days" -> it isn't "or". The balance with interest goes back together with the itemized list of what was deducted, by personal delivery or registered or certified mail. Also, a tenant deposit rule doesn't belong in a leak about owners being billed for repairs they never approved.
- "An auto-reply that says 'no vouchers' is an exposure" cited to 42 U.S.C. 3604(c) -> the source-of-income exposure comes from the NJ Law Against Discrimination. The federal Fair Housing Act doesn't list source of income, so the federal cite overreaches. It's also a leasing point sitting in the middle of the maintenance-request leak.
- "Tell the board the same plain way" -> which board? Rental management has owners, not boards. It reads like association management slipped in with no setup.
- "Acknowledge every request the minute it arrives, with a time you will meet" -> the portal already auto-acknowledges. Promising a time before triage and before I know vendor availability is exactly how the missed window in Leak 2 gets created.

**Missing**

- After-hours line economics: what share of after-hours calls are true emergencies, what after-hours trip charges cost, the on-call tech rotation, and the triage script the answering service reads from.
- The vendor side: a vendor scorecard (response time, first-time fix, recall rate), COI tracking, and pay speed. Vendors put slow-paying managers at the back of the line, and that drives missed windows more than resident reminders do.
- Make-ready and unit turn time as the vacancy driver. Turns cost far more vacancy days than leasing reply speed.
- NJ maintenance rules I live under right now: heat-season minimums (Oct 1 to May 1) driving 'no heat' calls, the lead-safe inspection requirement for pre-1978 rentals at turnover, and entry-notice language for scheduled visits.
- Any named system (AppFolio, Yardi, Rent Manager, Buildium, Property Meld, LeadSimple) and where in it each fix lives.
- A key for the scorecard: what a total out of 16 means and where to start.
- Who is behind this deck and one line of proof that they've done it with a property management firm.

**Keep:** Leak 3's fix: a not-to-exceed ceiling on every dispatch, a timestamped overage request with photos, and the approved estimate printed beside the final invoice on every work order. I could run that variance check on Monday, and it's the owner complaint I field most.
**Cut:** The two composite-quote slides. They're honestly labeled as invented, but that's exactly why they don't land. Either show real patterns from public reviews (you say you'll read mine anyway) or cut them and get two slides back.

### Seat C: Seasoned regional property manager running several thousand doors across multiple offices, who thinks most 'AI for property management' is a chatbot that annoys residents.

Overall 6 · book the call: **maybe** · stopped reading at: What the leaks cost, on your own numbers

> This is the first 'AI for property management' piece I've read that doesn't try to put a bot in front of my residents, the four leaks are the real ones, and 'In Progress for ten days' describes my Monday. But half the fixes already sit in my management agreement and my PMS on paper, the quotes and the dollar example are made up, and I still can't tell what you would actually do for me after the 20 minutes, so it's a maybe.

**Top fixes**

1. *The free 20-minute call*: Merge this slide into the renderer's closing call slide, which says the same thing, and use the freed slide to say plainly what the help is: what gets drafted, what a person checks and sends, and the line you never cross (no unsupervised bot talking to residents). (My whole objection is the resident chatbot. The deck earns trust by not pitching one, then leaves me guessing what I'd be buying, and that is the question that decides whether I give you 20 minutes.)
2. *Fixing unreturned requests / Your first 30 days / Before you automate anything*: Replace 'owner' for internal staff with 'lead' or 'point person' everywhere, and keep 'owner' for the property owner only. (In my industry 'owner' is the client. 'A new owner takes the second leak' made me stop and reread, and a COO forwarding this will get the same confusion.)
3. *What the leaks cost, on your own numbers*: Split 'Owner doors lost' by reason, count only terminations for service, and add a one-line formula under the table for each cost (fee lost, vacancy days x daily rent, failed visits x trip cost). (Owners who sold aren't a service leak. Without the split the number is inflated, and without a formula a table of blanks is homework I won't do from a deck.)
4. *Fixing unreturned requests*: Add priority tiers (emergency, urgent, routine), each with an acknowledgment, response and completion target, and name the on-call rotation as the person the answering service pages. (Every ops person I know runs maintenance on tiers. A blanket 'a time you will meet' for every request reads like it was written by someone who hasn't worked a Saturday on-call.)
5. *Do not hold every vendor for the owner, build three pieces*: Fix the title to match the four steps, reframe from 'build' to 'enforce and document' (the approval limit and carve-out already sit in most PMAs), and move the NJ deposit note to Leak 4 next to the move-out milestone. (A count error in a slide title is the kind of sloppiness that makes me doubt the legal citations too, and the deposit note confuses an owner bill with a resident charge.)

**Wrong for my industry**

- 'Name one owner and one backup per request type' / 'one named owner per leak' / 'Week 3: a new owner takes the second leak' -> in this business 'owner' means the client who owns the property. Read cold, it sounds like you're handing the leak to the landlord. Call the internal person a lead or a point person.
- 'Owner doors lost in the last 12 months | Termination log' and the $105,600 example -> a big share of lost doors are owners who sold the property, not owners who fired us. If the input counts every termination, the leak cost is inflated and my COO will throw the sheet out.
- 'Do not hold every vendor for the owner, build three pieces' -> the slide lists four steps. Every management agreement I've signed already has a maintenance approval limit and an emergency carve-out, so 'build' overstates it. The gap is enforcement and paper trail.
- 'New Jersey deposit rules bite here' under Leak 3 -> Leak 3 is about owners approving vendor invoices, and deposit deductions are a resident move-out charge. Putting the note here mixes up whose bill it is.
- 'no vouchers' cited to [Fair Housing Act, 42 U.S.C. 3604(c)] -> federal law doesn't protect source of income. The exposure comes from NJ LAD (and NYS/NYC if you cover New York). Leaning on the federal cite overstates it.
- 'Few request types alert a dispatcher' -> a firm my size has no dispatcher on Saturday night. The answering service pages the on-call tech or the on-call maintenance supervisor.
- 'Acknowledge every request the minute it arrives, with a time you will meet' -> routine work orders run on tiered SLAs. Promising every request a time at intake, with no tiers, is how you break commitments.
- 'Tell the board the same plain way.' -> a board means association management, which is a different business from rental management. It shows up with no setup.

**Missing**

- What the help actually is: what gets drafted by software, what a person always sends, and what is never automated (no bot answering residents on its own).
- Priority tiers (emergency / urgent / routine), each with a response and a completion target, plus the after-hours on-call rotation.
- The systems I actually run (AppFolio, Yardi, Buildium, Rent Manager, Entrata, or a maintenance layer like Property Meld) and where each fix lives in them.
- The workload root cause: doors per property manager or coordinator. Slow replies usually mean someone is carrying 150+ doors.
- Unit turns and make-ready time, which is the biggest vacancy leak I see and which the deck never mentions.
- In-house maintenance techs versus third-party vendors. The Leak 2 and Leak 3 fixes assume vendors.
- New York rules if this is meant for a Tri-State operator (the 14-day itemized deposit statement), and notice-of-entry rules for the Leak 2 visit.
- Score bands for the 0-16 scorecard, so I know whether a 9 is bad.
- One real example from a firm like mine, even anonymized.

**Keep:** Leak 4's split slide, 'Your system shows what happened, not why', with 'Part on backorder, new date Thursday' written by a person or drafted and checked by one. That is exactly where my portal fails residents, and it's the right place for software: drafting the note, not answering the resident.
**Cut:** The two composite quote slides in Leak 2 and Leak 3. Made-up quotes labeled as made up add nothing. Use real anonymized public review lines or drop the slides.


## real-estate

### Seat A: Owner and broker of record of a 160-agent, 5-office residential brokerage in North Jersey

Overall 7 · book the call: **maybe** · stopped reading at: Leak 3 composite quote slide. I skimmed from there and picked back up at the scorecard.

> This is the first vendor deck I've read that knows a company lead from an agent's own lead, cites the CIS rule and attorney review correctly, and tells me to audit what I already pay for before buying anything. But four slides of made-up reviews and an invented $21,000 payoff across four offices give me no reason to spend the 20 minutes, so I'd book only if my COO pulls our untouched-lead numbers first and they look bad.

**Top fixes**

1. *In an invented example, four weak offices leave about $52,000 a year*: Work the arithmetic on the slide for a firm shaped like mine (5 offices, ~160 agents): company leads a month x share answered late x close rate x company dollar after split and portal fee. Show each step. If the honest answer is small, say so, but show where it comes from. (I can't believe or scale a result whose math I can't see, and $21,000 of profit across four offices reads as not worth my time or yours.)
2. *The composite quote slides under Leaks 1-4*: Replace them with real, anonymized excerpts from public Google reviews of NJ/NY brokerages, or cut them to one slide. The call promises you read reviews, so prove it here. (Four slides of invented quotes in a row read as filler, and I already know what my clients complain about.)
3. *Leak 4: the 3 business days slide and 'Silence after accepted offer reads as trouble'*: Swap the 3-day hero number for the real North Jersey sequence: attorney review that runs past three days, inspection, mortgage commitment, town CO and smoke certificate, title, clear to close. Say what the TC owns and what the agent owns at each step. (Every NJ licensee knows the 3 days. What I don't have is a clear map of who goes silent during the stretch my clients actually call about.)
4. *Leak 3: Every number is a dated document, not a text*: Add the NJ-specific lines that move a seller's net: realty transfer tax, the mansion-tax change, prorations, and municipal resale inspection costs. Make them standard caveats on every estimate. (Those lines are where 'the agent said we'd net more' actually comes from in Bergen and Essex, and naming them shows you know my market.)
5. *The free 20-minute call*: Say in one line who you are and what 'the build' is. Replace 'No price in writing' with a range or a size band. (I get pitched by proptech vendors every week. I won't give 20 minutes to someone whose product and fee I only learn on the call.)

**Wrong for my industry**

- Audience line and 'Your first 30 days' ('principal broker', 'managing brokers') -> In New Jersey the titles are broker of record and branch office manager. 'Principal broker' is another state's term, and it tells me the deck wasn't written in Jersey.
- '3 business days of attorney review before a New Jersey residential contract becomes final' -> Right on paper. In North Jersey practice, attorney review routinely stays open a week or more while the attorneys trade disapproval and modification letters. That stretch is the real quiet period, and the hero number understates it.
- 'A bot that qualifies a buyer may start a clock' -> The CIS is a delivery trigger: hand it over before you discuss motivation or ability to buy. It isn't a clock. The point is right but the title muddles it.
- 'Post an office number to call at open houses' -> Our yard signs and open-house signage already carry the office name and number. The step needs to say where the number goes and who picks up on a Sunday at 1.

**Missing**

- Transaction coordinators and the transaction platform (dotloop, SkySlope, Brokermint). My first answer to 'the deal went quiet' is 'my TC handles that', and the deck never says why that isn't enough.
- ShowingTime. It already sends seller showing and feedback reports, so tell me where the gap is instead of telling me to build a weekly seller report.
- The North Jersey net-sheet surprises: realty transfer tax, the 2025 mansion-tax change landing on sellers, tax prorations, and the town resale CO and smoke/CO certificate fees and delays.
- The cost of Leak 2 in the worksheet: expired or withdrawn listings that relist with a competitor. That is where a seller leak shows up in my company dollar.
- How agents will react. These are independent contractors, and a published untouched-lead list by agent is a retention and recruiting question for me, not just an ops step.
- One line on who is behind this and what 'the build' is.

**Keep:** The Leak 1 steps: put the re-route rule on company leads only and write it into the agent policy, name one queue owner per office, and have office managers read the untouched-lead list every Monday. I can do that this week with the kvCORE I already pay for.
**Cut:** Three of the four composite quote slides (Leaks 2-4). One set makes the point.

### Seat B: Director of operations at a 160-agent, 5-office New Jersey brokerage; I run the CRM, lead routing and the transaction coordinators.

Overall 7 · book the call: **maybe** · stopped reading at: Leak 3, at the third composite quote slide. I skimmed until the scorecard table pulled me back, then dropped again at the invented $52,000 slide.

> This is the first vendor deck I've seen that knows a company lead from an agent's own lead, names the Follow Up Boss and kvCORE claim timers, and cites the CIS and the three-day attorney review, so I'd run the Leak 1 audit and the scorecard Monday without calling anyone. I'd book the call only if you looked at my CRM timestamps instead of our Google reviews, told me what actually gets built, and sized the example to a shop like mine instead of an invented $21,000.

**Top fixes**

1. *The free 20-minute call*: Replace 'we read your public Google reviews' with a read of my CRM lead-response export and untouched-lead list, sent ahead or pulled on screen. Add one line on what gets built after the call. (Google reviews won't find my biggest leak and my timestamps will. And I need to know what I'm buying before I give up 20 minutes.)
2. *In an invented example, four weak offices leave about $52,000 a year*: Rerun the example for a 150 to 200 agent, five-office brokerage using the close-rate gap (prompt minus late), and show the arithmetic in one line under the number. (An invented $21,000 spread over 'four weak offices' makes me think the fix isn't worth a meeting. A gap-based number at my size would hold up when my broker of record checks it.)
3. *The four quote slides (Leaks 1-4)*: Cut them to one quote slide for the whole deck, or swap the composites for real anonymized review lines with platform and month. (Four slides of invented quotes, each with the same disclaimer, cost me a minute and tell me nothing I don't already hear from sellers every week.)
4. *Silence after accepted offer reads as trouble*: Name the transaction coordinator as file owner and the transaction system as where milestones live. Make 'out of attorney review' the first milestone, and spell out who updates the client once the attorneys take over. (That's my TC team and my NJ process. Without it, Leak 4 reads like it was written for a state with no attorney review.)
5. *Audit the rule first, then name who reads the exceptions*: State the claim window to set in minutes for company leads, a separate after-hours rule, and a note that portal leads carry the portal's own response rules. (I can't set a re-route rule without a number, and Zillow Flex is already grading my agents on speed whether I set one or not.)

**Wrong for my industry**

- "The principal broker owns the numbers" (Your first 30 days) -> New Jersey says broker of record. Principal broker is another state's title, and it tells me the deck wasn't written for NJ end to end.
- "Leak 1 is late leads x close rate x company dollar" -> late leads still close some of the time. The cost is late leads x (prompt close rate minus late close rate) x company dollar. As written it overstates the leak, and my broker of record will catch that in the first minute.
- "We read your public Google reviews and sort them into the four leaks" -> our clients review the agent on Zillow, Realtor.com and RateMyAgent. Office-level Google reviews are thin and mostly friends and family, so they can't size my top leak or put a monthly cost on it.
- "Follow Up Boss, kvCORE and Lofty" -> kvCORE has been sold as BoldTrail since 2024. It's minor, but anyone who sat through the rebrand notices the old name.
- "A bot that qualifies a buyer may start a clock" -> the CIS is a delivery trigger, not a clock, and TCPA consent is a separate rule. The title blurs two different obligations my compliance person would want kept apart.

**Missing**

- Transaction coordinators. 'Name an owner for every file' is my TC team, and Leak 4 never names them or where milestones actually live (SkySlope, dotloop, Brokermint, Lone Wolf).
- A target response time for the re-route rule: minutes for company leads during business hours, plus a separate after-hours rule.
- How to see seller and client messages agents send from their personal cells. Most never reach the CRM, so a 'no seller message in seven days' dashboard shows silence that isn't real.
- ShowingTime or the showing-feedback system as the data source for the weekly seller report.
- Portal lead rules (Zillow Flex, Realtor.com) in Leak 1. The portals already grade my agents on speed, and their referral fee is in the company-dollar math.
- The NJ attorney handoff: once attorneys take the file, who tells the client what. North Jersey closes with attorneys and South Jersey often with title companies only.
- One slide on what Auctus actually builds or runs after the call. The deck says 'automation' and 'the build' but never says what the automation does.
- A worked example at 150 to 200 agents and five offices, or at least the formula run at that size.

**Keep:** The Leak 1 steps with the split slide in front of them: the CRM already alerts and nobody checks that anyone acted. Audit the claim timer, re-route company leads only and put it in the agent policy, one queue owner per office, and a Monday untouched-lead list by agent. Re-routing company leads only is the line that tells me you've dealt with agents.
**Cut:** The composite quote slides. Keep one at most, because four repeats of 'composites, not real reviews' undercut the honest tone the rest of the deck earns.

### Seat C: Managing broker of a 40-agent office; has sat through every proptech pitch since 2015 and trusts none of them.

Overall 6 · book the call: **no** · stopped reading at: finished, but skimmed from the Leak 2 composite quotes onward (read the steps, skipped the quotes) and checked out at the invented $52,000 statement

> This is the first proptech deck in years that didn't try to sell me a new CRM. The Leak 1 audit and the Monday untouched-lead list are things my office manager can start this week. But the quotes are made up, the dollar example is made up, no brokerage is named as having done this, and 'no price in writing, quoted on the call' is what every vendor since 2015 has told me, so I'll run the steps myself and skip the call.

**Top fixes**

1. *The free 20-minute call*: Replace the Google-review read with a data ask. I send a 90-day CSV export of company leads (created time, first contact time, source, agent), and on the call you hand back my late-lead count and my Leak 1 dollar. State in one line what 'the build' is and give a price range in writing. (Reviews can't produce the 'rough monthly cost' the slide promises, and 'no price in writing' is the oldest proptech tell there is. A real number from my own data is the only thing that would get me on the phone.)
2. *Fill in your numbers / the $52,000 statement*: Define a late lead (for example, first human contact after X minutes in business hours or Y minutes after hours). Then fill the worksheet with the invented example's actual inputs so I can see the $52,000 come out of the formula. (As it stands, the number has no math behind it and my late-lead row has no threshold. I won't trust a figure I can't recompute with my own CRM.)
3. *Leak 2 and Leak 4 steps*: Add one step that names the channel where client messages must happen to be counted: CRM texting with logging, the transaction platform's client portal, or a TC cc on every update. Say plainly that personal-cell texts are invisible to the brokerage. (Without that step, both seven-day dashboards show nothing in my office, and the first managing broker who tries it will conclude the whole deck doesn't work.)
4. *The four composite quote slides*: Cut them, or swap in real public review excerpts with names removed and the source listed. One slide of real quotes beats four of invented ones. (A vendor promising to read my real reviews opens each leak with fake ones. That's four slides of fiction in a 10-minute read, and the 'not real reviews' line under each one keeps reminding me.)
5. *Your first 30 days*: Name the leading metrics to compare in Week 4: median first-response time on company leads, the share of listings with a weekly seller update, and the share of files messaged in the last seven days. Add a one-office variant that compares teams, or before-and-after weeks, instead of offices. (Nothing in closings moves in two weeks, so 'keep what moved' has nothing to read. And a single 40-agent office has no comparison offices.)

**Wrong for my industry**

- Leak 3: 'A net sheet said one thing on the phone. The lender said another.' and 'points to the lender's Loan Estimate' -> a net sheet is a seller document and sellers never get a Loan Estimate. The buyer's cost estimate ties to the LE. The seller's net sheet ties to the title or settlement agent's figures and the payoff. Mixing the two tells me the writer hasn't sat at a closing table.
- Leak 2 step 2 'dashboard of listings with no seller message in seven days' and Leak 4 step 5 'Show files with no client message in seven days' -> my agents text sellers and buyers from their personal cells. No CRM or transaction platform sees those messages, so both dashboards show nothing unless messages go through a brokerage channel, and the deck never says which one.
- The free 20-minute call: 'We read your public Google reviews and sort them into the four leaks' -> a brokerage's Google profile has a handful of five-star reviews that agents asked their friends to post. The complaints sit on agent-level Zillow and Realtor.com profiles, and the worst leak is the lead who never called back and never wrote a review. Reviews also can't give you 'its rough monthly cost'. That number needs my CRM timestamps.
- Your first 30 days, Week 4: 'compares pilot offices with comparison offices. Keep what moved.' -> an online lead takes months to close. Two weeks after a fix, closings and company dollar can't have moved. Only response time and update counts can, and the deck doesn't say to measure those.
- Bot note: 'Autodialed or prerecorded calls to cell phones need prior express consent' -> that understates it for lead follow-up. Marketing calls and texts by autodialer or prerecorded voice need prior express written consent, and the FCC now treats AI-generated voices as artificial voice. Also, 'may start a clock' doesn't tell me which clock.
- Leak 1 and Leak 4 legal notes cite New Jersey only (CIS, 3-day attorney review) -> a New York office works from the DOS agency disclosure form and an attorney-drafted contract after a memo of sale, with no 3-day review. There the quiet period before contract signing runs weeks, and that's where Leak 4 actually happens.
- 'Follow Up Boss, kvCORE and Lofty' -> minor: kvCORE has been sold as BoldTrail since 2024. Using the old name dates the deck.

**Missing**

- Who you are and one real brokerage where this moved speed-to-lead or seller updates. There is no proof anywhere in the deck.
- A definition of a 'late' lead: minutes during business hours and after hours. I can't fill in the worksheet's 'answered late or never' row without one.
- Portal leads. Zillow Flex and Premier Agent already track response time and take leads away from slow agents, and those leads carry the referral fee the worksheet asks about.
- Transaction coordinators. Most offices my size have an in-house or outsourced TC who already owns milestone updates, so Leak 4 should start with the TC.
- The systems for Leaks 2 and 4. Leak 1 names CRMs, but there's nothing on ShowingTime or BrokerBay (which already send sellers feedback) or on dotloop and SkySlope (where the file lives).
- Fair housing alongside TCPA in the bot note. A bot that qualifies buyers raises screening and steering risk, not only consent.
- What to do when the top producer ignores the re-route rule and the Monday list. The agents doing 80% of my volume are the ones who won't comply.
- A one-office version of the 30-day plan, and what 'the build' actually is, with a price range.

**Keep:** Leak 1's 'Your CRM already alerts, and nobody checks that anyone acted' plus its steps. Audit what's already turned on, re-route only company leads and write that into agent policy, and give managing brokers a Monday untouched-lead list. It respects that my agents are independent contractors and doesn't ask me to buy software.
**Cut:** The four composite quote slides. They take four of about 30 slides and are labeled as invented on the slide itself.


## title-escrow

### Seat A: President and owner of a 25-person NJ title agency, 3 offices (attorney-driven North Jersey plus escrow closings in the south office), on SoftPro Select.

Overall 7 · book the call: **maybe** · stopped reading at: finished

> This is my world: CCOs, payoff letters, CTC to a balanced CD, attorneys who quietly stop sending orders, and the seven-business-day board is something my closing managers could start Monday in SoftPro. I'd take the call only if it runs on my order log by source, not my Google reviews, because the attorneys and lenders who feed me files don't write reviews, and two slides tell me SoftPro can't do things I know it can.

**Top fixes**

1. *What you get from the free 20-minute call*: Drop public Google reviews as the input. Ask for a 90-day SoftPro order-by-source export and show me which attorneys, lenders and agents sent fewer files, priced at my net fee. (Title referrers don't write Google reviews, and 'your rough monthly cost on your numbers' doesn't follow from an office list plus reviews. Show me which of my attorneys went quiet and I book.)
2. *Leak 1 (the 40% slide) and the scorecard*: Move the wire-change stat and the phone-confirmation question into Leak 3 next to 'reverify payoff by phone before any wire', and retag that scorecard row under Figures. (It confuses callback verification with returning calls, and it buries the one risk I lose sleep over inside a customer-service leak.)
3. *The four 'What your system does / Where it stops' splits*: Reframe them as setup gaps, not software limits. Name the actual SoftPro lever: the attorney contact on milestone automation, a custom original-closing-date field, a no-activity Process Automation rule, a fee-quote vs settlement-statement variance report. (Anyone who runs SoftPro knows it can do most of this. Overstating the limits costs you trust in the first leak, and naming the exact setting makes the deck usable this week.)
4. *Price your worst leak in your own numbers / invented example*: Show the formula that turns the six inputs into dollars, apply the contribution margin the worksheet asks for (the example uses the gross net fee), and add a second line for the slipped-closing leak: closings a month x late share x cost per reschedule. (Right now the worksheet asks for margin and closing data that the math never uses, and only one of the four leaks gets a dollar figure.)
5. *Score your agency before you spend a dollar*: Add score bands (for example 0-5, 6-11, 12-16) with one line each on what they mean, match the leak tags to the leak names, and add one row for referrals from realtors and lenders. (A scorecard with no read-out is a dead end. I need to know whether my number is a problem before I pick up the phone.)

**Wrong for my industry**

- 'SoftPro and Qualia can send milestone emails... The attorney is not on the distribution' (Leak 1 split) -> That's how we set it up, not where SoftPro stops. The buyer's and seller's attorneys sit on the contacts screen and can be added to any automated email. Calling it a system limit tells a SoftPro shop you haven't used it.
- 'It will not write a plain sentence for the attorney or flag a stale file' (Leak 4 split) -> SoftPro Process Automation and a custom report can flag a file with no activity in X days. The gap is that nobody wrote the rule, not that the software can't.
- The 40% wire-change slide sits inside Leak 1, and the scorecard tags the wire-confirmation question 'Callback' -> Calling back to verify a wire is a fraud control. It has nothing to do with the return-the-attorney's-call problem. Putting them together muddles both, and wire fraud is the one my underwriter and my E&O carrier actually ask me about.
- 'Your title fees are over the estimate and I have to cure it' (Leak 3) -> In NJ the premium is a filed rate. What usually blows tolerance is a lender LE built on a stale or wrong quote, or endorsements and municipal search or CCO fees added late. The slide implies our number moved, when more often our quote was never used.
- 'Answer in minutes and copy the attorney' (Leak 1 steps) -> Mild. On a South Jersey escrow closing there's often no attorney on the file, so the realtor and the loan officer are the ones to copy.

**Missing**

- Realtors as a referral source, and the North Jersey attorney-closing vs South Jersey escrow-closing split. My offices don't run the same way.
- Post-closing: recording rejections, final policies sitting unissued, and unrecorded discharges. NJ has an affidavit-of-payment route for those, and the deck gives them one line.
- The labor cost: processor hours spent answering 'where are we' calls. The deck only prices lost referrers.
- The real NJ stall causes named in the quiet-file leak: municipal tax and utility searches, CCO and smoke or CO certificate inspections, open permits.
- Score bands for the scorecard. I score myself a 9 out of 16 and don't know whether that's bad.
- Any real evidence: one anonymized title agency's before and after, even a single number.
- Purchase vs refi mix. My net fee per file is very different between the two, and the worksheet uses one average.

**Keep:** 'Watch the next seven business days every morning': keep the original closing date as its own field, run a daily board with package and CD status, and call the same day when no CD is out six to seven business days before closing. I'd hand that slide to my three closing managers Monday.
**Cut:** The four composite-quote slides. They're labeled as invented, so each one adds a slide and no information. Fold one line of each into its Leak section slide.

### Seat B: Closing and escrow operations manager at a 25-person NJ title agency; schedules closings and chases lender conditions.

Overall 6 · book the call: **maybe** · stopped reading at: Price your worst leak in your own numbers

> It talks the way my office does: CTC, CD, CCO, payoff letters, SoftPro, discharge. The seven-business-day board and the original-closing-date field are things I can set up Monday without asking anyone. But it files wire verification under the wrong leak, never mentions lender conditions, and the call depends on Google reviews that my attorneys and loan officers never write, so I'd hand the scorecard to my owner and let him decide about the call.

**Top fixes**

1. *What you get from the free 20-minute call*: Replace or back up the Google-review read with something that reflects where title complaints actually live: an export of reschedules and moved closing dates from SoftPro or Qualia, a week of status-call counts, or a sample of attorney and LO emails. (A title agency has a dozen consumer reviews and zero from the attorneys who send files, so the hook reads like it was built for a different business and I'd doubt the call would find anything.)
2. *Score your agency before you spend a dollar*: Move the wire/payoff phone-confirmation question from Callback to Figures, and move the 40% wire-instruction stat from Leak 1 into Leak 3 next to the reverify step. (Filing a wire-fraud control under 'call nobody returned' makes me wonder whether the author knows which desk owns what.)
3. *Explain every moved line before the statement goes out*: Make step 3 a phone callback on every payoff and proceeds instruction on every file, not only on late changes. Add the NJ items that actually move: added/omitted assessments, final water/sewer reads, the seller-paid graduated mansion tax and RTF. ('Only when it changes late' is weaker than what my underwriter already requires, and naming NJ movers would show it was written for NJ.)
4. *Watch the next seven business days every morning*: Add an outstanding-lender-conditions column to the daily board (condition, who owes it, due date), plus CCO and smoke/CO cert status. Move the seller figure check from closing morning to the day before, balanced and approved against the lender's CD. (Chasing conditions is what decides whether a closing holds, and closing morning is too late to find a seller figure that's off.)
5. *Price your worst leak in your own numbers*: Give the timing and quiet-file leaks their own arithmetic (reschedules x staff hours x loaded cost; status calls per day x minutes) and actually use the contribution margin you list instead of the net fee. (The closings and reschedule inputs never become a dollar figure, and the cost I feel every day is staff hours, not just referral revenue.)

**Wrong for my industry**

- 'Reverify payoff and proceeds instructions by phone before any wire when a figure changes late' -> callback verification to a number we already hold happens on every payoff and every proceeds instruction, not only when something changes late. Our underwriter and E&O carrier expect that as the floor.
- 'On closing morning, confirm the seller's CD is ready before anyone sits down' -> closing morning is too late. Seller figures get balanced against the lender's CD and approved the day before, and plenty of NJ shops run the seller side on an ALTA settlement statement.
- Scorecard: 'Is every wire or payoff change confirmed by phone to a number you hold?' filed under Callback -> that's a figures and wire-fraud control, not a callback problem. The 40% wire stat sitting inside Leak 1 has the same problem.
- 'Message within minutes of every order' vs the scorecard's 'named reply the same day' -> the two don't match, and minutes isn't realistic for an order that lands through a lender portal at 4:55.
- 'Compare against an office you left alone' -> a 25-person agency usually has one or two offices, so there's no control office to compare against.
- 'We read your public Google reviews and sort them into the four leaks' -> the people who send us files (attorneys, loan officers, realtors) don't leave Google reviews. We have a handful of consumer reviews, and the real complaints arrive by phone and email.

**Missing**

- Lender conditions: the outstanding conditions list, who owes what (CPL, wire instructions, payoff, CCO, smoke/CO cert) and by when. That's what actually holds up clear to close, and it's half my day.
- NJ-specific figures that move: added and omitted assessments, final water and sewer reads, the graduated mansion tax and realty transfer fee now falling on the seller, and the fact that TIRSA filed rates mean the premium rarely moves but endorsements and search fees do.
- The staff-time cost of inbound status calls (calls per processor per day x minutes). That's how the quiet-file leak actually shows up for me.
- Any real data behind the opening claim that referrers leave because information didn't move. Right now it's just asserted.
- Post-closing as numbers: recording rejections, days to record, days to policy issued. It gets only one line.
- Realtors as a referral source, especially in South Jersey, where an attorney often isn't at the table.

**Keep:** The 'what your system does / where it stops' split slides that name SoftPro and Qualia, together with the daily seven-business-day board that keeps the original closing date as its own field. I can put that in place this week.
**Cut:** Fold the four composite quote slides into their section slides. Each one takes a full slide and admits it's made up, so it adds a click without adding evidence.

### Seat C: Agency-compliance rep at a title underwriter who audits issuing agents against ALTA Best Practices and has no patience for unsourced claims.

Overall 5 · book the call: **no** · stopped reading at: finished

> The workflow detail is real (CCO, payoff letters, CTC, the original closing date as its own field, a variance check before the statement goes out), and the composites, the invented example and the self-selected sample are labeled honestly, which I respect. But it tells my agents to call back wire instructions only 'when a figure changes late', it says nothing about NPI or their information security program before automating inbox and file messaging, and it opens by claiming the search and the policy don't matter, so I would not send an agent to this call until I saw the vendor's security posture.

**Top fixes**

1. *Explain every moved line before the statement goes out (Leak 3 steps)*: Replace step 3 with: 'Call back every wire instruction you receive or that changes, payoffs and seller proceeds included, at a number you sourced yourself and not from the email, before any money moves, and log the callback on the file.' Delete 'when a figure changes late'. Move the 40% slide and the wire scorecard row out of Leak 1 and 'Callback' into a separate wire-control guardrail. (As written it teaches a conditional control, which is exactly how agents lose a seller's proceeds. I'd write it up in an audit.)
2. *Check four things before you automate anything*: Add a fifth check: any automation that reads the order inbox or sends file updates sits inside your written information security program, with vendor due diligence on file and no NPI in plain email. On the call slide, add one line: 'We never ask for file data or NPI.' (This is the first question I ask any agent buying automation, and the deck never raises it.)
3. *Opening statement*: Change it to 'When a referrer leaves for service reasons, it is usually because information did not move,' or cite the source. Drop 'not because of the search or the policy.' (An unsourced absolute on slide one makes me distrust everything after it, and it tells examiners that speed beats exam quality.)
4. *What you get from the free 20-minute call*: Swap 'we read your public Google reviews' for referral volume by source from the order log plus the complaint log they already keep under ALTA Pillar 7. Use Google reviews only as a supplement. (Consumers don't see whether the attorney got a callback. The diagnostic should read the evidence that matches the leak.)
5. *Leak 2 and Leak 3 splits and steps*: Name the rules. Leak 2: the six-to-seven-day trigger exists because the CD must be received three business days before consummation, and mailed CDs are presumed received three days later. Leak 3: separate a figure that moved (payoff, proration) from a disclosure mismatch (shopped versus unshopped tolerance bucket, TRID policy premium formula), and note that the lender cures. (Citing the rule is what separates someone who knows the business from someone who read about it.)

**Wrong for my industry**

- Leak 3 steps: 'Reverify payoff and proceeds instructions by phone before any wire when a figure changes late.' -> Callback verification belongs on every set of wire instructions received or changed, payoffs and seller proceeds alike, to a number sourced independently of the email, regardless of timing. A changed amount and changed account instructions are different events; this conflates them and narrows the control to a fraud hole.
- Scorecard row 'Is every wire or payoff change confirmed by phone to a number you hold? | Callback' and the 40% slide placed after Leak 1 -> Wire-fraud control is an escrow and security control, not a referrer-callback leak. It is misfiled in the taxonomy.
- Opening statement: 'not because of the search or the policy' -> Unsourced absolute. Curative misses, missed exceptions and late policies do cost referrers, and from the underwriter's side they cost claims. An agency that reads this as 'exam quality doesn't matter' is my problem.
- 'Your system sends milestones, but the attorney is not on the list' and 'attorney' throughout -> This is attorney-state framing (NJ/NY). The audience line includes escrow companies; in escrow states the referrer is the lender, the real estate agent or the escrow officer, and there is no attorney to copy.
- Leak 3: 'Your title fees are over the estimate and I have to cure it' with 'holds your fee quote and the settlement statement' -> The tolerance test is LE to CD, it is the lender's, and whether title fees sit in the 10 percent bucket depends on whether the borrower shopped from the written list. Many 'over the estimate' title disputes come from the TRID owner's and lender's policy premium disclosure formula, not from a moved figure. The deck does not separate these.
- Call slide: 'We read your public Google reviews and sort them into the four leaks.' -> A 5 to 60 person agency has thin Google reviews, written by consumers, not by the attorneys and lenders whose complaints the deck quotes. Wrong evidence source for a referrer leak.
- First 30 days: 'fix the biggest leak, the one with the largest dollar figure' and 'If 60 percent of an office's complaints are one leak, start there.' -> Two conflicting selection rules on one slide, and the 60 percent threshold is unexplained.

**Missing**

- Any mention of nonpublic personal information, a written information security program (ALTA Best Practices Pillar 3), the GLBA Safeguards Rule, or vendor due diligence before automating inbox triage and file updates sent to outside parties.
- A statement on the call slide that no NPI or file data is requested or handled.
- Use of the consumer complaint log agencies already keep under ALTA Pillar 7 as the measurement source for 'complaints'.
- Post-closing targets: policy delivery timeliness and premium remittance to the underwriter (Pillar 5). Leak 4 stops at 'policy issued' with no target.
- The TRID rule behind the six-to-seven-business-day trigger: CD receipt three business days before consummation, plus the mailbox presumption. It also only applies to TRID-covered loans, not cash or commercial files.
- Who issues the CD on these files, the lender or the agent under delegation. The step assumes the agent can chase it.
- Escrow account controls when a payoff figure changes: reconciliation and positive pay.
- Definitions for the 0, 1 and 2 scores on the scorecard.
- ResWare and RamQuest alongside SoftPro and Qualia.

**Keep:** The honest labeling: 'Composites written to show the pattern, not real reviews', 'Self-selected sample' on the ALTA/CertifID figure, and 'Invented example... not a real client'. That is the standard I hold agents to, and it is why I kept reading.
**Cut:** The four composite @quote slides. They are invented by the deck's own admission and add a slide per leak. Fold one line into each section slide instead.


## wealth-advisory

### Seat A: Founder and CEO of a $1.4B AUM independent RIA, 9 advisers, 2 offices in NJ/NY

Overall 6 · book the call: **maybe** · stopped reading at: Leak 4: A client in the dark assumes the worst (by the fourth section-quote-split-steps cycle I skimmed ahead to the scorecard)

> This is the first AI-vendor deck I've seen that knows what NIGO, Form ADV Item 5, Reg S-P service-provider oversight and off-channel archiving mean, and my COO could run the open-transfer pull and the invoice-vs-agreement check next week without hiring anyone. But it never names a custodian, a CRM or a billing platform, it offers to read public reviews my firm doesn't have, and I still can't tell what the AI would actually do, so I'd forward it to my COO before I'd book the call myself.

**Top fixes**

1. *The free 20-minute call*: Replace 'we read your public reviews' with what an RIA actually has in public: 'we read your Form ADV Part 2A, Form CRS and website as a prospect would, and walk the path from CPA introduction to first meeting.' Also say what the 'office list' is. (The public-reviews promise reads as copied from another industry and is the moment I decide they don't know my world, right at the ask.)
2. *Your CRM already makes tasks. Who watches the overdue list? / The platform calculates the fee. Nobody compares it.*: Name the stack in the split slides: Redtail/Wealthbox/Salesforce on the left, Schwab/Fidelity/Pershing alerts, Orion/Black Diamond billing, and the exact point where each one stops. ('Your CRM' and 'the custodian's daily file' are generic. Naming my systems is the cheapest proof they've sat in an RIA ops seat.)
3. *Close the gap between what was told and what was billed*: Add the real error types (breakpoints, household aggregation, valuation, excluded assets, prorating for flows, advance vs arrears) and a step to reconcile billed AUM against the agreement's schedule per household each quarter. (That is where my billing exposure actually sits. Comparing against ADV Item 5 alone is too coarse to catch anything.)
4. *Each leak's steps slide*: Add one line per leak on what the AI does and where a person signs off: drafts the acknowledgment; parses the custodian NIGO file and drafts the client status; flags invoice variance; drafts the report summary for the adviser to edit. (Right now it's good ops advice with no product in it. If I can't picture what they'd build, I have no reason to take the call.)
5. *Leak quote slides*: Cut the three composite quote slides, which repeat slide 2 word for word, and replace them with one sourced stat on why households leave an advisory firm. (Invented quotes in a compliance-heavy deck read as filler, and cutting them shortens the deck by three slides.)

**Wrong for my industry**

- "We read your public reviews and your website as a prospect would" (The free 20-minute call) -> RIAs mostly have no public reviews. The Marketing Rule turned testimonials into a compliance project and most of us don't ask for Google reviews. Read my ADV Part 2A, Form CRS and site instead.
- "The accounting platform runs the billing and produces the invoice" -> in this industry it's portfolio accounting/billing (Orion, Black Diamond, Tamarac, Addepar). 'Accounting platform' sounds like QuickBooks.
- "It does not check the fee against what the client was told, the agreement or Form ADV Item 5" -> Item 5 is a fee range disclosure. The billing errors that actually happen are missed breakpoints, missed household aggregation, wrong valuations and billing on excluded assets, and you catch those against the fee schedule in the agreement, not against ADV.
- "Should finish on the FINRA Rule 11870 clock. A much longer wait means trouble." -> no day count given. I'm not a FINRA member (the rule binds my custodian), and I want the number: roughly a week once validated, so past X business days someone calls.

**Missing**

- Named systems: Schwab/Fidelity/Pershing, Redtail/Wealthbox/Salesforce FSC, Orion/Black Diamond/Addepar, DocuSign, and what plugs into what
- Money movement and distribution requests (including RMDs). A late $50k wire bothers a client more than a late transfer.
- New-account onboarding and paperwork, which is where most NIGO starts
- What AI does in each leak and where a human approves. Only Leak 1 mentions AI.
- Who the firm is: any RIA it has worked with, or anyone with an advisory ops background
- Score bands for the 0-16 scorecard (what a 6 versus a 12 means)
- Cost in AUM and enterprise value. $108k a year is about 1% of my revenue, but 12 households is $12M+ AUM, and at a multiple of revenue it moves my valuation.
- Adviser capacity: hours per adviser per week lost to chasing status

**Keep:** Leak 3, 'Four documents say four things about one fee', backed by the SEC Advisory Fees Initiative stat, plus the compliance note slide. That is the part I'd hand my CCO.
**Cut:** The three composite quote slides. They repeat the opening 'what the leaks sound like' slide.

### Seat B: COO of a $1.4B AUM NJ/NY RIA who owns onboarding, transfers, the CRM and the service-request queue

Overall 7 · book the call: **maybe** · stopped reading at: Leak 4: A client in the dark assumes the worst (the third composite quote and a repeated pattern; I skimmed it and picked back up at the scorecard)

> This is the first vendor deck in months that talks about NIGO, ACATS, CPA introductions and Item 5 like someone who has sat in an ops meeting, and the compliance slide is good enough that I would forward it to my CCO. But the call is built on reading our public reviews, and an RIA our size has maybe five of those, so I can't see what you'd learn about my leaks that my own scorecard wouldn't tell me first.

**Top fixes**

1. *The free 20-minute call*: Replace 'we read your public reviews' with inputs that fit an RIA: bring the 8-question score plus three numbers (median reply time to an introduction, first-pass NIGO rate, transfers open more than 10 days), and you read our Form ADV Part 2A, Form CRS and website before the call. Say who runs the call and what their adviser-ops background is. (The call is the ask, and right now its research step is the part that fits my industry least. I'll give 20 minutes to someone who will look at my numbers, not my Google listing.)
2. *What the leaks cost you, from your own records*: Add the formula under the table (households lost citing service x revenue per household, plus hours chasing status x loaded cost x 52), then show the invented example running through that formula to 12 households and $108,000. (I can't take a number to my CEO without the chain behind it, and right now the 12 households comes from nowhere.)
3. *Leak 2: Requests come back not in good order*: Widen it from transfers to money movement: distributions, wires, standing letters of authorization and RMDs, each with its own NIGO reason codes, and state the 11870 clock in days. Change the Leak 2 scorecard row to first-pass NIGO on money-movement requests. (I own service requests, and transfers are only half that queue. The other half is where clients call twice.)
4. *Close the gap between what was told and what was billed*: Replace 'flag any invoice outside the client's expected range' with a quarterly sample test for the four errors exams find: breakpoints, householding, excluded or cash assets, valuation date. ('Expected range' is too soft for a billing review. A named test list is something my billing lead can run next quarter.)
5. *What the four leaks sound like in a client's mouth (and the three quote slides)*: Keep the opening slide of quotes and cut the three composite-quote slides inside the leaks, which repeat the same lines under the same disclaimer three times. Use the slides you free up for the service-request and billing-error content above. (Composite quotes don't persuade an ops person, and seeing the same quote twice reads as filler at slide 10.)

**Wrong for my industry**

- The free 20-minute call: 'We read your public reviews and your website as a prospect would' -> most RIAs have almost no public reviews (years of the testimonial ban, and many firms still don't ask for them), so this is a thin signal for my industry and it cannot see response times, NIGO or open transfers, which are where my leaks actually live.
- Three kinds of transfer, three different clocks: 'Should finish on the FINRA Rule 11870 clock' -> not wrong, but too vague to use. Say the clock (validate within one business day, complete within three business days after that) and that it binds the carrying firms, not us. Otherwise my team can't set the 10-day pull threshold against anything.
- Score yourself table, Leak 2 row: 'Is the client told before a review meeting or report date slips?' -> that is a communication question (Leak 4), not a not-in-good-order question. Leak 2 should score money movement and transfer rejects.
- Every one of these messages is a firm record: the advertisement claim is cited to 206(4)-1(e)(17) -> that subsection defines testimonial. The advertisement definition is (e)(1). My CCO will catch this, and it costs you some of the credibility the slide earns.
- Tell the client before they ask: 'Read the custodian's daily file for returns and near-misses' -> 'near-misses' isn't a custodian term. What we actually work from is the custodian's NIGO/reject report and pending-transfer status in the advisor portal or data feed.

**Missing**

- Service requests beyond transfers, which are the bulk of my queue: distributions, wires, standing letters of authorization, RMDs, beneficiary and address changes, plus the wire-fraud callback step that limits what an automated acknowledgment can say.
- Onboarding end to end: signed agreement to paperwork to e-sign to funded account, with time-to-funded as the metric.
- Any sign the authors have seen a real RIA stack: Schwab, Fidelity or Pershing; Redtail, Wealthbox or Salesforce; Orion, Black Diamond or Tamarac.
- The billing errors exams actually find: breakpoints not applied, householding wrong, billing on excluded or cash assets, wrong valuation date.
- The arithmetic that turns the cost worksheet inputs into a dollar figure, and how the invented example gets to 12 households.
- Score bands for the self-assessment (what a 6 of 16 means against a 12 of 16).
- Who is on the other end of the call and whether they have worked inside an adviser's ops team.

**Keep:** Leak 2's 'Three kinds of transfer, three different clocks' with 'Tell the client before they ask': pull every transfer open more than 10 days, sort it into ACATS in good order, rejects and non-ACATS, and message the client before they call. My team can do that Monday with no new tool.
**Cut:** The three composite-quote slides inside the leaks. They repeat lines from the opening slide, each under the same 'not real reviews' disclaimer.

### Seat C: Chief compliance officer at a $3B SEC-registered RIA who reads every vendor document for Marketing Rule and Reg S-P problems.

Overall 7 · book the call: **maybe** · stopped reading at: finished

> This is the first AI vendor deck I've read that cites 204-2, the testimonial definition and 248.30 in the right places and labels its composites and its invented numbers, and the fee-reconciliation leak is exactly the exam finding I lose sleep over. I'd let my COO take the call, but I would not clear an engagement until the deck tells me where client NPI goes, which model touches it, and whether you will sign a service-provider agreement with 72-hour breach notice.

**Top fixes**

1. *Before you automate anything / The free 20-minute call*: Add a four-line data posture for Auctus itself: what client data it ever touches, which model provider processes it, retention and no-training terms, and a commitment to sign Reg S-P service-provider terms with 72-hour breach notice plus a SOC 2 report or equivalent. (My vendor due-diligence questionnaire asks this first. A deck that teaches me Reg S-P oversight but is silent on its own posture is the one thing that keeps me from clearing the call.)
2. *Fix the introduction first*: Add a step: if the CPA is paid or gets reciprocal referrals, treat it as a compensated endorsement under 206(4)-1(b), with a written agreement, disclosures and an oversight file. Have compliance confirm before routing. (The deck builds Leak 1 around CPA introductions and never mentions the Marketing Rule issue they raise. To a CCO, that gap reads as surface-level knowledge.)
3. *Break the silence on a set rhythm*: Replace 'review each template once, then reuse it' with: compliance approves the fixed template once and samples the AI-drafted variable text every week. Also say the summary goes on the firm's own report, which carries the custodial-statement comparison legend, not on the custodian's statement. (Per-client 'why it changed' commentary is advice-related content that has to be supervised, and the statement and the report are different documents under the custody rule.)
4. *The free 20-minute call*: Change 'We read your public reviews' to 'We read your website, Form CRS and ADV 2A as a prospect would', and ask the firm to bring complaint-log tag counts, not client data. Also define 'office list'. (RIAs don't have meaningful public reviews and avoid entangling them. The current wording tells me the call is a consumer-business template, and 'office list' is ambiguous to someone guarding NPI.)
5. *Leak 2: Three kinds of transfer, three different clocks*: Move the meeting-reschedule quote and the scorecard row on review-meeting slips to Leak 4. State the ACATS clock in days (about one business day to validate, three to complete), and say whether '10 days' means business or calendar days. (Leak 2 should be one idea with a number my operations team can measure against. 'Should finish on the FINRA Rule 11870 clock' gives them nothing to compare to.)

**Wrong for my industry**

- Leak 4, 'I do not understand my statement' / 'Put a plain summary on each report' -> the statement belongs to the qualified custodian under the custody rule (206(4)-2) and we can't annotate it. The fix only works on our own performance report, and if we have custody that report has to carry the legend telling clients to compare it with the custodian's statement. The deck treats the two documents as one.
- Leak 4 step 4, 'Have compliance review each template once, then reuse it' -> a per-client summary of what changed and why is new advice-related content every time, not a static template. One approval at launch doesn't supervise AI-drafted variable text. I need ongoing sampling or pre-send review of the variable part, and it contradicts the slide's own 'every one of these messages is a firm record'.
- Closing call, 'We read your public reviews' -> most RIAs have almost no public reviews, and we deliberately don't adopt or entangle third-party reviews because that turns them into testimonials. For my industry the diagnostic source is the complaint log, attrition reasons and exit surveys, not Google. This reads as a template built for consumer businesses.
- Leak 2 quote, 'The meeting was rescheduled twice with no notice', and the scorecard row on review-meeting slips filed under Leak 2 -> meeting reschedules have nothing to do with NIGO paperwork at the custodian. They belong in Leak 4 (silence), and putting them here muddies the one leak with a hard regulatory clock.
- Compliance note, 'Every one of these messages is a firm record [17 CFR 275.204-2(a)(7)]' -> (a)(7) covers communications about advice, moving funds or securities, orders and performance. A prospect acknowledgment that offers services is an advertisement, kept under (a)(11). Archiving everything is the right instinct, but the citation is narrower than the claim. Likewise, (e)(17) defines testimonial only, and the 'advertisement' half of that sentence has no citation.

**Missing**

- The vendor's own Reg S-P posture: where client NPI is processed and stored, which AI model provider sees it, retention and no-training terms, SOC 2 or equivalent, and a willingness to sign the 248.30(a)(5) service-provider terms with 72-hour breach notice. For an RIA my size (larger entity) those terms have been in force since December 3, 2025.
- Leak 1 never asks whether the CPA is paid or gets reciprocal referrals. Either one makes it a compensated endorsement under 206(4)-1(b): disclosures, a written agreement above de minimis, and oversight. CPA referral channels are a live exam topic.
- Anything on AI governance itself: a firm AI-use policy, how AI-drafted client messages are supervised, and not overstating AI use in our own marketing, which the exam staff is now watching.
- The real fee-billing failure modes behind the 130-exam finding: householding and breakpoint aggregation, billing excluded or held-away assets, pro-rating new and closed accounts, and refunding prepaid fees on termination. 'Flag any invoice outside the expected range' doesn't catch a breakpoint that was never applied.
- A formula that turns the six blanks in the cost table into a dollar figure. Right now the invented example's 12 households appears with no math behind it.
- Score bands for the 0-16 scorecard, so I know whether an 11 is good.
- Who Auctus is and any evidence it has done this inside an RIA rather than a generic service business.
- One explicit line naming texting and WhatsApp from personal phones. That is the off-channel enforcement my advisers actually remember, and the deck stops at 'a channel your firm archives'.

**Keep:** Leak 3, 'Four documents say four things about one fee', especially 'Quote the agreement and Item 5. Do not write a second fee explanation.' That is the exact fee-consistency exam finding, with the right fix, and I'd forward that slide to my billing team as is.
**Cut:** The second slide, 'What the four leaks sound like in a client's mouth'. Two of its four lines repeat word for word on the quote slides, so it spends a slide saying what the leak sections say again.

