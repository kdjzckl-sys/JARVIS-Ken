# Recruitment post — six seats

Written 2026-09-17. Supersedes the eight-seat copy in §2 of `Unity-Trendsetters-Package.pdf`, which
is now wrong on the board structure and should not be posted as written.

**Blocked on `[LINK]`** — the application form exists but is unbuilt until the Apps Script consent
is granted (see `officer-application-runbook.md`). Same rule as the Eventbrite: this copy is inert
without the link, and posting "link in bio" when there is no link in the bio burns the one forward
that student was ever going to give you.

**Timing:** the package wanted this on Wed 09-16, directly behind the Journey recap. It is the 17th.
That is fine — behind the recap still works, and the recap photograph is the asset either way. Do
not let it slide past this week; the further it gets from 09-14, the less the photo argues for you.

**Image:** a recap photograph from 09-14. Not a graphic. The photograph is the argument.

---

## What changed from the package version

Eight seats became six. Secretary + Treasurer merged. Guest Relations + Membership merged.
Marketing + Media merged. Head of Communications added.

The old copy's hook — *"two of these decide whether the club exists: Guest Relations books the
executives, Media shoots the room"* — no longer maps to the board, because those two now live in
different combined seats. The replacement hook below keeps the same move: name the seat that can
end the club, and say so out loud. That line is what makes the strongest applicant pick the hardest
job instead of the nicest title.

---

## LinkedIn

> On Monday, thirty Seton Hall students sat across the table from executives in entertainment,
> culture and business at a private members' club in Manhattan. Not a panel. One-on-one, for
> forty-five minutes, and then every student named a concrete next step before they left the room.
>
> We are building the board that runs the next one.
>
> Unity Trendsetters is opening six positions for the 2026–27 year. Every seat owns exactly one
> thing and is measured on exactly one number. There are no general-membership titles on this board.
>
> President · Executive Vice President · Secretary & Treasurer
> **Director of Guest Relations & Membership · Director of Marketing & Media · Head of
> Communications**
>
> One of these decides whether the club exists. Guest Relations & Membership books the executives
> and owns the student side end to end — no confirmed guests, no event; no one chasing the room,
> no room. It is the biggest seat on the board and we are saying that before you apply, not after.
>
> Full role descriptions, hours, and what each seat is measured on: [LINK]
> Applications close [DATE].

`[tag every confirmed guest from 09-14 · tag John Gaiters · tag Unity national · tag Stillman]`

---

## Instagram

> we're building the board that runs the next one.
>
> 6 seats. each one owns a single thing and gets measured on a single number. no general-member
> titles.
>
> President · EVP · Secretary & Treasurer
> Guest Relations & Membership · Marketing & Media · Communications
>
> if you want the one that decides whether this club exists at all, it's Guest Relations &
> Membership — you book the executives and you own the room.
>
> roles, hours, and what each is measured on → link in bio
> closes [DATE]

---

## The stories, Wed → close

Same habit that worked on the Journey. One line each, no design, every day until it closes. Story
reach is roughly a third of your followers on a given day — four posts is how one person sees it
once.

- applications for the board close [DATE]. 6 seats. [link]
- 2 days. [link]
- closes tomorrow night. [link]
- 5 hours. [link]

---

## Two things to get right before this ships

**Tagging is distribution.** The launch teardown established that a zero-follower LinkedIn page
reaches people only through the notifications it generates. This post has the best tag list the
club will ever have, because the 09-14 guests are real and their networks are exactly the audience.
**Ask each guest for permission before tagging them in a recruitment post** — attending is not the
same as endorsing a hiring drive.

**Pull any seat that is already spoken for.** If you and your co-lead are taking two of the six,
they come out of the post and out of the Q2 dropdown in the form before it goes live. Advertising a
seat that is filled is the fastest way to lose the applicant who wanted it.

---

# 2026-09-18 — FIVE SEATS, LIVE LINK (supersedes the six-seat LinkedIn copy above)

President is off the list — Kenneth is taking it. The form was rebuilt short on 09-17 and the link
below is **live**: `https://forms.gle/44bX4S6dSUKa7hM79`. Close date is whatever the form says —
currently **Sun 27 Sep 2026, 11:59 PM**, which was a proposed default, not a ratified date. If that
moves, move it in the Forms UI FIRST, then in this copy.

## LinkedIn

