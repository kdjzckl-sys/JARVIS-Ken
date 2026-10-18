# System: Motion — what the studied libraries agree on, turned into Kenneth's tokens

> Synthesis, 2026-10-18. Built from `references/platform-motion.md` (BCD 8.1.6 engine floors + its Timing canon), `motion.md`, `gsap.md`, `emil-kowalski-libs.md`, `material-3.md`, `carbon.md`, `fluent-2.md`, `open-props.md`, `linear.md`, `magic-ui.md` (via the platform canon), and the Numbers canon of every finished pattern file (`patterns/dialog`, `sheet`, `menu`, `tabs`, `combobox`, `toast`, `accordion`, `tooltip`; `select.md` and `slider.md` were empty skeletons when this was written). One fetched source: WCAG 2.2 Understanding 2.3.3. Every number below is cited to a file; every pick is labeled **Choice** with its reason. Alt. Ego floor = iOS 15.0 (`systems/ios-floor.md`).

Layer: Systems. Answers: which durations, curves, springs, distances and thresholds to use everywhere, why those, and how each one renders on iOS 15.0.

## 0. The picks on one screen

| Token | Value | One-line reason |
|---|---|---|
| `--dur-instant` | 0ms | Hover-in, popup exits, reduced-motion snaps (Open Props `--duration-instant`, Linear `highlightFadeIn: 0s`) |
| `--dur-micro` | 80ms | Press feedback (Open Props quick-1 80, `:active` .08s; Carbon fast-01 70) |
| `--dur-fast` | 150ms | Popups in, dialogs out, hover-out (M3 short3, Carbon moderate-01, Fluent fast, Linear .15s, Headless leave, cmdk) |
| `--dur-base` | 240ms | Dialog in, toast, tabs, expansion (Carbon moderate-02 "expansion, toast"; dialog + toast + tabs patterns) |
| `--dur-slow` | 380ms | Sheets, world switch, large layout (KB View Transition default; stays under the 400ms input-block ceiling) |
| `--dur-scene` | 700ms | Hero / arrival choreography, marketing (Carbon slow-02 "hero"; M3 extra-long1) |
| `--ease-standard` | `cubic-bezier(.2,0,0,1)` | On-screen moves and resizes (M3 standard; accordion, tabs, toast, menu patterns) |
| `--ease-enter` | `cubic-bezier(.05,.7,.1,1)` | Things arriving decelerate (M3 emphasized-decelerate; dialog pattern) |
| `--ease-exit` | `cubic-bezier(.3,0,1,1)` | Things leaving accelerate (M3 standard-accelerate; dialog pattern) |
| `--ease-emphasized` | `cubic-bezier(.32,.72,0,1)` | Sheets, world switch, FLIP (Vaul, Linear sheet, KB View Transition, `motion.md` FLIP) |
| `--ease-spring` | M3 default-spatial `linear()` 443ms; fallback = `--ease-emphasized` | Layout settle, 1.5% overshoot |
| `--ease-spring-pop` | M3 fast-spatial `linear()` 407ms, peak 1.094; fallback Open Props elastic-out-1 (peak 1.065, computed) | Small playful geometry only |
| Exit rule | one ladder step below its enter (≈ 0.6×) | dialog 150/240 = 0.625 |
| Distances | 2 / 4 / 8 / 16 / 24px | tooltip / anchored popup / exit + toast / dialog / content reveal |
| Stagger | 60ms per item, capped at 5 steps | Magic UI Blur Fade, `gsap.md` CSS split |

## 1. The canon

Every concrete motion number in the sources, grouped by job. "Pattern" rows are the values the tested recipes chose.

