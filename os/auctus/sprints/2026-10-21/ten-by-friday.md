# 10 booked by Friday 10-23: the plan and the honest math

TORQUE, Wed 2026-10-21, 21:30 ET. A booking counts only if it's on the calendar by end of Friday **and** scores 3+ of 6 on qualification. The call itself can land Fri, Sat or next week.

## Where we are (measured, not quoted)

- **Booked this week: 0.** The two deals at stage `meeting` (BHS Hoboken, EFK) are August/September conversations that were reopened on 10-19, not new bookings. Calendly's API returns 401, so a booking that came straight through the link wouldn't show up here. Check the Calendly app.
- **Email:** 7 sent ever (10-20), 0 replies logged. The reply reader hasn't run since then. Cap is 10/day (UTC), on a domain that only went live with DMARC on 10-20.
- **LinkedIn:** JARVIS says 24 invites were hand-sent 10-20. There are 0 invite rows in the log and 0 ticked boxes in the send order, so acceptances can't be measured.
- **The "250 warm leads"** are 250 *contacted* leads. Only **11** show a two-way exchange in the record (tier A, `areas/auctus/lambo/warm-250/summary.md`). Another 96 are tier B (a gatekeeper gave a name or time, a callback, or a verified phone), 124 are tier C (touched, no signal), and 19 are tier X (do not contact).

## Yield by lane, Thu-Fri

| Lane | Volume (Kenneth's verb) | Expected bookings | Basis |
|---|---|---|---|
| Phone, call block | ~100 dials over Thu+Fri, 2.5 h/day | **1-4** | Tape: owner pickup ~6/27 in brokerage, 0/29 GK passes, 0 bookings from 53 "connects" under the old script. The two-slot ask is new and unproven, so the upper end is an assumption |
| A-tier + BHS/EFK re-contact | 13 calls, first thing Thu | **1-3** | Prior conversations; 4 meetings ever came from this kind of lead |
| Network ask (texts tonight) | 30 personal texts | **1-3** | Assumption, no data yet. Usually the highest-converting lane for a founder with zero clients |
| Email | 10 Thu + 10 Fri (UTC cap) | **0-1** | 0/7 so far, 0/66 historic cold. Too slow to land a booking in 48 h |
| LinkedIn | invites already out + 25/day | **0-1** | Accept latency is 1-5 days, so most of this lands next week |
| **Total** | | **3-12, midpoint ~6** | 10 needs nearly every lane to come in at its top end |

My forecast is about 6, not 10. The gap is your phone hours and the network texts, not more drafting. Every draft the system can produce already exists.

## The schedule (each step is your verb)

**Tonight (Wed), 30 min**
1. Send the network texts: `os/auctus/sprints/2026-10-21/network-ask.md` (30 people, one at a time).
2. Open the Calendly app and look for bookings. Then create the free 20-min event with the 3 required questions and regenerate the API token so I can see bookings from here.
3. Email batch (PowerShell, from the JARVIS folder). Read replies first, then send:
   ```
   $env:AUCTUS_ALLOW_SEND="1"
   python bin/outbound/auctus_autosend.py replies --live
   python bin/outbound/auctus_autosend.py run --outbox areas/auctus/cruise/2026-10-20-w43-followup/outbox.json --live
   ```
   The cap is per UTC day, and it's already 10-22 UTC, so this batch uses Thursday's 10.

**Thu 10-22**
- 9:30-11:30 ET: the 11 A-tier rows plus BHS (ask for Maria) and EFK (Randy Morales), then B-tier. List: `areas/auctus/lambo/warm-250/call-block.md`.
- 12:00: send the LinkedIn invites for the day and **tick the boxes** in `areas/auctus/apex/2026-10-19-send-order.md`. DM anyone who accepted.
- 1:30-4:00 ET: keep working the call block.
- Evening: reply to anything that came back (lambo drafts, you send). Fri email batch after 8 pm ET.

**Fri 10-23**
- 9:30-11:30 ET: call block rows you haven't reached. Re-dial anyone whose gatekeeper gave a time.
- Log every booking right away: `python os/auctus/inbound/inbound.py log --channel outbound-phone --firm "<firm>" --call yes --qualified yes --how "score 5/6, <workflow>"`. Use channel `network`, `outbound-email` or `outbound-linkedin` as fits.
- 5:00 pm: count. Booked with a 3+ score is the number. Everything else is noise.

## What I can't do (the rules, not effort)

I can't dial, can't send a LinkedIn invite or comment (account risk, and there's no API), and can't send email without your `--live` run. Everything up to the send verb is done or in this folder.
