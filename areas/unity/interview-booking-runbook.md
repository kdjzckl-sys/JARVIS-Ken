# Unity Trendsetters — interview booking runbook

Written 2026-09-18. Companion to `officer-application-runbook.md`.
Script: `areas/unity/interview-booking.gs`.

---

## Why this is a runbook and not a script

**Google Calendar appointment schedules cannot be created by an API.** Calendar API v3 exposes
eight resources — Acl, CalendarList, Calendars, Channels, Colors, Events, Freebusy, Settings — and
none of them is a booking page. Apps Script's `CalendarApp` has no service for it. It is a Calendar
UI feature and the clicks are yours.

Two other things were checked and are also dead ends today, so don't reach for them:

- **The calendar MCP is 0/7 authorized.** Every account in `config/calendar-accounts.json`
  (including `google-business` = kenneth.lionel73@gmail.com) reports `never_authorized: true`. Even
  authorized it would not help, per the above — but it also can't read your availability back.
- **Calendly returns `401 Unauthenticated`.** Still blocked on keys, as recorded in memory.

---

## Which account

**kenneth.lionel73@gmail.com** — the account that owns the form, the responses sheet and the Apps
Script project. Not `kdjzck.l@gmail.com`.

Reason: the booking page shows the host identity, the bookings land on the calendar that account
owns, and the interview flow is already entirely on that login. Splitting it across two Gmails
means checking two calendars on interview day.

**This spends your one free booking page.** A personal Google account gets exactly one appointment
schedule, total. If Auctus later wants a discovery-call booking page on this same login, it has to
replace this one. That's an acceptable trade — Auctus's booking lane is Calendly, and Calendly is
blocked on keys, not on page count — but it is a real door closing, so it is written down.

---

## What you do NOT get on a free personal account

Everything below is a paid Workspace / Google One premium feature. Assume it is missing:

| Feature | Free? | Consequence here |
|---|---|---|
| More than one booking page | No | See above — this is the one. |
| **Reminder emails to the booker** | **No** | The biggest loss. See the mitigation below. |
| Custom questions on the booking form | No | You get name + email only. Seat comes from the interest form, not here. |
| Booker email verification | No | A bad address books a real slot and nobody shows. |
| Buffer / breaks between appointments | No | Back-to-backs with no gap. Build the gap into the window instead. |
| Max bookings per day | No | One keen day could eat every slot. Narrow windows do this job instead. |
| How far ahead someone can book | No | Irrelevant — the window is a fixed week. |
| **Check multiple calendars for availability** | **No** | **The dangerous one. See below.** |

**Check whether you actually have Google One / AI Pro on this account before believing this table.**
A Google One subscription that includes Workspace premium features flips most of these on. Open
`calendar.google.com` → create the schedule → if you can see "Booking form" custom questions and
"Buffer time", you have premium and half of this section stops applying.

### The multi-calendar gap is the one that will bite

The free schedule checks availability against **only the calendar it lives on** — the
kenneth.lionel73 Google calendar. Your class schedule is on **Seton Hall's Microsoft 365**
(`school-outlook`, still unauthorized), and `ics-school` has no feed URL set. Google cannot see a
single class and will cheerfully sell a student a 2:00 PM Tuesday slot on top of one.

Two ways out, in order of preference:

1. **Set the feed once and it is solved for everything, not just this.**
   `setx CAL_ICS_SCHOOL "<published .ics from PirateNet/Canvas>"` — that fixes the merged schedule
   in JARVIS too. It does *not* feed Google's availability check, so you still need #2 for the
   booking page itself.
2. **Keep the availability window to hours you are certain are free** — that is what the proposed
   window below does — and manually drop a busy block on the Google calendar for anything else
   in that week.

### Mitigating the missing reminder emails

Your own club-events research lane already found reminder design is the best-evidenced lever it
surveyed. You do not get it here. What you do get, free:

