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
