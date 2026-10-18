# Magic UI — MIT-licensed animated components for shadcn/Tailwind v4 projects
> Verified 2026-10-16 · no npm version (copied in via shadcn CLI `@magicui` registry; repo `magicuidesign/magicui` last commit 2026-10-11) · free library MIT (LICENSE.md); Magic UI Pro is paid ($199 one-time "Individual License - Lifetime Access", 9+ templates and 50+ landing sections, commercial use allowed, reselling the code not allowed) · status: active, ~22.7k GitHub stars

## What it is
- A shadcn-style registry: `pnpm dlx shadcn@latest add @magicui/<name>` writes a `.tsx` file into `components/ui/` (Magic UI says it uses "the exact same installation process as shadcn/ui"). Current components target Tailwind v4; the Tailwind v3 versions live at v3.magicui.design ("Legacy" page).
- Free catalog (docs sidebar): ~80 items across Components, Special Effects, Animations, Text Animations, Device Mocks, Buttons, Backgrounds, Community. Only the Templates CodeForge, AI Agent, Dev Tool, Mobile, SaaS, Startup are marked Pro. Portfolio, Changelog and Blog templates are free.
- License split, exactly:
  - Free components in the GitHub repo: MIT ("Permission is hereby granted, free of charge ... to use, copy, modify, merge, publish, distribute, sublicense, and/or sell"). Keep the MIT notice if you copy source.
  - Magic UI Pro (pro.magicui.design): paid; "Reselling the code is not allowed." Pro templates/sections must never be copied unless Kenneth has bought a licence, and never redistributed even then.
- Registry dependency audit (read from `https://magicui.design/r/<name>.json`, metadata only):
  - `motion`: border-beam, blur-fade, text-animate, number-ticker, animated-beam, light-rays, dock; magic-card adds `next-themes`.
  - pure CSS / Tailwind (registry ships keyframes): shine-border, animated-shiny-text, marquee, meteors, shimmer-button, progressive-blur.
  - 2D canvas: particles, flickering-grid, icon-cloud (`lucide-react`), floating-3d-particles, confetti (`canvas-confetti`).
  - WebGL: globe depends on `cobe` (`cobe@^0.6.4` in the registry; npm `cobe` latest 2.0.1, MIT). cobe is a WebGL globe renderer.

## Setup in Next.js App Router + Tailwind v4
```bash
pnpm dlx shadcn@latest init                 # Next.js + Tailwind v4 + components.json + cn()
pnpm dlx shadcn@latest add @magicui/border-beam
pnpm dlx shadcn@latest add @magicui/blur-fade
```
```tsx
// app/page.tsx is a Server Component; the added files are client components
import { BlurFade } from "@/components/ui/blur-fade";
export default function Page() {
  return <BlurFade inView delay={0.1}><h1>Alt. Ego</h1></BlurFade>;
}
```
- If a CSS-only component (marquee, shine-border, shiny text) renders static, the registry's `@keyframes` / `--animate-*` theme entries didn't land in `globals.css`; re-run the add or paste them under `@theme`.
- Add `<MotionConfig reducedMotion="user">` at the root for the `motion`-based ones; CSS-only ones need your own `@media (prefers-reduced-motion: reduce)` override (whether each file includes one is UNVERIFIED — check per file).