| Job | Source | Duration | Easing / spring | Distance / threshold | File |
|---|---|---|---|---|---|
| **Micro feedback** | Carbon fast-01 | 70ms | productive standard `(.2,0,.38,.9)` | button/toggle | `carbon.md` |
| | M3 short1-2 | 50 / 100ms | standard `(.2,0,0,1)` | | `material-3.md` |
| | Fluent UltraFast / Faster | 50 / 100ms | | | `fluent-2.md` |
| | Open Props quick-1 / quick-2 | 80 / 120ms | `:active { scale(.96) }` at .08s | | `open-props.md` |
| | Linear quickTransition | 100ms | ease-out-quad `(.25,.46,.45,.94)` | | `linear.md` |
| | Platform recipe 1 press | 150ms ease-out | | `scale: .96` | `platform-motion.md` |
| | M3 state-layer recipe | 200ms (short4) | standard | hover .08 / focus .10 / pressed .10 opacity | `material-3.md` |
| **Hover in / out** | Linear | in **0s**, out **.15s**; common .16s | ease-out-quad | | `linear.md` |
| | Card lift | .3s / .5s | `--ease-3`, elastic-out-2 | `translate: 0 -2px` | `open-props.md` |
| | Card lift | spring | `linear()` generator | `translateY(-4px) scale(1.02)` | `motion.md` |
| **Enter (generic)** | Motion / Emil rules | under 300ms; default 0.3s | ease-out; spring `bounce` .25 | never from `scale(0)`, start ≥ 0.9 | `motion.md` |
| | Motion example | visualDuration .35 | `bounce` .15 | `y: 8` | `motion.md` |
| | Motion presence recipe | 200ms in | ease-out | `translateY(8px) scale(.97)` | `motion.md` |
| | Fluent rule | | decelerate-mid `(0,0,0,1)` | "entering decelerate" | `fluent-2.md` |
| | Carbon entrance | | `(0,0,.38,.9)` productive / `(0,0,.3,1)` expressive | | `carbon.md` |
| **Exit (generic)** | Motion presence recipe | 160ms | ease-in | `translateY(4px) scale(.97)` | `motion.md` |
| | Headless UI recipe | leave 150ms | | | via `dialog.md` |
| | Carbon exit | | `(.2,0,1,.9)` / `(.4,.14,1,1)` | | `carbon.md` |
| | Fluent accelerate-mid | | `(1,0,1,1)` | | `fluent-2.md` |
| | M3 accelerate | | standard-accelerate `(.3,0,1,1)`; emphasized-accelerate `(.3,0,.8,.15)` | | `material-3.md` |
| **Layout / size change** | Accordion pattern | 220ms | M3 standard | height; instant under reduced motion | `accordion.md` |
| | Radix / React Aria accordion | 300ms ease-out / 250ms | | | `accordion.md` |
| | Tabs indicator pattern | 240ms | M3 standard | transform only | `tabs.md` |
| | React Aria tabs | indicator 200ms; panel height 400ms | | | `tabs.md` |
| | Carbon moderate-02 / slow-01 | 240 / 400ms | | "expansion" / "large expansion" | `carbon.md` |
| | FLIP recipe | 420ms (enter-fade 180ms) | `(.32,.72,0,1)` | translate only | `motion.md` |
| | cmdk list height | 120ms | ease | | `emil-kowalski-libs.md` |
| | Platform recipe 4 | 300ms | `(.2,0,0,1)` | WAAPI height fallback | `platform-motion.md` |
| **Overlay open / close** | Dialog pattern | **240 in / 150 out** | emphasized-decelerate in / standard-accelerate out | `16px + scale(.98)` in, `8px + scale(.98)` out; safety cap 320ms | `dialog.md` |
| | Menu pattern | **140 in / 0 out** | standard | 4px + `scale(.98)` | `menu.md` |
| | Combobox pattern | **140 in / 0 out** | `(.2,.8,.2,1)` | 4px toward the opening side | `combobox.md` |
| | cmdk palette | 150ms | ease-out | from `scale(.98)` | `emil-kowalski-libs.md` |
| | Tooltip pattern | **120 in / 0 out** | | 2px rise | `tooltip.md` |
| | Scrim | | | .72 dialog, .55 sheet (Fluent .4/.5, Carbon .6) | `dialog.md`, `sheet.md` |
| **Sheet release** | Vaul | **500ms** | `(.32,.72,0,1)` "mimics iOS's Sheet" | close if v > **0.4 px/ms** (gesture average) or drag ≥ **25%** height | `emil-kowalski-libs.md` |
| | M3 BottomSheet | | | `significantVelocityThreshold` 0.5 px/ms | `sheet.md` |
| | Vaul snaps | | | v > 0.4 and drag < 40% → one step; v > 2 → skip to end | `sheet.md` |
| | Vaul guards | scroll lock 100ms; ignore drags 500ms after open; `justReleased` 200ms when v > 0.05 | | rubber band `8·(ln(v+1)−2)` | `emil-kowalski-libs.md` |
| | Sheet pattern | **300ms** (harness cap) | same curve | tap slop 4px; snaps 50% / full | `sheet.md` |
| | KB canon | 400-500ms "large/sheet" | decelerating | | `platform-motion.md` |
| **Toast stack** | Sonner | **400ms** ease (transform/opacity/height), box-shadow 200 | | gap 14px, −0.05 scale/step, 3 visible, lift 40% on removal (500 transform / 200 opacity) | `emil-kowalski-libs.md` |
| | Sonner swipe | out 200ms ease-out; unmount 200ms | | 45px or 0.11 px/ms; off-axis `1/(1.5+|d|/20)` | `emil-kowalski-libs.md` |
| | Toast pattern | **240ms** | M3 standard | exit fade 240, unmount 320; reduced = opacity 120ms linear | `toast.md` |
| | Lifetime | Sonner 4000; Radix / Base UI / Web Awesome / React Aria 5000 | | action toasts 10 000 (pattern); errors no timer | `toast.md` |
| **Page / world transition** | KB View Transition | **380ms** | `(.32,.72,0,1)` | keep < 400ms: a running VT blocks input | `platform-motion.md`, `motion.md` |
| | Tabs panel VT | old out 140 / new in 200 | | +6px rise | `tabs.md` |
| | Carbon slow-02 | 700ms | expressive standard `(.4,.14,.3,1)` | "background dimming, hero" | `carbon.md` |
| | M3 long / extra-long | 450-600 / 700-1000ms | | | `material-3.md` |
| | Scroll reveal | .4s ease-out | | 24px; range `entry 0% entry 60-70%` | `platform-motion.md` |
| | GSAP reveal / scene | scrub 0.6; SplitText 0.9s `power4.out`, stagger .08 | `ease: "none"` when scrubbed | 40px (CSS equiv), 48px panels, `yPercent: 110` lines | `gsap.md` |
| | Magic UI Blur Fade | 0.4s | | 6px offset, 6px blur, **60ms** stagger | `platform-motion.md` (from `magic-ui.md`) |
| **Tooltip / hover delays** | Tooltip pattern | open **600**, warm skip **300**, close **150**, focus **0** | | Radix 700 / Base UI 600 / Zag 400 / Web Awesome 150 | `tooltip.md` |
| | Menu hover-open | Base UI 100, React Aria 200 | | long-press: Ark ~700 | `menu.md` |
| **Springs** | M3 Expressive (damping ratio / stiffness) | spatial fast 0.6/800 (~407ms, peak 1.094), default 0.8/380 (~443ms, peak 1.015), slow 0.8/200 (~611ms) | effects 1.0/3800, 1.0/1600, 1.0/800 ≈ ease-out ~150 / 230 / 325ms | spatial may overshoot, effects never | `material-3.md` |
| | Open Props `--ease-spring-3` | .5s | `linear()`, peak 1.163 at ~27%, undershoot 0.974 | fallback elastic-out-3 `(.5,1.25,.75,1.25)` | `open-props.md` |
| | Motion | `duration` 0.3 default | `bounce` 0.25 default (−1..1) | physics overrides bounce | `motion.md` |
| | Motion scroll smoothing | | `stiffness 100, damping 30, restDelta .001` | | `motion.md` |
| **Ladders** | M3 | 50/100/150/200 · 250/300/350/400 · 450-600 · 700-1000 | | | `material-3.md` |
| | Carbon | 70 / 110 / 150 / 240 / 400 / 700 | | | `carbon.md` |
| | Fluent | 50 / 100 / 150 / 200 / 250 / 300 / 400 / 500 | | | `fluent-2.md` |
| | Open Props | 0 / 80 / 120 / 180 / 260 / 320 / 420 | | | `open-props.md` |
| **Harness** | CONTRACT | recipes ≤ 300ms; harness waits ~400ms to settle; reduced run ≈ 0 | | | `CONTRACT.md` |

### Where the systems disagree

