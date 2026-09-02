# The Journey — the two instruments

> Built 2026-09-02 from `pattern-library.jsonl` `ce-0018`–`ce-0044`.
> Every design choice below traces to a pattern id. If you change one, check the id first.
> Portable by design: plain text, copy into Google Forms / Tally / Typeform / paper.

There are two instruments, not one, and they are joined by email address:

1. **The application** (live now, closes Sun 2026-09-07) — a *matching and commitment* instrument that happens to screen. Its job is to make the pairing good and to make the accepted student actually arrive.
2. **The exit survey** (Mon 2026-09-14, in the room) — a *behavioral capture* instrument. Its job is names, counts and commitments, not a satisfaction score.
3. Plus a **one-question audit at +30 days**, which is the only honest measure of whether the event worked.

---

## Why this isn't a satisfaction survey

**Seat counts confirmed 2026-09-02 (revised the same day): the room is 60 total, 30 of them Seton Hall.**
(An earlier 50/20 figure was superseded within hours; the program PDF's "Approximately 60 Guests" turned out to be right.)

Dillman's stringent condition (±3%/95%) on a population of 30 needs nearly everyone (`ce-0031` — it's 19 of 20 at n = 20 and 55 of 60 at n = 60). You will not get that, so the mean is decorative.

**The threshold you can actually hit is ~14 of 30** — Dillman's liberal condition, derived with the parameters that reproduce Nulty's published 12-of-20 and 18-of-60; verify against his Table 3 before quoting it as his number. Enough to say something directional about Seton Hall students, the cohort Kenneth is accountable for. Everything below is built to clear it. Note how thin the margin is at this size: 15% of 30 is four or five responses, and that is an anecdote.

