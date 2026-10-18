# Platform motion: what the browser animates without a library

> Verified 2026-10-18 · engine versions from MDN browser-compat-data (npm snapshot `@mdn/browser-compat-data` 8.1.6, cross-checked against per-feature JSON on `main`) · timing numbers from the existing `references/*.md` files · Alt. Ego floor = iOS 15.0 (Android: evergreen Chromium WebView, minSdk 24)

Layer: Platform. Answers: which motion primitive ships from which engine version, what JS motion library it replaces (`motion.md`, `gsap.md`), what it cannot replace, and the code to use on a CSS-only app that must still run on iOS 15.0.

**Version note.** BCD marks `safari_ios` and `webview_android` as mirrors of Safari and Chrome. The npm snapshot resolves them. iOS Safari numbers below are the resolved values. Android WebView = the Chromium version of the same feature. Firefox scroll-driven animations read `preview` in the 8.1.6 snapshot and `159` in the `main` JSON fetched the same day: treat as "shipping in the 159 train, not yet in a release snapshot". Firefox is irrelevant to Alt. Ego (WKWebView + Chromium WebView only) and is listed for the web surfaces.

## Floor table

| Feature | Chrome | Firefox | Safari | iOS Safari | Android WebView | Alt. Ego verdict vs iOS 15.0 |
|---|---|---|---|---|---|---|
| View Transitions, same-document (`document.startViewTransition`, `view-transition-name`) | 111 | 144 | 18 | 18 | 111 | **Ships with fallback**: no-API path = run the update directly (instant swap or a class-driven CSS crossfade). Blocked as a *native* effect until iOS 18. |
| `ViewTransition.types` / `startViewTransition({update, types})` | 125 | 147 | 18.2 | 18.2 | 125 | Ships with fallback (omit types; style by a class on `<html>`). Blocked until iOS 18.2. |
| `view-transition-class` | 125 | 144 | 18.2 | 18.2 | 125 | Ships with fallback (name each element). Blocked until iOS 18.2. |
| `:active-view-transition` | 125 | 144 | 18 | 18 | 125 | Ships with fallback (set your own `data-vt` attribute while running). |
| `view-transition-name: match-element` | 137 | 144 | 18.4 | 18.4 | 137 | Blocked until iOS 18.4; name elements explicitly. |
| Cross-document `@view-transition { navigation: auto }` | 126 | **no** | 18.2 | 18.2 | 126 | N/A: Alt. Ego is one document. Marketing sites: progressive enhancement only, Firefox has none. |
| Scroll-driven animations: `animation-timeline: scroll()/view()` | 115 | 159 (main JSON) / preview (8.1.6) | 26 | 26 | 115 | **Ships with fallback** (IntersectionObserver adds a class). Blocked as native until iOS 26. |
| `animation-range` | 115 | 159 / preview | 26 | 26 | 115 | Same as above. |
| `timeline-scope` (named timelines across subtrees) | 116 | 159 / preview | 26 | 26 | 116 | Blocked until iOS 26; no useful fallback beyond JS. |
| `linear()` easing (springs as CSS) | 113 | 112 | 17.2 | 17.2 | 113 | **Ships with fallback**: `cubic-bezier` elastic, picked by `@supports`. Blocked as a spring until iOS 17.2. |
| `@property` (typed custom props) | 85 | 128 | 16.4 | 16.4 | 85 | Ships with fallback: static gradient / no animated angle on iOS 15.0-16.3. |
| `interpolate-size: allow-keywords` | 129 | **no** | **no** | **no** | 129 | **Blocked, no WebKit version exists.** WAAPI measure-then-animate fallback (recipe 4). |
| `calc-size()` | 129 | **no** | **no** | **no** | 129 | Blocked, same as above. |
| `transition-behavior: allow-discrete` | 117 | 129 (partial: `display` transition notes in BCD) | 17.4 | 17.4 | 117 | Ships with fallback: two-step class swap / WAAPI. Blocked until iOS 17.4. |
| `@starting-style` | 117 | 129 | 17.5 | 17.5 | 117 | Ships with fallback: set the entered class one frame later (`requestAnimationFrame` x2) or WAAPI `animate()` on insert. Blocked until iOS 17.5. |
| `Element.animate()` | 36 | 48 | 13.1 | 13.4 | 37 | **Ships as-is.** |
| `Animation.finished`, `getAnimations()`, `commitStyles()`, `persist()` | 84 | 63 / 75 / 75 / 75 | 13.1 | 13.4 | 84 | **Ships as-is.** |
| WAAPI `composite` (KeyframeEffect) | 84 | 80 | 16 | 16 | 84 | Ships with fallback: don't use `composite: 'add'`; write absolute keyframes. Blocked until iOS 16. |
| Individual transforms `translate` / `scale` / `rotate` | 104 | 72 | 14.1 | 14.5 | 104 | **Ships as-is.** |
| `prefers-reduced-motion` | 74 | 63 | 10.1 | 10.3 | 74 | **Ships as-is.** |
| `content-visibility: auto` | 85 | 125 | 18 (partial; BCD removes the partial flag at 26) | 18 (partial) / 26 | 85 | Ships with fallback: an unsupported engine ignores it and renders everything (correct, just not skipped). Treat as a perf hint only. |
| `scrollend` event | 114 | 109 | 26.2 | 26.2 | 114 | Ships with fallback: debounce `scroll` (~100 ms). Blocked until iOS 26.2. |

