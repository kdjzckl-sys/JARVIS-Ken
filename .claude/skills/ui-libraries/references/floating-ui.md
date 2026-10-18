# Floating UI — the positioning engine under Radix, Base UI and Zag, and Alt. Ego's fallback when CSS anchor positioning isn't there

> Verified 2026-10-18 · `@floating-ui/dom` 1.8.0 · `@floating-ui/react` 0.27.20 · `@floating-ui/react-dom` 2.1.9 · `@floating-ui/core` 1.8.0 · `@floating-ui/utils` 0.2.12 · `@floating-ui/vue` 2.0.1 · `@floating-ui/react-native` 0.10.10 · **MIT on every package** (registry `/latest`) · successor to Popper.js · actively published (all versions above current as of today). Bundle size of `@floating-ui/dom`: unpacked tarball 174,208 B (registry); **gzip size UNVERIFIED** (bundlephobia returned 429, pkg-size.dev is a JS app that returned no data). Verify with `esbuild --bundle --minify | gzip -c | wc -c` on the vendored file before shipping.

## What it is

Two products in one repo, and they answer different questions.

1. **Positioning** (`core` → `dom` → `react-dom`/`vue`/`react-native`). Given a reference element and a floating element, compute `x, y` that keeps the floating element anchored and inside the viewport. Pure geometry plus a middleware pipeline. Framework-free at the `dom` layer.
2. **Interactions** (`@floating-ui/react` only). Hooks and components that supply the behavior of tooltips, popovers, menus, comboboxes: hover intent, outside-click dismiss, focus trap, ARIA wiring, list keyboard nav. React-only; there is no vanilla build of this half.

Who depends on it (registry `dependencies`, read today):

