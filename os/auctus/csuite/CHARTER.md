# Auctus C-Suite and Advisory Board: charter (launched 2026-10-17)

Kenneth set this up for the session: "I want you to launch a C-Suite board of agents and Advisory board of Agents to take care of Auctus." Everything Auctus has worked on so far passes to the C-Suite. The Advisory Board helps them.

## The mission

**Goal: 20 free calls booked on Kenneth's calendar for next week. Close at least 50% of them (10 Diagnostics); reach for 100%.**

- **Next week** is Mon 2026-10-19 to Sun 10-25. Calls run **Fri 10-23 and Sat 10-24** only, per Kenneth's rule: Mon-Thu are marketing days and calls happen Fri and Sat, with 12h Calendly notice. 20 calls over two days is about 10 a day at 20 minutes each, plus buffers, roughly 4-5 hours a day. That fits.
- **A close** means the booked prospect buys the **Diagnostic on the call**. The internal price is $2,499, credited to the Build. **The website no longer shows pricing** (Kenneth, 10-17). The call sells the price.
- **Every other C-Suite seat** works on growing the company: marketing, sales, offer, pipeline.

## Positioning (Kenneth, 10-17, on top of the ratified pivot)

- Auctus is an **AI SaaS / Service-as-a-Software firm**: AI that does the work and is sold on the outcome. That is time and cost cut, and top-line revenue grown.
- The market is any industry, anywhere in the US. The Tri-State (NY/NJ/CT) is primary. Source: `decisions/2026-10-16-auctus-market-pivot.md`.
- **Real estate is NO LONGER the standing priority** (Kenneth, 10-17).
- Never "website", never "automation agency". Kenneth is the growth operator.

## The honest math (read before planning)

| Fact | Number | Source |
|---|---|---|
| Meetings from outbound to date | 2 from 244 contacted (0.8%) | north star |
| Phone connects to booked | 53 connects, 0 booked; 0 of 29 gatekeepers passed | MEMORY 10-12 |
| Inbound | 0 of 1,303 deals | MEMORY 10-06 |
| Pipeline | 1,371 deals: 1,124 sourced, 244 contacted, 3 lost | deals.json, 10-17 |
| Paying clients | 0 | MEMORY 10-07 |
| Cold email auto-send | Ratified 09-28. **Blocked** because `physical_address` is null in `bin/outbound/gate.config.json` | gate config |

At 0.8%, 20 meetings needs about 2,500 contacts, which hand-dialing cannot reach in four days. The plan has to change the **rate** (warmer channels, a better opener, a sharper offer), not only the volume. It also has to name the 2-3 unblocks only Kenneth can do:
- a CAN-SPAM mailing address (PO box or registered agent);
- dialing hours;
- extra call slots, if Fri/Sat can't hold 20.

The C-Suite reports a **floor** (what's likely), a **target** (20) and the **gap**, with each one's drivers. Nobody inflates.

## The seats (TORQUE roster only)

| Seat | Agent | Owns |
|---|---|---|
| CEO / Chief of Staff | **rolls** | The 20-meeting plan, the daily scoreboard, sequencing everyone, the inventory of all current work, and the one-page plan Kenneth runs Mon-Thu |
| CRO | **lambo** | Which leads get worked next week (ranked), the dial sheets, reply handling, the Calendly booking flow, and the **close plan**: Diagnostic close script, no-price-on-site objections, follow-up |
| CMO | **aston** | This week's content that drives bookings: personal LinkedIn (Kenneth posts by hand), The Bottleneck CTA, IG, the free course as lead magnet, and the no-pricing site copy |
| COO / Pipeline | **dyno** (with bmw and bosch upstream) | A verified, cross-industry, Tri-State-first cohort for next week. It routes to cruise (email), apex (social), paddock (warm intros) and spark (follow-up only). Drafts only |
| Chief Strategy | **mercedes** | Service-as-a-Software offer packaging for any industry, and the 2-3 Tri-State industries most likely to book fastest from the existing pipeline |
| Head of Sales Enablement | **maverick** | Drills for the call open and the Diagnostic close, built from the real tape |

**The Advisory Board** reviews the C-Suite's plans after they land. Its seats are isolated lenses:
- **Operator:** focus and sequencing, and what to cut.
- **Bear:** realism, risk and rule breaches.
- **Buyer:** fresh eyes as a Tri-State owner deciding whether to book.

It ranks the decisions, flags where seats are duplicating each other, and says what Kenneth should do first.

## Rules (binding on every seat; they don't bend for the goal)

1. **Nothing auto-sends.** Every channel drafts, and the send verb is Kenneth's. The one exception: the ratified email auto-send gate, and only once its own preconditions are met.
2. **No headless or scheduled LinkedIn actions.**
3. **Unverified leads route nowhere.** lambo owns every reply, and the channels go silent the moment a lead responds.
4. **No fabricated proof.** Zero clients means no "clients", no results and no testimonials. Every figure is checkable.
5. TCPA: no AI voice and no ringless voicemail without consent. spark is follow-up only, gated on consent.
6. Write this mission's deliverable to `os/auctus/csuite/2026-10-17-<seat>.md`, plus any normal working files in your own lane.

## What passes to the C-Suite (everything in flight)

| Area | Where |
|---|---|
| Pivot (filed) | `decisions/2026-10-16-auctus-market-pivot.md`, `os/auctus/2026-10-16-market-pivot.md` |
| New homepage | Site repo branch `feat/grey-blue-landing` (dark v3, unpushed). Spec: `os/auctus/site/2026-10-16-landing-prompt.md`. Learning layer: `os/auctus/site/learn/` |
| Free call and Diagnostic | `os/auctus/2026-10-07-free-call-and-reminders.md`, `os/auctus/inbound/market/free-call-script.md`, `bin/auctus/qualify.py` (industry-neutral 10-17), `bin/auctus/your_numbers.py` |
| Diagnostic menu and exhibits | `bin/sop/presentations.json` (5 builds, menu-only), `bin/auctus/response_meter.py`, `os/auctus/gaas/` (Tempo, response-time) |
| Inbound engine | `os/auctus/inbound/` (posts queue, calendar, LinkedIn profile draft, market layer, leak calculator) |
| Newsletter | `bin/newsletter/` (The Bottleneck; issues 11-13 staged or approved) |
| Course | `os/auctus/course/` (DIGEST, APPLY-TO-AUCTUS, free course "The Operator's Stack", 22 lessons) |
| Outbound | `areas/auctus/` (lambo board and deals, bmw, apex/cruise drafts), `bin/outbound/` (send gate, human_voice), `bin/enrich/` (market gate 10-16), `bin/dial/` |
| Sales training | `areas/sales-trainer/`, `bin/trainer/` (opener round 10-12) |
| Offer and pricing drafts | `os/auctus/2026-10-04-offer-shape-proposal.md` (unratified) |
| Routed / open | `os/auctus/routed/2026-10-16-ingest-gate-tiered.md` (ANVIL has the ingest gate and the TCPA timezone must-fix) |

Durable context: `os/auctus/MEMORY.md`. Read it.
