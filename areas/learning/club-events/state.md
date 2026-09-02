# Club events — run log

> Learning lane for how student organisations write event copy that actually
> fills a room. Opened for SHU × Unity's first event; intended to outlive it.
> Format: `## YYYY-MM-DD — <topic>`

## 2026-08-30 — Lane opened. 17 patterns seeded from a data sweep on college-club event copy.

Trigger: Kenneth's first event as SHU × Unity eboard — **The Journey**,
Monday 2026-09-14, Ludlow House (Soho House LES), 139 Ludlow St.
Doors and breakfast 10:30 AM, program 11:00 AM–1:00 PM, ~60 guests total.
Source program: `Downloads/Unity in New York .pdf` (text extracted by glyph
decode — the PDF is a Google Docs export with subsetted fonts and no
extractable text layer; offset is gid + 29).

**Decisions locked with Kenneth this session:**

- **No group travel.** The flyer carries guest times only (doors 10:30,
  program 11:00–1:00) and students get themselves to 139 Ludlow St.
  The 9:30 AM figure Kenneth started with was never a guest time.
- **Limited seats, students apply.** The room caps at ~60 total, so the
  student allocation is small and genuinely scarce. Copy is an application
  post, not an RSVP post.

**Three findings that changed the copy more than any caption craft:**

1. **The date collides with class.** Fall 2026 classes begin 2026-08-31, so
   2026-09-14 is the Monday of week 3, and 11:00–1:00 is the peak Monday
   class block. Door-to-door from campus is ~1h20–1h30, making the true cost
   about 9:00 AM–2:30 PM. Logged as `ce-0017`. No headline fixes a timetable;
   the fix is to surface the cost inside the application so applicants
   self-select and seats are not burned on no-shows.
2. **The campaign is already late.** Converging guidance puts minimum lead
   time at 3–4 weeks for a small event. As of 2026-08-30 this is 15 days out.
   Logged as `ce-0011`. The cadence is compressed, not staged.
3. **The club account is not the distribution channel.** Three-quarters of
   Gen Z rely on friends for decisions and group chats are where things
   stick. Logged as `ce-0001`. The highest-leverage asset is a plain
   forwardable block with no branding that eboard members paste into group
   chats — not the feed post.

**Format law derived (`ce-0003`, `ce-0004`):** Reels buy reach (~2.25x static,
~1.36x carousels), carousels buy saves (3x Reels, 4x static) and lead
engagement at ~0.55%. Static images are last on every metric. The single
Canva flyer posted once — the default club playbook — is the worst format
in the worst pattern.

**Benchmark (`ce-0002`):** higher ed is the highest-engagement vertical on
Instagram at a 2.10% median, 5.8x the all-industry 0.36%. Judge these posts
against ~2%, not against a generic baseline. Under 1% means the first line
failed, not the algorithm.

**Confidence honesty:** 8 patterns high, 8 medium, 1 low. The low is the
UC Berkeley hashtag case (`ce-0010`) — a single uncontrolled case study with
no baseline disclosed, kept for the directional point about one owned tag
rather than for its magnitude. Several medium-confidence patterns rest on
marketing-vendor blog data rather than peer-reviewed work; the sweep found
that most published material on this topic is content marketing, and the
genuinely hard numbers came from Inside Higher Ed / College Pulse, Rival IQ,
and one ERIC study.

**Not yet known, and it should be:** the actual number of student seats SHU
has been allocated, whether a speaker lineup is confirmed beyond John Gaiters
opening, and whether the application link exists. Scarcity copy stays at
"a small number of student seats" until the integer is real (`ce-0008`).

**Open loop for after the event:** the club has no student-generated content
because this is its first event, which is a cold start (`ce-0015`). The
recruiting asset for the next Journey has to be shot on the day or it will
not exist. Assign it before 2026-09-14.

<!-- runs appended below -->
## 2026-09-02 — Measurement layer. 27 patterns from two sweeps; both instruments built.

Trigger: Kenneth asked for a survey for events like The Journey, then for it to
be applied to the questionnaire. Two `ford` sweeps ran in parallel — post-event
survey design science, and application/screening form + RSVP-to-attendance
mechanics. Patterns `ce-0018`-`ce-0044` appended. Briefs in
`JARVIS/wiki/raw/agents/ford/2026-09-02-*`. Instruments in `journey-instruments.md`.
Full run of show recovered from the program PDF into `run-of-show.md`.

**Two structural facts recovered from the program that reshaped the design:**

1. **There is a pairing step.** 11:20-12:05 pairs each student with a specific
   guest — 45 minutes of a 2-hour program. Pairing quality is therefore the
   biggest controllable driver of whether the event works, and it is decided
   in advance from application data. **The application is a matching instrument
   first and a screen second**, and the version on the flyer captures no
   matching data at all.
2. **The program declares its own outcome variable.** 12:25-12:45 asks every
   student to name a tangible next step. That is the success metric, stated by
   the host. The measurement job is to capture it in the room and check at
   +30 days whether it happened — which is now instrument 3.

**Four findings that changed the design more than any question wording:**

1. **A 60-person room cannot produce a satisfaction number.** Dillman's formula
   needs 55 of 60 responses for +/-3% at 95% (`ce-0031`). The mean is decorative.
   The instrument's job is behavioral capture — names, counts, commitments.
   Corollary: do NOT import the `ce-0002` Instagram benchmark logic here. The
   two surfaces need different measurement regimes, and the lane now says so.