**Plan against the 30, not the room.** The other 30 chairs hold other-school students, the guests themselves, and staff — a mix Kenneth doesn't control and mostly won't survey. Survey every student present (the other schools' answers are free and widen the base), but the number to chase is 14 of 30.

Worse, the mean is pre-broken. Across 25,000+ course surveys, **72% of students pick a 4 or 5** on a 1–5 scale (`ce-0044`). This room stacks three more inflators on top of that base rate: **selection** (they applied and were chosen, so they are pre-committed to valuing it), **gratitude** (free breakfast at Ludlow House, given not sold), and **in-group loyalty** (their own club threw it). Non-response bias runs the same way — the students who skip the survey are disproportionately the ones who got nothing.

So: predict the result now. The overall score will land above 4.5/5 and will tell you nothing. What will tell you something is the count of people who named a real next step, and whether they did it.

---

# Instrument 1 — The application

**Header, verbatim.** The honest cost is the filter. Do not soften it.

> **The Journey — student application**
> Monday, September 14 · Ludlow House, 139 Ludlow St, Lower East Side
> Doors 10:30 AM · Program 11:00 AM–1:00 PM
>
> **Takes 90 seconds.**
>
> **Before you start, the real cost:** door-to-door from campus this is roughly
> **9:00 AM to 2:30 PM**. September 14 is the Monday of week 3, and 11–1 is a
> peak Monday class block. Check your Monday schedule now, not after you apply.
>
> A small number of student seats. Applications close **Sunday, September 7**.

Why: `ce-0018` (the stated time governs starts more than the contents do — so state it, then be shorter than promised). `ce-0023` is the load-bearing one — a 400-village RCT found that raising application *difficulty* screens out wanted and unwanted applicants in equal proportion. Friction is a volume lever, not a quality lever. What filters *differentially* is the honest time cost: a student with a 12:30 Monday class self-deselects; one who will move their day does not. **Cost in the copy, difficulty out of the form.** This is the operative fix for `ce-0017`.

### The fields

Every field is a tap except two. `ce-0021` — students open this from a group-chat link on a phone, and the affordable cost is the ~5pt device penalty, not a form that demands typing. `ce-0019` — field *count* is not the constraint (instrumented data shows the trend flat; the famous "−4.1% per field" curve is vendor fiction with no methodology). Field *type* is the constraint. **No progress bar** — the largest dataset available shows forms without them complete better (`ce-0022`).

| # | Field | Type | Pattern |
|---|---|---|---|
| 1 | First name · Last name | text ×2 | `ce-0041` (first name drives personalization later) |
| 2 | Email | email | match key for instrument 2 |
| 3 | Mobile number | tel | `ce-0028` — reminders must be SMS |
| 4 | Class year | select: 2027 / 2028 / 2029 / 2030 / Grad | last-block item |
| 5 | Major | select | last-block item |

**6. The screen — the only real gate.**

> September 14, 9:00 AM–2:30 PM door to door. Where does that land for you?
> - ☐ I'm free — no conflict
> - ☐ I have one class I'd move for this
> - ☐ I have a conflict I can't move

Three options, not two. The middle one is the honest answer for most of this room and it tells you who to accept in what order.

**7. The plan prompt — the highest-expected-value question on the form.**

> What time will you leave campus that morning? `[time]`

`ce-0024` is unambiguous here: prompting people to write the **date only** moved flu-shot uptake +1.5pp, *not significant*; prompting for **date and time** moved it **+4.2pp, significant**. Vagueness kills the effect. "Will you attend? Y/N" is worth approximately nothing.

**8. The rest of the plan script, and who it's for.**

> Where are you coming from? `[select: campus / home / NYC / other]`
> Are you traveling alone, or with someone? `[alone / with someone]`

`ce-0025`, N = 287,228: articulating time + origin + what you're doing beforehand raised turnout 4.1pp, and **+9.1pp in single-eligible-voter households** while multi-person households were unaffected by every script. Students traveling *alone* are the single-voter household — plan-making does the whole job. Note that arriving *via* a group chat (`ce-0001`) is not the same as traveling *with* the group, and this field is where you find out which.

> ⚠ The solo/group moderator is an **inference** transferred from voter households, not a tested finding. It costs one radio button, so act on it — but don't present it internally as evidence.

**9–10. Pairing data — the part the old form was missing entirely.**

The run of show pairs each student with a specific guest for 45 minutes (11:20–12:05). **Pairing quality is the single biggest controllable driver of whether this event works, and it is decided in advance, from this form.** If the application doesn't carry matching data, the pairing is a coin flip.

> Which world do you most want to be in?
> `[entertainment / media & culture / business & finance / tech / still figuring it out]`
>
> What would make this worth your morning?
> `[a mentor / a lead on an internship / understanding how someone actually got there / an introduction to someone specific / I want to know what I don't know]`

"Still figuring it out" and "I want to know what I don't know" are not filler — they are the honest answers for a freshman, and a student who picks them should be paired differently, not deprioritized.

**11–12. Baseline, so instrument 2 can measure a delta instead of a vibe.**

> Have you been to a professional networking event before? `[yes / no]`
>
> How confident are you starting a conversation with a professional in your field?
> `[Not at all / A little / Somewhat / Confident / Very confident]`

Both repeat verbatim in the exit survey. Two taps here buy a pre/post measurement that a satisfaction score can never give you.

**13. How you heard — last, and it tests a live hypothesis.**

> How did you hear about this? `[a friend / group chat / the club's Instagram / an eboard member / email / other]`

`ce-0001` claims peer-to-peer is the channel and the club account is only the asset library. This field either confirms it or kills it. Put it in the last block with the demographics (`ce-0038`).

**14. The one open box — and it goes last.**

> Why this room, for you? One or two sentences is plenty.

Exactly one open text field, placed **after every closed field is answered**. `ce-0020`: across 25,080 real surveys, open-ended questions significantly lower completion, and forms *starting* with one complete worse than forms starting with a closed item. Never first. Never two on a screen.

This is **not** an essay screen. Per `ce-0023` a generic essay filters backwards — near-zero cost for a bored applicant with an LLM open, high cost for a busy high performer. It's here to give the pairing team a sentence in the student's own voice.

**15. The consent block — do not skip this one.**

> - ☐ I understand my name will be shared with Ludlow House for building access.
> - ☐ I'm okay being photographed and filmed, and with that footage being used to promote future events.
> - ☐ Text me two reminders before the event.
>
> We keep this until the event is over plus one semester. We don't share it with anyone except the venue.

FERPA governs records held by the *institution* and doesn't bind a student org's own form — but three real constraints do. Sharing the guest list with Soho House is a third-party disclosure and is the most likely actual violation. Photography consent is load-bearing because `ce-0015` already commits the club to shooting recruiting content on the day, and using a student's face in next year's promo without consent is the foreseeable problem. And SMS consent is required before `ce-0028` can run at all.

---

## What happens after the form (this is where the attendance is won)

**Overbook.** Free events no-show at ~28% median vs ~17% paid, across 860+ events with linked registration and check-in data (`ce-0030`). **SHU's allocation is 30, so accept 36** (1.2× — see `eventbrite-build.md` for why 1.2 rather than 1.3: the 28% median is measured *without* the commitment stack below, and the extra bodies are the host's risk to accept). Cheapest single intervention available, costs nothing.

