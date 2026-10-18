# Aceternity UI — copy-paste "wow" effects for Next.js landing pages (Motion + Tailwind, some three.js/canvas)
> Verified 2026-10-16 · no npm package or version (components are copied into your repo via the shadcn CLI `@aceternity` registry) · license: free tier is NOT MIT — proprietary free-to-use (personal + commercial OK, no resale/redistribution as a template or component library); paid All-Access (Annual $169/yr, Lifetime $199 one-time, Team $1,590 one-time, per /pricing) covers 200+ premium Blocks and 12+ Templates under the Aceternity Pro licence · status: active (site footer (c) 2026, catalog of 113 free components + 23 paid block bundles on /components)

## What it is
- Not a library you `npm install`. Each component is a single `.tsx` file pasted into `components/ui/`, installed with `npx shadcn@latest add @aceternity/<name>`. You own the file after install; there is no upgrade path except re-adding.
- Stack per the site: Next.js, React, Tailwind CSS (v4 in current templates), Motion ("Framer Motion"). Most files import `motion` and a `cn()` helper (clsx + tailwind-merge, the shadcn convention).
- Registry dependency audit (read from `https://ui.aceternity.com/registry/<name>.json`, metadata only):
  - `motion` only: moving-border, text-generate-effect, background-beams, lamp, tracing-beam, encrypted-text, 3d-pin, evervault-card, hover-border-gradient.
  - no npm deps (Tailwind/CSS + React): spotlight, spotlight-new, aurora-background, background-gradient-animation, meteors, shooting-stars, 3d-card, infinite-moving-cards.
  - `motion` + `mini-svg-data-uri`: hero-highlight. `motion` + `dotted-map`: world-map. `lucide-react`: glowing-effect.
  - 2D canvas: vortex (`simplex-noise` + `motion`), wavy-background (`simplex-noise`), dither-shader.
  - WebGL / three.js: canvas-reveal-effect (`three`, `@react-three/fiber`), card-spotlight (pulls canvas-reveal-effect as a registry dependency, so it is three.js), globe (`three`, `three-globe`, `@react-three/fiber@alpha`, `@react-three/drei`), cloud-shader (WebGL shader).
  - particle engine: sparkles (`@tsparticles/react`, `@tsparticles/engine`, `@tsparticles/slim`, `motion`).
- Licence facts, verbatim sources:
  - /pricing FAQ: "Aceternity UI has a free tier of 100+ copy-paste components ... that you can use in personal and commercial projects." and "The only restriction is that you cannot resell or redistribute the components themselves as a competing template or component library."
  - /licence (Pro): "You cannot re-distribute the Item as a stock image or its source files, regardless of modifications." "You cannot create themes, templates, or derivative products to sell on any marketplace."
  - No LICENSE file / MIT grant found for the free components. Treat them as "free to use in a product, not free to republish".
- HARD RULE: Pro blocks, templates and anything behind the All-Access login are never copied into Kenneth's repos, skill files, or prompts unless Kenneth has bought a licence, and even then never redistributed (e.g. not into a public repo or a client template kit). The recipes below are clean-room re-implementations of the visual idea only.

## Setup in Next.js App Router + Tailwind v4
```bash
npx create-next-app@latest          # TS, Tailwind, App Router
npx shadcn@latest init              # creates components.json + lib/utils.ts (cn)
npx shadcn@latest add @aceternity/spotlight-new
npm install motion                  # if the component imports it and the CLI didn't add it
```
- Every interactive component must be in a `"use client"` file (pointer handlers, `motion`, refs). Check the pasted file's first line.
- Some components ship keyframes or theme tokens that must live in your Tailwind v4 CSS (`@theme { --animate-...; }` + `@keyframes`). If an animation class does nothing, the keyframe wasn't added to `globals.css`.
- Wrap in `<MotionConfig reducedMotion="user">` at the root (see motion.md) — most Aceternity files do not handle `prefers-reduced-motion` themselves (UNVERIFIED across all 113; spot-check each file you adopt).

