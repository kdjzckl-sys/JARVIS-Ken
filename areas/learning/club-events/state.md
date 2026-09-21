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
## 2026-09-03 — Flyer carries the club lockup. Route 03 (THE SET), reversed cut, top-right.

Kenneth asked for the 3rd logo from the brand mockups on the Sept 14 flyer. That is
route 03 THE SET (Anton `UNITY` + gold dot, Kaushan `Trendsetters`) — the mockup
sheets in `Downloads/unity-trendsetters-brand/mockups/` run 01 Ascent, 02 Orbit,
03 The Set, 04 Current. The flyer ground is `#0E1526`, so the `-reversed` SVG is
inlined into `journey-flyer.html` (fonts embedded, no external asset) with its opaque
ink background rect stripped; a copy of the source sits in `assets/`. Placed top-right
beside "The" at 54mm wide, right edge on the 190mm text margin, above route 03's
1.75in floor; the display width was cut 170→112mm so "Journey" cannot run under it.
Rendered at 2x (1588×2246) and copied to `Downloads/the-journey-flyer-a4.png`.

Two things to know. The lockup keeps its own Signal gold `#FFC426` next to the flyer's
brass `#C2A05A` (BRAND.md rule 5 forbids recolouring the mark). And BRAND.md records
Kenneth's 1 Sep selection as route 04, so this flyer is the first surface carrying
route 03 — one brand decision, not two. `journey-square.html` still has no logo.

**Alt design, same day — `journey-flyer-ludlow.html` / `.png`.** Kenneth asked for a
version that matches Ludlow House. Palette read off the two room photos in Downloads
(`LudlowProofs_005`, `images (4)`): cream plaster `#F1E6D2`, rust velvet `#B9532E`,
sage `#6F7A60`, walnut `#2A1E17`, amber `#E0A400`. Walnut header band carries the
reversed 03 lockup; rust block holds the pitch; double hairline + dotted leaders for the
details (menu-card); rust/cream checkerboard strip at the foot for the floor. Type:
Fraunces (display, opsz) + Archivo (matches the brand's own secondary face). Render note:
Chrome screenshots fire before the variable font arrives — pass `--virtual-time-budget`
or the display falls back to Georgia. Neither flyer is chosen yet.

**PDFs, same night.** Both flyers printed to single-page A4 vector PDFs via headless
Chrome (`@page` 210×297 margin 0, color-adjust exact, `--virtual-time-budget` so the
fonts land): `The-Journey-Flyer-Navy.pdf` and `The-Journey-Flyer-Ludlow.pdf`, here
and in `Downloads/`. Kenneth is handing the choice to his eboard co-lead — no version
is picked. Whichever wins, the Instagram square has to follow it.

**I-dot, same night.** Kenneth wants the `I` in UNITY to carry a gold dot like the
lowercase `unity.` mark. Added to the flyer copy of the route 03 reversed lockup
(`assets/03-theset-lockup-reversed.svg`): circle r=14 at the I's ink centre (x 362.3,
measured via getExtentOfChar + canvas ink bounds, not eyeballed), 9 units above the
cap line; viewBox grew 320→350 for headroom and both `.logo` containers went to 568:350.
Both PNGs and both PDFs regenerated and copied to Downloads. The brand master in
`Downloads/unity-trendsetters-brand/` is NOT changed — route 03 there still has one dot.
If the two-dot version is the club's, it has to go into the brand system too, or the
next `render-04.sh` run ships a flyer that disagrees with the logo sheet.

**Brand master updated, same night.** The two-dot route 03 is now the brand's, not just
the flyer's: `Downloads/unity-trendsetters-brand/` — all three `03-theset-*` SVGs
(canvas 568×350, group at translate(-90,34)), the `g-lock-theset` symbols in
`mockups.html` and `build-pdf.js` (coords unchanged, viewports `0 -30 568 350` for
headroom), the three route-03 previews in `board.html`, and a dated paragraph in
BRAND.md. `render-04.sh` rebuilt everything: 4-page sheet PDF, 4 fonts, 0 raster.
Verified on the page-03 sheet, the tee mockup and the mono cut. The brand folder is
NOT a git repo — no history, no rollback but the `tracer/` backups pattern. The route 03
sheet still carried `REV. 31 AUG 2026`; bumped to 3 Sep.

## 2026-09-06 — Funnel reversed. Tickets are the front door; the application is gone.

Kenneth moved the tickets to the front door. There is no application step —
seats are **first come, first served**, and the ticket itself is the commitment.
The close moved from applications closing Sunday 2026-09-07 to **tickets closing
Saturday 2026-09-12 at 11:30 PM**, two days before the event.

All three flyer variants updated and re-exported: `journey-flyer.html` (navy),
`journey-flyer-ludlow.html`, `journey-square.html`. Footer now reads "A small
number of student seats. First come, first served. / Tickets close **Saturday,
September 12 at 11:30 PM**." CTA moved from `Apply — link in bio` to
`Get tickets — in bio`; the navy variant's CTA box widened 52mm→62mm (left
138mm→128mm, right edge unchanged at 190mm) because the longer string overflowed.
PNGs re-rendered at the original sizes (1588×2246 A4 ×2, 1080×1080) and both A4
PDFs re-printed, single page, MediaBox 594.96×841.92pt.