> ⚠ Single-vendor number. No peer-reviewed free-vs-paid event benchmark exists — I looked. Treat 28% as a working estimate, not a fact.

**Acceptance must make them write it, not read it.** `ce-0027`: patients who filled out their own appointment cards instead of being handed one had **18% fewer** no-shows; active restatement on the phone added 3.5%.

> **You're in.** Reply to this text with the time you'll arrive at 139 Ludlow St
> on Monday the 14th, and you're confirmed.

Not "your seat is confirmed, doors at 10:30." Make them type the time.

**Two SMS, three days apart, from a human.** This is the best-evidenced item in the entire sweep — ~743,000 participants across a Cochrane meta-analysis and two pre-registered megastudies (`ce-0028`). SMS vs nothing: **67.8% → 78.6%** attendance. The winning frame in both megastudies was **two messages, spaced, saying the thing is reserved for you**.

- **Thu 09-10** — *"Your seat at The Journey is reserved for you. Monday the 14th, 139 Ludlow St, doors 10:30."*
- **Sun 09-13** — *"Tomorrow. Your seat is held at 139 Ludlow. You said you'd leave campus at [their time]."*

Two hard rules, both counterintuitive: **do not make it clever, casual, or interactive** — both megastudies found novelty and interactivity actively *hurt*, and forecasters failed to predict this. And **send it from a named eboard member's phone, inside the group chat, not from a club broadcast number** (`ce-0029`): the text-nudge literature works at small scale with a known human sender who can reply, and failed at scale precisely when campaigns went generic and impersonal.

**The rejection matters more than it looks.** Rejected students are a distribution channel (`ce-0001`) — one who feels arbitrarily cut tells the group chat. State the criterion, re-invite explicitly, and send it fast:

> We had [N] seats and [M] applications. We prioritized students who could commit
> to the full 9:00–2:30 window. You're first in line for the next one — you won't
> need to reapply.

The criterion here is *scheduling*, which happens to be true and is non-insulting. Never send a rejection that reads as a judgment of the person.

---

# Instrument 2 — The exit survey

## Administer it in the room. This is the whole ballgame.

**QR codes on the tables. The moderator asks from the front at 12:45, during closing remarks, before the group photo. Surrender 90 seconds of program time.**

`ce-0042`: across eight institutional comparisons, online surveys averaged **33% response vs 56%** for face-to-face administration — a **23-point gap**. Nulty's diagnosis is that the driver is *face-to-face*, not paper: the one study where paper did as badly as online was a cohort where the forms were mailed. Independently, faculty verbally emphasizing an evaluation in class moved completion 32% → 47%.

A 60-person room with a captive audience and a two-hour program is exactly the setting where that +23pp applies — you have the "class time" that institutions running online evaluations gave up. **In-room plausibly gets you 40+/60 (67%), above Nulty's liberal threshold. Email-only gets you ~15–18, right at the floor.**

> ⚠ Whether in-room *digital* captures the paper-in-class premium is **untested** — Nulty flags it as an open question and no one has filled it since 2008. Running this is running the experiment. **Log the result**; it's a genuinely novel data point and worth its own `ce-` number.