> On Monday the 14th, thirty Seton Hall students sat across the table from executives in
> entertainment, culture and business at a private members' club in Manhattan. Not a panel.
> Forty-five minutes, one-on-one, and every student named a concrete next step before they left
> the room.
>
> We're building the board that runs the next one.
>
> Unity Trendsetters is opening five positions for the 2026–27 year. Every seat owns exactly one
> thing and is measured on exactly one number. There are no general-membership titles on this board.
>
> Executive Vice President
> Secretary & Treasurer
> Director of Guest Relations & Membership
> Director of Marketing & Media
> Head of Communications
>
> One of them decides whether the club exists. Guest Relations & Membership books the executives
> and owns the student side end to end — no confirmed guests, no event; nobody chasing the room,
> no room. It is the biggest seat on the board at roughly 7–9 hours a week, and we're saying that
> before you apply rather than after.
>
> Two minutes to apply. Name, which seat, and why that one.
> https://forms.gle/44bX4S6dSUKa7hM79
>
> Applications close Sunday, September 27, 11:59 PM. Interviews are a 20-minute
> conversation the week of the 29th — the form asks when you're free and we send
> you a calendar invite. Use your .edu address.

**Image:** a recap photograph from 09-14. Not a graphic.
**Tags:** `[every confirmed guest from 09-14 — ask permission first · John Gaiters · Unity national · Stillman]`

## 2026-09-18 — interview line added

The close line now carries the interview commitment. Two reasons it belongs in the post rather
than in a later email:

1. **It is a differential filter.** The `ce-0017` finding was that raising application difficulty
   screens out wanted and unwanted applicants in equal proportion — a generic essay filters
   backwards. An honest time cost stated up front does not. "Twenty minutes, that week" is a real
   cost that a bored applicant discounts and a serious one schedules around.
2. **It sets up the booking handoff.** The form's confirmation message hands over the booking link
   at submit (`areas/unity/interview-booking.gs`). If the post never said an interview exists, the
   thank-you screen is a surprise and the click rate drops.

**Do not post this line until the appointment schedule actually exists and the link is in the
form.** Same rule as the Eventbrite and the `[LINK]` placeholder: promising a booking step that
isn't wired is worse than not mentioning it. Runbook: `areas/unity/interview-booking-runbook.md`.

## 2026-09-18 (later) — self-booking line REPLACED

The earlier line promised *"you'll book your own slot the moment you submit."* That is no longer
true and must not be posted. The model changed from a self-serve Google booking page to an
availability grid on the form that Kenneth assigns from — see
`areas/unity/interview-scheduler.gs`. The student now states availability and waits for an invite.

**"Use your .edu address" earns its place in the post.** The form hard-rejects anything else, and a
rejection at the last field of a two-minute form is where an applicant quits. Saying it up front
costs six words.

---

# 2026-09-18 (15:45) — LIVE FORM AUDIT: the interview + .edu lines are NOT postable yet

Fetched the published form (`forms.gle/44bX4S6dSUKa7hM79`) and parsed `FB_PUBLIC_LOAD_DATA_`.
What is actually live, right now:

| | live form | what the post above claims |
|---|---|---|
| Seats | 5, correct names | ✅ matches |
| Close date | "Sunday 27 September 2026, 11:59 PM" in the description | ✅ matches |
| Email validation | generic `Enter a valid email address` (Forms type 102) | ❌ post implies a `.edu` gate — **gmail passes today** |
| Availability grid | **absent** — items are: seats blurb · name · email · which seat · others · why | ❌ post says "the form asks when you're free" |

**`addAvailabilityAndEduGate()` has not been run.** Until it is, two lines in the copy above are
false on the page they point at. That is the same failure mode as the old `[LINK]` placeholder,
one step later in the funnel.

## Version A — TRUE AS OF NOW. Post this tonight if the script doesn't get run.

> On Monday the 14th, thirty Seton Hall students sat across from executives in entertainment,
> culture and business at a private members' club in Manhattan. Not a panel. Forty-five minutes,
> one-on-one, and every student named a concrete next step before they left the room.
>
> We're building the board that runs the next one.
>
> Unity Trendsetters is opening five positions for 2026–27. Every seat owns exactly one thing and
> is measured on exactly one number. There are no general-membership titles on this board.
>
> Executive Vice President
> Secretary & Treasurer
> Director of Guest Relations & Membership
> Director of Marketing & Media
> Head of Communications
>
> One of them decides whether the club exists. Guest Relations & Membership books the executives
> and owns the student side end to end — no confirmed guests, no event; nobody chasing the room,
> no room. It's the biggest seat on the board at roughly 7–9 hours a week, and we're saying that
> before you apply rather than after.
>
> Two minutes to apply: your name, which seat, and why that one. Use your Seton Hall email.
> https://forms.gle/44bX4S6dSUKa7hM79
>
> Applications close Sunday, September 27, 11:59 PM. Interviews are a 20-minute conversation the
> week of the 29th — we'll email you to set a time.

"We'll email you to set a time" is true with or without the grid, because the form already
collects the email. It promises nothing the page doesn't do.

## Version B — post this INSTEAD once `addAvailabilityAndEduGate()` has run

Identical to Version A except the last two lines:

> Two minutes to apply: your name, which seat, why that one, and when you're free that week.
> Use your .edu address — the form only accepts one.
> https://forms.gle/44bX4S6dSUKa7hM79
>
> Applications close Sunday, September 27, 11:59 PM. Interviews are a 20-minute conversation the
> week of September 29 – October 2; you tick your availability on the form and we send the
> calendar invite.