Read it as a ladder: on iOS 15.0 you have WAAPI, individual transforms, `prefers-reduced-motion`, and plain transitions/keyframes. Everything else is progressive enhancement.

## 1. View Transitions

**What it is.** The browser snapshots the old state, runs your DOM update, snapshots the new state, then cross-fades the two via `::view-transition-*` pseudo-elements. Elements with a unique `view-transition-name` get their own group and morph position/size between states.

**Replaces** (from `motion.md`): `layoutId` shared-element morphs between two states, `AnimatePresence` page/route cross-fades, `animateView`. It is the native engine under `motion`'s `animateView` (cited in `motion.md`).

**Cannot replace.** Interruptible gestures; velocity handoff; per-element spring physics (the group animation is a keyframe tween, springs only via `linear()` timing on the pseudo-elements); anything interactive during the transition (the page is a frozen screenshot); live layout animation inside a scrolling container.

**Minimal code.**
```css
::view-transition-group(*) { animation-duration: 380ms; animation-timing-function: cubic-bezier(0.32, 0.72, 0, 1); }
.hero { view-transition-name: hero; }       /* must be unique per page at capture time */
```
```js
document.startViewTransition(() => swapWorld(next));
```
**Types** (iOS 18.2+): `document.startViewTransition({ update, types: ['world'] })` then `:root:active-view-transition-type(world)`. UNVERIFIED: the `:active-view-transition-type()` selector's own BCD row was not fetched; only `:active-view-transition` and `ViewTransition.types` were.

**WebKit / interruption gotchas.**
- **An interrupted transition rejects on different members per engine** (`ready` / `updateCallbackDone` / `finished`). Alt. Ego already hit this. Consume all three with a catch (recipe 2) or you get unhandled-rejection noise and, in the worst case, a swallowed state update.
- A duplicate `view-transition-name` at capture time skips the transition. Name from a variable (`style="view-transition-name: card-7"`), never a shared class.
- The update callback must be the only place the DOM changes, or the "new" snapshot is wrong.
- `prefers-reduced-motion` is not honored for you. Skip the API, or set the `::view-transition-group/old/new` animation to `none`.
- During the transition, the page is a screenshot: a 380 ms transition is a 380 ms input block. Keep it under 400 ms.
- UNVERIFIED: iOS-specific snapshot quality with `backdrop-filter` and fixed-position bars. Test on a device (see `webview-ui`).

## 2. Scroll-driven animations

**What it is.** Bind an animation's progress to scroll position (`animation-timeline: scroll()`) or to an element's visibility in its scrollport (`view()`), with `animation-range` choosing the start/end (`entry`, `exit`, `cover`, `contain`). Named timelines (`scroll-timeline-name` / `view-timeline-name`) plus `timeline-scope` let one element drive another.

**Replaces:** `gsap.md` ScrollTrigger `scrub` for the simple cases (progress bars, parallax, reveal-on-entry), `motion` `useScroll` + `useTransform` (cited in `motion.md`, "CSS-only possible for the unsmoothed version"), many `whileInView` observers.

**Cannot replace.** Pinning with `pin`/`pinSpacing` choreography across scenes, `snap` to labels, scroll smoothing (`useSpring` on scroll value, ScrollSmoother), timelines mixing time and scroll, callbacks (`onEnter`, `onLeave`), and anything on iOS < 26 (no native path). Scroll-driven runs off the main thread in Chromium for compositor-only properties (`transform`, `opacity`); UNVERIFIED for WebKit.

