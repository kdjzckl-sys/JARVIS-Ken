# Alt. Ego UI — the vision spec

> The locked answers from Kenneth, plus what they force. This is the file every
> UI decision gets checked against. Nothing here is inferred — the four locks
> below came from Kenneth directly on 2026-08-22. Everything under "What this
> forces" is derivation, and is labelled as such.
>
> Changing a lock is a decision, not an edit. Append a dated revision below.

---

## The four locks (2026-08-22)

**1. Feel — cinematic world.**
Not an app you open, a place you enter. Depth, drift, atmosphere, generated
archetype art as environment. Rejected: sacred-instrument minimalism,
Bloomberg-terminal density, editorial-luxury print.

**2. Structure — three genuinely distinct worlds.**
Astra, Higher-Self, and Brotherhood each get their own environment, density,
motion, and type treatment. Crossing between them should feel like travel.
Rejected: one shared skeleton with accent-color swaps.

**3. Motion budget — moderate, CSS only. No WebGL.**
Eased transitions, staged reveals, scroll-linked parallax, gradient/grain drift.
No Three.js, no shaders, no particle systems. Must run on any phone through
Capacitor.

**4. Priority surface — the web app.**
`alt-ego-app.html`. The marketing site waits. Beta is web-first; this is the
surface that turns a trial into retention.

---

## The central tension (derived — read this before designing anything)

Lock 1 and lock 3 pull against each other. Cinematic depth is normally bought
with WebGL. Under a CSS-only budget it has to be bought somewhere else, and
there are only three places to buy it:

1. **Art assets carry the depth.** The archetype portraits in
   `areas/alt-ego/archetype-art/` (portraits / fusion / samples) stop being
   decoration and become *environment plates* — foreground, midground, and
   background layers that parallax against each other on transform. This makes
   the art pipeline load-bearing. If the art is weak the whole aesthetic
   collapses, because there is no shader to hide behind.
2. **Layering and light do the rest.** Grain, vignette, bloom, and long
   gradient drift as CSS filters over stacked layers. Depth is a *stack*, not a
   render.
3. **Time carries weight.** 300–900ms eased transitions and staged reveals.
   Cinema is pacing before it is polygons. This is the cheapest of the three and
   the most under-used.

**Consequence:** the first real dependency of this UI is not a component
library, it is a repeatable process for producing 3-layer environment plates per
archetype. That is the bottleneck to solve first.

---

## The three registers (derived from lock 2)

Distinct worlds need distinct *rules*, not distinct hues. Working hypothesis,
to be pressure-tested against references:

| | Astra — Know Yourself | Higher-Self — Build Yourself | Brotherhood — Prove Yourself |
|---|---|---|---|
| **Register** | observatory / dreamlike | instrument / workshop | arena / hall |
| **Density** | sparse — one thing at a time | dense — data, deltas, streaks | medium — people and standing |
| **Motion** | slow drift, long fades | precise, snappy, mechanical | punctuated — a rank change lands |
| **Type** | serif display, wide tracking | mono/numeric-heavy, tabular | condensed, declarative |
| **Light** | ambient, sourceless glow | directional, hard edges | warm, focused, spotlit |
| **Accent** | `--violet` #9D7FFF | `--cyan` #6FE2FF | `--gold` #E8B84B |

The accents already exist in `index.html`. The *rules* don't exist anywhere yet.

> **Revision 2026-08-25 — pressure-tested, and this table is downstream.**
> Swept against ~100 game screens (Character Intro / Skill Tree / Leaderboards).
> The table is not wrong, but all five of its rows are consequences of three
> earlier choices: **what the interface is made of**, **how many things may be
> true at once**, and **what the user IS on that screen** — witness, operator,
> competitor. Decide those first and these rows write themselves. Full spec,
> with the evidence behind each rule, in `registers.md`. The accent row is the
> weakest line here: hue separates nothing on its own, and shipping three worlds
> that differ only by accent is the current state of lock 2's failure.