**Target an integer, not a percentage: 40 of 60.** Every "10–20% is a good post-event response rate" benchmark comes from conferences of 500–5,000 people where 15% is hundreds of responses. At n = 60, 15% is nine (`ce-0031`).

**Announce it from the front during the program, before you need it.** Pre-contact ranks in the top 3 of 15 response-rate variables and is free here (`ce-0041`).

## The instrument

Stated up front: **"90 seconds, 10 questions."** No progress bar (`ce-0022`, `ce-0032`).

---

**Q1 — Overall value. First, unprimed, and it must be first.**

> Overall, how worth your time was The Journey?
> ○ Not worth it ○ Okay ○ Good ○ Very good ○ Outstanding

Two things are happening here. **Order** (`ce-0038`): ask the venue, the food and the moderator first and the overall score becomes a weighted average of the logistics you just made salient — Schwarz & Strack's canonical result moved a correlation from r = .32 to r = .67 on order alone, and Pew documents 8-, 10- and 15-point swings from context. So the global judgment goes first, before anything primes it.

**Label loading** (`ce-0044`): the anchors are deliberately asymmetric — one negative, one neutral, three positive. Reformatting a satisfaction scale this way cut ceiling effects from 25% → 4% on one subscale and 61% → 8% on another. You need discrimination *at the top*, because that's where every response is going to land anyway.

All five points carry words. Reliability is higher with every point labeled than with only the ends labeled, and numeric-only forces each respondent to invent their own definition of "7" (`ce-0034`). **The midpoint stays** — omitting it doesn't extract a hidden opinion, it makes people randomly pick one of the two adjacent points, injecting pure noise (`ce-0035`).

---

**Q2 — Forced tradeoff. A ranking cannot ceiling out.**

> Which ONE part was most worth your time?
> ○ The paired conversation with your guest
> ○ The group reflection and open questions
> ○ Breakfast and the informal networking
> ○ Being in the room at all — the access itself

The four options are the four actual segments of the run of show. This is the highest-value item after Q4, because unlike a rating it *cannot* be inflated by gratitude — every respondent must give something up (`ce-0044`).

---

**Q3 — Airtime, not match quality. It holds at any ratio.**

> During the paired conversation, how much of it was actually yours?
> ○ I never really got to speak ○ I asked one question ○ I got a few minutes
> ○ A real back-and-forth ○ It felt like a one-on-one

If several students share a guest, the failure is the one who sat there 45 minutes and never spoke. If it is genuinely one-on-one, the failure is a senior person who monologued. Same defect either way, invisible to a satisfaction score either way, and fixable either way with smaller tables or a structured go-around. This is why the item survives not knowing the student/guest split.

Match quality does not need its own slot: cross Q6 against the field-of-interest answers from the application and you recover it for free.

---

**Q4 — The core item. This one both measures and causes the outcome.**

> Name one person from today you're going to contact. `[text]`
> What day will you contact them? `[date]`

This replaces the obvious question ("how likely are you to follow up? 1–7"), which is the worst of all worlds: a satisfaction-style item, inflated by gratitude, capturing an intention that decays to about half strength in behavior.

`ce-0043` stacks three meta-analyses. Intentions overpredict — a medium-to-large intention change (d = .66) yields only d = .36 in behavior (47 tests). Implementation intentions close it — specifying *when, where, how* in advance produces **d = .65** on goal attainment (94 tests, 8,000+ participants). And **merely asking moves behavior** — the question-behaviour effect runs d = .24 across 116 published tests.

So this item (a) produces a verifiable outcome you can audit in 30 days, (b) sidesteps intention inflation by demanding specificity, and (c) **raises the follow-up rate by the act of asking it**. The survey stops being a measurement instrument and becomes part of the Access → Conversation → **Connection → Opportunity** arc the program promises.

---

**Q5 — Count, with a recall aid, phone in hand.**

