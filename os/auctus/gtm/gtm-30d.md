---
os: auctus
author: aston (consultant mode, for TORQUE)
date: 2026-10-21
window: Thu 2026-10-22 to Fri 2026-11-20
status: proposal, unratified
---

# Auctus 30-day GTM: more conversations, not more leads

## Answer first

**Goal by 11-20:** 10 free calls held, and at least 2 of them buy the Diagnostic (the first-three offer, $1,250). These are the same thresholds as the ratified 10-07 free-call kill check (<2/10 buy, or no-show >30%, by 12-01). We're pulling the test forward. We're not inventing a new one.

**The constraint is conversations, not lead volume.** Auctus has sourced 1,172 leads and had 4 meetings ever. The tape shows 2 meetings from 244 contacted, 0 of 53 phone connects booked, and 0 of 29 gatekeepers passed (CRO 10-17). Adding leads multiplies a near-zero rate. The plan moves hours toward the touches that have ever produced a meeting, which are owner-direct reach and warm paths, and it makes every touch end in two dated slots.

**Time budget:** outreach still runs about 3.25 h/day Mon-Thu, which is the operator advisory's ceiling (10-17), but it now lives in the mornings and in the gaps between calls. Calls land on weekday afternoons: Calendly takes bookings Mon–Fri 12–5pm and Sat 3–5pm ET. Kenneth 2026-11-13: "calls can land on weekday afternoons", so the Mon–Thu marketing-only block is gone. A booked call always beats an outreach block. Sunday is for logging, 20 minutes.

## Before Friday 10-23 (Kenneth only, about 45 min)

1. **Create the Calendly free-call event, then point `bin/auctus/booking.py` BOOK_BASE at it.** Every booking link still lands on a page titled "Consulting Appointment" (MEMORY 10-17). That's a broken promise at the moment of booking.
2. **Push `feat/grey-blue-landing`, or decide not to.** Production still shows $2,499, "NJ and NY only," and no /course or /tuesday-test (see positioning.md §6). Until it ships, only one-third of the free bar would be live.
3. **Log every dial the same day.** log.csv holds 1 call event in 1,429 rows (MEMORY 10-17). Without that log, no channel in this plan can be scored.

## Channel plan

Volumes assume 17 outreach days (Mon-Thu, 10-22 to 11-19). "Booked" means a free call is on the calendar.

| Channel | Daily | Hours/wk | 30-day volume | Expected booked | Basis |
|---|---|---|---|---|---|
| **Phone, owner-direct** | ~37 dials (1.5 h at 25/h) | 6 | ~630 dials | **2-6** | Benchmarks: 1 meeting per 142 dials (Abstrakt, 6.22M dials) to 1 per 370 (Belkins, 175k) gives 1.7-4.4. Owner-direct upside: 6/27 brokerage dials reached a non-gatekeeper (22%, internal, n=27). That gives ~139 conversations × 4.6-15.3% (Belkins / Abstrakt) = 6-21, so the high end needs the 22% to hold. Floor: 0/53 connects booked on our tape, under the old ask. 25 dials/h is an assumption (CSO). |
| **LinkedIn by hand** | 25 invites + follow-ups on accepts | 3 | ~425 invites | **1-6** | Acceptance 26.4% (Belkins, 20M requests) to 28.5% (Expandi 2026, 13.2M) gives ~110-120 accepts. Replies per request: 3.0% (Expandi avg) to 9.36% (Belkins, with note) gives 13-40 replies. Reply-to-booked at 10-20% is an **assumption**. Trimmed because owner-run P&C/HVAC owners are likely less active on LinkedIn (**assumption**). |
| **Warm network** | 2 personal asks | 1.25 | ~30 asks | **1-3** | Kenneth-opened LinkedIn threads replied 89/213 (42%), but that's the S&T lane, self-selected and mixed with relationship (internal). Intros from replies (1-4) and the booking rate on intros are an **assumption**. |
| **Email, cold, 10/day** | 10 sends via the gate, `--live` by Kenneth | 1 | ~170 sends | **0-2** | Reply rate 0.45% (Belkins, excludes auto-replies) to 3.43% (Instantly 2026) gives 1-6 replies. A third of replies booking is an **assumption**. The domain went live 10-20 (7 sent, SPF/DKIM/DMARC set), so the cap holds until the 10-29 review. Queue is 111 send-ready, plus 3 aborts that go first. Cruise needs ~60 more drafts by week 3. |
| **Founder content** | 3 posts/wk on personal LinkedIn | 1 | ~13 posts | **0-1** | Internal: 17 Auctus posts lifetime, 0 replies, 0/1,303 deals inbound. Personal LinkedIn has never posted. Its real job here is credibility for people who check his profile after an invite or a call, not lead gen. |
| **Events** | 1 h in week 1 to find one | 0.25 | 0-1 event | **0-1** | No in-ICP event in the window was verified 10-21. Big I NJ's conference was 10-18 to 10-20. PIA NJ, PHCC-NJ, ACCA-NJ and the NJ Realtor boards show nothing in November. The NYAMB 10-27 mixer is mortgage, which the CSO killed. Attend only if it's in-ICP and costs ≤$300. |
| **Total** | | ~12.5 + logging | | **4-19** | Planning centre ~8 (**assumption**). The goal of 10 held needs ~13 booked at a 20-30% no-show, which is the top half of the range. |

**What the Loom video does here:** it isn't a channel. It's a second touch inside LinkedIn and email, after an accept or a reply (see loom-personal-template.md). Budget about 2 videos/day, which falls inside LinkedIn's 3 h/wk.

## The weekly rhythm