1. **Toast move: 400ms (Sonner, React Aria example) vs 240ms (Carbon names "toast" at moderate-02; toast pattern).** We take 240. Carbon names this exact job, and 400 breaks the harness cap.
2. **Sheet: 500ms (Vaul) vs 300ms (sheet pattern, harness) vs the 400-500 canon.** We take 380 in production (`--dur-slow`) and keep 300 in the harness recipe. 380 is the longest value that stays under the 400ms ceiling every other "big" job respects.
3. **Exit length: 0 (menu, combobox, tooltip) vs 150 (dialog, Headless) vs 200 (Sonner swipe-out) vs 240 (toast pattern).** These aren't really contradictions. They follow two rules, made explicit in §2.4: a popup the user dismisses gets the instant step, and a system-timed exit keeps its enter duration.
4. **Tooltip open delay: 150 (Web Awesome) / 400 (Zag) / 600 (Base UI) / 700 (Radix).** We take 600 (pattern). 150 fires on every mouse pass across a toolbar.
5. **Hover in: 0s (Linear) vs eased.** `platform-motion.md` keeps 0s for dense UI only, not for a cinematic surface. Two rules, per surface (§4).
6. **Reduced motion.** There are three camps. Kill everything: Sonner `transition:none !important`, Pico's rule, the platform `.01ms` snippet, the dialog recipe. Zero the duration tokens: Carbon. Keep short opacity fades: Motion `reducedMotion="user"`, `emil-kowalski-libs.md` ("keep short opacity fades"), `platform-motion.md` §9 item 2, toast pattern 120ms linear. We take the third, and we take it by zeroing **distance**, not duration (§3.3). WCAG backs it: opacity isn't motion animation.
7. **"Emphasized" easing.** Compose stores `(.2,0,0,1)`, which is identical to standard; the real curve is a two-segment path (`material-3.md`). M3's own emphasized token isn't usable on the web. Our emphasized is the iOS/Ionic curve `(.32,.72,0,1)`, which has four independent users in the KB.
8. **Spring overshoot.** M3 default-spatial overshoots 1.5%, M3 fast 9.4%, Open Props spring-3 16.3%, and Motion's default `bounce` is 0.25. A dark, cinematic brand reads restraint as quality, so we take the two M3 springs and drop spring-3 (§2.3).
9. **Toast lifetime: 4000 (Sonner) vs 5000 (five sources, React Aria states it as a floor).** We take 5000.
10. **Release velocity: 0.4 px/ms (Vaul) vs 0.5 (M3) for sheets, 0.11 for toasts (Sonner).** These are different surfaces, so we keep both sheet values in view and take 0.4 for sheets and 0.11 for toasts, as the patterns do.
11. **Entrance curve for anchored popups.** The menu uses standard, the combobox `(.2,.8,.2,1)`, the dialog emphasized-decelerate. At 140-150ms the difference is barely visible. We unify on `--ease-enter` (§2.2 drift table).
12. **Accordion: 220 (pattern) vs 250 (React Aria) vs 300 (Radix).** We take `--dur-base` 240, which is within 20ms of the pattern.

## 2. Kenneth's motion tokens

### 2.1 Durations

Six steps. Kenneth's five plus `micro`, because press feedback at 150ms reads as lag and every ladder in the canon has a step under 100ms (Carbon 70, Open Props 80, Fluent 50/100, M3 50/100).

| Token | Value | Sits on | Used for |
|---|---|---|---|
| `--dur-instant` | **0ms** | Open Props `--duration-instant: 0ms`; Linear `highlightFadeIn: 0s`; menu, combobox and tooltip exits 0 | hover/press-in on dense UI; dismissals of anchored popups; reduced-motion snaps |
| `--dur-micro` | **80ms** | Open Props quick-1 80 + `:active` .08s; Carbon fast-01 70 | press scale, toggle thumb, checkbox tick |
| `--dur-fast` | **150ms** | M3 short3, Carbon moderate-01 ("default transition"), Fluent `durationFast`, Linear hover-out .15s, cmdk 150, dialog exit 150, Headless leave 150. Seven sources at 150 | popup/tooltip/menu enter, dialog exit, hover-out, the reduced-motion crossfade cap |
| `--dur-base` | **240ms** | Carbon moderate-02 240 ("expansion, toast"); dialog enter 240; toast 240; tabs indicator 240; between M3 short4 200 and medium1 250, Fluent normal 200 and gentle 250 | dialog enter, toast enter/move, tabs indicator, accordion height, sheet exit |
| `--dur-slow` | **380ms** | KB View Transition 380; just under Carbon slow-01 400, Sonner 400, Open Props gentle-2 420 | sheet open/snap, world switch, FLIP reorder, large expansion |
| `--dur-scene` | **700ms** | Carbon slow-02 700 ("background dimming, hero"); M3 extra-long1 700 | Alt. Ego arrival choreography, marketing reveals. Never on a control |

**Choice: 380, not 400, for slow.** `platform-motion.md` puts the View Transition input block at under 400ms. Holding slow at 380 means every slow job sits inside that ceiling, so one token serves both the sheet and the world switch.

**Choice: no 300ms step.** Every ladder has one, but no job in the canon needs one that base (240) or slow (380) doesn't cover. Fewer steps means fewer near-duplicates in review. **Harness exception:** a recipe whose motion needs `--dur-slow` sets `--dur-slow: 300ms` locally (CONTRACT keeps recipes ≤ 300ms). `sheet.md` already does this.

**Carbon's distance rule, adopted:** "the larger the change in distance (traveled) or size (scaling) of the element, the longer the animation takes" (`carbon.md`). Durations pair with distances in §2.5.

### 2.2 Easings

| Token | Value | Source | Job |
|---|---|---|---|
| `--ease-standard` | `cubic-bezier(.2,0,0,1)` | M3 standard (`material-3.md`); chosen by the accordion, tabs, toast and menu patterns | a move or resize between two on-screen resting states; tabs indicator; height |
| `--ease-enter` | `cubic-bezier(.05,.7,.1,1)` | M3 emphasized-decelerate; dialog pattern. Neighbors: Fluent decelerate-mid `(0,0,0,1)`, Carbon entrance `(0,0,.38,.9)` | anything appearing: dialog, popup, toast first frame, reveal |
| `--ease-exit` | `cubic-bezier(.3,0,1,1)` | M3 standard-accelerate; dialog pattern. Neighbors: Carbon exit `(.2,0,1,.9)`, Motion recipe `ease-in` | anything leaving |
| `--ease-emphasized` | `cubic-bezier(.32,.72,0,1)` | Vaul TRANSITIONS.EASE, Linear's sheet, KB VT default, `motion.md` FLIP; `tailwind-v4.md` calls it `--ease-cinematic` | sheets, world switch, FLIP, scrim fade paired with a sheet |
| `--ease-spring` | see §2.3 | | |
| `--ease-spring-pop` | see §2.3 | | |

