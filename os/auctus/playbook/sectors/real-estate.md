---
name: real-estate
title_suffix: for Real Estate Brokerages
match: real estate|realty|brokerage|principal broker|managing broker|broker of record|commercial real estate|CRE|residential sales|team lead|re/max|century 21|keller williams|coldwell banker|sotheby|compass|douglas elliman
icp: Residential brokerages and CRE firms with roughly 50 to 500 agents or advisers across several offices, NJ/NY/CA first; buyer is the CEO, principal broker or COO, with the managing brokers as owners of the fix.
---

## intro

If you run a brokerage with several offices, you sell something your customers cannot see until they use it: how fast and how well your people respond. That is the product. The listing and the commission are the transaction around it.

At your size you are not one office with one owner who hears every call. You have agents who are independent contractors, a portal and web-form lead flow that lands in a CRM, showing and open-house schedules that live in each agent's calendar, and transactions that run for 30 to 60 days between contract and close. The four leaks sit in four specific places:

1. **Lead response.** An inquiry from a portal, your own site or a sign call goes to an agent, a team or a shared inbox, and nobody can say how long it sat.
2. **Showings and appointments.** A showing or a listing presentation is missed or late, and the client hears about it after the fact.
3. **Terms that move.** Fees, closing costs, repair credits or terms change after the client thought they were set, and the change was spoken, not written.
4. **Silence in the middle of a transaction.** The contract is signed and the client hears nothing for a week while inspection, appraisal, financing and title run.

The reader of this edition is the CEO, principal or COO of a brokerage or commercial real estate firm. The managing broker in each office is the person who will own the fix, so they are in the room for the scorecard.

## leaks

Real estate has the best review data of any sector in this playbook. Buyers and sellers review agents and brokerages on Google and on the listing portals, and the complaints are specific. The lines below are composites I wrote to show the pattern. They are not quotes of real reviews.

**What I could not find, and how to read buyer surveys.** I found no verified, current figure on how fast residential brokerages or agents respond to inquiries, and none on how often terms or closing costs change. Those leaks run on your own CRM and transaction data. If you quote National Association of Realtors figures, read their method first. NAR's 2025 Profile of Home Buyers and Sellers mailed 173,250 recent buyers and received 6,103 responses, an adjusted response rate of 3.5%, with a stated margin of ±1.25% at 95% confidence. That margin covers sampling error only, not nonresponse bias at a 3.5% response rate. Seller data comes only from buyers who also sold a home. No NAR figure on agent responsiveness or communication survived my checking. Source: https://www.nar.realtor/sites/default/files/2025-11/2025-profile-of-home-buyers-and-sellers-highlights-11-04-2025.pdf

### Leak 1: Nobody called back

**What the review sounds like.** "Submitted an inquiry on a listing, never heard from anyone." "Called the agent's number three times, went to voicemail." "Our agent disappeared for two weeks after we met."

**Where it shows in a brokerage.** A portal lead routes to the listing agent, who is at a showing. A web form creates a CRM record with no alert. A new-lead round-robin sends it to an agent who is out of office. Weekend and evening inquiries wait until Monday.

**The sector fix.** A text within a minute to every inbound lead and missed call, from a number tied to the office. A routing rule: if the assigned agent has not touched the lead in a set number of minutes, it re-routes to the next agent or the office queue. A named owner for the queue in each office.

### Leak 2: Nobody showed up on time

**What the review sounds like.** "Agent was 30 minutes late to the showing and never called." "The open house was supposed to start at 1 and no one was there." "We waited at the property and nobody came."

**Where it shows.** Showing requests handled in text threads, not in the calendar. Back-to-back showings that cannot all run on time. Open-house staffing by a single agent.

**The sector fix.** Confirmation and reminder messages for every showing and listing appointment, an on-my-way message with a real ETA, and a one-tap running-late message the agent can send from the car. For commercial brokerage, the same for site tours and tenant meetings.

