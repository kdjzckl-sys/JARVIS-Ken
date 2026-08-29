# Alt. Ego UI — study queue

> One study target per line, ranked. Top uncommented line goes next.
> Consumed entries get `# `-commented with a `[done YYYY-MM-DD]` stamp.
> In lane: UI/UX/visual craft for the Alt. Ego product surfaces ONLY.
> Out of lane: marketing creative (that's ferrari/midas), competitor GTM
> (bugatti), video production (pagani). If a find is about how a competitor
> *markets*, it belongs in `areas/alt-ego/pattern-library.jsonl`, not here.

## P0 — blocks everything downstream

# Environment-plate pipeline: can archetype-art be split into 3 parallax layers reliably and free?  [done 2026-08-22 - CONDITIONAL PASS: technique works, 4/12 art qualifies. See art-spec.md]

# Type system decision for the app: Fraunces vs Cormorant Garamond vs a third.  [done 2026-08-22 - DECIDED: Fraunces + Inter Tight. Cormorant fails. See type-decision.md]

# Archetype set regenerated to spec.  [done 2026-08-23 - 12/12 in portraits-v5/, 11/12 on the raw generated region. Cloudflare Workers AI. See regen-status.md]

# Wire the archetype art into the app.  [done 2026-08-23 - three surfaces live: reveal ambient layer, Astra/Archetypes tile on primary + secondary, nav avatar. `assets/archetypes/` + ARCHETYPE_ART_FOCUS in the app. See wiring-notes.md]

# Recompose `explorer`.  [done 2026-08-23 - was the only archetype showing nothing above the phone panel. Regenerated with a per-archetype FRAMES override (the shared FRAME forbids the high light it needed); kept exp-take2. Focus .75 -> .66. Now mid-pack at meanL 12.6 in the visible band, though as a soft haze rather than a hard shape - lit% is still 0.0 at a 25/255 threshold.]

# Recompose `lover`.  [done 2026-08-23 - was meanL 1.0 / 0.51% bright above the phone panel. Four variants: A tall column, B heart outline (rejected outright - Valentine cards on lit stage sets, wrong register and they broke the void), C v5's composition with a narrow rising beam (right image, still only 0.34% bright), D the same beam made brilliant. Kept lov-d3: bgL 0.0, 4.89% bright, above warrior's 2.09%. Focus .67 -> .72.]

# Phone-panel sweep closed.  [2026-08-23 - all twelve now put something in the band above the panel. `explorer` (12.6/0.00%), `hero` (25.2/0.00%) and `innocent` (13.5/0.13%) carry broad glows rather than bright shapes, which is a legitimate second way to read; none are blank. Re-measure with BOTH mean and >120 coverage if the frame scaling or the panel position ever changes.]

# Gold, closed.  [done 2026-08-25 - both crowns gone. `rebel` -> reb-x2 (broken violet-stone circlet above the head), `sovereign` -> sov-y1 (no crown at all; the throne carries the house). Shipped as portraits-v7. NOTE: the gold-audit metric did NOT fire on the crown it was written for (1.1% vs a 12% threshold, ui-0033) - the call was made by eye, and that metric is known-blind to a single small bright object until it counts connected components.]

# Christian cross on `sovereign`.  [done 2026-08-25 - v6's crown carried a cross finial. Two 08-24 takes that dropped the noun "crown" came back bare-headed (ui-0034); `circlet` fixed it in one pass.]

# Shadow-archetype art.  [done 2026-08-28 - APPLIED, variant D. The shadow renders the PRIMARY's own portrait under grayscale(.85) contrast(1.22) brightness(.52); `#arch-deep-shadow` gained the `.arch-portrait` element it never had, so the dead `.shadow-card .arch-portrait` CSS finally matches something. Neither of the two framings was right - no new cast, and not type-only. Zero generation, no new cast collisions, no more irreproducible one-offs out of a seedless generator. Also fixed the lead line, which was printing `shadow_watch` verbatim - the same string the "Watch for" cell below already showed. Evidence: evidence/2026-08-28-applied-shadow-card-414.png]

# Apply the type decision.  [done 2026-08-24 - Fraunces + Inter Tight on BOTH surfaces, one identical variable-range font URL, `--display`/`--serif` aliased so neither file can drift again. 16 sub-400 running-text rules raised. Measured first (`swap-delta.py`): the site's sans swap is free (12% NARROWER), the app's serif swap costs +22% line length. Verified against a served pre-migration baseline: 87/87 nodes, zero clipping at 1036px and 414px, 3 re-wraps. Detector proved by canary. See type-decision.md.]

# Reveal essence line rhythm.  [done 2026-08-28 - CLOSED BY THE COPY REGISTER, no type touched, exactly as recommended. Measured live in the real reveal screen: on PHONE the twelve go from a ragged 2/3/4 (`essence`) to a flat 3 across all twelve (`reveal_line`); desktop unchanged in kind. The stored `clamp(16px, 2.2vw, 21px)` was never applied and should not be - it was measured against the pre-plate column and was desktop-only. Sentence length was the lever. Table: evidence/2026-08-28-line-rhythm-measured.json. MEASUREMENT TRAP recorded there: force-unhiding the reveal's ancestors to measure reports the same 302.7px width and the WRONG wrap (3 of 12 read as 4 lines) - drive `showScreen('reveal')` and measure in place.]

Palette token values, still split. The type tokens are now consolidated; the COLOUR tokens are not. `index.html` and `alt-ego-app.html` still ship different values for the same roles - `pearl` is 148 degrees apart (warm cream vs cool lavender-white), `void` is violet-tinted in the app and neutral on the site. `tokens-actual.md` flags this as a brand call, not a bug to patch silently, so it was deliberately left alone. This is the remaining half of migration step 5.

# Pad arithmetic.  [SETTLED 2026-08-25 - the pad is 608 rows, not 800; wiring-notes did the arithmetic on the raw square without the 1216 upscale. Band re-MEASURED in the live app, not re-derived: fractions 0.342-0.582, panel top y=250.4 (Fraunces moved it up 14px), so the phone-visible strip is RAW y13-381 -- the top 36% of the image, ~4x wider than the 96px the lane was designing against. See wiring-notes Addendum 5.]

The plate gate is not the ship gate - USE THE FULL TOP 36%. The platability top-band check fails content in raw y0-307; the phone SHOWS raw y13-381. Same pixels, opposite signs, +0.42 correlated on the shipped set. `explorer` cost four takes and a `FRAMES` escape hatch fighting this and still measures 0.00% lit. `take-audit.py` now treats plateTop as advisory. Next composition work should place the subject in the top third ON PURPOSE. Revisit the `FRAMES` overrides for `explorer` and `lover` - they may be unnecessary now, but do not touch them until something else forces a regeneration (there is no seed, so any re-run is a new image).

# Copy register: aspirational vs unflinching.  [done 2026-08-28 - UNFLINCHING. Twelve `reveal_line` fields on ARCHETYPES, each derived from that archetype's own `shadow_watch`; the taxonomy is untouched and no `essence` string was edited. It is a NEW field, not a rewrite, because `essence` is a strength clause concatenated into "...where this strength becomes a wall" on four other surfaces - overwriting it would have made those say the wall twice. Standing rule from this: IDENTITY-CLAIM surfaces take `reveal_line`, COMPOSED insight sentences keep `essence`. Corroborated three times before the call (ferrari 07-28, maybach 07-29, GUIDb sweep 08-25). Closes the "copy register" flag that had been open on the daily brief since 07-28.]

## P1 — the three registers

# Game UI Database sweep.  [done 2026-08-25 - swept by SCREEN CATEGORY, not by hex: Character Intro (223) = Astra, Skill Tree (704) = Higher-Self, Leaderboards (593) = Brotherhood. ~30-40 read closely each. Hex filtering was skipped deliberately - the brief asks for rules, and palette is the thing that is explicitly NOT doing the work. Result is `registers.md`: worlds are separated by MATERIAL, permitted-simultaneous-truths, and USER ROLE; density/motion/type/light are downstream of those (ui-0038). Note the hexes in the old line were the stale site values anyway - see tokens-actual.md.]

# Diegetic framing for Astra.  [answered 2026-08-25 by the same sweep - did not need its own pass. The reveal's missing ingredient is a MATERIAL: in the corpus a name is always a physical object (inked on vellum, painted on a wall) lit by the scene's own light. Alt. Ego's diegetic object is already in the product - THE CHART, as a surface the reveal happens on. See registers.md + ui-0039.]

# Astra's material — the chart plate.  [done 2026-08-28 - the reveal now happens ON a struck plate with the chart face engraved into it; real placements marked from localStorage, nothing drawn when there is no chart. Face size swept 100-172% at two widths and set by measurement (112% base / 136% phone) - the last values showing marks with zero on the type. Marks moved r=66 -> r=87 onto the outer graduation band. Fixed a latent `justify-content:center` overflow bug that was clipping the sigil to -107px, unreachable. See state.md 2026-08-28.]

# Higher-Self's material.  [done 2026-08-29 - the PATHWAY, not the Field Map. registers.md prescribed the Field Map and was wrong on a factual point: it lives in ASTRA (data-astra-sub="field") and is an identity constellation read by a witness - moving progression onto it would have broken the register it already serves. Shipped: state.pathwayView (where you ARE vs what you are LOOKING AT, and selection never writes pathwayPhase), a gate panel that reads the SELECTED phase (locked = "what it costs" with a to-go column; cleared = what it required, as history), an always-on standing row in tabular figures, a pannable map with the rail outside the scroller, and keyboard/SR on every node. TWO REAL BUGS FOUND BY BUILDING IT: at 414px phases 5-7 were INVISIBLE (overflow:hidden + flex:1), and a cleared phase rendered LIVE gate values so a lapsed streak read "+7 to go" under a heading saying "cleared". Evidence: evidence/2026-08-29-hs-pathway-*.png]

WORLD ACCENTS ARE CROSS-WIRED - Kenneth's call, staged 2026-08-29. Four rule pairs in the app assign Higher-Self=magenta and Brotherhood=cyan; principles.md assigns Higher-Self=cyan and Brotherhood=gold. So the build contradicts the spec on two of three worlds, and Higher-Self has been wearing a purple that sits next to Astra's violet - a large part of why "the three screens are the same screen". Only the .hs-instrument scope was corrected; fixing all four pairs puts Brotherhood on cyan alongside Higher-Self unless Brotherhood moves to gold, and gold's status in the UI palette (it was retired from the CAST on 08-25) was never stated. Same class of open split as pearl/void. Rules are at .world-header-eyebrow, .world-subnav-tab.active, .dash-card-label, .dash-card-meta.

Brotherhood has no material. Astra has one (the plate, 08-28), Higher-Self has one (the instrument, 08-29), and lock 2 asks for three. Per registers.md this one is a BUILD problem, not a research problem: all 593 leaderboard screens rank a single scalar and the corpus has no second axis that outranks the first, so the form has to be invented. The three structural rules that DO transfer are a GLOBAL/LOCAL reference-group toggle, your own row always pinned, and a season clock so standing decays. Run accent-leak-probe.js on it before styling anything.

Reveal-sequence teardown: Mobbin Flows on result-reveal sequences (personality, health, finance onboarding). Specifically the pacing of anticipation — how long the build, how the payload lands, what is withheld. Note: a direct web sweep for this returned nothing usable; it has to come from watching real flows, not from articles.

## P2 — technique, once the registers are set

Grain + depth stack: build one reusable layer recipe (feTurbulence grain → gradient field → vignette mask → parallax transform) as a testable component. Measure paint cost on a mid-tier Android through Capacitor before it goes near a real screen.

View Transitions API for world-to-world travel: crossing between Astra / Higher-Self / Brotherhood is the single most important motion in the app under lock 2. Verify current cross-document support and the Firefox flag state firsthand — do not trust a 2026 blog post about browser support.

Scroll-driven animations for the Astra reveal scroll: replace any JS scroll listener with `view-timeline`. Compositor-run matters more on Capacitor than on desktop.

## P3 — surfaces, once the system exists

Higher-Self instrument register: what a commitment / streak / course-progress screen looks like with finance-native restraint and zero gamification texture. Hard constraint — no confetti, no emoji, no cartoon mascot. The whole category does the opposite, which is the opening.

Brotherhood's two status axes — NOW A BUILD PROBLEM, STOP SWEEPING (2026-08-25). One rank earned by performing, one title earned by carrying someone, and the carrying-title must read as *higher* status or nobody carries. All 593 leaderboard screens rank a single scalar; the corpus has no second axis that outranks the first (ui-0040), which matches Ferrari 2026-07-28 on the competitor cohort. Take the three structural rules that DO transfer — a GLOBAL/LOCAL reference-group toggle, your own row always pinned, and a season clock so standing decays — and invent the rest.

Brotherhood share artifact: visual, exportable, dated, fires on every kept commitment, carries a relationship in it. Explicitly NOT a Wrapped. Constraint set from the Finch negative result (Ferrari, 2026-07-28).

Empty and losing states: the member who is currently behind is the one who churns. Every competitor designs the winning state. Design the losing one first.