**What this invalidates, not yet fixed.** `eventbrite-build.md` opens with
"Eventbrite is the acceptance and check-in surface. **It is not the application**"
and builds three arguments under it — no approve/deny step, a ticket in hand kills
the scarcity frame, claiming the seat is the commitment step (`ce-0027`). Argument
1 is now moot (nothing to approve) and argument 3 is satisfied by the ticket
purchase itself, but argument 2 is the live one: the spec's own reasoning says
scarcity copy and a ticket cannot both be true on the same page, and the flyer now
does exactly that. Also stale: Instrument 1 in `journey-instruments.md` is the
application form, verbatim, including its own "Applications close Sunday,
September 7" line at L46 — left unedited pending Kenneth's call on whether the
instrument dies or becomes the Eventbrite checkout. `ce-0030`'s overbooking math
(accept 1.3× seats) assumed an accept step and no longer has one; FCFS overbooks
by selling more tickets than seats or not at all. The student seat integer
(`ce-0008`) matters *more* now, not less — first-come-first-served against an
unstated N is the weakest version of scarcity.

**Variant picked, same day.** Kenneth chose the **navy** flyer to post. The Ludlow
variant is deleted — `journey-flyer-ludlow.html`, `journey-flyer-ludlow.png`,
`The-Journey-Flyer-Ludlow.pdf`. All three were git-tracked, so the design is in
history, not gone: `git checkout efdb4058 -- areas/learning/club-events/journey-flyer-ludlow.html`
brings it back. The Instagram square is not a competing variant — it is the navy
design at 1080×1080 and stays.

**Stale shipping copies refreshed.** `Downloads/` held export-named copies dated
2026-09-03 and 08-30 that still read "Applications close Sunday, September 7" —
the files most likely to be grabbed at post time. Overwritten with the current
renders: `The-Journey-Flyer-Navy.pdf`, `the-journey-flyer-a4.png`,
`the-journey-instagram-1080.png`. Standing hazard: exports live in two places
and nothing syncs them, so a flyer edit is not shipped until `Downloads/` is
re-copied.

## 2026-09-08 — Launch post package written. Target 45 students against a 30-seat record.

Kenneth asked for the post to run the navy flyer, target 45 students, close Sat 09-12.
Package in `journey-post-2026-09-08.md`: carousel + caption, the unbranded forwardable
group-chat block, the Reel spec, and the four-day cadence.

**The target contradicts the room.** Every record in this lane says 60 total / 30 Seton Hall
(`run-of-show.md`, the 09-02 revision here). 45 students inside a 60-person room leaves 15
guests, which makes the 11:20-12:05 pairing a 3:1 small panel instead of a paired
conversation - and pairing quality is the single biggest controllable driver of whether the
event works. `[N]` is left unresolved in every piece of copy rather than guessed
(`ce-0008`: an invented scarcity number destroys trust permanently). This is the same
`ce-0008` block that has been open since 08-30, now load-bearing on the acquisition copy
and not just the flyer footer.

**Attendance target restated as a ticket target.** 45 seated at the ~28% free-event no-show
median needs 63 tickets, ~56 with the two-SMS reserved-seat stack running (`ce-0030`,
`ce-0028`). Nothing in the funnel was sized off 45 directly.

**Format call.** Carousel + Reel, not the lone static flyer the club playbook defaults to
(`ce-0004`, `ce-0003`, `ce-0016`). The forwardable block is the actual distribution channel
and the feed post is the asset library (`ce-0001`); each eboard member gets their own
`?src=` link so the second Journey has attribution to start from.

**Still stale and now shipping-adjacent:** `eventbrite-build.md` still describes the
application-then-acceptance funnel deleted on 09-06, and Instrument 1 in
`journey-instruments.md` is still the dead application form. Neither was touched here.
Dress code still unanswered by Gaiters.

## 2026-09-08 — LinkedIn launch package. Peer teardown, brand route picked, page + first post + eboard.

Kenneth asked for a LinkedIn page for Unity Trendsetters, modelled on the SHU Real Estate Club,
plus brand routes, the first post (The Journey), and the club's positions. Package in
`linkedin-launch-2026-09-08.md`.

**The teardown's load-bearing finding.** `the-shu-real-estate-club` (305 followers, founded 2025)
runs **5-15 @-mentions per post**. That is not a style choice, it is the entire distribution
mechanic — a page with no followers has no organic reach, and every tagged alum is a possible
reshare into a network the club does not have. Compared against
`seton-hall-high-finance-club` (497 followers, founded 2024) which runs **zero hashtags** and
near-zero emoji and outperforms on a page a year older. Conclusion: tag like Real Estate,
ornament like High Finance. Hashtags are an Instagram habit that does nothing here.

**LinkedIn is not a ticket channel and the package says so.** Students do not discover events on
LinkedIn and this is T-4. LinkedIn's job this week is that something credible exists when a guest
or Gaiters searches the club before Monday. **The post that pays is the Tue 09-15 recap** —
students across the table from executives inside a members' club, every guest tagged. That is the
reach event of the semester and it is gated on `ce-0015`, open since 08-30: assign the camera
before Monday or the asset does not exist.

**Brand route: A on the page, C in the copy, B in the recaps.** Tagline
`Access | Conversation | Opportunity` — inherited from the national program's own funnel, so the
chapter is not freelancing a positioning that contradicts its parent, and it matches the SHU
pipe-triple convention (`Real Skills | Real Assets | Real Connections`) without copying it.
Route C ("no panels, no audience") is the sharpest differentiator but is defined against peer
clubs, so it lives in post copy as a format description, never as the tagline.

**Two verified facts for the page fields.** `unitymanagement.co` returns 200; **`trend-setters.net`
still does not resolve** — dead on 09-01, dead on 09-08, and it is the URL on the Trendsetters
Foundation's own LinkedIn. Also: the logo on the page must be the **wordmark-alone cut**, not the
lockup — LinkedIn renders it at ~48px in-feed and BRAND.md's floor for the full lockup is 180px
because the Kaushan script sets it.

