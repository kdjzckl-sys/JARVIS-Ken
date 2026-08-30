# Alt. Ego UI — run log

> One line per completed run, appended newest-last.
> Format: `- YYYY-MM-DD — <topic> → <artifact> (mode: <sweep|decode|technique|audit>)`

- 2026-08-22 — Lane opened. Vision locked with Kenneth (cinematic world / three distinct worlds / CSS-only motion / app-first). Source list built and verified; 4 patterns seeded. Found live drift: site and app ship two different type systems. → areas/learning/altego-ui/principles.md (mode: sweep)

- 2026-08-22 - P0-A environment-plate test. 3-layer CSS parallax PROVEN (no WebGL, no segmentation, no alpha in source) - but only 4/12 portraits qualify. Wrote the platability gate + art spec. -> art-spec.md, platability-gate.py, evidence/ (mode: technique)
- 2026-08-22 - P0-B type test. Measured 10 candidates at 17px on void. Cormorant Garamond FAILS (0.67px hairlines, smallest x-height) and is what the app ships. Decided Fraunces + Inter Tight, one system. -> type-decision.md, type-probe.py (mode: technique)

- 2026-08-22 - Archetype regeneration, run 1. INCOMPLETE: 8/12 generated, 8/8 pass the gate (vs 4/12 before); all dark, all aurora, all 1216x1824. But the PS1 low-poly spine was lost and `sovereign` rendered a literal face - gate-green, brand-wrong. Prompt fixed (STYLE now leads); not re-run. Blocked: HF credits depleted + ZeroGPU queue full; Pollinations now SANA-only (licence-blocked). -> regen-status.md, portraits-v2/ (mode: technique)

<!-- runs appended below -->

## 2026-08-22 — regeneration runs v3 and v4

HF credits reset; re-ran the full set with the corrected style-first prompt.

- **v3**: 12/12 generated, 10/12 gate-pass. Style-first restored facelessness
  (10/12) but only 4/12 kept the low-poly spine. Diagnosed: "tiny distant
  figure" satisfies the gate by emptying the frame, and a 40px subject cannot
  carry a faceted silhouette. Also spawned stray photoreal second figures.
- **v4**: framing changed to "fills the lower half, close and large"; palette
  constrained positively ("strictly violet white and black"). **4/4 generated
  are faceted, faceless, violet and present** — decisively the right recipe.
  Credits ran dry after 4. 3/4 gate-pass; `magician` fails only because its
  lattice legitimately occupies the top band.

Findings logged as ui-0011 (a gate that measures absence is gamed by more
absence), ui-0012 (identity needs pixels), ui-0013 (constrain positively on
distilled few-step models). Full write-up in `regen-status.md`.

**Blocked on**: HF monthly credits, for the remaining 8 in v4.

## 2026-08-22 — read the actual product

Ran `alt-ego-app.html` via its built-in `?demo=1` shortcut and inspected all
three worlds. Three findings, all of which change what this lane should do next:

1. **Zero images in the app.** `img` count is 0; no reference to
   `archetype-art/` or `portraits/` anywhere in the 857KB file. The archetype
   art has no consuming surface yet (ui-0015).
2. **The documented palette is not the shipped palette.** No `--aurora` exists;
   the app uses `--violet #9D7FFF`, `--cyan #6FE2FF`, `--gold #E8B84B`, and
   every neutral is violet-tinted. `pearl` is 148° off. Corrected in
   `principles.md`, `art-spec.md` and `platability-gate.py`; full table in
   `tokens-actual.md` (ui-0014).
3. **The type decision is unapplied.** The app still loads Cormorant Garamond
   + Inter Tight. Fraunces is not in it.

Also visually confirmed lock 2's problem first-hand: the three worlds share one
layout, one type pairing and one card treatment. Only the accent hue changes.

## 2026-08-23 — archetype set complete (v5, Cloudflare)

Kenneth supplied Cloudflare Workers AI credentials. Same FLUX.1-schnell,
Apache-2.0, free tier. The v4 prompt transferred unchanged.

**All 12 generated in one pass, one prompt, one provider, 51 seconds.**
12/12 pass the gate as shipped; **11/12 gated against the generated region
only**, which is the honest number — the 2:3 pad synthesises the top band the
gate inspects (ui-0018).

Cloudflare's binding accepts `prompt` only: no `seed` (so the set is **not
reproducible** — these takes are the takes) and no `width`/`height` (always
1024×1024, padded upward to 1216×1824 by a variance-adaptive edge extension).
Probed rather than assumed (ui-0017).

Open: `magician` fails for the third run running — its subject reaches the top
edge, so there is no void to extend and no pad can fix it. Recompose lower or
ship it square. Gold still appears on two crowns and a lantern.

Set is `areas/alt-ego/archetype-art/portraits-v5/`. Full write-up in
`regen-status.md`; every rejected route in `image-routes.md`.

## 2026-08-23 — the art is in the product

Until now the set had no consuming surface: `alt-ego-app.html` contained zero
`<img>` tags and no reference to `archetype-art/`. It now carries the cast on
**three surfaces** — the reveal screen as an ambient full-bleed layer, the
Astra/Archetypes primary and secondary cards as a 2:3 tile, and the nav avatar
as a focus-corrected square crop.

Twelve JPEGs at `assets/archetypes/`, **333KB** total (down from 1378K of
PNG), referenced by relative path rather than inlined — the app stays a single
file that works from `file://` when the folder travels with it. **216
insertions, 2 deletions.** No config or build changes: production already
serves `/assets` recursively and `build-www.mjs` already copies it into the
Capacitor bundle.

Verified in a real browser at desktop width and at 414px. The missing-asset
fallback was tested properly — the first test was defeated by Chrome's disk
cache and proved nothing (ui-0022).

Three things stayed broken on purpose. `explorer`, `magician` and `jester` sit
too low in frame to clear a phone's meta panel, which starts at 38% of the
viewport; scaling harder costs horizontal framing rather than fixing it, so
they need recomposing. The shadow card is art-less because the twelve shadows
are an uncreated cast, and lending them their pair's face would invert the
point. Full write-up in `wiring-notes.md`.

## 2026-08-23 — three portraits realigned to the app's own houses (v6)

Kenneth asked whether the portraits matched the app, specifically the names.
Keys matched 12/12 exactly. The *symbols* matched 9/12: the subjects had been
written from the archetype names alone, never from the app's house language,
so `sage` carried a lantern instead of the Open Eye, `magician` a lattice
instead of the Hidden Lever, `hero` stairs instead of the Rising Sun.

