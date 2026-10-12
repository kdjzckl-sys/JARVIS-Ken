# Pre-call page and the first 24 hours after a yes

**Status:** DRAFT. Nothing here sends or posts. Calendly, the site repo and the portal are all outside TORQUE's walls, so every step marked **[Kenneth]** is your click.
**Lane:** lambo (show rate and the reply side). Routed from the IG saves sweep, item 4 (`inbox/routed/2026-10-12-ig-saves-torque.md`).
**Prompted by:** @preston.chambers1 (pre-call page SOP), @fitzscales and @ethanleblanc___ (the first 24 hours after a yes). Captions only. Nothing below is copied from their videos, which nobody has watched.

## Why this matters now

- Free calls run Friday and Saturday only, booked up to 14 days out with 12 hours' minimum notice. A booking can sit for two weeks before the call happens. The pre-call page is the only thing the prospect sees during that gap, apart from Calendly's two reminders.
- The free-call decision ratified on 2026-10-07 dies if **no-shows run above 30% after 10 calls**, or if **fewer than 2 of 10 held calls buy the Diagnostic** (kill check 2026-12-01).
- Until today the no-show half of that check couldn't be measured: `inbound.py` recorded that a call was booked, never whether it happened. **Fixed 2026-10-12:** `python os/auctus/inbound/inbound.py update --firm "<firm>" --held yes|no` after each call date. `learn` now prints booked / held / no-show and the no-show rate, and reports "insufficient" until 10 calls are resolved.

---

## Part 1: The pre-call page

### Where it goes [Kenneth]

1. Site repo: add a page at `/booked` with the copy below. It can ride in the next site patch (`os/auctus/inbound/site-patch/make_patch.py`) on your yes.
2. Calendly, event "Where AI fits: 20 min", Booking page options, Confirmation page: **Redirect to an external site**, `https://auctussystemsops.com/booked`.
3. **Leave "pass event details to the redirected page" OFF.** It puts the invitee's name and email in the URL, and Vercel analytics logs query strings. The page doesn't need them.
4. Until `/booked` exists, keep Calendly's default confirmation page. Nothing breaks in the meantime.

### Page copy (in your voice; no client claims, because there are no clients yet)

> **You're booked.**
>
> You're on my calendar. Here's what the 20 minutes are for, so neither of us wastes them.
>
> **What we'll do**
> You walk me through the one workflow you named when you booked. I'll ask how many hours it takes each week, who does it, and where it breaks.
> Then I'll tell you whether AI actually fits it. Sometimes it doesn't, and I'll say so.
> If it fits, I'll explain the Diagnostic: one week, $2,500, credited in full to the build. If it doesn't, we're done in 20 minutes and you owe nothing.
>
> **What helps**
> Have the workflow open as it actually runs today: the spreadsheet, the inbox, the checklist. Messy is fine. The messy version is the useful one.
> If someone else on your team does the work day to day, bring them.
>
> **Who you're talking to**
> Kenneth Lionel. I run Auctus, and I'm the person who would build it.
>
> **Need a different time?** Use the reschedule link in your confirmation email. Moving the call is better than missing it.
>
> *While you wait (optional, five minutes):* [one insights piece or Bottleneck issue matched to their vertical; default `/insights/response-time`]

*Why each block is there:* the agenda turns "a sales call" into a working session. "Sometimes it doesn't" matches the line already on the site, so the free call doesn't feel like a trap. "Bring the person who does the work" puts a second person on the calendar, which is a second reason not to skip it. The reschedule line turns a no-show into a move.

---

## Part 2: The first 24 hours after a yes

A "yes" means they said yes to the Diagnostic on the free call. The portal already holds the machinery (in-house ESIGN with you signing first, live Stripe Checkout, the welcome doc, Timeline). What was missing is the order of operations, and paperwork for the Diagnostic itself: **none of the 10 portal templates mentions the Diagnostic.** The SOW template assumes an implementation fee plus a monthly retainer. A fill sheet is below.

### Hour 0, on the call (you, out loud)

> "Good. Here's what happens next. Within the hour you'll get one email from me with a link to your portal. In it is the agreement, the scope for the week, and the invoice. Before we hang up, let's put the kickoff on the calendar. Does [day] at [time] work?"

Book the kickoff **on the call**, with a named slot. A kickoff left for "I'll send some times" is the same fold the trainer drills against.

### Hours 0 to 1: portal setup [Kenneth, `/admin`]