**Rejected:** Fluent accelerate-mid `(1,0,1,1)`, which is too harsh at 150ms. Carbon productive, which is a fine curve but duplicates M3 standard, and one family is easier to audit. Linear ease-out-quad, which belongs to Linear's cockpit look; one-file tools may still use it (§4.3).

**Drift to fix on next touch** (no urgency; every gap is ≤ 30ms or a near-identical curve). This system file doesn't edit patterns.

| Pattern | Now | Token | Δ |
|---|---|---|---|
| `menu.md` enter | 140ms standard | `--dur-fast` + `--ease-enter` | +10ms, curve |
| `combobox.md` enter | 140ms `(.2,.8,.2,1)` | `--dur-fast` + `--ease-enter` | +10ms, curve |
| `tooltip.md` enter | 120ms | `--dur-fast` | +30ms (or keep 120: a tooltip is read-blocking) |
| `accordion.md` | 220ms standard | `--dur-base` + `--ease-standard` | +20ms |
| `sheet.md` | 300ms emphasized | `--dur-slow` in production, 300 in the harness | +80ms off-harness |
| `dialog.md`, `toast.md`, `tabs.md` | 240/150, 240, 240 | match | 0 |

### 2.3 Springs (as `linear()`, with a cubic-bezier fallback)

| Token | `linear()` source | Settle | Peak | Fallback (iOS < 17.2) | Fallback peak | Use |
|---|---|---|---|---|---|---|
| `--ease-spring` + `--dur-spring: 443ms` | M3 default-spatial 0.8/380 (`material-3.md`, computed curve) | ~443ms | 1.015 | `--ease-emphasized` `(.32,.72,0,1)` | 1.0 (no overshoot) | card/layout settle, sheet snap, world-switch element morphs |
| `--ease-spring-pop` + `--dur-spring-pop: 407ms` | M3 fast-spatial 0.6/800 | ~407ms | 1.094 | Open Props `--ease-elastic-out-1` `cubic-bezier(.5,.75,.75,1.25)` | 1.065 (computed this session) | press release, chip/badge pop, a "lift" on tap |

**Choice: M3's springs over Open Props spring-3.** They come with a published physics origin (damping ratio and stiffness), the two speeds share a family, and their overshoot (1.5% / 9.4%) is calm, where spring-3's 16% reads as toy-like on a dark cinematic UI.

**Choice: the pop fallback undershoots its target** (1.065 vs 1.094). A fallback that bounces less than the real spring is safe. One that bounces more (elastic-out-3 peaks 1.131) is louder on the oldest phones.

**Rules carried from the sources:**
- Overshoot only on `translate`/`scale`/`rotate`, never on `height`, `clip-path` or opacity (`open-props.md`). Spatial springs bounce; effect springs (opacity, color) never do (`material-3.md`). An effect that wants a spring gets `--ease-enter` at `--dur-fast`/`--dur-base`, the file's critically-damped stand-in (`material-3.md` gives ~150 / 230ms).
- `linear()` isn't velocity-aware: interrupting restarts the curve (`motion.md`). Fine for hover and enter. A drag release needs JS (§3.2).
- `--dur-spring` (443) and `--dur-spring-pop` (407) exceed the harness's 300ms cap. A recipe that uses them overrides them to 300ms locally, which compresses the same shape.

### 2.4 Exit faster than enter

**Rule (Choice): an exit is one ladder step below its enter, which comes to about 0.6×.** In ladder terms: base → fast (240 → 150 = 0.625), slow → base (380 → 240 = 0.63), fast → instant (popups). Evidence: dialog 150/240 = 0.625, Headless 150/200 = 0.75, Motion recipe 160/200 = 0.8. The ratio comes from the dialog pattern's reasoning, "exits shorter than entrances; the user already decided".

Two refinements reconcile every pattern in the canon:
1. **An anchored popup the user dismisses** (menu, combobox, tooltip) exits at `--dur-instant`. `menu.md`: an exit animation "buys nothing and needs JS presence on iOS < 18".
2. **A system-timed exit** (toast timeout) keeps its enter duration (`toast.md`: 240 in, 240 fade). The user didn't decide, so the departure needs to be noticed. A user swipe on a toast is a user decision and follows Sonner: 200ms ease-out, which rounds to `--dur-fast` here.

### 2.5 Distance: how far things move

| Token | Value | Source | Pairs with |
|---|---|---|---|
| `--dist-xs` | **2px** | tooltip 2px rise (`tooltip.md`); card hover lift −2px (`open-props.md`) | `--dur-fast` |
| `--dist-sm` | **4px** | menu 4px, combobox 4px toward the side it opens from; Motion exit 4px | `--dur-fast` |
| `--dist-md` | **8px** | dialog exit 8px; Motion presence enter 8px; Motion example `y: 8` | `--dur-base` exit, toast reflow |
| `--dist-lg` | **16px** | dialog enter 16px | `--dur-base` |
| `--dist-xl` | **24px** | scroll reveal 24px (`platform-motion.md`) | `--dur-slow` / `--dur-scene` |
| marketing only | 40-48px | `gsap.md` CSS reveal 40px, panels `y: 48` | `--dur-scene` |
| edge-anchored | 100% of own size | sheet `translate3d(0,100%,0)`; toast `translateY(100%)` (Sonner) | `--dur-slow` / `--dur-base` |

Rules:
- **Move toward where it came from.** An anchored popup moves from its anchor side. A sheet or toast comes from its screen edge by its own size, because it lives off-screen. A centered dialog rises 16px. Nothing flies across the screen.
- **Scale floor:** `--scale-enter: .98` (dialog, cmdk). `.97` appears in toasts (`motion.md`), and we fold it into .98. `--scale-press: .96` (Open Props, platform recipe 1). **Never start below .9** (Emil via `motion.md`).
- **Small numbers carry the feel** (`magic-ui.md`: 6px over 0.4s "resolves rather than flies in"). If a reveal needs more than 24px to be noticed, the problem is the content, not the distance.