Regenerated. Round one failed all three — the model has no low-poly vocabulary
for "aperture", "lever" or "disc rising behind", and returned a cone, a blade
and a halo. Round two replaced each abstract noun with its geometry and landed
all three (ui-0023).

Selected on the **generated region**, not the shipped image: `hero` takes 4 and
6 scored 27.4% and 20.0% top band against an 18% threshold while all nine
passed the shipped gate at 0.0% (ui-0018 again, now load-bearing rather than
noted).

`portraits-v6/` is v5 with three files swapped; v5 is intact and, without a
seed, unrecoverable if it were not. Shipped set now **265KB**. Focus values
updated in the app (sage .66, magician .70, hero .74) and the nav crops
re-rendered offline to confirm all three read at 140px.

Two defects closed as side effects: `magician` is paddable to 2:3 for the first
time in four generations, and the gold count dropped from three surfaces to
two crowns. Full detail in `wiring-notes.md`.

## 2026-08-23 — the phone-panel sweep, closed

`explorer` then `lover` were recomposed, in that order, because fixing the
first exposed the second. Both needed a generator change rather than a better
prompt: the shared FRAME puts every figure below the strip a phone actually
shows, so the generator grew `FRAMES`, a per-archetype override. Ten of twelve
still use the shared frame.

`explorer` kept exp-take2 (focus .75 -> .66), `lover` kept lov-d3 after four
variants (focus .67 -> .72). The heart variant for `lover` was rejected whole:
the House of the Open Heart made it the literally correct symbol, and every
take came back a Valentine card on a lit stage set.

All twelve now register above the panel. Three of them — `explorer`, `hero`,
`innocent` — do it with broad glow rather than bright shape, which is why the
audit reads mean and >120 coverage together (ui-0026, and ui-0027 for the take
that passed the eye and failed the measurement).

Shipped set 266KB. `portraits-v6/` now differs from v5 in five files:
sage, magician, hero, explorer, lover. v5 intact.

## 2026-08-24 — the type decision is applied; the drift is closed

The last P0 that was *decided but not shipped*. Both surfaces now run one type
system: **Fraunces display + Inter Tight body**, one identical Google Fonts URL,
`--display` and `--serif` resolving to the same face in both files.

The swap was measured before it was made. `swap-delta.py` reports the two
numbers that decide whether substituting a family is safe — apparent size and
line length — and they disagreed sharply:

- the site's **Space Grotesk → Inter Tight** is a free win: 15% larger x-height
  and **12% narrower** lines, better on both axes at once;
- the app's **Cormorant → Fraunces** costs **+22% line length** at the same
  font-size, which is the number that actually breaks layouts (ui-0029).

So the app was the risk, and it was checked against a byte-for-byte
pre-migration baseline served beside it — 87 leaf text nodes, 87/87 matched by
DOM path, at 1036px and 414px. **Nothing clips.** Three elements re-wrap; the
one that matters is `.reveal-essence`, 2 lines → 3, on the reveal screen.

The zero-clip result was not trusted on sight. A canary forcing every Fraunces
surface +40% made the detector fire on `.world-portal-name` — so the detector
works and the migration really is clean (ui-0030, the ui-0022 lesson reapplied).

The before/after at 414px is the unplanned finding: Cormorant gave display and
body the same visual weight, so nothing read as a title. Fraunces separates
them. A decision taken purely on hairline legibility bought lock 1 as a side
effect (ui-0031).

Open for Kenneth: whether the reveal's essence line should be scaled back to
its old two-line rhythm. Full detail appended to `type-decision.md`.

## 2026-08-25 — the two crowns, closed (v7)

The last open P0 on the art: `rebel` carried Brotherhood's gold inside Astra's
cast, and `sovereign` wore a **Christian cross finial** — a specific religious
claim in a secular identity product, and nothing any prompt asked for.

Five takes were already on disk from 08-24 and had never been selected. Both
sovereign takes failed on craft, not palette: dropping the noun "crown" to
escape its cross prior removed the head ornament **entirely**, and one take
lost the flat-shaded PS1 spine with it (ui-0034). Re-ran sovereign four times
with `circlet` — the noun `rebel` had already proved renders a bare stone ring
— and it landed, along with a far better throne than any prior generation.

Shipped **`portraits-v7/`** = v6 with two files swapped: `rebel` ← reb-x2,
`sovereign` ← sov-y1. v6 and v5 intact; there is still no seed.

- `rebel`: broken violet-stone circlet suspended **above** the head, one
  fragment adrift. Band presence 41.7 mean / 15.19% lit — the most visible
  image in the cast by 5x, which is worth watching if the reveal ever gets
  tighter typography over it.
- `sovereign`: no crown at all now. The house symbol is the Iron Throne and
  the throne finally carries it — high back, broad armrests, stepped dais.
  The circlet rendered as a collar rather than on the head; accepted, because
  it removes the two-crowned-figures collision with `rebel` permanently.

**`reb-x3` was rejected despite being the best take on palette** — its ring
encircles the head, and `hero` already owns a violet disc directly behind the
head, so at a 140px nav crop they would read as the same image (ui-0035). The
defect under repair was itself a cast collision; trading it for a new one is
not a fix.

Three things closed as side effects. The gold audit's salience metric **does
not fire on the crown it was written for** — 1.1% against a 12% threshold
(ui-0033), so the gold call was made by eye and the metric is now known-blind.
The shipped assets turned out not to be the portraits at all but 800x1200 q80
progressive JPEGs, a recipe written down nowhere; recovered byte-exact and
scripted as `ship-art.py` (ui-0036). And `take-audit.py` now prints the three
measurements that decide a swap in one table, so a selection can no longer be
made on one number.

Focus values moved: **sovereign .51 → .59, rebel .64 → .66**. Verified in a
real browser at 414x686 on both surfaces (`evidence/2026-08-25-reveal-*`), and
the nav crops offline at 140px. Shipped set 276KB.

**Settled in the same session** (it was flagged as open first, then closed).
The pad is **608** rows, not 800: `pad_to_23` upscales the square to 1216
before padding, and the notes did the arithmetic without the upscale. The band
was then re-MEASURED in the live app instead of re-derived — panel top is
y=250.4, not 264, because the Fraunces migration moved it up 14px — giving a
phone-visible strip of **raw y13–381, the top 36% of the image**, roughly four
times the 96px the lane had been composing against.

The bigger finding is what that exposes. The platability gate fails content in
raw y0–307; the phone SHOWS raw y13–381. Same pixels, opposite requirements,
**+0.42 correlated** across the shipped twelve — positive because both read the
same region, which is exactly why no image can satisfy both. The gate was
answering a parallax-plating question that has never shipped, and the shared
prompt FRAME was written to obey it. `explorer` cost four takes and a new
generator escape hatch fighting that, and still measures 0.00% lit (ui-0037).