2. **Administer in the room, not by email.** +23 percentage points across eight
   institutional comparisons, 33% vs 56% (`ce-0042`). This is the single
   highest-leverage decision in the build and it costs 90 seconds of program
   time. In-room plausibly reaches 40+/60; email-only reaches ~15-18.
3. **Friction is a volume lever, not a quality lever** (`ce-0023`). A 400-village
   RCT found raising application difficulty screens out wanted and unwanted
   applicants in equal proportion. This kills the instinct to add an essay
   "so only serious people apply" — a generic essay is near-zero-cost for a
   bored applicant with an LLM open and high-cost for a busy high performer,
   so it filters backwards. The differential filter is the honest time cost in
   the copy. That is the operative fix for `ce-0017`, which had no fix before.
4. **The best-evidenced item in either sweep is the reminder design** — ~743,000
   participants across a Cochrane meta-analysis and two pre-registered
   megastudies (`ce-0028`). Two SMS, ~3 days apart, "your seat is reserved for
   you", NOT clever or interactive, sent from a named human's phone. Both
   megastudies report expert and lay forecasters failed to predict the winner,
   so intuition about reminder copy should be overridden by the evidence.

**One question replaced the whole follow-up section.** "How likely are you to
follow up? 1-7" is a satisfaction item inflated by gratitude, capturing an
intention that decays to about half strength in behavior (d=.66 -> d=.36).
"Name one person you'll contact, and the day you'll do it" instead (a) produces
a verifiable outcome, (b) demands the specificity that makes implementation
intentions work (d=.65 across 94 tests), and (c) raises the follow-up rate by
the act of asking (d=.24 across 116 tests). `ce-0043`.

**Deliberately skipped: NPS** (`ce-0037`). Failed replication in the *Journal of
Marketing* across 21 firms, correlates with plain satisfaction up to r=.97, and
its entire evidentiary case is predicting firm revenue growth — which a student
breakfast does not have. Using it here imports a metric stripped of its only
validation.

**Confidence honesty:** of the 27 new patterns, 11 high, 15 medium, 1 blocked.
Both sweeps independently found that most published material on event surveys
and form design is content marketing. Two specific vendor claims are now
logged as things to actively discard: the "-4.1% conversion per form field"
curve (`ce-0019`, contradicted by instrumented data) and "waitlisted people are
more likely to attend" (`ce-0030`, zero supporting evidence found — folklore).
Three papers are cited via secondary summary because the publishers blocked
access; magnitudes flagged, directions safe.

**A genuine disagreement left unresolved:** optimal scale-point count is
contested between 4 and 7 (`ce-0034`) — Krosnick's experimental tradition vs
Alwin's meta-analyses, and Krosnick is an interested party. Full verbal
labeling is uncontested by every camp, so the design takes 5 labeled points and
spends the argument elsewhere.

**Untested experiment we're about to run by accident:** whether in-room
*digital* collection captures the paper-in-class premium. Nulty flagged it as
open in 2008 and neither sweep found anyone who filled it. Log the 09-14
response rate — it is a genuinely novel data point.

**Blocking, and now worse than it was.** The student seat integer (`ce-0008`,
open since 08-30) is no longer just a copy problem. It gates `ce-0026` — the
specific-cost no-show message that beat the vague version 8.4% vs 9.9% DNA
across two RCTs — and `ce-0030`'s overbooking math (accept 1.3x seats).
Applications close 2026-09-07. Also unresolved: the guest roster, without which
the new pairing questions collect effort and discard it, which is the one thing
`ce-0023` says never to do.

## 2026-09-02 — Eventbrite build spec. Eventbrite is the acceptance + check-in surface, not the application.

Trigger: Kenneth asked how to build the Eventbrite for The Journey. Spec in
`eventbrite-build.md`. Load-bearing call: Eventbrite has no approve/deny step (a
completed order is a seat, and rejection would mean cancelling orders), so the
application stays on Tally per `journey-instruments.md`; Eventbrite holds one hidden,
free, max-1-per-order ticket revealed by an access code sent only to the accepted.
Claiming the seat and typing an arrival time is the self-written commitment step
(`ce-0027`). Capacity 24 not 26 — the 28% no-show median is pre-commitment-stack and
the extra bodies are the host's risk to accept. Date fix: SMS #1 is Thu 09-10, not
"Thu 09-11" (a Friday). Check-in count ÷ 24 on the day is the attendance norm the
second Journey needs.
## 2026-09-02 — Seat integer revised: 60 in the room, 30 Seton Hall.

Kenneth revised the morning's 50/20 to **60/30** the same day. Everything keyed to the
SHU allocation moved: accept **36** (1.2x), access-code limit 36, specific-cost line
"only 30 Seton Hall seats", rejection copy "we had 30 seats", exit-survey target
**~14 of 30** (Dillman liberal, derived from the parameters that reproduce Nulty's
12-of-20 and 18-of-60 — verify against Table 3 before quoting). Updated
`run-of-show.md`, `journey-instruments.md`, `eventbrite-build.md`, the print HTML and
its PDF. Also fixed SMS #1 to Thu 09-10 (09-11 is a Friday). Still open: student/guest
split inside the 60, the guest roster, and the 36-vs-30 sign-off from Gaiters.