### 2.6 Stagger

| Token | Value | Source |
|---|---|---|
| `--stagger` | **60ms** per item | Magic UI Blur Fade 60ms; `gsap.md` CSS equivalent `calc(var(--i) * 60ms)` |
| `--stagger-lines` | **80ms** (headline lines) | GSAP SplitText recipe `stagger: 0.08` (`gsap.md`) |
| cap | **5 steps** (≤ 300ms of offset); items past the cap share the last delay | **Choice.** Aceternity's demos keep a headline "well under a second" (`aceternity.md`, UNVERIFIED as a constant). 5 × 60 keeps the last item inside `--dur-scene` |

Stagger only on entry, only once (`whileInView … once`, `motion.md`), and never on lists the user scrolls through repeatedly. Exits don't stagger (`platform-motion.md`: `@starting-style` can't orchestrate exits anyway). Under reduced motion `--stagger` = 0.

### 2.7 Thresholds and delays (constants, not CSS tokens)

| Constant | Value | Source |
|---|---|---|
| Tooltip open / warm-skip / close / keyboard | 600 / 300 / 150 / 0ms | `tooltip.md` |
| Submenu hover-open | 100-200ms | Base UI 100, React Aria 200 (`menu.md`) |
| Long-press open | 500-700ms | Ark ~700 (`menu.md`; native feel UNVERIFIED) |
| Sheet release | v > 0.4 px/ms (gesture average) or ≥ 25% of visible height; flick step v > 0.4 and drag < 40%; v > 2 skips | Vaul (`emil-kowalski-libs.md`, `sheet.md`) |
| Sheet guards | scroll lock 100ms; ignore drags 500ms after open; `justReleased` 200ms when v > 0.05; tap slop 4px | Vaul; slop is `sheet.md`'s own |
| Rubber band | `8 * (Math.log(v + 1) - 2)`, clamped `min(-d, 0)` | Vaul |
| Toast | 5000ms lifetime, 10 000 with an action, errors untimed; 3 visible; gap 14px; scale −0.05/step; swipe 45px or 0.11 px/ms; resume needs ≥ 1500ms left | `toast.md` |
| Exit safety cap | 320ms timer after `[data-closing]` | `dialog.md` |
| Live-region debounce | 300ms | `combobox.md` |

## 3. Rules

### 3.1 What motion is for

Every animation must do one of three jobs. If it does none, it's decoration and needs a surface that allows it.