`take-audit.py` now reports `plateTop` as advisory, blocks only on what can
actually stop a ship, and reports `padEdge` — the top-8-row variance that
`pad_to_23` genuinely depends on — in its place. All twelve are clean under it.
`platability-gate.py` is untouched: it answers its own question correctly.

## 2026-08-25 — the three registers, pressure-tested (lock 2)

First run in this lane that attacks **lock 2** instead of the art pipeline
under it. Swept Game UI Database by screen CATEGORY rather than by hex —
Character Intro (223) for Astra, Skill Tree (704) for Higher-Self, Leaderboards
(593) for Brotherhood, ~30–40 read closely in each. Hex filtering was skipped on
purpose: the brief asks for the rules, and palette is precisely the thing that
is not doing the work.

Deliverable is **`registers.md`**. The register table in `principles.md` is not
wrong — it is downstream. What actually separates one world from another is
**what the interface is made of**, **how many things may be true at once**, and
**what the user IS on that screen** (witness → operator → competitor). Density,
motion, type and light fall out of those three. Alt. Ego separates its worlds by
accent hue alone, which is the whole of why lock 2 is failing (ui-0038).

Two queue items closed as a side effect and one moved lanes:

- **Astra's diegetic object is answered** and did not need its own pass. In the
  corpus a name is always a physical object — inked on vellum in Bayonetta,
  spray-painted on the wall behind the character in Borderlands — lit by the
  scene's own light. Alt. Ego's object is already in the product: **the chart**,
  as a surface the reveal happens *on*. The reveal reads as a webpage because it
  is type on a dark div (ui-0039).
- **The copy register is now an evidence question, not a taste question.** The
  reveal format is invariantly name + a short declarative claim, and the claim
  is usually unflattering: "BROUGHT A KNIFE TO A GUN FIGHT", "21 KILLED BY AGE
  21". Ferrari's aspirational → unflinching recommendation is corroborated.
  Still Kenneth's call; the evidence is now on one side of it.
- **Brotherhood's two status axes move from the research queue to the build
  queue.** All 593 leaderboard screens rank a single scalar; nothing shows a
  second axis that outranks the first. A sweep that returns nothing has still
  answered something — the form is unbuilt, and more sweeping is procrastination
  (ui-0040). Three structural rules do transfer: a GLOBAL/LOCAL reference-group
  toggle, your own row always pinned, and a season clock so standing decays.

Also worth stating plainly: the leaderboard category is where the reference
corpus turns hardest against this brand — coin icons, mascots, plastic green.
The one restrained example in the sample (Alien Rage: RANK / ONLINE ID / SCORE
in tabular numerals on near-black, zero ornament) is the proof the serious
version exists and is rare.

## 2026-08-28 — Astra has a material (the chart plate)

First build against `registers.md` rather than another sweep. The finding it
acts on: the reveal read as a webpage because the name was type on a dark div,
and in the whole Character Intro corpus a name is never floating type — it is a
physical object lit by the scene's own light. Astra's object was already
answered: **the chart, as a surface the reveal happens ON.**

Shipped into `alt-ego-app.html` (`.reveal-plate`): a struck plate carrying the
label, name and essence. Bevel lit from the upper left, a hairline engraved
inner rule, a 14s specular sweep sharing that light direction, and the chart
face **engraved into** it — the incision is one `drop-shadow(0 1px 0 #000)`
under the strokes, which is the whole difference between "cut into" and "drawn
on". The name is struck with a dark lower shadow, a lit upper rim, and the
existing violet bloom so it stays lit by the scene rather than merely embossed.
CSS only, no WebGL (lock 3); `prefers-reduced-motion` stills all three
animations.

`markRevealChart()` engraves the user's **real placements** onto the face.
Fail-quiet by design: no chart (the public prompt-only path has no birth
intake) or a torn value → the face keeps its bare house division and draws
nothing. Verified all three states — 20 nodes with a chart, **0 with none, 0 on
garbage JSON**, face still visible in each. An empty ring is the honest state;
inventing placements would put fake astronomy on the one screen whose job is to
feel true.

**The face size was measured, not chosen.** It has to bleed past every edge or
it reads as a medallion, but the larger it gets the further the graduation band
— and the marks with it — falls outside the plate. Swept 100/112/124/136/150/172%
at 414px and 1036px against two counts, marks-inside-plate and marks-on-type:

| width | 414px inside / on type | 1036px inside / on type |
|---|---|---|
| 100% | 10 / 3 | 2 / 0 |
| 112% | 6 / 2 | **2 / 0** |
| 124% | 3 / 1 | 1 / 0 |
| 136% | **2 / 0** | 1 / 0 |
| 150% | 0 / 0 | 0 / 0 |

Shipped 112% base / 136% phone — the last values that still show marks with
zero touching the name. Marks also moved from r=66 to **r=87**, onto the outer
graduation band: at 1036px the face is ~1070px wide and a mid-radius mark
landed directly on "Sovereign". A real instrument registers at its rim anyway.

**A latent layout bug surfaced and is fixed.** `#reveal` was
`justify-content: center` on a scrollable flex column. Once content overflows,
that clips the START and the clipped part is unreachable — `scrollTop` is
already 0. The plate pushed the screen to 1043px at 414x896 and the sigil sat
at **-107px with no way to scroll to it**. Now `flex-start` + `margin-block:
auto` on `.reveal-inner`: centred when there is room, correct when there is not.
Sigil at +40px. This was latent before the plate; any future content addition
would have hit it.

The meta row was demoted (border-top/bottom hairlines, no backdrop-blur panel,
lower fill) because it was reading as a second plate competing with the first —
Astra shows one truth at a time. **Nothing was removed**, it just stopped
pretending to be its own object.

Verified in a real browser at 414x896 and 1036x800: **zero clipped text nodes,
no horizontal overflow**, `server/check-html-js.mjs` clean. Evidence:
`evidence/2026-08-28-reveal-plate-{414,1036}.png`. Backup:
`alt-ego-app.html.pre-plate-2026-08-28.bak`.

**Not done / still Kenneth's:** the essence line rhythm (2 vs 3 lines) is
untouched — it is on the plate now and the plate changed its measure, so look
at it before deciding. Higher-Self and Brotherhood have no material yet; this
built one world's register, not three.

## 2026-08-28 — the three open calls, staged

Attacked the three decisions sitting on the reveal rather than adding surface.
All three are Kenneth's by rule, so the work was to make each decidable by
looking instead of in the abstract. Decision page:
`evidence/2026-08-28-reveal-register.html` (renders the real plate, the real
type, the real engraving; 12 lines side by side; the treatment strip live).