## Signature effects/APIs worth stealing
- Spotlight / Spotlight New — big soft light cone sweeping over a dark hero. [CSS-only possible]
- Card Spotlight — pointer-following radial reveal on a card (Aceternity's version adds a three.js dot-matrix canvas). [CSS-only possible] for the radial; the dot matrix is [needs WebGL-canvas — BANNED for Alt. Ego]
- Moving Border / Hover Border Gradient — light travelling around a button border. [CSS-only possible] (`@property` angle + conic-gradient)
- Text Generate Effect — words fade/blur in one by one. [CSS-only possible]
- Aurora Background / Background Gradient Animation — slow drifting colour fields. [CSS-only possible]
- Meteors / Shooting Stars — diagonal streaks. [CSS-only possible]
- Infinite Moving Cards — testimonial marquee. [CSS-only possible]
- Lamp section header — conic light bloom that widens on view. [CSS-only possible]
- Tracing Beam — gradient line that fills as you scroll an article. [CSS-only possible] on Safari 26+/Chromium via `animation-timeline`, else [needs JS]
- 3D Card Effect — perspective tilt on pointer. [needs JS] (pointer coords), rendering is CSS transforms
- Floating Dock — macOS dock magnification. [needs JS]
- Background Beams / Beams with Collision — animated SVG paths. [needs JS] in their implementation; a CSS `stroke-dashoffset` version is possible
- Vortex, Wavy Background — noise-driven canvas. [needs WebGL-canvas — BANNED for Alt. Ego] (2D canvas, but continuous per-frame drawing; treat as banned on battery)
- Globe, GitHub Globe, Canvas Reveal Effect, Cloud Shader, Dither Shader, Sparkles. [needs WebGL-canvas — BANNED for Alt. Ego]

## Craft details
- The look is 80% composition, 20% motion: near-black backgrounds (`neutral-950`), one saturated accent gradient, thin 1px borders at low alpha, heavy blur on light sources, and masks (`mask-image: radial-gradient(...)`) that fade effects into the background so edges never show.
- Motion timings are long and ambient for backgrounds (several seconds, linear or ease-in-out, infinite) and short for interaction (card hover and tilt run under ~300ms). Text reveal staggers are small (tens of ms per word) so a headline finishes in well under a second. (Pattern observation from the demos; exact values vary per file — UNVERIFIED as a library-wide constant.)
- Card Spotlight documented props: `radius` default `350` (px), `color` default `"#262626"`.
- Many effects are decorative and pointer-driven; on touch devices they either never trigger or trigger on tap. Design the static state to stand on its own.

## Replicate without the dependency
Clean-room implementations of the visual ideas. No Aceternity source was copied.

### 1. Pointer spotlight card (Card Spotlight idea, no canvas)
```html
<article class="spot-card"><h3>Astra</h3><p>Know yourself.</p></article>
```
```css
.spot-card {
  --x: 50%; --y: 50%; --r: 320px;
  position: relative; border-radius: 16px; padding: 24px; overflow: hidden;
  background: #0b0b10; border: 1px solid rgb(255 255 255 / 0.08); color: #e7e7ee;
}
.spot-card::before {
  content: ""; position: absolute; inset: 0; pointer-events: none;
  background: radial-gradient(var(--r) circle at var(--x) var(--y), rgb(124 92 255 / 0.22), transparent 60%);
  opacity: 0; transition: opacity 200ms ease-out;
}
.spot-card:hover::before, .spot-card:focus-within::before { opacity: 1; }
@media (hover: none) { .spot-card::before { opacity: 0.6; --x: 30%; --y: 0%; } }  /* static glow on touch */
@media (prefers-reduced-motion: reduce) { .spot-card::before { transition: none; --x: 50%; --y: 0%; } }
```
```js
document.querySelectorAll(".spot-card").forEach(card => {
  card.addEventListener("pointermove", e => {
    const r = card.getBoundingClientRect();
    card.style.setProperty("--x", `${e.clientX - r.left}px`);
    card.style.setProperty("--y", `${e.clientY - r.top}px`);
  }, { passive: true });
});
```

### 2. Travelling border light (Moving Border idea) — pure CSS via `@property`
```css
@property --angle { syntax: "<angle>"; inherits: false; initial-value: 0deg; }
.beam-btn {
  position: relative; border-radius: 999px; padding: 12px 22px; color: #fff;
  border: 1px solid transparent;          /* the border-box gradient shows through this */
  background:
    linear-gradient(#0b0b10, #0b0b10) padding-box,
    conic-gradient(from var(--angle), transparent 0 70%, #22d3ee 80%, #7c5cff 90%, transparent 100%) border-box;
  animation: spin-angle 3.5s linear infinite;
}
@keyframes spin-angle { to { --angle: 360deg; } }
@media (prefers-reduced-motion: reduce) {
  .beam-btn { animation: none;
    background: linear-gradient(#0b0b10, #0b0b10) padding-box,
                linear-gradient(90deg, #22d3ee, #7c5cff) border-box; }
}
```
`@property` is Safari 16.4+ / Chrome 85+ (MDN BCD). Animating a registered `<angle>` runs on the main thread in most engines; keep it to one or two elements per screen.

### 3. Word-by-word generate reveal (Text Generate Effect idea)
```html
<h1 class="gen" data-gen>Who you really are, then a life built around it.</h1>
```
```css
.gen .w { display: inline-block; opacity: 0; filter: blur(6px); transform: translateY(4px);
  animation: gen-in 500ms cubic-bezier(0.22, 1, 0.36, 1) forwards;
  animation-delay: calc(var(--i) * 45ms); }
@keyframes gen-in { to { opacity: 1; filter: blur(0); transform: none; } }
@media (prefers-reduced-motion: reduce) {
  .gen .w { animation: none; opacity: 1; filter: none; transform: none; }
}
```
```js
document.querySelectorAll("[data-gen]").forEach(el => {
  const words = el.textContent.trim().split(/\s+/);
  el.setAttribute("aria-label", el.textContent.trim());   // screen readers get the sentence once
  el.textContent = "";
  words.forEach((w, i) => {
    const s = document.createElement("span");
    s.className = "w"; s.style.setProperty("--i", i); s.textContent = w; s.setAttribute("aria-hidden", "true");
    el.append(s, " ");
  });
});
```

### 4. Aurora field (Aurora Background idea), compositor-friendly
```css
.aurora { position: relative; isolation: isolate; overflow: hidden; background: #05050a; min-height: 60vh; }
.aurora::before, .aurora::after {
  content: ""; position: absolute; inset: -30%; z-index: -1; filter: blur(60px); opacity: 0.55;
  background:
    radial-gradient(40% 35% at 30% 40%, #7c5cff 0%, transparent 70%),
    radial-gradient(35% 30% at 70% 30%, #22d3ee 0%, transparent 70%),
    radial-gradient(30% 30% at 50% 70%, #f5c46b 0%, transparent 70%);
  animation: drift 18s ease-in-out infinite alternate;
  will-change: transform;
}
.aurora::after { animation-duration: 26s; animation-direction: alternate-reverse; opacity: 0.35; }
@keyframes drift { to { transform: translate3d(6%, -4%, 0) rotate(8deg) scale(1.08); } }
@media (prefers-reduced-motion: reduce) { .aurora::before, .aurora::after { animation: none; } }
```
Animates only `transform` on a pre-blurred layer; never animate the `filter` or gradient stops themselves (repaint every frame on mobile).

### 5. Meteor streaks (Meteors idea)
```html
<div class="meteors" aria-hidden="true"><i style="--d:0s;--l:10%"></i><i style="--d:1.4s;--l:35%"></i><i style="--d:2.7s;--l:62%"></i><i style="--d:4.1s;--l:85%"></i></div>
```
```css
.meteors { position: absolute; inset: 0; overflow: hidden; pointer-events: none; }
.meteors i { position: absolute; top: -10%; left: var(--l); width: 1px; height: 80px;
  background: linear-gradient(to bottom, transparent, rgb(255 255 255 / 0.7));
  transform: rotate(35deg); opacity: 0;   /* bright tail end leads along the (-280px, 380px) path */
  animation: meteor 6s linear infinite; animation-delay: var(--d); }
@keyframes meteor {
  0% { opacity: 0; translate: 0 0; }
  8% { opacity: 1; }
  40% { opacity: 0; translate: -280px 380px; }
  100% { opacity: 0; translate: -280px 380px; }
}
@media (prefers-reduced-motion: reduce) { .meteors { display: none; } }
```

## Gotchas
- License: free tier is proprietary, not OSS. Fine inside a shipped product (Auctus site, prototypes); not fine to paste into a public starter, a client "template pack", or a skill file as reusable source.
- Bundle: three.js components (globe, canvas reveal, card spotlight) add hundreds of kb and a GPU context; tsParticles for sparkles is also heavy. Lazy-load with `next/dynamic` + `ssr: false` if used at all in prototypes.
- RSC: nearly every file needs `"use client"`; don't put them in layouts that wrap the whole app.
- Mid-tier Android: stacked `filter: blur()` layers, `backdrop-filter`, and infinite animations on multiple sections drain battery and drop frames. One ambient effect per viewport.
- Pointer-only effects (spotlight, tilt, dock, direction-aware hover) do nothing on phones. Capacitor = phones.
- Copy-paste drift: you own the file; upstream fixes never arrive. Record the date you added each component.
- WebKit: `@property` 16.4+, `backdrop-filter` unprefixed 18+ (prefixed earlier), scroll-driven `animation-timeline` only Safari 26+ — Tracing-Beam-style scroll effects need a JS fallback for older iOS.

## Use / don't use
- Use (prototypes, Auctus marketing, Kenneth's personal site): CSS-only or motion-only components — Spotlight New, Aurora, Meteors, Moving Border, Text Generate, Infinite Moving Cards, Lamp. Strip anything you don't need; respect reduced motion yourself.
- Don't use anywhere: Pro blocks/templates without a purchased licence. Never copy them from GitHub mirrors.
- Don't use in Alt. Ego production: any Aceternity file (React + Motion). Port the visual idea with the recipes above. Globe / Canvas Reveal / Card Spotlight / Cloud Shader / Dither / Vortex / Wavy / Sparkles are banned outright (WebGL/canvas).
- Taste check: Aceternity effects are widely recognised in 2026 ("Aceternity look"). For Alt. Ego's own identity, use one signature effect, re-coloured to violet/cyan/gold, not five stock ones.

## Sources
- https://ui.aceternity.com/components
- https://ui.aceternity.com/pricing (FAQ text read from page source)
- https://ui.aceternity.com/licence
- https://ui.aceternity.com/docs/install-nextjs
- https://ui.aceternity.com/components/card-spotlight
- https://ui.aceternity.com/registry/card-spotlight.json, canvas-reveal-effect.json, spotlight-new.json, moving-border.json, text-generate-effect.json, background-beams.json, sparkles.json, globe.json, aurora-background.json, glowing-effect.json, vortex.json, wavy-background.json, background-gradient-animation.json, shooting-stars.json, meteors.json, 3d-card.json, lamp.json, hero-highlight.json, tracing-beam.json, infinite-moving-cards.json, world-map.json, dither-shader.json, cloud-shader.json, encrypted-text.json, 3d-pin.json, evervault-card.json, hover-border-gradient.json, spotlight.json (dependency metadata only)
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/at-rules/property.json and css/properties/backdrop-filter.json, css/properties/animation-timeline.json