| Job | It answers | Examples from the canon |
|---|---|---|
| **Orientation** | Where did this come from, and where did it go? | dialog rises 16px; sheet from the bottom edge; toast from its edge; popup from its anchor side; VT morph between worlds |
| **Feedback** | Did my input register? | press `scale(.96)` at micro; state-layer opacity (M3 .08/.10/.10); hover-out fade |
| **Continuity** | Is this the same thing, changed? | tabs indicator slide; FLIP reorder; shared-element morph; accordion height |
| *Decoration* | none of the above | ambient loops (Open Props `float 3s … infinite`, `pulse 2s`); parallax (WCAG's named example of non-essential animation); aceternity backgrounds "several seconds … infinite" |

- **Decoration is allowed in two places only:** one signature effect on a marketing page (`platform-motion.md`: "not five effects") and an Alt. Ego scene moment (arrival in a world). Both are off under reduced motion. Cockpits and forms get none.
- **Frequency discounts motion.** Something opened dozens of times a session (a menu) gets one perceptible beat at `--dur-fast` and an instant exit (`menu.md`). Something seen once a session (world arrival) can spend `--dur-scene`.
- **Don't animate keyboard-initiated actions** (Emil, via `motion.md`). A keyboard user already knows where they are. This is why one-file tools are near-zero motion.
- **Compositor only for anything long or frequent:** `transform`/`translate`/`scale`/`opacity`. `height`, `filter` and gradients go to the main thread, which is the mid-tier Android jank stack (`platform-motion.md`, `motion.md`). Height animation is allowed only at `--dur-base`, on one element at a time.

### 3.2 Interruptibility

1. **Reversible state uses transitions, never keyframes.** Sonner's rule (Emil): keyframes aren't interruptible; transitions "can be interrupted and retargeted." Open/close toggles, hover, tabs indicator, toast stack: transitions. One-shot entrances (palette open) may use `@keyframes`.
2. **`linear()` springs restart on interrupt** (`motion.md`). That's acceptable for hover and enter. For drag release, use the finger: write `transform` on the one element per frame (Emil's lag finding: never a CSS variable over a subtree), then hand off to a transition with `--ease-emphasized` (Alt. Ego) or a Motion physics spring that inherits velocity (Next.js).
3. **A View Transition is a screenshot.** It blocks input for its duration, so keep it ≤ `--dur-slow`. Consume `ready`, `updateCallbackDone` and `finished`, because engines reject different members on interrupt (`platform-motion.md` recipe 2).
4. **WAAPI:** `finished` rejects with `AbortError` on cancel, so always `.catch(() => {})`. `fill: 'forwards'` freezes style, so use `commitStyles()` then `cancel()` (`platform-motion.md`).
5. **FLIP re-entry:** measure the current rect mid-flight, cancel, and animate from there (`motion.md` recipe 2).
6. **Never wait on `transitionend` alone.** Arm a timer at the exit duration + 80ms (the dialog's 320ms cap for a 240ms budget), and close synchronously when the computed duration is 0 (`dialog.md`).
7. **Timers pause on hover, focus and `visibilitychange`** (Sonner, `toast.md`).

### 3.3 Reduced motion

**Basis (fetched: WCAG 2.2 Understanding 2.3.3, Animation from Interactions, Level AAA):** "Motion animation triggered by interaction can be disabled", "unless the animation is essential to the functionality or the information being conveyed." Motion animation is the "addition of steps between conditions to create the illusion of movement or to give a sense of a smooth transition." The page states "Motion animation does not include changes of color, blurring, or opacity", **but** an erratum amends the definition "to *not* exclude blurring". So treat blur as motion and opacity/color as safe. It names parallax as non-essential, warns that vestibular reactions "include dizziness, nausea and headaches", and lists sufficient techniques C39 (CSS `prefers-reduced-motion`) and SCR40 (the same query in JS). `prefers-reduced-motion` ships from iOS 10.3 (`platform-motion.md`), inside the floor.

**Policy (Choice): zero the movement, keep the meaning.** Under `prefers-reduced-motion: reduce`, distance tokens go to 0, scales to 1, springs to `linear`, and long durations cap at `--dur-fast`. Components written against the tokens then become ≤ 150ms crossfades with no per-component code. This beats Carbon's approach (zeroing durations, `carbon.md`), which also kills the opacity cue that tells the user the state changed (`platform-motion.md` §9 item 2).

| Becomes **instant** | Becomes a **crossfade** (≤ 150ms, opacity only) | **Unchanged** |
|---|---|---|
| height/size animation: accordion, list height (`accordion.md`: "vestibular-relevant on full-width panels"), via `--dur-size` → 0 | dialog, menu, popover, tooltip, toast entrances (distance → 0, so only the fade remains) | the finger: a sheet or toast drag still tracks 1:1 (`sheet.md`: "direct manipulation is not decorative") |
| sheet snap after release | world switch: skip the View Transition API (`platform-motion.md`) and run the class crossfade | color and state-layer transitions (M3 opacity layers) |
| tabs indicator slide, FLIP reorder (they move) | toast stack: front only; hide non-front if overlap reads badly (`emil-kowalski-libs.md`) | focus rings |
| parallax, scrub, pinned scenes, auto-play, ambient loops: **off** (GSAP `matchMedia` branch, `gsap.md`) | scroll reveals: content is simply visible (`platform-motion.md` recipe 3) | |
| blur in reveals (the WCAG erratum counts blur as motion): drop the blur | | |
| stagger → 0 | | |

**Don't** ship Sonner's or Pico's `!important` kill-all rule. It removes the crossfade too (`emil-kowalski-libs.md`, `pico.md` via `platform-motion.md`). The dialog recipe going fully instant is a pattern-level exception (a synchronous close path), not the system default.

### 3.4 iOS 15.0 delivery plan, per token

| Token / technique | At iOS 15.0 | Native from | Fallback at the floor |
|---|---|---|---|
| `--dur-*`, `--dist-*`, `--scale-*`, `--stagger` | **ships** | — | — |
| `--ease-standard/enter/exit/emphasized` (`cubic-bezier`) | **ships** | — | — |
| `--ease-spring`, `--ease-spring-pop` (`linear()`) | fallback | **17.2** | the custom property *defaults* to the bezier; `html.has-linear` (set by JS from `CSS.supports`) swaps in `linear()` |
| individual `translate` / `scale` / `rotate` | **ships** | 14.5 | — |
| `prefers-reduced-motion` | **ships** | 10.3 | — |
| WAAPI `animate()`, `finished`, `getAnimations()` | **ships** | 13.4 | — (it *is* the fallback for everything below) |
| enter from `display:none` (`@starting-style`) | fallback | 17.5 | set the entered class after `requestAnimationFrame` ×2, or WAAPI on insert |
| exit to `display:none` (`allow-discrete`) | fallback | 17.4 | `[data-closing]` + transition, then hide on `transitionend` or the safety timer; or WAAPI then `hidden = true` |
| world switch (View Transitions) | fallback | **18** (types 18.2) | class crossfade: old out at fast/exit, swap, new in at base/enter = 390ms, about the VT's 380 |
| scroll reveal (`animation-timeline: view()`) | fallback | **26** | IntersectionObserver adds `.in`; content visible by default |
| `height: auto` (`interpolate-size`) | fallback | **never** (no WebKit version) | WAAPI measure-then-animate at `--dur-size` |
| animated accent angle/gradient (`@property`) | static | 16.4 | the ring doesn't rotate; put the static look in the base rule |
| WAAPI `composite: 'add'` | avoid | 16 | absolute keyframes |

**Why a JS class and not `@supports` for `linear()`:** pattern wave 1 found that the harness's `--floor` patches only the JS `CSS.supports`, while a stylesheet's `@supports` still sees the real engine (`CONTRACT.md`). Gating on `html.has-linear` keeps CSS and JS on one decision. A second trap: a custom property may legally *hold* `linear(...)` on any engine, but `transition-timing-function: var(--ease-spring)` is then invalid at computed time and falls back to `ease`, not to your bezier (`open-props.md` reasoning). So the property must *default* to the bezier and be *upgraded*, never the reverse.

**Harness gap (finding):** `linear()` isn't on the `--floor` shim's list of patched `CSS.supports` checks (`CONTRACT.md`), and Playwright WebKit 26.5 implements it. So the bezier fallback never runs in the harness. It's safe by construction (it's the default declaration) but verified only by reasoning. To prove it, add `linear(` to the floor shim's patched list.

## 4. Per surface

### 4.1 Alt. Ego (single HTML, CSS-only, cinematic, Capacitor, iOS 15.0 floor)

| Job | Recipe | Tokens |
|---|---|---|
| Press | `scale: var(--scale-press)` in at `--dur-micro`; release with `--ease-spring-pop` over `--dur-spring-pop` | pop fallback on iOS < 17.2 |
| Hover (pointer devices only) | **Choice:** in at `--dur-fast` / out at `--dur-base`, `--ease-standard`; no 0s-in (`platform-motion.md`: 0ms is a dense-UI move). Gate with `@media (hover: hover)` (engine version UNVERIFIED in this KB) | |
| Dialog | in `--dur-base` `--ease-enter` from `--dist-lg` + `--scale-enter`; out `--dur-fast` `--ease-exit` to `--dist-md` | matches `dialog.md` |
| Menu / combobox / tooltip | in `--dur-fast` `--ease-enter` from `--dist-sm` (tooltip `--dist-xs`); out `--dur-instant` | §2.2 drift |
| Sheet | open/snap `--dur-slow` `--ease-emphasized`; release thresholds §2.7; drag writes `transform` directly | Vaul's 500ms is an option if a device test says 380 feels clipped |
| Toast | `--dur-base` `--ease-standard`; timed exit `--dur-base` fade; swipe exit `--dur-fast` | `toast.md` constants |
| Accordion / size | `--dur-size` (= base) `--ease-standard`, WAAPI measure on WebKit | instant under reduced motion |
| **World transition** | `html.has-vt` (iOS 18+): `document.startViewTransition`, `::view-transition-group(*)` at `--dur-slow` `--ease-emphasized`. Below 18: class crossfade (§3.4). Either path: re-tint by changing `--w-accent` on `[data-world]` and transitioning the *resolved* properties (`background-color`, `border-color`, `color`) at `--dur-slow`. Resolved colors interpolate on iOS 15; only animating the custom property itself needs `@property` (16.4). Accents stay the ratified `#9D7FFF` / `#6FE2FF` / `#E8B84B` | skip the VT under reduced motion |
| World arrival (scene) | IO reveal: `--dist-xl` rise + opacity over `--dur-scene` `--ease-enter`, `--stagger` 60ms, cap 5; once per session | no blur under reduced motion |
| Don't | GSAP or Motion in the document; WebGL; scroll-driven as the only path (iOS 26); `interpolate-size` as the only path; ambient loops on interactive screens | `motion.md`, `gsap.md`, `platform-motion.md` |

