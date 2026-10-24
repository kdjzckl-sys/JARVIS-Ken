# Booking, close and follow-up drafts (week of 2026-10-19)

lambo, CRO seat. **Drafts only. Kenneth sends every one of these from his own mailbox. Nothing here auto-sends.**
Fill the [brackets] from the call. Never fill one with a number the prospect didn't say.

Booking link for every outbound booking this week (BOOK_BASE from `bin/auctus/booking.py`, outbound UTM so the booking traces back to the dial sheet):

`https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=outbound&utm_medium=phone&utm_campaign=dial-2026-w43`

For an email reply, swap `utm_medium=phone` for `utm_medium=email`. For a LinkedIn reply, use `utm_medium=linkedin`.

---

## B1. Confirmation after you booked them live on the call (send within 5 minutes)

Calendly sends the calendar invite and its two native reminders (24h and 1h). This is the human note that goes with it. Cut "from the truck" for desk-based firms. Field trades (HVAC, contractors) book from the job, so never ask them to have a spreadsheet open.

> **Subject:** [Friday at 2pm]
>
> [First name],
>
> Good talking just now. You're on my calendar for [Friday 10/23] at [2:00 PM ET], 20 minutes. The invite comes separately from Calendly.
>
> No prep needed. Rough numbers on [the workflow they named] are plenty, and you can take it from the truck.
>
> If the time stops working, use the reschedule link in the invite. Moving it beats missing it.
>
> Kenneth

## B2. Link version (they want to pick the time themselves)

> **Subject:** the 20 minutes we talked about
>
> [First name],
>
> Here's the link: [booking link above]. Friday and Saturday are the open days, so pick whatever fits.
>
> You mentioned [workflow]. That's what we'll go through.
>
> Kenneth

Check Calendly at the end of the same day. No booking by then: one call the next dial day, using the slot language ("I've got Friday at 10 or Saturday at 11"), never "did you get a chance".

## B3. Reply to an email or LinkedIn "sure, tell me more"

> (reply in their thread, keep their subject line)
>
> [First name],
>
> Easiest is 20 minutes on a call. You tell me how [workflow / the thing they mentioned] runs today and I'll tell you honestly whether AI fits it. Sometimes it doesn't.
>
> I've got Friday [10/23] at [10:00] or Saturday [10/24] at [11:00]. Or grab any open slot here: [booking link].
>
> Kenneth

---

## F. "Let me think about it" follow-up sequence (four touches, then stop)

Start it only when the call ended without a yes AND without a no. Each step is a draft lambo prepares; Kenneth sends. If they reply at any step, the sequence stops and the reply gets handled (see the reply rules in `os/auctus/csuite/2026-10-17-cro.md`).

### F1. Same day, within the hour: the recap

> **Subject:** the number from today
>
> [First name],
>
> Recap so it's in one place. You said [workflow] runs about [N] files a month at roughly [H] hours each, so about [N x H] hours a month. Tell me if I wrote any of that down wrong.
>
> The Diagnostic is one week, $2,499, credited in full to the build if you go ahead. By day 3 you get the workflow mapped as it actually runs. By day 6, the upside of each fix with the math shown. On day 7, a ranked plan we walk through together.
>
> I'm holding [Friday 10/30 at 10:00] and [Saturday 10/31 at 11:00] for a kickoff. Want one of them?
>
> Kenneth

### F2. Day 2: one question

> (reply in the same thread as F1)
>
> [First name], one question. What would you need to see to decide either way? If it's your partner's call, I'm glad to do 15 minutes with both of you on Friday or Saturday.
>
> Kenneth

### F3. Day 5 or 6 (the next Friday): Kenneth calls

Live: "Hi [name], it's Kenneth from Auctus. You were thinking over the Diagnostic for [workflow]. I'm still holding [Saturday at 11]. Is that a yes, a no, or a not yet?"

Voicemail (Kenneth's own voice, dialed by hand; never a ringless drop): "Hi [name], Kenneth from Auctus, following up on [workflow]. I'm holding [Saturday at 11] for a kickoff. I'll send a short email too. My number is [number]."

### F4. Day 9: close the file

> (reply in the same thread as F1)
>
> [First name],
>
> I haven't heard back, so I'll take it now isn't the time and stop following up. If [workflow] gets worse, the numbers from our call are in this thread, and my calendar is here: [booking link].
>
> Kenneth

After F4: lambo sets `next_touch` 60 days out with the note "think-about-it, closed file F4 [date]". Nothing else goes to them unless they write back. Do not add them to the newsletter unless they asked for it.

---

## P. "Send me something" one-pager (when they ask for it in writing before deciding)

Send it only together with a booked 15-minute review slot (the script's rule: never a document without a date).

> **Subject:** the Diagnostic, in writing
>
> [First name],
>
> As promised. The Diagnostic is one week, fixed at $2,499, credited in full to the build if you go ahead.
>
> By day 3: [workflow] mapped step by step as it runs today, with the owner, tool and hours at each step. By day 6: each fix worth making, what it saves per month and what it costs to build, every figure traced to your records or a stated assumption. Day 7: a ranked plan, walked through on a 45-minute call.
>
> What I need from you: the last 30 days of [workflow] as it exists, and 90 minutes with whoever does the work.
>
> We have [Friday at 3pm] on the calendar for it.
>
> Kenneth

Scope wording comes from the Diagnostic SOW fill sheet in `os/auctus/inbound/show-rate/2026-10-12-precall-page-and-first-24h.md`. If Kenneth changes the scope, change it there first.
