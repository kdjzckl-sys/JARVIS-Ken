# Reader council verdict, 2026-11-21-pass4

Three isolated reader seats per playbook (decision-maker, operator, skeptic), each graded alone against RUBRIC.md. Medians by code. Every fix below is the seat's own words.

| Playbook | Seats | Overall (median) | Book the call (yes/maybe/no) | relevance | accuracy | usefulness | credibility | clarity | length | design_structure | pull_to_call |
|---|---|---|---|---|---|---|---|---|---|---|---|
| accounting-firms | 3 | 6 | 0/2/1 | 7 | 7 | 7 | 6 | 7 | 7 | 7 | 4 |
| at-scale | 3 | 5 | 0/1/2 | 6 | 6 | 6 | 5 | 8 | 7 | 7 | 4 |
| construction | 3 | 7 | 0/3/0 | 8 | 7 | 7 | 6 | 7 | 7 | 7 | 5 |
| distribution | 3 | 7 | 0/3/0 | 8 | 7 | 8 | 6 | 8 | 7 | 7 | 5 |
| home-services | 3 | 6 | 0/2/1 | 7 | 8 | 6 | 6 | 8 | 8 | 7 | 4 |
| law-firms | 3 | 6 | 0/2/1 | 7 | 7 | 6 | 7 | 7 | 8 | 7 | 4 |
| property-management | 3 | 6 | 0/3/0 | 7 | 7 | 7 | 6 | 6 | 8 | 7 | 5 |
| real-estate | 3 | 7 | 0/3/0 | 8 | 8 | 7 | 6 | 6 | 7 | 7 | 5 |
| title-escrow | 3 | 6 | 0/2/1 | 8 | 7 | 7 | 6 | 8 | 8 | 7 | 5 |
| wealth-advisory | 3 | 7 | 0/3/0 | 8 | 8 | 7 | 6 | 7 | 7 | 7 | 5 |

## accounting-firms

### Seat A: Managing partner of a 55-person accounting firm in NJ (tax, audit, advisory), about $10M in fees, eight weeks from busy season

Overall 6 · book the call: **maybe** · stopped reading at: Leak 4 (I skimmed it after the worked example priced it at $3,510)

> This is the first vendor deck I've read that knows what an 8879, an NJ-630 and a WIP review are, and scope creep costing a point of realization is a number my partners would actually argue about. But it never tells me who you are, which CPA firm you've done this for, or what happens to my data, and it wants partner-by-partner realization before a free call, so eight weeks out from busy season I take the Leak 2 and Leak 3 steps and do them myself.

**Top fixes**

1. *Closing statement (Kenneth Lionel, founder of Auctus Systems & Ops)*: Name one CPA firm you've done this for, with its write-down or realization before and after and a managing partner who will take a call. If you have none yet, say so plainly and offer the first firm something that makes up for the risk. (I find vendors through peers and conferences and shortlist before anyone cold-reaches me. An unknown Hoboken firm with no CPA client gets deleted, no matter how good the deck is.)
2. *Precall line on the closing slide*: Drop partner-by-partner realization. Ask only for firm realization percent, write-down dollars and the count of fixed-fee jobs that ran over the letter, and accept them as three numbers said on the call. (Asking for partner realization before a first call tells me you don't understand partnership politics, and it is the one ask that turns a maybe into a no.)
3. *Before you automate anything*: Add a slide with your own answers: what data you touch, where it is stored, no training on it, your WISP is available on request, the contract terms, and that the work runs inside the CCH Axcess, CS or Karbon system we already pay for. (Data security is my first objection to any AI vendor, and I don't have IT staff to vet you. Answer the question before I have to ask it.)
4. *Invented-example statement slide (the $9 million firm)*: Give each leak's math its own line or slide, and add the cost of one lost client (annual fee x years retained x margin). Leak 1 at $14,175 and Leak 4 at $3,510 shrink the case. (Your thesis is that clients leave over silence, but the numbers only price staff minutes. What gets a partner's attention is the $25k-a-year client who left in May.)
5. *Leak 2 section and its points slide*: Retitle Leak 2 around getting documents from clients and put document chasing first, ahead of the extension and NJ-630 points. (Getting documents from clients is the season's number one problem in every firm I know. Leading with extensions makes it read like you picked the leak that's easiest to explain.)

**Wrong for my industry**

- "Clients rarely leave a CPA firm over the work. They leave over a silence." -> Clients name fees first when they switch. Silence is why a fee increase doesn't stick. The opener overstates it, and every partner in my room will say 'they left over price.'
- "What Karbon, Canopy, TaxDome, Ignition and Anchor do" -> A 55-person tax and audit firm more likely runs CCH Axcess or CS Professional Suite (Practice CS, UltraTax), with CaseWare and Suralink on audit. Canopy and TaxDome read like a 5-person firm's stack.
- "Audit and attest work sits under SQMS No. 1" -> SQMS No. 1 covers the whole A&A practice, including SSARS compilations and preparation engagements, not only audit and attest.
- "On audit, give the client a request list they can see" -> We call it the PBC list, and Suralink or the CaseWare portal already shows it to the client. The problem is the date slipping, not missing technology.
- "a person sends an update every two weeks during fieldwork" -> Fieldwork on a mid-market audit usually runs one to three weeks, and a weekly status call is standard. Every two weeks means one update or none.
- "Leak 4: 270 status contacts, 12 minutes, $65 an hour, $3,510" -> This counts staff time, not the client who walks. It works against your own thesis that clients leave over silence, and it tells me Leak 4 isn't worth my time.
- Precall: "realization by partner letter (A, B, C)" -> In a firm with seven or eight partners, letters don't anonymize anything. Partner realization is the most political number we have, and no managing partner sends it to an outside vendor before a first call.

**Missing**

- Who Auctus is beyond one line: any CPA firm client, any reference, any before-and-after number.
- Your side of the Safeguards Rule: what data you touch, where it is stored, that you don't train on it, your written security policy, and the contract terms. The deck lists my obligations and none of yours.
- Getting documents from clients as its own headline. It is our number one problem every season, and here it hides under an extension framing.
- A cost for a lost client. The deck says clients leave over silence, but none of the worked numbers prices a client who leaves.
- How to communicate this year's fee increase so it sticks. That is where clients actually leave, and it is the conversation every firm is having this fall.
- A clear statement that the work happens inside the CCH, Karbon or practice system I already pay for, with no new platform.
- What happens after the call: rough scope, timing (May to December, not in season) and the hours my people would have to give.

**Keep:** Leak 3: 'A hallway yes never changes the engagement letter,' the 80 percent budget alert, scope approved by email reply before the work, write-downs reason-coded monthly, and the math landing at about one point of realization. That's the slide I'd forward to my COO.
**Cut:** The Rosenberg MAP / AICPA PCPS bullet on the Leak 3 points slide. It's survey trivia that doesn't tell me what to do, and 'your spread between partners tells you more' raises a question the deck never answers.

### Seat B: COO and director of operations at a 55-person NJ CPA firm; I run the client portal, the tax-season workflow and billing, and I am seven weeks from busy season.

Overall 6 · book the call: **maybe** · stopped reading at: finished (skimmed the invented-example statement slide)

> Whoever wrote this knows our world: the 8879 before transmit, the NJ-630 80 percent rule, 7216 and the WISP, and write-downs decided at WIP review are all right, and the Leak 3 steps are what I would do to our realization in January. But nothing here tells me what data Auctus touches or where it lives, whether this is another app on top of the ten we already run, or that one real CPA firm has done it, so I would take this call after a peer vouched for you, not cold in Thanksgiving week while organizers are about to go out.

**Top fixes**

1. *Leak 2 section and steps*: Retitle Leak 2 around getting documents from clients (organizers, K-1s, missing forms) and make the extension-payment note the second point. Add a cost table: documents that arrived late, extensions filed because of them, and review hours pushed into the last two weeks. (That is the problem I fight every February. Leading with it would prove you understand our season, not only our tax code.)
2. *Before you automate anything*: Add your own answers on one slide: what data you touch, where it is stored, no training on it, your security plan and Safeguards contract terms on request, and how 7216 consent is handled. (Data security is my first objection, and I have no one on staff to vet a vendor. Right now the slide hands the homework back to me.)
3. *Closing statement and precall*: Lead the precall with the three firm-level numbers (firm realization percent, fixed-fee jobs over the letter, write-down dollars). Make partner-letter realization optional. (I can bring three firm numbers without asking anyone. Partner-level data needs the managing partner, and that ask by itself stops the booking.)
4. *Your tools can show a stage / closing line 'We build the follow-up and status systems'*: Name CCH Axcess, UltraTax and Lacerte next to Karbon and TaxDome. Say plainly that you build inside the stack and portal we already pay for, with no new app for staff or clients. (We already run around ten apps. If this is an eleventh, it is a no before the call.)
5. *Final statement slide*: Add one real proof point, a CPA firm of 30 to 100 people (named or anonymized) with a before and after on write-downs or unsigned-8879 lag, and offer early-December slots before season. (I pick vendors through peers and conferences. A Hoboken founder with only composites and invented examples does not clear that bar seven weeks before busy season.)

**Wrong for my industry**

- Leak 2, 'The extension is not the leak' -> our number one season problem is getting documents out of clients (organizers, late K-1s, missing 1099s). The deck makes that step 2 of a fix list. The extension-payment point is real, but it is second order.
- Precall, 'last season's realization by partner letter (A, B, C)' -> partner-level realization ties to partner comp. A COO cannot send it to a vendor we have never met without the managing partner signing off. The three-number fallback is the ask I could actually meet, and it is buried at the end.
- 'What Karbon, Canopy, TaxDome, Ignition and Anchor do' / 'Your tools can show a stage' -> no mention of CCH Axcess, UltraTax or Lacerte, where our returns and stages actually live. At 55 people, status often sits in CCH Workstream or Practice CS, not Karbon.
- Invented example, 'Leak 4: 270 status contacts, 12 minutes, $65 an hour, $3,510' -> pricing status calls in staff minutes misses the cost. Those calls interrupt reviewers in March. The cost is review throughput and the client who leaves, and $3,510 makes the leak look not worth fixing.
- Leak order -> Leak 1 comes first, but the deck's own math puts it at $14,175. A firm my size turns away work in season, so the inquiry inbox is not where we bleed.
- 'The Rosenberg MAP survey is annual, the AICPA PCPS one every two years' -> this survey-cadence trivia sits on a slide about hallway scope creep and means nothing to me there.

**Missing**

- Auctus's own security answers: what client data you touch, where it is stored, that you do not train on it, your written security plan on request, Safeguards Rule contract terms and how 7216 consent applies to your side.
- Whether you build inside the CCH, Karbon, TaxDome or SafeSend we already pay for, with no new login for staff or clients.
- Any proof: one real CPA firm, anonymized is fine, or a peer reference I can call.
- The annual fee-increase conversation at engagement-letter time. Fees are why clients leave, and how we talk about a raise decides whether it sticks.
- A cost table for Leak 2: late documents turning into extensions, review hours crushed into April, and overtime.
- What happens after the call: a price range, or the shape of an engagement.
- A timing line that shows you know our calendar, like 'pre-season calls through mid-December, nothing from January to April 15'.

**Keep:** The Leak 3 sequence and its cost table: set the budget the day the letter is signed, alert at 80 percent, approve added scope by email before the work, and code write-downs monthly by reason. That is exactly where our realization leaks, and I could fill in that table from our WIP reports.
**Cut:** The crowded invented-example slide that crams the Leak 1 and Leak 4 math into one paragraph ($14,175 and $3,510 shrink the case), plus the Rosenberg/PCPS survey-cadence bullet.

### Seat C: Senior tax partner at a 40-person CPA firm who hates tech pitches, especially during busy season

Overall 5 · book the call: **no** · stopped reading at: The invented-example statement slide after the Leak 3 cost table. I skimmed Leak 4 and came back for 'Before you automate anything'.

> It knows an 8879 from an extension and it knows Section 7216 exists, which is more than most vendors who email me, so I read further than I expected. But it's a cold deck from an AI shop with no CPA firm I can call, every number and quote in it is labeled invented, it prices my status-call problem at $3,510, and it wants my partners' realization before I've met anyone, the week before year-end planning, so that's a no.

**Top fixes**

1. *Closing statement ("The 20 minutes")*: Add one piece of real CPA-firm proof: a named firm or a reference partner, the system you built on their practice software, and one measured before-and-after (unsigned 8879s on April 10, write-downs coded and recovered, inbound status calls). (Every number in the deck is invented and every quote is a composite. Without a reference you're another vendor, and I don't take vendor calls.)
2. *Frontmatter precall line*: Drop the realization-by-partner-letter ask. Ask for the three firm-level numbers or nothing at all, and offer to work them out on the call. (In a firm with five or six partners, A, B and C aren't anonymous, and partner realization is comp data. I won't send that to a stranger off a cold deck, NDA or not.)
3. *Leak 1 split ("Your system sends the letter") and Leak 4 split*: Name the stacks mid-size firms run (CCH Axcess or ProSystem fx, UltraTax with Practice CS, XCM, Lacerte, SurePrep, NetClient CS or ShareFile) and say plainly that you build on top of what's there, with no migration. (Karbon, Canopy and TaxDome read small-firm. The first thing I need to know is that you won't make us switch systems before season.)
4. *Invented-example statement slide after the Leak 3 cost table*: Split it into one slide per leak. Reprice Leaks 1 and 4 on retention and lifetime value instead of admin minutes and first-year fees, and add a Leak 2 number. (Three examples crammed onto one slide lost me, and $3,510 tells me Leak 4 isn't worth 20 minutes of my time.)
5. *Your first 30 days*: Say when the build happens (off-season), what it costs my people in partner and manager hours during season, and that nothing new goes live between January 15 and April 15. "Tag six months of departures" in December isn't happening. (I hate tech pitches most when they land near busy season. A plan that respects the calendar is the only kind I'd put on mine.)

**Wrong for my industry**

- "What Karbon, Canopy, TaxDome, Ignition and Anchor do" -> that's the small, cloud-first firm stack. A 40-person firm like mine is far more likely on CCH Axcess or ProSystem fx, UltraTax with Practice CS, XCM, or Lacerte, with SurePrep and a NetClient CS or ShareFile portal. Naming only the Karbon crowd says you've read vendor blogs, not sat inside a firm our size.
- "Share that went past the letter with no approved change order" -> change order is construction language. We say out-of-scope work, a scope change, or an engagement letter addendum.
- "SQMS No. 1 for audit and attest, firm policy for tax work" -> SQMS No. 1 covers the whole A&A practice, SSARS reviews and compilations included, not just audit and attest. And tax acceptance isn't only firm policy: Circular 230, the SSTS and our E&O carrier's requirements all sit there.
- "Nobody owns telling a client on extension what they owe by April" / "File every extension with a client note" -> almost every firm I know already sends the extension letter with the 4868 and an estimated payment voucher. The real gap is the client whose estimate was wrong because the K-1s came in August, and the deck doesn't touch that.
- "New Jersey: a payment with an NJ extension goes in on the NJ-630" -> correct, but plenty of tri-state firms have mostly NY clients. There's no IT-370, no NYC, nothing on multistate filers.
- "On audit, give the client a request list they can see" -> that's a PBC list. Any auditor would call it that, and leaving the term out reads like an outsider.
- "Leak 4: 270 status contacts, 12 minutes, $65 an hour, $3,510" -> what it costs when a client has to chase you is attrition, not 54 hours of admin time. Pricing it as phone minutes contradicts your own first slide, that clients leave over a silence.
- Leak 1 math assumes I want more inquiries converted faster. In 2026 most mid-size firms are capacity-constrained and turning work away, so a slow reply to a $9,000 prospect isn't where I bleed.

**Missing**

- Any proof at all: one CPA firm you've done this for, a partner I can call, one before-and-after number. Every quote is a composite and every example is invented.
- Capacity and staffing. My real problem is that I can't hire enough seniors and the client's preparer changes every year. That turnover is a top reason clients leave, and it isn't in here.
- What you would actually build, on which of my systems, how long it takes, and a price range.
- Timing that respects the calendar: when the work happens (May to September), and how many hours it asks of my partners and managers between January 15 and April 15, and again before October 15.
- A cost for Leak 2. It's the leak I'd believe most, and it has no number.
- Lifetime value. A lost CPA client is ten-plus years of fees, not one first-year fee at 35 percent margin.
- Data handling for the pre-call file: where it goes, who sees it, and written confirmation it's deleted.

**Keep:** "Before you automate anything": the WISP under the FTC Safeguards Rule, Section 7216 consent checked against what the tool actually receives, and a person reading anything that interprets a tax result. It's the first AI pitch I've seen that knows 7216 exists. Keep it, and keep the 8879 review rhythm.
**Cut:** The three composite-quote slides. Once they're labeled as invented, a tax partner gets nothing from them. Cut to one or none.


## at-scale

### Seat A: CEO of a 30-location residential HVAC and plumbing platform, ~$120M revenue, PE-backed, NJ/NY/PA, running ServiceTitan with a central contact center and acquired brands still being integrated.

Overall 5 · book the call: **no** · stopped reading at: Leak 2 (Nobody showed up on time): skimmed the quote and steps slides, attention came back at the scorecard and the 40-location example

> The 40-location math in sponsor-multiple terms and 'start with acquired ones' tell me someone understands a rollup, but half the steps are written for clinics and the rest describe things my ServiceTitan instance already does at most of my locations. With no case studies and no home-services reference, I'm not spending 20 minutes of my week on it; at best I forward it to my VP of the contact center and let him decide.

**Top fixes**