**Copy register — the reframe that matters: this is not a rewrite.** The app
already ships BOTH registers. `essence` flatters; `shadow_watch` does not, and
it is good. So the decision is only *which of the two voices you already own
goes on the payoff screen*, and the twelve proposed lines are each built from
that archetype's own `shadow_watch` — the locked taxonomy is untouched. The
corpus evidence is one-sided and was already corroborated three times (ferrari
07-28, maybach 07-29, the GUIDb sweep 08-25); the shipped Sovereign line ends
"people feel safer when you arrive", which is exactly the encouragement the
223-screen Character Intro corpus never does.

**Shadow cast — the question had a third answer.** Framed as own-cast vs
type-only; the right answer is neither. The shadow takes the archetype's OWN
portrait, treated in CSS. Tested four treatments on the real `sovereign.jpg`:
hue-rotate goes blood-red (off-palette, reject), invert destroys the void
(reject), and two drained variants work — **D (`grayscale(.85) contrast(1.22)
brightness(.52)`) recommended**, A as the conservative pick. It is also the
only option that says the true thing: the shadow is what you collapse *into*,
not a thirteenth character. Zero generation, zero new cast collisions, and no
twelve more irreproducible images out of a generator with no seed (ui-0044).

Found while looking: `#arch-deep-shadow` has **no `.arch-portrait` element**
while both sibling cards do, and the app carries CSS for
`.shadow-card .arch-portrait` that can never match. The surface reads as
unfinished rather than as a decision, which is probably why the question kept
getting re-asked.

**Essence rhythm — the stored fix is stale on two counts, and the item is
downstream of the copy register.** `clamp(16px, 2.2vw, 21px)` was measured
against the pre-plate column; on the plate 21px still wraps to three. And the
"2 lines → 3" premise was desktop-only: re-measured live, on PHONE the shipped
line is **four** lines at the 18px it ships at, and two is unreachable down to
14px. Desktop needs 19px for two — a 21% cut off the payoff line to treat a
symptom. The lever is sentence length: 21 words shipped vs 19 proposed takes
phone 4 → 3 at the shipped size, and all twelve proposed lines land on 3, which
the ragged shipped set never did (ui-0045). **Recommendation: touch no type.**

Nothing applied. All three staged.

## 2026-08-28 (late) — the three calls, APPLIED

The section above ends "Nothing applied. All three staged." That is no longer
true and was stale within seven minutes of being written. All three went in.
Backup: `alt-ego-app.html.pre-register-2026-08-28.bak`.

**1. Copy register — unflinching, shipped.** Twelve `reveal_line` fields added
to `ARCHETYPES`, each derived from that archetype's own `shadow_watch`. The
taxonomy is untouched; no `essence` string was edited or deleted. `reveal_line`
is a NEW field rather than a rewrite of `essence` because `essence` is a
strength clause that gets concatenated into "…where this strength becomes a
wall" on four other surfaces — overwriting it would have made those sentences
say the wall twice. The split is now explicit: **identity-claim surfaces take
`reveal_line`; composed insight sentences keep `essence`.**

**2. Shadow art — variant D, shipped.** `#arch-deep-shadow` gained the
`.arch-portrait` element it never had, fed the PRIMARY's key
(`setArchetypeCardArt('arch-portrait-shadow', u.primaryKey)`) under
`grayscale(.85) contrast(1.22) brightness(.52)`. The dead
`.shadow-card .arch-portrait` CSS now has something to match. The lead line was
also printing `shadow_watch` verbatim — the same string the "Watch for" cell
below it already showed, so the card said one sentence twice; it now states the
structural relation instead. Evidence:
`evidence/2026-08-28-applied-shadow-card-414.png`.

**3. Essence rhythm — closed by measurement, no type touched.** Measured live
in the real reveal screen, not derived: on **phone the twelve go from a ragged
2/3/4 to a flat 3**, all twelve. Desktop is unchanged in kind (three lines-at-3
before, four after). The recommendation held — sentence length was the lever,
font-size was never going to be. Table:
`evidence/2026-08-28-line-rhythm-measured.json`.

**Measurement trap, worth more than the result.** Force-unhiding the reveal's
ancestors to measure the line (`display:block !important` up the chain) reports
the SAME 302.7px width and the WRONG wrap — three of the twelve read as 4 lines
instead of 3. The first pass of this measurement was wrong for that reason and
disagreed with a screenshot that was right. Drive the app's own
`showScreen('reveal')` and measure in place; never unhide to measure.

### Three register gaps found on the way through, all fixed

The apply pass covered the reveal and the archetype cards but missed two
identity-claim surfaces, and left a staleness hole:

- **Field Map primary node** (`renderFieldMap`) was still handing `u.essence`
  to its detail panel while its own SHADOW sibling node already rendered
  `u.shadowWatch`. One panel, two registers, three inches apart. Now
  `u.revealLine || u.essence`.
- **The mentor payload** (`buildMentorContext`) sent `essence` only. The mentor
  persona is "future you", speaking from the app's own profile — and it was
  being handed only the flattering half while the app's payoff screen named the
  wall. `revealLine` added. This is not inert: `server/routes/llm.js` line 615
  `JSON.stringify`s the whole context object into the prompt.
- **`backfillRevealLine()`** — a profile persisted before today (sessionStorage
  at load, or a server profile through `applyProfileToState`) has no
  `revealLine`, so both surfaces above would have silently fallen back to
  `essence` for the life of that session. Backfilled from `ARCHETYPES` by
  `primaryKey`; idempotent, no-op on an unknown key, verified against a
  simulated legacy profile.

`server/check-html-js.mjs` clean after each edit. Console error count at
414x896 unchanged from before the edits (4, all pre-existing static-serve
artifacts).

**Still open, unchanged:** Higher-Self and Brotherhood have no material —
Astra has one, and lock 2 asks for three. Palette tokens are still split
between the two files (deliberately, it is a brand call). Nothing here is
committed to the Alt.-Ego- repo yet.


## 2026-08-29 — Higher-Self gets its material: the Pathway becomes an instrument

Lock 2 asks for three distinct worlds. Astra had one register as of 08-28;
this is the second. Backup: `alt-ego-app.html.pre-hs-material-2026-08-29.bak`.

**registers.md was wrong on the object, and it matters.** It prescribes "the app
already has a Field Map — commitments, courses and streaks should live *on* it."
The Field Map is in **Astra** (`data-astra-sub="field"`), and it is an identity
constellation — nine fixed nodes describing who you are, read by a witness.
Moving progression onto it would have broken the register it was already
serving. Higher-Self's progression object is the **Pathway**, which already had
the right bones: seven phases, real requirement gates, rule-based advance.

