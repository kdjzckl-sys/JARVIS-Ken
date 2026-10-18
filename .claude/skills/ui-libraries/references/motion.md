# Motion (formerly Framer Motion) — the default animation engine for React, with a vanilla JS core
> Verified 2026-10-16 · `motion` 14.3.0 (npm, published 2026-10-15; `framer-motion` 14.3.0 published in lockstep) · core library MIT, Motion+ is a paid add-on ($399 one-time Solo per motion.dev/plus; team plans annual per seat) · actively maintained (v14.0.0 shipped 2026-10-02, four releases since)

## What it is
- One package, three entry points: `motion/react` (React components + hooks), `motion` (vanilla `animate`, `scroll`, `inView`, `stagger`, `animateView`), `motion/mini` (tiny WAAPI-only `animate`). `framer-motion` still publishes the same version for existing imports.
- Hybrid engine: runs on WAAPI where it can ("hardware-accelerated where supported") and falls back to a JS frame loop for springs/values WAAPI can't express. Easing functions get compiled to CSS `linear()` when animating via WAAPI (changelog).
- No runtime deps you install yourself. React >= 18.2. Supports Next.js Pages and App Router.
- Recent changelog items that matter (all read from CHANGELOG.md):
  - 14.3.0: `stagger` gains `grid` and `from: "edges" | "random"`.
  - 14.2.0: hardware-accelerated independent transforms (`x`, `y`, `scaleX`...).
  - 14.1.0: `animateLayout` — layout animations for vanilla JS.
  - 13.5.0: `spring` accepts negative `bounce` (overdamped, no overshoot).
  - 13.4.0: `AnimateView` — React view transitions built on React's `ViewTransition` (React 19.3).
  - 13.2.0: `motion/three` (`threeEffect`) and `motion/vgpu` — WebGL/GPU effect drivers. BANNED for Alt. Ego; never import them in prod.
  - 13.0.0: removed optional `@emotion/is-prop-valid` dep; use `<MotionConfig isValidProp={...}>`.
  - 12.41.0: `animateView` moved out of Motion+ early access into the main (free) library.
- Motion+ (paid): Carousel, AnimateNumber, Ticker, Cursor, Typewriter, ScrambleText, Curtains, splitText, 500+ examples, "Motion UI" sections, AI Kit. Its FAQ says Motion+ code is MIT once you have it, but access is paid and a "Builder's Licence" is required if your product resells Motion+ capabilities. Do not copy Motion+ example code from anyone else's repo; if Kenneth hasn't bought it, rebuild the idea.

## Setup in Next.js App Router + Tailwind v4
```bash
npm install motion
```
```tsx
// app/components/FadeIn.tsx
"use client";                       // required: motion components use hooks/refs
import { motion } from "motion/react";

export function FadeIn({ children }: { children: React.ReactNode }) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 8 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ type: "spring", visualDuration: 0.35, bounce: 0.15 }}
    >
      {children}
    </motion.div>
  );
}
```
- In a Server Component file you can instead `import * as motion from "motion/react-client"` (installation guide) to avoid writing a client wrapper.
- Bundle control (reduce-bundle-size guide): full `motion` component can't tree-shake below ~43kb; `m` + `LazyMotion` is "just over 5kb" initial, then `domAnimation` +24kb or `domMax` +38kb (layout/drag need `domMax`). `useAnimate` mini is 3.3kb. Vanilla: `motion` `animate` ~22kb, `motion/mini` ~3.2kb.
- Tailwind v4 has no special integration; keep layout in `className`, keep motion in props. Respect reduced motion globally:
```tsx
"use client";
import { MotionConfig } from "motion/react";
export function Providers({ children }: { children: React.ReactNode }) {
  return <MotionConfig reducedMotion="user">{children}</MotionConfig>;
}
```
`reducedMotion="user"` disables transform and layout animations when the OS asks; opacity and backgroundColor still animate. `"always"` / `"never"` let a site-level toggle override the OS.

