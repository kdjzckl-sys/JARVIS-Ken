---
name: Bryce Dolan
network: s-and-t
crm: st
entry: warm
tier: ""
tier_basis: "UNVERIFIED: his signature says only 'FICC Sales', no title. Jordan Cila calls himself Bryce's manager, so Bryce sits under the FI sales head. Fill seniority from the call."
role: "FICC Sales @ Citadel Securities (signature, 2026-11-20)"
firm: Citadel Securities
how_met: mutual
status: warm
first_touch: 2026-11-20
first_touch_note: "Inbound. Bryce emailed Kenneth first on 2026-11-20 as Jordan Cila's intro, so there is no outbound first touch yet. Kenneth's reply will be the first touch."
last_touch: 2026-11-20
next_touch: 2026-11-20
email: bryce.dolan@citadelsecurities.com
email_status: verified
email_source: "Bryce's own email to Kenneth's SHU inbox, Fri 2026-11-20 1:14 PM ET (From line and signature)."
email_verified: 2026-11-20
phone: "+1 347-686-8830 (office, from his signature)"
office: "425 Park Avenue, New York, NY 10022"
linkedin: ""
channel: email
blocked_by: ""
first_touch_mailbox: outlook
referred_by: jordan-cila
---

# Bryce Dolan

## What we know

- FICC Sales at Citadel Securities, 425 Park Ave, NY. Title and seniority are not stated.
- Jordan Cila is his manager. Bryce is the first of the two colleague intros Jordan offered on the 11-12 call (see jordan-cila.md).
- The 11-20 email cc'd Maggie Ajello (Jordan's scheduler, see jordan-cila.md), Dylan Ankersen and Isabella McClary, all at Citadel Securities. Dylan's and Isabella's roles are unknown. Dylan may be the second intro, but that is unconfirmed — WebSearched both names (plain + "Citadel Securities" + `site:linkedin.com`) on 2026-11-20 and found zero public hits for either; a cc on an internal email confirms they work there but not their seat, so neither clears the five-field gate and neither enters `contacts/`. Resolving which of the two (if either) is "intro #2" needs Kenneth's own read of the thread or the call itself, not more public search.

## Touchpoints

- 2026-11-21 19:50 ET (Kenneth's word, in the OUTCRY seat): "I have a call with some people on his team and himself after thanksgiving break." So the week-of-11-30 call is a group call with Jordan and his team, not a 1:1 with Bryce. The slot is not yet confirmed in the mailbox or calendar.

- 2026-11-20 13:23 ET - **Availability reply SENT** by Kenneth from SHU (reply all to "CitSec Chat": To Bryce, cc Dylan Ankersen, Maggie Ajello, Isabella McClary; confirmed in SHU Sent Items by OUTCRY 2026-11-21). It offers Mon 11/30 after 3:30 PM, Tue 12/1 3:30-4:45 PM, Thu 12/3 after 3:30 PM, Fri 12/4 after 12:30 PM ET, "If none of those work, send over a couple of times and I'll make it work." Signed "Seton Hall University | B.S. Mathematical Finance, Class of 2029". This is the first touch (logged via `bin/network/mark_sent.py --date 2026-11-20 --mailbox outlook`). Maggie's out-of-office came back (back Mon 11-23), so a booking likely lands after Thanksgiving week starts. No reply from Bryce or Maggie as of 2026-11-21 19:40 ET (re-swept). SHU Outlook calendar 11-18..12-06 holds only the 11-20 Jordan call, so nothing there conflicts with the offered windows (classes and the Wed 12/2 Nasdaq event are not on that calendar).
- 2026-11-20 13:14 ET: **Bryce emailed Kenneth** (subject "CitSec Chat", to Kenneth's SHU address, cc Dylan Ankersen, Maggie Ajello, Isabella McClary): "My manager Jordan Cila mentioned you reached out, looking to connect. Would love to hop on a phone call or zoom sometime soon. Perhaps we aim for the week after Thanksgiving? Let me know your availability the week of Nov 30th."
- 2026-11-20: Reply drafted in chat for Kenneth to paste (reply all). It offers Mon 11/30 after 3:30 PM, Tue 12/1 3:30 to 4:45 PM, Thu 12/3 after 3:30 PM and Fri 12/4 after 12:30 PM ET, by phone or Zoom. The times avoid his classes and the Wed 12/2 Nasdaq event but were NOT checked against his calendar. NOT SENT as of logging.
- 2026-11-20 (goal-run): Tried to close the "NOT checked against his calendar" gap directly — queried `calendar_accounts`. All 7 configured accounts (google-personal, google-business, school-outlook, ics-school, ics-personal, ics-business, ics-calendly) show `never_authorized: true`; none has a token. No calendar check is possible from this seat today. The proposed Mon 11/30 / Tue 12/1 / Thu 12/3 / Fri 12/4 windows remain unverified against any real calendar — **Kenneth's own action**: either authorize one account (`node get-token.mjs ...` per `config/calendar-accounts.json`) or eyeball his own calendar before pasting the reply. Not a sourcing or drafting gap.

## Next

- DONE 2026-11-20 13:23 ET: availability reply sent and logged (first_touch 2026-11-20). When Bryce or Maggie books a slot: `py -3 bin/network/mark_reply.py bryce-dolan --date <day> --booked`.
- Once a time is booked: a call card in os/career/calls/, and a same-day thank-you after the call.
- Jordan is on the call too (Kenneth, 11-21), so no separate "the intro landed" note goes to him. After the call, one thank-you to the group that cites one thing each person said.