## Signature effects/APIs worth stealing
- Border Beam — a short comet of light circling a card border (props: `size` 50, `duration` 6s, `delay` 0, `colorFrom` #ffaa40, `colorTo` #9c40ff, `reverse`, `initialOffset` 0–100, `borderWidth` 1, `transition`). [CSS-only possible]
- Shine Border — animated gradient border. [CSS-only possible] (already CSS in Magic UI)
- Magic Card — pointer spotlight + gradient border, `mode` `"gradient"` or `"orb"` (defaults: `gradientSize` 200, `gradientColor` #262626, `gradientOpacity` 0.8, `gradientFrom` #9E7AFF, `gradientTo` #FE8BBB). [CSS-only possible] for render, pointer coords [needs JS]
- Blur Fade — blur + fade + 6px offset on enter (defaults: `duration` 0.4, `delay` 0, `offset` 6, `direction` "down", `inView` false, `inViewMargin` "-50px", `blur` "6px"). [CSS-only possible] with a small IntersectionObserver for "once"
- Number Ticker — count-up. [CSS-only possible] via `@property` `<integer>` + CSS counters
- Marquee — infinite logo/testimonial strip. [CSS-only possible]
- Animated Shiny Text / Animated Gradient Text / Aurora Text — gradient sweeps clipped to text. [CSS-only possible]
- Progressive Blur — stacked blur bands at a scroll edge. [CSS-only possible] (`backdrop-filter` + masks; expensive)
- Text Animate / Hyper Text / Morphing Text / Word Rotate — per-character text effects. [needs JS] for splitting; animation can be CSS
- Animated Beam — SVG path between two DOM nodes. [needs JS] (measures node positions)
- Dock — magnification. [needs JS]
- Particles, Flickering Grid, Icon Cloud, Floating 3D Particles, Confetti. [needs WebGL-canvas — BANNED for Alt. Ego] (2D canvas, continuous draw)
- Globe (cobe). [needs WebGL-canvas — BANNED for Alt. Ego]

## Craft details
- Small numbers carry the feel: Blur Fade moves only 6px with 6px blur over 0.4s, so content "resolves" rather than "flies in". Copy that restraint.
- Border Beam runs slow (6s per lap) — ambient, not attention-grabbing. Multiple beams on one card use different delays/colours.
- Magic Card's gradient size (200px) is small relative to card size, so the light reads as a reflection, not a flashlight.
- Masks everywhere: marquees fade at edges, grids fade radially. Hard edges are what make stock effects look cheap.
- Registry entries pin component-level deps (e.g. `cobe@^0.6.4`) even when upstream has moved to a new major (cobe 2.0.1 on npm) — don't blindly bump.

## Replicate without the dependency
Clean-room implementations; no Magic UI source copied (MIT would allow it, but these are smaller and CSS-first for Alt. Ego).

### 1. Border beam (comet on the border), CSS only
```css
@property --beam { syntax: "<angle>"; inherits: false; initial-value: 0deg; }
.beam-card { position: relative; border-radius: 16px; background: #0b0b10;
  border: 1px solid rgb(255 255 255 / 0.08); padding: 24px; }
.beam-card::after {
  content: ""; position: absolute; inset: -1px; border-radius: inherit; padding: 1px; pointer-events: none;
  background: conic-gradient(from var(--beam), transparent 0deg 320deg, #22d3ee 345deg, #7c5cff 360deg);
  /* keep only the 1px ring: content-box punched out of border-box */
  -webkit-mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0);
  -webkit-mask-composite: xor;     /* legacy WebKit/Blink keyword */
          mask-composite: exclude; /* standard keyword; Safari 15.4+, Chrome 120+ */
  animation: beam-lap 6s linear infinite;
}
@keyframes beam-lap { to { --beam: 360deg; } }
@media (prefers-reduced-motion: reduce) { .beam-card::after { animation: none; opacity: 0.5; } }
```
Note: a conic sweep moves at constant angular speed, so the comet runs faster along the long edges of a wide card. For constant linear speed use `offset-path` on a dot element (support for `offset-path: rect()/inset()` in WebKit is UNVERIFIED — test on device).

### 2. Blur-fade on enter, once, staggered
```html
<!-- in <head>: <script>document.documentElement.classList.add("js")</script>  (no-JS users still see content) -->
<section><p class="bf" style="--i:0">One</p><p class="bf" style="--i:1">Two</p></section>
```
```css
.js .bf { opacity: 0; filter: blur(6px); translate: 0 6px;
  transition: opacity 400ms ease-out, filter 400ms ease-out, translate 400ms ease-out;
  transition-delay: calc(var(--i, 0) * 60ms); }
.js .bf.is-in { opacity: 1; filter: blur(0); translate: 0 0; }
@media (prefers-reduced-motion: reduce) {
  .js .bf { filter: none; translate: none; transition: opacity 200ms linear; transition-delay: 0ms; }
}
```
```js
const io = new IntersectionObserver((entries) => {
  for (const e of entries) if (e.isIntersecting) { e.target.classList.add("is-in"); io.unobserve(e.target); }
}, { rootMargin: "0px 0px -50px 0px" });
document.querySelectorAll(".bf").forEach(el => io.observe(el));
```

### 3. Number ticker with `@property` (no per-frame JS)
```html
<span class="ticker" style="--to: 1280" aria-hidden="true"></span><span class="sr-only">1,280</span>
```
```css
@property --n { syntax: "<integer>"; inherits: false; initial-value: 0; }
.ticker { --n: 0; counter-reset: n var(--n); font-variant-numeric: tabular-nums;
  transition: --n 1600ms cubic-bezier(0.16, 1, 0.3, 1); }
.ticker.is-in { --n: var(--to); }
.ticker::after { content: counter(n); }
@media (prefers-reduced-motion: reduce) { .ticker { transition: none; } }
.sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
```
Trigger `.is-in` with the observer from recipe 2. `counter()` prints no thousands separators; for "1,280" format, keep the ticker for small numbers or animate thousands and units as two counters. Animating a registered `<integer>` property is supported since `@property` landed (Safari 16.4+); counter rendering from it on iOS is UNVERIFIED on device — test before shipping.

### 4. Marquee with edge fade and pause
```html
<div class="marquee" style="--gap: 2rem; --dur: 32s">
  <ul class="marquee__track">
    <li>Astra</li><li>Higher-Self</li><li>Brotherhood</li>
    <li aria-hidden="true">Astra</li><li aria-hidden="true">Higher-Self</li><li aria-hidden="true">Brotherhood</li>
  </ul>
</div>
```
```css
.marquee { overflow: hidden;
  -webkit-mask-image: linear-gradient(90deg, transparent, #000 10%, #000 90%, transparent);
          mask-image: linear-gradient(90deg, transparent, #000 10%, #000 90%, transparent); }
.marquee__track { display: flex; gap: var(--gap); width: max-content; margin: 0; padding: 0; list-style: none;
  animation: marquee var(--dur) linear infinite; }
.marquee:hover .marquee__track, .marquee:focus-within .marquee__track { animation-play-state: paused; }
/* two identical halves + one gap between them: shift by half the track plus half a gap */
@keyframes marquee { to { transform: translateX(calc(-50% - var(--gap) / 2)); } }
@media (prefers-reduced-motion: reduce) {
  .marquee { overflow-x: auto; scroll-snap-type: x mandatory; }
  .marquee__track { animation: none; }
  .marquee__track li { scroll-snap-align: start; }
}
```

### 5. Shiny text sweep
```css
.shiny { color: transparent; display: inline-block;
  background: linear-gradient(110deg, #8b8ba3 35%, #ffffff 50%, #8b8ba3 65%) 0 0 / 250% 100%;
  -webkit-background-clip: text; background-clip: text;
  animation: shine 3.2s linear infinite; }
@keyframes shine { from { background-position: 100% 0; } to { background-position: 0 0; } }
@media (prefers-reduced-motion: reduce) { .shiny { animation: none; color: #d8d8e6; background: none; } }
```
`background-position` repaints each frame: fine for one short label, not for paragraphs.

## Gotchas
- Free = MIT, Pro = paid. Don't conflate the Pro landing sections (often seen in "built with Magic UI" showcases) with the free registry.
- RSC: the `motion`-based components are client components; import them from server pages, don't make the page itself `"use client"`.
- Canvas components (particles, flickering grid, icon cloud) run rAF loops forever; on mid-tier Android they cost battery even when off-screen unless paused with an observer. Banned in Alt. Ego regardless.
- `backdrop-filter` stacks (Progressive Blur) are among the most expensive things you can put in a WebView; WebKit unprefixed `backdrop-filter` is Safari 18+ (use `-webkit-backdrop-filter` too).
- `mask-composite: exclude` vs `-webkit-mask-composite: xor` — ship both or the beam fills the whole card on older WebKit.
- WebKit for scroll effects: `animation-timeline` Safari 26+ only. Use the IntersectionObserver path for iOS < 26 WKWebView.
- Copy-paste ownership: Magic UI's own repo prunes components (last commit removed "dead components"); a component you depend on can vanish from the registry. Vendor the file.

## Use / don't use
- Use (prototypes, Auctus, personal site): Blur Fade, Border Beam, Shine Border, Marquee, Number Ticker, Animated Shiny Text, Magic Card — the MIT license means these are the safest premium-feel components to adopt directly in React work.
- Use as reference for Alt. Ego: the numbers (6px/6px/0.4s blur fade, 6s beam lap) and the clean-room CSS recipes above. Ship no React/Motion code into the Alt. Ego document.
- Don't use: Pro templates without a purchase; Globe (WebGL), Particles/Flickering Grid/Icon Cloud/Floating 3D Particles/Confetti in Alt. Ego (canvas); Progressive Blur on long scrolling lists in the Capacitor build.

## Sources
- https://github.com/magicuidesign/magicui
- https://raw.githubusercontent.com/magicuidesign/magicui/main/LICENSE.md
- https://api.github.com/repos/magicuidesign/magicui/commits?per_page=1 (last commit date)
- https://magicui.design/docs/components
- https://magicui.design/docs/installation
- https://magicui.design/docs/legacy
- https://magicui.design/docs/components/border-beam
- https://magicui.design/docs/components/blur-fade
- https://magicui.design/docs/components/magic-card
- https://pro.magicui.design/
- https://magicui.design/r/border-beam.json, shine-border.json, magic-card.json, blur-fade.json, text-animate.json, number-ticker.json, animated-shiny-text.json, marquee.json, globe.json, particles.json, meteors.json, animated-beam.json, progressive-blur.json, flickering-grid.json, light-rays.json, dock.json, shimmer-button.json, confetti.json, icon-cloud.json, floating-3d-particles.json (dependency metadata only)
- https://registry.npmjs.org/cobe/latest
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/at-rules/property.json, css/properties/backdrop-filter.json, css/properties/animation-timeline.json