**Minimal code.**
```css
@supports (animation-timeline: view()) {
  .reveal { animation: reveal linear both; animation-timeline: view(); animation-range: entry 0% cover 25%; }
}
@keyframes reveal { from { opacity: 0; translate: 0 24px } to { opacity: 1; translate: 0 0 } }
```
**Gotchas.**
- The `animation` shorthand resets `animation-timeline`. Write the timeline *after* the shorthand.
- Duration is meaningless on a scroll timeline; `animation-fill-mode: both` matters.
- Scrub is 1:1 with scroll, so a "reveal" scrubbed through the whole viewport feels lazy. Use a short range (`entry 0% entry 60%`).
- `@supports (animation-timeline: view())` is true on Chromium 115+, Safari 26+. On iOS < 26 the rule is skipped and the IntersectionObserver fallback (recipe 3) must run.
- Scroll-jacking is a UX decision, not a CSS one. Read `apple-design-interaction` before locking scroll.

## 3. `linear()` easing: springs as CSS

**What it is.** A piecewise-linear easing from sampled points: `linear(0, .5, 1)`. A damped-oscillator sampled into ~25-40 points is a spring that overshoots and settles, running as an ordinary CSS transition.

**Replaces:** Motion `type: "spring", visualDuration, bounce` (`motion.md` item 1, "CSS-only possible via `linear()` (no velocity hand-off)"), Open Props `--ease-spring-1..5` (`open-props.md`), M3 Expressive spatial springs as CSS (`material-3.md`).