1. Create the client: `npm run sync:jarvis` once the deal is `stage: won` in deals.json, or by hand in `/admin`.
2. Load the MSA and the Diagnostic SOW (fill sheet below). You sign first; those bytes are what they sign.
3. **Data classification: scope the Diagnostic to non-personal business records.** Observe the workflow by screen-share and don't take consumer records. If that holds, Section 9 needs no DPA or GLBA addendum, and the first-24-hour signing stack stays at two documents instead of four. This is a recommendation for you to check against MSA §10.5, not legal advice.
4. Create the $2,500 invoice (Stripe is live).
5. Fill the welcome doc. **Stale line in the template:** it says the sign-in link is "good for twenty minutes"; you raised it to 24 hours on 2026-08-24. Fix it in `auctus-portal/templates/06-welcome-document.txt`.
6. Put the kickoff and the day-7 readout on the Timeline.
7. Mint the magic link (24-hour lifetime).

### Hour 1: Email 1 (you send it, from your own mailbox)

The portal can't email clients itself: Resend has no verified sending domain and falls back to an address that only delivers to you. So the hand-over is your email, and the "request a new link" button won't reach them either. The draft says so.

> **Subject:** Your Auctus portal
>
> [First name],
>
> Thanks for today. Your portal is ready: [link]. The link works for 24 hours. If it runs out, reply here and I'll send a new one.
>
> Two things in there need you: the agreement and the invoice. The welcome doc in the same place has the week laid out day by day.
>
> Kickoff is [day] at [time]. Bring the last month of [the workflow] exactly as it lives today. Don't clean it up.
>
> Kenneth

### Hour 24, only if it isn't signed or paid (check `/admin`)

One nudge. Lambo owns this thread; nothing goes out automatically. Send it as a reply in the same thread, so there's no new subject line to write.

> [First name], checking the link worked. If anything in the agreement needs changing, tell me which part and we'll fix it before kickoff on [day].
>
> Kenneth

If it's signed and paid, send nothing. The welcome doc already covers the week, and a "received!" email is noise.

---

**Voice check (2026-10-12):** both emails pass `bin/outbound/human_voice.py check_voice`, with zero slop-lexicon hits. The page copy has zero slop hits; its only flag is the 120-word cap, which is a cold-email rule and doesn't apply to a web page.

## Diagnostic SOW fill sheet (for `03-statement-of-work.txt`)

Draft values. The site's own description is the scope: *"One week, fixed fee, credited to the build. I map where your revenue actually comes from and where it dies (pipeline, conversion, operations) and hand back an executable blueprint with the upside quantified."*

| Field | Draft value |
|---|---|
| SOW title | Diagnostic: [workflow] |
| OUTCOME_SENTENCE | Client knows, in hours and dollars, where [workflow] loses time or revenue today, and which fixes are worth building, in what order. |
| BASELINE_METRIC | [hours per week on the workflow, as Client stated on the free call] (Client estimate) |
| TARGET_METRIC | A ranked blueprint with the upside of each fix quantified, delivered by day 7 |
| MEASUREMENT_METHOD | Observation of the workflow during Discovery, plus Client's own records for the last 30 days |
| D1 Workflow map | The workflow as it actually runs, step by step, with the owner, tool and hours at each step. *Accepted when:* Client Lead confirms it matches how the work is done, or names the steps that differ. *Day 3.* |
| D2 Upside model | Each candidate fix, with hours or dollars recovered per month, cost to build, and every assumption shown. *Accepted when:* every figure traces to a Client record or a stated assumption. *Day 6.* |
| D3 Blueprint and readout | A ranked build plan with scope and price for the first build, walked through on a 45-minute call. *Accepted when:* delivered in the portal and walked through live. *Day 7.* |
| ONGOING_SERVICES / MONTHLY_FEE / INITIAL_TERM | None. One-time engagement. Strike Section 4. |
| OUT_OF_SCOPE | Building or installing any system; changes to Client's software; any workflow other than [workflow]. |
| Phases | Kickoff (day 1) · Discovery (days 1 to 3) · Build becomes **Analysis** (days 3 to 6) · Pilot: N/A · Handover becomes **Readout** (day 7) |
| SYSTEM_1 | [the system the workflow lives in]: view access, or screen-share only if Client prefers |
| DEPENDENCY_1 | The last 30 days of [workflow] in whatever form it exists, by kickoff |
| DEPENDENCY_2 | 90 minutes with [the person who does the work], by day 2 |
| DEPENDENCY_3 | Answers to follow-up questions within 1 business day |
| IMPLEMENTATION_FEE | $2,500 fixed, due on signature, credited in full against the first Build SOW |
| Data classification | Client business records (non-personal): Y. Everything else: N. |

**Open, and yours to decide:** the site says "credited to the build" with no time limit. A credit that never expires is a standing liability on the books. A window (60 or 90 days) is normal. TORQUE isn't picking the number.

## Portal hygiene [Kenneth]

- **Stanton is lost (2026-10-07), but as of 2026-08-24 his $3,000 invoice was payable against live Stripe.** Void or archive that client so a live payment link isn't sitting on a dead deal.
- The `live-check-2026-08-24` client with a $1 invoice was supposed to be deleted once the live check passed.