- **The booking itself sends the student a calendar invite.** It lands on their calendar and fires
  *their* default notification. That covers most of the gap, and it is the honest reason not to pay
  for this.
- `installInterviewInviteTrigger()` in `interview-booking.gs` emails each applicant the booking
  link on submit. **It is off by default and it sends real mail to real students — that is your
  call, not mine.**
- The stories habit that worked on the Journey: one line the night before interview day.

---

## Create it — the clicks

1. `calendar.google.com`, signed in as **kenneth.lionel73@gmail.com**.
2. **Create → Appointment schedule.**
3. **Title:** `Unity Trendsetters — eboard interview`
   The student sees this. It is the whole context they get, so it names the club and the reason.
4. **Duration:** `20 minutes`.
   Not 30. This is an interest form, not an application — you are confirming a person is real,
   wants the seat they ticked, and can hold a conversation. Twenty minutes does that, and across
   ~25 applicants it is the difference between eight hours and twelve.
5. **General availability → set specific dates**, not a repeating weekly rule.
   `Tue 29 Sep – Fri 2 Oct 2026`. Applications close Sun 27 Sep 11:59 PM, so Monday the 28th is
   your read-the-responses day and interviews start the 29th.
6. **Hours:** `6:00 PM – 9:00 PM` each of those four days.
   **This is a proposal, not a decision** — JARVIS cannot see your class schedule (see above).
   Evenings are proposed because they cannot collide with a class you have not told it about, and
   because a student will take an evening slot. Change the hours before you publish; do not change
   them after you share the link.
   That window yields **9 slots/day × 4 days = 36 slots** at 20 minutes, against ~25 expected
   applicants. The headroom is deliberate: first-come-first-served with no slack means the last
   five applicants find nothing and quietly stop caring.
7. **Booked appointment settings → Add video conferencing → Google Meet.** Some of these will be
   remote and you do not want to negotiate that per-person.
8. **Save → Share → copy the short `calendar.app.google/...` link.**

---

## Wire it into the form

1. Open the *The Journey - Exit Survey* Apps Script project (owned by kenneth.lionel73@gmail.com).
2. Add `areas/unity/interview-booking.gs` as a new file — **do not paste it into `Code.gs`** with
   the other builders; `SHORT_FORM_ID` and `SHORT_CLOSE` are declared in both and a duplicate `var`
   at top level will shadow silently.
3. Paste the booking link into `BOOKING_URL` at the top. It throws rather than write a dead link.
4. The IDE's Run selector defaults to the **first function declaration in the file** and the
   dropdown cannot be opened by automation — `setInterviewBookingLink()` is already first. Save,
   hard-reload the project URL, then Run.
5. **Do not run `rebuildOfficerApplicationShort()` to do this.** It wipes the items and calls
   `SpreadsheetApp.create()`, which would strand a third responses sheet and orphan the `By seat`
   tab you are actually reading. `setInterviewBookingLink()` only patches form-level text.

---

## Verify before you share the link

- [ ] Open the booking page **in an incognito window**. If it 404s or asks for a login, it is not
      public and no student will reach it.
- [ ] Submit a **test response** to the form. Confirm the confirmation screen shows the link.
      It will **not be clickable** — Forms renders the confirmation message as plain text. That is
      Forms, not a bug, and it is why the short `calendar.app.google` link is the one to paste.
- [ ] **Book your own test slot** from incognito, then confirm it appears on the Google calendar
      and that the invite arrived. Then delete it.
- [ ] Cross-check the four interview dates against your actual class schedule by eye. Google did
      not do this for you.

---

## Open, not decided

- **The close date is still unratified.** `Sunday 27 September 2026, 11:59 PM` was a proposed
  default that got written into the form description, the confirmation message and the recruitment
  copy. The interview week above is derived from it. Move the close date and all four move.
- **The 6–9 PM window is a proposal** standing in for a class schedule the system cannot see.
- **The auto-email trigger is built and not installed.** It sends outward-facing mail to students;
  that needs your word, not an inference from "add a booking calendar."
