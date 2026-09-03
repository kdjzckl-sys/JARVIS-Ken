# The Journey — Eventbrite build

> Built 2026-09-02. Companion to `journey-instruments.md` (the application and exit
> survey) and `run-of-show.md`. Pattern ids trace to `pattern-library.jsonl`.
> Eventbrite mechanics checked against the Eventbrite Help Center on 2026-09-02;
> the UI moves, so confirm each setting exists when you open the editor.

## The one decision that matters

**Eventbrite is the acceptance and check-in surface. It is not the application.**

Three reasons, in order of weight:

1. **Eventbrite has no approve/deny step.** A completed order is a seat. Organizers who
   "pre-approve" on Eventbrite do it with a separate form in front of it — that's the
   help-center answer, not a feature. If the application lived on Eventbrite, every
   applicant would hold a ticket and rejection would mean *cancelling an order*, which
   fires Eventbrite's cancellation email. That is the exact opposite of the rejection
   design (stated criterion, explicit re-invite, fast — `ce-0023`, Truxillo).
2. **A ticket in hand kills the scarcity frame.** "Applications, small number of seats"
   and "here's your ticket" cannot both be true on the same page.
3. **Claiming the ticket is the commitment step the design already asks for.** `ce-0027`:
   people who fill out their own appointment card no-show 18% less than people handed
   one. An accepted student who has to go claim a seat, type an arrival time, and tick
   the venue line has written it themselves.

So the pipeline is: **Tally (or Google Forms) application → decision in a sheet →
Eventbrite claim link to the accepted → Eventbrite Organizer app at the door.**
Instrument 1 in `journey-instruments.md` is the application, verbatim. Build it there,
not here. Tally over Google Forms only because it captures a `?src=` hidden field, which
is how "how did you hear" gets measured passively per eboard member.

## Whose account

If Unity / John Gaiters already runs an Eventbrite for the whole 60-person room, the
Seton Hall allocation is **one hidden ticket class on their event** — ask for a
collaborator role (Eventbrite has roles/permissions) rather than building a second
event. Two Eventbrites for one room means two guest lists for Soho House to reconcile.
If they don't, build it on the club's account and hand them the export.

## Settings, in the order the editor asks

**Event page**

- Title: `The Journey — Seton Hall`. Not "Networking Breakfast," not "SHU × Unity Presents."
- Date/time: **Mon Sep 14, 2026, 10:30 AM – 1:00 PM, America/New_York.** Start = doors.
  Program 11:00 lives in the description. Eventbrite's "event started" logic and the
  automatic reminder key off the start time, so doors is the correct start.
- Location: **Ludlow House, 139 Ludlow St, New York, NY 10002.** Physical, not online.
- Description — copy the header of Instrument 1 with the cost intact:

  > Doors 10:30 · Program 11:00–1:00. Door-to-door from campus this is roughly
  > **9:00 AM to 2:30 PM** on the Monday of week 3. You applied knowing that; this is
  > the seat.
  >
  > There are **30 Seton Hall seats** in a room of 60. If you claim one and don't show,
  > it goes empty — nobody can take it after Thursday.
  >
  > 10:30 doors & breakfast · 11:00 welcome, John Gaiters · 11:20 you're paired with a
  > guest for 45 minutes · 12:05 group reflection · 12:25 you name your next step ·
  > 12:55 group photo.

  The seat-cost sentence is the specific version from `ce-0026` (8.4% DNA vs 9.9% for
  the vague version, two RCTs, ~20k). Don't soften it to "seats are limited."
- Image: whatever the flyer is. It doesn't move anything (`ce-0004` — static is last on
  every metric, and this page is only ever seen by people already accepted).
- Do **not** use Eventbrite's AI description writer. It will write "exciting opportunity."

**Privacy**

- **Private → "Anyone with the link."** Private events don't appear in Eventbrite's
  directory, search engines, or partner sites. Public + Soho House = strangers on a
  guest list. Skip the password option; the access code below already gates the ticket
  and a password is a second thing to type on a phone (`ce-0021`).

**Tickets**

- One ticket class: **`Seton Hall — your seat at The Journey`.** Possessive, reserved-object
  language is the frame both megastudies found won (`ce-0028`); "General Admission" is
  the frame that lost.
- **Free.** No Eventbrite fees on free tickets.
- **Hidden.** Revealed only by access code.
- **Quantity: 36.** SHU has 30 seats. A straight 1.3× on the ~28% free-event no-show
  median (`ce-0030`) would say 39. Two corrections: that number is single-vendor, and
  it's the no-show rate *without* the commitment stack you're running (plan prompt,
  self-claimed seat, specific cost, two SMS) — which the evidence puts at roughly a
  quarter to a third fewer no-shows. 36 accepted is a 20% overbook. The room is a hard
  60, so the 6 extra bodies if everyone shows are John Gaiters's risk to accept, not
  yours to assume — **get his yes before setting 36, otherwise 30 and lean on alternates.**