| Package | Floating UI dependency |
|---|---|
| `@radix-ui/react-popper` 1.4.0 | `@floating-ui/react-dom ^2.0.0` |
| `@base-ui/react` 1.9.0 | `@floating-ui/react-dom ^2.1.9` + `@floating-ui/utils ^0.2.12` |
| `@zag-js/popper` 1.46.0 | `@floating-ui/dom ^1.7.6` (so every Zag popover/menu/tooltip/select, including `@zag-js/vanilla` use, positions with Floating UI) |
| `@heroui/react` 3.2.6 | **none directly** (deps: input-otp, @heroui/styles, tailwind-variants, @react-types/*, @radix-ui/react-avatar). Popovers come via React Aria; `@react-aria/overlays` 3.32.1 depends on `react-aria` and `@swc/helpers`, and has **no** Floating UI dependency. React Aria positions with its own engine. |

So "which libraries sit on Floating UI" is Radix, Base UI, Zag/Ark, and Floating UI's own React hooks. React Aria / HeroUI do not.

## Setup

### Next.js App Router (when you use it directly, not through Radix/Base UI)

```bash
npm install @floating-ui/react
```
```tsx
"use client";
import { useState } from "react";
import {
  useFloating, autoUpdate, offset, flip, shift, size, arrow,
  useHover, useFocus, useDismiss, useRole, useInteractions,
  FloatingPortal, safePolygon,
} from "@floating-ui/react";

export function Tip({ label, children }: { label: string; children: React.ReactElement }) {
  const [open, setOpen] = useState(false);
  const { refs, floatingStyles, context } = useFloating({
    open, onOpenChange: setOpen,
    placement: "top",
    whileElementsMounted: autoUpdate,                 // starts on mount, cleans up on unmount
    middleware: [offset(8), flip({ padding: 8 }), shift({ padding: 8 })],
  });
  const hover = useHover(context, { move: false, handleClose: safePolygon() });
  const focus = useFocus(context);
  const dismiss = useDismiss(context);
  const role = useRole(context, { role: "tooltip" });
  const { getReferenceProps, getFloatingProps } = useInteractions([hover, focus, dismiss, role]);
  return (<>
    <span ref={refs.setReference} {...getReferenceProps()}>{children}</span>
    {open && <FloatingPortal><div ref={refs.setFloating} style={floatingStyles} {...getFloatingProps()}>{label}</div></FloatingPortal>}
  </>);
}
```
`useFloating` / `useInteractions` / `useHover` signatures above match the floating-ui.com docs fetched today (`useHover(context, {delay, restMs, move, handleClose, mouseOnly, enabled})`; props getters spread on both elements). Do not add this on top of Radix/Base UI/Ark: those already ship a positioning layer, and two focus/dismiss stacks fight (hub rule 6). Use `@floating-ui/react` when you build your own primitive.

### Vanilla, vendored (Alt. Ego)

No npm at runtime. Bundle once at build/audit time, commit the output to `www/vendor/`, pin the exact version in a comment.

```bash
# one-off, on the dev box, then Ultron /audit the output file
npm i --no-save @floating-ui/dom@1.8.0
npx esbuild node_modules/@floating-ui/dom/dist/floating-ui.dom.mjs --bundle --minify --format=esm --outfile=www/vendor/floating-ui-dom-1.8.0.mjs
gzip -c www/vendor/floating-ui-dom-1.8.0.mjs | wc -c      # record the real number in state.md
```
The exact entry filename inside `dist/` is UNVERIFIED (check `package.json` `exports`); esbuild resolves it from the package name anyway if you pass a one-line entry `export * from "@floating-ui/dom"`. The package pulls `core` and `utils`, three tiny MIT packages, all bundled into the one file.

## Behavior model

### `computePosition(reference, floating, { placement, strategy, middleware, platform })`

Returns a promise of `{ x, y, placement, strategy, middlewareData }`. Async because the platform layer can be asynchronous (it must be for React Native). It applies **nothing** to the DOM: you write `left/top` or a `transform` yourself. `strategy` is `absolute` (default) or `fixed`.

### Middleware: an ordered pipeline

Each middleware reads the state so far and may return new `x/y`, a new `placement`, or a `reset` (re-run from the start). **Order matters**; the docs' canonical order is `offset` first, `flip` before `shift`, `arrow` after both, `hide` last. Names verified in the docs sidebar today: `offset, shift, flip, arrow, size, autoPlacement, hide, inline, detectOverflow`.

| Middleware | Does | Notes |
|---|---|---|
| `offset(n \| {mainAxis, crossAxis, alignmentAxis})` | gap between reference and floating | first in the list so later ones measure from the offset position |
| `flip({padding, fallbackPlacements, fallbackStrategy})` | switches to the opposite side when it would overflow | tries sides, not shifts |
| `shift({padding, limiter})` | slides along the cross axis to stay in view | `limitShift()` stops it detaching from the reference |
| `size({apply})` | gives you available width/height | use for `max-height` menus and "match trigger width" |
| `arrow({element, padding})` | computes the arrow's x/y into `middlewareData.arrow` | put after flip/shift |
| `autoPlacement` | picks the side with most room | mutually exclusive with `flip` |
| `hide` | flags `referenceHidden` / `escaped` | for hiding a tooltip when its trigger scrolls out |
| `inline` | handles multi-line inline references (a link wrapping lines) | needed for text-selection toolbars |

### `autoUpdate(reference, floating, update, options)`

Registers listeners that call `update` (your `computePosition` wrapper) when the position can have changed. Options and defaults, read from the docs today: `ancestorScroll: true`, `ancestorResize: true` (resize event on overflow ancestors), `elementResize: true` (ResizeObserver on both elements), `layoutShift: true` (IntersectionObserver detecting the reference moving), `animationFrame: false`. Docs state: updates "typically take only ~1ms", it **must only run while the floating element is open** and be cleaned up after ("severe performance degradation" with many floating elements otherwise), and `animationFrame: true` is for a reference animating with `transform`s or nested floating elements, "used sparingly". ResizeObserver and IntersectionObserver are in iOS Safari 13.4 / 12.2 (UNVERIFIED against BCD this session; both are well before 15.0).

### Virtual elements

Any object with `getBoundingClientRect()` is a valid reference: context menus at the click point, cursor-following tips, selection toolbars. If derived from a real element, pass `contextElement` so clipping and scroll-ancestor detection work. Point example from the docs: return `{width:0,height:0,x:clientX,y:clientY,top:clientY,left:clientX,right:clientX,bottom:clientY}`.

### React interaction layer (what pure positioning does not give you)

| Piece | What it adds |
|---|---|
| `useFloating` | wraps `computePosition` + `autoUpdate` into `refs`, `floatingStyles`, `context` |
| `useInteractions` | merges prop getters from the hooks below onto reference and floating elements |
| `useHover` | hover-to-open like CSS `:hover` **plus** the ability to move into the floating element without closing, via `handleClose: safePolygon()` (a triangle between cursor and floating rect). Options: `delay`, `restMs` (intent), `move`, `mouseOnly` |
| `useFocus`, `useClick` | focus / click open triggers |
| `useDismiss` | Escape and outside press; ancestor-aware in a `FloatingTree` |
| `useRole` | ARIA wiring per role (`tooltip`, `dialog`, `menu`, `listbox`, ...); role list beyond `tooltip` UNVERIFIED this session |
| `useListNavigation`, `useTypeahead` | arrow-key roving / virtual focus, type-to-select |
| `FloatingFocusManager` | focus trap (`modal`), `initialFocus`, `returnFocus` (default true), `closeOnFocusOut`, `outsideElementsInert`, `guards`, `order` |
| `FloatingPortal`, `FloatingTree`, `FloatingOverlay`, `FloatingDelayGroup`, `FloatingArrow` | portal root, nested-menu event tree, scroll-lock overlay, shared tooltip delays, SVG arrow |

This half is what Radix/Base UI re-implement for themselves. `@floating-ui/react` is a lower-level, more verbose way to build them.

## Signature patterns

- **Flip + shift with padding** (`flip({padding:8}), shift({padding:8})`) is the whole "stays on screen" behavior of nearly every popover on the web.
- **Match-trigger-width listbox**: `size({ apply({rects, elements, availableHeight}) { Object.assign(elements.floating.style, { minWidth: rects.reference.width + "px", maxHeight: Math.max(120, availableHeight) + "px" }); } })`.
- **safePolygon hover bridge**: users can cross the gap from trigger to floating element diagonally without the card closing. Pure-CSS hover cannot do this.
- **Mount-gated `autoUpdate`** (`whileElementsMounted: autoUpdate`): zero listeners while closed.
- **Arrow positioned from `middlewareData.arrow`**, side derived from the final `placement` after flip.

## Replicate without the dependency

Three tiers, cheapest first, in one file. Alt. Ego floor is iOS 15.0 (WKWebView = Safari 15.0).

### Engine facts (MDN BCD, fetched today)

| Feature | Chrome | Firefox | Safari | iOS Safari | Android WebView |
|---|---|---|---|---|---|
| `anchor-name` | 125 | 147 | 26 | 26 (BCD: mirrors Safari) | 125 (mirrors Chrome) |
| `position-area` | 129 | 147 | 26 | 26 | 129 |
| `position-try-fallbacks` | 128 | 147 | 26 | 26 | 128 |

So the native CSS path is dead on the iOS 15.0 floor (blocked until floor ≥ iOS 26), alive on current Android WebView. **Verdict for Alt. Ego: `ships with fallback`**, and on iOS the fallback is what 100% of users on <26 will run. Treat the fallback as the primary path and CSS anchor as the progressive enhancement, not the reverse.

### Tier 1: native CSS anchor (feature-detected)

```css
.pop { position: fixed; margin: 0; }
@supports (position-area: top) {
  .pop[data-anchored] {
    position-anchor: var(--a);          /* e.g. --a: --tip-1, set inline with the trigger's anchor-name */
    position-area: top;                 /* centered above */
    position-try-fallbacks: flip-block, flip-inline;
    inset: auto; margin-block: 8px;
  }
}
```
Native handles flip but not a `shift`-style slide along the cross axis beyond what `position-area` spans give you, and it has no `autoUpdate` cost at all (the browser re-anchors per frame). UNVERIFIED on a device; desktop Chromium does not prove WebKit.

### Tier 2: vendored Floating UI (lazy)

```html
<button class="tb" data-test="open" aria-describedby="p1" id="t1">Hint</button>
<div class="pop" id="p1" role="tooltip" hidden data-test="surface">Anchored to the button</div>
<style>
  :root { --w-accent: oklch(0.68 0.19 295); }
  .tb { min-block-size: 48px; min-inline-size: 48px; padding: 0 16px; }
  .tb:focus-visible, .pop:focus-visible { outline: 2px solid var(--w-accent); outline-offset: 2px; }
  @media (forced-colors: active) { .tb:focus-visible { outline-color: Highlight; } }
  .pop { position: fixed; inset: 0 auto auto 0; z-index: 10; padding: 8px 12px; border: 1px solid var(--w-accent);
         background: #12121a; color: #eee; border-radius: 10px; max-inline-size: min(280px, 100vw - 16px);
         opacity: 0; transition: opacity .12s; }
  .pop[data-open] { opacity: 1; }
  @media (prefers-reduced-motion: reduce) { .pop { transition: none; } }