### What actually failed, measured against the skill-tree corpus

| corpus rule | before |
|---|---|
| progression is a MAP you navigate | partial — a 7-node track existed |
| **locked nodes stay visible** | **FAILED — see below** |
| **focus + inspector** | **FAILED — there was no inspector** |
| **currency always on screen** | FAILED — gates lived below the fold |
| topology carries state, not colour | partial — complete/current classes only |

**The inspector was the hole.** `setPhase(n)` refused a future phase with a
toast ("Phases unlock by completion, not by click") and *no-opped* on a past one
— its own comment admitted the renderer always drew the current phase and called
preview-of-past "a future addition". So every node on the map was either a
rejection or a no-op. The map was decoration.

**And the locked nodes were not visible at all.** `.pathway-track` is
`overflow: hidden` with seven `flex: 1` children; at 414px phases **5, 6 and 7
were not rendered small, they were invisible**. That is the failure the rule
exists to prevent, in the direction that costs the most — the unearned future is
the motivation, and on a phone it did not exist.

### What shipped

- **`state.pathwayView` — where you ARE vs what you are LOOKING AT.** Two facts,
  kept separate. `setPhase()` now selects any phase 1..7 for inspection and
  **never writes `state.pathwayPhase`** (verified across every relation: the
  earned phase held at 4 through selections of 1, 2, 5, 6 and 7). Reading a
  locked phase is not entering it — the requirement table is what keeps that
  line honest.
- **A gate panel that reads the selected phase.** Locked → "what it costs" with
  a `you / needed` and a `to go` column. Next gate → the same, plus why there is
  no button. Cleared → what it *required*, as history.
- **Standing row, above the map.** modules completed · day action streak ·
  weakest axis, in tabular figures, with the next target under each. Same three
  numbers the gates are computed from, stated as where you stand rather than
  what you owe.
- **A pannable map + a rail that spans the whole run.** Nodes are `flex: 1 0 96px`
  — they fill 842px on desktop (7 × 120px, no scroll) and scroll on a phone with
  the selection kept in view. The progress rail sits *outside* the scroller so it
  always states the full ascent even when only part of it is on screen.
- **Keyboard + SR.** Every node is `role="tab"`, tabbable, arrow-key navigable,
  and labelled "Phase 4, Discipline, current phase" rather than a bare ordinal.

### A correctness bug found by building it

A **cleared** phase was rendering *live* gate values. `phaseUnlockStatus()`
always measures against today's numbers, so the moment a streak lapsed, a phase
already banked would read `0 / 7, +7 to go` under a heading saying "cleared" —
two contradictory claims in one panel. Cleared phases now render
`phaseHistoryTable()`: what it required, no live column. A passed gate is
history; the live reading belongs to the gate still ahead of you.

### The finding Kenneth has to settle — the world accents are cross-wired

Four rule pairs in the app assign **Higher-Self = magenta** and
**Brotherhood = cyan**:

```
.world-content[data-world="higher"]      .world-header-eyebrow   { --magenta }
.world-content[data-world="brotherhood"] .world-header-eyebrow   { --cyan }
   …and the same pair for .world-subnav-tab.active, .dash-card-label, .dash-card-meta
```

`principles.md` assigns **Higher-Self = cyan #6FE2FF** and
**Brotherhood = gold #E8B84B**. So the build contradicts the spec on two of the
three worlds — and Higher-Self has been wearing **magenta**, which sits beside
Astra's violet and is a large part of why "the three screens are the same
screen".

**Deliberately not fixed globally.** Correcting all four pairs puts Brotherhood
on cyan alongside Higher-Self unless Brotherhood moves to gold, and gold's
status is a brand call Kenneth owns (it was retired from the *cast* on 08-25 —
whether that extends to the UI palette was never stated). The instrument scope
is corrected to cyan; the other three pairs are untouched. **This is a decision,
not a patch**, and it is the same class of split as the `pearl`/`void` token
divergence already on file.

The gate panel was also wearing **gold** with a mint-green met-state — gold is
Brotherhood's per the spec, and the green belongs to no world at all. Both
re-scoped inside the instrument: the panel is a hairline readout in the world's
own accent, and "met" is that accent at strength rather than a fourth hue.

### Verified

Zero foreign-accent leaks and zero clipped text nodes inside the instrument, at
**414×896 and 1036×900**, across phase selections 1 / 2 / 4 / 5 / 7. No
horizontal page overflow. `server/check-html-js.mjs` clean after every edit.
Console error count unchanged from before the work (4, all pre-existing
static-serve artifacts). Evidence: `evidence/2026-08-29-hs-pathway-*.png`.

New tool: **`accent-leak-probe.js`** — `accentLeaks(sel)` and `clippedText(sel)`.
Every leak found today was INHERITED from a world-scoped rule elsewhere in the
sheet; none were visible in the component's own CSS. Walking computed styles is
the only way to see what the pixel actually is. Run it on Brotherhood before
building it.

**Not done:** Brotherhood still has no material, and per registers.md its core
form (two status axes, one outranking the other) has to be invented rather than
sourced. Nothing is committed to the Alt.-Ego- repo.


## 2026-08-29 — world-to-world travel, and two wrong premises in the queue item

Lock 2's sentence is "crossing between them should feel like travel."
`switchWorld()` was a className toggle — an instant cut, which is the one motion
that states the three worlds are the same place with different paint. Now that
Astra and Higher-Self actually differ, a crossing has something to express.
Backup: `alt-ego-app.html.pre-vt-2026-08-29.bak`.

**The queue item was aimed at the wrong risk, on two counts, and both were
settled by looking rather than by reading a table.**

1. It asked to verify **cross-document** support. `alt-ego-app.html` is ONE file
   and the worlds are DOM sections — there is no document navigation in this app.
   The applicable API is same-document `document.startViewTransition()`.
   Cross-document support is not a blocker because it is not a dependency.
2. It asked for **the Firefox flag state**. Firefox is not a shipping target:
   lock 4 is the web app and it ships through Capacitor — Android is Chrome
   WebView, iOS is WKWebView. **WebKit** is the engine that gates this, not
   Gecko.

Probed firsthand on Chromium 152: `startViewTransition` ✓,
`view-transition-name` ✓, `view-transition-class` ✓, `@view-transition` parses ✓,
`animation-timeline: view()` ✓ (which also unblocks the scroll-driven queue item).

### What shipped

The **destination** keys the animation, because that is the register you are
entering. Timings below were not read off the stylesheet — they were sampled
from `document.getAnimations()` during each live crossing:

