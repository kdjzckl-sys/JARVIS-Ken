# GSAP (GreenSock): timeline-first, framework-agnostic JS animation engine; scroll choreography is where it beats Motion
> Verified 2026-10-17 · `gsap` **3.15.0** (npm `latest`) · `@gsap/react` **2.1.2** (peer deps `gsap ^3.12.5`, `react >=17`) · npm `license` field: "Standard 'no charge' license: https://gsap.com/standard-license" · licensor is **Webflow** ("Webflow grants you a non-exclusive, worldwide license to use, reproduce, display, and implement GSAP Products"). License effective April 30, 2025, last modified May 30, 2025 · actively published

**License: what it allows and what it forbids** (from gsap.com/standard-license, quoted in segments because the fetch tool limits quotes to 125 characters)
- Commercial use is allowed. The FAQ says: "Yes, really! Commercial usage is covered under the standard license." No fee, and the page states no attribution requirement.
- **Restriction, quoted verbatim:** Section III.1 forbids you to "Use any GSAP Products for any Prohibited Uses without prior written consent". "Prohibited Uses" means "any implementation and/or use of GSAP Products in tools that allow users to build visual animations without code", which the license ties to products "that competes with Webflow's visual animation building capabilities". Section III.2 also forbids you to "Reverse engineer any GSAP Products for the purpose of creating Competitive Products". "Competitive Products" means "any software, tool, or service that enables users to create, edit, or manage animations through a visual interface" (paraphrased: products that resemble Webflow's builder).
- Section III.3: you may not "Remove or alter any proprietary notices or branding from GSAP Products."
- The FAQ adds: "We want to encourage developers to build on top of GSAP, including visual tools that don't directly compete" with Webflow. If you are unsure, contact GSAP.
- Section VI.2: Webflow can change the license, and continuing to use GSAP counts as accepting the revision. Re-check this before building any product on it.
- **What this means for Kenneth:** marketing sites, a personal site, client sites for Auctus and rendered reels are all fine. Not fine: building a no-code or visual animation editor for Auctus clients on GSAP (a "Competitive Product"). That would need written consent.

## What it is (core, timelines, plugins now free)
- **Core** (`gsap`): `gsap.to / from / fromTo / set`, `gsap.timeline()` with position parameters (`"<"`, `">"`, `"+=0.5"`, labels), eases, stagger, `gsap.context()`, `gsap.matchMedia()`. It animates any numeric property: CSS, SVG attributes, canvas/WebGL object values.
- **Timelines are the product.** One master timeline sequences dozens of tweens with overlaps and labels, and it can be paused, seeked, reversed and scrubbed. That is the main difference from Motion's state-driven model.
- **Former Club plugins are in the public npm package.** The `gsap@3.15.0` dist on unpkg ships `SplitText.min.js`, `MorphSVGPlugin.min.js`, `ScrollSmoother.min.js` and `DrawSVGPlugin.min.js` next to `ScrollTrigger.min.js`, `Flip.min.js` and `Observer.min.js`. All of them fall under the same Standard License: no private registry, no Club token.
- UNVERIFIED this run: the exact release that made the Club plugins free (probably 3.13, which lines up with the April 30, 2025 license date and with the SplitText "major rewrite in v3.13.0") and the date Webflow acquired GreenSock. I saw no announcement post. The license itself proves Webflow is the licensor.

## Setup in Next.js App Router (@gsap/react useGSAP, cleanup, SSR, "use client")
```bash
npm install gsap @gsap/react
```
```tsx
"use client";                                   // required in App Router / RSC files
import { useRef } from "react";
import gsap from "gsap";
import { useGSAP } from "@gsap/react";
gsap.registerPlugin(useGSAP);                    // docs: register to avoid React version discrepancies
```
- Signature: `useGSAP(callback, configOrDependencyArray)`. Config keys: `dependencies` (default `[]`), `scope` (a ref; scopes selector text to that container's descendants), `revertOnUpdate` (default `false`; when `true`, a dependency change reverts and re-runs).
- **Cleanup comes free.** Animations, ScrollTriggers, Draggables and SplitText instances created during the hook go into a `gsap.context()` and are reverted on unmount. This handles React 18 Strict Mode's double-invoke, which otherwise duplicates `from()` tweens.
- **Code that runs later needs `contextSafe`.** Animations created in click handlers or timeouts are not tracked. Wrap them: `const { contextSafe } = useGSAP({ scope })`, then `onClick={contextSafe(() => gsap.to(".x", {...}))}`. Listeners you add by hand need a returned cleanup.
- **SSR:** the hook uses an isomorphic layout effect (`useLayoutEffect`, falling back to `useEffect` when `window` is undefined), so it is safe in client components. Never import GSAP into a Server Component that runs code. Keep it in leaf `"use client"` islands so the rest of the page stays RSC.

## Signature capabilities (ScrollTrigger pin/scrub, SplitText, Flip, MorphSVG, Observer — real API names)
API names marked * were not re-fetched this run. They have been stable across 3.x, but treat the exact option set as UNVERIFIED.
- **ScrollTrigger*** (`gsap/ScrollTrigger`): `scrollTrigger: { trigger, start, end, scrub, pin, pinSpacing, markers, anticipatePin, invalidateOnRefresh, snap, toggleActions }` on any tween or timeline, plus `ScrollTrigger.create()` and `ScrollTrigger.refresh()`. `pin: true` with `scrub: <number>` gives apple.com-style chaptered scenes, where the number is the smoothing lag in seconds.
- **SplitText** (verified, `gsap/SplitText`): `SplitText.create(target, config)`.
  - `type`: default "chars,words,lines". Split only what you animate.
  - `mask`: one of lines/words/chars. Wraps each piece in a clip element for reveals.
  - `autoSplit: true`: reverts and re-splits after fonts load or when the width changes.
  - `onSplit(self)`: return the animation so SplitText can kill it and rebuild it on re-split.
  - `linesClass` / `wordsClass` / `charsClass`: a `++` suffix numbers them (`line1`, `line2`).
  - `aria`: "auto" (default) adds an aria-label and hides the pieces; "hidden" or "none" are the alternatives. It does not keep nested `<a>` or `<em>` semantics, so use `aria: "none"` plus an sr-only copy for those.
  - `smartWrap`; `revert()` restores the original innerHTML.
- **Flip*** (`gsap/Flip`): `const state = Flip.getState(els)`, change the DOM or classes, then `Flip.from(state, { duration, ease, absolute, nested })`. Use it for layout morphs across reparenting. Motion's `layout` covers the same ground inside React.
- **MorphSVGPlugin*** (`gsap/MorphSVGPlugin`): `gsap.to("#a", { morphSVG: "#b" })`. Morphs between paths even when point counts differ. Motion has no free equivalent.
- **Observer*** (`gsap/Observer`): `Observer.create({ target, type: "wheel,touch,pointer", onUp, onDown, tolerance, preventDefault })`. Normalizes wheel, touch and pointer intent for "one swipe = one section" pages. That is scroll-jacking, so read apple-design-interaction before you use it.
- **ScrollSmoother*** (needs ScrollTrigger; wrapper + content markup) and **DrawSVGPlugin*** (`drawSVG: "0% 100%"`) are also in the free package.

## GSAP vs Motion decision rule (concrete)
**Rule: if the motion is a function of component state, use Motion. If it is a function of time or scroll position across a scene, use GSAP.**
- Use **Motion** (`references/motion.md`) for enter/exit (`AnimatePresence`), hover, tap and drag gestures, spring physics, shared-element and layout transitions in React UI, and anything that follows props or state. It is idiomatic React and works with an RSC client boundary.
- Use **GSAP** when any of these hold:
  1. 3+ elements choreographed with overlaps or labels on one clock.
  2. A pinned section scrubbed by scroll (`pin` + `scrub`), especially several chapters in a row.
  3. Line, word or char text reveals. Free `SplitText` here, versus Motion's `splitText`, which sits in paid Motion+.
  4. SVG morph or draw.
  5. Porting a choreography into Remotion (see below).
- **Don't ship both on one route without a reason.** gsap core plus ScrollTrigger is about 117 KB of minified JS before gzip (sizes below). The Auctus site's flagship scroll scenes get GSAP in their own client islands, and buttons and menus stay on Motion. For a simple "fade in as it enters" effect, use neither: CSS `animation-timeline: view()` (next-but-one section) or Motion `whileInView` does it.

## Recipes (1 pinned scroll scene with scrub + reduced-motion fallback; 1 SplitText headline reveal — real working code)
**Pinned, scrubbed scene.** `gsap.matchMedia()` splits motion and reduced-motion. Reduced motion gets a static, fully visible layout and no pin.
```tsx
"use client";
import { useRef } from "react";
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { useGSAP } from "@gsap/react";
gsap.registerPlugin(useGSAP, ScrollTrigger);

export function PinnedScene() {
  const root = useRef<HTMLElement>(null);
  useGSAP(() => {
    const mm = gsap.matchMedia();
    mm.add("(prefers-reduced-motion: no-preference)", () => {
      const tl = gsap.timeline({
        defaults: { ease: "none" },             // scrubbed: let scroll be the easing
        scrollTrigger: {
          trigger: root.current, start: "top top", end: "+=200%",   // 2 viewports of scroll
          pin: true, scrub: 0.6, anticipatePin: 1, invalidateOnRefresh: true,
        },
      });
      tl.from(".device", { scale: 0.82, yPercent: 8 })
        .from(".panel", { autoAlpha: 0, y: 48, stagger: 0.35 }, "<0.25")
        .to(".device", { xPercent: -18 }, ">")
        .addLabel("end");
    });
    return () => mm.revert();                   // explicit; also reverted by the hook's context
  }, { scope: root });

  return (
    <section ref={root} className="relative h-svh overflow-hidden grid place-items-center">
      <div className="device w-[min(70vw,640px)] aspect-[4/3] rounded-3xl bg-neutral-900" />
      <div className="absolute right-[8vw] space-y-6 max-w-sm">
        <p className="panel text-2xl">One. The claim.</p>
        <p className="panel text-2xl">Two. The proof.</p>
        <p className="panel text-2xl">Three. The ask.</p>
      </div>
    </section>
  );
}
```
**SplitText headline reveal** (masked lines; re-splits on font load or resize; reduced motion shows plain text).
```tsx
"use client";
import { useRef } from "react";
import gsap from "gsap";
import { SplitText } from "gsap/SplitText";
import { useGSAP } from "@gsap/react";
gsap.registerPlugin(useGSAP, SplitText);

export function RevealHeadline({ children }: { children: string }) {
  const root = useRef<HTMLHeadingElement>(null);
  useGSAP(() => {
    const mm = gsap.matchMedia();
    mm.add("(prefers-reduced-motion: no-preference)", () => {
      SplitText.create(root.current, {
        type: "lines,words", mask: "lines", autoSplit: true,
        onSplit(self) {                          // return it so re-splits kill + rebuild cleanly
          return gsap.from(self.lines, { yPercent: 110, duration: 0.9, ease: "power4.out", stagger: 0.08 });
        },
      });
    });
    return () => mm.revert();
  }, { scope: root });
  return <h1 ref={root} className="text-6xl font-semibold tracking-tight">{children}</h1>;
}
```
The SSR'd text paints, then `from()` snaps it hidden: a one-frame flash. If that shows on a slow device, set the start state in CSS inside `@media (prefers-reduced-motion: no-preference)` and accept that the text stays hidden without JS. That is a tradeoff to choose, not a default.

## Remotion / video note (evidence-backed)
- **Yes, officially supported.** `import { useGsapTimeline } from '@remotion/gsap'`, added in Remotion **v4.0.517**. Call it as `useGsapTimeline<HTMLDivElement>(({ timeline, scope, selector }) => {...}, { dependencies })`. It returns a ref for the scoping element. The hook owns a **paused** timeline and moves it to the current frame on every render, so preview, scrub and render match. That is the determinism Remotion needs.
- Hard limits from the docs:
  - **GSAP plugins are not supported yet**, so no SplitText (split into `<span>`s in JSX instead).
  - No ScrollTrigger and no Draggable.
  - `play()`, `seek()` and `progress()` are blocked.
  - Callbacks (`onStart`, `onUpdate`, `onComplete`, `.call()`, `.then()`) are rejected.
  - Builders must be synchronous; use `delayRender()` or `calculateMetadata()` for data.
  - DOM/SVG targets only.
  - `"random(...)"` and `stagger: { from: "random" }` are rejected; use Remotion's `random()`.
  - Freestanding `gsap.to()` is rejected.
  - Each frame re-renders the timeline from 0, so hundreds of tweens get expensive.
- `useCurrentFrame()` counts from the start of the nearest `<Sequence>`, so a timeline inside a Sequence starts at that Sequence's start.
- Default stays Remotion-native `interpolate()` / `spring()`. Reach for `@remotion/gsap` when you are porting a web timeline or need labelled overlaps. Install command and Remotion's own licence terms: UNVERIFIED (not on the fetched page).
- Alt. Ego reels are MP4 output, so no GSAP code ships to the app. Kenneth or PRISM rules on whether the CSS-only lock covers render tooling; this file doesn't decide that.

## Alt. Ego: the CSS-only equivalents + WebKit caveats
**Alt. Ego production's motion rule is LOCKED to CSS only. GSAP (and Motion) cannot ship there.** These are the equivalents:
```css
/* scroll-linked reveal: the CSS `view()` timeline replaces a ScrollTrigger fade/slide */
@supports (animation-timeline: view()) {
  @media (prefers-reduced-motion: no-preference) {
    .reveal { animation: rise linear both; animation-timeline: view(); animation-range: entry 0% cover 35%; }
  }
}
@keyframes rise { from { opacity: 0; translate: 0 40px; } to { opacity: 1; translate: 0 0; } }

/* pinned + scrubbed: position: sticky inside a tall track + a named view-timeline */
.track  { height: 300svh; view-timeline: --scene block; }
.stage  { position: sticky; top: 0; height: 100svh; }
.device { animation: drift linear both; animation-timeline: --scene; animation-range: contain 0% contain 100%; }
/* a named view-timeline is visible to descendants (.device); a SIBLING needs `timeline-scope: --scene` on a shared ancestor */
@keyframes drift { to { translate: -18% 0; scale: 1.08; } }
```
- **View Transitions** replace Flip-style morphs. Same-document: `document.startViewTransition(() => update())` plus `view-transition-name` on the morphing element, styled through `::view-transition-old/new(name)`. Cross-page: `@view-transition { navigation: auto; }`.
- **There is no CSS SplitText.** Split at render time (map words to `<span style="--i:n">`) and stagger with `animation-delay: calc(var(--i) * 60ms)`. Put the full string in `aria-label` on the parent and `aria-hidden` on the spans.
- **WebKit caveats (UNVERIFIED this run, re-check caniuse before relying on them):**
  - Scroll-driven animations (`animation-timeline`) landed in Safari only recently (believed to be Safari 26). Firefox has historically kept them behind a flag. Capacitor's iOS WKWebView tracks the device's iOS Safari version, so older iPhones get **no** scroll timeline. That is why everything above sits behind `@supports`, and the un-animated state must be the finished, readable layout.
  - Same-document View Transitions are believed to be Safari 18+, cross-document 18.2+.
  - See `webview-ui` for the WebView rules.

## Gotchas (bundle size per plugin, ScrollTrigger refresh, layout thrash)
- **Size:** minified, *not gzipped*, from the `gsap@3.15.0/dist` UMD files on unpkg: `gsap.min.js` 72.9 KB · `ScrollTrigger` 44.6 KB · `Flip` 25.5 KB · `MorphSVGPlugin` 21.2 KB · `ScrollSmoother` 13.4 KB · `Observer` 10.0 KB · `SplitText` 7.7 KB · `DrawSVGPlugin` 4.4 KB. Gzipped sizes and ESM tree-shaken cost were not measured. Register only what each island imports.
- **ScrollTrigger refresh.** Start and end positions are measured once. Anything that changes layout after that throws off every downstream trigger: late images without `width`/`height`, web fonts, accordions, a client-side route change. Fixes:
  - reserve media dimensions;
  - set `invalidateOnRefresh: true` when values are computed (`xPercent` from width);
  - call `ScrollTrigger.refresh()`* after async layout changes;
  - create triggers in page order, top to bottom, because pins add spacing below them.
- **Pins and transforms.** A pinned element inside a parent that has `transform`, `filter` or `will-change` breaks `position: fixed` pinning. Keep pinned sections' ancestors transform-free. In CSS, `overflow: hidden` on an ancestor kills `position: sticky`.
- **Layout thrash.** Animate `x`, `y`, `scale`, `rotation`, `autoAlpha` (compositor), never `top`, `left`, `width` or `height` during a scrub. Don't read layout (`getBoundingClientRect`) in `onUpdate`. Keep `markers: true` out of production.
- **SplitText and fonts.** Splitting before fonts load produces wrong line breaks (it `console.warn`s). Use `autoSplit: true` or `document.fonts.ready.then(...)`. Revert splits you no longer need, because every char is a DOM node.
- **React:** never create tweens at the top level of render, and never outside `useGSAP` / `contextSafe`. A selector without `scope` matches the entire document.
- **The license can change** (Section VI.2). Re-read it before Auctus builds anything client-configurable on GSAP.

## Sources (URLs actually fetched)
- https://registry.npmjs.org/gsap/latest: version 3.15.0, license field
- https://registry.npmjs.org/@gsap/react/latest: 2.1.2, peer deps
- https://unpkg.com/gsap@3.15.0/dist/?meta: plugin file list + minified sizes
- https://gsap.com/standard-license: grant, Prohibited Uses, Competitive Products, FAQ, dates
- https://gsap.com/resources/React/: useGSAP, contextSafe, SSR, cleanup
- https://gsap.com/docs/v3/Plugins/SplitText/: SplitText.create config, aria, autoSplit, v3.13 rewrite
- https://www.remotion.dev/docs/gsap/use-gsap-timeline: useGsapTimeline API + caveats
- Web search "Remotion GSAP timeline useCurrentFrame…" (pointed to remotion.dev/docs/gsap; useCurrentFrame Sequence-relative note)
