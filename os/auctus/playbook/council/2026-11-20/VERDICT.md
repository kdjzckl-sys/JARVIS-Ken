# Reader council verdict, 2026-11-20

Three isolated reader seats per playbook (decision-maker, operator, skeptic), each graded alone against RUBRIC.md. Medians by code. Every fix below is the seat's own words.

| Playbook | Seats | Overall (median) | Book the call (yes/maybe/no) | relevance | accuracy | usefulness | credibility | clarity | length | design_structure | pull_to_call |
|---|---|---|---|---|---|---|---|---|---|---|---|
| at-scale | 3 | 6 | 0/2/1 | 6 | 6 | 7 | 6 | 7 | 5 | 7 | 4 |
| construction | 3 | 5 | 0/1/2 | 5 | 6 | 6 | 6 | 8 | 7 | 7 | 3 |
| professional-services-distribution | 3 | 5 | 0/2/1 | 4 | 6 | 6 | 5 | 7 | 6 | 6 | 3 |
| property-management | 3 | 6 | 0/2/1 | 7 | 6 | 8 | 7 | 8 | 7 | 8 | 5 |
| real-estate | 3 | 6 | 0/2/1 | 7 | 6 | 7 | 6 | 8 | 7 | 8 | 5 |
| title-escrow | 3 | 6 | 0/2/1 | 6 | 6 | 7 | 6 | 7 | 7 | 8 | 4 |
| wealth-advisory | 3 | 6 | 0/3/0 | 7 | 6 | 7 | 7 | 8 | 7 | 8 | 4 |

## at-scale

### Seat A: CEO of a 30-location residential HVAC and plumbing company, about $120M revenue, PE-backed, operating in NJ/NY/PA.

Overall 6 · book the call: **no** · stopped reading at: Leak 2, 'An analogy from healthcare, labeled as one'. From there I skimmed through to the section 5 table, the section 7 example and the price table.

> The per-location gap, normalized per 100 jobs with my own best branch as the benchmark, is exactly how I want my COO looking at 30 branches, and I would forward sections 3, 5 and 7 to him today. But it reads like someone who has never been inside a ServiceTitan shop: 'callback' means a recall in my trade, every fix listed is a feature I already pay for, there is no EBITDA math, and with no clients, no last name and a call that is never described, my analyst runs this himself and I do not book.

**Top fixes**

