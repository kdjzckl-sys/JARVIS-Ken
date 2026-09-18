# Unity Trendsetters — interview scheduling runbook

Written 2026-09-18. Companion to `officer-application-runbook.md`.
**Live script: `areas/unity/interview-scheduler.gs`.**

---

## The shape: they state availability, you assign, the invite goes out

Decided 2026-09-18. The applicant ticks an availability grid on the interest form; you type one
slot per row in the Responses sheet; a script sends the calendar invites and stamps each row so it
can never double-send. The self-serve Google booking page below was **built and then rejected** —
the analysis is kept because the reasons are the design constraints.

### Run order

| # | Function | What it does |
|---|---|---|
| 1 | `addAvailabilityAndEduGate()` | Patches the form: `.edu` gate + availability grid + the two helper columns. Idempotent. |
| 2 | *(applications arrive)* | You type `Interview slot` per row as `YYYY-MM-DD HH:MM`, 24-hour. |
| 3 | `previewInterviewInvites()` | **Dry run. Sends nothing.** Run before every send. |
| 4 | `sendInterviewInvites()` | Sends the invites, stamps `Invite sent`. |

### The `.edu` gate

`requireTextIsEmail()` accepts `gmail.com`. The replacement is an anchored pattern:

```
^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.edu$
```

Verified against `k.lionel@student.shu.edu` (pass), `a@shu.edu` (pass), `me@gmail.com` (reject),
`x@edu` (reject), and `me@gmail.com.edu.evil.net` (reject — this is why it is anchored; Forms
pattern matching is a *contains* test unless you anchor it, and unanchored `.edu` would let that
through).

It accepts **any** `.edu`, which is what you asked for. To restrict to Seton Hall only, change the
tail to `@(student\.)?shu\.edu$` — one line, in `addAvailabilityAndEduGate()`. Don't do it
casually: a transfer or a dual-enrolled student with a different `.edu` is someone you probably
still want in the room.

**Say ".edu" in the recruitment post.** The form hard-rejects anything else, and a rejection at the
last field of a two-minute form is exactly where an applicant gives up. Six words up front.

### The grid

Rows are **days**, columns are **time blocks** — not the other way round. On a Forms checkbox grid
`setRequired(true)` means *every row needs a tick*; with time blocks as rows that would demand a
student be free at all three times. Days as rows makes a blank row mean the honest thing: that day
is out. It is left optional for the same reason.

Default grid: `Tue Sep 29 / Wed Sep 30 / Thu Oct 1 / Fri Oct 2` × `6-7 / 7-8 / 8-9 PM`.
Four columns is about the practical ceiling before a Forms grid gets unpleasant on a phone, and
most of these students will fill it on a phone.

### What `previewInterviewInvites()` catches before you send

- a slot that isn't `YYYY-MM-DD HH:MM` — `9/30 7pm` is rejected, not guessed at
- **two people assigned the same slot**
- **a student booked into a block they did not tick**, quoting back what they actually said
- a pre-gate row whose email isn't `.edu`

Any unresolved problem makes `sendInterviewInvites()` **throw rather than send**. Fix, re-preview,
then send.

### Two things the grid quietly won it

- **Reminders are back.** Each invite carries a 24-hour email reminder and a 30-minute popup, via
  `addEmailReminder`. The free booking page could not do this at all — and reminder design is the
  best-evidenced finding in this lane's own research sweep.
- **You assign by seat, not by reflex.** First-come-first-served hands the good slots to whoever
  refreshes fastest, which is uncorrelated with who should run Guest Relations.

### Still true, and still yours to check

The class-schedule problem did not go away — it moved. Google no longer books over a class by
itself, but **you** can, because nothing in this flow can see Seton Hall's Microsoft 365 calendar.
Eyeball the four dates. `setx CAL_ICS_SCHOOL "<published .ics>"` remains the fix worth doing once.

**Google Meet is not attached automatically.** `CalendarApp.createEvent()` cannot create a Meet
link; that needs the advanced Calendar service. Set `INTERVIEW_LOCATION` to a campus room, or add
Meet by hand on the events that need it.

---

## REJECTED: the self-serve booking page

Kept because the constraints below are real and shaped the design above.
Script, still working, still unused: `areas/unity/interview-booking.gs`.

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

---

# 2026-09-18 16:20 — GRID IS LIVE ON THE FORM

`addAvailabilityGrid()` ran clean against the live form. Execution log:
`ADDED | rows=4 cols=3 | responses so far=0`. Verified independently by re-fetching
`forms.gle/44bX4S6dSUKa7hM79` and parsing `FB_PUBLIC_LOAD_DATA_` — the grid is the last question,
4 rows (`Tue Sep 29 / Wed Sep 30 / Thu Oct 1 / Fri Oct 2`) × 3 columns (`6:00-7:00 / 7:00-8:00 /
8:00-9:00 PM`), optional. Zero responses existed at the time, so nobody is missing availability.

## What was deliberately NOT done

Scope was the grid and only the grid. Still outstanding, and the post copy must not claim either:

- **The `.edu` gate is NOT applied.** The email field still carries the generic Forms email check
  and `me@gmail.com` passes today. The post says "use your Seton Hall email" as an instruction,
  never as a claim that the form rejects anything else.