| arriving at | old | new | register |
|---|---|---|---|
| Astra | 420ms | 620ms | drift — a witness is being shown something |
| Higher-Self | 140ms | 220ms | instrument — it answers |
| Brotherhood | 180ms | 300ms | punctuated — a standing lands |
| Home | 200ms | 320ms | neutral hub |

Progressive enhancement: an engine without `startViewTransition` gets exactly
today's instant swap, and `prefers-reduced-motion` opts out down the **same code
path** — two behaviours to reason about, not three. Both verified (reduced motion
entered `startViewTransition` **0 times** and still switched worlds correctly).

The scroll reset inside the transition changed from `behavior: 'smooth'` to
instant. A smooth scroll running underneath a view transition is captured
mid-flight by the snapshot and arrives as a slide the design never asked for.

### A bug I wrote, caught by measuring instead of trusting the comment

The cleanup was `t.finished.finally(() => delete root.dataset.vtTo)`, with a
comment claiming it guarded against interruption. It did the opposite. Tap a
second world before the first settles and the OLD transition's cleanup lands
*after* the new one has written its key — wiping it mid-flight, so the second
crossing plays with no destination and falls back to the house animation. Caught
because the instrumented run showed `keySeen: []` for Astra while Astra was
visibly transitioning. Now clears only if the key is still its own. A three-world
rapid tap reports `astra → higher → brotherhood` with no key at rest.

### What is NOT verified

- **WebKit / WKWebView — unanswered.** Only Chromium was available here. That is
  the engine gating iOS through Capacitor, so it is the real support question and
  it is open. Run the probe in Safari and in a Capacitor iOS build; do not take
  it from a compatibility table.
- **Paint cost on a mid-tier Android through Capacitor.** A view transition
  snapshots the whole page, and this is one 890KB document with full-bleed art.
  Desktop timings say nothing about frame drops on device. This is the same
  measurement the P2 grain item is already waiting on — they should be done in
  one session on real hardware.


## 2026-08-29 — the depth stack, built as an instrument; and a scroll item with nothing in it

### Scroll-driven animations: the premise was empty

The queue item reads "replace any JS scroll listener with `view-timeline`".
There is no JS scroll listener to replace. The only `IntersectionObserver` in
the app is the Library's read-tracker (has this been read — legitimate, not
animation), and there is no `addEventListener('scroll')` anywhere. **The Astra
reveal has no scroll-linked motion at all.**

So the item resolves as verified-empty, not done. `animation-timeline: view()`
**is** supported (probed firsthand, Chromium 152), so the capability is there
whenever it is wanted. **Deliberately did not add scroll motion to the reveal.**
That is the most-decided surface in the app — the plate, the register and the
line rhythm were all settled on 08-28 — and adding motion to it is a design
decision, not a cleanup. It should be staged for Kenneth, not applied overnight.

### The depth stack: `depth-stack.html`

principles.md's central tension is that lock 1 wants cinematic depth and lock 3
forbids WebGL, so depth has to be bought from layering, light and time. This is
the reusable recipe for the layering half, built where it can be measured:
four switchable layers over a real portrait — art (parallax) → gradient field →
vignette → grain — with the copy composited on top so the measurement includes
text, not an empty box.

**Deliberately not wired into the app.** The queue item says measure before it
goes near a real screen, and it is right: if the layering stutters there is no
shader to hide behind.

Three things worth keeping from building it:

- **The parallax is compositor-run, confirmed.** `animation-timeline: view()`
  attaches a real `ViewTimeline` (read off `getAnimations()`, not assumed). A JS
  scroll listener doing the same transform is a main-thread write per frame,
  which matters far more inside a WebView than on desktop.
- **The grain filter is applied to a fixed overlay, never to the moving art.**
  Filtering a transformed layer makes the browser re-run the filter as it moves.
  Three grain tiers are switchable — feTurbulence, a generated 64×64 tiled PNG,
  and off — so the on-device run can attribute cost to a layer instead of
  reporting one number for the whole recipe.
- **The harness failed itself first, and that was the bug.** The first version
  counted every long task since page load — generating the grain, decoding six
  JPEGs, laying out the column — so it returned "do NOT ship this tier" on a run
  holding **59fps**. A verdict that is the same verdict for every input is not a
  measurement. The sample window now opens on the first scroll and long tasks
  are filtered by timestamp.

**Desktop Chromium cannot tell the tiers apart** — all four configurations
(svg / png / no grain / no parallax) return 60fps mean, 60fps p95, 0 long tasks.
That is not a pass, it is the instrument saying this hardware is the wrong
hardware. The whole point of the file is the on-device run.

### Regression pass

Walked all four worlds and every sub-screen — 10 Higher-Self, 8 Astra, 22
surfaces total. Every one activates; **zero new JS errors**. The page's console
errors are 6 and all environmental, itemised so nobody chases them again: two
CDN scripts blocked in this sandbox (`luxon`, `astronomy-engine`) and two API
404s (`/api/native-courses/all`, `/api/health`) because the static server is
`python -m http.server`, not the Node backend. Four are present on load; the
other two appear when the Library tab first asks for its courses.


## 2026-08-30 — the accents, ratified; and Brotherhood gets its material

### The accent call, and what applying it found

Kenneth ratified `principles.md`'s assignment over the build's: **Astra violet ·
Higher-Self cyan · Brotherhood gold**. Gold is a UI accent only — it stays
retired from the portrait CAST, which was a FLUX generation constraint on
2026-08-25 and never a palette ban.

The queue recorded **four** rule pairs. There were **twelve**, plus a thirteenth
nobody had logged: `.mobile-tab.active` was hardcoded `var(--violet)`, so the
phone tab bar never indicated which world you were in — on the surface where
there is no desktop tab row to fall back on.

Rather than repaint twelve rules, the hue moved to one place. `--w-accent` and
`--w-accent-rgb` are set on `[data-world="..."]` — the **attribute**, not a
class — so `.app-tab`, `.mobile-tab`, `.world-portal` and `.world-content` all
read the same value and cannot drift apart again. Same move the type migration
made on 2026-08-24 with `--display`/`--serif`. **A literal hue inside a
world-scoped rule is now the defect, not the convention.**

**One near-miss worth recording.** The token block had to sit outside `:root` to
key off `[data-world]`, and closing `:root` early orphaned everything below the
colour tokens — `--display`, `--sans`, the whole brand set — into a selector
that matches nothing. Caught by reading the block back, not by the page failing:
CSS custom properties do not throw, they just resolve to nothing, and the
symptom would have been the entire type system silently reverting to the
fallback stack. Re-read a token block after splitting it.