### Leak 3: The quote changed

**What the review sounds like.** "We were told one number for closing costs and the final number was different." "The terms we agreed to were not the terms in the paperwork." "Nobody warned us about the extra fees."

**Where it shows.** An estimate of seller proceeds or buyer closing costs given verbally or in a text, then a different final figure from the title or lender. A scope change on a listing agreement or a buyer representation agreement handled in a conversation.

**The sector fix.** Every estimate sent as a written document with its date and assumptions, every change to terms sent as a written change the client confirms, and a standard "what could move this number" note with the estimate. State real-estate rules on agreements and disclosures vary, so have your counsel set the language. The federal and state rules in the core edition for home sales and contract changes apply where they apply to you.

### Leak 4: Nobody explained what was going on

**What the review sounds like.** "We had no idea where the deal stood." "I had to chase our agent for every update." "The inspection came back and nobody explained what it meant."

**Where it shows.** The 30 to 60 days between a signed contract and closing, when inspection, appraisal, financing and title each have their own timeline and nobody tells the client in one place.

**The sector fix.** A transaction status message at each milestone, in plain language: what happened, what is next, what the client has to do and by when. A weekly check-in message when nothing has changed, because silence reads as trouble.

**Silence in the middle of a closing, from the federal regulator.** The Consumer Financial Protection Bureau's annual report on 2024 mortgage complaints (about 26,100) says consumers "frequently reported that representatives were unresponsive during purchase, refinance, and assumption processing," and some said "lack of communication from companies increased frustration and led to closing delays." The 2025 edition (about 30,400 mortgage complaints) repeats nearly the same sentence. It is a theme, not a count, and it concerns mortgage lenders and servicers, not brokerages. It is nearby evidence for the same pain between contract and close. Source: https://files.consumerfinance.gov/f/documents/cfpb_2025-cr-annual-report_2026-03.pdf

## data

Cross-check the reviews against the systems a brokerage already has. Pull these by office and by agent or team.

- **CRM lead-source and activity timestamps:** time from lead created to first agent contact, by source (portal, website, sign call, referral) and by office. A lead with no activity logged is a lead nobody touched.
- **Call and text logs** from the main line and the office lines: missed and unanswered inbound calls, and time to callback.
- **Showing-request and calendar records,** if agents use a shared showing tool: requests, confirmations, no-shows, reschedules.
- **Transaction-management system milestone dates:** contract date, inspection, appraisal, financing commitment, clear to close, and the client-facing messages sent at each step.
- **Listing and buyer agreement amendments,** and any fee or term change logged after signing.
- **Complaint and escalation log** held by the broker of record or compliance: what clients escalated, to whom, and how long it took to resolve.
- **Agent departures and client reassignments:** a spike in reassignments at one office is a signal.

Compare the offices side by side, normalized per 100 leads or per 100 transactions. Look at the office with the longest lead-to-contact time and ask who owns its queue.

## example

Illustrative example. Invented inputs for a brokerage with 12 offices, to show the arithmetic. It is not a client, an average or a benchmark.

Assume each office gets 120 web and portal inquiries a month. In the worst four offices 60 of them are answered late or never (M). In the other eight offices 15 are. Assume 3% of the leads that are answered promptly become a signed agreement (C), and the brokerage's share of the fee on a closed deal averages $6,000 (J).

- A worst-four office: 60 x 0.03 x $6,000 = $10,800 a month in missed fee income.
- A best-eight office: 15 x 0.03 x $6,000 = $2,700 a month.
- All 12 offices: 4 x $10,800 + 8 x $2,700 = $43,200 + $21,600 = $64,800 a month, or $777,600 a year, as an upper bound.
- The prize: if each worst-four office ran at the best-eight rate, each recovers $8,100 a month, so 4 x $8,100 = $32,400 a month, or $388,800 a year.

Every figure is an assumption. Put your own lead counts, close rate and fee into the worksheet.