| Day | Block |
|---|---|
| Mon-Thu, AM | **Phone 1.5 h** (owner-direct only, no switchboards). Every pickup ends with two named slots inside the Calendly window, at least 12h out ("tomorrow at 1 or Thursday at 3?"). Log within the hour. |
| Mon-Thu, late morning | **LinkedIn 45 min.** 25 invites from the apex send order, then follow-ups on yesterday's accepts, then 1-2 Looms. Tick the box in the send order (it's unmeasured today, MEMORY 10-21). |
| Mon-Thu, PM (in the gaps between booked calls) | **Email 15 min** (review the 10, run `--live`, reconcile against Gmail Sent). **Warm 20 min** (2 asks). **Content 15 min** on Mon/Tue/Thu (post the queued draft and run `inbound.py posted`). |
| Mon–Fri 12–5pm, Sat 3–5pm ET | **Booked calls, which take priority over any block above.** Lead with the free-call script. Say the price straight if asked. Book the Diagnostic start before hanging up. Same-day recap email. |
| Sun | 20 min: `inbound.py learn`, lambo board, and next week's dial sheet. |

## The warm ask, done right

Auctus has no clients to ask for a referral (MEMORY 10-07). So the ask is never "do you need this?" It's **"who do you know who owns a small brokerage, insurance agency or HVAC shop?"**

- **Who to ask:** family and family friends who own businesses, Seton Hall faculty and Stillman entrepreneurship contacts, the WOW Brand team, and the banker contact from Acquisition Network.
- **How:** text or in person. Three lines. One name per ask.
- **What to offer:** say the first-three price out loud, because a warm intro deserves the real offer.
- **Routing:** extro owns the 1:1 drafts, and lambo logs each intro.

## Messages per channel (pointers, not new copy)

- **Phone:** the free-call script (`os/auctus/inbound/market/free-call-script.md`) and the opener-round drills (`areas/sales-trainer/library/drills/opener-round.json`).
- **Email:** the `areas/auctus/cruise/2026-10-20-w43-*` outboxes, which are already human_voice-checked. Keep them short and plain (MEMORY: an AI founder called the hooky versions slop).
- **LinkedIn:** the apex drafts and dossiers. The "we sell it on the outcome" line was removed 10-20, and it must not come back.
- **Content:** the queued Bottleneck posts (`os/auctus/inbound/queue.jsonl`).
- **Every channel:** use the positioning line and the five claim-safe lines (positioning.md §5). Never "#1," never "AI agency."

## Checkpoints and cuts

**Wed 10-28 (week 1)**
- Are dials being logged? Is the free-call event live?
- If dials are under 100, the phone numbers in this plan are fiction. Re-plan on actual hours.

**Wed 11-04 (day 14, about half the volume spent)**
- Any channel with **0 conversations** after half its volume loses its hours to phone or LinkedIn, whichever has more booked per hour.
- Email is judged on replies, not bookings (n is small).

**Thu 11-12**
- Held calls count. If fewer than 4 are held, stop adding fresh leads. Re-touch every warm "call me later" from the tape with two dated slots. Six brokerage owners said "call back later" and were never given a time (CSO 10-17).

**Fri 11-20**
- Score the result against the goal: 10 held, 2 bought.
- Hand the numbers to the 12-01 kill check.

## Not in the plan (and why)

- **Paid ads.** There's no conversion data on any page version (site learning layer 10-16), so spend would buy noise.
- **LinkedIn automation of any kind.** It's a hard rule, and it's the best opener channel to lose (10-20 refusal).
- **IG keyword-DM bots.** IG is a builder-audience pattern (0/8 buyer firms use them, spotter 10-07), and no IG token is set. The 12 shortlisted reels can still go up by hand at no cost, but expect 0 bookings from them (**assumption**).
- **Launching the course as a lead magnet.** It isn't recorded and /course 404s. It can wait for the branch push and week 3.
- **More sourcing.** 1,172 sourced versus 4 meetings says the leads aren't the problem.
- **Discounting past the first-three offer.** There have been 0 price objections in 53 connects (MEMORY 10-12).

## Sources

Accessed 2026-10-21.
1. Belkins, B2B cold calling statistics 2026. https://belkins.io/blog/cold-calling-benchmarks (vendor, via CSO 10-17).
2. Abstrakt, State of Outbound Lead Generation. https://www.abstraktmg.com/state-of-outbound-lead-generation/ (vendor, via CSO 10-17).
3. Instantly, cold email benchmarks 2026: 3.43% average reply, 2025 sends. https://instantly.ai/blog/ai-sales-agent-benchmarks-2026-the-complete-performance-report/ (vendor). Belkins' 0.45% (excludes auto-replies) is as reported in the same search set. Benchmarks vary up to 7.6x by method (EmailBison).
4. Expandi, LinkedIn acceptance rate 2026: 28.5%, 3.0% note reply. https://expandi.io/blog/linkedin-acceptance-rate/ (vendor).
5. Belkins LinkedIn study, 20M+ requests: 26.42% / 26.37% acceptance, 9.36% / 5.44% reply, as reported via https://www.salesrobot.co/blogs/linkedin-connection-acceptance-rate (vendor, secondary).
6. Big I NJ events. https://www.independentagent.com/new-jersey/ ; PIA NJ events https://pia.org/category/events/NJ ; NJ ACCA summit https://www.neifund.org/event/nj-acca-statewide-hvac-summit/ (no November 2026 date found).
7. Internal: `os/auctus/MEMORY.md`, `os/auctus/csuite/2026-10-17-cso.md`, `os/auctus/csuite/2026-10-17-cro.md`, `os/auctus/csuite/advisory/2026-10-17-operator.md`, `areas/auctus/lambo/log.csv` (10-20 sends), connect-path memory (89/213).