Two things only the runtime probe found, both invisible in the rules for the
component itself (ui-0052 again):

- **`.dash-hero`'s wash was a fixed violet→magenta gradient in every world** —
  the largest tinted surface on each dashboard, painting Astra's hue behind
  Brotherhood. Now the world's own accent.
- **The Brotherhood feed colour-codes by ORIGINATING world** (Recognition=Astra,
  Mission=Brotherhood, Mentor=Higher-Self) in literal hues. The reassignment
  left it telling the old story — Mission cyan, Mentor magenta. Both corrected.

**What the probe still reports, and is NOT fixed:** 65 violet hits inside
Brotherhood, 103 inside Higher-Self. **[CORRECTED later the same day — those are
PROPERTY counts, not element counts, and overstate it by roughly 5-9x. The real
figures are 26 and 45 distinct elements. See the third pass below.]** Those are not world rules. They are shared
components — buttons, inputs, progress bars, modal furniture — that hardcode
violet everywhere regardless of world. The accent system was never actually
world-scoped; about thirteen component rules were, and every hand-written style
ignored them. That is a real finding and a much larger refactor than this pass;
it is filed in the queue rather than done quietly.

### Brotherhood's material: THE ROLL

Astra has a plate (2026-08-28), Higher-Self an instrument (2026-08-29), and lock
2 asks for three. Brotherhood's is a **roll** — a public ruled column of names
that you are inside.

The material is deliberately not the card treatment used everywhere else:
square corners, no radius, no backdrop-blur on the body, hairline rules between
every row, a ruled margin down the gutter, and **one typeface — the sans, in
tabular figures, with no serif and no italic anywhere in it.** Astra and
Higher-Self both lean on serif italic, so this separation survives with the
colour switched off. That is the registers.md test, since hue separates nothing.

**Brotherhood had no sub-nav at all** until now — one flat card grid, which is
precisely why it had no register: the same material as the other two worlds with
a different accent on top. It now has `The Roll` (the material, and the landing
surface) and `House` (everything that was already there).

### The two-axis invention

registers.md said this had to be invented: all 593 leaderboard screens rank a
single scalar and the corpus has no second axis that outranks the first. The
invention is that **the second axis is carried by structure, not by a badge**:

- carriers sit in their own band **above rank 1**;
- that band is ordered by **how many people you hold**, never by standing;
- the men a carrier holds are nested **inside** his row, so a carrier's row is
  physically larger because it contains other people;
- **standing resets at season close; carries do not** — the same claim made over
  time instead of over space.

It is only a real claim if the two axes can disagree, so the seed makes them:
**`Nico W.` is rank 37 of 47 by standing and sits above rank 1**, and you can
see that without reading a number. If every carrier were an Elder the structure
would just be restating rank.

The three rules that DO transfer are implemented as found: a reference-group
toggle, your own row pinned, and a season clock.

### What is real and what is seed

The user's score is `computeUserStanding()` — the engine already in this file,
earned from actual commitments, reflections and proofs. It is **not** the
hardcoded `96` on the `HOUSE_MEMBERS` 'You' seed, which is what a naive roll
would have shown. On the demo profile the honest number is **43, rank 47 of 47**
— dead last. That is the losing state rendering correctly, not a bug.

The other 46 members are seed data and always were. `Everyone` is a **disabled**
scope tab, not a faked global population; `Circle` and `House` are both real
objects in this build. The season is real date arithmetic off a fixed epoch.
Nobody has named the user as someone they carry, so the carry line reads *"No
one has named you. The band above the roll is closed until someone does — it
does not open by climbing."* — the empty state the queue's P3 asks for, designed
first rather than last.

### Three real bugs, all found by building it rather than by reasoning

1. **The scope tab and the data disagreed on load.** `_bhScope` defaulted to
   `house` while the markup marked `Circle` active — so the roll showed 47 men
   under a tab saying Circle. Two defaults for one piece of state is one too
   many.
2. **The carrier row's grid collapsed at 414px.** Four children (rank / name /
   holds / score) against a three-column phone grid put the score on an implicit
   second row, under the rank dash. Desktop was fine, so this is the same class
   as ui-0050: a phone-only layout failure with no symptom at desktop width.
   Fixed by placing all four cells explicitly.
3. **The event-log pill covered the docked row.** It is `position: fixed`,
   bottom-left, `z-index: 200`, and it landed on the one row in this app that
   must never be covered. First fix was a literal offset, which was **wrong by
   construction**: the dock is two lines when you lead the roll and three when
   you are behind — so a number tuned on the winning state covers exactly the
   case that matters. The dock now measures itself into `--bh-dock-h` and the
   pill clears it.

### Verified

Regression walk across all three worlds and every sub-screen — 8 Astra, 10
Higher-Self, 2 Brotherhood — **zero JS errors**. Console errors remain 6 and all
environmental (two CDN scripts blocked in the sandbox, plus the API 404s from
serving through `python -m http.server` instead of the Node backend), unchanged
from 2026-08-29. Zero clipped text in the roll at 414px; the dock clears the
mobile tab bar by 9.7px measured, not assumed.

**Not verified:** WebKit, and paint cost on device. This is the fourth item now
waiting on the same on-device session.

Evidence: `evidence/2026-08-30-bh-roll-desktop.png`,
`evidence/2026-08-30-bh-carry-band.png`, `evidence/2026-08-30-bh-roll-414.png`,
`evidence/2026-08-30-higher-self-cyan.png`. Backup:
`alt-ego-app.html.pre-brotherhood-2026-08-30.bak`.


## 2026-08-30 (later) — the attestation: the carrying axis gets its writer

The Roll rendered the carrying axis but nothing in the app wrote it. This is the
writer, and the design decision that makes the axis worth having:

**You cannot claim a carry. You can only attest that a man carried you.**

There is no code path by which performing, persisting or paying puts your own
name in the band above the roll. Your attestation credits *another* man and
never you. That is what makes the top band unbuyable, and it is a structural
guarantee rather than a policy — the only writer takes a target that is not you,
and `You` is filtered out of the control that picks it.

The loop closes visibly: attest for James and **`You` appears nested inside
James's row**, marked *you attested*, carrying your real score. The thing you
wrote is on the Roll, under the man you named.

### The friction is the feature

- **A 40-character floor on "what he actually did", shown live while you type**
  rather than fired on submit. A floor you only discover by hitting it reads as
  an error; a floor you can see reads as a standard. The guard is enforced in
  `submitCarryAttest`, not just by disabling the button — calling the function
  directly with a short note writes nothing (tested).
- **One man, once a season.** Already-attested names are disabled in the select
  *and* re-checked on write.