</style>
<script type="module">
const NATIVE = CSS.supports("anchor-name: --a") && CSS.supports("position-area: top");
let cleanup = null, fui = null;

async function show(trigger, pop) {
  pop.hidden = false;
  if (NATIVE) {                                     // Tier 1: zero JS positioning
    trigger.style.anchorName = "--t"; pop.style.setProperty("--a", "--t"); pop.dataset.anchored = "";
    requestAnimationFrame(() => (pop.dataset.open = ""));
    return;
  }
  fui ??= await import("./vendor/floating-ui-dom-1.8.0.mjs");   // fetched only on first open
  const { computePosition, autoUpdate, offset, flip, shift } = fui;
  const update = () => computePosition(trigger, pop, {
    strategy: "fixed", placement: "top",
    middleware: [offset(8), flip({ padding: 8 }), shift({ padding: 8 })],
  }).then(({ x, y }) => { pop.style.transform = `translate(${Math.round(x)}px,${Math.round(y)}px)`; });
  cleanup = autoUpdate(trigger, pop, update);       // only while open
  await update();
  pop.dataset.open = "";
}
function hide(trigger, pop) {
  delete pop.dataset.open; pop.hidden = true;
  cleanup?.(); cleanup = null;                      // forgetting this = leaked listeners per open
}
const t = document.getElementById("t1"), p = document.getElementById("p1");
t.addEventListener("click", () => (p.hidden ? show(t, p) : hide(t, p)));
document.addEventListener("keydown", (e) => { if (e.key === "Escape" && !p.hidden) { hide(t, p); t.focus(); } });
</script>
```
`transform: translate(x,y)` with `position: fixed; inset: 0 auto auto 0` matches what `useFloating` does by default. Cost is one dynamic import, paid only when the fallback is needed.

### Tier 3: no dependency, ~35 lines (flip + clamp)

```js
// pos(trigger, pop, {gap, pad}) places pop above trigger, flips below if no room, clamps horizontally.
function place(trigger, pop, { gap = 8, pad = 8 } = {}) {
  const r = trigger.getBoundingClientRect();
  const vw = document.documentElement.clientWidth, vh = window.innerHeight;
  pop.style.cssText += ";position:fixed;left:0;top:0;transform:none";
  const w = pop.offsetWidth, h = pop.offsetHeight;
  let top = r.top - gap - h;                               // preferred: above
  if (top < pad && r.bottom + gap + h <= vh - pad) top = r.bottom + gap;   // flip below
  top = Math.min(Math.max(top, pad), vh - h - pad);        // last resort: clamp
  let left = r.left + r.width / 2 - w / 2;                 // centered on trigger
  left = Math.min(Math.max(left, pad), vw - w - pad);      // shift/clamp
  pop.style.transform = `translate(${Math.round(left)}px,${Math.round(top)}px)`;
}
let raf = 0;
const queue = (t, p) => { cancelAnimationFrame(raf); raf = requestAnimationFrame(() => place(t, p)); };
function track(t, p) {                                     // returns cleanup, same contract as autoUpdate
  const on = () => queue(t, p);
  addEventListener("scroll", on, { capture: true, passive: true });   // capture catches scrolling ancestors
  addEventListener("resize", on, { passive: true });
  visualViewport?.addEventListener("resize", on);          // iOS keyboard / pinch
  place(t, p);
  return () => { removeEventListener("scroll", on, true); removeEventListener("resize", on); visualViewport?.removeEventListener("resize", on); cancelAnimationFrame(raf); };
}
```
Honest limits of tier 3 versus Floating UI:
- **Scroll containers / clipping**: it clamps to the window, not to a clipping ancestor (`overflow: hidden` card, a scrolling sheet). Floating UI's `detectOverflow` walks clipping ancestors. A popover inside an `overflow:auto` sheet will be clipped by it unless it is portaled to `<body>` (do that).
- **Transforms**: `position: fixed` inside an ancestor with `transform`, `filter` or `will-change: transform` becomes relative to that ancestor, and rect math is off. Floating UI detects offset parents; tier 3 does not. Portal to `<body>` avoids it.
- **RTL**: left/right are physical here. Centering is symmetric so it mostly works, but start/end alignment placements (`bottom-start`) need `dir` handling that tier 3 omits.
- **No `autoUpdate` observers**: it misses trigger moves caused by layout shift or element resize that fire no scroll/resize event; ResizeObserver on the trigger would be the next line.
- **No arrow, no `size`, no virtual-element `contextElement`, no inline (multi-line) references.**
- Safe-area: add `env(safe-area-inset-*)` to `pad` in the Capacitor WebView (and remember the WebView<140 0px bug, see `webview-ui`).

Choose: tier 3 for tooltips and small menus on a plain page; tier 2 when the popover lives inside scroll containers, needs an arrow, `size`, or hosts a Zag machine anyway (Zag already bundles `@floating-ui/dom` through `@zag-js/popper`, so adopting Zag makes tier 2 free).

## Gotchas

- **Order of middleware changes results**: `shift` before `flip` yields different sides than `flip` before `shift`. `offset` first.
- **Run `autoUpdate` only while open.** Always call the returned cleanup. In React prefer `whileElementsMounted: autoUpdate`.
- **`animationFrame: true`** costs a read per frame per instance; only for transform-animated references.
- **Transform + animation fight**: if your open animation also uses `transform` on the floating element, it overwrites the positioning transform. Animate an inner wrapper, or use `top/left` for position (Floating UI's `useFloating` has a `transform: false` option for this; option name from memory, UNVERIFIED this session).
- **Portal and stacking**: put floating content under `<body>` (or `FloatingPortal`) to escape `overflow` and `transform` ancestors. No top layer on iOS 15 (no `popover` attribute), so manage z-index yourself.
- **Event-delegation bug note in docs**: `useHover` attaches some handlers directly on the reference ref, so spread `getReferenceProps()` anyway or you get partial behavior.
- **`hidden` elements measure 0×0**: unhide (or `visibility:hidden`) before `computePosition`, as the recipe does.
- **iOS keyboard / pinch zoom**: layout viewport vs visual viewport diverge; listen to `visualViewport` resize (tier 3 does).
- **Don't double-position**: if Zag/Radix/Base UI is in the tree, do not also wrap its content with your own `computePosition`.
- **Version pin**: `@floating-ui/react` is still 0.x (0.27.20); minor bumps can change hook options. Pin exact.

## Use / don't use (per surface)

| Surface | Verdict |
|---|---|
| **Alt. Ego production** (vanilla, Capacitor, iOS 15.0 floor, Android minSdk 24) | **Adopt-candidate, narrowly: `@floating-ui/dom` vendored, lazy-imported, only on browsers without CSS anchor positioning.** CSS anchor is Safari/iOS 26 and Chromium/WebView 125+, so every iOS device below 26 runs the fallback. Verdict `ships with fallback`. **Supply-chain rule (hub rule 7, CLAUDE.md §6): vendor at a pinned exact version into `www/vendor/` (never a CDN), record the gzip size, and run Ultron `/audit` before it lands.** If Zag is adopted anyway, you already ship it via `@zag-js/popper`; do not vendor a second copy. If only 1-2 tooltips/menus exist and none sit in scroll containers, tier 3 (no dependency) is cheaper than any adopt. |
| **Next.js production** | Do not add directly if Radix/Base UI/Ark is the primitive layer (they position for you). Add `@floating-ui/react` only to build a custom primitive they lack (e.g. a context-menu/virtual-element cursor tip). |
| **Prototype** (React+TS+Tailwind+Motion) | Via shadcn (Radix/Base UI) you already have it transitively. |
| **Internal one-file tools** | Tier 3 snippet; or a vendored `dom` build if popovers sit in scrolling tables. |
| **Marketing / static** | Tier 1 or tier 3; ignore the library. |

Steal regardless: the ordered middleware idea, `size` for max-height, `safePolygon` hover bridge, and the rule "listeners only while open".

## Sources

- https://registry.npmjs.org/@floating-ui/dom/latest, `/react/latest`, `/react-dom/latest`, `/core/latest`, `/utils/latest`, `/vue/latest`, `/react-native/latest`, and `/@floating-ui/dom/1.8.0` (unpackedSize, repo)
- https://registry.npmjs.org/@radix-ui/react-popper/latest · https://registry.npmjs.org/@base-ui/react/latest · https://registry.npmjs.org/@zag-js/popper/latest · https://registry.npmjs.org/@heroui/react/latest · https://registry.npmjs.org/@react-aria/overlays/latest
- https://floating-ui.com/docs/autoUpdate · https://floating-ui.com/docs/useHover · https://floating-ui.com/docs/virtual-elements · https://floating-ui.com/docs/FloatingFocusManager · https://floating-ui.com/docs/getting-started
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/anchor-name.json · `position-area.json` · `position-try-fallbacks.json`
- Existing references: `base-ui.md` (deps line), `ark-zag.md`, `radix.md`