## Signature effects/APIs worth stealing
- `transition={{ type: "spring", visualDuration, bounce }}` — duration-based spring you can reason about like a tween. [CSS-only possible] via `linear()` (no velocity hand-off).
- Physics spring `stiffness` / `damping` / `mass` that inherits current velocity on interrupt. [needs JS]
- `layout` prop — FLIP via transforms, with automatic scale correction of `border-radius`/`box-shadow` and children. [needs JS] (vanilla FLIP below covers the 80% case)
- `layoutId` — shared-element morph across components, crossfades if both mounted. [CSS-only possible] with View Transitions + `view-transition-name`.
- `AnimatePresence` (`mode` = `"sync"` default / `"wait"` / `"popLayout"`) — exit animations before unmount. [needs JS] (tiny: `el.animate().finished` then remove)
- `whileInView` + `viewport={{ once: true }}` — pooled IntersectionObserver reveals. [CSS-only possible] with `animation-timeline: view()` on Safari 26+/Chromium, IO fallback otherwise.
- `useScroll` + `useTransform` + `useSpring` — scroll-linked values, smoothed (docs example: `stiffness: 100, damping: 30, restDelta: 0.001`). [CSS-only possible] for the unsmoothed version via `animation-timeline: scroll()`.
- `animate(sequence)` with `at: "<"`, `"+0.5"`, labels — timeline choreography. [needs JS]
- `stagger(0.1)` and the new `stagger` grid / `from: "edges"`. [CSS-only possible] with `--i` index vars and `calc()` delays.
- `animateView(update).add(sel).new({...})` — View Transitions with spring timing, auto `view-transition-name`. [needs JS] but the underlying View Transition is native.
- `drag` with constraints and momentum, `Reorder`. [needs JS]
- `motion/three`, `motion/vgpu`, any `cobe`/three.js pairing. [needs WebGL-canvas — BANNED for Alt. Ego]

## Craft details
- Spring parameters (transition docs, as listed): `bounce` default `0.25`, range `-1` to `1` (`0` critically damped, negative = overdamped). `duration` default `0.3` (`0.8` with multiple keyframes). Setting `stiffness`, `damping` or `mass` overrides `bounce`/`duration`. Docs table lists `stiffness` default `1`, `damping` `10`, `mass` `1`, `restSpeed` `0.1`, `restDelta` `0.01`. Treat the physics defaults as "what the docs table says" — prefer always passing explicit values.
- `visualDuration` = time to visually reach the target; the settle wobble runs past it. This is the knob to use when a designer gives you "350ms".
- Named easings available: `easeIn/Out/InOut`, `circ*`, `back*`, `anticipate`, or a 4-number cubic-bezier array.
- Layout animations animate transforms, never width/height; change layout through `style`/`className`, not `animate`. `transition.layout` gives layout its own timing; for shared `layoutId` the transition on the destination element wins. `layout="position"` for text/images whose aspect ratio changes (prevents squish).
- AnimatePresence rules that bite: keep `AnimatePresence` mounted and put the condition inside it; direct children need stable unique `key`s (never array index); `popLayout` needs `forwardRef` children and a non-static positioned parent.
- Emil Kowalski's rules (applied to Motion): UI animations under 300ms, ease-out for enter/exit, never animate from `scale(0)` (start >= 0.9), never animate keyboard-initiated actions.

## Replicate without the dependency
All recipes are clean-room, plain CSS + minimal vanilla JS, safe for the Alt. Ego single-document build.

### 1. Spring easing as CSS `linear()` (visualDuration-style springs, CSS only at runtime)
Generate once (build step or at boot), then every transition is pure CSS.
```js
// spring-ease.js — damped harmonic oscillator sampled into a CSS linear() easing
export function springEase({ stiffness = 170, damping = 26, mass = 1 } = {}) {
  const dt = 1 / 120;
  let x = 1, v = 0, t = 0;          // x = remaining displacement (1 -> 0)
  const samples = [];
  while (t < 5) {                    // hard cap: 5s
    const a = (-stiffness * x - damping * v) / mass;
    v += a * dt;                     // semi-implicit Euler: stable for UI springs
    x += v * dt;
    t += dt;
    samples.push(1 - x);
    if (Math.abs(x) < 0.0005 && Math.abs(v) < 0.0005) break;
  }
  const step = Math.max(1, Math.floor(samples.length / 48));
  const pts = [0];
  for (let i = step - 1; i < samples.length; i += step) pts.push(+samples[i].toFixed(4));
  pts[pts.length - 1] = 1;           // land exactly on the target
  return { easing: `linear(${pts.join(", ")})`, ms: Math.round(t * 1000) };
}
// usage: publish as custom properties once
const s = springEase({ stiffness: 260, damping: 22 });
document.documentElement.style.setProperty("--spring", s.easing);
document.documentElement.style.setProperty("--spring-ms", s.ms + "ms");
```
```css
.card { transition: transform var(--spring-ms, 400ms) var(--spring, cubic-bezier(0.32, 0.72, 0, 1)); }
.card:hover { transform: translateY(-4px) scale(1.02); }
@media (prefers-reduced-motion: reduce) {
  .card { transition: none; }
  .card:hover { transform: none; outline: 1px solid color-mix(in oklab, currentColor 30%, transparent); }
}
```