- **Attesting earns you nothing.** It logs to the rep ledger with `delta: null`
  on purpose: the ledger records that you did it, it does not pay you for it. A
  carry that is cheap to award is a badge, and a badge is the exact form this
  axis exists to avoid.
- The modal states before you submit that it is public and permanent for the
  season. That promise is backed: `pushProfile()` ships the whole `state` object,
  so the attestation reaches the server profile in an authed build.
  (`saveState` is **sessionStorage**, not localStorage — worth knowing before
  hunting a persistence bug that is not there. I looked in the wrong store first.)

### Two zeros that must not read the same

`given` is what you wrote about other men; `received` is what other men wrote
about you, and **only the second one puts you in the band**. The dock now
distinguishes them: *"No one has named you… You have named 1."*
`state.brotherhood.carried` stays empty by construction on a single-player
build — same honest posture as the `Service` axis in `computeUserStanding()`,
which is marked `measured: false, needs the social graph`. An empty band is the
truthful render, not a gap to fill.

### Three things caught while building

1. **Memoising the merged carry map would have hidden every new attestation
   until reload.** `bhCarryMap` cached its whole result; now only the *seed* half
   is cached and the attestations merge fresh on each call. The obvious shape was
   the wrong shape.
2. **The band was built by iterating `BH_CARRY_SEED`.** A man you attest for who
   carries nobody else is a carrier of one, and iterating the seed silently
   dropped him — he would have taken the standing credit with no row. It now
   iterates the merged map's own keys.
3. **The new modal shipped in Astra's hue.** It lives outside `.world-content`,
   so it inherited the `:root` default: violet border, violet primary button,
   cyan eyebrow — a Brotherhood surface adding to the exact leak filed in the
   queue an hour earlier. Fixed by the system doing its job: `data-world="brotherhood"`
   on the backdrop, and the scope reads `var(--w-accent)` with no literal hue.
   **Confirms the queue item's premise** — a new surface picks up the wrong
   accent *by default*, so this keeps happening until the shared chrome is
   world-scoped.

### One measurement that lied

The phone regression reported the event pill overlapping the dock again. It did
not: read in the same synchronous tick as the re-render, the pill is still at its
old position. Behind a double `requestAnimationFrame` there is a 13px gap. Worth
recording because the self-measuring offset is doing real work here — the dock
grew from 129px to 148px when the second carry line was added, and absorbed it
with no change; the literal number it replaced would have been wrong again.

### Verified

Regression across all three worlds and every sub-screen at 414px — **zero JS
errors**, zero clipped text in the roll, modal within the viewport, dock clears
the tab bar. Console errors remain 6 and all environmental. Attestation persists
across reload (observed: the option came back disabled after a fresh load).

Evidence: `evidence/2026-08-30-attest-modal.png`,
`evidence/2026-08-30-attest-on-roll.png`, `evidence/2026-08-30-attest-414.png`.


## 2026-08-30 (third pass) — shared chrome, world-scoped; and a number I got wrong

### The correction first

Earlier today this log said the probe reported **"65 violet hits inside
Brotherhood, 103 inside Higher-Self."** That number was wrong, and wrong in the
direction that makes the problem look worse than it is. The probe counts a hit
**per CSS property**, and it checks up to nine properties per element — so a
single button with a violet border contributed four to six "hits". Counting
distinct ELEMENTS instead:

| world | before | after |
|---|---|---|
| Astra | 19 | 19 *(all deliberate — see below)* |
| Higher-Self | 45 | **11** |
| Brotherhood | 26 | **11** |

Filtered further to what is actually **on screen when you land in the world**,
the before figures were Astra 0, Higher-Self 5, Brotherhood 0. The leak was real
but it lived on sub-screens, not on the landing surfaces. Both framings are
honest; the one I published was not, because I reported a property count as if
it were an element count. **A probe that counts occurrences is not counting the
thing you are about to fix — check what its unit is before quoting it.**

### What was actually causing it

Four rules, not a wide refactor:

- **`.btn-small` — 26 of the elements, in one rule.** It is used outside the
  worlds too (onboarding, the app shell), so the base keeps violet and only
  `.world-content .btn-small` follows the world. The brand owns the shell; the
  world owns its own inside.
- **`.dash-hero`'s border** was still a literal violet under the wash corrected
  in the first pass. Half a fix reads worse than none — the edge disagreed with
  the fill.
- **`.hex-stat` / `.hex-explain-item strong`** — Higher-Self surfaces still in
  Higher-Self's *old* magenta.
- **`.pacing-banner`** — same, and explicitly labelled a Higher-Self component
  in its own comment.
- **`.commitment` / `.commit-btn`** — cyan, which was right for exactly one
  world before and would be right for exactly one world now. That is the
  argument for the token rather than for a different literal.

### Two things deliberately NOT changed, and why

A blanket "make every foreign hue the world accent" pass would have destroyed
meaning in two places. Both are now commented in the source so nobody sweeps
them later:

1. **Magenta on Astra's shadow surfaces is the SHADOW semantic**, not a stale
   accent. `.shadow-card`, `.shadow-response-step`, `.step-num`, `.step-name`
   use it to mark the shadow against the primary's violet. Since the
   reassignment magenta owns no world at all, which makes it a *better* shadow
   marker than it was. That is Astra's entire remaining 19.
2. **`.risk-badge` is a state machine** — at-risk gold, proven violet, locked
   cyan, verified green, withdrawn fog. Sweeping it would collapse five
   distinguishable lifecycle states into one colour.

### A collision I shipped, and caught

Pointing `.commitment`'s base border at `var(--w-accent)` was wrong, and it
shipped a real defect for about ten minutes: **in Brotherhood the accent IS
gold, and gold already means AT RISK.** A merely *locked* commitment rendered in
the colour reserved for a failing one — two states became one, on the
accountability board, which is the surface where that distinction is the entire
point. Measured, not spotted: `lc-locked` computed to `rgb(232,184,75)`.

The fix says something worth keeping: **that border belongs to the state
machine, not to the world.** It is neutral now (`--astral`), so at-risk gold,
missed red and verified green all read distinctly in every world. When a
property is already carrying meaning, the accent has no claim on it.

This is the second time today the accent work has collided with a semantic use
of the same hue (the Brotherhood feed's originating-world coding was the first).
**Before pointing anything at `--w-accent`, ask what that property already
means.**

### Verified

Zero JS errors across all three worlds and every sub-screen. `lc-locked` now
computes `rgb(42,45,69)`, distinct from at-risk gold. Console errors remain 6
and all environmental.

Evidence: `evidence/2026-08-30-bh-house-gold.png`.