> **Revision 2026-08-30 — the accent row is RATIFIED and APPLIED.** Kenneth
> called it: violet / cyan / gold, this table's assignment, against the build's
> Higher-Self=magenta / Brotherhood=cyan. Higher-Self had been wearing a purple
> 20 degrees off Astra's violet for the life of the app, which is a large part
> of why the three screens read as one screen. **Gold is a UI accent only** — it
> stays retired from the portrait CAST (2026-08-25); that was a generation
> constraint on FLUX, never a palette ban.
>
> It was **twelve** rule pairs, not the four the queue recorded, plus a
> thirteenth leak nobody had logged: `.mobile-tab.active` was hardcoded violet,
> so the phone tab bar never showed which world you were in at all. All of them
> now read `var(--w-accent)` / `rgba(var(--w-accent-rgb), a)`, set once on
> `[data-world="..."]` so `.app-tab`, `.mobile-tab`, `.world-portal` and
> `.world-content` cannot disagree again. A literal hue inside a world-scoped
> rule is now the defect, not the convention.
>
> Two consequences that only surfaced by applying it: `.dash-hero`'s wash was a
> fixed violet→magenta gradient in **every** world — the largest tinted surface
> on each dashboard, painting Astra's hue behind Brotherhood — and the
> Brotherhood feed colour-codes by ORIGINATING world (Recognition=Astra,
> Mission=Brotherhood, Mentor=Higher-Self) in literal hues, so it was still
> telling the old story. Both corrected.
>
> **The row's own caveat still stands and is now load-bearing.** Hue separates
> nothing. The reason this was worth doing is not that gold is better than cyan;
> it is that Higher-Self and Astra were the *same* hue family, which was masking
> whether the materials were doing any work. They are: see the Roll (2026-08-30).

---

## Standing constraints (carried in from compass / area state — not new)

- Dark, premium, cinematic, minimal. Faceless — no talking-head, no stock people.
- Finance-native restraint. No emoji-forward gamification texture, no confetti.
- Free-first asset stack (Pollinations / Cloudflare FLUX, commercial-safe
  licenses only — see `areas/alt-ego/marketing-stack.md`).
- Ships through Capacitor to mobile. Perf is a design constraint, not a
  post-launch fix.
- Every screen is potential Ferrari/Midas reel footage. Design for the screenshot.

---

## Open questions (not Kenneth's to answer yet — the layer should answer them)

- **Copy register.** Ferrari (2026-07-28) recommends swapping aspirational →
  unflinching while keeping cinematic production grade. That is a UI decision as
  much as a marketing one — it changes every string in the app. Still Kenneth's
  call, still unmade.
- **"Best version of yourself" is retired** as differentiating copy (three
  competitors own it). Replacement language not chosen. Affects hero, onboarding,
  and every empty state.
- **Peer attestation, not AI verification** is the proposed wedge
  (Chairman P1, 2026-07-29). If it lands, Brotherhood's core UI object is a
  *witness*, not a *score*. Materially different screen.
- **Two status axes in Brotherhood** (Ferrari, from the Finch decode): one rank
  earned by performing, one visible title earned by carrying someone. No
  competitor ships this. Needs a visual form.

---

## Known drift — fix before adding anything (found 2026-08-22)

The two surfaces are running two different brands right now:

| | `index.html` (site, 1,491 ln) | `alt-ego-app.html` (app, 15,960 ln) |
|---|---|---|
| Display | Fraunces | Cormorant Garamond |
| Sans | Space Grotesk | Inter Tight |
| Tokens | full `:root` set (void/obsidian/graphite/astral/pearl/fog + 3 world accents) | separate `--serif` / `--sans` / `--mono` set |

Kenneth chose the app as priority surface, so the app's type system is the one
that has to be *decided* — not defaulted to. Fraunces (variable, optical size
axis) and Cormorant Garamond (high-contrast, fragile at small sizes on dark) are
very different bets. Cormorant on a dark background at body sizes is a known
legibility problem. This is a real decision, not a merge conflict.

> **RESOLVED 2026-08-22 — measured, not assumed.** Cormorant Garamond fails:
> 0.67px hairlines at both 300 and 400, and the smallest x-height in the field
> (6.67px vs Inter Tight's 9.33px at the same nominal size). **Decision:
> Fraunces display + Inter Tight body, one system across both surfaces; no
> running text below weight 400 on void.** Full data and migration steps in
> `type-decision.md`; rerun with `type-probe.py`.

---

## P0-A resolved 2026-08-22 — the central tension has an answer

The three-layer plate approach from "What this forces" above **works**, and more
cheaply than expected: soft horizontal band masks plus a ~6% background upscale,
no ML segmentation, no cutout, no alpha in the source. Verified on a real render
(`evidence/sovereign-parallax-PASS.jpg`).

**But the constraint moved upstream.** Only 4 of the 12 existing portraits can
feed it — the same code produces a visible ghost duplicate on `jester`
(`evidence/jester-parallax-FAIL.jpg`). The art set was generated without a spec:
5 dark grounds, 4 mid, 3 effectively light-mode, subject footprint 26%–84%.

So the load-bearing dependency named above is confirmed, and now has a written
spec (`art-spec.md`) and a deterministic build-time check
(`platability-gate.py`). **The blocker on the cinematic layer is no longer
technique — it is 8 portraits.**