- **Min 1 / max 1 per order.** Non-negotiable. A group-chat link with max 4 per order is
  how one student claims four seats for friends who never applied.
- **Sales start Mon 09-08 9:00 AM · sales end Thu 09-10 11:59 PM.** That end date is what
  makes "nobody can take it after Thursday" literally true.

**Access code**

- One code, e.g. `HALL30`, **usage limit 36**, tied to the hidden ticket. Use Eventbrite's
  "Share code URL" so the acceptance message carries a single link that auto-applies it.
- The leak case: an accepted student forwards the link. Capacity caps it at 36 anyway,
  and you check every order name against the accepted list Wed night and cancel any that
  aren't on it. Per-person single-use codes are the tight version; 36 of them is half an
  hour of clicking and worth it only if you don't trust the name check.

**Order form**

- **Collect from each attendee**, not just the buyer (with max 1 per order it's the same
  person, but this is what puts the fields on the ticket record and the check-in list).
- Standard fields, required: first name, last name, email, **cell phone**.
  Email is the join key to the application and the exit survey; phone is what the SMS
  plan runs on (`ce-0028`).
- Custom questions — three, all taps. The application already captured everything
  else; don't re-ask it here, a checkout page is where re-asking reads as friction.

  1. **Dropdown, required** — `What time will you arrive at 139 Ludlow St?`
     Options in 15-minute steps: 10:15 · 10:30 · 10:45 · 11:00. This is the
     self-written restatement (`ce-0027`) and the second half of the plan prompt
     (`ce-0024` — time, not date, is what carried the +4.2pp). Eventbrite has no time
     field type, so a dropdown is the tap-only version.
  2. **"Additional terms & conditions" format, required** — one checkbox:
     `I understand my name will be shared with Ludlow House for building access. This
     list is kept until the event plus one semester and shared with no one else.`
     Sharing the guest list with Soho House is a third-party disclosure and is the one
     real privacy exposure here; FERPA doesn't bind a student org's own form.
  3. **Checkbox, optional** — `I'm okay being photographed and filmed today, including
     use in future event promotion.` Optional, because consent that's required isn't
     consent. `ce-0015` already commits the club to shooting recruiting content on the
     day, so you need this on file before a face lands in next year's post.

- **No conditional sub-questions, no paragraph fields.** The one open box lives on the
  application, last (`ce-0020`). Zero on the claim page.

**Confirmation email (custom message)**

Eventbrite sends its own confirmation with the ticket. Add, in the custom message field:

> You're in. Seat held under your name at 139 Ludlow St, Monday Sep 14, doors 10:30.
> You said you'd arrive at [they can see it on their order]. If that changes, text
> [eboard first name] at [number] — don't just not show; the seat can go to someone
> else until Thursday. Two short texts from [first name] before Monday, that's it.

The last sentence pre-announces the SMS (`ce-0041` — pre-contact ranks top-3 of 15
response levers) and names a human sender, which is the condition under which text
nudges worked and the thing the scale-ups dropped (`ce-0029`).

**Eventbrite's automatic reminder email**

Leave it on. It goes out ~48h before start, from Eventbrite, impersonal — the exact
"anonymous org broadcast" version `ce-0029` says fails *on its own*. It doesn't replace
the two SMS; it's a free third contact, and `ce-0028`'s Cochrane data found SMS *added
to* an existing channel beat the channel alone. Don't edit it to be clever.

**Waitlist**

Skip Eventbrite's waitlist. It only opens when the ticket sells out, entrants must find
the page themselves, and organizers can't seed it. Keep alternates (ranks 21–26 from the
application sheet) in the sheet; when an accepted student hasn't claimed by Wed 11:59 PM,
text the next alternate the same claim link Thursday morning with a 12-hour window. The
code's usage limit and the quantity cap do the accounting.

**Tracking links**

