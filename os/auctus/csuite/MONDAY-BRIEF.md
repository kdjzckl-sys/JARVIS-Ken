# Auctus week 43: the one plan (Mon 10-19 to Sat 10-24)

This merges the C-Suite and the Advisory Board, launched 2026-10-17. Sources are in `os/auctus/csuite/` (six seat briefs plus `advisory/`). Nothing sends without Kenneth.

## The honest number

- **Target:** 20 booked free calls on Fri 10-23 / Sat 10-24, closing at least 50%.
- **Forecast** from the one plan: about **14 at target effort, 3 at floor** (the Operator). The Bear's view is 3 booked (range 0-7) and 0-1 closed; 20 booked is under 5%.
- **Biggest lever:** dial owners' direct lines at firms under 5 staff, not switchboards. Gatekeepers have let 0 of 29 calls through.

## Before Monday 07:30 (Kenneth only, in order)

1. **Set dialing hours.** The plan assumes about 3.25 h/day; lambo's windows are 09:30-11:30 and 13:30-16:00 ET.
2. **Set up the Calendly free-call event.** The live link currently opens "Consulting Appointment".
   - Settings: 20 minutes, Fri and Sat only, 12-hour notice, about 20 slots, required question "What made you book?".
   - If the event gets a new link, tell TORQUE so the queued post links get regenerated.
3. **Decide whether real estate goes on the phone this week.** The CSO and the Operator recommend **yes, phone only**: brokerage owners are the only segment that picks up (6 of 27 dials), and it produced 3 of the 4 meetings ever. This is Kenneth's call.
4. **Write down 25 names from your own network.** It's the best bookings-per-hour activity in the plan.
5. **Publish the site branch by Monday night.** Tuesday's post links to `/tuesday-test`, which only exists on the branch.
   ```
   cd "C:\Users\lionelke\Downloads\Auctus Website New"; git checkout main; git merge --ff-only feat/grey-blue-landing; git push origin main
   ```
   The site repo has to be back on `main` afterwards for Tuesday's newsletter ship. That merge leaves it on `main`.
6. **Email unblock, partial.** Publish a DMARC record (start at `p=none`) and sign in to the `kenneth-auctus` sending profile.
   - **Do not set `physical_address` yet.** It's the last thing holding auto-send off until ANVIL fixes the cockpit's email-evidence check.

## The week (about 3.25 h/day)

| Day | Block | What | Where it lives |
|---|---|---|---|
| Mon | 50 min | Network ask: personal texts or DMs to the 25 names | You |
| Mon | 2 h | **Warm re-contacts, first:** 35 rows (6 DM conversations, 23 open gatekeeper hand-offs, 6 callback asks) | `areas/auctus/lambo/dial-sheet-2026-10-19.csv` |
| Tue-Thu | 2.5 h/day | Owner-direct cold dials, in sheet order. Log **every** dial in `/dial` | Same CSV |
| Mon-Thu | 15 min before each block | Opener round. Gatekeeper fix: trade your number for her schedule | `/reps drill`, `areas/sales-trainer/library/drills/` |
| Mon-Thu | 25/day, 3 sittings | LinkedIn invites by hand, then a DM on accept. Week cap: 100 total, including OUTCRY's | `areas/auctus/apex/2026-10-19-send-order.md` |
| Mon-Thu | 10 min | One personal LinkedIn post a day (Mon free calls, Tue Tuesday Test, Wed "The 12%", Thu vendor checklist) | `os/auctus/inbound/posts/` + `queue.jsonl` |
| Mon-Thu | when unblocked | Cold email, 10/day max (37 drafted, gate-checked) | `areas/auctus/cruise/2026-10-17-csuite-w43-first-touch/` |
| Thu 21:00 | | Last booking for Friday (12-hour notice) | |
| Fri | 15 min | Price and objection drill before the first call | Close card `diagnostic-close.json` |
| Fri/Sat | calls | Free call, then the Diagnostic on the call | Close plan below |

## On every call

- **Before the call:** within 12 hours of the booking, have a sourced one-page sheet of the prospect's numbers (`bin/auctus/your_numbers.py`).
- **Price:** if they ask, answer straight: $2,499, credited to the build. Otherwise give it once at about minute 15, after they confirm their own number. Then stop and offer two dated kickoff slots.
- **"You have no clients":** "You'd be one of the first, and I won't pretend otherwise." Show the day-3 map on a made-up business. Offer **50% off for the first three clients** ($1,250 instead of $2,499; Kenneth 10-18, replaces the day-7 refund).
- **Capacity:** about 1 Diagnostic of delivery a week. Sell staggered kickoffs at two a week max, and don't discount.
- **Closed** means signed or paid. Have the Diagnostic agreement and invoice ready in the portal before Friday. Stripe couldn't be checked; its connector is down.

## Tripwires

- **Tue 21:00:** fewer than 10 owner conversations or fewer than 60 logged dials → Wed and Thu move to warm re-contacts and network asks. Zero dials logged → re-forecast to under 3.
- **Thu noon:** under 5 booked → protect call quality and skip the evening close reps. 8 or more booked → confirm the call grid and kickoff slots.
- **Any non-Tri-State number on a dial sheet → halt.** ANVIL's fix to make the dialer use each callee's own timezone (TCPA calling hours) isn't in yet.

## Stop this week

Course recording, IG reels, the real-estate posts 01-06 and the mortgage post, new tools and research, sourcing beyond 60 leads, and the cockpit's **"Run Dyno"** button.

## Open, owned elsewhere

- **ANVIL (forge), building in the cockpit:**
  - the ingest gate becomes a tiered US gate;
  - the dialer uses each callee's own timezone (TCPA calling hours);
  - the outbound-engine email and phone evidence checks.
- **dyno bug:** the "fresh lead" check keys on lead id, not on the person or LinkedIn URL. Apex found 25 duplicates and superseded them. Fix the cohort script next week (TORQUE lane).
- **OUTCRY:** 15 trading-firm leads held, plus MidCap Advisors and OnePoint BFG held from LinkedIn.
- **Young America Capital:** they asked for an intern-program email. That one is Kenneth's, not cold outreach.