1. *10. What a good diagnostic looks like, and what ours covers*: Lead the CTA with a concrete free first step: 'Send me your location list. Before the call I will pull the public Google reviews for every location, tag them, and bring your per-location leak table to a free 20-minute call.' State that it is free, how long it runs and what I keep. Add a two-line author bio and one line on data access and security. (My analyst can already do sections 3 and 5 from this document, so right now there is no reason to call. Seeing my own five worst branches, built from public data before I hand over any access, would get me on the phone.)
2. *7. What each leak costs: your numbers, times your locations*: Carry the gap prize through to EBITDA and enterprise value (recovered revenue x contribution margin x multiple). Make M net of repeat callers, existing customers and non-lead calls, using the classification call tracking already provides. Redo the illustrative example on those terms. (A $1.2M revenue upper bound reads like a vendor's number. A netted EBITDA figure times my sponsor's multiple is something I would put in front of my operating partner.)
3. *4. The four leaks, and where each one hides at your size*: For home services, rename the callback leak to missed calls or speed to lead. Name the field-service, call-tracking and texting systems, and say which fixes those tools already include, so the advice becomes about routing, compliance and ownership rather than features. Add a line on peak-season concentration. (In my trade callback means a recall, and the arrival-window texts, tablet signatures and on-my-way messages are features I already pay for. Telling me they exist reads as generic. Telling me why they fail at branch level is what I can't get from my vendors.)
4. *Leak 3: The quote changed (federal layer) and 9. The fix order*: Add the Cooling-Off Rule's exclusion for repair or maintenance visits the buyer requested, and say where the rule does bite: replacements, memberships and add-ons sold during the visit. Add a sentence that in residential trades the home-sale exception moves quote approval to step 1 by default. (Overstating the rule for service calls is the kind of error my counsel flags right away, and it costs the whole document credibility. Getting it right shows the author knows my business.)
5. *Leak 1 'Where the famous number comes from', Leak 2 'An analogy from healthcare', and 2. 'What I could not find'*: Cut each to one sentence and move the provenance, confidence intervals and the list of datasets checked into Sources. (This is where I started skimming. One sentence of honesty about the evidence lands. Three long paragraphs of it read as hedging and push the useful sheet further down.)

**Wrong for my industry**

- Leak 1 'Nobody called back', 'the callback leak', and the section 9 metric 'Callback: missed calls with a reply within 5 minutes' -> in HVAC and plumbing a callback is a return trip to fix failed work (a recall). It is already a KPI on my board. My ops team will read this scorecard wrong. Call it missed calls or speed to lead.
- Leak 3, federal layer: 'the FTC's Cooling-Off Rule covers sales of $25 or more agreed to at the customer's home' -> it leaves out the exclusion in 16 CFR 429.0 for visits the buyer asked for to repair or maintain their property, and that covers most of my service calls. The rule bites on replacements, memberships and add-ons sold during the visit. Correct for install sales, overstated for service. My counsel would catch it in a minute.
- Section 9, Step 2: 'If you sell at the customer's home ... this can move up to step 1' -> every residential HVAC and plumbing company sells at the home, so in my industry this exception overrides the whole fix order. Say that plainly instead of calling it an exception.
- Leak 2: 'Count the appointments that started more than 30 minutes late', and the section 5 line 'a promised window your system does not record' -> residential service books 2 to 4 hour arrival windows, so late means arriving outside the window. ServiceTitan already records the window and the GPS arrival, so the data exists. The gap is that nobody notifies the customer.
- Leak 3: 'Quoted $4,200, invoiced $5,800', with 'one price book' and 'a quote the customer can approve on their phone' as the fix -> residential service already runs flat-rate price books, and the options get signed on the tech's tablet before work starts. In my world the dispute is the diagnostic or trip fee quoted on the phone against the flat rate on site, plus install add-ons (electrical, duct changes, permits) after the comfort advisor has sold the system. The fix is enforcing the signature step, not buying the feature.
- Section 7, input M 'inbound calls or forms per month missed or answered late' -> raw missed calls include repeat callers, existing customers, vendors and spam. Call tracking already classifies them. Without deduping, M x C x J overstates the leak by a lot, and 'upper bound' does not cover that.
- Section 3: 'in the same market, under the same brand', and the per-location callback comparison -> PE roll-ups like mine keep their legacy local brands, and the locations share one central contact center. A per-location missed-call rate mostly measures that call center's staffing and each brand's marketing mix, not the branch's process.

**Missing**

- Seasonality. In HVAC the callback leak is concentrated in the first heat wave and the first cold snap, when call volume triples and abandon rate blows out. Measuring a 30-day average hides it.
- The systems I actually run, by name (ServiceTitan or FieldEdge/Successware, Invoca or CallRail, Podium-type texting), and which of the listed fixes are already built into them. If I already own the feature, tell me why it is not working.
- Memberships and maintenance agreements. The post-job follow-up in Leak 4 is where memberships get sold and renewed, and that recurring revenue is what my sponsor values.
- EBITDA and enterprise-value framing: recovered revenue x contribution margin x the sponsor's exit multiple. My board and operating partner think in that, not in top-line revenue.
- Booking rate by CSR, the KPI my contact center already runs, and how the four leaks relate to it.
- NY and PA rules next to the NJ example (PA Home Improvement Consumer Protection Act, NY home improvement contract rules, county and NYC licensing), or at least a line saying multi-state operators carry all of them.
- A home-services edition. The illustrative example is a home-services group, but the list of industry editions does not include one.
- Who Kenneth is: last name, background, who he has done this for.
- What the call is: free or paid, how long, what I walk away with.
- Data access and security terms for my customer records. My sponsor requires them before any vendor touches ServiceTitan.
- Why this diagnostic beats what ServiceTitan professional services, Podium or an AI-CSR vendor would sell me, since every one of them pitches me the same missed-call text-back.

**Keep:** 'The prize is the gap': leak rate per 100 jobs, by location, with my own best branch as the benchmark (sections 3 and 7), together with the section 5 cross-check table and its 'if they disagree' column. No industry average, and my COO can run it from systems we already own.
**Cut:** The Leak 1 'Where the famous number comes from' paragraph: roughly 180 words on the provenance of a 2007 InsideSales stat that the playbook then tells me not to use.

### Seat B: COO of a 14-clinic outpatient physical therapy group, about $60M revenue, who owns the front desks and scheduling.

Overall 5 · book the call: **maybe** · stopped reading at: Section 4, Leak 3 (The quote changed): skimmed from there, then jumped to section 7 for the worksheet and section 10 for the price.

> The best-versus-worst gap across my 14 clinics, normalized per 100 visits, is a frame I can use, and I could run the missed-call math off my phone reports this week. But the whole thing is written for trucks, techs and change orders, it never says HIPAA or BAA, and it puts no-shows, my biggest leak, third, so I would only take the call to find out whether he has ever worked inside a clinic.

**Top fixes**

1. *1. Read this first (Who this is written for)*: Add a healthcare and outpatient clinic edition, or at minimum a 'For clinics' box under each leak: Leak 1 = referral intake and new-patient calls; Leak 2 = cancels, no-shows and plan-of-care dropout; Leak 3 = benefits verification and patient-responsibility estimates; Leak 4 = explaining the plan of care and home program. (The playbook names clinics as readers and then writes every example for a field crew, so I spend the whole read translating.)
2. *4. The four leaks (Leak 1 and Leak 4 fixes) and 10. What a good diagnostic looks like*: Add a HIPAA line: texts carrying PHI need a vendor that signs a BAA, consent and minimum-necessary content; and state that Auctus signs a BAA before any EMR or practice-management data is shared in the diagnostic. (No healthcare COO lets an outside firm near scheduling or billing data without a BAA, and its absence tells me you have not worked in my industry.)
3. *Leak 3: The quote changed*: For clinics, replace change orders and the Cooling-Off Rule with estimate-versus-actual patient balance and benefits-verification error rate, name the No Surprises Act Good Faith Estimate and the Medicare ABN, and tell the reader to confirm with compliance. (The real billing complaint in PT is the surprise balance bill, and the current legal section cites rules that do not apply to me.)
4. *9. The fix order, and why it changed*: For appointment-based businesses, move scheduling to step 1 or 2 and measure it from the schedule (cancel and no-show rate, arrived versus planned visits, unfilled slots), not from reviews; say plainly that no-shows do not write reviews. (My biggest dollar leak is empty treatment slots, and the current order would have me fix billing first and lose a quarter.)
5. *6. Self-scoring sheet*: Mark questions 5 to 8 as field-service only, or give a clinic variant: referral called within one business day, appointment confirm rate, waitlist backfill on same-day cancels, patient-responsibility estimate given before the first visit. (Questions that do not apply inflate my score and push me into a band that does not describe my company.)

**Wrong for my industry**

- Leak 3, 'This one has a legal edge': FTC Cooling-Off Rule, home improvement contracts, N.J.A.C. 13:45A-16.2 -> none of this applies to an outpatient visit. The price-disclosure rules that do touch me (No Surprises Act Good Faith Estimate for uninsured or self-pay patients, the Medicare ABN) are not named, so the one legal section points me at the wrong rulebook.
- Leak 1 fix (missed-call text 'What do you need help with?') and Leak 4 fix (post-job summary 'what we found, what we did, what it cost' sent by text) -> in healthcare that is PHI over SMS. It needs a texting vendor that signs a BAA, patient communication consent and minimum-necessary content. HIPAA is not mentioned anywhere in the document.
- Leak 2 fix: 'on my way' ETA text and the tech's two-tap 'running late' message -> my patients come to the clinic; nobody drives to them. My scheduling leak is late cancels, no-shows, patients dropping off their plan of care after visit 3, and empty slots nobody backfills.
- Section 9, fix order: Scheduling (Leak 2) as step 3, behind quote approval -> backwards for an appointment-based clinic, where lost visits and dropped episodes are the biggest dollar leak. The '60 percent of reviews' exception will not catch it either, because patients who no-show rarely write reviews.
- Section 6, questions 5 to 8 (ETA, running late, quote approved in writing, scope change approved in writing) -> four of the fourteen questions do not apply to PT. Visits are insurance-billed under a plan of care; there is no quote. Answering 'no' to questions that do not apply inflates my score into the wrong band.
- Section 10, 'up to four internal data sources cross-checked' -> my internal data is EMR and practice-management data full of PHI. There is no word on a BAA or how patient data is handled during the diagnostic, which is the first thing my compliance officer will ask.

**Missing**

- A healthcare or outpatient clinic edition. The document names clinics and dental practices as readers, then lists six sector editions and none of them is healthcare.
- HIPAA and BAA, in the fixes and in the diagnostic scope.
- Physician referral intake as a Leak 1 source: the fax and e-fax queue, referral-to-scheduled-eval days, referrals that never get a call. That is where most of my new patients come from, not web forms.
- PT scheduling metrics: cancel and no-show rate by clinic, arrived visits versus visits on the plan of care, slot utilization, waitlist backfill.
- What to do beyond reminders. My EMR already sends them; the cited evidence tells me something I bought three years ago.
- Benefits verification and the patient-responsibility estimate as the clinic version of Leak 3 ('told me my copay was $30, then a $600 bill').
- Centralized intake versus clinic front desks: the structural call I actually have to make, and the playbook only mentions a call center in passing.
- Who Kenneth is: background, any healthcare work. Also that the call is free and how long it is; section 10 just says pick a time on the calendar.
- Even one pilot result, anonymized.

**Keep:** 'The prize is the gap': normalize each leak per 100 visits by location, then price what the worse clinics would recover at the best clinic's rate. That is my own business at its own best, and it is the number I would take to my CEO.
**Cut:** Leak 1, 'Where the famous number comes from': a full paragraph debunking a 2007 vendor stat I never quoted. One sentence is enough; the repeated 'what I could not find' blocks in sections 2 and 4 can shrink the same way.

### Seat C: Operating partner at a middle-market PE firm, owns value creation across multi-site service roll-ups; gets three vendor PDFs a week and is looking for a reason to delete this one.

Overall 6 · book the call: **maybe** · stopped reading at: Section 4, Leak 2's healthcare analogy paragraph. I skimmed ahead to the table in section 5, the worksheet and example in section 7, and the prices in section 10.

> The best-versus-worst location gap is the right way to look at a roll-up, and I'd hand sections 3 through 7 to a portco COO tomorrow, but it reads like it was written for a CEO and not for me: everything is priced in revenue instead of EBITDA, and it never mentions acquired locations running on different systems, which is the whole problem on my platforms. I don't know who Kenneth is, he tells me he has no clients, and the ask at the end doesn't say whether the call is free or what I walk away with, so I'm keeping the scorecard and probably not the vendor.

**Top fixes**

1. *10. What a good diagnostic looks like, and what ours covers*: Above the price table, put the author's full name and a three-line background. State the call plainly: free, 20 minutes, and what I leave with (which locations to pull first, which tier fits). Give a range for what a build typically costs after the diagnostic. (I don't book time with someone I can't look up, for an ask I can't define. Right now the section goes straight from 'that is where I come in' to prices.)
2. *7. What each leak costs: your numbers, times your locations*: Carry the illustrative example through to EBITDA at a stated, invented contribution margin, then to enterprise value at a stated, invented multiple, labeled the same way the other assumptions are. (The $1.2M gap prize is the strongest thing in the document, and it's in the one unit I don't use.)
3. *1. Read this first*: Cut the National Center for the Middle Market definition paragraph. Open with the four review quotes and 'the person who owns the P&L never reads the reviews', then a five-line summary: the method, the sheet, the gap prize, the fix order, the ask. (Defining the middle market to an operating partner in paragraph one marks the writer as an outsider before the good part starts.)
4. *8. What has to be true before you automate anything*: Add an item, or a short callout, on acquired locations: tuck-ins on different phone, field-service and billing systems, and the per-location sheet as a post-close baseline for every add-on. (Integration of add-ons is my day job, and it's exactly where '40 versions of one process' comes from. Naming it makes this a PE document and not a CEO document.)
5. *Leak 3: The quote changed*: Correct the Cooling-Off Rule summary to include the customer-requested repair and maintenance exclusion, and say the rule bites on the in-home replacement or upsell. Rewrite the step 2 'can move up to step 1' line to match. (One legal overstatement in a document that sells itself on honesty makes me doubt the rest, and my counsel will flag it first.)

**Wrong for my industry**

- Leak 3, 'the FTC's Cooling-Off Rule (16 CFR Part 429) covers sales of $25 or more agreed to at the customer's home ... There is a narrow exception when the customer called you for a genuine emergency' -> this overstates it for service businesses. The rule also excludes a visit the customer asked for to repair or maintain their property. Where it bites is the replacement or upsell sold at the kitchen table, not the repair call. Step 2's argument that quote approval 'can move up to step 1' leans on that overstatement, and my GC would catch it in one read.
- Section 7 and the illustrative example, 'J = average revenue per completed job' and '$3,672,000 a year' -> in my world a leak is valued in EBITDA and then in exit value, not top-line revenue. A revenue upper bound on a 40-location platform reads inflated to anyone who has sat in an IC. The gross-margin option is mentioned once and then never used in the example.
- Section 4 and section 6 vocabulary (tech leaving the last job, dispatch, crew, arrival window) stretched over 'clinic-type businesses' and 'the filling cracked' -> a dental or vet platform books at the front desk and has no tech en route, so half the Leak 2 fix and scorecard items 5 and 6 don't map. The generalist edition tries to serve HVAC and DSOs at once and fits HVAC better.

**Missing**

- Who the author is: a full name, a background, and why this person can wire phone, CRM or field-service software, and billing together across 40 sites.
- An EBITDA translation of the gap prize (assumed contribution margin, then an illustrative multiple), which is the only form I can take to IC or a portco board.
- Acquisitions and add-ons: tuck-ins arriving on legacy phone systems, a different field-service platform and their own price book. That's where these leaks live on a roll-up, and it's the natural 100-day-plan hook.
- A portfolio view: running the same sheet across several portcos and comparing them.
- What the call actually is: free or paid, how long, what I leave with. Also a range for what the build costs after the diagnostic, since 'credited to the build' means nothing without one.
- Data access and security: which systems the vendor needs into, call recordings and customer PII, NDA and data handling. Portco IT will ask this before anything else.
- Review sources beyond Google (Yelp, Angi, Facebook, BBB, vertical sites), plus the fact that platforms this size already run a reputation-management tool and should pull from it rather than copy by hand.
- Texting at scale in practice: carrier registration for business texting from many local numbers, not just the TCPA citation.
- Named systems. It says 'phone system, CRM, field-service system' throughout. Naming the platforms my portcos actually run would prove fluency in one line.
- A one-paragraph executive summary up front, and any proof at all, even one unpaid pilot with a before and after.

**Keep:** 'The prize is the gap': using my own best location as the benchmark, normalized per 100 jobs, with the worst ten piloted against the best as a control. That's a real value-creation method and the one thing I'd steal outright.
**Cut:** The evidence-provenance paragraphs: 'Where the famous number comes from' in Leak 1 and 'An analogy from healthcare, labeled as one' in Leak 2. Cut each to one line and a footnote. The honesty is worth keeping, but confidence intervals and conference dates cost me two minutes I don't give a vendor PDF. Also cut the 'not a one size fits all' line, which three fixed-price tiers contradict two pages later.


## construction

### Seat A: Owner of a $45M residential HVAC, plumbing and electrical contractor, 4 branches in NJ, running on ServiceTitan.

Overall 5 · book the call: **no** · stopped reading at: Leak 3, 'Where it hides in your workflow' (the rot-in-the-wall and Procore paragraph). I skimmed Leak 4, came back for the scorecard and cost worksheet, and skimmed the rest.

> It name-checks ServiceTitan and New Jersey, but it reads like it was written for a remodeler with foremen and multi-week jobs, and it skips the leaks I actually manage every Monday: CSR booking rate, unsold replacement estimates and memberships. The Saturday-night form test and the best-branch-versus-worst-branch math are worth my time, but nothing here shows they know ServiceTitan better than my own account rep, and the diagnostic page says outright they haven't done this for enough contractors, so I'm not giving them a call slot.

**Top fixes**

1. *The short version (and the edition as a whole)*: Either add a home-services lane that rewrites Leaks 1, 2 and 4 in service vocabulary (CSR, booking rate, dispatch board, tech, comfort advisor, membership, unsold estimate, recall), or retitle this edition plainly for remodelers and GCs. (By page 3 I'm reading about foremen and rot behind walls, and I decide this isn't about my company.)
2. *Leak 1: Most quote requests are lost before an estimator ever calls*: Swap estimator routing for the call-center reality: abandoned calls, booking rate by CSR and by hour, and online booking. Add unsold replacement-estimate follow-up as its own number to pull and its own fix. Drop 'Most' from the heading unless a source backs it. (Those are the numbers I review every week, and unsold estimates are where the real money is. An unsupported 'Most' in the first heading makes me doubt everything after it.)
3. *Leak 2: The crew that misses the window*: Say up front that ServiceTitan already sends reminders and on-my-way texts. Change the fix to: confirm they're on at every branch, check that dispatch updates the arrival window when a tech runs over, and name the report that shows late arrivals by tech. (Being told to build what I already pay for kills credibility. Being told to check whether my branches actually use it is something I'd do this week.)
4. *Leak 3 'Watch out' (FTC Cooling-Off and NJ rules)*: Add the customer-requested repair and maintenance exclusion and point at the real exposure: replacements and memberships sold during a service visit. Say whether the N.J.A.C. 13:45A-16 written-contract rules reach licensed plumbing, electrical and HVACR work. (My attorney would catch the gap in five minutes, and after that I'd stop trusting the rest of the book.)
5. *What a diagnostic looks like for a contractor*: End with a clear CTA (free 20-minute call, what's covered, who's on it, how to book). Add one anonymized example from a multi-branch home-service shop, and say you can work from ServiceTitan reports directly. Replace 'I have not run this for enough contractors' with a plain statement of what you have done. (Right now there's neither a reason nor a way to book, and to a $45M owner the honesty reads as 'we're new, learn on your dime.')

**Wrong for my industry**

- Leak 1, 'Often it pings one estimator who is in an attic or on another site' -> In residential HVAC, plumbing and electrical, calls and web bookings land with CSRs or a call center who book straight onto the ServiceTitan dispatch board. Nobody routes a no-heat call to an estimator. The leak is abandoned calls and CSR booking rate, not estimator routing.
- Leak 1 heading, 'Most quote requests are lost before an estimator ever calls' -> My customers mostly don't 'request quotes'. They have no heat or a leak and want a tech today. Also, the word 'Most' has nothing behind it: the body admits there is no data.
- Leak 2 fix steps 2 and 3 (day-before reminder, 'on my way' text with an ETA) -> ServiceTitan already sends appointment reminders and technician on-the-way texts with tracking. Telling me to build them makes me think the author has never used it. The real questions are whether they're turned on at every branch and whether dispatch moves the arrival window when a tech runs long.
- Leak 3 'Watch out', FTC Cooling-Off -> Only the emergency waiver is mentioned. As I understand it, the rule also excludes repair and maintenance visits the customer asked for, and anything extra sold on that visit falls back under the rule. That carve-out covers most of my service work. My real exposure is the replacement system or membership a tech sells during a service call, and the playbook never says so.
- Leak 3 and Leak 4 vocabulary ('foreman', 'crew opens a wall and finds rot', 'Buildertrend or Procore', 'superintendent', 'multi-week job') -> That's remodel and GC language. My installs are mostly one- or two-day changeouts. We say tech, install lead, comfort advisor, dispatcher, and the change order lives in ServiceTitan estimates and invoices, not Procore.
- Leak 4, 'A short weekly update on every open job' -> Most of my jobs open and close the same day or within two days, so a weekly update cadence doesn't fit. For me, this leak is really follow-up on unsold estimates and after installs.
- Scorecard, 'Do bid invitations and RFIs sit in a log with an owner and a due date?' -> Doesn't apply to residential service, and it eats 2 of my 32 points.

**Missing**

- CSR booking rate and abandoned-call rate by CSR, branch and hour. ServiceTitan reports these, and they are the first numbers I'd expect in a Leak 1 for my trade.
- Unsold estimate follow-up on replacement and install quotes, which is the biggest dollar leak in residential HVAC.
- Memberships and maintenance agreements: renewals, visits owed, and the shoulder-season capacity they protect.
- Recall and callback rate by tech, as a quality leak that costs both a truck roll and a review.
- Seasonal surge: what happens to the queue on the first 95-degree day or the first cold snap, when call volume triples.
- Tech-generated leads, meaning the handoff from a service call to a comfort advisor for a replacement.
- The exact ServiceTitan report or field where each 'number to pull' lives. 'Your CRM timestamps' is too vague for my office manager to act on.
- Whether NJ's home improvement contract rules apply to work done under a master plumber, electrical contractor or HVACR license, which have their own NJ boards.
- A clear call to action: that the 20-minute call is free, what we'd cover in it, who's on it and how to book. The page only says the fee is 'quoted on the call'.
- Any proof at all, even one anonymized multi-branch home-service shop, and confirmation that they can read ServiceTitan reports directly.

**Keep:** 'The prize is the gap': take my best branch on each leak and price what the other three would recover at its rate, with the worked arithmetic. With 4 branches that's exactly how I already think, and it beats any industry benchmark.
**Cut:** The 'What it sounds like' composite quotes in every leak. They're admittedly made up, they repeat what the heading already says, and cutting all four saves most of a page.

### Seat B: GM over the call center, dispatch and the install schedule at a 4-branch NJ HVAC/plumbing/electrical contractor running ServiceTitan.

Overall 6 · book the call: **maybe** · stopped reading at: Before you automate anything

> Arrival windows, the 'were they told before it happened' count and the cooling-off note on kitchen-table replacement sales are exactly my world, and nothing in here is hype. But it reads like it was written for a remodeler or a roofer, not a ServiceTitan call center, it skips booking rate, abandoned calls and unsold estimates, and the author says they have not done this for contractors, so I would take the scorecard and run it myself before I give anyone 20 minutes.

**Top fixes**

1. *Leak 1: Most quote requests are lost before an estimator ever calls*: Add a service-shop version built around the call center: abandoned call rate, hold time, CSR booking rate on bookable calls and the after-hours answering service handoff. Put those in 'The number to pull' and add two scorecard questions for them. (In my shop the leak lives with the CSRs and the answering service. As written I would assume this was meant for a roofer and skim it.)
2. *Leak 3: The price that changes mid-job is where the money and the legal exposure sit*: Swap the rot-behind-the-wall example for install-side ones (flue liner, gas line upsize, panel upgrade for a heat pump) and add an unsold-estimate follow-up step: open replacement proposals by comfort advisor, aged, with a follow-up owner. (Unsold replacement estimates are where the real money sits for an HVAC shop, and the remodel example tells me the author does not know my trades.)
3. *What the leaks cost you: fill this in with your own numbers*: Split J by job type (service, maintenance, replacement/install), pick revenue or margin instead of 'or', and make the invented example's job counts agree (240 signed jobs a year from the Leak 1 inputs vs 60 in Leak 3) with a believable write-off. (I check the math first. One inconsistency in the worked example and I stop trusting the rest of the worksheet.)
4. *Leak 2: The crew that misses the window costs you the review and the repeat job*: Name the ServiceTitan pieces that already do this (appointment reminders, technician-on-the-way notifications, the arrival-window report) and frame the fix as 'check they are on and actually used'. Add permits, inspections and weather-surge overbooking as slip causes, and have dispatch send the running-late text, not the tech while driving. (I already pay for half of this. Telling me to build it, or that AI should send reminders, reads like the author has not seen my dispatch board.)
5. *What a diagnostic looks like for a contractor*: Give a fee range by number of branches, say plainly what the diagnostic finds that my ServiceTitan reports and my ops lead cannot, and replace 'I have not run this for enough contractors' with what has been done so far, however small. (The free call costs me 20 minutes in the middle of heating season. With no range and no trade example I assume it is a sales call and do not book it.)

**Wrong for my industry**

- Leak 1: 'Often it pings one estimator who is in an attic or on another site' -> In an HVAC/plumbing/electrical shop the call hits a CSR first. The leak is abandoned calls, hold time, the after-hours answering service handoff and CSR booking rate on bookable calls, not an estimator's cell. Replacement leads go to a comfort advisor after a tech flags the system.
- How to use this: 'Your change order log (Buildertrend or Procore on larger jobs)' and 'JobNimbus' -> Those are GC, remodeler and roofer tools. We run service and installs in ServiceTitan; a change on an install is an added estimate on the job or project there, so tell me which ServiceTitan report to pull.
- Leak 3: 'the crew opens a wall and finds rot, or the homeowner asks for one more outlet' -> Remodeler example. Our mid-job price change is the install crew finding the flue needs a liner, the gas line needs upsizing or the panel cannot carry the heat pump. On service, the tech already presents a flat-rate estimate signed on the tablet before work, so the 'handshake Tuesday, invoice Friday' story mostly applies to installs and T&M commercial work.
- Worksheet: 'Average job value or gross margin per job (J)' -> Revenue and margin are not interchangeable, and one average blends a $400 service call with a $14,000 changeout. Split by service, maintenance and replacement/install or the Leak 1 number is meaningless for a shop like mine.
- Invented example: 'Leak 3: 60 jobs a year per branch' -> The Leak 1 inputs in the same box imply 100 x 0.50 x 0.40 = 20 signed jobs a month, or 240 a year per branch. And $4,000 written off on a $9,000 average job is 44%; nobody running a branch would believe that, even as an illustration.
- Leak 2: 'A two-tap running late message the tech can send from the truck' -> NJ is hands-free; a tech thumbing a phone while driving is a fleet liability. Dispatch should send it off the board, or the tech sends it parked. Also ServiceTitan already sends reminders and technician-on-the-way texts natively, so for me this is a settings check, not a build.

**Missing**

- Call center metrics: abandoned call rate, average hold time, CSR booking rate on bookable calls, and the after-hours answering service handoff to the on-call tech.
- Unsold estimate follow-up: open replacement proposals by comfort advisor, aged in days, with a follow-up cadence. That is the biggest dollar leak in an HVAC replacement business and it is not here.
- Maintenance agreements and memberships: tune-up scheduling and renewal rate as a leak.
- Permits and inspections: town permit lead time and inspection scheduling as a cause of install slips and of final payment sitting open.
- Dispatch capacity: overbooking during a cold snap or heat wave, no-heat emergencies jumping scheduled windows, and techs not updating dispatched/working/done in real time.
- Seasonality: when to run the 30-day plan. Not in the middle of January heating season.
- Recalls and first-time fix rate as a leak between the visit and the invoice.
- Whether the NJ $500 written-contract rule hits licensed master plumbers, electrical contractors and HVACR contractors the same way, since we are exempt from HIC registration.
- One real example from an HVAC, plumbing or electrical shop, and a fee range for the diagnostic.
- What the diagnostic finds that my own ServiceTitan reports, my ops lead or my trade group coaching do not.

**Keep:** Leak 2's number to pull: count the late starts, then count how many of those customers were told before it happened, 'That second count is the leak.' That is the exact metric I should be holding my dispatchers to, and I can pull it this week.
**Cut:** The Consumer Federation of America '#3' callout and its paragraph in Leak 3. An ordinal rank from 23 to 25 agencies that lumps contractors into 'Professional Services' adds nothing I can use; shrink the BMJ clinic no-show paragraph to one line while you are at it.

### Seat C: Controller of a $70M commercial and residential contractor who judges everything by margin and cash.

Overall 5 · book the call: **no** · stopped reading at: Leak 4: A homeowner who is not updated (I had already skimmed Leaks 1 and 2, read Leak 3 closely, then jumped to the cost worksheet)

> Leak 3 is the only section that touches my P&L, and even that one is written around a homeowner arguing over a final bill, not the unapproved change orders sitting as underbillings on my WIP. The rest is speed-to-lead and Google reviews for a residential service shop. There is no price, and the author says he has not done this for enough contractors to know what improves, so I would hand the change-order page to my PMs and skip the call.

**Top fixes**

1. *Leak 3: The price that changes mid-job*: Rebuild it around margin and cash: pending CO value by job aged in days, days from field directive to approved CO to billed on the next pay app, CO cost captured on its own cost code, and the fade from bid margin to final margin across the 20 jobs. (That is where a contractor my size loses real money, and it is the one reason I kept reading. Written as a homeowner dispute, it misses the underbillings that my bank and surety ask me about.)
2. *Leak 3: The fix, in order (step 1)*: Replace 'no change order, no changed work' with 'no work without a signed written directive (CO, CCD or signed daily T&M ticket)', and add a commercial note that most contracts oblige you to proceed under a directive. (As written it is advice that can put a commercial GC or sub in breach. One line like that tells me the author has not worked under an AIA contract.)
3. *What the leaks cost you: fill this in with your own numbers*: Make J gross margin per job, not job value, and restate the invented example in margin. Add a capacity check to Leak 1, re-price Leak 2 as crew hours, remobilization and general conditions for project work, and add a cash line for Leak 3: days of billing delay x pending CO value x our line-of-credit rate. (I will not take a revenue number to the owner as a loss. Give me a margin and cash figure and I can put it on the next ops meeting agenda.)
4. *How to use this*: Name the commercial and job-cost systems (Procore, BuildingConnected, Sage 300 CRE, Viewpoint Vista or Spectrum, Foundation) and ask for the WIP schedule, the pending CO report and job cost by cost code, alongside the residential CRMs. (Page 2 lists ServiceTitan and JobNimbus, so I decide this was written for a residential service shop and start skimming.)
5. *What a diagnostic looks like for a contractor*: Add the controller or CFO to who you talk to and the WIP and job-cost reports to what you read. Give a fee range, and replace 'I have not run this for enough contractors' with one concrete result or a plain count of engagements. (I am the one who vets the fee and owns the CO log, and I am not on the list. 'Quoted on the call' plus no track record gives me no reason to spend 20 minutes.)

**Wrong for my industry**

- Leak 3, fix 1: 'No change order, no changed work. The crew does not start extra work until the approval is on file.' -> On commercial work under AIA A201-style prime contracts and most subcontracts, the owner or GC can issue a construction change directive and we are obligated to proceed while price is settled. Refusing can put us in default. The rule that works is no work without a signed written directive (CO, CCD or signed daily T&M ticket), costed to its own cost code from day one.
- Leak 3, number to pull: 'Count the jobs where the final invoice is higher than the last approved change order' -> Wrong comparison. It should be original contract plus all approved change orders. On commercial jobs the leak runs the other way: a pay app cannot exceed the schedule of values, so unapproved work does not show up as a surprise invoice, it shows up as cost we eat and fade on the WIP.
- Cost worksheet: 'Average job value or gross margin per job (J)' -> Those are not interchangeable. Using job value makes the $864,000 example a revenue figure, not a loss. At 20 to 25% gross margin that is roughly $175k to $215k of contribution, and I would never put the revenue number in front of the owner as money lost.
- Leak 2 cost: 'N x (the share of those customers who cancel or do not rebook) x J' -> On project work a late start rarely costs a cancellation. It costs idle crew hours, remobilization, extended general conditions and, on commercial, possible liquidated damages.
- How to use this: 'ServiceTitan, Housecall Pro or JobNimbus' -> Those are residential service and roofing tools. A $70M shop with commercial work runs Procore or BuildingConnected for bids and Sage 300 CRE, Viewpoint Vista or Spectrum, or Foundation for job cost. 'Your accounting system' is the only nod to where my numbers actually live.
- Leak 1: 'An RFI answer arrives after the answer was needed' -> RFIs are a project-delivery and schedule problem during construction, not a lead-response problem. Filing them under quote requests nobody called back mixes two different leaks.
- Branch framing throughout ('by branch', 'best branch vs worst') -> A $70M general contractor is organized by division, PM and project type, not branches. The best-vs-worst prize should compare PMs or job types.

**Missing**

- The WIP schedule: over and under billings, and job fade from bid margin to current forecast to final margin.
- Pending change order value by job and its age, and the days from field directive to approved CO to billed on a pay app. That gap is cash.
- Commercial change order mechanics: CCDs, signed T&M tickets, sub change orders passed through with markup, and the squeeze when we approve a sub's CO before the owner approves ours.
- Retainage, pay app cutoffs, AR aging and DSO, lien waivers, mechanic's lien notice deadlines and prompt payment rules.
- A capacity check in the Leak 1 math. A missed lead only costs money if a crew had room to do the job.
- Labor productivity and extended general conditions as the real cost of schedule slips.
- Bid-hit ratio and bid/no-bid discipline for commercial work, which matters more than callback speed.
- The controller or CFO in the diagnostic interview list, and the WIP and job-cost report in what you read.
- A fee range for the diagnostic.
- Any contractor result, named or anonymized, or a plain count of how many contractors you have done this for.

**Keep:** Leak 3's number to pull and its quick win: 20 jobs with the first contract value, every approved change order, the final invoice and the write-offs, plus 'list every open job with extra work done and no approved change order.' I can run both from job cost tomorrow, and the refusal to invent a benchmark is the most credible thing in the document.
**Cut:** The BMJ clinic no-show study in Leak 2 and the Consumer Federation complaint-ranking paragraph and callout in Leak 3. The playbook itself says neither applies, so they take space and cost trust.


## professional-services-distribution

### Seat A: Managing partner of a 55-person NJ CPA firm (tax, audit, advisory), six weeks from busy season, skeptical of consultants and protective of client data.

Overall 5 · book the call: **maybe** · stopped reading at: What the leaks cost you: your numbers, four lines each. After the scorecard rows about freight and quote validity, and then a worked example that is only a distributor, I would skim the rest and jump straight to the diagnostic page to see what is being sold.

> Some of it hit home: the silence after documents go in during February, the WIP overrun nobody sees for a month, and a 7216 warning, plus quick wins I could hand my firm administrator on Monday. But half of it is about freight surcharges and RFQs, the scorecard marks me down for not having quote validity dates, and nothing tells me who the author is or how he would protect my clients' data before I hand him six months of billing records.

**Top fixes**

1. *Score yourself: 14 questions, 10 minutes (and the document as a whole)*: Ship a CPA-firm edition, or at minimum mark the four distributor-only rows (quote validity and freight, invoice-vs-quote report, backorders, stock and credit checks) as N/A and rescale. Use accounting words throughout: engagement, not matter; independence and client acceptance, not conflict check. (I score zero on four questions that do not apply to me, so the score means nothing. By page two I could tell it was not written for my firm.)
2. *What a diagnostic looks like for a professional services or distribution firm*: Say who the author is and what accounting firms he has worked with. Then state exactly how our data is handled in the diagnostic: NDA, read-only access, where it is stored, how long it is kept, and his position on 7216 and on our WISP. (The playbook spends three watch-out boxes warning me about client confidentiality, then asks for six months of intake, WIP and billing data without saying how it is protected. I will not get on a call with that question open.)
3. *The deadline that slipped is the one they remember*: Add the tax version of this leak: who is on extension and was told, what was paid with the extension, the organizer and document chase where the client is the late party, and the 8879 signature chase. Give a quick win for each. (That is where my clients actually get angry and where my staff lose hours every March. A shipment-at-the-dock story does not land with a tax partner.)
4. *The final bill is the one that ends the relationship*: Frame it as budget-to-actual on fixed-fee and hourly engagements, with realization and write-downs by partner as the number to pull. Show the 80 percent alert as a budget setting in Karbon or CCH Axcess Practice. (Hourly overrun against an estimate is a law-firm framing. My money leaks through fixed-fee engagements that quietly go over budget and show up as realization in the year-end partner meeting.)
5. *What the leaks cost you: your numbers, four lines each*: Add an invented CPA-firm example next to the distributor one: for instance, 900 individual returns, the 'where is my return' calls in March at a loaded staff rate, and fixed-fee engagements written down for unapproved scope. (I need to see my own kind of numbers flow through the formula before I will do the math myself. A quote desk with $3,500 margin per order is someone else's business.)

**Wrong for my industry**

- 'Conflict checks (firms) ... start the day the request arrives' (Leak 1 fix and scorecard) -> conflict check is law-firm language. At a CPA firm the gate is client acceptance and an independence check for attest clients under our quality management system, then the engagement letter. Calling it a conflict check tells me the author started from a law firm.
- 'Hours past the estimate ... Billing runs monthly' (Leak 3) -> a lot of tax and advisory work at a firm my size is fixed-fee in the engagement letter, and audit fees are agreed up front. My leak is scope creep on fixed-fee work that comes out of realization, not hourly overruns against an estimate. Realization is never mentioned.
- 'A slip notice about a court or tax deadline gets a professional's eyes first' (Leak 2) -> we rarely slip a statutory tax deadline. We extend. The real leak is a client who was never told they are on extension, or that the extension does not push back the payment, and then gets a penalty notice. Often the late party is the client with missing documents, and the chapter barely touches that.
- 'Sending return information to an outside tool is another. Ask counsel before you connect one.' (Leak 2 watch-out) -> this flattens 7216. The regulations allow some disclosures to service providers that help prepare the return (301.7216-2), and offshore processing is where consent really bites. The bigger miss is the FTC Safeguards Rule and the written information security plan tax preparers must keep (IRS Pub 4557). That is the first thing my IT person and my E&O carrier ask about any new tool.
- 'Status update (text) ... Reply STOP to stop texts' (Templates) -> CPA firms send status through a client portal and email, not text. Texting return status is unusual for us and a privacy question in itself. A portal notification template would fit.

**Missing**

- An accounting-only path: an edition for CPA firms, or at least N/A rows in the scorecard so the 28-point scale works for a firm that does not quote freight.
- Busy-season reality: capacity, chasing organizers and documents, chasing 8879 signatures, and telling clients about extensions and the payment due with them.
- The numbers a managing partner actually manages: realization rate, WIP and AR lockup, write-downs by partner.
- The audit side: tracking the PBC list, telling the client when fieldwork moves, how long the management letter takes to go out.
- The tools we actually use by name, beyond Karbon, Canopy and CCH Axcess: client portals (SmartVault, ShareFile, TaxDome, Liscio), Suralink for PBC requests, and engagement-letter and proposal tools.
- The FTC Safeguards Rule and WISP, the AICPA confidentiality rule, and anything specific to the NJ Board of Accountancy. The piece is aimed at NJ, but the text never mentions NJ.
- Who Kenneth is, what CPA firms he has done this for (or a plain statement that he has not yet), and how client data is handled during the diagnostic: NDA, read-only access, where the data sits.
- A worked cost example for a firm. The only invented example is a distributor's quote desk.
- How to book the call and what happens in it. I saw 'quoted on the call' but no link, number or description of the call.

**Keep:** The 'Quick win this week' boxes. 'List every deadline due in the next 14 days, name one person who owns each and one who tells the client if it moves' and 'send your five largest clients a three-line status today, unasked' are things I would tell my tax partners to do before busy season starts. Labels like 'a target I suggest, not an industry fact' made me trust the rest more.
**Cut:** The analogy stat boxes: the healthcare no-show trials, the CFPB mortgage complaints and the 2007 vendor lead-response study. Also the two lines saying the author 'could not read' the ABA rules or Opinion 512 'at the source', which make me wonder who wrote this and add nothing for an accounting firm.

### Seat B: Owner and GM of a $35M industrial supply distributor in NJ, running Epicor.

Overall 5 · book the call: **maybe** · stopped reading at: The deadline that slipped is the one they remember: the IRC 7216 Watch out box. I skimmed from there and jumped to the cost worksheet.

> The RFQ chapter and its quick win are real: my inside sales manager could pull the last 20 quotes Monday and we'd learn something. But half of every page is about lawyers and tax preparers, the distributor parts read like someone who has never opened Prophet 21, and there's no price, no proof and no way to book, so I'd only call if my own RFQ numbers came back ugly.

**Top fixes**

1. *Whole document (title through Templates)*: Ship a distributor-only edition. Remove Clio, PracticePanther, Karbon, conflict checks, filings and engagement letters, and the IRC 7216 and ABA Watch out boxes from the copy a distributor gets. (I had to translate 'matter, return or order' in every sentence. Three of the four Watch out boxes are for lawyers and CPAs, so it reads like a law-firm playbook with distribution bolted on.)
2. *What a diagnostic looks like for a professional services or distribution firm*: End with a real call to action: the free 20-minute call, how to book it (link and phone), what we cover in those 20 minutes, a starting price or range for the diagnostic, and one sentence on who Kenneth is. (I don't book a call to find out a price, and right now there's nothing to book. 'Fee quoted on the call' from an author with no last name doesn't get 20 minutes of my week.)
3. *Leak 1 and Leak 3, 'Where it hides in your workflow' (distributor paragraphs)*: Write it in Prophet 21 terms: quote entry, open quote report, quote-to-order conversion, customer price matrix and contract pricing, vendor cost updates, lost-sales codes. Fix the 'current list price' line. (Naming the screens my inside sales team actually uses is the only proof in the document that you've been inside an ERP like mine.)
4. *Your best leads go cold in the shared inbox*: Add quote follow-up as part of the distributor leak: quotes sent and never chased, hit rate by rep, expiry dates. Add the RFQ stalled waiting on the manufacturer for non-stock cost or lead time. Add a quick win: pull last month's open quotes over $X and count how many got a second touch. (Reply time is half the story. The quotes that go out and die quietly are where I lose margin, and I could act on that this week.)
5. *What the leaks cost you: invented example*: Use realistic industrial supply inputs: order GP in the hundreds, a quote hit rate of 20 to 35 percent, stock and special-order quotes split out. Add a Leak 3 distributor example on vendor price increases or tariffs between quote and ship. ($3,500 GP per order looked inflated, so I stopped trusting the math. Believable inputs make me fill in the blanks with my own.)

**Wrong for my industry**

- Leak 3, 'The order picks up current list price, not the quoted price' -> industrial distributors don't sell at list. Orders pull the customer's matrix or contract price, and in Epicor P21 a quote converted to an order keeps its price. The real leaks are quotes retyped instead of converted, expired quotes honored or not, and vendor cost increases (tariffs, mill increases) landing between quote and ship.
- How to use this / Leak 1, 'NetSuite, Epicor, Sage' -> 'Epicor' covers four different products. A distributor on Epicor is on Prophet 21 or Eclipse, and the screens that matter are quote entry, the open quote report, quote-to-order conversion and lost-sales reason codes. Lumping three ERPs together reads like a search result.
- Invented example, '$3,500 gross margin' per order -> too high for industrial supply. A typical MRO order carries a few hundred dollars of gross profit. $3,500 GP means a $12k-$15k project quote, which makes the $336,000 a year look inflated, and I discounted the worksheet because of it.
- Leak 4, 'Calling is the first sign they are unhappy' -> overstated for distribution. A contractor calling about a delivery is usually planning a crew, not about to leave. The cost is rep time, not churn.
- Leak 1 'Where it hides' distributor line, 'It waits on whoever owns pricing for that customer' -> half the time the RFQ is waiting on the manufacturer rep for cost or lead time on a non-stock item, not on my pricing person. The vendor side of the delay is missing.

**Missing**

- Quote follow-up: quotes sent that nobody chased, quote hit rate by rep, quote expiry dates. In my shop the quote that went out and died costs more than the slow first reply.
- Lost-sales tracking: the 'not in stock' and 'price too high' reasons P21 can capture and almost nobody reviews.
- Vendor-side delays: supplier PO acknowledgments, lead times on special-order items, and vendor price increases or tariffs between quote and ship.
- SPA and rebate claim leakage, a margin leak every industrial distributor has.
- Customer portal, EDI or punchout for big accounts as the real fix for 'where is my order' calls.
- A distributor-only scorecard and worksheet. The current ones mix in conflict checks and hours against estimate.
- How to book the free call: no link, no phone number, no mention of a free 20 minutes anywhere in the document.
- A price or price range for the diagnostic.
- Proof: who Kenneth is (no last name, no background) and one distributor or one Epicor integration he has done.

**Keep:** The Leak 1 quick win plus 'the number to pull': take the last 20 RFQs, write down received time and first-reply time, look at the median and the slowest 10 percent, and treat that tail as the chase list. It's concrete, it takes an hour, and I'd hand it to my inside sales manager as-is.
**Cut:** The three firm-only Watch out boxes (IRC 7216, ABA fee rules, ABA Formal Opinion 512) and the healthcare no-show and CFPB mortgage stats. None of them speaks to a distributor, and 'I could not read it at the source' makes the author look thin.

### Seat C: COO of a 110-lawyer NYC law firm who runs intake, conflicts, docketing and billing ops and doubts any consultant understands law-firm intake and conflicts.

Overall 4 · book the call: **no** · stopped reading at: The final bill is the one that ends the relationship, at the Watch out box ('I could not read the ABA Model Rules at the source, so I do not quote them'). I skimmed after that and only went back for the WIP quick win.

> It reads like it was written for a ten-lawyer Clio shop and a pipe-fittings distributor at the same time: at 110 lawyers my intake runs through a new business intake team and an Intapp conflicts search, my court dates sit in a docketing system, and the playbook names none of it. A consultant who tells me twice that he 'could not read' the ABA Model Rules or Formal Opinion 512 has confirmed my doubt, and I'm not letting him near conflicts data or client confidences.

**Top fixes**

1. *Your best leads go cold in the shared inbox*: Rewrite the law-firm intake chain for a 50+ lawyer firm: request from an existing client or referral, new business intake form, conflicts search in Intapp/Elite/Aderant, hit review and clearance by the responsible partners, waivers, engagement letter, matter number. Make matter-opening cycle time the number to pull and put unbilled pre-opening time in the cost table. (That is where intake actually leaks at my size. The web-form, speed-to-lead framing tells me the author only knows consumer firms, which is exactly the doubt I came in with.)
2. *The final bill is the one that ends the relationship / A client who has to call for an update is already unhappy (Watch out boxes)*: Read the rules and cite them: ABA Model Rules 1.4, 1.5, 1.6 and 1.18, ABA Formal Opinion 512, the NY Rules of Professional Conduct and 22 NYCRR Part 1215. Delete both 'I could not read it at the source' lines. (The rules are free and public. A consultant selling AI into law firms who has not read the ethics opinion on lawyers using AI loses me on the spot. This is the biggest credibility hit in the document.)
3. *What a diagnostic looks like for a professional services or distribution firm*: Add who you are (full name, background, one law-firm reference), the firm systems you have actually integrated with, and how client data is handled: where it is hosted, who can see it, and how you work within client outside counsel guidelines and AI-consent clauses. (Before I book anything, I have to clear it with my GC and my clients' security questionnaires. Without this the call is a non-starter, however honest the fee language is.)
4. *Templates: four messages to copy*: Give law firms their own versions. Add non-engagement language and a do-not-send-confidential-information line to the acknowledgment. Replace the court-date slip notice with an adjournment notice, plus a note that a missed deadline goes to GC and the carrier. Drop the status text for law clients and use an attorney email instead. (As written, two of the four templates create risk for a law firm. That is the one page I would actually copy, so it is the one page that cannot be wrong.)
5. *The short version / Score yourself: 14 questions, 10 minutes*: Split the edition by vertical, or at least give a law-only path: no RFQs, freight, ERP or backorders. Give the scorecard law rows (matter-open time, conflicts clearance time, docketing double-check, budget alerts in the billing system, OCG compliance, realization) with bands rescaled. (Half the pages are about distributors, so it reads generic. I would not forward a document about fuel surcharges to my managing partner, and I cannot score the freight and backorder rows at all.)

**Wrong for my industry**

- 'then the intake form in Clio or PracticePanther' (and every system list) -> those are small-firm tools. A firm of 100+ lawyers runs intake and conflicts on Intapp (Intake, Conflicts) or Elite/Aderant intake, with a new business intake team and conflicts analysts, plus iManage or NetDocuments for documents. Naming Clio tells me you have not seen a firm my size.
- 'Conflict and credit checks start the day the request arrives.' -> a conflict search cannot run until intake captures adverse parties, related entities and the corporate family. The real lag is incomplete intake forms and partners who do not clear hits or sign off on waivers. A preliminary check also has to clear before we take confidential information from a prospective client (Rule 1.18), and the playbook never mentions that.
- Template 1: 'I will (call you or send your price) by (time) on (day).' -> sent to a law-firm prospect, this needs non-engagement language: we do not represent you until conflicts clear and an engagement letter is signed, and please do not send confidential documents yet. As written it invites an implied attorney-client relationship.
- 'Firm deadlines live in the practice system, a partner's calendar and an assistant's spreadsheet.' -> court deadlines at my firm live in a rules-based docketing system run by a docketing department, entered twice because our malpractice carrier expects it. The leak is between docketing and the responsible attorney, not a private calendar.
- Template 2: 'Your (filing, deliverable or order number) was due (old date) and will now be (new date).' -> a court filing does not 'slip'. It is adjourned by stipulation or order. A missed filing deadline is a potential malpractice claim that goes to firm general counsel and the carrier, not into a templated client notice.
- Template 4: '(Firm): your (matter, return or order number) is at (stage)... Reply STOP to stop texts.' -> we do not text matter status to clients. Confidentiality, records retention and client outside counsel guidelines all cut against it. Status goes by email from the responsible attorney.
- 'Time is entered daily... In between, nobody compares hours to estimate unless a person goes looking.' -> at my size, corporate clients enforce budgets through LEDES e-billing platforms and outside counsel guidelines that reject over-budget or late-entered time. The playbook does not seem to know e-billing exists, and time is supposed to be entered daily but usually is not. That lag is the actual leak.
- 'your state's rules on fees and on telling the client about changes' -> the playbook says NY first but never names the NY Rules of Professional Conduct or 22 NYCRR Part 1215, the written letter of engagement rule, which is exactly where scope and fee changes live for a NY firm.
- '21x | Higher odds of qualifying a web lead called within 5 minutes' -> speed-to-web-lead is a consumer-law dynamic (PI, family, immigration). My new matters come from existing general counsel and referrals. The leak is the days from request to an opened matter number, while associates do unbilled work.

**Missing**

- The systems a 100+ lawyer firm actually runs: Intapp, Elite 3E, Aderant, iManage or NetDocuments, a docketing system like CompuLaw or CourtAlert.
- Matter-opening cycle time (request -> intake form -> conflicts cleared -> engagement letter -> matter number) as the Leak 1 metric, and the unbilled or written-off time worked before a matter opens as its cost.
- Rule 1.18 prospective-client duties and when the preliminary conflict check has to happen relative to taking confidential information.
- Conflicts clearance mechanics: hit review by responsible partners, waivers and consents, ethical walls, and lateral-hire conflicts, which is a constant load at a NYC firm.
- Client outside counsel guidelines: budgets, reporting cadence, and the AI-use restrictions and consent requirements that many institutional clients now put in them.
- Realization (billing and collection), the number my managing partner actually watches for Leak 3, plus pre-bill review by the billing partner.
- Any law-firm source: the ABA Model Rules, ABA Formal Opinion 512, the NY Rules of Professional Conduct, state and city bar guidance on generative AI, or law-firm responsiveness data such as the Clio Legal Trends Report.
- Who Kenneth is: a last name, a background, and one law-firm engagement or reference.
- How client data would be handled in the build: hosting, access, security questionnaires and vendor diligence. My institutional clients will ask before I am allowed to say yes.
- A law-only scorecard. Three of the 14 rows (freight, invoice-vs-quote lines, backorders) do not apply to a law firm, so the 28-point bands are wrong for me.

**Keep:** Leak 3: the line 'Now the choice is to bill it and anger the client or write it off and lose the money,' with the 80 percent budget alert and the quick win of sorting WIP by overrun, taking the top five and asking 'was the client told before it happened?' That is real, and it is the one exercise I would hand my billing director this week.
**Cut:** The healthcare no-show stat box, the Cochrane aside and the CFPB mortgage-complaint box. These analogies from other industries take up space and tell a law firm nothing, and for my readers the TCPA texting box can go too.


## property-management

### Seat A: Owner of a New Jersey property management firm: 2,400 residential doors plus 30 HOAs, two offices, on AppFolio.

Overall 7 · book the call: **maybe** · stopped reading at: What the leaks cost you, on your own numbers

> Whoever wrote this has sat in a PM office: the over-threshold repair a coordinator approved on a phone call and the work order stuck on 'In Progress' for ten days are my actual week, and I will run three of the quick wins on Monday. But it's written for a five-branch firm with no associations and no New Jersey law, it never says what AppFolio already does for me, and 'fee quoted on the call' next to 'you can do all of this yourself' gives me no reason to spend the 20 minutes.

**Top fixes**

1. *What the leaks cost you, on your own numbers*: Price owner churn now, not in 12 months: owners lost x doors per owner x monthly management fee x 12, from the last year's terminations plus a phone call to each. Add resident non-renewal (renewal fee plus vacancy) and after-hours damage claims. Re-run the invented example for a one-to-two-office, 2,500-door firm compared by portfolio manager instead of five branches. (Owner churn is the number that keeps me up at night. Right now the model only prices leasing fees, which is the smallest leak on my P&L, so the chapter undersells the whole playbook.)
2. *Most requests are not ignored. They sit where nobody is watching (and each leak chapter)*: Add one short box per leak: 'What your system already does here, and where it stops.' Cover AppFolio's native texting, AI leasing replies, after-hours maintenance add-on, owner-portal approvals and estimates, and the Buildium, Yardi and RentManager equivalents. Name the report to pull each number from. (Every fix makes me ask whether AppFolio already sells me that. Answering it builds trust, and it is also the best argument for why I'd need someone to connect the pieces.)
3. *An owner who finds a surprise on the invoice starts reading other firms' proposals*: Add an association callout to each leak: board approval under the management contract spending limit, unit-owner questions on assessments and violations, board-member communication. Or add a one-page HOA chapter. (My 30 associations bring in a big share of the complaints and nearly all of the angry board emails. The playbook claims HOA in scope but never mentions it, so it reads as rentals-only.)
4. *An owner who finds a surprise on the invoice starts reading other firms' proposals (Watch out)*: Swap 'I did not verify any New Jersey or New York rule' for the actual NJ and NY deposit-return and notice basics, with statute cites. At minimum, the NJ 30-day itemized return and the double-damages exposure. Keep the 'confirm with counsel' line. (You sell into the Tri-State. Saying you didn't check my state's rules on the exact complaint in this chapter tells me the author is an outsider.)
5. *What a diagnostic looks like for a property management firm / Book a free 20-minute call*: Give a price range or floor, say exactly what happens in the 20 minutes (for example: we open your AppFolio work order report together and score Leak 1 live), and add one anonymized result. Size the timeline for one- or two-office firms as well as 'up to ten branches.' ('Fee quoted on the call' and 'you can do this yourself' leave me with no reason to book. A concrete 20-minute agenda and a number would.)

**Wrong for my industry**

- 'by branch' throughout, the five-branch invented example, and 'the regional manager owns it' -> a firm at 2,000-3,000 doors runs one or two offices. My variance is between portfolio managers, each carrying a book of a few hundred doors, and between properties. Branch-vs-branch comparison doesn't work at the bottom of your own ICP.
- Leak 1 'Where it hides' and 'Before you automate anything' -> treats AppFolio as a passive record system. AppFolio already sells AI leasing replies, two-way texting and after-hours maintenance coverage as add-ons (Realm-X and its maintenance service), and vendor-scheduling tools like Property Meld exist for exactly Leak 2. Ignoring them reads like the author hasn't watched an AppFolio rep pitch me.
- Cost model, Leak 2: 'R = work orders reopened or repeated for lack of an update' -> 'lack of an update' is Leak 4 by your own definitions. A vendor no-show really costs a second trip charge on the owner's bill, a resident who doesn't renew, and on an after-hours leak a water-damage claim. Staff hours are the smallest piece.
- Cost model, Leak 4: 'Put no figure on this until you have 12 months of coded exit reasons' -> owner churn is the biggest dollar leak a PM firm has: lost management fee every month for years, plus leasing and renewal fees. I can price it this week by calling the last ten owners who terminated. Telling me to wait a year guts the most persuasive number in the book.
- 'Owner' and 'approval threshold' -> on my 30 associations the approver is the board, working under the management contract's spending limit, and the 'resident' is a unit owner paying assessments. The HOA in your match list never shows up in the text.

**Missing**

- Anything on association management: board communication, violation letters and hearings, ARC requests, assessment and collection questions from unit owners, board approval of spending under the management contract, annual meetings and elections.
- New Jersey specifics where they bite: the Security Deposit Act (itemized return within 30 days, and a tenant can recover double what was wrongly withheld), which is the exact deposit-deduction complaint in Leak 3; municipal rent-control notice rules in NJ cities for the 'why did my rent change' complaint; the Fair Chance in Housing Act for leasing replies.
- What AppFolio (and Buildium, Yardi, RentManager) does natively for each fix versus what has to be built or bolted on. Should I turn on the native owner-portal approvals and texting, or route around them?
- Report names and paths to pull the numbers in AppFolio (work order report with created, assigned and scheduled columns; guest card data for leasing inquiries) so a coordinator can do Week 1 without guessing.
- Owner churn math: doors lost x monthly management fee per door x 12, and average owner tenure.
- The after-hours emergency cost: a missed 9 p.m. leak call turning into a water-damage claim, which is what actually scares me about Leak 1.
- Carrier 10DLC registration for business texting. In practice that blocks automated texts before TCPA consent does.
- Who wrote this and why I should trust them: a byline, credentials, or one real (even anonymized) example of a firm that ran the diagnostic.
- Any price range, or even a floor, for the diagnostic and the build.

**Keep:** The 'Quick win this week' boxes, especially calling your own after-hours line at 9 p.m. on a Friday and checking the last ten over-threshold repairs for a timestamped approval, plus the owner-approval text template. I can run those Monday without buying anything.
**Cut:** The repeated hedging. Say once, up front, that the quotes are composites and the vendor surveys measure stated intent, then stop repeating it in every chapter (the Buildium 84% aside under the Leak 1 stat is the worst case). The BMJ clinic-reminder analogy in Leak 2 can go too.

### Seat B: VP of Operations at a 2,400-door NJ property management firm; owns maintenance dispatch, the vendor bench and the after-hours line.

Overall 6 · book the call: **maybe** · stopped reading at: What the leaks cost you, on your own numbers. I skimmed from there and jumped to Templates.

> Whoever wrote this knows where my leaks are, and I'll have coordinators run the Friday 9 p.m. after-hours test call and the over-threshold approval audit on Monday. But it reads like it was researched from outside the dispatch room. There's no NTE, no emergency carve-out, no in-house techs and nothing about the maintenance tools I already pay for, and my CFO would take the leasing cost math apart. I'd take the call only to hear what it does that my current stack doesn't.

**Top fixes**

1. *An owner who finds a surprise on the invoice starts reading other firms' proposals*: Replace 'hold the vendor until it comes back' with three things: an NTE on every dispatch, a change-order approval flow when the vendor goes over the NTE, and an explicit emergency carve-out tied to the management agreement's emergency-repair clause. Add NTE to the owner-approval template. (Holding a vendor on an active leak is how you get a flooded unit below and a second trip charge. Any VP of ops who reads this line knows the writer hasn't run dispatch.)
2. *What the leaks cost you, on your own numbers*: Rebuild Leak 1 as extra vacancy days x daily rent x management fee %, plus the delayed leasing fee, instead of the full fee lost. Drop the example conversion rate to a realistic single digit. Add a resident turnover line: maintenance-driven non-renewals x (turn cost + vacancy days x rent). (My CFO would throw out the $144,000 in thirty seconds, and then the whole worksheet goes with it. Resident turnover is the biggest dollar figure in maintenance, and it isn't on the page.)
3. *The vendor who does not show up costs you the resident and the owner*: Name the tools already in place: PMS vendor portals, Property Meld, Latchel, answering services that page on-call. Say the leak is that vendors and techs don't update them and the status never reaches the resident. Add in-house techs to the workflow, and add first-time fix rate and recall rate to the number to pull. (My first thought on 'give the vendor a two-tap way to send on my way' is 'we already pay for that'. Saying what's different is what would get me on the call.)
4. *Watch out (Leaks 1 and 3)*: Add one NJ line to each: NJ LAD source-of-lawful-income protection for leasing auto-replies and templates, the NJ Security Deposit Act timeline for deductions, and A2P 10DLC registration before any texting goes live. A firm-type note for NY works the same way. (A 'no vouchers' slip in an AI auto-reply is my single biggest fair-housing exposure in NJ, and the federal citation alone doesn't cover it. 'I did not verify any New Jersey rule' is honest, but it tells me the author doesn't know my market.)
5. *Score yourself in ten minutes*: Score each leak as a percent of its own maximum. Leak 1 has 5 questions (max 10) and the others have 3 (max 6), so 'start with the leak where you scored lowest' compares unequal scales. Add one question on NTE use and one on first-time fix rate. (The 30-day plan hinges on picking the lowest leak. Raw points will pick the wrong one.)

**Wrong for my industry**

- Leak 3 fix: 'hold the vendor until it comes back' -> No emergency carve-out, and every management agreement I've signed has one. You don't hold a plumber on a burst pipe that's leaking into the unit below. Standard practice is a not-to-exceed (NTE) on the dispatch, plus a change-order approval when the vendor opens the wall and finds more.
- Leak 1 cost: 'M x C x J = fees lost per month' -> A slow reply to an inquiry doesn't lose the lease. The unit leases later to someone else. The real cost is extra vacancy days times daily rent (the owner's loss and my % management fee) plus a delayed leasing fee, not the whole fee. Calling it an 'upper bound' still overstates it badly.
- Invented example: 'Assume 15% of promptly answered inquiries become a signed lease' -> That's high for listing-site inquiries. In my shop lead-to-lease is single digits. Labeled or not, it inflates the $144,000 headline, and that's the number people repeat.
- How to use this: 'Plan on 90 minutes: 30 to read, 60 to pull your numbers' -> Pulling 90 days of work-order timestamps by office, the answering service's call log and 50 estimate/invoice pairs takes days of coordinator time, not an hour.
- Leak 1 workflow: 'The after-hours answering service takes a message and emails it to a box' -> At my size the service pages the on-call tech for emergencies. The leak is in how the service sorts emergencies (no heat, no water, active leak) and in callbacks on the non-emergencies, not a voicemail box checked once a day.
- Leak 2 worksheet: 'R = Work orders reopened or repeated for lack of an update' -> Most reopened work orders are failed first-time fixes (recalls), not missing updates. Lumping them together muddies the one metric my techs and vendors are actually judged on.
- Throughout: assumes every visit goes to a third-party vendor -> At 2,400 doors, in-house maintenance techs take the first call on most work orders. The window-and-silence problem applies to my own staff too, and the fix is different.
- System list: 'AppFolio, Buildium, Yardi or RentManager' -> The product is 'Rent Manager'. Buildium is rarely the system above 2,000 doors. Entrata, RealPage, MRI, ResMan and Propertyware are missing.
- Throughout: 'branch' and 'region' framing -> A 2,400-door NJ firm is often one or two offices. 'Keep another branch as a comparison' doesn't work for me. Portfolios or property types would.

**Missing**

- NTE (not-to-exceed) and change-order language: the actual mechanism for keeping a bill from changing.
- Emergency definitions and the emergency-repair authority in the management agreement.
- In-house techs vs vendors, first-time fix rate and recall rate as the core maintenance metrics.
- Make-ready and unit-turn days, and how they drive vacancy cost.
- A resident turnover cost line in the worksheet: non-renewals tied to maintenance, times turn cost plus vacancy days. That's where the real money in maintenance is.
- Vendor management basics: COI and license tracking, vendor scorecards on window hit rate.
- Any mention of the maintenance and after-hours tools firms my size already run (AppFolio's vendor portal and maintenance add-ons, Yardi Vendor Cafe, Property Meld, Latchel, Lula), and what this does differently.
- NJ specifics, even just named: NJ LAD source-of-lawful-income (voucher) protection, which matters more than 3604(c) for a leasing auto-reply; the NJ Security Deposit Act itemization timeline; heat-season no-heat calls driving winter after-hours volume; municipal rent control and registration.
- A2P 10DLC registration as a practical prerequisite for any business texting, not just TCPA consent.
- Condo/HOA boards as the 'owner' for association portfolios. The approval and statement leaks work differently with a board.
- Who 'I' is and one real before/after from a firm that ran this.
- A fee range for the diagnostic, even a broad one.

**Keep:** The 'number to pull' boxes with the actual timestamp fields. The best line is 'Arrival time is usually missing. If it is, that missing field is your finding,' along with the Friday 9 p.m. call to my own after-hours line. Both are things I can do this week with no budget.
**Cut:** The long survey-caveat paragraph under the 81%/58% stats, the Buildium 84% aside and the BMJ clinic no-show analogy. One line of caveat each is enough. The hedging takes up more room than the facts.

### Seat C: Seasoned regional property manager over a dozen communities who thinks most 'AI for property management' is a chatbot that annoys residents and creates more calls than it saves.

Overall 6 · book the call: **no** · stopped reading at: What a diagnostic looks like for a property management firm (skimmed it, then jumped to the templates)

> Better than I expected: it says a person answers the replies, it refuses to invent numbers, and the quick wins are things I would actually do Monday morning. But it reads like someone who has never run a multifamily portfolio wrote it (Buildium at my size, a leasing fee instead of vacancy loss, owners approving repairs by text), and it never shows me what you would build that Property Meld, our answering service and the AI leasing assistant we already pay for do not already do, so I will steal the scorecard and skip the call.

**Top fixes**

1. *What the leaks cost you, on your own numbers*: Add vacancy days times daily rent and turn cost per unit as inputs; split the leasing math into a fee-manager version (leasing fee) and a multifamily version (economic vacancy plus percent-of-collections fee); rebuild Leak 2 as missed windows times (concession plus second trip plus staff hours) instead of reusing the Leak 4 reopen count. (This is the page I would carry to my VP, and right now it misses the biggest dollar in my business and its Leak 2 math measures the wrong leak.)
2. *What a diagnostic looks like for a property management firm*: Show the build concretely: one anonymized before and after, or a walk-through of the messages a resident and an owner receive, which ones a human writes, the frequency cap, the one-reply handoff to a person, and how it sits on top of the Yardi or AppFolio and Property Meld already in place. (I have watched AI leasing bots annoy residents; 'connecting the systems' with no example sounds like another chatbot plus a Yardi integration project, so I do not book.)
3. *How to use this*: Fix the system list to Yardi Voyager, RealPage, Entrata, ResMan, AppFolio and Rent Manager, and add one paragraph naming the point tools firms already run (Property Meld, Latchel, EliseAI, answering services) and where each one leaks. (Page 2 is where I decide whether the author knows my world; the current list says they do not, and ignoring my existing tools makes the pitch feel naive.)
4. *An owner who finds a surprise on the invoice starts reading other firms' proposals*: Add the emergency and mid-job change-order carve-out to 'hold the vendor', and an institutional-owner version of the fix: budget and NTE variance flagged in the monthly package with commentary, not a YES text. (Followed literally, 'hold the vendor' leaves an open wall and a running trip charge, and my institutional owners do not approve repairs by text.)
5. *The vendor who does not show up costs you the resident and the owner*: Cover in-house techs alongside vendors, name no-access visits as a failure mode, and give a fallback for vendors who will not use any tool (dispatcher check-in call at window start, logged on the work order). (Most of my work orders go to my own techs, a lot of failed visits are the resident not being home, and my best plumber will never download an app.)

**Wrong for my industry**

- How to use this: 'AppFolio, Buildium, Yardi or RentManager' -> At 2,000 to 20,000 doors multifamily runs on Yardi Voyager, RealPage OneSite, Entrata or ResMan. Buildium is a small-portfolio tool, and it is 'Rent Manager', two words. Leaving out Entrata and RealPage tells me on page 2 the author has not sat in a multifamily office.
- Cost table: 'J | Fee value of one signed lease to the firm' and the $1,000 leasing-fee example -> Only true for single-family fee managers. In third-party multifamily the firm earns a percent of collections, and the cost of a slow guest card is vacant days times daily rent to the owner (economic vacancy) plus the fee on that rent. There is no vacancy-days or turn-cost line at all, and that is the biggest number in my business.
- Cost arithmetic: 'Leak 2, schedule failures: R x H' where R is 'reopened or repeated for lack of an update' -> That input measures Leak 4, not a missed vendor window. A missed window costs a rent concession, a trip charge, a second dispatch and, on an active leak, water damage that grows by the hour.
- Owner approval fix: 'hold the vendor until it comes back' -> Every management agreement I have signed has an emergency exception, and the mid-job change order in your own example (the vendor 'found more behind the wall') cannot wait on an owner text with an open wall and a trip charge running. It needs an emergency and mid-job carve-out or a manager gets in trouble following it.
- Leak 1 AI box: 'what counts as an emergency under your management agreements' -> Emergencies are set by the lease and habitability law (no heat, no water, active leak, no lock, no power), not by the management agreement.
- Template 3 and the owner statement fixes: 'Reply YES to approve' -> Fits mom-and-pop single-family owners. Institutional multifamily owners approve against an annual budget, a capex plan and NTE or PO limits, and read a monthly financial package with variance commentary, not a text and a one-paragraph statement note.
- Leak 1 opener: 'The after-hours line rolls to a voicemail box that gets checked once a day' -> At 2,000-plus doors almost everyone has an answering service or call center that pages the on-call tech. The real leak is the service misclassifying an emergency and the on-call tech not calling back. Overstating the scenario on page 3 made me trust the rest less.
- Vendor chapter assumes third-party vendors do the work -> Firms my size send most routine work orders to in-house maintenance techs. That fix is tech scheduling and mobile-app status updates, not vendor texting.
- Vendor chapter: 'Showed up for the tour and the leasing agent was not there' -> That is a leasing-staffing problem, not a vendor-window problem, and it blurs the chapter.

**Missing**

- Any acknowledgment of what is already in my stack: Property Meld or Latchel for vendor scheduling and resident ETAs, EliseAI or AppFolio's AI leasing assistant, our answering service, Knock or Funnel for guest cards. Tell me where those fall short and why a consultant beats turning on a feature I already pay for.
- What a resident actually experiences after the build: is a bot in the loop, how many messages a week they get, and how a frustrated resident reaches a human in one reply. That is the whole question for me.
- Turns and renewals: days vacant, make-ready cost per turn, renewal offers out 90 and 60 days ahead. That is where your 81% and 58% renewal stats would actually pay, and the cost page ignores it.
- No-access failed visits: resident not home, no permission to enter, pets. The morning-of reminder pays off mostly here, and it is never named.
- Vendor adoption reality: my plumbers will not tap an app. What is the fallback, a dispatcher call at window start?
- Staff turnover. Coordinators and leasing agents turn over constantly, so a 'named owner' leaves in six months. The process has to survive that.
- Delinquency and collections communication, which generates more resident anger than any work order.
- Proof of any kind: one anonymized before and after, what got built, how long it took, what moved.
- Google rating by community or branch as a number to pull. It drives leasing traffic, and it shows up only in the diagnostic list.
- My vocabulary: guest cards, ILS, NTE, make-ready, economic occupancy, recall rate.

**Keep:** The 'Quick win this week' boxes, above all 'call your own after-hours line at 9 p.m. on a Friday and write down what happens' and 'check the last ten over-threshold repairs for a timestamped approval'. Free, this week, and they would embarrass most of my communities. Keep the line 'A fast text sets the expectation of a fast answer' too; it is the first AI pitch I have read that admits that.
**Cut:** The BMJ clinic-reminder analogy paragraph and the three-sentence caveat under every vendor stat. A hospital no-show study does not belong in a property management playbook; say 'vendor survey, stated intent' once in a footnote and move on. The TCPA warning also repeats three times; once in Leak 1 plus the disclaimer is enough.


## real-estate

### Seat A: Owner and broker of record of a 160-agent, 5-office residential brokerage in North Jersey.

Overall 6 · book the call: **maybe** · stopped reading at: Before you automate anything

> Whoever wrote this has looked at a real brokerage: FUB and kvCORE, ShowingTime, round-robin, independent contractors, the post-settlement buyer agreement. The 20-weekend-leads exercise goes to my office managers Monday. But it reads national and buyer-only. There's no attorney review, no CIS and no seller side, and it admits it never checked NJ rules and hasn't run this for enough brokerages. So I'd take the call only to see whether they can actually wire FUB, ShowingTime and SkySlope together, not because I think they know my market.

**Top fixes**

1. *After contract, silence reads as trouble*: Rebuild the milestone list for attorney-state closings: attorney review, inspection contingency, mortgage commitment, title, clear to close. Name who talks to the client at each step (agent, coordinator or attorney) and give a template for the end of attorney review. (In North Jersey the deal goes quiet first during attorney review, and a list without it tells me the author hasn't closed a deal here.)
2. *A late showing is a promise broken in front of the client*: Add the seller side: a weekly showing-feedback and activity report to every listing client from one system, plus a 'number to pull' for listings with no seller update in 7 days. (A buyer-only playbook ignores half my business and the half that pays for the signs, the listings and most of the referrals.)
3. *Most leads die between "assigned" and "touched"*: Split leads by who controls routing (company-generated, agent-owned, portal-paid). For FUB, kvCORE and Lofty, say which built-in setting does the instant text and the re-route (claim timers, ponds, smart campaigns). (If it's a setting I already pay for, I'll do it this week. If it isn't, I need to know that before I believe the rest.)
4. *The number a client remembers is the one you said first*: Replace 'I read the questions, not the answers' and 'I did not verify the California, New Jersey or New York rules' with the actual rules for the launch states: the NJ CIS, written buyer agency and attorney review. Anchor buyer numbers on the Loan Estimate and Closing Disclosure, and add the affiliated-business exception to the RESPA note. (This is the chapter about my legal exposure, and a NJ-first playbook that admits it skipped NJ loses the broker of record right there.)
5. *What a diagnostic looks like for a brokerage*: Add one line on who you are and what you've wired together before, a price range or a floor, what I walk out of the 20-minute call with, and how you get independent contractors to adopt the fix. ('I have not run this for enough brokerages to know' plus 'I quote it on the call' gives me no reason to pick this over my kvCORE rep, who will walk me through speed-to-lead for free.)

**Wrong for my industry**

- After contract, silence reads as trouble: 'Contract signed. The file goes to a transaction coordinator' and the milestone list (inspection, appraisal, commitment, clear to close) -> North Jersey is an attorney state. The first and most fragile quiet stretch is the 3-business-day attorney review, and the attorneys, not my agents, carry much of the contract-to-close traffic. The list skips that step entirely.
- The number a client remembers: 'A repair credit or fee gets agreed in conversation and never written down' -> in NJ residential, inspection credits are negotiated in writing by the attorneys during the inspection contingency. My real leak is different: the agent's verbal net sheet against the result the attorneys negotiated, which nobody explains to the client.
- The number a client remembers: buyer closing costs -> what the buyer actually compares against is the lender's Loan Estimate and Closing Disclosure under TRID. Neither is mentioned. An agent's text estimate isn't the document of record, so 'first written estimate vs final' needs the LE as the anchor.
- Most leads die between assigned and touched: 'A portal or web inquiry lands in the CRM, round-robins to an agent' -> Zillow inquiries on my own listings mostly go to Zillow's paying agents, not to my brokerage, and sign calls go to the listing agent. Round-robin only covers the leads the company generates or pays for. The chapter treats every lead as one I control.
- RESPA watch-out: 'If your agents or your brokerage take anything for steering a client to a lender, title company or inspector, stop and call counsel' -> it leaves out the affiliated business arrangement exception. Plenty of brokerages my size run a disclosed title or mortgage JV legally, and this line reads like the author doesn't know that.
- Where AI helps (Leak 1): an AI text that 'collects a budget and timeline' -> NJ Real Estate Commission rules require the Consumer Information Statement at first substantive contact. A bot qualifying a buyer may be that contact, and the CIS is never mentioned.
- What the leaks cost you: C is 'leads that become a signed agreement' but J is the fee per closed deal -> a signed buyer agreement is not a closing. Without the agreement-to-close rate, Leak 1 is overstated before the upper-bound caveat even applies. The $6,000 example share is also high for North Jersey company dollar on 80/20 and capped agents.

**Missing**

- The listing side: seller updates during the listing period, showing feedback reports to sellers, and price-reduction conversations. Seller complaints are what cost me listings and referrals, and all four leaks are buyer-side.
- NJ-specific rules in a playbook that says NJ/NY/CA first: attorney review, the CIS, NJ written buyer agency, NJREC advertising and broker supervision rules, and the NJ do-not-call list. It openly says it didn't verify NJ rules.
- The past-client and sphere database nobody touches, where most residential repeat and referral volume comes from.
- Agent adoption: how to get 160 independent contractors to use the saved reply, the one system and the CRM, and what happens when my top producers refuse to let the brokerage text their clients.
- Transaction tools and MLSs named the way the CRMs were: SkySlope, Dotloop, Brokermint, Lone Wolf, NJMLS and GSMLS.
- Broker compliance file review: missing documents and signatures before close, which is the broker of record's actual exposure.
- Whether the fix is a settings change or a project. FUB and kvCORE already have auto-text, claim timers and lead ponds, so tell me which.
- Who the author is, what Auctus has built, any proof, and a price range for the diagnostic.

**Keep:** The 'number to pull' and 'quick win this week' boxes on each leak, especially pulling the 20 most recent weekend portal leads and writing down the minutes to first human touch. Along with the per-office scorecard, that's something I can hand each office manager on Monday.
**Cut:** The healthcare reminder analogy (BMJ Open and Cochrane) and the CFPB mortgage-complaint stat. It's borrowed evidence from clinics and lenders that mostly shows there's no brokerage evidence. Cut it to one line or drop it.

### Seat B: Director of operations at a 160-agent, 5-office NJ residential brokerage; I run the CRM, lead routing and the transaction coordinators.

Overall 7 · book the call: **maybe** · stopped reading at: A late showing is a promise broken in front of the client (skimmed from the healthcare analogy on, picked back up at Score yourself and finished)

> It talks like my world (round-robin, assigned vs touched, TCs, the post-settlement buyer agreement), and I could run the 20-weekend-leads pull and the 10-open-files check this week with nobody's help. But it skips NJ attorney review, inflates the lead math by treating a signed agreement as a closed deal, and the diagnostic page gives me no name, no proof and no reason to book instead of just doing it with my own team.

**Top fixes**

1. *After contract, silence reads as trouble*: Add NJ attorney review (three business days) and the NY accepted-offer-to-contract stretch as named milestones, with a Template D variant for each, plus the mortgage commitment contingency date. (That's where my TCs lose deals and get the 'where does it stand' calls, and the playbook claims NJ/NY first.)
2. *What the leaks cost you*: Redefine C as lead-to-closed-deal rate (or add a signed-to-closed factor), split J by lead source net of portal referral fees, and redo the invented example on that basis. (If I put this number in front of my CEO and the CFO catches that a signed agreement got priced as a closing, I lose the room and the project.)
3. *What a diagnostic looks like for a brokerage*: Add a name and one sentence of background, one anonymized before/after from any brokerage, an agenda for the 20 minutes, and a booking link. Cut 'I have not run this for enough brokerages to know' or turn it into a concrete offer (e.g. a pilot on one office). (As written it's honest but tells me I can do it myself, and gives me no reason to spend 20 minutes on a call instead.)
4. *Most leads die between "assigned" and "touched"*: Name the native settings that do the re-route in Follow Up Boss, kvCORE and Lofty, add A2P 10DLC registration as step zero before the instant text, and cover ISA and pond routing as well as round-robin. (I could ship the re-route rule this week if you told me where the switch is, and the instant text won't deliver without 10DLC.)
5. *A late showing is a promise broken in front of the client*: Cut the BMJ/Cochrane paragraph to one line and reframe the fixes as opt-in tools the brokerage offers ICs (a saved reply, ShowingTime calendar sync), not mandates like two-person open houses. (It's the weakest leak for a brokerage, the healthcare analogy is where I started skimming, and my managing brokers will laugh at mandating ETA texts to 160 contractors.)

**Wrong for my industry**

- After contract, silence reads as trouble: 'inspection, appraisal, financing and title run on their own clocks' -> in NJ the first thing after signing is the three-business-day attorney review, where deals get renegotiated or die, and in NY the quiet gap is accepted offer to signed contract while the attorneys draft. A playbook that says NJ/NY first leaves out the most NJ/NY-specific milestone.
- What the leaks cost you: 'Rate at which promptly answered leads become a signed agreement (C)' multiplied by 'Brokerage share of fee per closed deal (J)' -> a signed buyer agreement is not a closed deal. C has to be lead-to-close, or you need a signed-to-closed factor, or the number is inflated. The same mismatch runs through the invented example.
- What the leaks cost you: J as a flat 'brokerage share of fee' -> on portal referral leads (Zillow Flex, Realtor.com and similar pay-at-close programs) a referral fee comes off the top before the split, so J for those sources is a lot lower than J for sign calls or our own site.
- The number to pull (Leak 3): 'It lives in your transaction-management system and in the agents' texts' -> I have no access to 160 independent contractors' personal phones. Anything that depends on agent texts is not a report I can pull. Limit it to brokerage systems or tell me how to collect it.
- A late showing is a promise broken: 'sent from one system, not from each agent's phone', an 'on my way' message with ETA, 'Open houses staffed by two' -> I can't mandate how ICs run their showings or staff their open houses. This reads like a W-2 field-service company. It needs to be offered as opt-in tooling, not presented as a rule.

**Missing**

- A2P 10DLC brand and campaign registration before any business texting. That's the real blocker to 'turn on an instant text' this week, because unregistered texts get filtered by the carriers.
- Where the re-route switch actually is: Follow Up Boss lead flow, ponds and auto-reassign, kvCORE routing rules, Lofty. Most of this is a setting I already pay for, not a build.
- Routing models other than round-robin. At 160 agents a lot of shops run an ISA team, a pond or first-to-claim, and the playbook should say how the leak looks in each.
- Company-generated leads vs agent-sourced leads. The brokerage only routes the first kind, and the math should say so.
- Transaction-management tools named the way the CRMs are (dotloop, SkySlope, Lone Wolf / Brokermint), with the fields for milestone dates.
- NJ specifics: attorney review, the Consumer Information Statement / brokerage relationship disclosure, and anything from the NJ Real Estate Commission. The playbook admits it did not verify NJ rules.
- A straight answer on what the post-settlement buyer agreement has to contain. 'I read the questions, not the answers' reads like homework not done.
- Agent adoption. How you get ICs to actually use saved replies and a brokerage-sent message is the hardest part of my job, and the playbook only touches it once in the checklist.
- Who wrote this and any proof: a name, one anonymized brokerage result, what happens in the 20 minutes, and a booking link.

**Keep:** The 'Score yourself' scorecard. Sixteen yes/sometimes/no questions by leak, with 'a blank means nobody knows, which scores 0'. I'd hand it to all five managing brokers on Monday and have the baseline by Friday.
**Cut:** The healthcare reminder meta-analysis paragraph in the late-showing chapter. One line saying 'no showing-specific study exists' is enough.

### Seat C: Managing broker of a 40-agent residential office; has sat through every proptech pitch since 2015 and trusts none of them.

Overall 6 · book the call: **no** · stopped reading at: The number a client remembers is the one you said first, at 'I read the questions, not the answers.' I skimmed from there to the scorecard and the templates.

> It knows my world better than most vendor decks (round-robin, independent contractors, the August 2024 buyer agreement, Fair Housing on templates), and I'll run the weekend-lead and 10-open-files checks Monday morning myself. But it's anonymous, says it hasn't done this for brokerages and only read half the NAR FAQ, and every fix is something kvCORE or Follow Up Boss already sold me, so I keep the checklist and skip the call.

**Top fixes**

1. *The number a client remembers is the one you said first*: Delete 'I read the questions, not the answers.' State what every broker already knows from August 17, 2024: a written buyer agreement before touring, a compensation amount that is specific and not open-ended, no compensation offers on the MLS. Then list the NJ, NY and CA forms or rules for counsel to confirm. (Saying you only half-read the one document my whole industry rewired itself around marks you as an outsider, and I stop trusting every chapter after it.)
2. *Most leads die between "assigned" and "touched"*: Say plainly that Follow Up Boss, kvCORE and Lofty already alert, re-route and auto-text. Change the fix from 'turn on an instant text' to 'audit what your CRM already does, whether it's on, and why agents ignore it.' Split company leads from agent leads, and use speed to lead, pond and ISA. Replace the 21x callout, which the next paragraph tells me not to believe, with the 20-weekend-leads quick win. (Instant text-back is the pitch I've heard every year since 2015. Presenting it as new reads like one more vendor, and the self-debunked stat in a big box is whiplash.)
3. *After contract, silence reads as trouble*: Drop the 'what this means' inspection note. Replace it with 'send the inspector's summary and tell the client to call the inspector with questions.' Rewrite the workflow for NJ attorney review, NY attorney-run contracts and CA escrow. Say where the milestone dates actually live (lender, attorney, escrow), not just the TM system. (My E&O carrier would flag the inspection note on sight, and the generic workflow shows the writer hasn't sat through a closing in my states.)
4. *What the leaks cost you*: Add the costs a broker actually books: commission cut at the closing table to save a deal, E&O deductibles and license complaints, and agent attrition tied to stale company leads. Separate the brokerage share on company leads from the normal split. (My P&L doesn't feel a late showing. It feels an agent taking a $3,000 haircut at the table and a producer leaving for another brand.)
5. *Book the free 20-minute call / What a diagnostic looks like for a brokerage*: Put a name and a firm on it. Say what I walk away with from the 20 minutes even if I never hire you, such as my scorecard read back with the one leak to fix first. Add a single-office scope and a price range, not 'quoted on the call.' (Anonymous, no track record by your own admission, no price, and a one-line call page give me no reason to spend 20 minutes with another tech seller.)

**Wrong for my industry**

- 'The CRM creates a record. Often nothing alerts anyone.' -> Follow Up Boss, kvCORE and Lofty push an instant alert to the agent. The alert fires; the agent ignores it. Claim windows, ponds and re-assignment rules already exist in those systems. The problem is that nobody enforces them, not that they're missing.
- 'Write a re-route rule: if the assigned agent has not touched the lead... it moves to the next agent' -> That only works on company-generated leads. Sphere leads and leads from an agent's own Zillow or portal spend belong to the agent. Re-route one of those and you have a contract fight and an agent walking out with their book.
- 'Your transaction-management export: contract date, inspection, appraisal, commitment and clear-to-close dates' -> SkySlope, dotloop and Brokermint hold compliance documents. Commitment and clear-to-close are lender milestones agents rarely key in, so that report usually won't exist. The playbook does say a missing report is a finding, but it presents this one as standard.
- 'A one-paragraph "what this means" note with every inspection report' -> Agents interpreting inspection findings is E&O exposure. We train agents to send clients back to the inspector or a licensed specialist. My carrier would not let the brokerage, or software, write that paragraph.
- Leak 4 workflow, 'inspection, appraisal, financing and title run on their own clocks' -> For a playbook that says NJ/NY/CA first, it leaves out NJ attorney review, the NY attorney-drafted contract (the quiet stretch there often comes before contract, between accepted offer and signing), and the CA escrow officer who actually sends status. Attorneys and escrow own much of the client communication this chapter assigns to the agent.
- 'Commission, credits or closing costs moved after the client thought they were set, and the change was spoken, not written' -> Commission sits in a signed listing or buyer agreement and rarely moves by phone. What moves is concessions, repair credits, seller-paid buyer-agent compensation, and the agent's commission cut at the closing table to save the deal.
- 'Confirmation and reminder messages for every showing... sent from one system, not from each agent's phone' -> ShowingTime already confirms and reminds the agents. A brokerage system texting the agent's client in the brokerage's name runs into agent ownership of the relationship, which the playbook only raises on page 11.
- 'Open houses staffed by two' -> Not realistic at most brokerages. One agent hosts to pick up buyers. Two-person staffing is a safety policy, not a customer-service fix.
- 'We compare your Google and portal reviews to those records' -> Zillow and Realtor.com reviews sit on agent profiles, not the brokerage's. The brokerage mostly has only its Google listing.

**Missing**

- The agent side of the business. A managing broker's real customer is the agent: recruiting, retention, and agents who leave because company leads go stale or the referral split feels unfair. None of it appears.
- The split between company-generated and agent-generated leads, and the referral split the brokerage keeps on company leads. That changes J in the cost table.
- My vocabulary: speed to lead, ISA, pond, lead claim, teams inside the brokerage that run their own lead routing.
- An admission of what my existing CRM and ShowingTime subscriptions already do, with a check of whether it's switched on, before anything new gets bought.
- A version for a single-office brokerage. Everything is 'by office' and 'best versus worst office', and at 40 agents in one office I have nothing to compare against.
- The state forms I live with, which I expected given NJ/NY/CA first: the NJ Consumer Information Statement, the NY agency disclosure form, and California's written buyer-representation agreement rule. At minimum, name them for counsel to check.
- TRID: the Loan Estimate and the Closing Disclosure are where the numbers formally change, and they come on federal timelines. Leak 3 should be built on them.
- RESPA where brokerages actually get caught: affiliated business arrangement disclosures and marketing services agreements with lenders and title companies, not just the general kickback rule.
- Who wrote this, and one real result, even a small one.

**Keep:** The 'Quick win this week' to pull the 20 most recent weekend portal leads and write down the minutes to first human touch. It needs no software and no consultant, and it will embarrass the right people at my Monday sales meeting.
**Cut:** The healthcare reminder analogy (the BMJ Open and Cochrane paragraph) in the showings chapter. Clinic no-show statistics do nothing for a broker and slow down the one chapter I already doubted.


## title-escrow

### Seat A: President and owner of a 25-person title agency with 3 offices in New Jersey, running SoftPro.

Overall 6 · book the call: **maybe** · stopped reading at: What the leaks cost you, in your own numbers. The 10-variable worksheet and the made-up $1.13M example lost me, and I flipped ahead to the diagnostic page looking for a price.

> It's honest, it's organized, and the per-office scorecard is something I'd actually hand my three managers on Monday, but it reads like it was written for a California escrow shop: no attorneys, no CCOs, no municipal searches, and 'officer' everywhere when I run processors and closers. I'd take the 20 minutes only if they could show me what they build on top of SoftPro that my SoftPro rep and the wire-verification tool I already pay for don't, and I'm not bringing 20 closed files to a stranger to find out.

**Top fixes**

1. *Agents leave quietly when the phone goes to voicemail*: Add the attorney as a customer and referral source, and rewrite the roles for an NJ shop: order entry, processor, closer, post-closer, not one 'officer' who owns everything. (In North Jersey the attorney picks the title company. Leaving attorneys out tells me in the first chapter that the author has never sat in an NJ closing.)
2. *The file that goes quiet makes the agent call you*: Name the real NJ stall points (CCO and certifications, municipal searches, payoff letters, judgments and name clearance, open permits, seller residency forms) and give a two-line plain-language update template for each. (That's where my files go quiet. 'Payoff, lien release or a seller' is national boilerplate I can't hand to a processor.)
3. *What a diagnostic looks like for a title or escrow firm*: Say exactly what you'd build on top of SoftPro (milestone-triggered messages, custom fields, integrations), how it differs from SoftPro's own automation and the tools I already license, and give a fee range. (My first question on the call is 'why not just ask my SoftPro rep?' If there's no price, I assume it's expensive and don't book.)
4. *CTA (Book the free 20-minute call) and What a diagnostic looks like*: Stop asking me to bring my last 20 closed files to a 20-minute call. Ask for my scorecard and worksheet totals, and say how you handle data and NDAs before you see any file. (Your own Watch-out box says no vendor sees customer NPI before a contract and an assessment. The CTA asks me to break that rule on the first call.)
5. *What the leaks cost you, in your own numbers*: Replace the inquiry-conversion math with lost-referrer math: referral sources who sent fewer files this quarter than last, times their average files, times net fee. Tie the figures leak to LE/CD tolerances and lender cures. Mark which inputs need a manual two-week sample. (Title orders don't convert like leads. Referrers drift. Math I recognize gets pulled. Math that doesn't fit my business gets skipped.)

**Wrong for my industry**

- 'Your customers are four different people: the agent, the lender, the buyer and the seller.' -> In North Jersey the buyer's attorney usually picks the title company and runs the closing. Attorneys are my biggest referral source and they're missing from the whole playbook.
- 'From that moment one officer owns the file and one phone number goes with it' (and 'officer' throughout) -> That's the West Coast escrow-officer model. A 25-person NJ shop splits order entry, examiners or outside searchers, processors, closers and post-closing. The closer at the table isn't the person who's supposed to answer the new-order email.
- 'The notary was forty minutes late' / reminders to 'the signer and the notary' -> NJ purchase closings mostly happen at the attorney's office or ours, with our closer or the attorney. Mobile notaries are a refi and remote-signing issue, not the main closing-day risk.
- 'Your escrow software holds original and current closing dates' -> SoftPro overwrites the closing date field. The original date only survives in the audit history or in a custom field I'd have to set up, so this isn't a clean report I can just run.
- 'Your phone log by call type' / 'Status calls per month' -> Nobody's phone system tags calls as status calls. That's a manual two-week tally, and the playbook should say so.
- 'M: new-order inquiries per month answered late or lost ... share ... that become an order' -> Title orders don't come in as leads that convert. The attorney or agent already chose us. What we actually lose is the next file quietly going somewhere else, and this math doesn't capture that. The $1,134,000 example reads like a sales funnel, not a title agency.
- 'A number that moves between estimate and statement' -> Doesn't mention Loan Estimate versus Closing Disclosure tolerances, which is where a moved title fee actually hurts us with the lender. In NJ the premium is a filed rate, so the premium itself doesn't drift. What moves is payoffs, endorsements, tax and municipal figures, and the transfer fee.
- 'ALTA's Best Practices ... the text sits behind a membership wall' -> As far as I know ALTA posts the Best Practices framework publicly. I have the PDF. And my underwriter's requirements are what I actually get audited on.
- 'Does the buyer hear when the deed is recorded?' -> In NJ the buyer's attorney usually passes that along, and county recording can lag for weeks. The post-closing leak that actually bites is tracking the seller's mortgage discharge after payoff and getting the final policy out.

**Missing**

- Attorneys as customers and referral sources, and the attorney review period at the front of the file.
- The NJ reasons files actually stall: CCO and smoke/CO/fire extinguisher certifications, municipal tax, water and sewer searches, open permits, judgment and name clearance, seller residency (GIT/REP) forms, Realty Transfer Fee, bulk sale notice on commercial deals.
- Search and exam turnaround from outside search vendors as a quiet-file cause.
- Post-closing: mortgage discharge tracking, recording rejections, final policy turnaround, underwriter remittance.
- Actual SoftPro how-to: which report, which field, how to set up a milestone or task, what a custom field for 'original closing date' looks like.
- What Auctus actually builds and how it plugs into SoftPro, compared with SoftPro's own automation, integrations and the portal and wire-verification tools I already pay for.
- A price or at least a range, who the author is, and one real example, even a small one.
- Workload per processor and closer (open files per head) as a cause of the callback leak.
- Anything on commercial files.

**Keep:** The per-office scorecard, plus 'the prize is the gap': compare my best office with the other two on the same workload instead of using an industry benchmark. I have three offices and I already suspect one of them, and this gives me a way to prove it.
**Cut:** The 'What it sounds like' composite quotes in every chapter. The author admits they're made up, and I hear the real versions every day, so they're a page of filler.

### Seat B: Closing and escrow operations manager at a 25-person NJ title agency; I schedule closings and chase lender conditions.

Overall 6 · book the call: **maybe** · stopped reading at: What the leaks cost you, in your own numbers (the M x C x J algebra goes to the owner; I picked up again at Templates you can use today)

> It's the first vendor piece I've read that names SoftPro and Qualia, gets the three-business-day CD rule right and admits it has no benchmarks, and I'd hand the scorecard and the status-update template to my processors tomorrow. But it reads like it was written for a West Coast escrow shop where agents order title, not an NJ office where the attorney orders it and closings slip because the CTC and the lender's closing package land the morning of, so I'd forward it to the owner as a checklist before I'd ask for a call.

**Top fixes**

1. *Agents leave quietly when the phone goes to voicemail (and The short version)*: Add the buyer's and seller's attorneys as customers and as the order source. Say plainly that in North Jersey the attorney orders title after attorney review and often runs the closing. Make one composite an attorney's paralegal asking for the commitment. (The first two pages are where I decide whether the writer knows NJ. Leaving out attorneys tells me they don't.)
2. *The closing that starts late is the one agents remember*: Lead with the lender-side causes: late CTC, closing package arriving the day of, CD balancing back and forth, payoff, municipal search or CO not back. Add a number to pull (files where CTC arrived less than 48 hours before closing) and a daily board of files closing in three business days without CTC, docs or a balanced CD. (That's what I chase every day. Notary reminders are the smallest slice of why my closings move.)
3. *A number that moves between estimate and statement costs you the next file*: Name what actually moves (payoffs, tax adjustments, final water/sewer, municipal liens, transfer fee and mansion tax, lender charges). Separate our fee quote to the lender from the Loan Estimate, explain the tolerance buckets, and note that filed title rates rarely change. (As written it sounds like our premiums move, and in NJ they don't. Get this right and the variance check is something I'd actually run.)
4. *What a diagnostic looks like for a title or escrow firm*: Say who you are and which title systems you've actually connected to. Say what you'd build that Qualia's or SoftPro's own milestone emails don't already do. Give a price range, and end with a clear booking line that says what the 20 minutes covers. (Right now the section tells me I can do it all myself and gives me no proof, no price and no way to book from the page, so there's no reason to call.)
5. *Vocabulary throughout, plus the Invented example*: For the NJ edition swap 'officer' and 'escrow company' for processor, closer, settlement agent and title agency, and use 'clear to close' and 'title commitment'. Rescale the invented example to a one- or two-office, 25-person agency. (The words and the scale are how I tell whether it's about my office. An eight-office, $1.1M example is somebody else's company.)

**Wrong for my industry**

- 'Your customers are four different people: the agent, the lender, the buyer and the seller' -> in NJ the buyer's and seller's attorneys are customers too, and in North Jersey the buyer's attorney is usually the one who orders title and runs the closing. They aren't in the playbook at all.
- 'officer' / 'escrow officer' / 'escrow company' used throughout -> that's California language. In an NJ title shop the file belongs to a processor before closing and a closer or settlement agent at the table. The wording tells me the writer hasn't worked in an NJ office.
- 'An order opens from the contract' -> in NJ the order usually comes after the three-business-day attorney review ends, from the attorney's paralegal or the lender, not straight off the contract from the agent.
- 'An early fee estimate goes out with the order or the commitment... line up the first estimate against the final settlement statement' -> this mixes up our fee quote with the lender's Loan Estimate. On a financed deal the thing that matters is LE-to-CD tolerance (zero, 10%, unlimited) and what we quoted the lender. NJ title premiums are filed rates and rarely move. What actually moves is payoffs, tax adjustments, final water/sewer, municipal liens and searches, CO fees, the realty transfer fee and mansion tax, and lender charges.
- 'The closing that starts late' / 'Where it hides in your workflow' -> it treats late closings as a scheduling and notary-reminder problem. In my office closings slip because the clear to close came late, the lender package arrived the morning of, the CD wouldn't balance with the lender, or the payoff, municipal search or CO wasn't back. Reminders fix the smallest part of that.
- Worksheet 'C: share of promptly answered inquiries that become an order' and the 8-office invented example -> most of what comes in is already an order, so a slow acknowledgement doesn't lose that order; it puts the next one at risk. The formula counts the wrong thing. And 50 lost inquiries a month per office, adding up to $1.1M a year, is far off the scale of a 25-person agency.
- 'Watch out' boxes leading with the FTC Safeguards Rule, 16 CFR 314 -> for a title insurance producer I'd expect the state insurance department (NJ DOBI), ALTA Best Practices and our underwriter's audits to be the frame. I'm not a lawyer, but at least say the FTC rule may not be the one that applies to an insurance agent.

**Missing**

- Attorneys: attorney review, attorney-ordered title, attorney-run closings in North Jersey, and the paralegal who calls for status.
- Clear to close and lender closing-package timing, the lender-side cause of most moved closings.
- CD balancing with the lender and the TRID tolerance buckets.
- NJ-specific figure movers: realty transfer fee, mansion tax, final water/sewer readings, municipal tax and lien searches, CO and smoke certificates, GIT/REP forms for nonresident sellers.
- Funding: chasing the lender's wire and funding numbers before we can disburse.
- Post-closing chase: mortgage discharge tracking, recording rejections, policy issuance.
- What Qualia and SoftPro portals and milestone emails already do, and what this adds on top.
- Who wrote this, what agencies they've worked with, which systems they've actually connected to, a rough price, and a line in the body telling me how to book and what the 20 minutes covers.

**Keep:** The quiet-file section with the status-update template ('waiting on (item) from (party), expected by (date). Nothing is needed from you today.') and the five-files-today quick win. I'd use both tomorrow, and they'd cut 'where is my file' calls right away.
**Cut:** The wire-fraud stats detour in the callback chapter, meaning the IC3 category definitions and the ALTA survey caveats. I already know wire fraud is real, and three paragraphs of hedged statistics break up the most practical chapter. Cut the BMJ healthcare analogy too.

### Seat C: Agency-compliance rep at a title underwriter who audits agents against ALTA Best Practices and strikes any claim that has no source.

Overall 5 · book the call: **no** · stopped reading at: finished

> It is more honest about its sources than most vendor pieces that cross my desk, and the Reg Z, RESPA and IC3 citations hold up. But it says ALTA's Best Practices sit behind a membership wall when they are public, it leaves out the seller's CD duty that actually lands on my agents, and its own number-change template puts NPI in plain email, so I would tell my agents to hold until those are fixed, and I would want Auctus's security answers in writing, not a call.

**Top fixes**

1. *Agents leave quietly when the phone goes to voicemail (Watch out)*: Delete the 'membership wall' line. Cite the public ALTA Best Practices framework, Pillar 3 for NPI and service-provider oversight, and make the underwriter agency agreement plus Pillar 3 the anchor, with 16 CFR 314 as the backstop for non-insurance escrow companies. In the same pass, strike or label the two unhedged claims: 'most common call' and 'the one place where a slow reply costs real money'. (I audit on ALTA. One wrong line about ALTA's own framework makes me re-check every other citation, and the reader's underwriter will catch it too.)
2. *The closing that starts late is the one agents remember*: Add the seller's CD as the settlement agent's own duty under 12 CFR 1026.19(f)(4). Move fix step 4 from 'inside three business days with no CD delivered' to 'six to seven business days out with no CD issued', and add a closing-day check that the seller's CD is ready. (The only TRID duty that sits on the agency itself is missing, and the alert as written fires after the closing is already lost.)
3. *A number that moves between estimate and statement costs you the next file*: Split it. For financed deals, compare Loan Estimate to Closing Disclosure and name the tolerance buckets and the lender's cure. For cash deals, define the estimate as your pre-closing settlement statement. Add one line that NJ premiums are filed rates and should move only with price, loan amount or endorsements. (A tolerance cure is when a lender decides whether to keep a settlement agent on its approved list. That is the real cost of this leak, and the chapter never names it.)
4. *Templates you can use today*: Send Template 3 through encrypted email or the client portal, and keep dollar figures and loan numbers out of every plain-email and text template. Then add AI-vendor questions to 'Before you automate anything' (where NPI is stored, model retention and training, encryption, SOC 2 or equivalent, subprocessors, cyber coverage) and print Auctus's own answers in 'What a diagnostic looks like'. (The book's own NPI rule is broken by its own template. 'Assess the vendor, including me' with no answers reads like a pitch; written answers would read like a vendor I could approve.)
5. *What the leaks cost you, in your own numbers*: Rebuild Leak 1 around the next order lost from an agent or attorney who stopped sending files, not the order already opened. Define J as agent-retained premium after underwriter remittance plus settlement and escrow fees. Cut the invented example to one office at plausible volume. On the scorecard, score each leak as an average per question. (Gross premium and a $1.13M example inflate the leak. An owner who knows his retention split will discount the whole worksheet.)

**Wrong for my industry**

- "ALTA's Best Practices also cover vendors, but the text sits behind a membership wall, so I do not quote it" -> Wrong. ALTA publishes the Best Practices framework and assessment procedures free on alta.org. Pillar 3 (NPI and information security, including service-provider oversight) is the control this paragraph is reaching for, and Pillar 7 covers complaint handling. For a reader who audits on ALTA, this line sinks the whole Watch-out.
- "The duty sits on the creditor" (closing chapter) -> Only for the borrower's CD. The seller's Closing Disclosure is the settlement agent's own duty under 12 CFR 1026.19(f)(4), due at or before consummation. The one TRID duty that lands on my agents is the one not mentioned.
- "Check daily for files closing inside three business days with no CD delivered" -> That alert fires after the date is already lost. The check has to run six to seven business days out, while the lender can still get a CD received on time.
- "the gap between the early fee estimate and the final settlement statement" -> On a financed deal the comparison that matters is Loan Estimate against Closing Disclosure, with tolerance buckets (zero, 10% aggregate, or none, depending on shopping and the provider list). When title fees bust tolerance the lender pays the cure and remembers who caused it. 'Early fee estimate' never names any of that. In NJ the premium is a filed rate, so it should only move with price, loan amount or endorsements.
- "commitment" used throughout, plus "For a California escrow company the same leaks apply" -> California title runs on the preliminary report, and DFPI-licensed independent escrow runs on escrow instructions and an estimated settlement statement. One sentence does not translate NJ vocabulary for the second market.
- "Your customers are four different people: the agent, the lender, the buyer and the seller" -> For an NJ-first audience the buyer's attorney is missing. In North Jersey the attorney usually orders title and runs the closing, and is the referral source that matters most.
- 16 CFR 314 as the anchor in two Watch-outs and the automation checklist -> For a licensed title insurance agent, GLBA safeguards enforcement generally runs through the state insurance regulator, not the FTC; the FTC rule fits non-insurance escrow and settlement companies better. What binds every agent regardless is the underwriter agency agreement and ALTA Pillar 3. The 'ask your counsel' hedge is honest, but it anchors on the weakest authority.
- Template 3, 'Number change, email to agent and client' -> Puts the address, line items and dollar amounts in a plain email, which breaks the book's own NPI Watch-out. Pillar 3 expects encrypted email or a portal for that. The template should say so.
- "'Where is my file?' is the most common call a title company gets" -> Stated as fact with no source, in a book that labels every other claim. Strike it or mark it as your observation.
- BEC callout: "It is the one place where a slow reply costs real money" -> Unhedged in the callout, then walked back two paragraphs later as the author's own reasoning. It also contradicts the book's own thesis that slow replies cost files.
- "My rule of thumb, not a rule from a regulator: confirm every change by calling a number you already hold" -> Mislabeled. Out-of-band verification to an independently verified number is standard in underwriter wire-fraud bulletins and ALTA's wire-fraud guidance. Cite the industry, not yourself.
- Worksheet "M: new-order inquiries ... answered late or lost" and "J: average net fee per order" -> The chapter measures reply time on orders already opened; a slow reply loses the next order, not this one, so the model mixes two things. J has to be agent-retained premium after underwriter remittance plus settlement fees, or every leak is overstated. The invented example (50 lost inquiries a month per office, $1.13M a year) is past plausible for a 5-to-60-person agency.

**Missing**

- A map of the four leaks to ALTA Best Practices pillars (3 for NPI and vendors, 5 for recording and policy delivery, 7 for complaints). That is the language lender vendor-management teams and underwriters already score agencies in.
- The seller's CD and the settlement agent's own TRID duties.
- Loan Estimate tolerance, cures, and how lenders count them against a settlement agent.
- Post-closing timeliness as a number: days from closing to recording and to policy delivery. The quiet file does not end at funding, and that is what I audit.
- A response plan when a wire is diverted: call the bank to recall, file with IC3, notify the underwriter. A wire-fraud Watch-out with no response step is half a control.
- Disbursement controls when a figure moves late: re-verify payoff and proceeds instructions before the wire, and keep three-way reconciliation clean.
- AI-specific vendor questions: where NPI is stored, whether the model provider retains or trains on it, encryption, SOC 2 or equivalent, subprocessors, cyber and E&O coverage. And Auctus's own answers to them.
- State specifics for the stated markets: NJ DOBI and filed rates, attorney closings in North Jersey, DFPI escrow licensing and prelims in California, NYDFS Part 500 if the agency also writes in NY.
- A fallback for agencies whose phone system does not log call type, such as a five-day hand tally.
- Per-leak subtotals on the scorecard. The leaks carry 4, 3, 2 and 3 questions, so 'start with the leak that scored lowest' compares unequal totals.
- One baseline period. The score bands say two weeks, the 30-day plan says one week, the automation checklist says thirty days.

**Keep:** The labeling discipline: every target marked 'a target I suggest, not an industry fact', every quote marked as a composite, and the IC3 caveat that closing-wire spoofs sit under BEC, not Real Estate. That is more careful than most underwriter marketing I review.
**Cut:** The IC3 and ALTA survey block in the callback chapter. It leads with a $3 billion all-industry BEC number that is not about title, then spends three paragraphs walking it back. Keep one sentence and the ALTA 40% figure, or move it into a short wire-fraud box with a response plan.


## wealth-advisory

### Seat A: Founder and CEO of a $1.4B AUM independent RIA, 9 advisers, 2 offices in NJ/NY, Redtail plus Schwab and Fidelity custody, pure RIA (not dually registered).

Overall 6 · book the call: **maybe** · stopped reading at: Leak 3, at the FINRA arbitration stat. I skimmed Leak 4 and jumped to the scorecard and cost worksheet.

> It knows my CRM, my custodians and the ACATS wait, and the billing-run exercise is something my COO can do Friday, but it keeps leaning on FINRA rules and FINRA arbitration numbers that don't govern a pure RIA, and every leak has a boutique-bank aside that tells me it wasn't written for me alone. I'd hand it to my COO to score, but I'm not letting an unnamed firm that says it hasn't run this for enough firms near client records without a name, an RIA track record and a security posture my CCO can put through vendor due diligence.

**Top fixes**

1. *Leak 3: The fee that surprises a client was explained once, out loud*: Replace the FINRA arbitration stat and the FINRA 2210 Watch out with RIA anchors: the fee description in Form ADV Part 2A and the advisory agreement, billing-period and proration rules, and SEC exam attention to fee billing errors. Move FINRA material into a box labeled 'broker-dealers and dual registrants only'. (FINRA citations on the fee leak tell an RIA founder the author doesn't know which regulator I answer to, and the fee leak is the one I care most about.)
2. *Each leak's 'What it sounds like' and 'Where it hides' (boutique bank lines)*: Pull every sponsor, mandate and buyer-list line into one sidebar per leak, or into a separate boutique-bank edition, so the RIA path reads clean. (Hitting a banker-on-a-flight aside four times makes it feel generic and slows the read.)
3. *What a diagnostic looks like for an advisory firm*: Name the person who does the work and their RIA or wealth-ops background. State the security posture up front (SOC 2 or equivalent, NDA, insurance, readiness for a vendor due diligence questionnaire). Give a price range. Replace 'I have not run this for enough firms' with what has been done and for whom. (Reg S-P means my CCO has to vet a vendor before I'd spend 20 minutes, and an honest admission of no track record without a name is what kills the call.)
4. *Leak 1: The question nobody answered sits in a queue with no owner*: Center the prospect path on referrals: a CPA or client intro, a custodian referral-program lead, the time to a personal reply from the lead adviser. Drop the same-hour booking link for referred prospects and keep it for cold web inquiries. (That's where my new households come from. Website forms are a rounding error.)
5. *Leak 2 and What the leaks cost you*: Cut the healthcare no-show stat. Add NIGO rate and ACATS rejection reasons to the number to pull, and add a capacity line to the worksheet: associate and adviser hours per week spent chasing custodian status x loaded hourly cost. (My business case for any fix is getting adviser capacity back, and a clinic reminder study doesn't make that case.)

**Wrong for my industry**

- Leak 3, '125 customer arbitrations in FINRA's Errors-charges category' -> FINRA arbitration is a broker-dealer customer forum. My clients don't go there. The fee risk for an RIA is SEC exam findings on fee billing errors and what Form ADV Part 2A and the advisory agreement say, and neither is mentioned.
- Leak 3 Watch out and Templates appendix, FINRA Rule 2210 retail communication and principal approval -> doesn't apply to a pure RIA. It's presented as the main template gate when for me the questions are whether it's an advertisement under the Marketing Rule and my own supervisory policies. It should be labeled broker-dealer or dual-registrant only.
- Leak 4 Watch out, 'Do not follow a good explanation with a request for a review' -> since the 2022 Marketing Rule compliance date, testimonials are permitted with disclosures and oversight. Treating them as nearly off-limits is overcautious, and an RIA founder knows that.
- Leak 4 Watch out, 'The ask-for-a-review step in the generalist playbook' -> refers to a document I never received. It reads like a template leftover.
- Leak 4 fix 3, 'Send a short note when a portfolio change is made' -> I can't do that for discretionary rebalancing across 1,300 households. Scope it to material allocation or strategy changes.
- Invented example, 6% of households leaving a year citing service -> far above what an RIA my size sees in total attrition. Even labeled as invented, it makes the prize look inflated.
- Leak 1, 'Answer prospects the same hour with a booking link' -> at my size new households come from CPA and attorney referrals, client referrals and custodian referral programs. Answering a CPA's personal intro with a booking link would damage the relationship.

**Missing**

- Form ADV Part 2A as the place fees are disclosed, and SEC exam focus on fee calculation and billing errors as the real cost of Leak 3
- Referral-source workflow: CPA/attorney centers of influence, client referrals and custodian referral programs, and how fast an intro gets a personal reply
- Ops vocabulary my team uses: NIGO rates on account opening, ACATS rejection reasons, and the performance and billing system (Orion, Black Diamond, Addepar, Tamarac) as where report dates slip
- Adviser and associate hours lost each week chasing custodian status, as a cost line in the worksheet. For me capacity is the bigger cost than attrition.
- Named archiving vendors (Smarsh, Global Relay) or at least how an AI-drafted message reaches the archive
- Who is behind Auctus, what RIA work they have done, and their data security posture (SOC 2 or equivalent, NDA, cyber insurance) for my Reg S-P vendor due diligence
- A price range or engagement structure
- Adviser departures and next-gen heirs as attrition drivers, so I can tell service leaks apart from the exits that actually hurt RIAs

**Keep:** The cost section's 'prize': each team's loss rate minus my best team's rate, times its households, times revenue. It compares my firm to itself, not to a benchmark I'd argue with, and it's the page I'd forward to my COO.
**Cut:** The two borrowed stat callouts, the healthcare no-show relative risk and the FINRA 'Errors-charges' arbitration count. Neither is about an RIA and both make the playbook look like it was hunting for numbers.

### Seat B: COO of a $1.4B AUM NJ/NY RIA; owns onboarding, transfers, the CRM and service requests.

Overall 6 · book the call: **maybe** · stopped reading at: Leak 3, at the FINRA arbitration stat; skimmed the rest of Leak 3 and Leak 4, then came back for the scorecard, the 30-day plan and the transfer template.

> Leaks 2 and 4 are my actual job, the transfer quick win and the 'custodian wait counted apart' split are things I would hand my ops lead Monday, and it is the rare vendor piece that gets books-and-records and off-channel archiving right. But it never says NIGO, leans on FINRA 2210 for a firm that is not a FINRA member, keeps drifting to boutique banks, and never shows how it would bridge Schwab status into my CRM, which is the only reason I would let an unproven outside firm near our client data.

**Top fixes**

1. *Leak 2 and Leak 4: Where AI helps, where a person decides*: Show the custodian-to-CRM bridge concretely: which status feeds exist for Schwab, Fidelity and Pershing into Redtail, Wealthbox and Salesforce FSC, what can be automated versus re-keyed, and one worked example of an open transfer flowing from custodian status to an owner task to a client message. (That gap is the leak I own and the one thing I cannot fix with a spreadsheet this week; it is the only reason I would take the call.)
2. *Leak 2: The number to pull*: Make NIGO rate the headline onboarding metric, and split transfers into ACATS in good order, ACATS rejects and non-ACATS, each with its own threshold in the quick win. (That is how my ops team already counts; without it the playbook reads like an outsider describing our queue.)
3. *Leak 3 Watch out, Before you automate anything, Templates appendix*: Split the compliance notes by registration: RIA-only (marketing rule, 204-2, Reg S-P), broker-dealer or hybrid (2210, 17a-4). Note that informational status and fee notes may fall under 2210's own pre-approval exceptions and let the CCO confirm. (Most RIAs my size are not FINRA members; citing the wrong rule stalls every template in compliance review and makes the whole piece look less expert than it is.)
4. *Leaks 1 to 4 boutique-bank lines, the diagnostic, and the Leak 4 Watch out*: Move every boutique bank, broker-dealer and mandate example into its own edition, and remove the reference to 'the generalist playbook', a document I never received. (Every 'at a boutique bank' line and the stray template reference tell me this was written for three industries at once, not for me.)
5. *What a diagnostic looks like for an advisory firm*: Add the author's name and background, one paragraph on data handling (records stay on our systems, what you would sign, SOC 2 or equivalent), one anonymized pilot result, and say 'free 20-minute call' in plain words. ('I have not run this for enough firms' is honest, but on honesty alone I cannot clear an unknown vendor through Reg S-P service-provider diligence or justify the time to my managing partner.)

**Wrong for my industry**

- Leak 3 Watch out and Templates appendix: 'a template that reaches more than 25 retail investors in 30 days may need principal approval' -> FINRA Rule 2210 binds broker-dealer members, not a standalone RIA; for us the frame is the marketing rule and 204-2. Even for a hybrid, my CCO reads 2210(b)(1)(D) as excepting informational notes that make no recommendation and promote nothing, which is what a fee-calculation or transfer-status note is. Leading with 2210 overstates the burden and will get templates stalled for the wrong reason.
- Leak 2: 'An ACATS transfer waits on the other firm' and the quick win's single 10-day threshold -> an in-good-order ACATS clears in about a week. The long waits are ACATS rejects (title or SSN mismatch, missing statement, non-transferable proprietary funds) and non-ACATS moves (401(k) rollovers, annuities, held-away assets). One queue with one threshold hides where the delay actually is.
- Leak 1, step 3: 'The task has no due time' -> Redtail and Wealthbox both ship workflow templates with due dates on every step. The leak is adoption and nobody watching overdue steps, not a missing feature. Saying otherwise tells my team the author has not used the tools.
- Leak 3: 'the billing run' / 'billing system' -> at an RIA billing runs inside the portfolio accounting platform (Orion, Black Diamond, Tamarac, Addepar), and report delays usually trace to reconciliation there. Name it or my ops lead will not know where to pull.
- Leak 3: FINRA 2025 'Errors-charges' 125 arbitrations -> most RIA advisory agreements send disputes to AAA or JAMS, not FINRA. The number says nothing about a firm like mine.
- Leak 1 and the cost worksheet: speed-to-lead on website inquiries as a headline lever -> at a $1.4B RIA most new households come from client and CPA/attorney referrals, not web forms. Thirty website inquiries could be half a year of ours. The referral handoff is the leak worth measuring.

**Missing**

- NIGO (not in good order) rate as the core onboarding and transfer metric, by form type and by custodian.
- How custodian status (Schwab Advisor Center, Fidelity Wealthscape, Pershing NetX360) actually gets into Redtail, Wealthbox or Salesforce FSC: which feeds and integrations exist, what is still swivel-chair, what AI can realistically watch.
- Portfolio accounting and reporting platforms (Orion, Black Diamond, Tamarac, Addepar) as the place where report delays and billing surprises start.
- Capacity ratio: households per service associate and per ops FTE, which is how I staff and how I would size any fix.
- Seasonal load: RMDs and Q4 distributions, tax-season cost-basis and 1099 questions, which is when every one of these leaks spikes.
- Standing instructions (MoneyLink, SLOAs) and e-signature or digital account opening as the levers that remove steps, not just track them.
- Archiving vendors (Smarsh, Global Relay or the CRM's own capture) and how an AI-drafted message lands in the archive.
- Proof and diligence: the author's name and background, one anonymized result from a firm like mine, and the data-handling posture (SOC 2 or equivalent) my CCO will ask for under Reg S-P before a second meeting.
- An explicit 'free 20-minute call' line; the close only says the fee is quoted on the call.

**Keep:** Leak 2's quick win (pull every transfer open more than 10 days and send each client a one-sentence status today) together with the transfer-status template and the scorecard line on counting custodian wait apart from our own wait; that is a Monday-morning task for my ops lead.
**Cut:** The two borrowed stat boxes: the 0.75 healthcare no-show relative risk and the FINRA 'Errors-charges' 125 arbitrations, plus their caveat paragraphs. Both admit they do not apply to an advisory firm; dropping them makes the playbook shorter and more credible.

### Seat C: Chief compliance officer at a $3B SEC-registered RIA who reads every vendor document for SEC Marketing Rule and Reg S-P problems.

Overall 6 · book the call: **maybe** · stopped reading at: What the leaks cost you: your numbers, not an industry average (that page is for my COO; I skimmed it and picked back up at Before you automate anything)

> This is the first vendor document I have read that cites 204-2(a)(7), 17a-4(b)(4) and Reg S-P service-provider oversight correctly, and it puts me in the room before any client message ships, so it earns a hearing. But it says 'AI can draft' in every leak without once saying which model touches client NPI, it gives an RIA a FINRA rule where the Marketing Rule applies, and its fee section never mentions Form ADV or Form CRS, so my COO can take the call only after I have a written data-handling summary.

**Top fixes**

1. *What a diagnostic looks like for an advisory firm*: Add a half-page on data handling: which AI models and providers touch client data and where, no training on client data, retention and deletion, who on your side sees NPI, the NDA, 72-hour breach notice under amended 17 CFR 248.30(a)(5), your cyber and E&O coverage, and an honest statement of whether you have a SOC 2. (It is the first thing I ask any vendor. The playbook says 'AI can sort and draft' in every leak and never says where that AI runs, so I would block the engagement before the COO gets a vote.)
2. *Leak 3: The fee that surprises a client was explained once, out loud*: Anchor the fee fix to Form ADV Part 2A Item 5, Form CRS and the advisory agreement. Make the number to pull 'told vs agreement vs ADV vs billed', and present it as an add-on to the CCO's annual fee-billing test under 206(4)-7. Rewrite the scorecard question 'Is the way fees are calculated written in plain words and sent before the first bill?', because every RIA delivers ADV and CRS and will score itself a 2. (Billing errors come up in SEC exams again and again. Framed this way, I become the sponsor of the fix instead of the gate on it.)
3. *Leak 3 Watch out and Templates appendix*: Split template classification by registration. For RIAs: is it an advertisement under 206(4)-1(e)(1)? The one-on-one exclusion does not cover a mass template personalized only by name, and the prospect auto-reply with a booking link is the likeliest to qualify, with retention under 204-2(a)(11). For broker-dealers: Rule 2210, including the (b)(1)(D) exceptions for communications that make no recommendation and promote no product. Drop the flat 'must approve each one' line. (As written, an RIA gets a FINRA rule that does not govern it and nothing on the rule that does, and a broker-dealer gets an overstatement. Either way I stop trusting the citations.)
4. *Leak 1 through Leak 4 (the boutique bank and sponsor lines)*: Cut the boutique investment bank and broker-dealer mandate asides from this edition, or move them into one sidebar. Keep every leak about households, custodians, billing runs and review meetings. (Every leak has a line that is not about my firm. Mandates have no households, custodians or billing runs, and the asides tell me the author wrote for a category rather than for an RIA.)
5. *What a diagnostic looks like for an advisory firm (How long, To book)*: Name the author. Say exactly what booking gets me: free, 20 minutes, who joins, and that no client data is needed on the call. Fix the sizing tiers so they cover 50 to 500 staff and multi-office RIAs. Replace 'I have not run this for enough firms' with a concrete, true statement of what has been done so far. (An anonymous 'I' with no price, no references and an undefined call fails my vendor screen. The honesty is welcome, but it has to come with something I can verify.)

**Wrong for my industry**

- Leak 3 Watch out: 'under (b)(1)(A) a qualified registered principal must approve each one before its first use ... A fee note sent to every client is that kind of template' -> Overstated even for a broker-dealer: Rule 2210(b)(1)(D) exempts retail communications that make no financial or investment recommendation and promote no product from principal pre-approval, and those are supervised like correspondence. For a pure RIA, FINRA 2210 does not apply at all. The RIA question is whether the template is an 'advertisement' under 206(4)-1(e)(1), and the playbook never asks it.
- Leak 1 fix 4 'Answer prospects the same hour with a booking link' -> No Marketing Rule flag. A templated prospect auto-reply that offers advisory services to many people is likely an advertisement: the one-on-one exclusion does not cover a mass template personalized only by name. It must also be retained under 204-2(a)(11), and the only records cite given is (a)(7).
- Leak 3 fix 1 'Write down in plain words how fees are calculated. Send it before the first bill' -> RIAs already deliver Form ADV Part 2A (Item 5) and Form CRS at or before signing. The playbook names neither. A separate plain-words note that drifts from the ADV or the advisory agreement creates a disclosure inconsistency, which is a compliance problem.
- Leak 4 AI box 'A person checks that nothing sounds like a recommendation' -> A note explaining a portfolio change in an advisory account is about advice by definition. The real checks are consistency with the IPS and the ADV, no performance promises, and retention as a 204-2(a)(7)(i) record. This line reads as if it were written for a firm that does not give advice.
- Leak 2 'An ACATS transfer waits on the other firm' and the quick win 'every transfer open more than 10 days' -> Most ACATS transfers clear in about a week. Transfers stuck for weeks are mostly non-ACATS: annuity carriers, 401(k) rollovers, directly held mutual funds and estate paperwork. That is where the wait lives, and the playbook does not separate them.
- Leak 3 FINRA stat '125 customer arbitrations ... Errors-charges' -> FINRA arbitration is the broker-dealer forum. RIA advisory agreements usually send disputes to AAA or JAMS, so the number says nothing about my firm.
- How to use this, testimonial definition -> It quotes only prong (i) of (e)(17). The definition also covers client statements that solicit or refer, and that is what a 'refer a friend' or review ask actually triggers. Minor, but a CCO will notice.

**Missing**

- AI data handling: which model provider processes client data, where it is hosted, whether it trains on our data, retention and deletion, whether prompts and outputs are kept as books and records, and how AI drafts are supervised. SEC exams are asking about adviser AI use and AI claims.
- The specifics of amended Reg S-P that a vendor contract has to carry: notice from the service provider within 72 hours of a breach, a seat in our incident response program, and support for the 30-day customer notice.
- Form ADV Part 2A, Form CRS and the advisory agreement in the fee leak, plus the link to the CCO's annual fee-billing testing under 206(4)-7, which already samples invoices.
- A Marketing Rule check on every prospect-facing template, with 204-2(a)(11) retention.
- My actual systems: portfolio accounting and billing (Orion, Black Diamond, Addepar, Tamarac, Envestnet), archiving (Smarsh, Global Relay), and digital onboarding and e-signature at the custodian.
- Next-generation attrition, when a client dies and the spouse or heirs leave. It is the service-driven exit every RIA worries about.
- A named author, what the call is (free? how long? who joins?), and what the vendor will sign: NDA and data-processing terms.
- Diagnostic sizing for the stated audience of 50 to 500 staff. The tiers stop at 60.

**Keep:** The Leak 1 Watch-out and the 'Before you automate anything' checklist: every automated message is treated as a firm record under 204-2(a)(7) or 17a-4(b)(4), client messages go out only through archived channels, and every template goes to the CCO first. That is the gate I would have written myself.
**Cut:** The Robotham BMJ Open healthcare no-show callout in Leak 2, along with the FINRA arbitration count in Leak 3. The playbook itself admits both prove nothing about an RIA, and they take up space I would rather spend on ADV, CRS and the Marketing Rule.