Not useful here — everyone hitting this page was accepted. Channel attribution belongs
on the *application* (`?src=<eboard-first-name>` in each person's forwardable block),
which is what tests `ce-0001`.

**Check-in**

Eventbrite Organizer app on one eboard phone at the door, name search (nobody will have
the QR ready). **The checked-in count over 36 is the attendance rate** — the number
`ce-0027`'s strongest version (−31.7% no-shows when a real prior rate is posted) needs
and the club doesn't have because this is the first event. Write it into `state.md` the
same day. It is also the denominator the exit survey's "14 of 30" target is measured
against.

**Export**

Wed 09-09 night: export the attendee CSV. That file is (a) the Soho House guest list,
(b) the SMS list with each person's stated arrival time for the Sunday text, and
(c) the email join key for the exit survey and the +30-day audit.

## Overview section, paste-ready (added 2026-09-02, second pass)

Eventbrite's editor opens on **Overview**: title, a 140-character summary, and the
description. The summary is what shows under the title, in the confirmation email
preview, and on any share card. The description is the only body copy on the page.
Everyone who ever sees this page has already been accepted, so it is a seat notice,
not a pitch.

**Title**

> The Journey — Seton Hall

**Summary** (119 characters)

> Your Seton Hall seat at The Journey. Mon Sep 14, Ludlow House, doors 10:30. Claim by Thu Sep 10 or the seat goes empty.

**Description**

> **You applied. This is the seat.**
>
> Monday, September 14 · Ludlow House, 139 Ludlow St, Lower East Side
> Doors and breakfast 10:30 AM · Program 11:00 AM–1:00 PM
>
> Door-to-door from campus this is roughly **9:00 AM to 2:30 PM** on the Monday of
> week 3. You applied knowing that. Claiming a seat means you'll be in the room at
> 10:30.
>
> **There are 30 Seton Hall seats in a room of 60.** If you claim one and don't show,
> it goes empty — nobody can take it after Thursday, September 10.
>
> **The morning**
> 10:30 doors & breakfast
> 11:00 welcome — John Gaiters, Unity
> 11:20 you're paired with one guest for 45 minutes: how they started, the
> opportunities that mattered, the people who opened doors, what they'd tell you now
> 12:05 group reflection
> 12:25 you name your next step — a mentor, an intro, an internship, a skill
> 12:55 group photo
>
> **At the door.** Your name is on the Ludlow House list under the name on this
> order. Building access is by that list, so claim under your real name.
>
> **Plans change?** Text [eboard first name] at [number] before Thursday so the seat
> can go to the next student. Two short texts from [first name] before Monday, that's
> it.

Why this shape:

- No Unity mission paragraph, no "exciting opportunity." The accepted student read the
  program on the application; repeating it here is the checkout-page friction `ce-0020`
  warns about. The pairing line is expanded because it's the one thing that makes the
  45 minutes concrete.
- The cost sentence and the seat-goes-empty sentence are the specific versions
  (`ce-0026`). "Seats are limited" is the version that lost.
- "You'll be in the room at 10:30" plus the arrival-time dropdown on the order form is
  the self-written commitment (`ce-0027`).
- "Claim under your real name" is what makes the Wed-night name check work and what the
  Ludlow House guest list needs; it also foreshadows the T&C checkbox.
- The last block pre-announces the two SMS and names the human sender (`ce-0029`,
  `ce-0041`), same as the confirmation-email custom message. Fill in the eboard name and
  number before publishing.
- "30 Seton Hall seats" is true whether the ticket quantity ends up 30 or 36. It does
  not need to change when Gaiters answers.

## "Good to know" — highlights and FAQs

Highlights are the chips under the description: Eventbrite's preset ones (age, door
time, parking) plus a few custom ones of a handful of words each. They get skimmed
before the description does, so each one should either lower a no-show or answer a
text you'd otherwise get. Nothing decorative.

**Preset**

- Age: **All ages.** Every applicant is a college student; don't set 18+ or 21+, it
  reads as a bar event.
- Door time: **leave it off.** The event start *is* doors (10:30), so "doors open 30 min
  before" would put doors at 10:00 and contradict the description.
- Parking: **No parking.** Ludlow St, Lower East Side. This is the chip that saves the
  one student who was going to drive.

**Custom** (short, in this order)

1. `Free · breakfast included`
2. `45 min one-on-one with a guest`
3. `30 Seton Hall seats`
4. `Name on the door list — claim under your real name`
5. `Text [eboard first name] if plans change`

Not as highlights: dress code (unknown — ask Gaiters, and if there is one it goes in
the FAQ, not a chip), the Unity mission, "networking," anything with an exclamation
point.

**FAQs** (three, no more)

- **What if I can't make it anymore?** Text [first name] at [number] before Thursday
  Sep 10 and the seat goes to the next student. Please don't just not show — the seat
  can't be re-filled after Thursday.
- **What should I bring?** Yourself and your phone. You'll be paired with one guest for
  45 minutes; the application already told us who. There's a 60-second survey at 12:45,
  on your phone.