Verify before posting B: reload the form and confirm (a) a grid titled *When are you free that
week?* exists, and (b) `me@gmail.com` is rejected. Both were checked on 09-18 at 15:45 and both
failed.

## The recommendation

Run the script — it is one idempotent function and the `.edu` gate is what keeps the responses
sheet from filling with personal gmails you then can't verify are students. Then post B.
**But do not let that trade another day.** The post is already four days behind the 09-14 recap
photograph that is doing the arguing, and the form closes on the 27th. If the Apps Script consent
is going to be a fight tonight, post A and move on — A loses nothing but the self-service
scheduling convenience.

Unchanged and still owed before either version ships: **ask each 09-14 guest for permission before
tagging them.** Attending is not endorsing a recruitment drive.

---

# 2026-09-18 16:25 — SHIP THIS. Grid is live; `.edu` gate is not.

Re-audited the live form after `addAvailabilityGrid()` ran. The availability question is on the
page (4 days × 3 evening blocks, optional, last question). The `.edu` gate was **not** applied —
out of scope for this pass — so the copy below states the email as an instruction and never as a
claim that the form rejects anything. Version B above is superseded by this; do not post B.

> On Monday the 14th, thirty Seton Hall students sat across from executives in entertainment,
> culture and business at a private members' club in Manhattan. Not a panel. Forty-five minutes,
> one-on-one, and every student named a concrete next step before they left the room.
>
> We're building the board that runs the next one.
>
> Unity Trendsetters is opening five positions for 2026–27. Every seat owns exactly one thing and
> is measured on exactly one number. There are no general-membership titles on this board.
>
> Executive Vice President
> Secretary & Treasurer
> Director of Guest Relations & Membership
> Director of Marketing & Media
> Head of Communications
>
> One of them decides whether the club exists. Guest Relations & Membership books the executives
> and owns the student side end to end — no confirmed guests, no event; nobody chasing the room,
> no room. It's the biggest seat on the board at roughly 7–9 hours a week, and we're saying that
> before you apply rather than after.
>
> Two minutes: your name, which seat, why that one, and when you're free that week. Use your
> Seton Hall email.
> https://forms.gle/44bX4S6dSUKa7hM79
>
> Applications close Sunday, September 27, 11:59 PM. Interviews are a 20-minute conversation the
> week of September 29 – October 2 — you tick your availability on the form and we send you the
> invite.

**Image:** a recap photograph from 09-14. Not a graphic.
**Tags:** every confirmed 09-14 guest — **ask permission first** · John Gaiters · Unity national · Stillman.

Instagram copy is unchanged from the version above except the close line, which becomes:
`roles, hours, and what each is measured on → link in bio · closes Sun 9/27, 11:59 PM`.

---

# 2026-09-18 19:00 — interview window changed to TWO days; post copy updated

Interviews are now **Monday September 28 and Wednesday September 30, 8AM–8PM**, hourly. The grid
on the live form matches. Only the final two lines of the ship copy change; everything above them
stands.

> Two minutes: your name, which seat, why that one, and which hours work for you. Use your
> Seton Hall email.
> https://forms.gle/44bX4S6dSUKa7hM79
>
> Applications close Sunday, September 27, 11:59 PM. Interviews are a 20-minute conversation on
> Monday the 28th or Wednesday the 30th — you tick your hours on the form and we send you the
> invite.

Instagram close line: `roles, hours, and what each is measured on → link in bio · closes Sun 9/27,
11:59 PM · interviews Mon 9/28 + Wed 9/30`.

---

# 2026-09-18 19:10 — CLOSE DATE IS NOW WEDNESDAY 23 SEPTEMBER. Final ship copy.

Live form verified: description reads `Applications close Wednesday 23 September 2026, 11:59 PM`,
grid is 12 hourly rows × Mon Sep 28 / Wed Sep 30. Everything above this line is superseded on the
date only; the body of the post is unchanged. Final last two lines:

> Two minutes: your name, which seat, why that one, and which hours work for you. Use your
> Seton Hall email.
> https://forms.gle/44bX4S6dSUKa7hM79
>
> Applications close Wednesday, September 23, 11:59 PM. Interviews are a 20-minute conversation on
> Monday the 28th or Wednesday the 30th — you tick your hours on the form and we send you the
> invite.

Instagram close line: `roles, hours, and what each is measured on → link in bio · closes Wed 9/23,
11:59 PM · interviews Mon 9/28 + Wed 9/30`.

**The stories ladder compresses to five days.** Rewrite it against the 23rd, not the 27th:

- applications for the board close Wed 9/23. 5 seats. [link]
- 3 days. [link]
- closes tomorrow night. [link]
- 5 hours. [link]

**Post it tonight or tomorrow morning.** A five-day window that opens on day three is a two-day
window. This is now the binding constraint on the whole drive, not the copy.
