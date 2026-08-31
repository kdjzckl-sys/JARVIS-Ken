# App UI — run log

> One entry per session, appended newest-last.

## 2026-08-30 — lane opened, and its first measurement indicts today's own work

Opened alongside `mobile-shipping/`. The split: that lane is *getting the app
into a store*, this lane is *what any phone app owes its user*. Neither is
`altego-ui`, which owns what Alt. Ego specifically should look like.

### The premise, verified rather than assumed

A WebView is not a browser tab, and the differences cluster exactly where a
designer touches last:

- **`env(safe-area-inset-*)` reports `0px` on Chromium WebView below 140.** Not
  an error — zero. **The `env()` fallback does not save you**, because the
  variable is *defined*, just wrong, so the fallback never fires. A defaulted
  `env()` reads as defensive and is not.
- **The keyboard's bottom inset is not reported correctly**, with a fix slated
  for Chromium 144. Every bottom-anchored text input is exposed.
- **Two viewports** — layout and visual. `100vh` is the layout one. Anything
  pinned to the bottom of what the user can *see* needs the visual viewport.

Alt. Ego uses `env(safe-area-inset-*)` in **6 places**, including the mobile tab
bar and the Brotherhood Roll's docked row built earlier today. On an affected
WebView both silently lose their safe-area term.

### The first audit, and it finds my own work

Wrote `touch-target-audit.js` and ran `auditAllScreens()` at **414 × 896** across
every world and sub-screen — 20+ surfaces, de-duplicated by selector.

**36 tappable elements are under 48px. All 36 are under 48px in HEIGHT.**

Worst offenders:

| where | size | what |
|---|---|---|
| `bro/house` | **15 × 15** | the commitment checkbox |
| `astra/field` | 26 × 26 | close `×` |
| `bro/house` | 66 × **17** | "Withdraw" |
| `bro/house` | 84 × **17** | "Submit proof" |
| `astra/reflect`, `higher/mentor` | 40 × 40 | mic buttons |
| `bro/roll` | 78 × **28** | **"Circle" / "House" scope tabs — built today** |
| `higher/library` | 172 × **13** | "Explore by archetype →" |

Two things worth saying plainly about that table.

**First: I shipped two of them this session.** The Roll's scope tabs are 28px
tall because I styled them as a square-cornered material detail and never
measured the box. The whole lane's stated rule — *measure the box, not the
render* — was violated by the person writing the rule, on the same day, which is
a fair indication of how easy it is.

**Second: the accountability board is the worst surface in the app**, and it is
the one where a mis-tap costs the most. A 17px-tall "Withdraw" sitting next to a
17px-tall "Submit proof" is not a cosmetic problem — those two actions mean
opposite things, and at 17px with a 10–14mm finger pad the user cannot reliably
choose between them. That is the finding, not the count.

### Why a single-screen audit would have missed it

Running the audit on the landing screen alone returns a handful. The app keeps
every sub-screen in the DOM and hides it, so `offsetParent` filtering is
mandatory and driving every screen is mandatory. **A single-screen audit
under-reports this app by roughly 5x.** Same shape as the accent-leak lesson
from earlier today: the tool's *unit* and the tool's *coverage* both have to be
checked before quoting its number.

### Not fixed, deliberately

Nothing was changed. 36 targets across four worlds is a design pass with real
regression surface, and it lands on surfaces (`astra/shadow`, `higher/library`)
that other work has settled. It goes in the queue, ranked, with the
accountability board first because that is where a mis-tap is destructive rather
than annoying.