**Eboard: 8 seats now, 4 in spring**, each with one owned deliverable, one metric, one failure
mode. Guest Relations is named the binding constraint (no guests, no event) and is split from
Membership (opposite funnels); Marketing is split from Media because on 09-14 the caption and the
camera happen simultaneously. Pushed back on Kenneth's "Chief" titles — Director/Chair matches
both peer clubs and the SGA charter, and C-suite titles on a campus club read as inflation to the
S&T recruiters he is optimising for.

**Still blocking, unchanged.** `[LINK]` (live Eventbrite URL) and the seat integer (`ce-0008`,
open since 08-30). The LinkedIn copy says "a small number of Seton Hall seats" rather than guess.
New, minor: the Real Estate Club's own general body meeting is advertised for **September 14** —
same day, same student pool, on campus. Time unknown; check before the Thursday DM push.

## 2026-09-08 — LinkedIn page assets built. Logo + cover, from the brand system.

Six files in `assets/`, mirrored to `Downloads/`: `unity-linkedin-logo-{ink,paper}-300.png`
(+ SVG sources) and `unity-linkedin-cover-{1128x191,2256x382}.png` (+ `linkedin-cover-1128x191.html`).

**Logo is the wordmark cut, not the lockup, and that is a brand rule not a preference.** LinkedIn
renders a company logo at ~48px in-feed; BRAND.md sets the full lockup's floor at 180px because
the Kaushan script sets it. Built fresh from `lockup-current.json` at scale 1.2449 with the
brand's own clear-space rule (x-height 34.35u = 42.8px of 300, 14.3%) rather than upscaling
`avatar-04-current-paper.svg`, whose padding is 12.5%. **Recommend the ink cut** — the paper cut
is `#FAF7F0` on a white feed, so the tile edge vanishes and the mark reads as floating text.

**Cover carries the tagline, not the mark** — the logo tile overlaps the cover's bottom-left on
desktop, so the left 232px is deliberately empty and repeating the wordmark there would bury it.
`ACCESS · CONVERSATION · OPPORTUNITY` in Anton with gold interpuncts, gold rule, `THE JOURNEY ·
NEW YORK CITY` beneath. Fonts inlined as base64 woff2 from `unity-trendsetters-brand/fonts/`, so
the render has no network dependency.

**First cut had a collision** — "OPPORTUNITY" ran into a right-hand "Seton Hall University /
Chapter One" block. Cut the block rather than shrink the tagline around it; the cover carries one
idea now. Caught by looking at the render, which is the only way this class of bug is caught.

**Render gotcha, cost ~15 minutes.** Two failure modes before the working recipe: plain
`--headless` hangs on the default profile lock while Kenneth's Chrome is open, and
`--headless=new` with a backslash `file:///C:\...` URL **exits 0 and writes nothing**. The
working recipe is already in the repo — `unity-trendsetters-brand/render-04.sh` uses
`cygpath -m` for the file URL and `cygpath -w` for `--screenshot`. Use it; do not re-derive it.
Each shot cold-starts Chrome (~2 min) and leaves orphans that will exhaust memory across a
batch — one render run was killed by the OS for it. Kill only processes whose command line
contains `--headless`; a blanket `chrome.exe` kill takes Kenneth's browser down with it.

## 2026-09-08 — Personal-profile post. The page has no reach; Kenneth's profile is the channel.

Kenneth asked to continue the LinkedIn thread with a post for his own profile. Package in
`linkedin-personal-post-2026-09-08.md`: two strategic variants (event-forward vs
guest-acquisition), asset spec, tagging order, and today's sequence.