**Cannot replace.** Physics springs with `stiffness`/`damping`/`mass` that inherit the current velocity when interrupted (`motion.md`: "interrupting mid-flight restarts the curve"). Drag-release (Vaul's velocity rule) needs JS. Dynamic targets (the end value changes mid-flight) restart the curve.

**Rules from the existing refs.** Overshoot only on `transform`/`translate`/`scale`/`opacity`-adjacent geometry, never on `height`/`clip-path` (`open-props.md`). Spatial springs bounce, effect (opacity/color) springs never do (`material-3.md`). Always declare a `cubic-bezier` first; an engine without `linear()` drops the whole declaration (`open-props.md`).

**Code:** recipe 1.

## 4. `@property`

**What it is.** Registers a custom property with a syntax (`<angle>`, `<color>`, `<length>`, `<number>`), an `initial-value`, and `inherits`. A typed property can be interpolated by transitions/keyframes, which an untyped `--x` cannot.

**Replaces:** JS-driven number tickers (Magic UI Number Ticker idea, `magic-ui.md`: with `counter-set` + a registered `<integer>`), rotating conic-gradient borders (Border Beam-style comet, `magic-ui.md`), animated gradient stops that are otherwise un-animatable.

**Cannot replace.** Layout animation; anything needing JS state mid-flight. Gradients still repaint every frame on the main thread, so a full-screen animated gradient costs battery (UNVERIFIED on device; measure).

```css
@property --a { syntax: '<angle>'; initial-value: 0deg; inherits: false; }
.ring { background: conic-gradient(from var(--a), var(--w-accent, oklch(0.68 0.19 295)), transparent 30%);
        animation: spin 6s linear infinite; }
@keyframes spin { to { --a: 360deg } }
```
iOS 15.0-16.3: `@property` is ignored, `--a` stays untyped, the animation steps instantly; the ring simply does not rotate. Acceptable. Put the static look in the base rule.

## 5. `interpolate-size` and `calc-size()`: animating to `height: auto`

**What it is.** `interpolate-size: allow-keywords` (set on `:root`) lets `height`, `width` etc. interpolate to and from `auto`, `min-content`, `max-content`, `fit-content`. `calc-size(auto, size + 16px)` does arithmetic on an intrinsic size.

**Replaces:** Motion `height: "auto"` animation and the AnimatePresence accordion; Radix `--radix-*-content-height` vars (`radix.md`); the `max-height: 999px` hack.

**Cannot replace.** Nothing on WebKit: BCD has **no Safari or Firefox version** for either (Chrome/WebView 129 only). On Alt. Ego treat it as a Chromium-only enhancement, with a WAAPI measure-and-animate path as the real implementation (recipe 4). Also does not animate to `display: none`.

## 6. `transition-behavior: allow-discrete` + `@starting-style`

**What it is.** `allow-discrete` lets discrete properties (`display`, `visibility`, `overlay`) participate in a transition, flipping at the start or end. `@starting-style` defines the "before" values for an element's first style update, so insertion and `display: none` -> `block` can animate without JS. Together: enter/exit for dialogs, popovers, toasts.

**Replaces:** `AnimatePresence` exit/enter for simple elements, Headless UI `data-closed/enter/leave` (`headless-ui.md`), Base UI `starting-style` / `ending-style` (`base-ui.md`), the `motion.md` toast recipe line `display 200ms allow-discrete`.

**Cannot replace.** Orchestrated exits (stagger, sequence across siblings), exit animations whose duration is data-dependent, exit of an element *removed* from the DOM (nothing remains to animate; only `display: none` hiding works).

```css
.toast { transition: opacity .2s ease-out, translate .2s ease-out, display .2s allow-discrete;
         opacity: 1; translate: 0 0; }
.toast[hidden] { opacity: 0; translate: 0 12px; display: none; }
@starting-style { .toast { opacity: 0; translate: 0 12px; } }
```
iOS < 17.4/17.5: the `display` transition and `@starting-style` are dropped, so the toast appears and disappears instantly. For a real fallback use WAAPI (recipe in `motion.md`: `el.animate(..., {fill: 'forwards'})` then `hidden = true` in `onfinish`).

## 7. Web Animations API

**What it is.** `el.animate(keyframes, options)` returns an `Animation` with `finished` (promise), `cancel()`, `commitStyles()`, `persist()`, `playbackRate`, `updatePlaybackRate()`; `el.getAnimations({subtree})` lists everything running (CSS transitions included). `composite` (`replace`/`add`/`accumulate`, iOS 16+) stacks effects.

**Replaces:** the whole imperative half of Motion (`animate()`, `motion.md` says it is "hybrid, runs on WAAPI where it can"), GSAP tweens for simple one-element motion, FLIP (`motion.md` item uses `el.animate`).

**Cannot replace.** Springs with velocity (WAAPI is keyframes + easing), sequenced timelines (`gsap.md`: "motion that follows time across a scene"), scroll scrub on iOS < 26, and cross-element staggering helpers.

**Gotchas.**
- `finished` rejects with `AbortError` if the animation is cancelled. Always `.catch(() => {})`.
- A `fill: 'forwards'` animation keeps holding the style. Call `commitStyles()` then `cancel()`, or the element ignores later CSS.
- Animate `transform`/`opacity` (compositor); `height`/`filter` go to the main thread (`motion.md` mid-tier Android note).
- `getAnimations()` is the right way to wait for CSS exits: `await Promise.allSettled(el.getAnimations().map(a => a.finished))`.

## 8. Individual transform properties

`translate`, `scale`, `rotate` as standalone properties (iOS 14.5, within the floor). They compose independently of `transform` and animate separately, so a hover `scale` and an entry `translate` no longer overwrite each other. This replaces the "wrapper div per transform" pattern and most `x`/`y`/`scale` motion props. Order of application is fixed: translate, rotate, scale, then `transform`.

```css
.card { transition: translate .25s var(--ease-out, ease-out), scale .15s ease-out; }
.card:hover { scale: 1.02; }          /* never from scale(0): start >= 0.9 (motion.md) */
```
Cannot replace: path animation, 3D perspective chains (still `transform`), skew.

## 9. `prefers-reduced-motion`

Within the floor (iOS 10.3). It is a user preference, not an optional nicety. Three behaviors to implement, not just mention:
1. Disable parallax/scrub/auto-play and large translations.
2. Keep state-change cues as opacity/color (200 ms or less) so the UI still communicates.
3. Skip the View Transition API and cancel WAAPI exits (`duration: 0`).

```css
@media (prefers-reduced-motion: reduce) { *, ::before, ::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important; transition-duration: .01ms !important; } }
```
Do not use Pico's `!important` kill rule in Alt. Ego (`pico.md` warns). The Carbon file zeroes its duration tokens instead (`carbon.md`), which is the cleaner pattern. In JS: `matchMedia('(prefers-reduced-motion: reduce)')` and listen to `change`.

## 10. `content-visibility`

`content-visibility: auto` skips rendering of off-screen subtrees (pair with `contain-intrinsic-size` so scroll height does not jump). It is a performance primitive, not a motion one, but it changes motion: animations inside a skipped subtree do not paint, and `scroll` position can shift when the real size replaces the estimate. iOS support starts at 18 (partial; BCD flips full at 26). Use on long feed sections, not on elements that carry View Transition names.

## 11. `scrollend`

Fires once when scrolling (including momentum and smooth-scroll) stops. Replaces `scroll` + debounce timers for "settle then act" (snap indicators, lazy loads, analytics). iOS 26.2+. Fallback: debounce `scroll` ~100 ms and also `touchend`. Do not assume it fires on a no-op scroll (UNVERIFIED across engines).

## Timing canon

Numbers only from the named existing reference (or this run's fetch). Use these instead of inventing values.

| Source | Value | What it is for | File |
|---|---|---|---|
| Material 3 durations | short1-4 = 50 / 100 / 150 / 200 ms; medium1-4 = 250 / 300 / 350 / 400; long1-4 = 450 / 500 / 550 / 600; extra-long 700-1000 | token ladder | `material-3.md` |
| Material 3 easing | standard `cubic-bezier(.2,0,0,1)`; emphasized-decelerate `(.05,.7,.1,1)`; emphasized-accelerate `(.3,0,.8,.15)` | enter / exit | `material-3.md` |
| Material 3 springs (damping / stiffness) | spatial fast 0.6/800, default 0.8/380, slow 0.8/200; effects 1.0/3800, 1.0/1600, 1.0/800 | spatial may overshoot, effects never | `material-3.md` |
| Material 3 default-spatial as `linear()` | settles ~443 ms; fast-spatial ~407 ms, peak 1.094 | computed CSS springs | `material-3.md` |
| Carbon durations | 70 / 110 / 150 / 240 / 400 / 700 ms (fast-01 ... slow-02) | micro / fade / default / toast / large / hero | `carbon.md` |
| Carbon easing | productive standard `(0.2,0,0.38,0.9)`; entrance `(0,0,0.38,0.9)`; exit `(0.2,0,1,0.9)`; expressive standard `(0.4,0.14,0.3,1)` | productive vs expressive | `carbon.md` |
| Fluent 2 durations | 50 / 100 / 150 / 200 / 250 / 300 / 400 / 500 ms | UltraFast ... UltraSlow | `fluent-2.md` |
| Fluent 2 curves | easy-ease `(0.33,0,0.67,1)`; decelerate-mid `(0,0,0,1)`; accelerate-mid `(1,0,1,1)` | | `fluent-2.md` |
| Vaul | `0.5s cubic-bezier(0.32,0.72,0,1)`; close if v > 0.4 px/ms or drag >= 25% of height | iOS-style sheet | `emil-kowalski-libs.md` |
| Sonner | 400 ms ease stack transitions; 14px lift, -0.05 scale per step | toast stack | `emil-kowalski-libs.md` |
| cmdk-style palette | 150 ms ease-out open from `scale(.98)`; list height 120 ms ease | command menu | `emil-kowalski-libs.md` |
| Linear | hover in 0s / out 0.15s; quick 0.1s; regular 0.25s; common ease-out-quad `(.25,.46,.45,.94)` at .1-.16s | dense UI | `linear.md` |
| Open Props durations | 0 / 80 / 120 / 180 / 260 / 320 / 420 ms | instant ... gentle-2 | `open-props.md` |
| Open Props `--ease-spring-3` | `linear()`, peak ~1.163 around 27%, one undershoot 0.974, `.5s` | reference spring | `open-props.md` |
| Open Props elastic-out-3 | `cubic-bezier(.5,1.25,.75,1.25)` | cheap overshoot, the `linear()` fallback | `open-props.md` |
| Motion defaults | spring `bounce` 0.25 (range -1 to 1), `duration` 0.3 s; UI under 300 ms, ease-out enter/exit, never from `scale(0)` | | `motion.md` |
| Magic UI Blur Fade | 0.4 s, 6 px offset, 6 px blur, 60 ms stagger | content reveal | `magic-ui.md` |
| This KB's View Transition default | 380 ms `cubic-bezier(0.32,0.72,0,1)` | world switch | `motion.md` |

Where they agree: micro-interactions 70-150 ms, standard 200-300 ms, large/sheet 400-500 ms with a decelerating curve. Hover in at 0 ms (Linear) is the one outlier worth keeping for dense UI, not for a cinematic surface.

## What raising the iOS floor buys (motion)

| Floor | Adds |
|---|---|
| **15.0 (today)** | WAAPI (13.4), individual transforms (14.5), `prefers-reduced-motion`, ordinary transitions and keyframes. Everything else gets a fallback. |
| **15.4** | `scroll-behavior` (BCD: Safari 15.4). Minor. UNVERIFIED that anything else in this file changes at 15.4. |
| **16 / 16.4** | WAAPI `composite` (16); `@property` (16.4): animated gradients and angles, number tickers without JS. |
| **17.2** | `linear()`: springs without the elastic fallback. |
| **17.4 / 17.5** | `transition-behavior: allow-discrete` (17.4), `@starting-style` (17.5): CSS-only enter/exit for toasts, popovers, dialogs. This is the biggest change for component motion. |
| **18** | Same-document View Transitions and `content-visibility`. Native world switching instead of the fallback. |
| **18.2 / 18.4** | `types`, `view-transition-class`, cross-document `@view-transition` (18.2); `match-element` (18.4). |
| **26 / 26.2** | Scroll-driven animations, `timeline-scope`, full `content-visibility: auto` (26); `scrollend` (26.2). Retires most IntersectionObserver reveals. |
| **never (per BCD today)** | `interpolate-size` / `calc-size()`: no Safari version listed. `height: auto` stays a WAAPI job. |

The ladder reading: the 17.5 step removes the most JS; the 26 step changes the most visible effect (scroll reveals). Don't raise the floor for motion alone: the cost is excluding users, the gain is deleting fallbacks that already work.

## Recipes (vanilla, runs from a file)

Common tokens for all four:
```css
:root { --w-accent: oklch(0.68 0.19 295); }   /* violet; cyan/gold per world */
.btn { min-block-size: 48px; min-inline-size: 48px; padding: 0 20px; color: inherit; background: color-mix(in oklab, var(--w-accent) 22%, transparent); border: 1px solid var(--w-accent); border-radius: 12px; font: inherit; }
.btn:focus-visible { outline: 2px solid var(--w-accent); outline-offset: 3px; }
@media (forced-colors: active) { .btn:focus-visible { outline-color: Highlight; } }
```

### Recipe 1: spring via `linear()` with a `cubic-bezier` fallback
```html
<button class="btn pop" id="pop">Lift</button>
<style>
  .pop { --spring-ms: .5s;
         --spring: cubic-bezier(.5,1.25,.75,1.25);         /* Open Props elastic-out-3 (open-props.md) */
         transition: translate var(--spring-ms) var(--spring), scale .15s ease-out; }
  @supports (transition-timing-function: linear(0, 1)) {
    .pop { --spring: linear(0,0.009,0.035 2.1%,0.141 4.4%,0.723 12.9%,0.938 16.7%,1.017,1.077,1.121,1.149 24.3%,1.159,1.163,1.161,1.154 29.9%,1.129 32.8%,1.051 39.6%,1.017 43.1%,0.991,0.977 51%,0.974 53.8%,0.975 57.1%,0.997 69.8%,1.003 76.9%,1); }
  }
  .pop[data-up] { translate: 0 -12px; }
  .pop:active { scale: .96; }                              /* never below .9 start (motion.md) */
  @media (prefers-reduced-motion: reduce) { .pop { transition: opacity .15s linear; } .pop[data-up] { translate: 0 0; } }
</style>
<script>document.getElementById('pop').addEventListener('click', e => e.currentTarget.toggleAttribute('data-up'));</script>
```
Why `@supports` and not two stacked declarations: the `var()` makes any declaration parse-valid, so a stacked second `transition` would win then resolve invalid (reasoning from `open-props.md`). On iOS < 17.2 the bezier overshoots once; on 17.2+ the full spring plays. Velocity is not inherited on interrupt (see section 3).

### Recipe 2: View Transition with rejection handling, reduced motion, and no-API fallback
```html
<nav class="worlds"><button class="btn" data-world="astra">Astra</button><button class="btn" data-world="higher">Higher-Self</button><button class="btn" data-world="brother">Brotherhood</button></nav>
<main id="stage" data-world="astra">World: <span id="label">Astra</span></main>
<style>
  #stage { view-transition-name: stage; padding: 24px; min-height: 40dvh; background: color-mix(in oklab, var(--w-accent) 14%, #0b0b10); }
  ::view-transition-group(stage) { animation-duration: 380ms; animation-timing-function: cubic-bezier(0.32, 0.72, 0, 1); }
  [data-world=higher] { --w-accent: oklch(0.78 0.12 200); } [data-world=brother] { --w-accent: oklch(0.8 0.14 85); }
  @media (prefers-reduced-motion: reduce) { ::view-transition-group(*), ::view-transition-old(*), ::view-transition-new(*) { animation: none; } }
</style>
<script>
const reduce = matchMedia('(prefers-reduced-motion: reduce)');
const quiet = p => { if (p && typeof p.catch === 'function') p.catch(() => {}); };
function swap(update) {
  if (!document.startViewTransition || reduce.matches) { update(); return Promise.resolve(); }
  let vt;
  try { vt = document.startViewTransition(update); } catch (e) { update(); return Promise.resolve(); }
  quiet(vt.ready); quiet(vt.updateCallbackDone); quiet(vt.finished);   // consume ALL THREE: engines reject different members when interrupted
  return vt.finished.then(() => {}, () => {});                          // callers never see a rejection
}
document.querySelector('.worlds').addEventListener('click', e => {
  const b = e.target.closest('[data-world]'); if (!b) return;
  swap(() => { const s = document.getElementById('stage'); s.dataset.world = b.dataset.world; document.getElementById('label').textContent = b.textContent; });
});
</script>
```
The update runs exactly once on every path (API present, API absent, reduced motion, throw). `ready`/`updateCallbackDone`/`finished` each get a handler. Types (`{update, types}`) are deliberately omitted so the same call works on iOS 18.0; add them behind a feature check on 18.2+ only.

### Recipe 3: scroll-driven reveal with an IntersectionObserver fallback
```html
<section class="reveal">Content</section>
<style>
  .reveal { min-height: 40dvh; }
  html.io .reveal { opacity: 0; translate: 0 24px; transition: opacity .4s ease-out, translate .4s ease-out; }
  html.io .reveal.in { opacity: 1; translate: 0 0; }
  @supports (animation-timeline: view()) {
    .reveal { animation: reveal linear both; animation-timeline: view(); animation-range: entry 0% entry 70%; }   /* timeline AFTER the shorthand */
    html.io .reveal { opacity: initial; translate: none; transition: none; }
  }
  @keyframes reveal { from { opacity: 0; translate: 0 24px } to { opacity: 1; translate: 0 0 } }
  @media (prefers-reduced-motion: reduce) { .reveal, html.io .reveal { animation: none; opacity: 1; translate: none; transition: none; } }
</style>
<script>
if (!(window.CSS && CSS.supports('animation-timeline: view()')) && 'IntersectionObserver' in window
    && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  document.documentElement.classList.add('io');
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -10% 0px' });
  document.querySelectorAll('.reveal').forEach(el => io.observe(el));
}
</script>
```
Content is visible by default: no JS, no IO, or reduced motion shows everything. The `io` class is only added when the fallback is needed.

### Recipe 4: `height: auto` accordion with `interpolate-size` and a WAAPI fallback
```html
<div class="acc"><button class="btn" id="t" aria-expanded="false" aria-controls="p">Details</button>
<div class="panel" id="p"><div>Panel body text.</div></div></div>
<style>
  .panel { height: 0; overflow: hidden; visibility: hidden; }
  .panel[data-open] { height: auto; visibility: visible; }
  @supports (interpolate-size: allow-keywords) {
    :root { interpolate-size: allow-keywords; }
    .panel { transition: height .3s cubic-bezier(.2,0,0,1), visibility 0s .3s; }
    .panel[data-open] { transition-delay: 0s; }
  }
  @media (prefers-reduced-motion: reduce) { .panel { transition: none !important; } }
</style>
<script>
const t = document.getElementById('t'), p = document.getElementById('p');
const native = CSS.supports('interpolate-size', 'allow-keywords');
const reduce = matchMedia('(prefers-reduced-motion: reduce)');
t.addEventListener('click', () => {
  const open = !p.hasAttribute('data-open');
  const from = p.offsetHeight;
  p.toggleAttribute('data-open', open); t.setAttribute('aria-expanded', String(open));
  if (native || reduce.matches) return;                       // CSS did it, or no motion
  const to = p.offsetHeight;
  p.style.visibility = 'visible';                              // keep visible while closing
  const a = p.animate([{ height: from + 'px' }, { height: to + 'px' }], { duration: 300, easing: 'cubic-bezier(.2,0,0,1)' });
  a.finished.then(() => {}, () => {}).then(() => { p.style.visibility = ''; });
});
</script>
```
On Chromium 129+ it is pure CSS. On Safari/iOS (no `interpolate-size`) the WAAPI path measures and animates in pixels (WAAPI iOS 13.4). Overflow stays `hidden` (not `clip`) for older engines.

## Gotchas

- **The three-promise trap.** Interrupted View Transitions reject different members per engine (`ready` / `updateCallbackDone` / `finished`). Handle all three every time.
- **Shorthand resets the timeline.** `animation: ...` after `animation-timeline` silently turns the scroll animation back into a time animation.
- **`@supports` detects Chromium 115 for `view()` but Safari 26 only.** On iOS 15-25 the block never applies; test the fallback path first, it is the production path today.
- **Desktop Chromium does not verify a recipe** (`SKILL.md` rule 4). The recipes here are syntax-reviewed, not run on a device.
- **Compositor vs main thread.** `transform`/`translate`/`scale`/`opacity` animate off the main thread; `height`, `filter`, gradient angle do not (`motion.md`). On mid-tier Android, blur + height + many observers is the jank stack.
- **`fill: forwards` freezes style.** `commitStyles()` + `cancel()`.
- **Snapshots block input.** A view transition is a screenshot for its duration.
- **Reduced motion is behavior, not a CSS comment.** Test with the OS setting on.
- **Individual transforms and `will-change`.** `will-change: transform` also promotes `translate`; leaving it on creates GPU layers per element (UNVERIFIED how WKWebView counts).
- **Name uniqueness.** `view-transition-name` collisions abort the transition.
- **UNVERIFIED / not fetched this run:** `:active-view-transition-type()` selector BCD row; WebKit scroll-driven off-main-thread behavior; iOS snapshot quality with `backdrop-filter`; whether `scrollend` fires on a no-op scroll; Firefox 159 shipping date.

## Use / don't use (per surface)

| Surface | Use | Don't |
|---|---|---|
| **Alt. Ego production** (iOS 15.0 floor, CSS-only) | Individual transforms, WAAPI for exits and measured heights, `linear()` spring with bezier fallback, `@property` rings (static on < 16.4), View Transitions for world switching behind a feature check, IO reveals. `@starting-style` as enhancement only. | Don't rely on scroll-driven animation (blocked until iOS 26). Don't rely on `interpolate-size` (no WebKit version). Don't add GSAP/Motion for what WAAPI does. No WebGL. |
| **Next.js production** | `@starting-style` + `allow-discrete` for shadcn-style enter/exit on evergreen browsers; View Transitions API for route changes (Next's own flag status UNVERIFIED); scroll-driven reveals behind `@supports`. | Don't ship Motion for simple reveals. Don't depend on cross-document transitions (no Firefox). |
| **Prototypes (React + Motion)** | Motion for gestures/layout; native View Transitions for page morphs. | Don't duplicate the same morph in two engines. |
| **Internal one-file tools** | Individual transforms, 100-150 ms transitions, `content-visibility: auto` on long tables. | Don't animate dense data; skip springs (Open Props rule: dashboards SKIP). |
| **Marketing (Auctus site)** | One signature effect: a scroll-driven reveal with the `@supports` + IO fallback, or one View Transition. Pinned scrub scenes still go to GSAP (`gsap.md`). | Not five effects. Not scroll-jacking. |

## Sources

Fetched this run:
- https://unpkg.com/@mdn/browser-compat-data/data.json (snapshot version 8.1.6; resolved `safari_ios` / `webview_android` values for every row)
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/Document.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/ViewTransition.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/Animation.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/Element.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/KeyframeEffect.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/view-transition-name.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/view-transition-class.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/animation-timeline.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/animation-range.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/timeline-scope.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/interpolate-size.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/transition-behavior.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/translate.json (also `scale`, `rotate`)
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/content-visibility.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/selectors/active-view-transition.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/at-rules/view-transition.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/at-rules/property.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/at-rules/starting-style.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/at-rules/media.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/types/calc-size.json

Internal references read for the timing canon (not URLs): `references/material-3.md`, `carbon.md`, `fluent-2.md`, `emil-kowalski-libs.md`, `linear.md`, `open-props.md`, `motion.md`, `magic-ui.md`, `gsap.md`, `pico.md`, `radix.md`, `base-ui.md`, `headless-ui.md`.