Sources: [capacitor-community/safe-area](https://github.com/capacitor-community/safe-area) ·
[Android Developers — window insets in WebView](https://developer.android.com/develop/ui/views/layout/webapps/understand-window-insets) ·
[Material Design 3 — accessibility structure](https://m3.material.io/foundations/designing/structure) ·
[LogRocket — accessible touch target sizes](https://blog.logrocket.com/ux-design/all-accessible-touch-target-sizes/)


## 2026-08-30 (later) — 36 under the floor to 0, and the tool was wrong twice

Fixed the whole audit, ranked by consequence. Also had to fix the **audit tool**,
which was wrong in both directions — the more useful half of the session.

### The board, because a mis-tap there is destructive

`Complete` and `Miss` were adjacent **17px-tall** buttons, and `Miss` was the
**narrowest control on the surface at 38px wide**. Those write opposite
outcomes, and a false `Miss` lands in `computeUserStanding()`'s **reliability**
axis — weight **0.30**, the heaviest — plus recovery. A slip there does not
annoy the user, **it corrupts a score he earned.** That is the finding; the
pixel count is just how it was found.

All three actions are 48px now, with **12px separating the affirmative from the
destructive** — spacing as a safety control, not a rhythm choice.

**The first attempt was wrong and the measurement said so.** Giving the buttons
real height squeezed the commitment **text** into a 3-line column: the content
losing to the controls, which is the wrong trade even though every target
passed. Wrapping the action group onto its own full-width line on phone gives
the text back one line and the row back its original height. **97px now vs 96px
before — the density argument for tiny buttons was never real.** The row was
already 96px tall; there was room the whole time.

### There were already TWO floors, and the older one was winning

The file contained a prior touch-target pass — `/* 5. Touch targets — iOS HIG +
Android Material minimum: 44×44px */` — setting **44**. Two problems:

1. **The premise is wrong.** 44pt is the iOS figure alone; Material 3 is 48dp.
2. **It sits later in the sheet**, so at equal specificity it won on source
   order and quietly held everything at 44 — which is why a newly added 48px
   rule appeared not to work at all.

Corrected in place and consolidated: **one block decides the floor.** Same
principle as the accent tokens earlier today, learned the same way. *A second
opinion about a floor is worse than either opinion.*

### The tool was wrong in both directions

**Too strict.** v1 measured `getBoundingClientRect()` alone, so a control with a
small visible box and a large hit area — the correct shape for a small
affordance, via a transparent `::before` — was reported as a defect forever.
That is how a tool trains people to ignore it. v2 probes the **effective** hit
area with `elementFromPoint`, walking outward from the centre, and reports box
and hit separately.

**Too loose.** v2 then flagged the Field Map's close button as `COVERED` —
unreachable. It is not: the panel is **shut**. `.field-detail` hides with
`opacity: 0; pointer-events: none` rather than `display: none`, so it stays in
layout and `offsetParent` is truthy. **Three different visibility tests exist
and they are not interchangeable** — `offsetParent` is *layout*, opacity and
visibility are *paint*, `pointer-events` is *interaction*. A touch-target audit
cares about the third. v2.1 skips anything inside a non-interactive ancestor.

**And `elementFromPoint` works in viewport coordinates**, so an off-screen
element returns `null` — which reads exactly like "covered by something." That
cost the most time today: it made a working checkbox fix look completely broken,
including at its own centre. Every probe now scrolls the element into view and
reports `UNKNOWN` rather than a pass when it cannot place it.

### Result

**36 flagged → 0 real defects**, 21 screens, zero JS errors. One `UNKNOWN`
remains (`.commitment-checkbox`, whose auto-scroll fails inside its container);
verified by hand — ±20px in all four directions resolves to the checkbox, ±30
hands off correctly to its neighbours.

**Known false positive, do not chase it:** the clipped-text check reports
`field-detail-close` and `commitment-checkbox`. An absolutely-positioned
`::before` larger than its parent inflates `scrollWidth`, so a hit-expanded
control always trips a `scrollWidth > clientWidth` test.

Evidence: `evidence/2026-08-30-board-touch-targets.png`.

## 2026-08-30 (third) — hover on touch: one half empty, one half real

**Hover-only REVEALS: verified empty.** Scanned every rule pair where a base
selector sets `opacity <= 0.35` and its `:hover` raises it. Exactly one match —
`.world-portal::before`, the decorative radial glow behind a world portal. The
portal itself is fully visible; only the glow is hover-gated. Nothing is
*unreachable* on a phone because it hides behind hover. The queue item assumed
a problem that is not there, which is worth recording as a result rather than
quietly dropping.

**Sticky hover: real, and completely unguarded.** There are **73 `:hover` rules
in the file and not one hover-capability query** — `grep -c "hover: hover"`
returned **0**. On a touch device `:hover` applies on tap and *stays* applied
until you tap something else, so a card you tapped sits visibly displaced
afterwards. That reads as a rendering bug, not as a hover state.

Colour and border hovers sticking are barely perceptible; the ones that **move
things** are the visible defect. Eleven rules change `transform` or `box-shadow`
on a real element (pseudo-element glows excluded — they cannot look stuck, they
just look lit). Those are neutralised under `@media (hover: none)`.

**`hover: none` rather than `pointer: coarse`, deliberately.** A device can have
a coarse pointer *and* real hover — a TV remote, some stylus setups — and a
laptop with a touchscreen has both, where keeping hover is correct. The query
that means "cannot hover" is the one that means "phone".

Verified: the guard resolves at runtime as `(hover: none)` over 13 selectors,
21 screens walked, zero JS errors.