> How many people did you exchange contact info with today?
> *(Check your phone — it's usually more than you remember.)*
> ○ 0 ○ 1 ○ 2 ○ 3 ○ 4 ○ 5+

Ask for names and counts, not ratings. The name-generator literature establishes that respondents systematically under-report their contacts and that recall aids materially raise the count (`ce-0043`) — which is another reason this has to be asked **in the room**, not by email on Wednesday.

---

**Q6 — The program's own declared output.**

> The last session asked you to name a tangible next step. What's yours?
> ○ A mentor relationship ○ An industry introduction ○ An internship or job lead
> ○ A skill I'm going to build ○ A connection I'm going to keep up
> ○ **I didn't land on one**

The options are lifted verbatim from the run of show (12:25–12:45). The last option is the important one — it's the honest answer and it's the diagnostic. If a quarter of the room picks it, the "From Conversation to Opportunity" segment isn't working, and you'd never learn that from a satisfaction score.

---

**Q7 — The one open-end. Motivating stem, and it licenses criticism.**

> We're building the next one. Name one thing we should do differently — even
> something small. This goes straight to the planning team.

Not "any other comments?", and not at the bottom. `ce-0039`: including a clarifying/motivating introduction in the stem increases response length, number of distinct themes, and time spent — the stem does the work, not the box. `ce-0033`: late items get shorter, straightlined, higher-nonresponse answers, so an open-end you actually want to read cannot be item 11 of 12.

A selected, grateful, in-group room will volunteer praise unprompted and withhold criticism unless you explicitly license it (`ce-0044`). "Even something small" is that license.

> ⚠ No controlled experiment comparing "what would you change" against "what did you like" exists that either sweep could find. The stem effect is well-sourced; **this specific framing choice is directional and unsourced.**

---

**Q8 — Behavioral intent, first-person and checkable. No NPS.**

> Which of these will you actually do? *(check all)*
> ☐ Apply for the next Journey
> ☐ Bring a friend to the next one
> ☐ Help run the next one
> ☐ Not sure yet

**Skip NPS.** `ce-0037`: Keiningham et al. (21 firms, 15,500+ interviews, *Journal of Marketing*) failed to replicate its superiority, and NPS correlates with plain satisfaction up to **r = .97** — redundant, not wrong. Worse, its entire evidentiary case is *predicting firm revenue growth*, and a student breakfast has none, so you'd import a metric stripped of its only validation. And "would you recommend" asks a hypothetical about a third party; "will you apply for the next one" is first-person and **verifiable against the next application list**.

"Help run the next one" doubles as eboard recruiting.

---

**Q9 — Baseline repeat, for the delta.**

> How confident are you starting a conversation with a professional in your field?
> ○ Not at all ○ A little ○ Somewhat ○ Confident ○ Very confident

Identical wording to the application. This is the only item in either instrument that can show *change* rather than level.

---

**Q10 — Identity, last.**

> Your email `[so we can follow up on the person you named above]`
> Your school `[select]`
> Class year `[select]`

Demographics go at the end (`ce-0038`). **School is here because the room is 60 from several schools and only 30 are Seton Hall's** — without it you cannot separate the cohort that has a reachable response threshold. Email is the join key to the application record and the addressee for the 30-day audit; saying *why* you want it is what makes people give it.

---

## After the survey: three reminders, and stop optimizing the send time

For anyone who didn't complete it in the room:

`ce-0040` (24,000+ people, 25 randomized contact conditions) is blunt about this. **Day of week: no significant difference. Time of day: no significant difference (p = 0.90). Gap between contacts, 7 to 21 days: no significant effect.** What worked was *sending repeatedly* — the four contacts added 9.6, 7.7, 5.6 and 4.9 percentage points respectively. The third and fourth reminders together were worth more than the initial invitation in some conditions.

So: **a single perfectly-timed email is strictly worse than four mediocre ones.** Send three follow-ups. Stop debating the hour.

Two levers worth more than timing (`ce-0041`):
- **Rewrite each reminder.** Identical information, fresh wording, **+36% response odds**. In an inbox full of zero-cost spam, visible effort signals a human.
- **First names only.** First-name personalization: **+48% odds**. First *and* last name: only +24% — full names read as less personal and raise confidentiality flags.
- If you raffle something, make it **one $50 prize, not ten $5 ones**. At identical total payout, many-small-prizes performed *worst* and one-large-prize-at-low-odds performed best (+30% odds) — probability weighting, plus fixed transaction costs that swamp a $5 reward.

---

# Instrument 3 — The 30-day audit

One question, sent Wednesday 2026-10-14, to everyone who answered Q4:

> On September 14 you said you'd contact **[name]** by **[date]**. Did you?
> ○ Yes ○ Not yet ○ No

**This is the only honest measure of whether The Journey worked.** Everything else is a proxy. It converts Webb & Sheeran's d = .36 from a citation into Kenneth's own number, and it is the metric that justifies the event to a venue or a sponsor in year two — because "Access → Conversation → Connection → Opportunity" is either a real arc or a tagline, and this is the question that settles it.

---

# What's blocking

**1. RESOLVED 2026-09-02 — the seat integer is 60 in the room, 30 Seton Hall** (revised from 50/20 the same day). `ce-0008` closed. Both levers it gated are now live:

- `ce-0026` — write the specific version: *"There are only 30 Seton Hall seats. If you don't show, that seat goes empty."* Do not soften it to the general form, which measured 9.9% against 8.4%.
- `ce-0030` — accept **36** for 30 seats.

**1b. NEW, and now the live question: how the 60 splits between students and guests.** Nobody has stated it. That one number sets the pairing ratio, and the pairing is 45 minutes of a two-hour program. It does not change Q3 — airtime is the failure mode at any ratio — but it sets the seating plan and decides whether "intimate conversations" is a description or a hope.

**2. The guest roster.** The pairing questions (9–10) are only worth asking if someone maps the answers onto actual confirmed guests. Confirmed so far: John Gaiters opening. If the roster isn't set before applications close, the pairing data gets collected and then discarded — which is the worst outcome, because it costs applicants effort for nothing (`ce-0023`).

**3. There is no attendance norm yet, and you cannot fabricate one.** `ce-0027`'s strongest version (−31.7% no-shows) requires posting a real prior attendance rate. The Journey is a first event; there isn't one. **Measure it on 09-14** so the second Journey is cheaper to fill. Same cold-start problem as `ce-0015`.

---

# The design, in one table

| Decision | What the evidence forces | Pattern |
|---|---|---|
| Where the survey happens | QR in the room, moderator asks before the break | `ce-0042` |
| Response target | 40+ of 60 — an integer, never a % | `ce-0031` |
| Length | ≤ 8 min, stated up front, no progress bar | `ce-0032`, `ce-0022` |
| First item | Overall value, unprimed | `ce-0033`, `ce-0038` |
| Scale | 5-point, all points word-labeled, midpoint kept, positive end loaded | `ce-0034`, `ce-0035`, `ce-0044` |
| Formats banned | Every agree/disagree, true/false, yes/no attitude item (~10pt acquiescence) | `ce-0036` |
| Core item | "Name one person you'll contact, and when" | `ce-0043` |
| Count item | Contacts exchanged, asked in-room with phone in hand | `ce-0043` |
| Open-end | Exactly one, early, motivating stem, licenses criticism | `ce-0039` |
| Demographics | Last | `ce-0038` |
| Skipped entirely | NPS 0–10 and promoter/detractor segmentation | `ce-0037` |
| Follow-up | 3 emails, each rewritten, first names only | `ce-0040`, `ce-0041` |
| Send timing | Irrelevant — send repeatedly instead | `ce-0040` |
| Application screen | Honest time cost in the copy, not difficulty in the form | `ce-0023`, `ce-0017` |
| Application core | "What time will you leave campus?" | `ce-0024`, `ce-0025` |
| Accept count | 1.3 × seats | `ce-0030` |
| Confirmation | Make them restate the time; don't tell them | `ce-0027` |
| Reminders | 2 SMS, ~3 days apart, "reserved for you", from a named human | `ce-0028`, `ce-0029` |
| Reading the result | Expect >4.5/5. Read Q2, Q4 and Q6 instead. | `ce-0044` |