**The launch package had the hierarchy backwards.** It wrote the company page post in full and
left the personal post as one clause ("every eboard member reshares"). But the page has zero
followers and Kenneth's profile has a real network, so on 09-08 his profile IS the club's
LinkedIn distribution. Native post, not a reshare — a bare reshare of a zero-follower page
starts from nothing. Both posts also opened on the same line ("Forty-five minutes across the
table"), which in overlapping feeds reads as one ad posted twice; the personal cut now opens
differently and runs ~20 minutes behind the page.

**"Unity × Soho House" is a framing that should not ship.** Soho House is the venue, not a
partner, and a co-brand lockup claims a relationship the house never agreed to — the exposure
lands on Gaiters, whose access opened the room, not on the club. Copy says "Ludlow House";
no @-tag of Soho House or Ludlow House. The flyer already got this right.

**Asset bug caught before posting.** The A4 flyer is 1588×2246 = 0.707 aspect, below LinkedIn's
4:5 feed floor, so it letterboxes or centre-crops and the footer carrying the ticket deadline is
exactly what falls off. Use `journey-square.png` (1080×1080). The A4 is a print asset. A 4:5
reflow of `journey-square.html` was NOT done — it changes a design Kenneth signed off on.

**New blocker, and it threatens the highest-value post of the semester.** The whole 09-15 recap
plan rests on photographs shot inside Ludlow House, and nobody has checked whether a Soho House
property permits it — the houses run a member-privacy photography rule that varies by house and
by area. If the answer on Monday morning is no, `ce-0015` (no student-generated content, open
since 08-30) does not get closed and there is no time to replace the asset. Get it in writing
from Gaiters, and assign the camera in the same message. Fallback if refused: exteriors at 139
Ludlow, verbatim 12:25 quotes as navy text cards, and the one number.

**Unchanged and now on three surfaces:** `[LINK]` and the seat integer (`ce-0008`, day 10).

## 2026-09-08 — Brand routes, continued. Route A stands; its proof is a permission nobody has.

Kenneth asked to continue the thread on the three brand routes for the Unity LinkedIn page.
Written to `linkedin-brand-routes-2026-09-08.md`: the call restated, three facts that landed
after §2 was written, the fallback, and an enforceable rule set.

**The call is unchanged — Route A page / Route C copy / Route B recaps — but it is sharper now.**
A zero-follower tagline is never read in a feed; it is read on the profile by someone doing
diligence before Monday. That reader is exactly wrong for Route C contrarian register, which
reads as defensive rather than sharp. Route A wins harder than §2 argued.

**Route A's only proof is the 09-15 recap, and the recap needs a photography permission that
does not exist yet.** §2 called the risk "access is a promise you have to keep" — abstract.
Concrete: strip the photographs and the page is a tagline claiming access it cannot show, all
semester. Choosing Route A today is placing the page's credibility on an unobtained permission
six days out. Still the right bet, but place it with the fallback built.

**The fallback is Route B and it needs no permission.** It runs on verbatim 12:25 student
quotes plus one number, both already instrumented. So a second named person gets assigned
Monday alongside the camera — quotes in writing, ten minutes. That is the only recap material
Soho House cannot refuse.

**Stale blocker caught: `ce-0008` is closed and has been since 09-02.** Both LinkedIn packages
written today carry it as "open since 08-30" and hold `[N]`. `journey-instruments.md` and
`state.md` both record 60 in the room / **30 Seton Hall** on 09-02. Each new file was written
from the prior post package instead of the instrument file that owns the number. Copy can say
**"30 Seton Hall seats"** — `ce-0026` measured specific 9.9% vs general 8.4%. Not a live
remaining count; no "X of 30 left" without a real Eventbrite number. `[LINK]` is now the only
blocker on the copy, not two.

**The drift test, for the charter:** Route A promises access, so before every post — *can this
post name the room?* A classroom panel does not get a Route A post, it gets a Route B post.
That is what stops the tagline indicting the club the moment the second event is ordinary.


## 2026-09-08 (late) — Final push, positions shipped, exit-survey form still unbuilt.

Three artifacts written tonight, plus an unrelated Celebrate! Maya Project package (see
`areas/content/maya-project/`).

**`journey-final-push-2026-09-08.md`** — three marketing ideas for the four days to ticket
close (Sat 09-12, 11:30 PM): the unbranded forwardable block assigned 8 eboard x 3 group chats,
a faculty ask that writes the professor's line for them, and a guest-reveal series that sells
the paired format instead of the event. Plus a daily deadline story Wed-Sat. **All three are
inert without `[LINK]`** — the Eventbrite URL is now the constraint on the entire push, not on
one line of copy. The correct read: build the Eventbrite Tuesday, run everything Wednesday.

**`unity-positions-package-2026-09-08.md`** — §5's eight seats turned into what a student
actually sees: a public role sheet (ownership + metric + **hours/week** + who it's for, with the
internal "if the seat is empty" column deliberately cut), the recruitment post for LinkedIn and
IG, and an 8-question application. Application design: ask what they have already done, never
how they describe themselves. Q3 ("what does that seat own, in your own words") is the cheap
filter. **Publish Wed 09-16, behind the recap** — the recruitment post's asset is a 09-14
photograph, which makes the camera assignment load-bearing for a second reason.

Hours/week figures are estimates, not measurements. Flagged as such; Kenneth sets them.

**`areas/unity/exit-survey-runbook.md`** — the ten questions already exist as a complete Apps
Script (`journey-exit-survey.gs`, 295 lines, syntax-verified tonight). **It has never been
run** — there is no form URL anywhere in the repo, which is the actual gap, not the authoring.
Five-step runbook, plus the ownership warning: whichever Google account runs it permanently owns
the responses, so not `astanwa@`. QR generator already exists and takes the short link.

**2026-09-09 (00:0x) — two PDFs out, exit-survey project staged in the right account.**
`Unity-Trendsetters-Package.pdf` (this folder) bundles the final push + positions + survey
runbook for the partner conversation; `DuBois-Screening-4-Posts.pdf` sits in
`areas/content/maya-project/`. Both rendered from the markdown through a house print stylesheet
(navy/gold, Georgia headings) via headless Chrome — the converter lives in the session
scratchpad, not the repo.

The exit-survey Apps Script is now **created, named and saved in kenneth.lionel73@gmail.com**
(project `1Mz-EpG2...`), driven through the browser-use `kenneth-lionel73` Chrome profile over
raw CDP because the Google connector is still bound to `astanwa@`. Two things learned worth
keeping: **Monaco's auto-indent corrupts a CDP `Input.insertText` paste** (every line gains the
previous line's indentation) — set `monaco.editor.getModels()[0].setValue()` instead, which
matched the source byte-for-byte at 13,185 chars. And the run stops at the OAuth consent screen
by design: clicking through a permissions grant is Kenneth's, not an agent's. Four clicks left.

## 2026-09-09 — Flyer carries a named guest. Two render defects found on the way out.

Kenneth asked to add **Alyssa Hardy — Vogue** to the navy flyer as one of the guest speakers.
The flyer had **no speaker block at all** — it ran eyebrow → display → deck → pitch → arc →
Date/Day → footer, and never named a human. Added a `THE GUESTS` band between the arc rule and
the Date/Day columns, styled as a peer of those two blocks (gold label, Instrument Serif name,
grey outlet line) with its own hairline under it. Vertical rhythm reflowed to make room, taking
it from the ~20mm of dead space that sat under `.pitch`: arc 187→176mm, rule-details 204→188mm,
guests band at 194mm, rule at 217.5mm, Date/Day 212→224mm. Footer untouched at 260mm.

The band is a flex `.guest-row` holding one `.guest` card, so a second and third name drop in as
siblings with no layout work. **Only one guest is on it.** "The Guests" is plural against a list
of one — the moment Kenneth hands over the rest of the lineup they go in; until then the flyer
claims nothing it can't back. No title was invented for her beyond the outlet he gave.

**Two defects found by looking at the render, both older than this change.**

1. **The type silently falls back to Georgia.** The fonts came from a Google Fonts `@import`, so
   every export was one flaky fetch away from shipping the wrong flyer — and one of tonight's
   renders did exactly that: Instrument Serif dropped, Georgia came in ~8% wider, and the render
   looked *plausible*, not broken. That is the dangerous kind. Instrument Serif (roman + italic)
   and Source Sans 3 (variable, one file covers 300–600) are now **embedded as base64 woff2,
   latin subset** — same pattern the logo's AntonUT/KaushanUT already used. The render is offline
   now. HTML went 78KB → 176KB, which is the correct trade.

2. **The PDF was never actually A4.** With no `@page` rule, `--print-to-pdf` defaulted to Letter
   and spilled onto a second page. Fixed with `@page { size: 210mm 297mm; margin: 0 }` plus a
   print block. **The print block then lost the cascade** — a media query adds no specificity, so
   sitting above the screen `body { display:flex; padding:10mm }` rule it was overridden *in
   print*, and the PDF came out mat-shifted and clipped at the right edge while still reporting
   1 page / A4 / correct MediaBox. Every mechanical check passed on a broken file. The block now
   lives last in the stylesheet. Verified by re-rendering the print stylesheet as `@media all`
   and looking at it — the check that actually caught it.

**`render-flyer.sh` added** so none of this gets re-derived. It strips the 10mm screen mat into a
temp copy before the screenshot (the mat overflows the 794px window and clips the right edge —
this bit me first), shoots the PNG at 2x, prints the PDF, asserts pages/raster/MediaBox, and
copies both to `Downloads/`. That last step closes the standing hazard from 09-06: exports live
in two places and nothing synced them.

Current exports, all verified by eye: `journey-flyer.png` 1588×2246,
`The-Journey-Flyer-Navy.pdf` 1 page / A4 / 0 raster / 5 embedded fonts, plus
`Downloads/the-journey-flyer-a4.png` and `Downloads/The-Journey-Flyer-Navy.pdf`.

**Not done, deliberately.** `journey-square.html` (the 1080×1080 Instagram cut) does **not**
carry the guest line and still loads fonts over the network. It is the same design and gets
posted alongside the A4, so the two disagree right now. Kenneth asked for the navy flyer; the
square is a one-line follow-up once the full guest list exists, and it should get the embedded
fonts at the same time.

## 2026-09-11 — Second guest on the navy flyer: Nicole Miles, Lazard Asset Management

Dropped in as a sibling `.guest` card inside the existing `.guest-row`, exactly as 09-09 predicted
— no layout work, no rhythm reflow, footer and every rule at the same mm. The flex gap (16mm)
placed the second column off the width of Alyssa's card, and "Lazard Asset Management" holds one
line at 3.9mm Source Sans 3 with room to spare; verified by looking at the render, not by
inspecting the markup. "The Guests" is now plural against an actual pair.

No title invented for her beyond the firm Kenneth gave, same rule as Alyssa/Vogue.

Re-exported through `render-flyer.sh`: `journey-flyer.png` 1588×2246,
`The-Journey-Flyer-Navy.pdf` 1 page / A4 / 0 raster, and both copies shipped to `Downloads/`.

**Still not done, same as 09-09.** `journey-square.html` carries no guest line at all and still
pulls fonts over the network — the square and the A4 now disagree by two names instead of one.

## 2026-09-13 — Exit survey is LIVE. The build had succeeded four days before anyone knew.

**The form exists and is public.** Short link `https://forms.gle/mVt7omKbMY6zZqh26` resolves
200 to `https://docs.google.com/forms/d/e/1FAIpQLSf0aV7kdyzQUNzrEpmZnjP4LDLY1WLuMoczLJn_8TuQcZlzaA/viewform`.
Owner account is `kenneth.lionel73@gmail.com`, as required — not `astanwa@`.

**QR cut and verified.** `areas/unity/the-journey-survey-qr.png` (688×688, version 5, error
correction H) and `.svg`. Verified by *decoding the raster back* with OpenCV and matching the
string, not by looking at the file size — a QR that renders is not a QR that scans.

**The failure mode worth keeping.** Kenneth granted the OAuth consent and the run threw:

```
Exception: The parameters () don't match the method signature for FormApp.Form.shortenFormUrl.
buildJourneyExitSurvey @ Code.gs:288
```

`shortenFormUrl` requires the long URL as an argument; the script called it bare. But line 288 is
the **second-to-last** line — `FormApp.create` is line 18, `SpreadsheetApp.create` is 128, and
every dashboard and follow-up formula lands by 283. The form, the sheet, the Dashboard tab and
the Follow-ups tab had all been built successfully. `Logger.log(out)` sits on 292, one line past
the throw, which is the only reason it read as a total failure: **the build worked and the
receipt printer broke.**

Two lessons, both cheap and both generalizable:

1. **An exception's line number tells you what failed, not what didn't happen.** The instinct on
   a red error is to hit Run again. Here a re-run would not have retried — `FormApp.create` is
   unconditional, so it would have produced a *second* form and a *second* response sheet, and
   left two half-known copies the day before the event. Before re-running any create-then-decorate
   script, ask what already got created.
2. **Never let a cosmetic step run unguarded after the expensive work.** Fixed in
   `areas/unity/journey-exit-survey.gs`: the call now passes `form.getPublishedUrl()` and is
   wrapped in `safeShortUrl()`, so a shortener failure degrades to a note in the output instead
   of killing a completed build. Syntax verified.

**Still missing, and only recoverable from Drive:** the form's **edit URL** and the **responses
spreadsheet URL**. The short link and public URL above are confirmed; those two are not yet
written down anywhere. Also unverified: that the response sheet actually carries its three tabs
(Responses / Dashboard / Follow-ups). Open the sheet and look before Monday.

## 2026-09-13 (later) — Survey assets moved onto the Unity palette. The QR was off-brand.

The QR shipped earlier today was **navy `#0f2b3d` on white** — the flyer's colour, not the
club's. The logo palette, read out of `assets/linkedin-logo-paper-300.svg` rather than guessed:

| role | hex | where it lives in the mark |
|---|---|---|
| ink | `#101014` | the wordmark ground |
| paper | `#FAF7F0` | the off-white |
| accent | `#FFD300` | the i-dot and the full stop |

Note `03-theset-lockup-reversed.svg` uses **`#FFC426`**, a different yellow. Two golds are in
circulation across the brand assets. Not reconciled — Kenneth's call which is canonical.

**New:** `areas/unity/make-brand-assets.py` regenerates `the-journey-survey-qr.png` / `.svg`
(ink-on-paper, "unity." mark centred) and `the-journey-form-header.png` (1600×400, the Forms
header slot) from the logo files. Nothing is hand-placed.

**Both QR formats decode at 110px** — verified by rasterising and reading the string back, at
688/300/200/140/110. A logo eats error-correction budget, so "it renders" is not the test.

**Two process notes worth keeping:**

1. **The first small-size decode test was wrong, and it failed loudly enough to look real.**
   Chrome `--headless --window-size=300,300` on a fixed 688px SVG **clips** the viewport, it does
   not scale it — so the shot contained a corner of the code and no finder patterns. The control
   (a QR with *no logo*) failed identically, which is the only reason the logo wasn't blamed and
   shrunk for no reason. **Run the control before acting on a failure.** Correct method: render
   once at full size, downscale with PIL, decode that.
2. **The PNG and SVG had separately-written geometry and drifted** — the SVG got a square plate
   (7.8% of area) with module slivers at its edge while the PNG had a tight rectangle. Both now
   derive from one `plate_geometry()`. Two renderers of the same artwork need one set of numbers.

**Not done, and not doable from here:** the Google Form's own theme colour and header image.
`FormApp` exposes **no theme API** — not in Apps Script, not in the Forms REST API. It is a
UI-only setting, so the header PNG has to be uploaded by hand. Steps in the runbook.

## 2026-09-13 (late) — Two speaker credits corrected on the NY deck + agenda one-pager

Kenneth: drop "Asset Management" from Nicole Miles's line (the firm is **Lazard**), and give
Alyssa Hardy her title — **Digital Director**, Teen Vogue.

Both assets rebuilt **from source**, not patched in the binary. The builders live in the
2026-09-13 scratchpad `b51aa952-.../scratchpad/`: `build_pptx.py` (re-skins
`Unity Sohohouse London.pptx` → `Unity Sohohouse NY.pptx`) and `build_onepager.py` +
`render_onepager.sh` (Montserrat-embedded HTML → Chrome `--headless=new --print-to-pdf` →
`NY_ Unity Schedule.pdf`).

One trap in the rebuild: the shipped PDF was **not** what the builder last emitted. A later
session had stripped the two giant `AGENDA` ghost watermarks by editing the PDF content stream
directly, so re-running the builder unmodified would have silently put them back. Folded the
removal into `build_onepager.py` (the two `.ghost` divs are gone from the source) and verified by
diffing `pdftotext -layout` old vs new — the only deltas are the two credits. **When a binary has
been hand-patched downstream of its generator, the generator is stale; reconcile before you
re-run it.**

Alyssa's line now wraps to three lines instead of two; the page still holds one Letter page with
the footer clear. Checked by rasterising the PDF (pymupdf, 150dpi), not the `onepager.png` proof
— that proof is a **viewport** screenshot at `--window-size=612,792` **px** against a 612×792
**pt** page, so it crops ~25% off the right and bottom and always has. Don't read layout from it.

Deck text verified by unzipping the `.pptx` and reading `<a:t>` runs on slides 3 and 4. No
LibreOffice on this box, so no render — the change is ~12 characters on a centred 10pt line in a
7.76in card, nowhere near wrapping.

Previous copies kept as `* (backup pre-title-edit).*` in `Downloads/`.

**Now inconsistent:** `journey-flyer.html` (→ `The-Journey-Flyer-Navy.pdf`, `journey-flyer.png`)
still reads "Lazard Asset Management" and gives Alyssa no title. Kenneth scoped this change to the
deck and the schedule; the flyer is a third asset for the same room and now disagrees with both.

---

## Officer application — LIVE 2026-09-17

The 2026–27 board application. Built by `buildOfficerApplication()` in the *The Journey - Exit
Survey* Apps Script project (appended to Code.gs above the exit-survey builder), owned by
**kenneth.lionel73@gmail.com**. Source of truth for the code is
`areas/unity/officer-application.gs`; runbook is `areas/unity/officer-application-runbook.md`.

**FORM (share this):**
https://docs.google.com/forms/d/e/1FAIpQLSdB66Rh6wklL_LbEbGE9wrnBUdvEirB9uFPxJ9L9Kxmzvba7w/viewform

**SHORT LINK (link in bio):**
https://forms.gle/44bX4S6dSUKa7hM79

**EDIT THE FORM:**
https://docs.google.com/forms/d/1xsqdBy1U-oRNpvg9_MiHoRq5VIBZNaejz4RrSFnh3zQ/edit

**RESPONSES + DASHBOARD + SHORTLIST:**
https://docs.google.com/spreadsheets/d/1y3yvNLls0BrWSkNPJ_n0hkK8HgJ_6-QR4elbLqeiJCA/edit

Six seats, not the package's eight: President · Executive Vice President · Secretary & Treasurer ·
Director of Guest Relations & Membership · Director of Marketing & Media · Head of Communications.
The recruitment copy in §2 of `Unity-Trendsetters-Package.pdf` still says eight and must not be
posted as written — use `areas/unity/recruitment-post-2026-09-17.md`.

Close date currently reads **Sunday 27 September 2026, 11:59 PM** in the form description and the
confirmation message. That was a proposed default, not a ratified decision — change it in the
Forms UI if the real date differs.

Verified 2026-09-17 by loading the published form: all six seats render in both dropdowns, Q1–Q8
and the successor acknowledgment are present. The form is **private until the link is shared.**

### 2026-09-17 (later) — REBUILT SHORT

Kenneth is taking **President**, so it is off the list; the form is now an interest form over the
**five open seats**, not the eight-question instrument. Rebuilt in place by
`rebuildOfficerApplicationShort()` (`areas/unity/officer-application-short.gs`), so the **form URL
and short link above are unchanged** and the Unity banner survived.

Now asks: name · Seton Hall email · which seat (dropdown, required) · any others you'd take
(checkboxes, optional) · why that seat (paragraph, optional). Six items total.

**New response sheet** (the old one's Dashboard/Shortlist were built for the 15-column instrument
and would have read the wrong columns):
https://docs.google.com/spreadsheets/d/13skgTw396FaPHFlSrLhYKGy3efeNPrO2s0HWekeYZ2s/edit
It carries a **By seat** tab — first-choice and also-open-to counts per seat, plus *seats with
nobody interested* in red, and everyone who applied with their why.

The earlier responses sheet (`1y3yvNLls...`) is now **orphaned and empty** — no responses were ever
collected against it. Trash it whenever; left in place rather than deleted without asking.

Open seats: Executive Vice President · Secretary & Treasurer · Director of Guest Relations &
Membership · Director of Marketing & Media · Head of Communications.

### 2026-09-18 — Interview booking layer

Kenneth asked for a Google appointment calendar to run the eboard interviews. **It cannot be
created from code.** Calendar API v3 has eight resources (Acl, CalendarList, Calendars, Channels,
Colors, Events, Freebusy, Settings) and no appointment-schedule resource; Apps Script `CalendarApp`
has no service for it either. Booking pages are UI-only. Also checked and dead: the calendar MCP is
**0/7 authorized** (`google-business` = kenneth.lionel73@gmail.com, `never_authorized: true`), and
Calendly returns **401 Unauthenticated**.

Runbook with the decided parameters: `areas/unity/interview-booking-runbook.md`.
Script for the automatable half: `areas/unity/interview-booking.gs`.

**The free-tier finding that shapes the whole design.** A personal Google account gets ONE booking
page and none of the premium features: no reminder emails, no custom booking-form questions, no
booker email verification, no buffer time, no max-bookings-per-day, no booking-window limits, and
**no multi-calendar availability check**. That last one is the live risk — the schedule only reads
the kenneth.lionel73 Google calendar, while the class schedule lives on Seton Hall's Microsoft 365
(`school-outlook` unauthorized, `ics-school` has no feed URL), so Google will happily sell a slot
on top of a class. Mitigation in the runbook is an evening-only window, flagged as a proposal.

**The missing reminder email is the one that matters against this lane's own evidence** — the
`ce-0018`–`ce-0044` sweep found reminder design the best-evidenced item in either sweep, and it is
paywalled here. Partial free cover: the booking itself puts a calendar invite on the student's
calendar, which fires their own default notification.

Proposed: 20 min, Tue 29 Sep – Fri 2 Oct 2026, 6–9 PM, Google Meet attached. 36 slots against ~25
expected applicants; the headroom is deliberate so the last applicants still find something.

`setInterviewBookingLink()` patches the form's confirmation message to hand over the booking link at
the moment of submit — peak intent, and the only free touchpoint. Note **Forms renders the
confirmation message as plain text and does not hyperlink a URL**, which is why the short
`calendar.app.google` form of the link is the one to paste. `installInterviewInviteTrigger()` emails
each applicant the link on submit; **built, NOT installed** — it is an outward-facing send to real
students and that is Kenneth's call.

### 2026-09-18 (later) — availability grid replaces the booking page

Kenneth chose an availability grid he assigns from, over the self-serve Google booking page.
`areas/unity/interview-scheduler.gs` is the live script; `interview-booking.gs` is marked
SUPERSEDED and kept as the fallback. **Do not run both** — two scheduling paths is how a student
gets two slots and you get neither.

The grid wins back the two things the free booking page could not do. **`.edu` enforcement** —
booker email verification is premium, so a booking page cannot gate on domain at all, while a Forms
text validation can. And **reminders** — each assigned invite carries a 24-hour email reminder and
a 30-minute popup via `addEmailReminder`, which is the `ce-0018`-`ce-0044` sweep's best-evidenced
finding and was paywalled on the booking page.

**Two Forms facts worth not rediscovering.** A checkbox grid's `setRequired(true)` means *every ROW
needs a tick*, so rows must be DAYS and not time blocks — time blocks as rows would demand a
student be free at all three times. And Forms pattern validation is a **contains** test unless
anchored: an unanchored `.edu` passes `me@gmail.com.edu.evil.net`. Both verified.

`previewInterviewInvites()` is a real dry run and is the first declaration in the file, so the IDE's
Run selector defaults to the safe one. It refuses the send on any unresolved problem: an unparseable
slot, two people in the same slot, or a student assigned to a block they did not tick. The `Invite
sent` stamp makes re-running idempotent.

Slot format is deliberately strict — `YYYY-MM-DD HH:MM`, 24-hour. `9/30 7pm` is rejected rather
than guessed at; an invite is not where you find out the year or the AM/PM was wrong.

**Still unsolved, just moved:** nothing in this flow can see the Seton Hall M365 calendar, so
Kenneth can still assign a slot on top of his own class. Eyeballing the dates is the control.
Google Meet is also not attachable via `CalendarApp` — needs the advanced Calendar service.

### 2026-09-19 — Recruitment drive: form re-audited, copy finalised, personal post + off-feed block written

Re-parsed `FB_PUBLIC_LOAD_DATA_` on the live officer form. Five seats correct, close date
`Wednesday 23 September 2026, 11:59 PM`, availability grid present with `Mon Sep 28` / `Wed Sep 30`
columns, email still generic type-102 (no `.edu` gate). The ship copy is true on every claim.

**Drift found:** the grid is **10 rows, not 12** — `11-12 AM` and `2-3 PM` are absent. The 09-18
runbook note saying "8AM–8PM hourly" is stale. No posted copy states hours, so nothing is false, but
don't write "hourly" to an applicant.

**Three things this entry adds to the lane, not just to the post:**

1. **`ce-0001` was never applied to the recruitment drive.** The Journey's highest-leverage asset was
   the unbranded forwardable block, and the recruitment thread had written page copy and IG copy but
   no group-chat block. Written now. **The 09-14 attendees are the warmest applicant pool that will
   ever exist for this board** — they saw the product and were selected once already — and nobody had
   written the direct ask to them. That outranks both LinkedIn posts on applications per minute.
2. **The personal post was missing here too**, though `linkedin-personal-post-2026-09-08.md` §0
   established the law: zero-follower page, real personal network, post natively and never lead with
   a reshare. Written, with a deliberately different opening line (Kenneth taking President) so the
   two posts don't read as one ad twice.
3. **Day-of-week timing does not apply to a zero-follower page.** "Post Tue–Thu morning" governs
   organic feed reach; this page's only distribution is tag notifications + the personal post + the
   off-feed push, none of which are day-sensitive. Holding a Saturday post until Monday trades ~40%
   of a four-day window for a reach effect the page cannot collect. New pattern candidate.

**One unverified integer is blocking the first sentence.** The copy opens with "thirty Seton Hall
students." Thirty is the 09-02 **seat allocation**, not counted attendance — and this lane has **no
post-event entry for 09-14 at all**, so turnout, exit-survey response count, and whether the recap
photograph exists were never logged. Either confirm the number or drop it (the prose survives). The
missing 09-14 post-mortem is a real hole in the lane, separate from this drive.

Paste-ready, zero-friction: `areas/unity/recruitment-paste-2026-09-19.txt` (5 blocks in send order).
Full reasoning appended to `areas/unity/recruitment-post-2026-09-17.md`.

### 2026-09-21 — hours closed on all five seats, page republished, copy retimed to Monday

Two days to close. Three things shipped.

**The role page is complete.** The three `Hours to be set` seats now carry figures, so the
sentence every post has made since 09-08 — *roles, hours, and what each seat is measured on* —
is finally true. Marketing & Media **5–7 plus the whole of an event day**, Head of
Communications **4–6**, Secretary & Treasurer **4–5**. **Kenneth set none of these.** They were
derived from the 8-seat table in `unity-positions-package-2026-09-08.md` using the same ~30%
overlap discount already applied to Guest Relations & Membership (9–13 raw → 7–9 published),
which is also what keeps "GR&M is the largest job on the board" true on the page. Arithmetic is
in `areas/unity/site/README.md`; one word from Kenneth overrides any of the three. Republished
to the same artifact URL as **version 4** — `https://claude.ai/artifact/3TpJ7GrE9ZeDGzqPzrnhVy`.

**The page is still private, and that is now the one blocking item in the drive.** Every block
in the new paste file that carries the page link is dead copy until Share → *anyone with the
link* is set. That is Kenneth's click; nothing here can do it.

**Form re-verified live today**, and it contradicts a line the campaign has been shipping.
Close date `Wednesday 23 September 2026, 11:59 PM`, five seats, `Mon Sep 28` / `Wed Sep 30`
columns, accepting responses — all confirmed. But the email field carries **only Google's
generic email-format check**: no `.edu` regex, no domain gate, no sign-in. The 09-18 design note
claimed a Forms pattern validation was the thing the booking page could not do, and on this form
it was never installed. *"Use your Seton Hall email"* is an instruction we give, not a rule the
form enforces, and no copy may say otherwise. Separately: the applicant-visible title is
**"Eboard Interest (2026–27)"** while the internal document name still says *Officer
Application* — harmless, but don't quote the internal one at a student.

**New paste file: `areas/unity/recruitment-paste-2026-09-21.txt`**, superseding the 09-19 one.
It splits into TRACK A (nothing posted yet — launch + personal post) and TRACK B (the Saturday
blocks already went out — a 48-hour post on a different angle, because in overlapping feeds a
repeat reads as one ad posted twice). Shared blocks run either way. Net-new since 09-19: an
**off-feed email block for faculty / advisor / SGA / the email list** — the Head of
Communications channel, written for the seat that does not exist yet, and the one the lane's own
evidence says produces the marginal attendee.

**Documentation drift fixed.** `site/README.md` described a dark-first page in Anton/Archivo
with hours marked TBC, and `AUDIT-2026-09-20.md` reviews a v2 draft that was replaced. Both now
say what is actually live: Paper ground, Instrument Serif + Source Sans 3, programme grammar.
The audit's pattern-library and slop findings still bind; its §3/§4 description of the page does
not. **An audit outlives the draft it audited — date the artefact it reviewed, not just the
review.**

**Still open, unchanged and still the highest-value item:** there is no 09-14 photograph, and no
post-mortem entry for 09-14 at all. `site/build.py` will splice plates from `site/photos/` the
moment one exists.