- **How do I get there?** 139 Ludlow St, Lower East Side. From campus plan 9:00 AM
  departure; F train to Delancey St or J/M/Z to Essex St, both a 4-minute walk. No
  parking.

Dress code is a fourth FAQ only once Gaiters answers it.

## The week, day by day

| Day | What happens | Surface |
|---|---|---|
| **Wed 09-02** | Build the Tally application (Instrument 1) and this Eventbrite; leave the ticket hidden, sales not open. Confirm 36 vs 30 with John Gaiters. Get the guest roster or the pairing questions are collecting effort to discard (`ce-0023`). | Tally, Eventbrite |
| Wed 09-02 → **Sun 09-07 11:59 PM** | Applications open. Distribution is the forwardable block in group chats, one `?src=` per eboard member — not the feed post (`ce-0001`). | Tally |
| **Mon 09-08 AM** | Pair against the roster, rank, pick 30 + 6 + alternates. Send acceptances by text *and* email with the claim link. Send rejections the **same day** with the criterion, the re-invite, and no judgment: *"We had 30 seats and [M] applications. We prioritized students who could commit to the full 9:00–2:30 window. You're first in line for the next one — no reapplication."* | Sheet, phone |
| Mon 09-08 → **Wed 09-09 11:59 PM** | 48-hour claim window. Wed night: name-check every order against the accepted list; cancel strays. | Eventbrite |
| **Thu 09-10 AM** | Unclaimed seats → next alternates, 12h to claim. | Phone |
| **Thu 09-10 evening** | **SMS #1**, from a named eboard member's phone, not a club number: *"Your seat at The Journey is reserved for you. Monday the 14th, 139 Ludlow St, doors 10:30."* | Phone |
| Thu 09-10 11:59 PM | Sales end. Export CSV → Soho House guest list. | Eventbrite |
| Sat 09-12 ~10:30 AM | Eventbrite's own reminder fires. Ignore it. | Eventbrite |
| **Sun 09-13** | **SMS #2**: *"Tomorrow. Your seat is held at 139 Ludlow. You said you'd arrive at [their time]."* Three days after #1 (`ce-0028` — the winner was two texts, three days apart; not clever, not a question). | Phone |
| **Mon 09-14** | Check in at the door. Exit survey by QR at 12:45 from the front. Record attendance ÷ 24 in `state.md`. | Organizer app |
| Wed 10-14 | Instrument 3, the one-question audit. | Email |

`journey-instruments.md` dates SMS #1 "Thu 09-11" — 09-11 is a Friday in 2026. Thursday
is 09-10; the three-day gap to Sunday is the spec, so Thursday is right.

## What this build does not solve

- **The student/guest split inside the 60** is still unstated. It sets the pairing ratio
  and it's the number that decides whether "intimate conversations" describes the room.
- **The guest roster.** Without it, application questions 9–10 are effort you'll discard.
- **36 vs 30** is John Gaiters's call. Don't set 36 quietly.
- Whether in-room *digital* survey collection captures the paper-in-class premium is
  the experiment you're running by accident on the 14th (`ce-0042`). Log the count.

## Sources checked 2026-09-02

- Custom question types (short text, paragraph, multiple choice, single choice, dropdown, additional terms & conditions; conditional sub-questions on radio/dropdown/checkbox): https://www.eventbrite.com/help/en-us/articles/228823/how-to-create-custom-questions-for-attendees/ · https://www.eventbrite.com/help/en-us/articles/890557/how-to-include-a-waiver-with-registration/
- Order form, per-attendee vs per-buyer: https://www.eventbrite.com/help/en-us/articles/246376/how-to-collect-information-from-all-event-attendees/
- Private events ("anyone with the link" / password; excluded from directory, search engines, partners): https://www.eventbrite.com/help/en-us/articles/305873/how-to-manage-the-privacy-settings-for-your-event/
- Access codes reveal hidden tickets; "Share code URL" auto-applies at checkout: https://www.eventbrite.com/features/promo-codes/
- Waitlist is manual-release, opens on sell-out, release can exceed capacity: https://www.eventbrite.com/help/en-us/articles/811539/how-to-set-up-an-event-waitlist/ · https://www.eventbrite.com/help/en-us/articles/817355/how-to-manually-release-tickets-to-the-waitlist/
- Tracking links: https://www.eventbrite.com/help/en-us/articles/835126/how-to-create-promotional-tracking-links/
- Roles and permissions: https://www.eventbrite.com/help/en-us/articles/509534/how-to-manage-roles-and-permissions/
- No native registration-approval feature found in the help center; "pre-approval" on Eventbrite is organizers putting a form in front of it. Confirm in the current editor before relying on it.