### 2. FLIP "layout" transition (reorder/filter a grid without a library)
```js
const reduce = matchMedia("(prefers-reduced-motion: reduce)");
export function flip(container, mutate, { ms = 420, easing = "cubic-bezier(0.32, 0.72, 0, 1)" } = {}) {
  const before = new Map([...container.children].map(el => [el, el.getBoundingClientRect()]));
  mutate();                                         // change DOM / classes synchronously
  if (reduce.matches) return;
  for (const el of container.children) {
    const first = before.get(el);
    if (!first) {                                   // entering element: fade only
      el.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 180, easing: "ease-out" });
      continue;
    }
    // "first" was measured mid-flight if a previous flip was running (rects include transforms),
    // so cancelling now and animating from that rect gives a clean interruption.
    el.getAnimations().forEach(a => a.cancel());
    const last = el.getBoundingClientRect();
    const dx = first.left - last.left, dy = first.top - last.top;
    if (!dx && !dy) continue;
    // translate only: avoids the child-distortion problem Motion solves with scale correction
    el.animate(
      [{ transform: `translate(${dx}px, ${dy}px)` }, { transform: "translate(0, 0)" }],
      { duration: ms, easing }
    );
  }
}
// flip(grid, () => grid.append(...sorted));
```

### 3. Presence: enter with `@starting-style`, exit before removal
```css
.toast-item {
  transition: opacity 200ms ease-out, transform 200ms ease-out, display 200ms allow-discrete;
  opacity: 1; transform: none;
}
@starting-style { .toast-item { opacity: 0; transform: translateY(8px) scale(0.97); } }
@media (prefers-reduced-motion: reduce) {
  .toast-item { transition: opacity 120ms linear; }
  @starting-style { .toast-item { transform: none; } }
}
```
```js
export async function removeWithExit(el) {
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const a = el.animate(
    reduce ? [{ opacity: 1 }, { opacity: 0 }]
           : [{ opacity: 1, transform: "none" }, { opacity: 0, transform: "translateY(4px) scale(0.97)" }],
    { duration: reduce ? 120 : 160, easing: "ease-in", fill: "forwards" }
  );
  try { await a.finished; } finally { el.remove(); }
}
```
`@starting-style` = Safari 17.5+, Chrome 117+ (MDN BCD). Exit stays JS because removal is synchronous.

### 4. Scroll-linked progress (useScroll equivalent) with a WebKit fallback
```css
.read-progress { position: fixed; inset: 0 0 auto 0; height: 2px; transform-origin: 0 50%;
  background: linear-gradient(90deg, #7c5cff, #22d3ee); transform: scaleX(var(--p, 0)); }
@supports (animation-timeline: scroll()) {
  .read-progress { animation: grow linear both; animation-timeline: scroll(root block); }
  @keyframes grow { from { transform: scaleX(0); } to { transform: scaleX(1); } }
}
@media (prefers-reduced-motion: reduce) { .read-progress { display: none; } }
```
```js
if (!CSS.supports("animation-timeline: scroll()")) {      // iOS < 26 WKWebView
  const bar = document.querySelector(".read-progress");
  let queued = false;
  addEventListener("scroll", () => {
    if (queued) return; queued = true;
    requestAnimationFrame(() => {
      const max = document.documentElement.scrollHeight - innerHeight;
      bar.style.setProperty("--p", max > 0 ? (scrollY / max).toFixed(4) : 0);
      queued = false;
    });
  }, { passive: true });
}
```