### 4.2 Next.js production (React 19, Tailwind v4, shadcn, Motion)

| Concern | Setting |
|---|---|
| Global | `<MotionConfig reducedMotion="user">` at the root (`motion.md`): disables transform and layout animation and keeps opacity/backgroundColor, which is exactly §3.3's policy |
| Tweens | `{ duration: dur.base, ease: ease.enter }`. Motion takes a 4-number bezier array (`motion.md`) |
| Springs | **Choice:** pass explicit physics (`motion.md`: "prefer always passing explicit values") matching the M3 tokens. Damping coefficient = 2ζ√(k·m), computed: spatial k 380 / c 31.2, pop k 800 / c 33.9, slow k 200 / c 22.6. Assumes Motion's spring is the standard m·x″ + c·x′ + k·x model, the same model as `motion.md`'s own `springEase` generator; not stated in Motion's docs (UNVERIFIED) |
| Presence | `AnimatePresence` stays mounted, condition inside, stable keys (`motion.md`). `exit` uses `transition.exit` (one step down) |
| Layout | `layout` / `layoutId` with `spring.spatial`; `layout="position"` for text/images |
| Simple enter/exit with no React state | `@starting-style` + `allow-discrete` on evergreen browsers (`platform-motion.md`). Don't ship Motion for a reveal |
| Tailwind v4 | map easings into `@theme inline` (`--ease-*` is a theme namespace, `tailwind-v4.md`); durations have no namespace row in that file, so use arbitrary values such as `duration-[var(--dur-base)]` (exact v4 syntax UNVERIFIED) |
| Bundle | `m` + `LazyMotion` ≈ 5kb initial vs ~43kb full (`motion.md`) on marketing-adjacent routes |

### 4.3 One-file tools and cockpits (dense, keyboard-first)

Near-zero motion. Hover/selection highlight in at `--dur-instant` and out at `--dur-fast` with Linear's ease-out-quad `(.25,.46,.45,.94)` (`linear.md`). Popups open in `--dur-fast` or instantly when opened by keyboard (Emil's rule). Exits instant. No springs, no stagger, no View Transitions, no reveals (Open Props: dashboards SKIP). `content-visibility: auto` on long tables is a perf hint, not motion (`platform-motion.md`). Data values update with no animation: a moving number in a dense table is noise.

### 4.4 Marketing (Auctus static site, GSAP scenes)

| Concern | Setting |
|---|---|
| Budget | one signature effect per page (`platform-motion.md`) |
| Engine rule | state → CSS/Motion; time or scroll across a scene → GSAP (`gsap.md`) |
| Pinned scene | `pin: true, scrub: 0.6, end: "+=200%"`, `ease: "none"` inside the scrubbed timeline (`gsap.md`) |
| Headline | SplitText `mask: "lines"`, `yPercent: 110`; **Choice:** `duration: 0.7` (`--dur-scene`) vs the recipe's 0.9, with `stagger: 0.08` and `power4.out` (`gsap.md`). Passing our bezier tokens to GSAP needs a custom-ease plugin, which isn't in the KB (UNVERIFIED), so use GSAP's named eases |
| Reveal without GSAP | `animation-timeline: view()` behind `@supports`, IO fallback, `--dist-xl` to 40px, range `entry 0% entry 60%` (`platform-motion.md`, `gsap.md`) |
| Reduced motion | `gsap.matchMedia()` with `(prefers-reduced-motion: no-preference)`: no pin, static readable layout (`gsap.md`) |
| Don't | scroll-jacking (Observer, smooth scroll) without the `apple-design-interaction` review; a no-code animation builder on GSAP (license, `gsap.md`) |

## 5. Tokens block

### 5.1 CSS (paste into `<style>`; no `@supports`)

```css
:root {
  /* durations */
  --dur-instant: 0ms;  --dur-micro: 80ms;  --dur-fast: 150ms;
  --dur-base: 240ms;   --dur-slow: 380ms;  --dur-scene: 700ms;
  --dur-size: var(--dur-base);              /* height/size jobs; 0 under reduced motion */
  --dur-spring: 443ms; --dur-spring-pop: 407ms;   /* M3 settle times (material-3.md) */

  /* easings */
  --ease-standard:   cubic-bezier(.2, 0, 0, 1);
  --ease-enter:      cubic-bezier(.05, .7, .1, 1);
  --ease-exit:       cubic-bezier(.3, 0, 1, 1);
  --ease-emphasized: cubic-bezier(.32, .72, 0, 1);
  /* springs DEFAULT to their bezier fallback; html.has-linear upgrades them */
  --ease-spring:     var(--ease-emphasized);
  --ease-spring-pop: cubic-bezier(.5, .75, .75, 1.25);   /* Open Props elastic-out-1 */

  /* distance, scale, stagger */
  --dist-xs: 2px; --dist-sm: 4px; --dist-md: 8px; --dist-lg: 16px; --dist-xl: 24px;
  --scale-enter: .98; --scale-press: .96;
  --stagger: 60ms; --stagger-lines: 80ms;
}
html.has-linear {   /* iOS 17.2+, Chromium 113+ (platform-motion.md) */
  --ease-spring: linear(0,.053,.176,.324,.474,.609,.723,.815,.884,.934,.969,.991,1.005,1.012,1.015,1.015,1.014,1.012,1.009,1.007,1.005,1.004,1.002,1.001,1);
  --ease-spring-pop: linear(0,.094,.302,.539,.752,.914,1.02,1.076,1.094,1.089,1.07,1.048,1.027,1.011,1,.993,.991,.991,.993,.995,.997,.999,1,1.001,1);
}
@media (prefers-reduced-motion: reduce) {
  /* list html.has-linear too: it out-specifies :root and would keep the springs */
  :root, html.has-linear {
    --dist-xs: 0px; --dist-sm: 0px; --dist-md: 0px; --dist-lg: 0px; --dist-xl: 0px;
    --scale-enter: 1; --scale-press: 1;
    --dur-base: 150ms; --dur-slow: 150ms; --dur-scene: 150ms;   /* crossfade cap */
    --dur-size: 0ms; --dur-spring: 150ms; --dur-spring-pop: 150ms;
    --ease-spring: linear; --ease-spring-pop: linear;
    --stagger: 0ms; --stagger-lines: 0ms;
  }
}

/* usage: a dialog written once, correct in all three modes */
.panel { opacity: 0; translate: 0 var(--dist-lg); scale: var(--scale-enter);
  transition: opacity var(--dur-fast) var(--ease-exit), translate var(--dur-fast) var(--ease-exit), scale var(--dur-fast) var(--ease-exit); }
.panel[data-open] { opacity: 1; translate: 0 0; scale: 1;
  transition-duration: var(--dur-base); transition-timing-function: var(--ease-enter); }
.btn:active { scale: var(--scale-press); transition: scale var(--dur-micro) var(--ease-standard); }
.btn { transition: scale var(--dur-spring-pop) var(--ease-spring-pop); }
```

