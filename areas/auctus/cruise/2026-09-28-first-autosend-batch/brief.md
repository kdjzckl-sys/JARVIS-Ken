# Cruise batch 2026-09-28: first auto-send batch (12 first touches)

First batch written under decisions/2026-09-28-auctus-email-auto-send.md. cruise wrote the outbox only; nothing was sent and no transport was run. The runner (bin/outbound/auctus_autosend.py) adds the postal address and opt-out footer. Note the gate still denies everything until gate.config.json physical_address is set.

human_voice.py result: 12/12 pass (after three honest rewrites: Pavlis cut from 128 to 118 words, Librett subject cut from 9 to 5 words, O'Neill dropped the vendor name Robust.AI, which the gate reads as the banned word).

Sources: dyno routed.cruise lists from the 2026-09-10 sweep (areas/auctus/dyno/outbound.json) and the 2026-09-22 sweep (7 leads, re-dispatched 09-25). Every address below is the one in deals.json channels.email, and each lead's notes mark it first-party published. None is in suppression.txt. log.csv has zero email-sent rows, so none has been emailed before. Slots are all in the week of 2026-10-05 and are not checked against Kenneth's calendar.

Angles (template tag, for per-angle reply reads at 40 sends): ordinance-trigger x4, exemption-carveout, own-workflow, post-close-integration, deal-velocity, new-service-line, automation-go-live, merger-integration, acquisition-integration.

## 1. Jamie Pavlis Real Estate, Inc., Jamie Pavlis · Broker / Owner (also NJ State Certified Residential Appraiser and licensed Property Manager)

To: jpavlis732@aol.com  
Angle: ordinance-trigger  
Hook: HQ in Eatontown; Ord. 17-2026 (adopted 2026-08-26) puts a per-turnover CO filing window on the owner (116-4) and names the broker firm (116-2). In-house PM for absentee landlords, two PM staff named on their site.

Subject: Eatontown's CO rewrite and your rental book

> Jamie,
>
> Eatontown replaced its Certificate of Occupancy chapter on August 26. Section 116-4 puts a filing window on every turnover, 30 days before to 10 days after a tenant leaves, and 116-2 names the broker firm if a unit is leased without a CO.
>
> You're headquartered in town and Danielle and Amanda run rentals for absentee owners, so that window hits every unit you manage. I build small automations for NJ brokerages, and this one is simple: a move-out date triggers the CO filing reminder, the owner notice and a deadline check.
>
> Are you free Monday the 5th at 10 or Wednesday the 7th at 3 to see if it fits your PM side?
>
> Kenneth

## 2. Silvera Realty Co., Esther Silvera · CEO / Founder / Broker of Record

To: esther@silverarealtyco.com  
Angle: ordinance-trigger  
Hook: Community pages cover Long Branch and Eatontown. Long Branch O-16-26 (2026-07-22): sub-60-day ban on 1-4 family, tenant-specific CO. Eatontown 17-2026: 116-12 monthly and quarterly landlord reporting.

Subject: Long Branch and Eatontown rental rules

> Esther,
>
> Two of the towns on your community pages changed their rental rules this summer. Long Branch now bars 1 to 4 family rentals under 60 days and ties each CO to a specific tenant. Eatontown's August rewrite adds monthly and quarterly landlord reporting and names the agent as a liable party.
>
> For an Oakhurst office working both towns, that's a lot of dates per lease to keep straight. I build simple systems for small brokerages that pull those dates off each lease and flag them to whoever owns the unit before anything slips.
>
> Could we talk Tuesday the 6th at 11 or Thursday the 8th at 4?
>
> Kenneth

## 3. Cornell Pace Inc., Celeste Vasquez · Senior Vice President, Operations

To: cvasquez@cornellpace.com  
Angle: own-workflow  
Hook: Her own bio says she built voluntary lead testing on every vacant unit. HQ in 10801, covered by NYS Lead Rental Registry (final regs 2026-04-08). Runs Yardi. She already owns the manual workflow.

Subject: Your vacant unit lead testing program

> Celeste,
>
> Your bio mentions the voluntary lead testing you set up for every vacant apartment before re-rental. That was ahead of Albany. The state registry's final regs came out in April and 10801 is one of four Westchester ZIPs it covers, so testing you already do now has to be certified and redone every three years, with penalties for being late.
>
> The part that usually breaks is the tracking, not the testing: which units are due, which certificates expire when, which tenant notices went out. I'd like to show you a way to run that off the Yardi data you already have.
>
> Would Tuesday the 6th at 2 or Friday the 9th at 10 work for a call?
>
> Kenneth

## 4. Librett Real Estate Group, Steve Librett · Founder & President

To: Steve@Librett.com  
Angle: ordinance-trigger  
Hook: ~3,000-unit book, HQ ZIP 10801 under the NYS Lead Rental Registry; certify and re-certify every 3 years. Largest door count in the run.

Subject: Lead registry and 3,000 units

> Steve,
>
> With roughly 3,000 units and your office sitting in 10801, the state lead registry probably landed on your desk this spring. Every pre-1980 building with two or more units has to be entered in Lead Safe NY, tenants notified, a county inspection booked, a certificate issued, and then the whole cycle again in three years.
>
> At that door count the risk is one missed building, not the work itself. I can set up a tracker that pulls your building list, flags what's pre-1980, and chases each step until the certificate is on file.
>
> Could I walk you through it Monday the 5th at 1 or Thursday the 8th at 10?
>
> Kenneth

## 5. Katora Realty, Katora Yim · Broker / Owner

To: Katora@KatoraRealty.com  
Angle: exemption-carveout  
Hook: Bradley Beach Ord. 2026-25 (2026-05-05), new Ch. 274. Seasonal rentals under 6 months are exempt (274-2(C)(4)), so the pitch is annual rentals only, per BMW's carve-out warning. Ends on a qualifying question plus slots.

Subject: Bradley Beach lead ordinance, annual rentals only

> Katora,
>
> I read Bradley Beach Ord. 2026-25 after seeing your rentals page. Your summer book is mostly exempt under 274-2(C)(4), but the year-round units aren't. Those need an inspection every three years, and after the 30 day cure period it's up to $1,000 a week.
>
> Because the exemption turns on lease length and renewals, somebody has to sort which units count every season. I build small tools for NJ brokers that do that sort from your lease records and keep inspection dates in front of you.
>
> How many annual rentals are you carrying right now? Happy to go through it Wednesday the 7th at 10 or Friday the 9th at 1.
>
> Kenneth

## 6. Partners Realty Group, Dan Lombardi · Broker/Owner

To: danl@njhomepartners.com  
Angle: ordinance-trigger  
Hook: South Amboy Ord. 2026-10 (2026-06-17): lead inspection at every tenant turnover, owner/landlord/agent liable. Leasing and management across Middlesex. Partner Frank Glaush named.

Subject: South Amboy turnover inspections

> Dan,
>
> South Amboy adopted Ord. 2026-10 in June, and it requires a lead inspection at every tenant turnover in single family, two family and multifamily rentals. The text names the owner, landlord or agent as responsible, so on the units Partners leases and manages it can land on you.
>
> Turnover inspections are easy to miss when a lease ends early or a renewal falls through. I build setups where a lease end date books the inspection and tells the owner on its own, which matters more the more doors you and Frank run.
>
> Do you have time Tuesday the 6th at 9:30 or Thursday the 8th at 2?
>
> Kenneth

## 7. Stone-Goff Partners, Dave DeFelice · Principal, Portfolio Operations

To: dave@stonegoff.com  
Angle: post-close-integration  
Hook: 5Q Partners platform plus One11 Advisors add-on in one close (2026-05-13), four months after DeFelice was promoted to Principal, Portfolio Operations. No engineering on the 19-person roster. Voicemail left 8/28.

Subject: 5Q and One11 on the same close

> Dave,
>
> I left you a voicemail in late August and figured email was easier. Congrats on the move to Principal in January. Getting 5Q Partners and the One11 Advisors add-on in the same close is a lot of integration for a portfolio ops seat without an engineering team behind it.
>
> What I do is the unglamorous part after a close: pulling reporting, client data and recurring workflows from two companies into one process that runs without someone rebuilding it every month.
>
> I'd like to hear how you're handling the 5Q integration. Are you around Wednesday the 7th at 11 or Friday the 9th at 3?
>
> Kenneth

## 8. MidCap Advisors, LLC, Douglas T. Hendrickson · Co-Founding Partner

To: douglas.hendrickson@midcapadvisors.com  
Angle: deal-velocity  
Hook: Three dated 2026 sell-side mandates (ASZ/Sterling Risk, Gulf Coast agency/Third Wave, psychiatric care/Health Catalyst Capital) on a 28-person bench with no ops seat. Dialed 8/28, busy.

Subject: Three sell-side closings since March

> Douglas,
>
> ASZ to Sterling Risk in March, then the Gulf Coast agency to Third Wave and the psychiatric care deal with Health Catalyst Capital in July. That's three CIMs, three buyer lists and three diligence rooms on a 28 person bench, and I couldn't find anyone on the team page whose job is operations.
>
> I build the internal plumbing that banks your size usually do by hand: buyer list tracking, data room indexing, and first drafts of CIM sections from the client's own financials, all kept inside your systems.
>
> I called the office in August and missed you. Would Monday the 5th at 3 or Wednesday the 7th at 1 be better?
>
> Kenneth

## 9. CSG Partners, LLC, Patrick Fallon · COO and Managing Director

To: pfallon@csgpartners.com  
Angle: new-service-line  
Hook: Launched post-transaction ESOP services and hired Steve Suckow as Director of Client Services (2026-04-08). Fallon is the explicit COO. Recurring per-client load, not a deal.

Subject: Post-transaction ESOP work after April

> Patrick,
>
> The post-transaction ESOP line you launched in April changes the kind of work CSG does. A deal ends. Supporting an employee-owned company across its whole lifecycle comes back every year, for every client, and Steve Suckow's team now owns that load.
>
> As COO you're the one deciding how that scales. I build the recurring side of a practice like this: intake, document collection and reminders that run per client, so headcount doesn't have to grow with the client list.
>
> Could we find 20 minutes Tuesday the 6th at 10 or Thursday the 8th at 3?
>
> Kenneth

## 10. O'Neill Logistics, Stephen Reilly · Director of Industrial Engineering

To: sreilly@oneilllogistics.com  
Angle: automation-go-live  
Hook: 24 Carter collaborative robots going live Q4 2026 in Monroe NJ and Savannah GA; Reilly is the named buyer and quoted in the release. Pitch is the integration gap the robot vendor doesn't own. Vendor name deliberately left out of the body (the gate reads it as the stock word).

Subject: The Carter robots going live this quarter

> Stephen,
>
> I read your quote in the Carter announcement about wanting automation that makes associates more productive without adding complexity to the floor. With 24 Carter units going live in Monroe and Savannah this quarter, the complexity tends to show up off the floor instead: WMS handoffs, labor planning around the robots, and exception handling the vendor doesn't cover.
>
> That gap between the robot vendor and your own systems is what I work on, and I'm based in NJ. I'd like to hear how you plan to handle exceptions once they're running.
>
> Are you around Monday the 5th at 11 or Thursday the 8th at 1?
>
> Kenneth

## 11. Botwinick & Company LLC, Steven Botwinick · Partner, CPA & CFP

To: SteveB@Botwinick.com  
Angle: merger-integration  
Hook: Abrams & McKeever CPAs joined early 2026, Rochelle Park expanded, Boca Raton office opened. Member-owned, not PE. Voicemail left 9/1.

Subject: Abrams and McKeever plus Boca Raton

> Steve,
>
> I tried your office on September 1 and left a voicemail. Between bringing Abrams & McKeever into Rochelle Park and opening Boca Raton, Botwinick now runs two practices' worth of client files across two states. The merge usually happens on paper well before it shows up in the day to day work.
>
> I build back office automation for accounting firms: client intake, engagement letters and document chasing during tax season, set up once so the new partners' clients go through the same process as yours.
>
> Would you have time Wednesday the 7th at 2 or Friday the 9th at 11?
>
> Kenneth

## 12. Chelsea Financial Services, John Thomas Pisapia · President

To: jpisapia@chfs.com  
Angle: acquisition-integration  
Hook: Acquired General Securities' customer accounts (2025-10-06), framed by Pisapia as national expansion. Back office outsourced to Hilltop Momentum, so onboarding, transfers and supervision records are the in-house load. Email is his own GlobeNewswire press contact.

Subject: A year after General Securities

> John,
>
> It's almost a year since Chelsea took on General Securities' customer accounts, and your release framed it as part of a national expansion. With the back office on Hilltop's Momentum platform, I'd guess what stayed in house is advisor onboarding, account transfers and the supervision records that come with a new group of reps.
>
> I build automations for small broker-dealers around exactly that: onboarding paperwork, transfer tracking and review logs that are ready when an examiner asks. No change to your clearing setup.
>
> If you're still recruiting, I'd like to compare notes. Does Tuesday the 6th at 3:30 or Friday the 9th at 9 work?
>
> Kenneth


## Calendar check (2026-09-29)
Checked all 24 offered slots against the class calendar for Oct 5-9. 9 collided with lectures
(MATH1511 MWF 11:00-12:15, PHYS1001 MW 14:00-15:15, ECON1403 TR 12:30-13:45, BITM2701 TR 14:00-15:15).
Moved to free windows; emails 10 and 11 had BOTH slots in class. Original kept as outbox.pre-calendar.json.
Assumes 1-4 = PM. BITM2701 Exam 1 falls this week (date unresolved on calendar).