### 5. Shared-element morph (layoutId equivalent) with native View Transitions
```css
::view-transition-group(*) { animation-duration: 380ms; animation-timing-function: cubic-bezier(0.32, 0.72, 0, 1); }
@media (prefers-reduced-motion: reduce) {
  ::view-transition-group(*), ::view-transition-old(*), ::view-transition-new(*) { animation: none !important; }
}
```
```js
export function morph(fromEl, toEl, update) {
  const run = () => { fromEl.style.viewTransitionName = ""; toEl.style.viewTransitionName = "hero"; update(); };
  if (!document.startViewTransition) return update();     // degrade: just swap
  fromEl.style.viewTransitionName = "hero";                // one name, unique per frame
  return document.startViewTransition(run);
}
```

## Gotchas
- RSC: every file that renders `motion.*` or uses a hook needs `"use client"` (or `motion/react-client`). Wrapping a whole page in a client component to animate one card ships the page's JS.
- Size: the `motion` component is ~43kb before features; use `m` + `LazyMotion` on marketing pages. Layout/drag pull `domMax` (+38kb).
- Layout animations: no inline elements, no SVG, blocked during horizontal resize, scrollbar appearance triggers spurious layouts (`scrollbar-gutter: stable`), `border` changes look stretched.
- Mid-tier Android: blur + large layout animations + many `whileInView` observers is the usual jank stack. WAAPI-backed opacity/transform runs off-main-thread; JS springs on `filter`/`backgroundColor` don't (backgroundColor got hardware accel in 12.43.0 "in supported browsers").
- `linear()` springs are not velocity-aware: interrupting mid-flight restarts the curve. Fine for hover/enter; use JS for drag release.
- WebKit (WKWebView tracks the iOS version; MDN BCD): `linear()` Safari 17.2+, `@starting-style` 17.5+, `transition-behavior` 17.4+, View Transitions same-document 18+, cross-document 18.2+, `animation-timeline` (scroll-driven) Safari 26+, `interpolate-size` not supported. Android System WebView follows Chrome: everything above is available on current WebView.
- Motion's own changelog shows churn in scroll internals (ScrollTimeline used then removed for JS callbacks in 13.4.4, ViewTimeline added for offsets in 13.4.7). Pin exact versions in prototypes.

## Use / don't use
- Use in prototypes (React + TS + Tailwind v4): `motion/react` with `MotionConfig reducedMotion="user"`, `layout`/`layoutId` for tabs and card expands, `AnimatePresence` for route-level and modal exits. Always explicit spring values.
- Use vanilla `animateView` / `animate` from `motion/mini` only if a prototype is vanilla.
- Don't ship Motion in Alt. Ego production: the rule is CSS-only motion. Port the idea using the recipes above (linear() springs, FLIP, `@starting-style`, native View Transitions which Alt. Ego already uses).
- Never use `motion/three`, `motion/vgpu`, or any WebGL effect anywhere near Alt. Ego.
- Don't buy Motion+ for components we can build in 40 lines (Ticker, Typewriter, ScrambleText). Revisit only if Auctus needs many marketing sections fast.

## Sources
- https://registry.npmjs.org/motion (version/date/license, queried 2026-10-16)
- https://registry.npmjs.org/framer-motion
- https://raw.githubusercontent.com/motiondivision/motion/main/CHANGELOG.md
- https://github.com/motiondivision/motion
- https://motion.dev/docs/react-transitions
- https://motion.dev/docs/react-layout-animations
- https://motion.dev/docs/react-animate-presence
- https://motion.dev/docs/react-scroll-animations
- https://motion.dev/docs/react-accessibility
- https://motion.dev/docs/react-installation
- https://motion.dev/docs/react-reduce-bundle-size
- https://motion.dev/docs/react
- https://motion.dev/docs/animate
- https://motion.dev/docs/animate-view
- https://motion.dev/plus
- https://emilkowal.ski/ui/great-animations
- MDN browser-compat-data (raw JSON for animation-timeline, linear-function, starting-style, view-transition-name, transition-behavior, interpolate-size) via https://raw.githubusercontent.com/mdn/browser-compat-data/main/