`translate` and `scale` are individual-transform properties (iOS 14.5, `platform-motion.md` §8), so a hover `scale` and an entry `translate` never overwrite each other.

### 5.2 The JS class (inline in `<head>`, before first paint)

```html
<script>
(function () {
  var d = document.documentElement, ok = window.CSS && CSS.supports;
  if (ok && CSS.supports('transition-timing-function', 'linear(0, 1)')) d.classList.add('has-linear');
  if (typeof document.startViewTransition === 'function') d.classList.add('has-vt');
  if (ok && CSS.supports('animation-timeline', 'view()')) d.classList.add('has-sda');
})();
</script>
```

Read tokens back in JS for WAAPI so CSS stays the single source: `parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--dur-base'))` returns 240, or 150 under reduced motion.

### 5.3 Motion (framer) preset, mirroring the CSS

```ts
// lib/motion-tokens.ts  (use with <MotionConfig reducedMotion="user">)
export const dur = { instant: 0, micro: 0.08, fast: 0.15, base: 0.24, slow: 0.38, scene: 0.7 } as const; // seconds
export const ease = {
  standard:   [0.2, 0, 0, 1],
  enter:      [0.05, 0.7, 0.1, 1],
  exit:       [0.3, 0, 1, 1],
  emphasized: [0.32, 0.72, 0, 1],
} as const;
// M3 Expressive spatial springs; damping = 2·ζ·√(k·m), computed (see §4.2)
export const spring = {
  spatial: { type: "spring", stiffness: 380, damping: 31.2, mass: 1 }, // ζ 0.8, ~443ms
  pop:     { type: "spring", stiffness: 800, damping: 33.9, mass: 1 }, // ζ 0.6, ~407ms, peak ~1.09
  slow:    { type: "spring", stiffness: 200, damping: 22.6, mass: 1 }, // ζ 0.8, ~611ms
} as const;
export const dist = { xs: 2, sm: 4, md: 8, lg: 16, xl: 24 } as const; // px
export const scale = { enter: 0.98, press: 0.96 } as const;
export const stagger = { item: 0.06, lines: 0.08 } as const;

export const t = {
  enter:   { duration: dur.base, ease: ease.enter },
  exit:    { duration: dur.fast, ease: ease.exit },      // one step down
  popIn:   { duration: dur.fast, ease: ease.enter },     // menu, popover, tooltip
  sheet:   { duration: dur.slow, ease: ease.emphasized },
  move:    { duration: dur.base, ease: ease.standard },  // tabs indicator, reflow
  layout:  spring.spatial,
  fade:    { duration: dur.fast, ease: "linear" },
} as const;

// e.g. a dialog panel
export const dialogPanel = {
  initial: { opacity: 0, y: dist.lg, scale: scale.enter },
  animate: { opacity: 1, y: 0, scale: 1, transition: t.enter },
  exit:    { opacity: 0, y: dist.md, scale: scale.enter, transition: t.exit },
};
```

With `reducedMotion="user"`, Motion drops the `y`/`scale` parts and keeps the opacity, the same result as the CSS block's zeroed distances. The difference: opacity keeps its 240ms instead of the 150ms cap. That's acceptable; it's not motion under 2.3.3.

## UNVERIFIED in this file

1. `@media (hover: hover)` engine versions (not in any KB file).
2. Motion's spring equation matches m·x″ + c·x′ + k·x (the damping values in §4.2/§5.3 depend on it).
3. Tailwind v4 arbitrary duration syntax `duration-[var(--dur-base)]`.
4. A GSAP custom-ease path for bezier tokens.
5. Long-press 500-700ms feeling native on iOS (carried from `menu.md`).
6. Aceternity's "headline well under a second" as a constant (carried from `aceternity.md`).
7. Whether 380ms sheets feel clipped versus Vaul's 500ms on a real iPhone (device test).
8. The bezier spring fallback path in the harness (`linear()` isn't in the `--floor` shim; §3.4).

## Sources

Fetched this session:
- https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html (2.3.3 text, Level AAA, motion-animation definition, opacity/color exclusion + blur erratum, parallax, vestibular, C39 / SCR40)

KB files read in full (not URLs): `areas/learning/ui-libraries/CONTRACT.md`; `systems/ios-floor.md`; `references/platform-motion.md`, `motion.md`, `gsap.md`, `emil-kowalski-libs.md`, `material-3.md`, `carbon.md`, `fluent-2.md`, `open-props.md`, `linear.md`; Numbers canon sections of `patterns/dialog.md`, `sheet.md`, `menu.md`, `tabs.md`, `combobox.md`, `toast.md`, `accordion.md`, `tooltip.md` (`select.md` and `slider.md` were skeletons). Grepped for single facts: `references/magic-ui.md`, `aceternity.md`, `tailwind-v4.md`.

Computed this session (Node, scratchpad): bezier peaks for Open Props elastic-out-1 (1.065) and elastic-out-3 (1.131); spring damping coefficients from M3 ζ/k; peaks of the M3 `linear()` strings (1.094, 1.015).