- **Helper columns `Interview slot` / `Invite sent` are NOT on the Responses sheet.** So
  `sendInterviewInvites()` in `interview-scheduler.gs` will not work yet — it finds those columns
  by header and there are none. That is fine: nothing sends until after the 27th. Run
  `addAvailabilityAndEduGate()` before the first invite goes out, which does all three.

## The function that is now in the project, and the selector gotcha it fixed

A grid-only `addAvailabilityGrid()` was **prepended to Code.gs** in *The Journey - Exit Survey*
(project `1Mz-EpG2VBGWSBpZ2xbJEcIjkfLiMREa6YkaToK2BiPwpWT8opPhjklOG`), 37,638 → 39,650 chars.
FormApp only, so it added no OAuth scope and **no consent prompt appeared** — that is why this was
a five-minute job rather than a blocked one. If you ever need the calendar half, that WILL re-prompt.

**It was prepended, not appended, and that is the safety fix.** Before this, the first function
declaration in Code.gs was `rebuildOfficerApplicationShort()` — which wipes and rewrites every
item — so the IDE's Run selector defaulted to it on every page load, one misplaced click from
destroying the form. The selector now defaults to the idempotent grid function instead. Do not
move it back down.

Driven over CDP on port 9222 against the already-open editor tab: `monaco.editor.getModels()`,
`pushEditOperations` at (1,1), synthetic click on `[aria-label="Save project to Drive"]`,
`location.reload()`, then confirm the selector reads `addAvailabilityGrid` before clicking
`[aria-label="Run the selected function"]`. Plain synthetic clicks work on Apps Script, as the
officer-application runbook already recorded. Playwright is NOT installed for this Python; raw CDP
over the `websockets` package is what worked.

# 2026-09-18 19:00 — REV 2: two days, hourly 8AM–8PM, AXES FLIPPED

Kenneth cut the window to **Monday Sep 28 and Wednesday Sep 30 only**, hourly **8AM–8PM**.
`addAvailabilityGrid()` re-ran: `UPDATED | rows(blocks)=12 cols(days)=2 | responses so far=0`.
Verified on the live published form — 12 hourly rows × 2 day columns, optional, still zero
responses so nothing was orphaned.

**The axes are flipped and that was a real decision, not a typo.** Rows are now the twelve HOURS
and columns are the two DAYS. Two days × twelve hourly columns would have been a horizontal-scroll
mess on a phone, and the runbook's own note says four columns is about the ceiling before a Forms
grid gets unpleasant — these get filled on phones. Twelve rows × two columns fits.

**The flip silently broke the invite half, and that is now fixed.** `availabilityWarning_()` read
the Responses sheet by looking up a column per DAY and matching a time block inside the cell.
Under rev 2 the sheet has a column per HOUR whose cell lists the days. The old code would have
found no matching column and returned `''` for every row — meaning `previewInterviewInvites()`
would have reported no availability problems at all and waved every misbooked student through.
A silent pass, not an error. Rewritten to match, plus a `blockForHour_()` helper that indexes
`GRID_BLOCKS[hour - GRID_FIRST_HOUR]` instead of parsing the labels, so the wording can change
without touching the matching. An hour outside 8AM–8PM now reports rather than returning clean.
Both `interview-scheduler.gs` and `availability-grid.gs` pass `node --check`.

**One thing Kenneth should look at, not a blocker.** Applications close Sunday 27th at 11:59 PM and
the first interview slot is Monday the 28th at 8:00 AM. The earlier plan deliberately left Monday
as the read-the-responses day. There is now no read day. Practical fix without moving anything:
assign Monday's slots from the applications already in hand and keep Wednesday for whoever comes
in over the weekend.

The `.edu` gate and the `Interview slot` / `Invite sent` helper columns are still NOT applied —
unchanged from the 16:20 entry, and still required before the first invite goes out.

# 2026-09-18 19:14 — REV 3: 11 AM–12 PM and 2–3 PM pulled

Ten blocks now, verified on the live form:
`8-9 AM · 9-10 AM · 10-11 AM · 12-1 PM · 1-2 PM · 3-4 PM · 4-5 PM · 5-6 PM · 6-7 PM · 7-8 PM`,
still × `Mon Sep 28 / Wed Sep 30`, still optional, all seven questions and the 9/23 close line
intact. Execution log: `UPDATED | rows(blocks)=10 cols(days)=2`.

**The removal broke the hour→label lookup and that is now fixed.** Rev 2's `blockForHour_()`
computed `GRID_BLOCKS[hour - 8]`, which is only correct while the blocks are contiguous. They now
skip hours 11 and 14, so that arithmetic returns the *wrong label* for every afternoon hour —
a 3 PM interview would have been checked against the `5-6 PM` row — and it returns it silently,
with nothing raised. Replaced with a real lookup against a new `GRID_BLOCK_HOURS` array
(`[8,9,10,12,13,15,16,17,18,19]`) that stays index-aligned with `GRID_BLOCKS`. An hour that is not
offered at all now reports which blocks *are* offered instead of a misleading range.

**If you pull or add another block, change both arrays.** They are paired by index and nothing
enforces it at runtime. Both files pass `node --check`; the alignment was checked by hand
(10 labels, 10 hours).

This is the second time a grid change silently broke the invite half — the axis flip did it to
`availabilityWarning_()`, this did it to `blockForHour_()`. The pattern is that the grid is
cosmetic on the form and load-bearing in the sheet. Re-read `interview-scheduler.gs` on every
grid edit; the preview will not warn you, because the failure mode is a clean pass.