1. *Kenneth Lionel runs the call, and will say if you do not need us*: Add one home-services proof point: a named multi-location operator, a pilot result with booking rate against control, or at minimum a reference I can call. If none exists, offer to design the 90-day pilot and its go/no-go number on the call so I leave with something my team can run. (A $120M PE-backed CEO does not take a cold call from a firm that says it has no case studies; honesty earns trust, not a slot on my calendar.)
2. *Fill this in once per location, then add it up*: Split J and M by call type (service, maintenance, replacement/install, plumbing emergency) and compute Leak 1 per type, then sum. (That is how my P&L and my CFO see revenue; one blended $850 ticket makes the whole worksheet look naive.)
3. *Every @steps slide (Leaks 1-4) and the 90-day plan*: Ship a home-services-only edition: cut every clinic line and replace it with an HVAC/plumbing specific (membership renewals, replacement quotes, after-hours plumbing dispatch, heat-wave overflow). (Every clinic reference tells me I'm reading a template, and I stop believing the rest is about me.)
4. *Your tools already do part of this*: Name the exact ServiceTitan features and reports (on-my-way notifications, estimate sign-off, pricebook sync, call booking rate by CSR) and say plainly that the gap is the acquired brands and the inconsistent configuration across locations. (Otherwise my VP of ops reads it and says 'we already have that,' and the deck dies in his inbox.)
5. *The FTC Cooling-Off Rule can apply*: Replace 'many states... check each one' with one line each for NJ, NY and PA on written contracts, change orders and cancellation rights. (You're in Hoboken and I'm in your footprint; local specifics are the cheapest credibility you can buy.)

**Wrong for my industry**

- 'Clinics: referrals received against scheduled', 'In a clinic...', 'Clinics add HIPAA' on nearly every steps slide -> I run HVAC and plumbing; every clinic line tells me this deck was written for someone else.
- 'Your tools already do part of this... Where they stop: the rule is off' -> in a PE-backed ServiceTitan shop, on-my-way texts, estimate sign-off on the tablet and one pricebook are already standard at the core locations; the real gap is the acquired brands not yet migrated, and the deck only says that once in passing.
- 'Average job $850' and 'Leak 1 costs M x C x J' -> a blended ticket hides that a missed replacement lead is worth $10k-$15k and a missed maintenance call is worth $150; the math has to be split by call type or my CFO throws it out.
- 'Quoted $4,200, invoiced $5,800' -> in flat-rate residential HVAC the surprise is usually the in-home upsell or add-ons after a cheap diagnostic, not invoice drift on an approved quote.
- 'Many states also require written change orders, so check each one' -> I operate in exactly three states; tell me NJ, NY and PA (Pennsylvania's home improvement act, New Jersey's home improvement rules, New York's county licensing).
- 'At scale, choose a central contact center, location answering, or overflow' -> at 30 locations that choice was made years ago; the question for me is overflow and peak staffing, not which model.

**Missing**

- Any proof at all: a home-services client, a pilot result, a booking-rate delta. The reviews are composites and the example is invented, so the deck contains zero real data.
- Lead-type weighting: service vs maintenance vs replacement/install, and plumbing emergencies vs scheduled work.
- Seasonality: the first heat wave and the first freeze are when calls get dropped; the deck says 'worst week' but never names the surge.
- The metrics my team already lives on: CSR booking rate, tech close rate, membership conversion, call-tracking source (CallRail/Invoca).
- How the build actually plugs into ServiceTitan at 30 locations: which settings, which reports, who does the work and how big that team is.
- Any sense of scope or cost after the free call, so I know whether this is a $20k project or a $500k program before I hand it to my sponsor.
- An EBITDA-bridge framing my operating partner can drop into the quarterly board deck.

**Keep:** The 40-location worked example that turns the missed-call gap into revenue, then profit at margin, then enterprise value at the sponsor's multiple, with the caveat to apply the multiple only after a pilot proves the lift. That is how my board thinks.
**Cut:** The three composite-review quote slides. They are invented, I know what my reviews say, and they push the worksheet further back; cut to one or replace with a real review-mining stat.

### Seat B: COO of a 14-clinic outpatient physical therapy group, about $60M revenue, who owns the front desks and scheduling.

Overall 5 · book the call: **no** · stopped reading at: Leak 3, The price changed. Once it turned to quotes and change orders, I skimmed ahead to the worksheet.

> The missed-call and scheduling slides land on my front desks, and measuring first, then piloting against control clinics with the go or no-go number set in advance, is how I'd want anyone to run this. But it is a home-services deck with clinic footnotes, no healthcare proof and no BAA, and its worksheet would overstate my no-show cost, so I would not give it 20 minutes this week.

**Top fixes**

1. *Fill this in once per location, then add it up*: For clinics, split J into revenue per visit and revenue per plan of care. Price Leak 2 as appointments x cancel/no-show share x revenue per visit, plus patients who drop off the plan x visits they had left x revenue per visit. (As written, the no-show line multiplies one missed visit by a full plan of care. The first finance person who checks it throws out every number on the page.)
2. *Send a plain summary after every job (Leak 4)*: Replace the memberships and renewals line with a clinic line: track plan-of-care completion and reach patients who miss two visits in a row, or stop booking before discharge, within 48 hours. (Plan-of-care dropout is the leak a PT COO already worries about. Naming it would prove the authors know my business.)
3. *Kenneth Lionel runs the call, and will say if you do not need us*: Say plainly that you sign a BAA before touching any patient-facing system, and that the pre-call data is counts only with no PHI. Change 'NDA if you want one' to 'NDA or BAA'. (Without a BAA, my compliance officer ends this before I do, and 'NDA' tells me you haven't sold into healthcare before.)
4. *Your tools already do part of this*: Name the clinic tools (WebPT, Raintree, Net Health, Prompt, plus the phone or patient-messaging vendor) and say exactly where they stop. Reminders are on, but nobody owns the unscheduled-referral queue or the callback clock. (Naming my stack correctly is the fastest way to earn the call. Naming ServiceTitan tells me I'm a footnote.)
5. *Fix the missed call with a fast text and one named owner (Leak 1)*: For clinics, replace the booking link with a callback-time text and a timed new-patient intake queue: insurance verified, then a first visit offered within a set number of days. Report referrals received against scheduled for each clinic every week. (That's how new patients actually get booked in PT, and referrals that never get scheduled are a number I can pull this week.)

**Wrong for my industry**

- 'Leak 2 is N x S x J' with J defined as revenue 'per new-patient plan of care' -> a no-show or late cancel costs one visit's reimbursement, not a whole plan of care. For a clinic this overstates Leak 2 several times over, and my CFO would throw out the whole worksheet because of it.
- 'For memberships and service plans, this follow-up is where renewals are won' -> PT has no renewals. The follow-up leak in a clinic is patients who drop off the plan of care after visit two or three.
- 'Text the caller automatically, inside a minute, with a booking link' -> a new PT patient usually needs insurance verified, and sometimes a referral or prescription, before the first visit is scheduled. A self-serve link either can't book them or books visits that aren't verified.
- 'NDA if you want one' -> in healthcare the document I need is a BAA. Any system that texts my patients touches PHI.
- 'Tools such as ServiceTitan, RingCentral or Podium' -> none of these is a clinic system. My stack is the EMR and practice-management system (WebPT, Raintree, Net Health, Prompt) plus a patient-messaging or phone vendor.
- 'The FTC Cooling-Off Rule can apply' -> the slide itself says it doesn't cover a clinic visit. That's a whole slide I skip.
- Scorecard questions 'Is every quote approved in writing' and 'invoice beats the approved quote' -> these don't map to a clinic. The clinic version is whether patient responsibility is verified and estimated before visit one, and how many visits get denied for a missing authorization or a visit-limit overrun.
- 'Remind the day before and the morning of' -> correct, but every PT EMR already does this. Reminders aren't where my cancel rate comes from.

**Missing**

- Plan-of-care completion and arrival rate, by clinic and by therapist. This is the biggest revenue leak in outpatient PT, and the deck never names it.
- The referral intake queue: faxed and e-referrals received but never scheduled, days from referral to first visit, and the loop back to the referring physician. It gets one bullet and no fix.
- Authorization and visit-limit tracking, and visits denied or written off because an auth lapsed.
- Front-desk load: calls per front-desk FTE during check-in and check-out peaks, and the real economics of central scheduling against answering at the clinic for a 14-site group.
- A statement on a BAA and on which data stays in the EMR.
- Any proof point in outpatient healthcare, even one pilot or a reference I could call.
- An example sized like my group (14 clinics, priced per visit) instead of 40 locations at $850 a job.
- What working together looks like after the free call: scope, timeline and rough cost range.

**Keep:** The 'Pull these numbers before you fix anything' slide and the 90-day plan: baseline each clinic, pilot at the worst sites against similar sites that wait, and set the go or no-go number before the pilot starts.
**Cut:** The FTC Cooling-Off Rule slide. It says itself that it doesn't apply to a clinic.

### Seat C: Operating partner at a middle-market PE firm, gets three vendor decks a week and reads each one looking for a reason to delete it.

Overall 6 · book the call: **maybe** · stopped reading at: Skimmed from the Leak 2 composite quotes through Leak 4 (the section / quote / steps rhythm repeats); re-engaged at the scorecard and finished.

> This is the rare vendor deck that thinks like an operating partner: per-location baselines, acquired sites first, a control group and a go/no-go number set before the pilot, and it admits the multiple only counts once the lift is proven. But it closes on 'we have no case studies,' and everything the call promises I can get by handing the worksheet to a portco COO, so I would forward it and file it, not book it this week.

**Top fixes**

1. *Kenneth Lionel runs the call, and will say if you do not need us*: Replace 'We have no case studies' with one checkable proof point: a pilot readout (locations, control group, lift, go/no-go result) or a reference I can call. If none exists yet, offer a concrete pre-call deliverable instead: send a raw call-log export and get back a ranked, volume-normalized location list before the call. (No proof is the cleanest reason an operating partner has to delete a cold deck. Honesty about it earns respect but not a calendar slot.)
2. *Opening statement and the invented 40-location example*: Move the dollar example to slide 2 or 3, right after the four leaks, so the money lands before the four leak sections. Lead with revenue and value per location; reviews are the evidence, not the headline. (I decide in the first three slides. The deck opens on reviews and does not show a dollar figure until about slide 19, which is where an operating partner has already moved on.)
3. *Invented example, not a client: the worksheet's letters across 40 locations*: Show inbound volume per location, compute missed-call rate and booked rate, and size the gap as (rate gap x volume x booked rate x J). Add a recovery-rate line so the headline number is a base case, not the upper bound. (Comparing raw missed counts across differently sized locations is the first flaw I would spot, and it makes the $5.7M value line look like a vendor number.)
4. *Fill this in once per location, then add it up*: Add an input row for plans or memberships lost and their value, and use it in the Leak 4 formula. For Leak 2 add a never-rebooked share and use per-visit value for clinics, not plan-of-care value. (A worksheet that cannot be filled in from its own table, or that overstates by design, gets thrown back by the portco CFO and takes the deck's credibility with it.)
5. *The three composite-quote slides and the FTC Cooling-Off note*: Cut all three invented-quote slides and replace them with one: 'Pull your own 1- and 2-star reviews for the last 12 months and tag each by leak.' Fold the Cooling-Off Rule into one line on the Leak 3 steps slide and leave the detail in the playbook. (Invented quotes are filler to me even when labeled, and a compliance footnote slide in a 10-minute deck is padding. Tagging my own reviews turns the hook into a data exercise I can run.)

**Wrong for my industry**

- Invented example: 'Missed leads a month (M) 60 vs 20' -> raw counts across locations of different size. A location with twice the inbound volume misses twice the calls. The first thing I would ask a portco is missed-call rate (missed / inbound) and booked rate, then the gap times volume. As written the $2.04M looks naive to anyone who has run a location comparison.
- Worksheet: 'Leak 2 is N x S x J' with J defined as 'per new-patient plan of care' -> one missed visit is not a lost plan of care, and many no-shows and late cancels rebook. Full J on every no-show overstates the leak; it needs a never-rebooked share and a per-visit value for clinics.
- Worksheet: 'Leak 4 is renewals lost with no follow-up, times J' -> there is no input row for renewals lost, and J is the average job, not membership or plan value. The formula cannot be filled in from the table above it.
- Leak 1 formula M x C x J applies the answered-lead booking rate to missed leads. The deck flags it as an upper bound, which is honest, but the worksheet should carry a recovery rate so the number a portco CEO writes down is not the upper bound by default.

**Missing**

- Any proof: a reference, a pilot readout, a named operator. 'We have no case studies' is honest and it is also the reason I delete vendor decks.
- What happens after the call: engagement shape, timeline across 40 locations, who does the ServiceTitan / RingCentral / EMR configuration, and at least a price range so I know whether the 20 minutes leads somewhere I can fund.
- Which 'three numbers' to bring if I do not send the location list. The fallback is the easy path and it is undefined.
- A normalized metric: missed-call rate and speed-to-lead by location, not counts.
- A portfolio angle: can the scorecard run across several portcos at once, and how does the output plug into a value creation plan or EBITDA bridge.
- Data handling beyond 'NDA if you want one, we delete it': where portco data sits and who sees it.

**Keep:** The 90-day plan: baseline per location starting with acquired ones, four named owners, a pilot at the worst locations against similar ones that wait, and the go/no-go number set before the pilot starts. Keep 'Automation multiplies a process that exists in 40 versions' with it.
**Cut:** The three composite-quote slides.


## construction

### Seat A: Owner of a $60M commercial and residential general contractor in NJ, running Procore for project management and Sage 300 CRE for accounting.

Overall 6 · book the call: **maybe** · stopped reading at: finished; skimmed the Leak 1 steps and the invented-example slide

> Whoever wrote this knows how a GC loses money: change events that never become PCOs, CCDs you have to proceed on, fade and underbilling on the WIP, and the NJ 20-day deemed-approved clock. That's more than most vendors who pitch me. But there's nothing showing they've done this for a contractor, and I can't tell what they would actually plug into my Procore. So I'd hand the three numbers to my controller before I'd give up 20 minutes of my own week.

**Top fixes**

1. *Closing slide (Kenneth Lionel, founder of Auctus)*: Add one contractor proof point with real numbers, anonymized if needed: firm size, stack (Procore plus an ERP), change events aged past 7 days with no PCO, dollars found, dollars billed, weeks taken. Add one line on who here has construction or Procore experience. (Vendors pitch me every week. The citations show they did homework, not that they've ever fixed a GC's CO log. Without proof I delegate this, I don't book it.)
2. *Procore tracks change events. Your WIP shows what it misses.*: Add one slide that shows what they build, e.g. a nightly Procore pull that flags change events with no PCO after 7 days and sub COs with no matching prime CO, texts the PM and copies the controller, and rolls into a weekly aged pending-CO report by job. (Right now I can't tell whether you're selling software, a custom report my Procore admin could build, or a consultant who tells my PMs to fill in forms. Seeing the alert is what makes me picture it on my jobs.)
3. *Invented example, a $70M firm*: Turn the example into a table, one row per leak: inputs, math, result. Show the math for Leak 2's $169,920 and the $67,200 carry. Keep Leak 1 opportunity margin and the cash-tied-up line as separate rows. (Right now it's a wall of numbers on one slide. Two of those numbers have no math behind them, and that's the slide I'd check hardest before showing my CFO.)
4. *Tell the owner the day you know (Leak 2 steps)*: Replace the two-bucket slip coding with owner-caused (time and money), excusable (time only), sub-caused (backcharge) and self-caused. Cut the 'cancellation' line on the previous slide and say what a late start really costs: LDs, extended GCs, acceleration. (Getting delay recovery wrong in front of a GC owner is the fastest way to lose them. My PMs know weather gets time, and that we backcharge subs.)
5. *Leak 4: 20 days / Update weekly and close out on a clock*: Add the NJ Construction Lien Law filing deadlines and the rest of the Prompt Payment Act (payment at 30 days, interest, right to suspend after written notice) as the leverage behind chasing withholding. Fix the residential note so it applies only to home improvement work. (Cash is what I lose sleep over. Day 20 is useful. Knowing what I can do on day 31 and what a missed lien deadline costs would make Leak 4 the slide I forward to my controller.)

**Wrong for my industry**

- Leak 2: 'A late start rarely ends in a cancellation' -> jobs don't get cancelled over a late start. That line reads like it came from an appointment business. On a GC job a late start ends in LDs, extended general conditions and a fight over the schedule.
- Leak 2 step 5: 'Code every slip as owner-caused or your own. Only the first can be recovered' -> that's two buckets when there are four. Owner-caused gets you time and money. Excusable delays like weather and permits get you time only. Sub-caused delays get backcharged to the sub. Only true self-caused delay is a dead loss.
- Leak 1 split: 'Nothing says ... that a trade has no sub quote, unless someone builds that report' -> BuildingConnected and Procore Bid Management already show bidder status and coverage by package. The real gap is owner invitations coming in by email and through portals, not sub coverage.
- CCD note: 'Residential flips it: New Jersey home improvement changes go in writing first' -> the home improvement rules cover consumer work on existing homes. Our residential is new multifamily and custom homes built for developers and owners, and that work doesn't fall under the home improvement regs. The note lumps all residential together.
- Invented example: 'Leak 2 $169,920' and 'plus $67,200 carry saved' -> neither number has any math behind it, while the Leak 4 math right next to them is shown. Unexplained precise figures make me trust the rest less.

**Missing**

- Proof: any contractor client, case result, or anyone on the team who has worked inside a GC or administered Procore.
- What Auctus actually builds and where it touches my stack: Procore API pulls, custom reports, alerts to the PM's phone, a sync to Sage 300 CRE. Also how long it takes and roughly what it costs.
- NJ Construction Lien Law deadlines as a cash leak next to retainage, plus the Prompt Payment Act's leverage beyond day 20: payment due at 30 days, interest, and the right to suspend after notice.
- The sub side of change orders: backcharges, and sub COs billed to me for work nobody authorized.
- Anything specific to the residential half of my business beyond one line on allowances and selections.
- How they handle my data beyond 'NDA if you want one, we delete it', e.g. read-only Procore access versus me exporting files.

**Keep:** Leak 3, kept together: the 'We'll take care of it' scene, the CCD note that refusing directed work can put you in default, and the Procore slide naming change events with no PCO and sub COs with no prime CO as fade and underbilling on the WIP. Asking for just three numbers before the call (pending count, total value, oldest age) is the right ask too. My controller can pull those in five minutes.
**Cut:** Leak 1, from four slides down to one or two. My chief estimator runs bid/no-bid, and for a $60M GC it's the weakest leak. It's also where the tool claim is off.

### Seat B: Director of operations and project executive at a $60M NJ general contractor who runs the PMs, RFIs and change orders.

Overall 7 · book the call: **maybe** · stopped reading at: Invented example slide ($70M firm). I skimmed the 30-day plan and the close.

> This is the first vendor deck that talks about change events with no PCO, sub COs with no matching prime CO and WIP fade like someone has sat in our Monday PM meeting, and I could build that pending-CO aging report myself next week off what it tells me. That is the problem: I can't see what you actually build, which GC you have done it for, or why a Hoboken AI shop beats my Procore admin, so I would forward it to our controller before I booked anything.

**Top fixes**

1. *Closing statement slide (Kenneth Lionel, founder of Auctus Systems & Ops)*: Add one slide showing the deliverable: a sample weekly PM exception report pulled read-only from Procore (change events with no PCO after 7 days, sub COs with no prime CO, RFIs past response time by ball-in-court, pay apps nearing day 20, retainage past its release date). State exactly what access it needs and confirm it adds no new login for supers. (The deck teaches me to run this myself. Unless I can see what you add, the call has no reason to exist.)
2. *Closing statement slide*: Add proof: one GC engagement, even anonymized, with a real before-and-after (pending CO age or dollars billed), or the founder's construction background. If you don't have one yet, say so plainly and make the call a specific free audit of the PCO log. (My owner's first question will be 'who are these guys and have they ever run a job.' Nothing here answers it.)
3. *Tell the owner the day you know (Leak 2 steps)*: Replace 'owner-caused or your own, only the first can be recovered' with buckets: owner-caused (time and money), excusable (time only), sub-caused (backcharge under the subcontract notice clause), self-performed. Add a line on concurrent delay. (Telling an ops director that sub-caused slips can't be recovered loses him in one line, because backcharges are half my job.)
4. *Invented example slide ($70M firm at 10% gross margin)*: Turn it into a four-row table, one row per leak, showing how $169,920 and $67,200 were derived. Keep carry saved (financing) separate from recovered margin. Leak 1 opportunity margin and cash tied up go on their own lines. (A wall of precise, unexplained numbers reads as made up, even with the disclaimer, and it's where I stopped reading closely.)
5. *No work without a signed written directive (Leak 3 steps)*: Retitle to 'Get it in writing the same day' and accept a signed CCD, an owner's-rep-signed daily T&M ticket, or a written confirmation of verbal direction, so it stops contradicting the A201 note on the next slide. Also fix the Leak 4 split: overdue RFIs are mostly the design team's court, so the gap is escalation and delay logging, not PMs ignoring them. (Supers take verbal direction every week. A rule they can't follow in the field gets ignored, and so does the deck.)

**Wrong for my industry**

- Leak 2 steps: 'Code every slip as owner-caused or your own. Only the first can be recovered.' -> Wrong. Sub-caused delay gets backcharged to the sub under the subcontract, and excusable delay (weather, utility, permit) gets you time but not money. You need three or four buckets, not two, and you have to account for concurrent delay.
- Leak 4 split: 'Nothing stops a PM from ignoring an overdue RFI.' -> Most overdue RFIs sit in the architect's or engineer's court, not my PM's. The leak is that nobody escalates past the spec's response time or logs the schedule impact, not that PMs ignore their own RFIs.
- Leak 3: the title 'No work without a signed written directive' followed by the note 'no change order, no changed work is the wrong rule' -> Reads as a contradiction. In the field, supers take verbal direction at OAC meetings and walks every week. The workable rule is written confirmation the same day: a signed CCD, a T&M ticket the owner's rep signs daily, or a confirmation-of-verbal-direction email. Not a stop-work until there's a signature.
- Leak 4 title 'Owners left in the dark' -> It lumps RFIs (design team), punch and retainage (closeout) under owner communication. Retainage release usually waits on closeout documents, the architect's certificate and consent of surety as much as on punch.

**Missing**

- What you actually build and what access it needs (read-only Procore API? Sage 300 CRE? who touches our data?)
- Any proof: a GC client, a before-and-after number, or construction background for the founder
- What happens after the call and a rough price range
- Sub-side change orders: flow-down notice clauses in our subcontracts, backcharges, sub COs that blow past our own notice window
- The other side of the NJ Prompt Payment Act: we owe subs within 10 days of getting paid, so late owner money becomes our problem with the subs
- RFI response times set by contract or spec, and logging delay impact when the design team is late
- CO markup and OH&P fights, and the approval cycle time with the architect, which is where my pending COs actually age

**Keep:** The Leak 3 split: 'Nothing flags a change event with no PCO after seven days, or a sub CO with no matching prime CO. Unpriced work shows up on the WIP as fade and underbilling.' Together with 'ask which RFI answer changed scope and never became a change event,' that's the exact report I'd want on my desk Monday.
**Cut:** Shorten Leak 1 (the bid nobody checked) to one slide. Bid/no-bid against bonding capacity belongs to estimating and the president, not the person running PMs, and it delays the change order material that actually lands.

### Seat C: Controller of a $70M commercial and residential contractor who judges everything by margin and cash.

Overall 7 · book the call: **maybe** · stopped reading at: finished; attention dipped through Leak 1 and on the invented-example math slide

> Leak 3 and Leak 4 are my month-end: unpriced change work turning into fade and underbilling, pay apps sitting past day 20, retainage nobody owns, and you used the right terms and the right systems. But I don't know who you are, I can't trace half the numbers in your example, and nothing shows you have done this for a contractor, so I would run my own pending CO aging before I gave you 20 minutes.

**Top fixes**

1. *Invented example statement slide ($70M firm at 10% GM)*: Turn it into a table with one row per leak: inputs, math, result. Show the slip count times cost per slip behind $169,920, the balance, days and rate behind the $67,200 carry, and the job math behind the $180,000 opportunity. Report margin recovered and cash carry as separate lines, not one 'realized' total. (A controller checks the math before reading the claim. Two numbers I can't trace are enough to make me doubt the other three.)
2. *Closing founder slide (Kenneth Lionel, Auctus Systems & Ops)*: Add one real or anonymized contractor result (pending CO value and age before and after, dollars billed) and one plain line on what you build: it reads from Procore and the accounting system, flags the stuck items, and replaces nothing. (The deck earns my attention, but I won't put a stranger on my calendar without one sign you have done this for a contractor, and without knowing what touches my ERP.)
3. *Procore tracks change events. Your WIP shows what it misses.*: Carry the WIP point one step further. Unpriced change work becomes fade and underbillings, the surety and the bank read the WIP schedule, and that tightens bonding capacity and line covenants. Put one number on it. (That is how a controller and CFO actually feel this leak. It turns a PM discipline problem into a balance-sheet problem.)
4. *Tell the owner the day you know (Leak 2 steps)*: Replace step 5 with four delay codes: owner-caused (time and money), excusable non-compensable (time only), sub-caused (backcharge), and our own. Note concurrent delay. Cut the 'late start rarely ends in a cancellation' line. (Any PM or claims person will catch the binary rule as wrong, and that error costs the deck its credibility on the slides that are right.)
5. *Leak 4: The owner nobody updated*: Rename it to the closeout and retainage leak. List the closeout documents that actually hold up release (as-builts, O&Ms, warranties, final lien waivers, consent of surety). Add the New York prompt payment rule next to New Jersey's. Use 'person accountable' for internal ownership throughout the deck. (Retainage is cash I can count, and naming the real holdup makes the leak obvious. A NJ/NY contractor needs both states, and 'owner' should mean only the client.)

**Wrong for my industry**

- "A late start rarely ends in a cancellation" -> jobs don't cancel over a late start. That's a service-business frame. Our problem is slipping against the baseline and the LD exposure that comes with it.
- "Code every slip as owner-caused or your own. Only the first can be recovered." -> this is too binary. It skips excusable non-compensable delay (weather gets you time but no money), sub-caused delay you backcharge, and concurrent delay. Those are the categories that decide LD exposure.
- "Name one owner per leak" / "Someone owns each one" / "Put an owner and a date on the punch list" -> on a contractor deck, 'owner' means the client. Using the same word for the person accountable inside the company makes the steps ambiguous.
- Leak 4 "The owner nobody updated" -> retainage release mostly waits on closeout documents (as-builts, O&Ms, warranties, final lien waivers, consent of surety) and on punch, not on owner updates. The leak's name doesn't match where the cash is stuck.
- Invented example: "plus $67,200 carry saved" counted inside "Realized ... 8.9% of gross profit" -> carrying cost is financing, not gross margin. Folding it into a GP percentage overstates the margin figure.
- Steps title "No work without a signed written directive" right before the note "'no change order, no changed work' is the wrong rule" -> they reconcile once you separate a directive from a CO, but read fast they look like a contradiction, and emergency work happens before any paper.

**Missing**

- Any proof you have done this for a contractor: one job, one firm, one before-and-after pending CO number.
- What Auctus actually builds, and how it connects to Procore plus Sage 300 CRE, Vista or Foundation. Does it replace anything, and who has access to my data?
- The link a controller feels most: unpriced COs drive underbillings, the surety and the bank read my WIP schedule, and bonding capacity and covenants tighten.
- How $169,920 (Leak 2), $67,200 (carry) and $180,000 (Leak 1) were derived. Only the Leak 3 and Leak 4 math is shown.
- New York prompt payment (GBL 756-a) and public-work rules next to the New Jersey 20-day rule. We work both sides of the river.
- Sub backcharges, and closeout documents as the real hold on retainage.
- The residential side beyond one line: allowance and selection overruns, and how to get those billed.

**Keep:** The Leak 3 Procore split: a change event with no PCO after seven days, and a sub CO with no matching prime CO, both showing up on the WIP as fade and underbilling. That is exactly the exception report I don't have.
**Cut:** Leak 1 (bid coverage) is estimating's problem and opportunity margin, not realized margin or cash. Shrink it to one slide.


## distribution

### Seat A: Owner and GM of a $35M industrial supply distributor in NJ, running Epicor.

Overall 7 · book the call: **maybe** · stopped reading at: Finished, but skimmed from 'Two rules to check with counsel' through 'Four things that have to be true before you automate'

> Whoever wrote this has been inside a distributor. Override reports, contracts that ended but never got loaded, open POs with no acknowledgment, unfiled rebate claims: those are my problems, and my ops manager can run the price checklist Monday without calling anybody. But they want my quote history and my price overrides before I've spoken to them, and I don't know who they are or which distributor they've done this for, so I'm not booking this week.

**Top fixes**

1. *The free 20-minute call, what you get*: Give me three ways to share the data. Walk through the reports live on screen, send them under a mutual NDA, or send them with customer names replaced by account IDs. Say plainly that you never write to my ERP. (Pricing and the customer list are the crown jewels of a distributor. Asking for them by email before a first conversation is the main reason I won't book.)
2. *The ERP keeps the quote / What your system does slides*: Name Epicor P21 and Eclipse, plus the other common distribution ERPs. Point to where each data point lives: the lost-sale reason, the price source on the order line, the quote expiration date. ('Your ERP' reads like a template. One correct screen name proves you've worked in my system, and that does more than any claim.)
3. *New slide before 'Your first 30 days'*: Add one slide on who you are and one real distribution result: what the leak was, the dollars, how long it took. Keep it anonymized if you have to. (The content is credible. The messenger is unknown. Right now I'd hand this to my ops manager and never call.)
4. *Invented example statements (price and quote)*: Show the leak as a percent of gross margin and give a range for a $20-50M house. A shop my size runs hundreds of overrides a month, not 95. ($63k a year on a $35M business is under 1% of gross margin. It reads as a rounding error, not a reason to bring in outsiders.)
5. *Fix the quote leak in this order*: Split the response-time promise. Stock items get a same-day price. Special orders get a named time once the manufacturer has quoted. Use line-down language for industrial accounts. (Next-day 3 p.m. for a stock item tells me the writer knows wholesale in general but not MRO, where speed is the whole game.)

**Wrong for my industry**

- "Dana will send your price by 3 p.m. tomorrow" -> For stock MRO items, next-day afternoon is already a lost quote. Same-day is the norm for stock. Next-day or longer only fits special-order lines that need manufacturer pricing, and the deck doesn't split the two.
- "The crew stood around Thursday" -> That's an electrical or plumbing contractor talking. My customers are plants, and the call I dread is a line down or a shutdown waiting on a bearing or a seal.
- "your price-override report" (precall ask) -> On my Epicor setup that isn't necessarily a report I can click and run. My admin may have to build it from the price-source and override fields on the order lines. The ask assumes it exists.
- "Texting customers from an automated system... [47 U.S.C. 227(b)]" -> My order and backorder notices go by email and EDI to purchasing departments. A TCPA texting warning reads like it was written for a consumer business.
- "ship-and-debit claims" -> That's an electrical and electronics term. In industrial supply, the money I leave on the table is in SPA cost-down claims and vendor growth-rebate tiers. Close, but not my words.

**Missing**

- Any mention of Epicor (P21, Eclipse) by name, or the actual reports and screens where lost-sale reasons and order-line price source live
- Who Auctus is, and one real distributor result, even an anonymized one
- How my data is handled: NDA, redaction, where it's stored, whether it goes into an AI tool
- Inventory: dead and slow stock, min/max and replenishment settings nobody has touched, branch transfers. For an owner my size that's the biggest cash leak, and it isn't here
- Freight: unbilled freight, free-freight thresholds, small-order minimums
- A cost for the date and visibility leaks. Only the quote and price leaks get a calculator
- What 'with help' actually looks like (scope, how long, who touches my ERP) and a rough fee range

**Keep:** The price leak section. A weekly override and below-floor report with a named reader, contracts ending in 60 days, open quotes priced under a new vendor cost, and rebate claims checked against qualifying sales. That's a checklist I can hand off Monday.
**Cut:** The 'Two rules to check with counsel' slide. Drop the TCPA texting line, and move UCC 2-205 into the price leak as one line about firm quotes that are still open when a vendor raises cost. Also cut the duplicate call slide, since the closing slide repeats it.

### Seat B: VP of operations and inside sales manager at a $35M NJ industrial distributor; owns quotes, order status and backorders.

Overall 7 · book the call: **maybe** · stopped reading at: Dipped at 'Two rules to check with counsel before you change anything', picked back up at the scorecard, finished.

> This is the first AI pitch I've seen that talks about open quotes, vendor acks, ship-to contract links and ship-and-debit like someone who has sat in inside sales, and I could hand the scorecard to my team Monday. But I'm not emailing my price-override report, which is my customers' net pricing, to a firm that doesn't say who it is or offer an NDA, and the backorder and order-status leaks I own get a checklist, not a number.

**Top fixes**

1. *The free 20-minute call, what you get (and the precall line)*: Offer an NDA up front, accept a masked export (customer names and SKUs removed), say who reads the files and where they sit, and let me book the call first and send the override report after. (The override report is my customers' net pricing. Pulling it takes the owner's sign-off and my ERP admin's time, and I won't send it cold to an unnamed firm.)
2. *Leak 2 / Leak 4*: Add a cost slide for dates and status: expedited freight per month, lines cancelled after a missed date times margin, status calls per day times minutes times loaded inside-rep cost. (Backorders and order status are the two leaks I own. Pricing only the quote and price leaks makes the deck read as written for the sales side, not ops.)
3. *Software reads the acknowledgments. A person decides what to do.*: Name the ERPs you work in and say exactly how acks arrive and get read (vendor emails, PDFs, EDI 855), and whether anything writes back into the PO line or just flags it. (The pile of vendor acks in a buyer's inbox is the real pain. One slide that proves you know how acks actually arrive would earn the call more than any statistic.)
4. *What the quote leak costs you, in gross margin dollars*: Add the never-chased leg: open quotes past their second-touch day with no follow-up, times the hit rate on chased quotes, times margin per order. Use the follow-up date you already ask for. (The section says never-chased is the bigger leak, then prices only late quotes. I noticed, and it makes me trust the rest of the math less.)
5. *What the price leak costs you, in gross margin dollars*: Split overrides into approved-with-reason and no-reason or below-floor, and count only the second as leak. Add a row for unbilled freight. (Counting deliberate overrides inflates the number, and the first person who sees it in my building will argue it down.)

**Wrong for my industry**

- 'Override and below-floor lines per month' / 'Average margin dollars given up per line' -> counts every override as a leak. A lot of my overrides are approved, deliberate pricing to hold an account. Only no-reason or unapproved below-floor lines are leak; count them all and my sales manager throws the number out.
- 'It records each quote with a date entered, a sent date and a status' and the precall ask for 'sent date, follow-up date' -> plenty of distributor ERPs stamp an entered date but no sent date, and follow-up only exists if reps log a CRM task. The export you ask for may not exist in the form you describe.
- Leak 1 says 'answered and never chased is quieter and usually bigger', then 'What the quote leak costs you' only prices quotes sent a day late -> the calculator measures the smaller leak and ignores the follow-up date you asked me to send.
- 'pay 20 percent commission on margin and 5 percent for freight and handling' -> commission on GP is right, but freight and handling run per shipment or as a percent of sales, not a percent of margin. On thin-margin lines 5 percent of margin understates it.
- 'Send order confirmation, shipping notice with tracking and delivery notice automatically' -> a big share of our deliveries go out on our own trucks or will-call, not parcel. There is no tracking number, and a delivery notice needs proof of delivery from the driver.

**Missing**

- A cost table for the date leak and the visibility leak: expedited freight, lines cancelled after a missed date, status calls per day times minutes times loaded rep cost. Those are the two I own.
- Which ERPs you actually know (P21, Eclipse, SX.e/CSD, Acumatica, NetSuite) and what the software reads: vendor ack emails and PDFs, EDI 855.
- Who you are and one distributor you have done this for, even unnamed with a range.
- How my files are handled: NDA, read-only, masking customer names and SKUs, where they are stored, whether a model vendor sees my pricing.
- Unbilled freight and small-order charges, the margin leak I'd have expected in the price section.
- Counter and will-call, where a lot of our 'where is my order' calls actually come from.

**Keep:** The quote and date fix steps: 'Dana will send your price by 3 p.m. tomorrow', a 'waiting on manufacturer' status, and no firm date on a special-order line until the vendor acknowledges it. Plus the 8-question scorecard. I would use those this week without you.
**Cut:** The 'Two rules to check with counsel' slide. UCC firm offers and TCPA belong in the playbook, not a 10-minute ops deck; it is the one slide where I stopped thinking about my floor.

### Seat C: CFO and controller of a $50M wholesale distributor who judges everything by gross margin dollars and cash

Overall 7 · book the call: **maybe** · stopped reading at: finished, but I skimmed Leak 4 (order visibility), which is customer service, not my P&L

> This is the first AI-ops pitch I have read that knows ship-and-debit, cost-plus contracts billing off a stale cost and the override report, and the monthly rebate-claim reconciliation alone is worth a Monday morning. But it wants my customer-level margin report before I know who you are or how you handle it, both examples are invented and sized for a $10M house, and there is not one word on cash: short pays, deductions, credit memos.

**Top fixes**

1. *The free 20-minute call, what you get (and the precall line)*: Put an NDA up front and accept a redacted export: customer names and SKUs stripped, margin dollars and dates kept. Or give me a template to run in my ERP so I send you only the totals. (The price-override report is customer-level margin, the most sensitive report I own. No CFO sends it to an unknown firm before the first call, so as written the call ask is a deal-breaker.)
2. *What the price leak costs you, in gross margin dollars*: Split overrides into approved and unapproved. Add a cash line: credit memos and rebills caused by pricing errors, plus short-pay deductions, per month. (I judge on GM dollars and cash, and the cash half is missing. An override count with no split is the first number my sales VP will throw out.)
3. *The two 'Invented example' statement slides*: Scale both examples to a stated revenue size (for example $50M at 22% gross margin) and show the result as a percent of gross margin. Add one sourced benchmark or one anonymized real result. ($63,000 on an invented business of unknown size proves nothing. I need to see whether the prize justifies pulling my buyers and inside sales off their week.)
4. *What the quote leak costs you, in gross margin dollars*: Say how to get the real request time: sample the RFQ inbox timestamps for two weeks, or start logging the arrival hour. Restate freight and handling as a percent of sales converted to margin, not a flat 5% of margin. (As written, the lateness input can't be computed from ERP data, and the freight assumption overstates the $42,000. A controller checks those two things first.)
5. *Leak 3, Four places the price slips*: Add freight and fees as a fifth slip, with a fix step: a monthly report of orders where freight was not billed or minimum-order fees were waived, read by a named person. (Freight recovery is one of the largest gross margin leaks a distributor has. Leaving it out makes me wonder what else the four-leak frame misses.)

**Wrong for my industry**

- 'Share sent more than one business day after the request | Entered and sent dates' -> your own split slide says the RFQ arrival time sits in an inbox, not the ERP. Entered date is when the rep keys the quote, often the same day it goes out, so the ERP hides the lateness and this input undercounts it.
- Precall line asks for a 'follow-up date' in the quote export -> in a lot of distribution ERPs that field is either not standard or empty. Follow-up lives in a CRM or nowhere, so many of us cannot send what you ask for.
- 'Override and below-floor lines per month x average margin dollars given up per line' -> this counts every override as a leak. Many overrides are approved competitive concessions. Without splitting approved from unapproved, my sales VP throws the number out in the first meeting.
- 'pay 20 percent commission on margin and 5 percent for freight and handling' -> freight runs as a share of sales, not margin. At 22-25% gross margin, 3% of sales in freight is 12-14% of margin dollars, so 5% understates it and the $42,000 is high. Whether freight already sits in COGS changes the math again.
- Invented example of '95 override lines at $30' -> at $50M we ship tens of thousands of lines a month and overrides run into the thousands. The example is not wrong, but it is unscaled, and the prize looks too small to bother with.

**Missing**

- The cash side of the price leak: invoices that don't match the quote turn into short pays, deductions, credit memos and rebills, and that stretches DSO. Credit memo volume is the easiest signal of this leak and it is not on the scorecard.
- Freight and fee leakage: outbound freight not billed, small-order and minimum-order fees waived. On most distributor P&Ls this leaks as much as overrides.
- One real number: a sourced benchmark for price leakage as a percent of sales, or one anonymized result from a distributor of comparable size.
- How you handle my data: an NDA, a redacted-export option, who sees it, and how long you keep it.
- The examples restated as a percent of gross margin on a stated revenue size, so I can tell whether this is worth my team's week.
- Who you are: no firm name, no people, no clients, no track record anywhere in the deck.
- Any range for the fee. 'Set by size' is fine, but I want to know whether this is $10k or $150k before I spend 20 minutes.

**Keep:** 'Each month, compare rebate and special-pricing claims filed with the sales that qualify.' Unfiled rebate and ship-and-debit claims are cash I already earned. It is the one line I would hand my AP lead on Monday.
**Cut:** The 'Two rules to check with counsel' slide. UCC 2-205 and TCPA don't move my decision; make them a footnote on the relevant fix slides.


## home-services

### Seat A: Owner of a $45M residential HVAC, plumbing and electrical company with 4 branches in NJ, on ServiceTitan.

Overall 6 · book the call: **maybe** · stopped reading at: The $21,600 invented-number slide; skimmed the 30-day plan and the last slide.

> Whoever wrote this knows what a comfort advisor, a bookable call and a flue liner are, and the cooling-off slide is the one thing in here my coaching group never flagged across four branches. But it never says ServiceTitan, shows zero real results, and the call promises a number I can already pull from my own dashboards, so I'd forward the scorecard to my call center manager and ops director before I gave it 20 minutes myself.

**Top fixes**

1. *Before you automate anything / closing*: Add one real multi-branch result (booking rate or estimate close rate, before and after, with a reference) or say plainly that you have none yet and what the call costs me besides 20 minutes. (I get AI-CSR and follow-up vendors in my inbox every week. Invented numbers plus no track record means this goes to my ops director, not my calendar.)
2. *Your platform sends the text. Someone has to own the slip. (and the Leak 1 and Leak 4 steps)*: Name ServiceTitan and its reports and settings: call booking and call reason tagging, Unsold Estimates, Memberships, technician-on-the-way notifications, follow-up campaigns. Say what to switch on and what ServiceTitan doesn't do. ('Your platform' reads generic. If you name my system and its gaps correctly, I believe the rest.)
3. *Any replacement or membership sold in the home has a three-day cancel right*: Turn the note into a field procedure: what a valid emergency waiver looks like, who writes it, when a next-day install is legitimately allowed, and whether NJ's home improvement rules and their 3-day notice apply to licensed HVACR, plumbing and electrical work. (This is the one slide that told me something new, and it's real exposure across four branches. Right now it's a warning I can't act on without paying my lawyer first.)
4. *Leak 1 / What the leaks cost, on your own numbers*: Cut the call leak by CSR, call type and hour (after-hours, overflow) inside a centralized call center, and keep branch for dispatch, installs and memberships. (My CSRs don't belong to a branch. Asking me to rank them by branch tells me the deck wasn't built for a shop my size.)
5. *The leak is on installs, not service calls*: Rewrite it so the first bullet doesn't argue with the title: either the leak is on installs or it's on any job that changes scope. Then add the cross-trade case (an HVAC call that finds a panel or water heater issue). (I reread this slide twice. It's the margin leak I care most about and it's the least clear slide in the deck.)

**Wrong for my industry**

- Leak 1 and the cost slides ('Booking rate... by CSR and branch', '800 bookable calls a month per branch') -> at 4 branches and $45M my calls land in one centralized call center. Booking rate is cut by CSR and call type, not by branch, so the branch framing reads like it was written for a 1-shop operator who grew.
- 'Your platform sends the text. Someone has to own the slip.' and 'Classify every unbooked and abandoned call, every week' -> my platform is ServiceTitan, and it already tags call reasons and unbooked calls and has an Unsold Estimates report and follow-up campaigns. The deck treats classification and the estimate list as manual chores and never says which ServiceTitan report or setting to check, so it sounds like the author hasn't sat in one.
- 'New Jersey requires contracts above $500, and changes to them, in writing. Ask an attorney. [N.J.A.C. 13:45A-16.2]' -> it doesn't say whether my licensed HVACR, plumbing and electrical work falls under NJ's home improvement rules and their own 3-day cancel notice, or how. That's the first question my counsel would ask, and the deck leaves it open.
- Audience line includes roofing -> roofing runs on storm and insurance-claim work, a different leak set. Plumbing and electrical get one line each (water heater, panel). This is an HVAC deck with the other trades named on the cover.

**Missing**

- Any proof: one client, one before and after, one reference. Every number in the deck is labeled invented.
- What Auctus actually builds, roughly what it costs, and whether it plugs into ServiceTitan or adds another tool my CSRs have to learn.
- What good looks like: a target booking rate, replacement close rate and membership renewal rate, so I can tell whether my gap is 3 points or 15.
- Callbacks and recalls, the return trip on a job that didn't get fixed the first time. In a multi-trade shop that's a margin leak as big as the unsigned add-on.
- Plumbing and electrical leaks of their own: sewer and drain replacement estimates, panel upgrades and generator quotes that sit unsold.
- Cross-trade lead handoff: my HVAC tech sees a bad panel or an old water heater, and the lead never reaches the electrical or plumbing side. It gets one bullet.
- The field workflow for a genuine next-day no-heat changeout: the waiver, who writes it, and when it doesn't hold.

**Keep:** The cooling-off note: a three-day cancel right on replacements and memberships sold in the home, the handwritten emergency waiver, and 'do not install inside the cancel window'. That's a real compliance hole across four branches doing next-day changeouts, and nobody else has put it in front of me.
**Cut:** Merge the two back-to-back invented-number slides ($36,000 and $21,600) into one, or replace them with published benchmark ranges. Two made-up figures in a row is where I started skimming.

### Seat B: GM over the call center, dispatch board and install schedule at a 4-branch NJ HVAC/plumbing/electrical company, reading this in the middle of heating season

Overall 7 · book the call: **maybe** · stopped reading at: finished

> This is my week. Bookable-call booking rate by CSR, the Saturday-night after-hours test, the flue liner nobody signed for, the Monday unsold-estimates list, and the cooling-off note my comfort advisors half-know. I'd hand the scorecard to my call center lead tomorrow. But the deck already gives me the 30-day plan, and the only thing I know about the people selling it is a name and a town. Nothing says they've ever sat behind a dispatch board, so I'd do the work myself before I sent them a single number.

**Top fixes**

1. *Before you automate anything (Who we are)*: Replace the one-line bio with one real before/after from a multi-branch trade shop, a sentence on what you build, and which platforms you work in, including the access you need. (I get pitched weekly by answering services, AI CSR vendors and ST consultants. Without proof you've done this for someone like me, I don't share numbers, even stripped ones.)
2. *Leak 1 / What the leaks cost, on your own numbers*: Name the platforms and the actual reports: the ServiceTitan calls and booking-rate views, the unsold estimates report, and the Housecall Pro and FieldEdge equivalents. (Naming the screen tells me you've seen it. 'Call report' tells me you haven't.)
3. *Opening statement and 'The call leaks four ways'*: Make 'no truck available' its own fifth way the call leaks, up front, with a one-line rule for counting it apart from CSR misses. Soften 'trucks are not the problem.' (In peak season my booking rate drops because the board is full. If you don't separate capacity from CSR performance up front, you'll rank my CSRs on something they don't control.)
4. *Tell the customer the hour dispatch knows*: Move step 3 (install dates, permit, inspection, cancel window) to Leak 3 or the cooling-off note. Replace it with a service-side rule, such as what triggers a window update (job running 30+ minutes long, tech still on a prior call). (One idea per slide. Arrival windows belong to dispatch and install dates belong to the install coordinator. I run both and still had to reread it.)
5. *The proposal sits and the member lapses*: Add failed-autopay and expired-card lapses, and the CSR membership offer on every booked call, as named leaks with a step each. (Most of my lapsed members never said no. Their card died. That's the cheapest renewal I'll ever win back, and the deck skips it.)

**Wrong for my industry**

- Opening slide, 'Most days your trucks are not the problem' -> In a January cold snap or a July heat wave in NJ the board is full and capacity IS the problem. A lot of 'didn't book' is no truck, not a CSR miss. The deck does say to count no-capacity calls separately, but that's buried in step 4 of Leak 1 while the opener waves capacity away. Anyone who runs dispatch will read the opener as naive.
- Leak 2 steps, step 3 (install dates, permit, inspection, cancel window) -> That isn't the arrival-window leak. Service windows are dispatch's board, and install dates are the install coordinator's schedule plus the cooling-off rule. Mixing them on one slide muddles who owns what.
- Frontmatter audience includes roofing -> Nothing in the deck is about roofing, and plumbing and electrical only get a passing mention (water heater, panel). It's an HVAC deck with other trades in the label.
- Cooling-off note -> The federal rule is stated correctly. But there's nothing on whether the NJ home improvement rules (N.J.A.C. 13:45A-16, the Contractors' Registration Act 3-day notice) apply to licensed HVACR, master plumber and electrical contractors. That's the first question my owner will ask, and 'ask an attorney' leaves it to me.

**Missing**

- Platform names and report names (ServiceTitan, Housecall Pro, FieldEdge, Successware). 'Your platform' and 'call report' make me wonder if they know where the number actually lives.
- Any real result from a home-services client, even anonymized. Both dollar slides are labeled invented.
- What Auctus actually builds, on what system, and what access it needs to our FSM and phone system.
- Membership lapse from failed autopay or expired cards, plus CSRs offering the membership on every call. That's where my renewal rate actually leaks.
- Answer rate and speed to answer by branch as their own KPI, separate from booking rate.
- Trade-specific install leaks beyond HVAC: generator installs and utility coordination with PSE&G/JCP&L, sewer line excavation change orders.
- How to separate a CSR miss from a no-capacity call on the dispatch board in peak season.

**Keep:** Leak 3 plus the cooling-off note: photo to the office, approval link, signature before the crew starts, a standard photo in the price book, and the reminder that an add-on sold on a repair call isn't excluded. My install leads get exactly this wrong.
**Cut:** Merge the two invented dollar slides ($36,000 and $21,600) into one slide with both lines. Two full-slide numbers stamped 'invented' weaken the deck instead of selling it.

### Seat C: PE operating partner who has rolled up six residential HVAC and plumbing shops and has heard every software pitch

Overall 6 · book the call: **no** · stopped reading at: finished, but skimmed from the $36,000 invented-example slide on

> Whoever wrote this knows what a bookable call, a comfort advisor and an unsold-estimates list are, and labeling the dollar figures as invented beats most of what lands in my inbox. But this is operator 101 that my GMs already run off a weekly KPI pack, there is no sign Auctus has done it for anyone, and I won't send a 90-day export or spend 20 minutes on a vendor whose whole bio is one bullet on the last slide.

**Top fixes**

1. *Before you automate anything (the 'Who we are' bullet)*: Replace the buried one-line bio with its own proof slide before the close. Show one referenceable multi-branch result (branches, metric, before/after, timeframe), plus what you build and how long it takes. (I've heard every pitch. Without one result I can check, the free call costs me time and offers nothing.)
2. *$36,000 and $21,600 number slides*: Merge them into one slide and add a formula row to the 'What the leaks cost' table (calls x gap x ticket) so I compute my own gap, or replace them with one anonymized real client. (Two 'invented, not a client' slides back to back tell me there is no client. A formula I can run on my own numbers is worth more than a made-up number.)
3. *Opening @statement / new slide after Leak 4*: Deliver on 'nobody sees all of them at once'. Show a one-page cross-branch leak sheet with one definition each for bookable call, open estimate and active member, pulled from shops on different platforms. (Normalizing acquired branches is the roll-up problem I'd actually pay to solve. The per-branch tips my GMs already have.)
4. *Leak 1 'The call leaks four ways' and Leak 4 'The proposal sits and the member lapses'*: Name the platforms and reports (ServiceTitan call booking report, unsold estimates, Successware/FieldEdge equivalents), add membership attach rate on service calls, and drop roofing from the audience line. (Naming the actual report shows you've been inside one. 'Your platform' and a roofing audience tell me it was written from the outside.)
5. *@note 'Any replacement or membership sold in the home...' and Leak 2 step 3*: Retitle the note to 'Sales of $25 or more made at the home carry a three-day cancel right'. Move the cancel-window install rule from Leak 2 into Leak 3 and frame it as a per-state legal call. Fix the Leak 3 title that contradicts its first bullet. (Compliance precision is where I check whether a vendor knows the trade. One overstated title undermines the whole slide.)

**Wrong for my industry**

- audience: '...electrical and roofing companies' -> nothing here fits roofing: no memberships, no no-heat calls, and an insurance- and storm-driven sales cycle. Drop roofing or give it its own deck.
- 'Any replacement or membership sold in the home has a three-day cancel right' -> the title overstates it. The rule covers sales of $25 or more made at the home. A membership sold by phone or auto-renewed, or a replacement closed at the showroom, is not covered, and some states set longer windows. Say what the body says.
- Leak 3: 'The leak is on installs, not service calls' -> the first bullet then says service calls leak the same way. The title contradicts its own slide.
- Leak 2 step 3: 'Do not install inside the cancel window unless the customer signed the emergency waiver' -> it sits in the arrival-window leak but belongs in Leak 3. As a blanket rule it costs every branch three business days of install capacity in peak season. Present it as a per-state legal call, not a dispatch rule.
- '$36,000 ... 800 bookable calls, a 10-point gap, a $450 ticket' -> in a cold snap the gap is usually capacity, not CSR skill, and a booked call you can't run is not worth $450. Leak 1 says to count no-capacity calls separately, but the math slide ignores that.

**Missing**

- Any real result, client or reference. Two invented examples in a row read like there is no real one.
- What Auctus actually builds, how long it takes and roughly what it costs. 'We build the follow-up and status systems in this deck' is not an answer.
- Cross-branch normalization. The opening hook is 'nobody sees all of them at once', but nothing shows how you get one view across acquired shops running different platforms with different definitions of a bookable call, an open estimate or a member.
- Platform names (ServiceTitan, Successware, FieldEdge, Housecall Pro) and the reports by name. 'Your platform' reads generic.
- Membership attach rate on service calls, the core membership metric.
- Recall/callback rate and tech utilization as leaks.
- Centralized vs branch call center, the first call-center question in any roll-up.
- A key for the scorecard: what a 6 vs a 14 means and what to do about it.
- Where AI fits. For an AI firm, the deck never says what the call or the build does that my own field-service reports don't.

**Keep:** Leak 4 'Give every open estimate one owner': thank-you same day, call day 2, financing check day 5, close-out day 14, and a Monday list of estimates over 7 days by advisor. I'd forward that to my weakest branch GM tomorrow.
**Cut:** The second invented-number slide ($21,600). Fold it into one cost slide with a formula.


## law-firms

### Seat A: Managing partner of a 60-lawyer New Jersey firm, still carrying a book, with a firm administrator, a part-time GC role and a malpractice renewal every year.

Overall 6 · book the call: **maybe** · stopped reading at: the two invented-example statement slides (finished, but skimmed from there)

> Whoever wrote this knows where a firm leaks: a partner sitting on a conflicts hit for four days, the docket entry nobody acknowledged, the guideline that lives in a PDF. But the call offers to name my slowest stage from the four dates I'd already have pulled, from a shop that says it has never built this for a law firm, so this goes to my firm administrator and not onto my calendar.

**Top fixes**

1. *Closing statement (Kenneth Lionel / the 20 minutes)*: Promise a deliverable I cannot produce from my own four dates. For example: conflicts-hit aging by reviewing partner, plus the pre-open write-off dollars from our own transfer report, handed back on the call. Then say in one line what you would build afterward and roughly what that costs. ("Name your slowest stage" is arithmetic my firm administrator can do on the export you ask us to pull, so the call adds nothing I can see.)
2. *Before you automate anything; A holding message can imply you took the matter; Updates before the client asks*: Lead with the NJ authorities: the NJ Supreme Court 2024 Preliminary Guidelines on AI, RPC 1.18 and RPC 1.4. Keep the NY cites alongside them for firms that practice in both states. (An NJ managing partner who sees NYC Bar opinions and no NJ guidance concludes the deck was written for someone else.)
3. *Closing statement ("We have not built this for a law firm yet")*: Keep the admission, but put one concrete proof next to it: a reference I can call, or one result at an adjacent professional-services or title firm, with the number. (Honesty earns the read, but without any track record my firm is your test case, and I don't volunteer for that.)
4. *Leak 3 (Where a bill goes wrong / Catching the bill before it goes out)*: Add the billing partner's write-down at pre-bill and AR aging as steps, and add a realization line to the cost table. Frame e-billing rejections as the insurance-defense and panel-client version of the same leak. (That is the number I watch every month, and right now the billing leak is written for a firm whose clients all e-bill.)
5. *The two invented-example statement slides*: Merge them into one table that keeps the A-E letters from the cost slide (the new M, N, L and J letters are random). Drop "Leak 3 is usually bigger" or source it. (Two dense paragraphs of made-up numbers is where my attention drops, and an unsourced "usually" undercuts the care the rest of the deck took.)

**Wrong for my industry**

- "NYC Bar 2024-5 is the closer New York guidance" -> I'm in New Jersey. The closer guidance for me is the NJ Supreme Court's 2024 Preliminary Guidelines on lawyers' use of AI, and the deck never mentions it.
- "[NY Rule 1.18]" and "New York Rule 1.4 requires you to keep clients informed" -> NJ has its own RPC 1.18 and RPC 1.4. For an NJ firm the deck reads New York first, and NJ only shows up in the RPC 1.5(b) cite.
- "Intapp, Elite, Aderant and the conflicts module in your practice system" -> Intapp and Elite 3E are AmLaw-scale. A 60-lawyer NJ firm is more often on ProLaw, Aderant, PCLaw, Clio, Tabs3/PracticeMaster or Juris. "Practice system" only half covers it.
- "Block the intake form until adverse parties and related entities are named" -> estate, corporate formation and many real estate matters have no adverse party at intake. Require an explicit "none identified", or the form blocks forever and people work around it.
- "Leak 3 is usually bigger" -> this is unsourced. E-billing rejections are concentrated in insurance-defense and institutional panel work. For a general NJ mid-size firm the bigger billing leak is the billing partner's write-down at pre-bill, and that isn't in the deck.

**Missing**

- NJ-specific written fee rules beyond RPC 1.5(b): the R. 1:21-7 contingent fee agreement and the R. 5:3-5 family-part retainer agreement. A firm my size likely runs both practices.
- Pre-bill write-downs by the billing partner, realization and AR over 90 days. That is where a mid-size firm actually loses money between the time entry and the cash.
- What Auctus would actually build after the call, and a rough scope or price range. "We build the follow-up and status systems" doesn't tell me what lands in my office.
- Any proof point next to "we have not built this for a law firm yet": a reference or one adjacent professional-services result.
- A Leak 4 "where your system stops" slide. Leak 4 is the only leak without one, and client portals or matter-status features in the practice system are the obvious question.

**Keep:** "A partner sits on a hit for four days. Audit who acts on each alert. Do not buy a new alert." It's true, I've seen it in my own firm, and it's the opposite of a vendor pitch. The "route a missed date to your general counsel and carrier first" note is a close second.
**Cut:** Collapse the two invented-example slides into one. Split step 4 of "Speeding up the intake chain": it packs the no-work rule, letter drafting and two state citations into one bullet.

### Seat B: COO of a 110-lawyer NYC firm who doubts any consultant understands law-firm intake and conflicts

Overall 6 · book the call: **no** · stopped reading at: finished (attention dipped at the two invented-example cost slides)

> This is more literate than most vendor decks I get. It gets waivers and screens, Rule 1.18, 22 NYCRR 1215 and the carrier-first rule on a missed date right, and the docket acknowledgment exception list is going to my docketing manager. But the last slide says you have never built this for a law firm, and the call offers to name my slowest stage, which I already know from Intapp: it is partners sitting on hits. So twenty minutes buys me nothing I can't pull myself, from a vendor my GC would have to clear.

**Top fixes**

1. *Closing slide (Kenneth Lionel, founder...)*: Keep 'we have not built this for a law firm yet', but pair it with a named adviser who has run intake or conflicts at a firm and will be on the call, plus one line on what you build on top of Intapp/3E and where client data goes. (My doubt is whether you understand intake. Your honesty confirms the doubt unless someone on your side has done the job.)
2. *What time worked before a matter opens costs you / invented example slides*: Lead with the cost of matters lost or delayed while conflicts sit: requests withdrawn or declined in 90 days x average first-year fees, plus days-to-clear by partner. Demote the pre-open write-off to a footnote. ($64,800 a year doesn't register at a firm with nine-figure revenue. A lost matter does, and so does a partner who sat on a hit for a week.)
3. *Leak 3 is usually bigger (statement slide)*: Put M, N, L and J in a small input table like the Leak 1 one, or drop the letters and write the sentence in plain words. (L and J show up with no definition. A COO reading on a phone between meetings stops there.)
4. *Leak 1: The chain from request to matter number / Speeding up the intake chain*: Add lateral conflicts, new matters for existing clients and mid-matter new parties. Replace the hard block on adverse parties with a 'none known, attested by the partner' option and an automatic re-search when parties are added. Move step 6 into a note. (That is how intake actually works at a 100-plus lawyer firm, and it's the test of whether you understand conflicts or only read about them.)
5. *Leak 2: Closing the date gaps*: Change step 4 to 'the responsible attorney decides and logs client notice for court-ordered or client-affecting date changes within one business day', and say computed reminder dates don't go to the client. (A blanket same-day client email fails our litigation partners' first read and makes the rest of the leak look naive.)

**Wrong for my industry**

- Leak 1 cost table and the $64,800 example -> pre-open time written off at transfer is a rounding error at a firm our size. The real cost of slow clearance is the matter that goes to the firm that cleared conflicts in a day, and the deck never models it.
- 'Block the intake form until adverse parties and related entities are named' -> a hard block breaks on pre-suit, transactional, bankruptcy and many-creditor matters where adverse parties are legitimately unknown or 'none'. You need a 'none known, attested by the partner' path plus a re-run when parties are added, not a block.
- 'Email the client the same day with the new date and the reason' -> most docket changes are computed internal reminder dates the client never needs to see, and whether and how to tell the client about an adjournment is the responsible attorney's call. A blanket same-day email would get vetoed by our litigation partners.
- 'The chain from request to matter number', step 6 -> that is a warning, not a step. Calling it step 6 tells me the author is listing, not mapping a process.
- 'Route every court notice... to docketing, with a second check' -> at 110 lawyers, NYSCEF and ECF notices already go to a central docketing mailbox with dual entry. The real gap is the attorney acknowledgment, which you have as the next step. Don't sell me the part I already run.

**Missing**

- Lateral-hire conflicts, which are a big share of the conflicts team's load at our size
- New matters for existing clients (the majority of our intake) vs. new-client acceptance, and conflicts that appear mid-matter when new parties join
- Client acceptance beyond conflicts: credit checks, KYC/AML, sanctions screening, business conflicts the partners object to
- What you would actually build, and how it connects to Intapp Intake/Conflicts and Elite 3E without a new system of record
- Data handling: where our intake data would sit, security posture, and who at your shop touches it
- Any law-firm proof at all: a reference, a former practitioner, or even one real intake cycle-time range instead of only invented examples
- Which Intapp or 3E report produces the four precall timestamps, so my intake manager can pull them in fifteen minutes

**Keep:** 'Where your system stops': a partner sits on a hit for four days, so audit who acts on each alert and don't buy a new alert. That and the Rule 1.18 holding-message note are the two slides that made me think the author had talked to someone who runs intake.
**Cut:** Merge the two invented-example statement slides into one table (or drop the $64,800 one) and take step 6 out of the intake chain.

### Seat C: General counsel and risk-management partner at a 75-lawyer NJ/NY firm who reads anything touching client confidentiality, engagement letters and AI use for ethics problems.

Overall 6 · book the call: **maybe** · stopped reading at: finished (skimmed the two invented-example cost slides)

> This is the first vendor deck I've read that gets the engagement-letter rules, the Rule 1.18 holding-message trap and ABA 512 right, and it labels its own examples as invented, so it passes my ethics screen. But it tells me to supervise outside vendors and never says what Auctus itself would see, where client data would go, or why I should trust a shop that has not built this for a law firm, so I'd clear our COO to take the call with median times only rather than book it myself.

**Top fixes**

1. *Before you automate anything / closing statement*: Add one slide on what Auctus touches: the systems, the data fields, the AI vendor, no training on firm or client data, retention and deletion terms, and that you'll sign the firm's vendor confidentiality terms and work under our supervision. (The deck tells the GC to supervise any outside vendor and then gives me nothing to supervise Auctus with. That's the first thing I'd ask before letting anyone take the call.)
2. *Before you automate anything*: Cite the NJ Supreme Court's 2024 Preliminary Guidelines on AI use by NJ lawyers next to ABA 512 and NYC Bar 2024-5. (The deck is written for NJ/NY firms, and leaving out NJ guidance makes the ethics slide look half-checked to the person whose job is to check it.)
3. *Speeding up the intake chain*: Add the declined path: when a search can't clear or the firm passes, a non-engagement letter goes out the same day, owned by one person. Also change 'Five things' to match the steps. (Declined and stalled prospects are where the Rule 1.18 exposure actually lands, and carriers ask about non-engagement letters.)
4. *The chain from request to matter number, step 4*: Qualify the screen: in New York a screen rarely cures a lateral conflict, while NJ RPC 1.10(c) allows one in narrow cases. Conflicts counsel decides which cure applies. (An intake team that reads 'ethical screen' as a standard fix in NY ends up in a disqualification motion.)
5. *A missed date is a malpractice exposure*: After 'general counsel and carrier first', add that the client is then told about the material error under Rule 1.4 and ABA Formal Op. 481, and that the GC drafts that message, not a template. (As written, a risk reader can see it as advice to delay disclosure, which undercuts the most careful slide in the deck.)

**Wrong for my industry**

- The chain from request to matter number, step 4: 'A hit may need a waiver, consent or ethical screen' -> in New York a screen generally does not cure a lateral's imputed conflict (NY Rule 1.10 has no lateral-screening cure; NJ RPC 1.10(c) allows one in limited cases). Listing the screen as a generic fix will mislead a NY intake team.
- Before you automate anything: cites ABA 512 and NYC Bar 2024-5 but no New Jersey guidance -> an NJ/NY firm needs the NJ Supreme Court's 2024 Preliminary Guidelines on lawyers' use of AI cited alongside them.
- A missed date is a malpractice exposure: 'Route a missed date to your general counsel and carrier first' -> right as a first step, but the slide never says the client then has to be told about a material error (ABA Formal Op. 481, Rule 1.4). 'First' can be read as 'instead'.
- Leak 1 section: 'Five things happen in order' -> the next slide lists six, and the sixth is a warning, not a step.
- Invented Leak 3 example: 'Leak 3 is usually bigger' -> an unsourced claim right after a slide that is careful about sourcing, and the letters L and J are never defined.

**Missing**

- How Auctus handles our data: which systems it would access, which AI models or vendors, whether anything trains on our data, retention, subprocessors, security posture, and whether it would sign our vendor confidentiality agreement. That is the Rule 1.6(c) and 5.3 diligence the deck itself tells me to do.
- The declined-matter path: a non-engagement letter when a conflict can't be cleared or we pass on a matter. Our carrier asks about this, and it is the other half of the intake chain.
- New Jersey cites next to the New York ones on AI, Rule 1.4 and Rule 1.18.
- What 'automate' means concretely: which leak gets an AI or workflow tool, what data it reads, and where a lawyer signs off.
- Any reference or comparable regulated professional-services work to offset 'We have not built this for a law firm yet.'
- Lateral-hire conflicts as a source of intake delay.

**Keep:** The holding-message note: telling the prospect you don't represent them yet and asking them not to send confidential documents, presented honestly as practice advice drawn from Rule 1.18 and not the rule's text. It shows the author knows where speed creates ethics exposure.
**Cut:** Fold the two invented-example cost slides into one, drop the undefined letters (M, N, L, J), and remove 'Leak 3 is usually bigger' unless it can be sourced.


## property-management

### Seat A: Owner of a NJ property management firm running 2,400 residential doors plus 30 HOAs on AppFolio

Overall 6 · book the call: **maybe** · stopped reading at: What the leaks cost, and whose money it is

> This is written by someone who has seen a work-order queue: the after-hours 'water stain' logged routine, the no-access visit closed as done, the $400 estimate that became $900 on a phone yes, and it is honest about what AppFolio already does. But the cost slide is in a code I can't read, the example math is off, and nothing tells me what you build on top of AppFolio that my AppFolio rep and Property Meld don't already sell me, so I'd probably sit on it rather than book this week.

**Top fixes**

1. *What the leaks cost, and whose money it is*: Replace the worksheet letters with plain words on the slide, e.g. 'doors lost to service x monthly fee per door x 12' and 'wasted trips a month x cost per trip'. Or add a one-line legend under the table. ('E x L x P / 30' means nothing without the worksheet. This is the slide that is supposed to make me pull my numbers, and it reads like code.)
2. *Invented example, 2,400 doors*: Drop the 35% margin step: absorbed overages and wasted trips are already profit dollars. Put every line in annual dollars and show one total at the bottom. (I think in margin every day and caught this in five seconds. Once the example math is wrong, I stop trusting the formulas behind it.)
3. *The free 20-minute call*: Name what you build on top of AppFolio in one line per leak (the 9 a.m. re-read queue for after-hours 'routine', the invoice-over-estimate flag, the close-out note the coordinator checks) and add one proof point. Merge this slide with the rendered closing slide so the call isn't pitched twice. (Your own table says AppFolio covers part of every leak and the rest is 'a person'. If the answer is still my coordinators, I need to know what I'm paying you for.)
4. *A board needs the four leaks handled its own way*: Turn this into an association slide with its own leaks: unanswered board email, open violations and ARC requests, delinquency follow-up, and the variance note before the meeting, each with a fix. (30 HOAs bring a third of my complaints and all of my contract-renewal risk. Two sentences in a split box don't speak to that side of my business.)
5. *Frontmatter precall line*: Say exactly which AppFolio work-order report to run and which columns to keep (created, scheduled, completed, category, assigned PM, vendor vs in-house). Strip only resident names and unit numbers. (Otherwise my ops lead sends dates only, you can't cut it by PM or leak, and the 20 minutes is spent on what the data can't show.)

**Wrong for my industry**

- Invented example: 'At a 35% margin, leaks 2 and 3 leave about $15,750 a year' -> wasted truck rolls and overages I absorb are direct cost and come straight off profit. Multiplying them by margin understates them. On your own numbers that is about $45,000 a year, not $15,750.
- Precall line 'Strip the names and unit numbers first, we only need the dates' vs call slide 'We read what you send... by portfolio manager and by leak' -> you can't split by PM or leak from dates alone. The AppFolio work-order export has to keep the assigned PM, category and vendor or in-house columns.
- Leak 2: 'Outside vendors never open your portal' -> overstated. Plenty of my vendors do use AppFolio's vendor portal. The problem is the ones who don't, and 'never' makes me doubt the rest.
- Leak 3 has no diagnosis slide (Leaks 1, 2 and 4 each get one), so it jumps straight to fixes. Small, but it reads less like my operation than the others.

**Missing**

- HOA leaks that are not rental leaks: board emails nobody answered, violation and ARC requests sitting open, assessment delinquencies, budget variance. With 30 associations, one split slide reads like boards were an afterthought.
- NJ lead-safe certification at tenant turnover for pre-1978 units, which is a real cause of late turns and vacancy days in Leak 2.
- Any data on why owners leave a management firm. Both stats are about renters, but owner churn (Leak 4) is the money that is mine.
- A legend for the worksheet letters (E, L, P, G, W, X, N, T, V, D, O, F) on the cost slide.
- One real before-and-after from a firm on AppFolio, even anonymized, with door count.
- A plain sentence on what Auctus actually builds, and a price range or at least the shape of the fee.

**Keep:** The table 'Your system covers part of each leak. Ask your rep what is switched on.' It names AppFolio and Property Meld, admits what they already do, and points to the gap a person still owns. It is the first vendor slide I've seen that doesn't pretend my software does nothing.
**Cut:** The deck's own 'The free 20-minute call' slide, which repeats the rendered closing slide. Fold the founder line and the 'software drafts, a person sends' line into that one slide.

### Seat B: VP of Operations at a 2,400-door NJ property management firm (rentals plus some associations); owns maintenance dispatch, the vendor bench and the after-hours answering service.

Overall 6 · book the call: **maybe** · stopped reading at: What the leaks cost, and whose money it is

> This is the first vendor deck I've seen that knows my answering service logs a Saturday-night water stain as routine, and it admits AppFolio and Meld already cover half of each leak. I'll steal the 9 a.m. re-read and the never-close-a-no-access rule this week. But the money slide is a row of letters I can't decode, the margin math doesn't hold up, nothing shows you've done this for a firm like mine, and 'fee quoted on the call' tells me it's a sales call. So I'd maybe send three numbers, not my export.

**Top fixes**

1. *What the leaks cost, and whose money it is / Invented example, 2,400 doors*: Replace the letters with words in the table, or define each one on the slide, e.g. 'W = wasted trips a month, X = cost per trip'. Then fix the example: count absorbed overages and paid wasted trips at full dollars, apply margin only to lost billable revenue, and end with one total a year. (This is the slide I'd forward to my CEO. Right now I can't fill it in, and the math makes me doubt how you'd read my numbers on the call.)
2. *The free 20-minute call*: Add one real, anonymized readout from a work-order export, with the five or six numbers found and the dollar figure, so I can see exactly what I walk away with. ('Your biggest leak on your numbers' is a promise. A sample readout is proof, and it's the only thing that gets my export out the door.)
3. *The free 20-minute call*: Say in one line what you build and on what: 'a follow-up and status layer on top of AppFolio or Meld; we don't replace your PMS'. Add who maintains it and a starting fee or range. (I get pitched every week by people who want to replace my software. If the price only comes out on the call, I treat it as a sales call and send it to my calendar's 'later'.)
4. *Leak 2 / Leak 3*: Add a vendor slide covering job acceptance within X hours, an arrival window and an 'on my way' text from vendors who won't use the portal, a scorecard by recall and over-estimate rate, and a COI check before dispatch. (Most of my missed windows and changed bills come from outside vendors, not my techs. A deck that skips the vendor bench misses where I bleed.)
5. *Visits fail in four places before the tech arrives*: Name the NJ turnover gates in the make-ready bullet: lead-safe certification on pre-1978 units and the town's re-occupancy or CO inspection, booked late, as the vacancy-day driver. (Getting that one NJ detail right would tell me you've actually sat with a NJ ops team. It also makes the vacancy math believable.)

**Wrong for my industry**

- "At a 35% margin, leaks 2 and 3 leave about $15,750 a year" -> An overage I absorbed or a wasted trip I paid for comes straight off profit, dollar for dollar. Taking 35% of $45,000 of absorbed cost understates it, or the slide means something it doesn't say. Either way my CFO would stop reading here.
- "E x L x P / 30 ... W x X ... N x (T + vacancy days x P / 30) ... O x F x 12" -> These are worksheet letters, and the worksheet isn't in the deck. Nobody on my team could fill in 'Your number' from this slide.
- "When a work order closes ... The owner or board gets who, what it cost and why" -> At 2,400 doors, a note to the owner on every closed ticket is noise, and an association board definitely doesn't want one per work order. Owners want anything over their limit right away and the rest rolled up on the statement.
- "O x F x 12, doors lost to service, not sales" -> 'Sales' is ambiguous. It could mean an owner selling the property or a leasing/sales loss. Say 'not property sales.'

**Missing**

- Vendor management, which is half my day: vendors who decline or sit on a job, acceptance and arrival SLAs, a vendor scorecard by recall rate, COI and insurance compliance, finding an emergency vendor at 2 a.m.
- NJ turnover drivers behind the vacancy days: lead-safe certification on pre-1978 units at tenant turnover, and municipal re-occupancy or rental CO inspections. Leaving these out makes the 'make-ready booked late' bullet read generic.
- After-hours line economics: answering-service cost per call, misroute rate, and on-call rotation load and burnout.
- Any real result from any property management firm. The only example is invented.
- What Auctus actually builds and where it sits, whether that's a layer on AppFolio, Yardi, Buildium or Property Meld, or something else; who maintains it; and a fee range or starting price.
- The operating metrics I'd actually track: work-order aging by priority, first-time fix rate, recall rate, created-to-scheduled time.

**Keep:** The after-hours run. The Saturday 9:40 p.m. 'water stain' logged as routine, the triage questions for the service (is water dripping now, is the ceiling soft), gas sent to the utility or 911 first, and someone re-reading every overnight 'routine' by 9 a.m. That's my weekend problem, and I can put it in the answering-service script Monday.
**Cut:** The in-deck 'free 20-minute call' steps slide repeats the closing slide the renderer adds, so the deck asks for the call twice in a row. Fold the useful lines (Hoboken, 'software drafts, a person sends') into one closing slide.

### Seat C: Seasoned regional property manager, several thousand doors across rentals and associations, who thinks most 'AI for property management' is a chatbot that annoys residents.

Overall 6 · book the call: **maybe** · stopped reading at: What the leaks cost, and whose money it is (skimmed the example, picked back up at 'Before you automate anything')

> This reads like someone who has sat on an after-hours callback list: the 'water stain' logged as routine, the not-to-exceed at dispatch and the board variance note are my actual week, and 'no bot talks to your residents on its own' is the first AI-vendor line I've believed. But nothing shows me what you build that my AppFolio or Yardi rep can't switch on for free, the example math doesn't hold up, and there's no firm like mine behind it, so I'd run the scorecard myself before I'd hand a stranger a work-order export.

**Top fixes**

1. *New slide before 'The free 20-minute call'*: Show a sample of the post-call readout from an anonymized work-order export: aging by tier, no-access closes, recalls, invoices over estimate, each with a dollar figure on the example numbers. (That's the only thing that tells me the call gives me something my software rep won't, and it proves you can actually read my data.)
2. *What the leaks cost, and whose money it is*: Replace the letters with plain words inline (for example 'doors lost to service x monthly fee per door x 12'), or define every letter on the slide. (As written, I can't fill in 'Your number' from the deck, so the slide that should hook me is the one I skip.)
3. *Invented example, 2,400 doors*: Count absorbed trip and overage costs dollar for dollar instead of applying a margin to them, give one annual total that matches the table's Total row, and use a blended per-door fee that fits a mixed rental and association book. (A PM who reads P&Ls will catch the margin logic in seconds and discount everything else you say.)
4. *Your system covers part of each leak. Ask your rep what is switched on.*: Add a column or a line for Yardi, RealPage/Entrata, Rent Manager and the association platforms, or state plainly that you work off any standard work-order export. (Half the firms my size aren't on AppFolio and will assume this isn't for them.)
5. *The free 20-minute call*: Name the two or three things you build that aren't a setting in my software (the not-to-exceed check at dispatch, the invoice-over-estimate flag, the after-hours re-read queue), and give a price range or engagement length. (Right now the deck sends me to my rep instead of to you, and 'fee quoted on the call' reads like a sales trap.)

**Wrong for my industry**

- Invented example: 'At a 35% margin, leaks 2 and 3 leave about $15,750 a year' -> trip costs and overages I absorb come straight off my bottom line dollar for dollar ($45,000 a year in your own numbers). Running absorbed costs through a margin understates them, and anyone who reads a P&L will stop trusting the rest of the math.
- Invented example: 'F $160' per door a month -> plausible for a rental at 8 to 10 percent of rent, but the deck puts association boards in scope, and association doors bill a fraction of that. A blended 2,400-door book doesn't average $160.
- 'Your system covers part of each leak' table names only AppFolio and Property Meld -> at several hundred to several thousand doors, a lot of us run Yardi, RealPage, Entrata or Rent Manager, and associations run on Vantaca or CINC. Not wrong, but it reads like it was written for one platform.
- 'New Jersey deposit rules apply at move-out' -> correct for NJ, but a regional book usually crosses into NY, where the itemized statement is due in 14 days, not 30. Put only the NJ rule on the slide and someone on my team applies 30 days across the river.

**Missing**

- What Auctus actually builds. The fixes are mostly process plus settings in software I already pay for. I never see the thing you'd install.
- Any proof: one property management firm, before-and-after numbers, or a reference I could call. The honest 'invented example' label is good, but it leaves zero evidence.
- Definitions for the worksheet letters (E, L, P, G, W, X, N, T, V, D, O, F) on the cost slide. Without the playbook I can't compute my own number.
- A total in the invented example, even though the cost table has a Total row.
- Coordinator and tech labor as a cost. Rescheduling, callbacks and chasing approvals eat payroll hours, and labor is my biggest line.
- Any price range or engagement shape. 'The fee is quoted on the call' makes me assume it's expensive.

**Keep:** The Saturday 9:40 p.m. 'water stain' logged routine by the answering service, with the fix of re-reading every after-hours routine by 9 a.m. That one line tells me the author knows how ceilings actually come down.
**Cut:** The invented-example slide as written. Either fix the math and give one total, or cut it. It's the weakest slide and it sits right where I'm deciding whether to call.


## real-estate

### Seat A: Owner and broker of record of a 160-agent, 5-office residential brokerage in North Jersey

Overall 7 · book the call: **maybe** · stopped reading at: Fill in your numbers. Leak 1 is M x (C minus Cl) x J. I skimmed the example tables and came back at the $98,000 statement.

> This is the first vendor deck I've seen that knows the mansion fee moved to the seller, that attorney review is the first real milestone, and that the CIS has to come before a bot asks about pre-approval. It reads like someone who has sat in a North Jersey closing. But nothing in it shows they have done this for any brokerage, the example lands at $39,000 to profit, and the pre-call homework asks for a close-rate split I don't have, so I'd forward it to my COO to vet before I give it 20 minutes myself.

**Top fixes**

1. *Who is behind this, and what the 20 minutes are*: Add one real result: a brokerage, or one office, where you ran the Leak 1 fix, with median first response and recovered company dollar before and after, plus a reference broker. If you have none yet, say so plainly, and promise a written one-page leak report I keep after the call. (I won't send even a masked lead export to a firm I can't verify, and I see a different 'speed to lead' pitch every week.)
2. *Closing call ask / pre-call line*: Make the no-export option need no prep from me. Name the exact CRM report for first-contact time, or offer to read it off a screen-share during the 20 minutes. Drop 'close rate prompt against late' from what I have to bring, because that's the number I'd want you to work out. (As written, the cheap option still asks for a number most brokers have never calculated, so the call keeps sliding to next week.)
3. *Fill in your numbers. Leak 1 is M x (C minus Cl) x J*: Put a plain-English title on it ('What a late lead costs you') and move the formula into the table. Rewrite the garbled threshold line '5 minutes in hours, next morning after' as two clear thresholds. Give each input the real report or field where it lives. (This is where my attention dropped. A formula in a title and a sentence I had to read three times make the math feel like a trick.)
4. *The invented example / Leaks 2 to 4*: Merge the two example tables into one clean table, one row per leak. Fix the title that says 'Leaks 2 to 4' but includes the Lead row. Use company-dollar and volume inputs that look like a real 160-agent North Jersey firm, and show the total as a share of company dollar. (The columns don't line up with the rows and the inputs look low. A broker sizes this against company dollar, not as a raw $98,000.)
5. *Leak 2, steps*: Add the policy lever for agents who are independent contractors: company leads and brokerage-generated listings go only to agents whose client messages are visible in the CRM or transaction portal. Personal-cell agents keep their own sphere. ('Personal-cell texts are invisible' is true, but without a lever I can actually pull, the step dies at the first office meeting.)

**Wrong for my industry**

- Invented example, 'Company dollar ... $2,800' on own-site leads -> on a company-generated lead in North Jersey at our average prices, company dollar after a company-lead split runs well above that. The example understates the leak, and a broker spots the low number right away and discounts the whole table.
- 'X = 1 a month' listings that left with no seller update -> none of my systems records why a listing left. Expireds and withdrawns in the MLS don't carry a 'no updates' reason, so I can't fill in X. And one a month across 160 agents looks low.
- 'Portal leads carry the portal's own response rules' -> too thin. Zillow Flex and Premier Agent leads come with their own routing and referral-fee terms, and I can't freely reassign them under a claim-window rule without checking that contract.
- Leak 1 note on texting consent -> not wrong, but the risk my agents actually run is texting numbers on the federal and New Jersey no-call lists. The slide covers consent and says nothing about scrubbing against those lists.
- 'Week 2: ... Leave two similar offices alone' -> a broker of record won't knowingly leave offices without a fix for a month just to have a control group. Call it a staggered rollout and I'd accept it.

**Missing**

- Any proof: one real brokerage, office or pilot, with before-and-after response times and dollars, or a broker I can call.
- A ballpark of what the build costs. 'Quoted on the call' with no range makes me think it's expensive.
- How to get 160 independent-contractor agents off personal-cell texting when I can't mandate it, for example by tying company-lead eligibility to logging in the CRM.
- Which exact Follow Up Boss or BoldTrail report gives first-contact time, so my COO can pull the pre-call numbers in 10 minutes.
- The link to agent retention and recruiting, which is the other thing a broker of record loses sleep over.

**Keep:** Leak 3 and Leak 4 are written for North Jersey. Each net-sheet line gets a date: the seller-paid 1% to 3.5% fee over $1M since July 10, 2025, the realty transfer fee, the resale certificate, and the smoke, CO and extinguisher inspection. And getting out of attorney review is the first milestone the client hears about. Keep all of it.
**Cut:** The composite-quotes slide. Fake reviews labeled as fake don't move me, and my own Zillow and Google reviews would make the point better.

### Seat B: Director of operations at a 160-agent, 5-office NJ brokerage; runs the CRM, lead routing and the transaction coordinators.

Overall 7 · book the call: **maybe** · stopped reading at: Fill in your numbers. Leak 1 is M x (C minus Cl) x J. Attention dropped through the three math tables and came back at the $98,000 statement and the 30-day plan.

> This is the first vendor deck I've seen that knows attorney review, the CIS, the RTF and CO inspections, and claim timers in Follow Up Boss and BoldTrail. It's also honest that the $98k brokerage is invented, even though it's my exact size. I'd bring the three numbers, not a lead export, and I'm only a maybe because nothing shows you've done this for a brokerage before or what I'd walk away holding.

**Top fixes**

1. *Who is behind this, and what the 20 minutes are*: Add one real proof point: a brokerage where you ran this, even unnamed, with the before and after median first response. If there isn't one yet, say so plainly and make that the reason the call is free. (Credibility is the only thing between me and the booking link. Every proptech vendor tells me they 'build follow-up systems'.)
2. *Closing slide / precall*: Show one slide with a sample of the readout from a masked export: median first response by office and source, untouched leads by office, and the dollar line. (It proves the 20 minutes produce something I can't already pull from FUB's speed-to-lead report myself.)
3. *Precall line*: Name the exact report that gives first-contact time in FUB, BoldTrail and Lofty, or say you'll take the speed-to-lead report as it comes out. (First-contact time per lead isn't a column in a standard export, and I won't build an API pull for a free call.)
4. *Leaks 2 to 4, same invented brokerage*: Replace X and F with things I can count: expired or withdrawn listings that relisted with another brokerage within 90 days (MLS), and cancelled files by stage. Or label them as the soft lines. ($53,000 of the $98,000 rests on a cause nobody records, and my CEO will poke there first.)
5. *Fill in your numbers / The invented example*: Write the title in words, not 'M x (C minus Cl) x J'. Fix the 'counts x J' versus Q x D mismatch, rewrite 'my threshold: 5 minutes in hours, next morning after', and merge the three money tables into two. (This is where I stopped reading. Three formula tables in a row read like homework.)

**Wrong for my industry**

- 'Fill in your numbers... the others are counts x J' -> the Numbers leak is Q x D, not x J. The title contradicts its own table.
- Precall line and worksheet: 'first-contact time' -> a standard FUB, BoldTrail or Lofty people export doesn't carry a first-contact timestamp per lead. It comes from the speed-to-lead report or the API, so the ask is heavier than it reads.
- 'Listings a month that left with no seller update (X) | CRM, listing log' -> no system records why a listing expired or walked. That cause is a guess, and it's the biggest line in the example ($42,000 of $98,000).
- 'Files a year lost where the complaint was no updates (F) | Transaction system' -> SkySlope and dotloop don't log a cancellation reason as a complaint. That lives in the coordinator's head or the manager's notes.
- 'Over $1M, the seller pays a 1% to 3.5% fee on contracts since July 10, 2025' -> the graduated fee is keyed to transfers on or after that date, with a carve-out for contracts signed earlier. Calling it 'contracts since' is loose, though in practice it's moot now.
- 'Ask your attorneys which lines they see change most' -> fine for North Jersey. My South Jersey office closes through title with no seller attorney, so that step has no owner there.

**Missing**

- Any proof this has been done at a brokerage: one before and after, an unnamed client or a reference.
- A sample of the readout I'd get from the masked export.
- A price range or the shape of the engagement. 'Quoted on the call' means I can't pre-clear it with my CEO.
- What actually gets built and how it connects: does it sit on top of FUB or BoldTrail through the API, does it replace anything, and who maintains it.
- Team-level routing: big teams inside the brokerage run their own CRM accounts, and their late leads never show up in the brokerage view.
- Agent adoption with independent contractors: how to roll out the weekly per-agent line without team leaders pushing back.
- Coordinator capacity: files per coordinator, and in-house versus outsourced coordinators.

**Keep:** The 30-day plan: measure in week 1 and change nothing, fix the worst two or three offices, and leave two similar offices alone as a control. Add the seven-day no-message dashboards and 're-route company leads only, in your agent policy'. That's how I'd actually run it.
**Cut:** The composite quotes slide. Invented reviews labeled as invented add nothing and spend credibility the regulatory citations earned.

### Seat C: Managing broker of a 40-agent office who has seen every proptech pitch since 2015 and trusts none of them.

Overall 6 · book the call: **maybe** · stopped reading at: The invented example, one line per source (I skimmed the math to the $98,000 statement)

> First proptech deck in years that admits my CRM already alerts and doesn't try to sell me a texting bot, and the Jersey details are right: attorney review, the CIS, the seller-side fee over $1M, the smoke/CO cert. But every number is invented, nobody who has hired them is on the page, the example works out to maybe $25k a year at my size, and it wants homework from me before a free call where the fee is 'quoted on the call'.

**Top fixes**

1. *Who is behind this, and what the 20 minutes are*: Add one real result or one broker I can call. If you have none yet, say so plainly, and say what you'll do for free to earn the first one. (Every proptech vendor since 2015 had a logo slide. You have none, plus an invented example, so I assume nobody has hired you. The admission has to come with something I can check.)
2. *Fill in your numbers / the precall ask*: Drop the homework. Say you'll work out prompt versus late close rates from the masked export yourselves. Make the no-export path three numbers I actually know: company leads a month, company dollar per deal, listings cancelled or expired last year. (I don't have close rate split by response time. If a free call needs me to build a spreadsheet first, I won't book it.)
3. *Leaks 2 to 4, same invented brokerage*: Show the attribution on the $42,000 seller leak: what share of cancelled listings cite communication, and what share would have closed. Or price it off cancellation reasons and not 'listings that left'. (The largest line is the least defensible. Once I don't buy it, I discount the whole $98,000.)
4. *The invented example, one line per source + Leaks 2 to 4*: Collapse the three math slides into one table with one J definition. Drop '$1,771.50'. Rewrite 'my threshold: 5 minutes in hours, next morning after' into a plain sentence. Add a line showing the same math at 40 agents. (J changes from $2,800 to $1,900 to $3,500 across slides and I lost the thread. I'm also 40 agents, not 160, and I want to see my size.)
5. *Audit the rule first / Your first 30 days*: Add one slide on rolling this out to independent contractors: teams that own their leads, agents who text from personal cells, the 100% split agent. Say what you tell them and what you don't mandate. (My real risk isn't the leak, it's a top producer leaving because the brokerage started watching her. A deck that ignores that hasn't sat in a sales meeting.)

**Wrong for my industry**

- Leaks 2 to 4: 'Seller, X = 1 a month x J of $3,500 = $42,000' -> the biggest number on the page rests on the weakest assumption. It assumes every listing that walked would have closed, and walked because of silence and not price. A Jersey exclusive right to sell doesn't just 'leave' either: the seller waits out the term or asks for a release, and the cancellation note usually says price.
- Leak 4, '3 business days... new terms are a new deal' -> when an attorney sends modifications during review, that's a disapproval with a counter. The deal goes back into negotiation, it isn't a new deal. Close, but my attorneys would wince.
- Fill in your numbers: 'Lead-to-closed rate, prompt (C) and late (Cl)... CRM, 12 months' -> Follow Up Boss and BoldTrail don't give me close rate split by response time out of the box. That's an export and a spreadsheet, not a number I have.
- Your first 30 days, 'Leave two similar offices alone' -> no control group exists in a one-office, 40-agent shop. The deck is built for 50 to 500 agents across several offices.

**Missing**

- Any proof: one real brokerage, one before-and-after, one reference. 'Invented inputs, no client or benchmark' is honest, but it also tells me nobody has done this with you yet.
- Agent pushback. My agents are independent contractors, teams own their own leads, and my top producers text from their personal cells. How do I roll out a 'list of untouched leads' and 'brokerage-visible messages only' without losing a top producer to the shop down the street?
- A version at my size: 40 agents, one office, maybe one admin and no ISA.
- Sphere business. Most of my GCI is agent-generated, not company leads, and the deck only prices the company-lead leak.
- A price range or what a build typically costs. 'Fee quoted on the call' is what every vendor says right before the upsell.
- Who touches my data, where it's stored, and who signs the NDA. 'We delete it after the call' is one line.

**Keep:** The split slides: 'Your CRM already alerts, and nobody checks that anyone acted' and 'Count only messages the brokerage can see... Personal-cell texts are invisible.' They're the first pitch that doesn't try to sell me another system, and the personal-cell line is a real blind spot in my office.
**Cut:** Shorten the three math slides (fill-in, invented example by source, leaks 2 to 4) to one table and the total.


## title-escrow

### Seat A: President and owner of a 25-person NJ title agency, 3 offices, on SoftPro; attorney- and lender-referred book, pitched by vendors every week.

Overall 6 · book the call: **maybe** · stopped reading at: finished; attention dipped at 'Invented numbers, to show the arithmetic only' because the totals were too small to matter

> This is my world, with CCOs, water and sewer readings, payoff letters and the attorney who calls every day, and the scorecard and the 'dial a number you already had' rule are things I can hand my closing managers Monday. But nothing here says you have ever worked inside a title shop or on SoftPro, and your own example math says my four leaks cost about four grand a month, so it's a maybe: I'd send the three numbers if someone I trust vouched for you.

**Top fixes**

1. *What happens in the 20 minutes*: Add one line of proof before the call ask: a title or settlement client (anonymized is fine, e.g. 'a 3-office NJ agency on SoftPro') and one before/after number. (I don't book calls with people who have never sat in a title shop, and nothing in the deck tells me you have.)
2. *Invented numbers, to show the arithmetic only*: Make Leak 1 a realistic single-attorney loss (e.g. 40 files last year, 25 this year = 15 x $1,900 = $28,500 net fee), and price Leak 3 as wire or payoff exposure, not staff hours. (The example math totals about $4,000 a month and talks me out of the call. The leak that actually scares me is a diverted wire.)
3. *Your system can copy the attorney, but most setups do not (and the other three split slides)*: Name SoftPro and say the exact field, report and notification rule, then merge the four 'Where it usually stops' splits into one slide. ('Your software' reads like a template. If you know SoftPro, show it once, and you save three slides.)
4. *Watch the next seven business days every morning*: Put the open Schedule B-I requirements (payoff, discharge, CCO, judgments) on the daily board ahead of lender conditions. (That is what my processors can actually clear. Lender conditions sit with the lender.)
5. *Score your agency before you spend a dollar*: Add a column per office and split the scoring line into three plain rows (small gaps / pattern / fix first), and drop 'fix first after two weeks of baseline', which reads backwards. (It says score each office, but the table has one column, and the threshold sentence takes two reads.)

**Wrong for my industry**

- 'Daily board ... each open lender condition with its owner' -> lender conditions belong to the lender. What my processors control is the open commitment requirements on Schedule B-I: payoffs, discharges, judgment and lien clearance, the CCO. The board should lead with those.
- 'Cost per moved closing | Rework hours, rush fees, cures' -> tolerance cures are mostly the lender's money, not mine. My cost on a moved closing is the rescheduled closer, the rework and the attorney's patience.
- 'Leak 3: 10 files x 1 hour x $35 = $350 a month' -> in title the figure that moves is not an hour of staff time. It is a diverted wire or a payoff shortage that comes out of my escrow account, and the 40% slide right next to it says so. Pricing it at $350 tells me to skip it.
- 'Leak 4: 120 calls x 6 minutes x $35 an hour' -> the attorney calling every day is not a phone-time cost. He is deciding where the next order goes, so this is the same referrer-loss math as Leak 1.
- 'The borrower must have the CD three business days before closing' -> that is the lender's TRID clock, and it uses a different business-day count than mine. My lever is balancing with the lender in time, which the slide only hints at.

**Missing**

- Any proof you have done this for a title or settlement agency, even anonymized.
- SoftPro by name: which custom field holds the original closing date, which report shows the no-activity files, whether the attorney can be a milestone recipient, and confirmation you never touch escrow or ProTrust.
- North vs South Jersey practice. Attorney closings and settlement-agent closings don't run the same, and with three offices I have both.
- Purchase vs refi split. A lender-sourced refi book drifts for different reasons than attorney purchases.
- What 'with help' actually is: what you build, how long, and roughly what it costs, so I know whether the call is worth my time.
- How this ties to my underwriter's ALTA Best Practices review, which is where I'd get credit for the complaint log and wire procedure.

**Keep:** 'Files lost per source, less your whole-book change' in the pricing table. It's the first pitch I've read that admits the market is down and doesn't blame my staff for it, and the order-by-source drop is the number I'd actually want to see.
**Cut:** The four 'What your system can do / Where it usually stops' split slides. They say the same thing four times; merge them into one SoftPro-specific slide.

### Seat B: Closing and escrow operations manager at a 25-person NJ title agency who schedules closings and chases lender conditions all day.

Overall 6 · book the call: **maybe** · stopped reading at: Price your worst leak in your own numbers (I don't have contribution margin per file. That is the owner's sheet, not mine).

> Whoever wrote this has been near a Jersey closing: CCO, water and sewer readings, discharge, the 9 a.m. package for a 10 a.m. closing. But the fixes mostly say log it, which I already do, the example numbers are too small for an agency my size, and the call wants a 90-day order export my owner would have to sign off on. So I'd forward it to him before I'd book it myself.

**Top fixes**

1. *Watch the next seven business days every morning*: Add a lender-condition step: at 72 hours out, list every open condition with the lender processor's name and the date it was asked for. Any file with no CTC at three business days gets a call to the lender that morning. (Open conditions are why the package lands at 9 for a 10 o'clock closing. Logging the package after the fact fixes nothing.)
2. *The four 'What your system can do' split slides*: Name SoftPro, Qualia, ResWare and RamQuest, and say which of them already has the original-date field, the inactivity flag and attorney copy on milestone emails. ('Your software' reads like a vendor who doesn't know my stack. Naming mine tells me they've actually been inside one.)
3. *Invented numbers, to show the arithmetic only*: Scale the example to a 20-to-30-person agency (around 150 closings a month), or show small, mid and large, so the monthly figure is worth a call. ($1,200 a month for moved closings and $350 for figures makes me think this isn't worth my owner's time.)
4. *Leak 3: The figure that moved*: Pull wire-instruction callbacks into their own line under the 'Check four things' slide. Reframe the variance step as 'fee sheet to the lender before CD prep, then balance the ALTA settlement statement to the lender's CD'. (It uses the words my closers use, and it stops treating a six-figure wire loss as a service annoyance.)
5. *What happens in the 20 minutes*: Add one real result from a title or escrow agency, ideally in NJ, with a before-and-after number. Also offer a lighter pre-call: bring this week's closing board, or the three numbers, instead of a 90-day export. (Right now there is no proof anyone has done this for an agency like mine, and the export needs owner sign-off I won't get this week.)

**Wrong for my industry**

- Leak 3, 'The figure that moved' -> it lumps fee variance in with wire-fraud callbacks. A diverted wire is an underwriter, E&O and claim event, not a referral-service leak, and putting it next to a $350-a-month line item undersells it.
- 'Before the CD is issued, compare your title lines to the lender's Loan Estimate' -> in NJ the lender issues the CD and owns the tolerance cure. Our job is getting the fee sheet to the lender before CD prep and balancing our ALTA settlement statement to their CD. That is how my closers would say it.
- 'A payoff or tax figure that changed after you quoted' -> we don't quote a payoff, and per diem moves on its own. When an attorney says 'the number moved', it is usually the lender's cash to close or an open item that turned up at the final rundown.
- Invented example 'Leak 2: 40 closings x 10% moved' -> a 25-person NJ agency closes several times that a month. At that scale the leak looks too small to spend 20 minutes on.
- 'It is usually the lender's package, not the closing table' -> true, but logging receipt doesn't make the lender send it sooner. The real cause is open conditions and a late CTC, and the steps never say to chase them.

**Missing**

- Chasing lender conditions: open conditions by processor, a 72-hour CTC check, and who calls the lender. That is half my day.
- Our actual software named (SoftPro, Qualia, ResWare, RamQuest) and what each one already does without a custom build.
- Title clearing items that actually stall NJ files: open mortgages and discharges, judgment and child-support searches, the smoke/CO certificate, final readings.
- Scheduling: closer and notary availability, attorney calendars, reschedules. The deck owns 'the closing that slipped' but not the person rebooking it.
- One real before-and-after from a title or escrow shop. Every quote is labeled a composite, and the only number is an industry survey.
- What the help looks like if I don't fix it myself: scope, timeline, rough cost.
- A pre-call option for an ops manager who can't export order data without the owner's approval.

**Keep:** The daily board of closings inside seven business days, with the original closing date kept as its own field and each open lender condition given an owner. Next to it, the two-line stall note per file (CCO, water and sewer, tax search, payoff letter: who clears it, by when).
**Cut:** The three composite quote slides. Once the deck itself says 'not real reviews', they're three slides of nothing. Use one real attorney line or drop them.

### Seat C: Agency-compliance rep at a title underwriter who audits agents against ALTA Best Practices. Not the buyer, but agents ask me which vendors they can trust.

Overall 6 · book the call: **no** · stopped reading at: finished

> Most of the operations are right: CTC to a balanced CD, payoff and per diem drift, CCO and discharge tracking, and wire callbacks at a known number. I also respect that the composites, the invented numbers and the self-selected sample are all labeled. But the 40% headline claims more than its own footnote, ALTA gets cited for things ALTA does not say, and an unknown AI vendor that wants to sit in my agents' inboxes shows me no security posture at all, so I would not book this call or forward the deck to an agent under my name.

**Top fixes**

1. *@number 40% slide*: Change the headline to '40% of the 360 survey respondents' (or 'of surveyed title professionals') so it matches the self-selected footnote. (A headline that claims more than its own source is exactly the overreach I write up in an audit, and it makes me discount every other claim in the deck.)
2. *Check four things before you automate anything*: Point each citation at the right pillar. Complaint procedures go to Pillar 7 (consumer complaints, with referrer complaints labeled as your own addition). Mark 'one named owner per leak' as your recommendation, not ALTA's. Put the FTC Safeguards Rule next to Pillar 3 for any tool that reads the inbox, and add an escrow reconciliation line under Pillar 2. (Citing ALTA for things ALTA does not say costs more trust than citing nothing, and the Safeguards Rule is the one that actually binds my agents.)
3. *What happens in the 20 minutes*: Add a short vendor-posture line: where data sits, who at Auctus sees it, retention, MFA, cyber and E&O coverage. Add one title agency you have done this for, with a before-and-after number. (An unknown AI vendor asking for inbox access is a Pillar 3 finding waiting to happen, and 'We build the systems in this deck' is not a security posture.)
4. *Leak 3: Explain every moved line before the statement goes out*: Move wire callbacks onto their own slide, framed as escrow-loss risk, and change the wording to 'an independently verified number, never one from the email or the documents attached to it'. Replace the LE comparison with 'check your title lines on the lender's CD against your original quote'. (Wire fraud is the claim that closes an agency, not a fee-variance annoyance. Tolerance cures against the LE are the lender's job, and agents often never get the LE.)
5. *Leak 4: Tell the attorney before they have to ask, and the scorecard*: Tie 'days to policy issued' to Pillar 5 and the agency agreement's remittance window, and add it as a scorecard row. Correct 'CCO (certificate of occupancy)' to 'continued certificate of occupancy'. Put all the invented numbers in one unit, per month. (Late policies and late remittance are what the underwriter already measures. Wrong terms and mixed units look sloppy to anyone who checks.)

**Wrong for my industry**

- @number '40% of title companies got at least one email a month...' -> the source line says a self-selected sample of 360 participants. The headline turns that into a claim about all title companies. It should say 40% of respondents.
- 'One named owner per leak, plus a complaint log (ALTA Best Practices)' -> Pillar 7 requires written procedures for consumer complaints. It says nothing about leak owners, and an attorney's or lender's service complaint is not a consumer complaint. The citation is stretched over your own recommendation.
- 'CCO (certificate of occupancy)' -> in NJ a CCO is a continued (continuing) certificate of occupancy issued on resale, not the original CO.
- 'compare your title lines to the lender's Loan Estimate' -> tolerance against the LE is the creditor's TRID obligation, and agents often never see the LE. The agent's job is to balance against the lender's CD and flag any title line that moved from your own quote.
- 'The borrower must have the CD three business days before closing' -> close, but the rule is receipt before consummation under TRID's own business-day definition (every day except Sundays and federal holidays). The mailbox rule applies, and the clock only exists on TRID-covered loans, not on cash or most commercial files.
- 'Dial a number you already had, never the email's' -> the standard is an independently verified number. A number you already had from an earlier, compromised email or document is not safe.
- Wire-instruction callbacks filed under 'The figure that moved' -> wire fraud is an escrow-loss and claim risk, not a fee-variance service problem. Leak 3 is priced at $350 a month while it holds the one risk that can close an agency.
- 'Invented numbers' prices Leak 1 per quarter and Leaks 2-4 per month, while the 30-day plan says to fix 'the one with the largest dollar figure' -> mixed units invite the wrong comparison.
- Leak 1 pricing assigns the whole drop in files from a source (net of the book's overall change) to the unanswered call -> the cause is asserted, not shown. Rates, the referrer's own volume and lender panels all move that number.
- Audience line says 'escrow companies', but the content assumes attorney-closing states (copy the attorney, CCO, discharge) -> an escrow shop in a non-attorney state has no attorney to copy.

**Missing**

- Policy production and premium remittance timeliness (ALTA Pillar 5 and the agency agreement window). That is the metric I actually cite agents on, and 'days to policy issued' is right there with no anchor.
- The FTC Safeguards Rule (GLBA) next to Pillar 3. For any tool that reads email or NPI, vendor oversight is a legal requirement, not just a best practice.
- Escrow trust account controls (Pillar 2: reconciliation, dual control on disbursements), given that wire changes are in scope.
- Auctus's own security posture: where client data sits, who has access, retention, MFA, insurance.
- Any title-industry proof: a client agency, a before-and-after number, or prior title or escrow experience on the team.
- How an agent verifies that the pre-call file was deleted. 'We delete it after the call' comes with no mechanism and no confirmation.

**Keep:** The 'Check four things before you automate anything' slide: wire changes stay with a person, called back at a known number, and any tool that reads the inbox sits inside the written security program. That is the right order, and it is the slide I would show an agent.
**Cut:** The three @quote composite slides. They are honestly labeled, but invented referrer quotes add nothing a compliance reader trusts, and the section subtitle already makes the point.


## wealth-advisory

### Seat A: Founder and CEO of a $1.4B AUM independent RIA, 9 advisers, 2 offices in NJ/NY

Overall 6 · book the call: **maybe** · stopped reading at: Three more rules that bite (skimmed it, picked back up at the scorecard)

> This is the first AI-ops deck I've seen that knows the custody-rule legend, the ACATS clock and the marketing rule, and that keeps a person on every send, so I'd forward it to my COO. But it never shows it has done this at a single RIA, never says what it plugs into or how it handles client data, and the late-introduction math assumes a slow reply loses the client, so I'm not giving it 20 minutes myself this week.

**Top fixes**

1. *Who is asking, and what the 20 minutes are*: Add one RIA proof point: a named or anonymized adviser firm, its size, and one before-and-after number (median reply time or transfers open past 10 business days). (A founder doesn't give 20 minutes to an unknown shop with zero references in the industry. One real number changes 'another vendor' into 'someone who has done this'.)
2. *What the leaks cost you / Invented example*: Replace 'late = lost' with a conversion gap: (on-time signing rate minus late signing rate) x late introductions x first-year revenue. Call it illustrative, not invented, and lay the example out as a table instead of steps. (An inflated number makes the whole cost slide read as a sales gimmick, and the finance-minded reader you're targeting will catch it in ten seconds.)
3. *Before you automate anything*: Add the vendor's own answer to the Reg S-P question: where data lives, which model, no training on client data, archiving integration, SOC 2 or equivalent status, deletion terms. (The deck tells me to run outside parties through Reg S-P oversight, then never says how Auctus passes it. My CCO stops the conversation right there.)
4. *Each 'What your system does / Where it stops' split*: Say in one line what Auctus builds in that gap and where it runs (inside our CRM and the custodian's daily report), and what my service team stops doing by hand. (Right now the deck reads like a checklist my director of operations could set up in Wealthbox herself. That's useful, but it gives me no reason to call.)
5. *Opening @statement*: Lead with a sourced figure or your own observed data instead of the unsourced 'common one' claim, and cut the 'Deaths and heirs' aside or turn it into a real point. (The first slide is the one claim with no source, in a deck that's otherwise careful about sources. It sets the wrong tone for a reader who audits claims for a living.)

**Wrong for my industry**

- 'Late introductions: P x W x 12 x M x G x A' and the $77,760 in the invented example -> counts every CPA introduction answered after one business day as lost. A CPA-referred prospect who hears back on day two still signs most of the time. The real cost is the gap between on-time and late conversion, so the number is inflated and my CFO would throw out the whole cost slide over it.
- Opening statement, 'the week they did not hear back is a common one' -> unsourced. At a multi-adviser firm, most controllable attrition comes from an adviser leaving and taking relationships, or from a spouse or heir consolidating elsewhere, not from one slow week. Waving off heirs in a single line skips the attrition that actually costs firms like mine.
- Leak 3, 'Your billing platform checks the invoice against its own setup' -> presented as an unwatched gap. Most RIAs my size already test billing in the annual 206(4)-7 review, often with an outside compliance consultant. The honest question is whether our sample size and frequency are enough. Also odd that it names the CRMs but not the billing platforms (Orion, Tamarac, Black Diamond).
- Leak 1, 'Send an acknowledgment within minutes' -> for households averaging seven figures, an instant message that obviously came from a machine can read as a bot. Our clients expect a human same-day reply. Fine for a CPA intake, risky as a blanket rule for clients.

**Missing**

- Any proof Auctus has done this at an RIA: one client, even anonymized, with a before and after on median reply time, NIGO rate or aged transfers
- What exactly gets built and where it lives: inside Wealthbox, Redtail or Salesforce FSC and the Schwab or Fidelity feed, or a new app my team has to log into
- The vendor's own data posture: where client data sits, which AI model, no-training terms, archiving through Smarsh or Global Relay, SOC 2 status. My CCO needs this for Reg S-P service-provider oversight, which now applies to us
- How this differs from the AI note-taker and CRM-workflow tools I'm already being pitched every week
- The shape and rough price of an engagement after the call
- How many hours of COO and CCO time the 30-day plan actually takes
- Adviser departure and next-generation heirs, the biggest client-loss risks a firm controls

**Keep:** The compliance fluency: 'AI drafts, a person decides', archived channels only, the custody-rule legend question, and 'FINRA Rule 11870 binds your custodian, not you'. It's the first AI pitch I've read that wouldn't make my CCO hit delete.
**Cut:** Merge the two dense CFR note slides ('Treat every one of these messages as a firm record' and 'Three more rules that bite') into one table (rule, what it means for this message, who signs off), and fold 'The queue is more than transfers' into the Leak 2 steps.

### Seat B: COO of a $1.4B AUM NJ/NY RIA who owns onboarding, transfers, the CRM and service requests

Overall 7 · book the call: **maybe** · stopped reading at: Three more rules that bite (skimmed it, picked back up at the scorecard and finished)

> This is the first vendor deck I've read that gets the plumbing right: 11870 binds Schwab and not us, the custody legend, Item 5, SLOAs, wire callbacks, and the pre-call ask is three numbers I can pull without touching a client name. I still hesitate to book because nothing shows Auctus has done this at an RIA my size, how it reads my custodian and CRM data, or where that data goes, and those are the first three questions my CCO will ask me.

**Top fixes**

1. *Who is asking, and what the 20 minutes are*: Add one concrete proof point from a comparable RIA: the stack, transfers past 10 business days or reply time before and after, and a COO reference. If there is none yet, say plainly what you have built and tested. (I get pitched AI by Practifi, Salesforce partners and a dozen startups. An unknown firm with no RIA result does not get 20 minutes of my week.)
2. *Before you automate anything*: Add Auctus's own answers: where our data lives, which model and provider, no training on our data, SOC 2 status or equivalent controls, incident notice inside 72 hours, and that drafts land in our archived channel. (The deck tells me to run Reg S-P oversight on vendors, then never answers it for itself. My CCO will ask before I can put the call on my calendar.)
3. *Leak 2 steps, 'Tell the client before they ask'*: Say how the morning status gets read: custodian report export, an integration feed, or a person, and how it lands as a task in Redtail, Wealthbox or Salesforce. (My whole question as the person who owns the CRM is how this plugs into what I already run. 'AI drafts a one-sentence status' without a data source reads as hand-waving.)
4. *Leak 2, 'Requests come back not in good order'*: Add one step before submission: check paperwork against custodian requirements and use the custodian's e-sign templates, then measure first-pass NIGO weekly. Keep the client status message as the second step. (I am measured on first-pass NIGO and time to funded. Telling the client faster about a bounce is useful, but not bouncing is the win.)
5. *What the leaks cost you / Invented example*: Change the late-introduction formula to the conversion gap: P x W x 12 x (on-time close rate minus late close rate) x A, and rerun the example on that basis. (As written it assumes every late intro is lost. That one overstatement makes me doubt the retention math next to it, which is otherwise reasonable.)

**Wrong for my industry**

- Cost table: 'Late introductions: P x W x 12 x M x G x A' -> treats every late reply as a lost prospect. A CPA intro answered on day two still converts at some rate, so the value is the conversion gap between on-time and late, not the whole late pipeline. The $77,760 in the example is overstated and anyone who models will discount the slide.
- Leak 2, 'Tell the client before they ask' -> NIGO is framed only as a messaging problem. The lever on first-pass NIGO is before submission: custodian e-forms and e-sign templates, required-field and signature checks before it goes to Schwab or Fidelity. The deck asks for my NIGO rate but never shows how to lower it.
- Leak 1 step 5, 'compliance sets up the paragraph (b) conditions once, before the first introduction' -> the (b) oversight duty is ongoing and the disclosures travel with each endorsement; it is not a one-time setup. CPAs also carry their own state board and AICPA rules on referral fees, which the CPA will raise before I do.
- First 30 days, 'Week 2. Fix the biggest leak.' -> at a six-team firm the acknowledgment template needs CCO sign-off and adviser buy-in team by team; a one-week fix is not real. Pilot one team, then roll out.

**Missing**

- Any proof Auctus has done this for an RIA: stack, metric before and after, a reference.
- How the system gets status: Schwab, Fidelity or Pershing data feeds or integrations, and the Redtail, Wealthbox or Salesforce FSC connection. 'AI drafts the status' never says from what.
- Auctus's own vendor posture under the Reg S-P it cites at me: where data is processed, which model provider, no training on our data, SOC 2 or equivalent, 72-hour incident notice.
- Archive integration for AI-drafted messages (Smarsh, Global Relay or whatever we run).
- Billing platforms by name (Orion, Tamarac, Black Diamond, Addepar) and how the quarterly invoice-versus-agreement test actually gets run on them.
- NIGO prevention at the source, not just status messaging after the bounce.
- A source for the opening claim that 'the week they did not hear back' is a common reason clients leave.
- What happens after the call: engagement shape or a price range.

**Keep:** The transfer split: ACATS in good order versus rejects versus non-ACATS, '11870 binds your custodian, not you', and 'pull every transfer open more than 10 business days and sort it into the three kinds'. I could do that Monday morning.
**Cut:** Merge the two rules slides ('Treat every one of these messages as a firm record' and 'Three more rules that bite') into one, and push the citations into the source list.

### Seat C: Chief compliance officer at a $3B SEC-registered RIA who reads every vendor document for Marketing Rule and Reg S-P problems before anyone else sees it.

Overall 7 · book the call: **maybe** · stopped reading at: What the leaks cost you, from your own records (the revenue math is my COO's, not mine)

> This is the first vendor deck in a while that gets 204-2(a)(7), the testimonial versus endorsement split, the custody-rule comparison legend and the off-channel point right, and the pre-call ask stays at aggregate numbers, so it never touches nonpublic personal information. But it wants AI drafting client messages from adviser notes and CRM data and never says whose model reads them, where that data sits, how it lands in my archive, or which other RIA has hired you, so I would forward it to my COO rather than book the call myself.

**Top fixes**

1. *Who is asking, and what the 20 minutes are*: Add four lines on your own data handling: the AI provider and model, no training and the retention period on prompts and outputs, where data is stored, and that the contract carries the Reg S-P service-provider terms including breach notice within 72 hours. State SOC 2 status honestly, even if it is 'not yet'. (It is the first question I ask any vendor that will read CRM notes or custodian reports. Without it the deck stalls on my desk no matter how good the rest is.)
2. *Who is asking, and what the 20 minutes are*: Tell the CCO what the call gives the CCO: from our public ADV Part 2A and Form CRS, you bring the fee and disclosure language you would test against a signed agreement, and the template classifications (advertisement or not) you would ask us to make before anything is automated. (The promised outcome is revenue, which is the COO's problem. A compliance-specific takeaway is the only reason I would spend 20 minutes myself.)
3. *Who is asking, and what the 20 minutes are*: Add one line of proof: an anonymized RIA engagement with a before and after number, or say plainly that this is an early engagement and what that means for price and scope. (A founder in Hoboken with no reference does not clear vendor review at a $3B firm; honesty about being early would at least keep the credibility the rule citations earned.)
4. *What the leaks cost you, from your own records / Invented example*: Replace P x W x 12 x M x G x A with late introductions times the drop in conversion between an on-time and a late reply, and say whether the 8x applies to recurring revenue only. (The retention math is careful and labeled as invented; the introduction math assumes every late reply is lost and inflates the total by about 40%. One overstated number makes me discount the whole slide.)
5. *The queue is more than transfers*: Pull address changes out of the routine status queue and add one bullet: an address change followed by a money movement request runs through the identity theft red-flag process and confirms to the old address; SLOAs stay within the conditions that avoid custody. (That is exactly where automating operations creates exam exposure, and the deck is otherwise careful enough that this omission stands out.)

**Wrong for my industry**

- 'Late introductions: P x W x 12 x M x G x A' and the $77,760 example -> treats every introduction answered past one business day as a lost client. A late reply lowers conversion, it does not zero it; the honest input is the conversion gap between on-time and late, and capitalizing that at 8x overstates firm value.
- 'RMDs and address changes sit in the same queue' -> an address change, especially one followed by a distribution or wire request, is a Reg S-ID red flag. It cannot go into an AI-acknowledged status queue without the identity theft program step, including a confirmation to the old address.
- 'FINRA Rule 11870 binds your custodian, not you' -> true for a stand-alone RIA, not for a dual registrant or a hybrid with an affiliated broker-dealer, which is a FINRA member.
- 'a written agreement above $1,000 a year' -> the de minimis test is compensation over the preceding twelve months, not a calendar year. Minor, but it is the kind of wording I would redline in our own policies.
- 'Standing letters of authorization come back not in good order too' -> fine as far as it goes, but anything automated around SLOAs has to respect the conditions that keep SLOAs from creating custody; the deck lists them as a routine queue item.

**Missing**

- Auctus's own posture as a service provider under amended Reg S-P: which AI provider and model, whether prompts and outputs are retained or used for training, where client data is stored, the 72-hour breach notice commitment, SOC 2 or equivalent, cyber and E&O coverage.
- How AI drafts and sent messages are captured in our archive (Smarsh, Global Relay or the CRM), and whether the draft itself is treated as a record.
- Any RIA engagement or reference, even anonymized, or a plain statement that there is none yet.
- The firm's AI-use policy and supervision procedures that need to exist before an adviser team uses AI drafting, given exam attention on AI use and AI-washing.
- Billing platforms by name (Orion, Tamarac, Black Diamond, Advyzon) to match the specificity on CRMs and custodians.
- A source for the opening claim that not hearing back is a common controllable reason clients leave.
- What reading our Form ADV Part 2A and Form CRS before the call actually produces for me, for example a list of Item 5, Form CRS and agreement language that do not match.

**Keep:** The two compliance note slides and the 'AI drafts, a person decides' line on every leak: correct CFR citations, archived channels only, the CCO classifying each template as an advertisement or not, and a pre-call ask of three aggregate numbers with no client names and no file.
**Cut:** The letter-variable formula line under 'What the leaks cost you'. Keep the input table, move the algebra to the playbook.

