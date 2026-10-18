# Open Props — framework-free CSS custom-property design tokens you `@import`, not a component kit
> Verified 2026-10-18 (registry re-checked; UNVERIFIED sweep) · `open-props@1.7.23` (npm `latest`, published 2026-01-31; `beta` tag = `2.0.0-beta.4` published 2024-01-28, `beta.5` tag = `2.0.0-beta.5` published 2024-01-28) · MIT · sole npm maintainer `argyleink` (Adam Argyle) · status: v1 is the stable line (last release 2026-01-31, ~8.5 months ago; registry `modified` 2026-01-31, nothing newer); v2 betas are stalled since 2024-01-28 (~21 months); `2.0.0-beta.0` published 2023-12-05, `beta.1` 2023-12-06

## What it is

A library of several hundred CSS custom properties (sizes, colors, fonts, easings, shadows, gradients, radii, animations, z-layers, aspect ratios, media queries) declared on `:where(html)` (specificity 0), shipped as one bundle (`open-props.min.css`) plus one file per category so you import only what you use. Two optional opinionated layers sit on top: `normalize.min.css` (a reset that also defines semantic `--text-1/2`, `--surface-1..4`, `--link`, `--scrollthumb-color` and flips them in dark mode) and `buttons.min.css` (styles every `button`, `input[type=button]`, `.btn` via private `--_*` props). Also ships JS objects (`open-props/src/*` with `.d.ts`) and a design-token JSON (`open-props/tokens`) for build tooling (e.g. postcss-jit-props).

It is **not** a component library and not a utility-class framework: no `.card`, no `.p-4`. You write your own CSS and reference `var(--shadow-3)`. "Open Props UI" exists but is a separate project by Felix Bohlin, not part of this package. See §Gotchas.

## Setup (plain HTML self-hosted; Next.js + Tailwind v4 coexistence)

**Self-host for Capacitor (no runtime CDN).** The packaged app must never fetch `unpkg`/`jsdelivr` at runtime (offline launch, App Store review, supply chain). Vendor the exact files once, pinned:

```bash
mkdir -p www/vendor/open-props@1.7.23
for f in easings shadows animations sizes borders; do
  curl -fsSL -o www/vendor/open-props@1.7.23/$f.min.css \
    https://cdn.jsdelivr.net/npm/open-props@1.7.23/$f.min.css
done
# or: npm i open-props@1.7.23 and copy node_modules/open-props/<file>.min.css
```

```html
<link rel="stylesheet" href="vendor/open-props@1.7.23/easings.min.css">
<link rel="stylesheet" href="vendor/open-props@1.7.23/shadows.min.css">
<link rel="stylesheet" href="styles.css"> <!-- yours, loaded last -->
```

Better for a single no-build HTML document: paste the minified text into the existing `<style>` block (one request, no FOUC, survives WebView file:// quirks). Keep the version in a comment so the pin is greppable.

**Next.js + Tailwind v4.** `npm i open-props@1.7.23`, then in `globals.css`:

```css
@import "tailwindcss";
@import "open-props/easings";   /* package exports map these names */
@import "open-props/shadows";
@theme inline {
  --ease-spring: var(--ease-spring-3);   /* exposes ease-spring utility */
  --shadow-op3: var(--shadow-3);         /* exposes shadow-op3 utility */
}
```

Coexistence rule: import **category files**, not `open-props/style` (the full bundle), and never `open-props/normalize` alongside Tailwind's Preflight (two resets fighting). The full bundle defines `--font-sans`, `--font-serif`, `--font-mono` — the same names Tailwind v4's default theme uses for its font utilities (Tailwind v4 uses `--font-sans`, `--font-serif`, `--font-mono` as its font theme variables; verified 2026-10-18 on tailwindcss.com/docs/font-family). Map Open Props into Tailwind under distinct names in `@theme inline` rather than letting both define the same variable.

## Token catalog (real names: sizes, fonts, colors, easings incl. spring/elastic, animations, shadows, gradients, radius, z — with real values for the ones worth knowing)

All values below were read from the 1.7.23 files on jsDelivr.

**Sizes** (`sizes.min.css`): `--size-000:-.5rem` `--size-00:-.25rem` `--size-1:.25rem` `--size-2:.5rem` `--size-3:1rem` `--size-4:1.25rem` `--size-5:1.5rem` `--size-6:1.75rem` `--size-7:2rem` `--size-8:3rem` `--size-9:4rem` `--size-10:5rem` … `--size-15:30rem`. Pixel twins `--size-px-1:4px` … `--size-px-8:48px` (= the 48px touch-target floor) … `--size-px-15:480px`. Fluid: `--size-fluid-1:max(.5rem,min(1vw,1rem))` … `--size-fluid-6:max(5rem,min(7vw,7.5rem))`. Full bundle also has `--size-content-*` and `--size-header-*`.

**Fonts** (`fonts.min.css`): `--font-sans:var(--font-system-ui)` → `system-ui,-apple-system,Segoe UI,Roboto,…`; `--font-serif:ui-serif,serif`; `--font-mono:var(--font-monospace-code)`; `--font-neo-grotesque:Inter,Roboto,Helvetica Neue,…`. Weights `--font-weight-1:100` … `--font-weight-9:900`. Line heights `--font-lineheight-00:.95` `--font-lineheight-0:1.1` `--font-lineheight-1:1.25` … `--font-lineheight-3:1.5` … `--font-lineheight-5:2`. Sizes `--font-size-00:.5rem` `--font-size-0:.75rem` `--font-size-1:1rem` `--font-size-2:1.1rem` `--font-size-3:1.25rem` `--font-size-4:1.5rem` `--font-size-5:2rem` (continues; fluid variants exist).

**Colors** (`colors.min.css`, hex; `colors-hd` = oklch build, `*-hsl` = HSL channel builds): 13-step ramps 0–12 per hue: gray, stone, red, pink, purple, violet, indigo, blue, cyan, teal, green, lime, yellow, orange, choco, brown, sand, camo, jungle. Examples: `--gray-0:#f8f9fa` `--gray-9:#212529` `--gray-12:#030507`; `--violet-5:#845ef7` `--violet-7:#7048e8` `--violet-12:#3a2578`. Also `oklch-hues`, `palette`, `brand-colors` files.

**Easings** (`easings.min.css`, 5,504 B raw):
- `--ease-1:cubic-bezier(.25,0,.5,1)` … `--ease-3:cubic-bezier(.25,0,.3,1)` … `--ease-5:cubic-bezier(.25,0,.1,1)`; `--ease-in-1:cubic-bezier(.25,0,1,1)`; `--ease-out-3:cubic-bezier(0,0,.3,1)`; `--ease-out-5:cubic-bezier(0,0,0,1)`; `--ease-in-out-3:cubic-bezier(.5,0,.5,1)`; `--ease-in-out-5:cubic-bezier(.9,0,.1,1)`.
- Elastic (overshoot via bezier y>1): `--ease-elastic-out-1:cubic-bezier(.5,.75,.75,1.25)` … `--ease-elastic-out-3:cubic-bezier(.5,1.25,.75,1.25)` … `-5:cubic-bezier(.5,1.75,.75,1.25)`; `--ease-elastic-in-1..5` (negative y1, anticipation); `--ease-elastic-in-out-1:cubic-bezier(.5,-.1,.1,1.5)` … `-5:cubic-bezier(.5,-.9,.1,1.5)`. Aliases: `--ease-elastic-N` = elastic-out-N, `--ease-squish-N` = elastic-in-out-N.
- Spring/bounce (CSS `linear()`): `--ease-spring-1..5`, `--ease-bounce-1..5`. `--ease-spring-3:linear(0,0.009,0.035 2.1%,0.141 4.4%,0.723 12.9%,0.938 16.7%,1.017,1.077,1.121,1.149 24.3%,1.159,1.163,1.161,1.154 29.9%,1.129 32.8%,1.051 39.6%,1.017 43.1%,0.991,0.977 51%,0.974 53.8%,0.975 57.1%,0.997 69.8%,1.003 76.9%,1)` — peaks at ~1.163 (16% overshoot) around 27%, one undershoot to 0.974, settles.

**Durations** (`durations.min.css`, in package but NOT in the full bundle): `--duration-instant:0ms` `--duration-quick-1:80ms` `--duration-quick-2:120ms` `--duration-moderate-1:180ms` `--duration-moderate-2:260ms` `--duration-gentle-1:320ms` `--duration-gentle-2:420ms`, plus `--duration-calculated` (from `--animated-element-distance/width/height`) and a long tail of joke units (`--kermit`, `--scaramucci`, `--microfortnight`).

**Animations** (`animations.min.css`): `--animation-fade-in:fade-in .5s var(--ease-3)`, `fade-in-bloom 2s`, `fade-out`, `scale-up/down .5s`, `slide-in-{up,down,left,right}` / `slide-out-*` `.5s var(--ease-3)`, `shake-x/y .75s var(--ease-out-5)`, `shake-z 1s`, `spin 2s linear infinite`, `ping 5s`, `blink 1s`, `float 3s var(--ease-in-out-3) infinite`, `bounce 2s var(--ease-squish-2) infinite`, `pulse 2s`. Each ships a global `@keyframes` of the same name (23 names, bloom pair redefined for dark).

**Shadows** (`shadows.min.css`): `--shadow-color:220 3% 15%` and `--shadow-strength:1%` (dark: `220 40% 2%` / `25%`), derived `--shadow-strength-3..10`. `--shadow-1:0 1px 2px -1px hsl(var(--shadow-color)/var(--shadow-strength-10))`; `--shadow-2` (2 layers) … `--shadow-6` (7 layers, up to `0 100px 80px -2px`). `--inner-shadow-0..4` with `--inner-shadow-highlight:inset 0 -.5px 0 0 #fff, inset 0 .5px 0 0 #0001`.

**Radius** (`borders.min.css`): `--radius-1:2px` `--radius-2:5px` `--radius-3:1rem` … `--radius-round:1e5px`, `--radius-blob-1:30% 70% 70% 30%/53% 30% 70% 47%` (blob-1..5), `--radius-conditional-1:clamp(0px,calc(100vw - 100%) * 1e5,var(--radius-1))` (square when full-bleed, rounded when inset). Border widths also here.

**Z** (`zindex.min.css`, 102 B): `--layer-1:1` … `--layer-5:5`, `--layer-important:2147483647`.

**Gradients** (`gradients.min.css`, 5,580 B): `--gradient-1..30` + `--noise-1..5` / `--noise-filter-*` (SVG noise). Not quoted individually; structure verified 2026-10-18 from `src/props.gradients.css` on main: declared on `:where(html)`, with a `--gradient-space` hook (empty by default) injected into each gradient, e.g. `--gradient-2:linear-gradient(to bottom right var(--gradient-space),#48005c,#8300e2,#a269ff)`. Individual values 3..30 not read.

## Signature patterns worth stealing

1. **Spring curves as `linear()` tokens.** No JS physics: `transition: transform .5s var(--ease-spring-3)`. The overshoot lives in the timing function. Steal the `--ease-spring-3` string verbatim even if you adopt nothing else.
2. **Elastic via bezier y>1** — the cheap fallback for engines without `linear()`: `--ease-elastic-out-3` gives a single overshoot with zero `linear()` dependency. Use it as the base and upgrade to the spring inside `@supports (transition-timing-function: linear(0, 1))` (stacked `var()` declarations don't fall back — see the example).
3. **Parametric layered shadows.** Every layer is `hsl(var(--shadow-color) / var(--shadow-strength-N))`, so one pair of variables re-tints the whole 6-step ramp — set `--shadow-color` to a world hue for a tinted glow under each world.
4. **Adaptive surfaces in normalize**: `--surface-1..4`, `--text-1/2`, `--link` flip under `prefers-color-scheme: dark`; normalize swaps `--link` to `color(display-p3 …)` under `@media (dynamic-range:high) or (color-gamut:p3)`. Same pattern fits world accents: sRGB default, P3 upgrade in a media query.
5. **`:where(html)` everywhere** — zero specificity, so any `:root{}` you write wins without `!important`. That's what makes it adoptable alongside an existing system.
6. **Private-prop components** (`buttons.min.css`): public knobs (`--_accent`, `--_size`, `--_bg`), light/dark pairs (`--_bg-light/--_bg-dark`), styled on `:where(button,…)`. Good template for a `.w-btn` whose `--_accent: var(--w-accent)`.
7. **`--radius-conditional-*`** — corners drop to 0 when the element touches the viewport edge. Useful for sheets/cards on phone width.

## Adopt-in-Alt.-Ego verdict (bytes, à-la-carte imports, naming-collision plan with --w-accent, reduced-motion handling) + a real working example

**Verdict: ADOPT À LA CARTE — `easings.min.css` + `shadows.min.css` only, vendored and pinned. Do not adopt the full bundle, `normalize`, `buttons`, or `animations`.**

Measured bytes (1.7.23, raw / `gzip -c`):

| File | Raw | Gzip |
|---|---|---|
| `open-props.min.css` (full bundle) | 29,566 | 7,688 |
| `normalize.min.css` | 9,041 | 2,327 |
| `buttons.min.css` | 9,181 | 1,252 |
| `gradients.min.css` | 5,580 | 1,280 |
| `easings.min.css` | 5,504 | 1,532 |
| `colors.min.css` | 4,464 | 1,749 |
| `animations.min.css` | 3,434 | 703 |
| `shadows.min.css` | 3,100 | 506 |
| `media.min.css` | 2,726 | 602 |
| `fonts.min.css` | 2,557 | 1,010 |
| `durations.min.css` | 1,921 | 708 |
| `sizes.min.css` | 1,645 | 462 |
| `borders.min.css` | 1,285 | 395 |
| `zindex.min.css` | 102 | 101 |

In a packaged Capacitor app gzip is irrelevant (files load from disk); raw bytes are what WebKit parses. Recommended set = easings + shadows = **8,604 B raw** (re-measured 2026-10-18 from unpkg `open-props@1.7.23`: 5,504 + 3,100). Gzip `-9` re-measured: easings 1,521 B + shadows 504 B = **2,025 B separately**, 1,959 B concatenated (the table's `gzip -c` default figures 1,532 / 506 differ by a few bytes). Even the full 29.6 KB is cheap to parse; the reason to skip it is namespace pollution, not weight.

**Why not the rest.** `animations.min.css` declares 23 global `@keyframes` (`fade-in`, `spin`, `pulse`, `float`, `bounce`, `scale-up`, `slide-in-up`…) — if Alt. Ego already has a keyframe with any of those names, whichever loads last silently wins. It contains zero `prefers-reduced-motion` guards. `normalize` restyles every element, forces `color-scheme` from the OS, and reads `--brand` for `accent-color`. `buttons` styles every bare `<button>` in the document. Sizes/colors/fonts duplicate what an existing token system already owns.

**Naming-collision plan with `--w-accent`.** Open Props names are unprefixed (`--ease-*`, `--shadow-*`, `--size-*`, `--gray-*`, `--font-*`, `--radius-*`, `--layer-*`); nothing starts with `--w-`, so `--w-accent` itself is safe. Real risks:
1. Alt. Ego already defines some `--shadow-*`, `--ease-*`, `--radius-*`, `--layer-*`, `--font-sans`, `--brand`, `--surface-*`, `--text-1`. Grep the production HTML for those prefixes before importing (the Alt. Ego source is not in the JARVIS repo; `--w-accent` returned 0 hits here). Open Props declares on `:where(html)` (specificity 0), so your `:root` value wins any tie — silently, which means you can lose the Open Props value you expected.
2. World scope sits **below** html: `[data-world="astra"]{--w-accent:…}` overrides nothing in Open Props. Bridge only through consumers, e.g. `--shadow-color: var(--w-accent-hsl)` on a world card.
3. For hard isolation, don't link the file — paste it and search-replace `--ease-` → `--op-ease-` (internal refs like `--ease-elastic-1:var(--ease-elastic-out-1)` move with it). A first-party prefix option for the build tooling: UNVERIFIED (2026-10-18: tried the argyleink/open-props README on main, grep "prefix" = 0 hits; `postcss-jit-props@1.0.16` registry readme has no "prefix" line; the csstools README URL 404'd. Absence in two sources is not proof, so the mark stays).

**Always-dark trap.** Shadows switch to dark values (`--shadow-color:220 40% 2%`, `--shadow-strength:25%`) only under `@media (prefers-color-scheme: dark)`. Alt. Ego is dark regardless of OS setting, so a phone in light mode gets 1%-strength shadows on a dark UI — invisible. Set both variables yourself.

**Reduced motion.** Nothing in easings/shadows animates on its own; you own the guard. Put motion inside `@media (prefers-reduced-motion: no-preference)` — the same pattern Open Props' own normalize and buttons use.

**`linear()` support.** Springs/bounces (`--ease-spring-1..5`, `--ease-bounce-1..5`) need CSS `linear()`. BCD 8.1.6 (`css.types.easing-function.linear-function`, checked 2026-10-18): Safari / **iOS Safari 17.2**, Chrome 113, Android WebView 113, Firefox 112. **Below iOS 17.2 (including Alt. Ego's iOS 15.0 floor) the spring tokens do nothing useful**: the custom property still holds the `linear(...)` string, but `transition-timing-function: var(--ease-spring-N)` is invalid at computed time and drops to the default `ease`, not to your bezier. Open Props ships no fallback of its own, and its spring tokens are verbatim in `src/props.easing.js` (`--ease-spring-3` there matches the 1.7.23 min file). Verdict for Alt. Ego: **ships with fallback**. Rule (from `systems/motion.md`): the custom property *defaults* to a cubic-bezier (`--ease-elastic-out-3` for spring-3) and is *upgraded* only under `html.has-linear`, a class JS sets from `CSS.supports('transition-timing-function','linear(0,1)')`. Do not gate with `@supports` alone: the test harness's `--floor` patches only JS `CSS.supports`. Never reverse it (linear default, bezier override), since `var()` defeats cascade fallback. The example below uses `@supports` for brevity; in Alt. Ego production use the `html.has-linear` form:

```css
:root{ --ease-spring-w: var(--ease-elastic-out-3); }   /* iOS 15.0 default */
html.has-linear{ --ease-spring-w: var(--ease-spring-3); }  /* iOS 17.2+, Chromium 113+ */
```

Working example (single file, no build, ≥48px targets, world-scoped):

```html
<style>
/* open-props@1.7.23 easings.min.css + shadows.min.css pasted here verbatim */

:root{                                   /* Alt. Ego is always dark */
  --shadow-color: 260 40% 2%;
  --shadow-strength: 25%;
}
[data-world="astra"]  { --w-accent: #8b5cf6; --w-accent-hsl: 258 90% 66%; }
[data-world="higher"] { --w-accent: #22d3ee; --w-accent-hsl: 188 86% 53%; }

.w-btn{
  min-block-size: 48px; min-inline-size: 48px;      /* WCAG 2.2 AA + 48dp */
  padding: 0 20px; border: 0; border-radius: 14px;
  background: var(--w-accent); color: #0b0b10;
  box-shadow: var(--shadow-2);
}
.w-btn:focus-visible{ outline: 2px solid var(--w-accent); outline-offset: 3px; }
.w-card{
  --shadow-color: var(--w-accent-hsl);    /* world-tinted glow across all layers */
  --shadow-strength: 12%;
  box-shadow: var(--shadow-4); border-radius: 20px;
}

@media (prefers-reduced-motion: no-preference){
  .w-btn { transition: transform .45s var(--ease-elastic-out-3); }   /* bezier fallback */
  .w-card{ transition: box-shadow .3s var(--ease-3), translate .5s var(--ease-elastic-out-2); }
  @supports (transition-timing-function: linear(0, 1)){
    .w-btn { transition-timing-function: var(--ease-spring-3); }
    .w-card{ transition-timing-function: var(--ease-3), var(--ease-spring-3); }
  }
  .w-btn:active{ transform: scale(.96); transition-duration: .08s; }
  .w-card:hover{ translate: 0 -2px; box-shadow: var(--shadow-5); }
}
</style>
<section data-world="astra" class="w-card">
  <button class="w-btn" type="button">Begin</button>
</section>
```

Why `@supports` and not two stacked declarations: `var()` makes any declaration parse-valid, so a second `transition: … var(--ease-spring-3)` line would override the bezier and then resolve invalid at computed time on an engine without `linear()`, which drops you to the default `ease`. The cascade fallback only works without `var()`.

## Gotchas

- **v1 vs v2.** `latest` is 1.7.23 (2026-01-31). npm also carries `2.0.0-beta.4` (`beta`) and `2.0.0-beta.5` (`beta.5`). Pin `1.7.23` exactly. v2 shape (registry, `2.0.0-beta.5`, 2026-10-18): exports map is `.`, `./*`, `./src`, `./json`, `./style`, `./tokens`, `./design-tokens`, `./style-dictionary-tokens`, a different layout from v1's per-category entries listed below. Token names inside v2 not read; the betas are 21 months stale, so treat v2 as not shipping.
- **Exports map ≠ file names.** `open-props/style` = full bundle; `open-props/normalize`, `open-props/buttons` plus `/light` and `/dark` variants (`./normalize/light`, `./buttons/dark`); `./postcss/*` un-minified sources; `./gray-hd`, `./colors-hd` = oklch builds; `./durations`; `./tokens` = JSON. A no-build app copies the `.min.css` file directly.
- **`durations` is not in the full bundle** (grep of `open-props.min.css` for `duration-` = 0 matches).
- **Normalize is not standalone** — depends on `--gray-*`, `--indigo-*`, `--purple-*` and reads `--brand`.
- **Dark mode is OS-driven** in shadows, animations (bloom keyframes), normalize, buttons — never a class/attribute unless you use the `/light`/`/dark` variant files or set the vars yourself.
- **Global keyframes** in `animations` (see verdict). Rename on paste if you take them.
- **"Open Props UI" is not Argyle's.** Separate copy-paste component set by Felix Bohlin ("ShadCN and Open Props had a baby"), announced on Argyle's blog 2025-01-15; docs at open-props-ui.netlify.app; its example CSS uses `@layer components.base` and unprefixed `:where(.button)` classes — collision-prone in an existing app. The `opui-css` package exists on npm (`latest` = 5.4.3, 344 files, bugs URL `github.com/felix-bohlin/ui/issues`, verified 2026-10-18), confirming it is Felix Bohlin's repo, not argyleink's. Astro components: not checked.
- **Overshoot only on transforms.** Elastic/spring overshoot on `height`, `clip-path` or layout props visibly clips or reflows; use on `transform`/`translate`/`scale`/`opacity`.
- **`--size-*` is rem; `--size-px-*` is px.** `--size-8` = 3rem = 48px only at a 16px root. Use `--size-px-8` (48px) or a literal for touch-target floors.

## Use / don't use (Alt. Ego / prototypes / Next prod / dashboards)

- **Alt. Ego (Capacitor, single HTML, CSS-only motion):** USE easings + shadows, pasted inline, pinned 1.7.23, shadow vars overridden for always-dark. DON'T use full bundle, normalize, buttons, animations, colors, Open Props UI.
- **Prototypes (React + TS + Tailwind v4):** USE `open-props/easings` (+ shadows) mapped into `@theme inline` under non-colliding names. DON'T import `open-props/style` or normalize next to Preflight.
- **Next.js prod (PropSignal, Auctus portal):** OPTIONAL — easings only, npm pinned exact. Two token systems in one prod app is maintenance debt.
- **Dashboards:** SKIP. No data-viz or density tokens; springs and layered shadows are noise on dense data.

## Sources (URLs actually fetched)

- https://registry.npmjs.org/open-props/latest — version, license, exports map, maintainer
- https://registry.npmjs.org/open-props — dist-tags, publish dates, export keys
- https://cdn.jsdelivr.net/npm/open-props@1.7.23/ — `open-props`, `normalize`, `buttons`, `easings`, `shadows`, `animations`, `sizes`, `fonts`, `colors`, `colors-oklch`, `borders`, `zindex`, `gradients`, `durations`, `media` (`.min.css`): byte counts and token values
- https://cdn.jsdelivr.net/npm/open-props@1.7.23/src/props.easing.css — spring/elastic values
- https://cdn.jsdelivr.net/npm/open-props@1.7.23/src/props.shadows.css — shadow layers, dark overrides
- https://nerdy.dev/open-props-ui — Open Props UI authorship, date, docs URL
- WebSearch result lists only (pages not opened): "Open Props UI" argyleink; open props tailwind v4 @theme
- 2026-10-18 sweep: https://registry.npmjs.org/open-props (times, dist-tags), https://registry.npmjs.org/open-props/2.0.0-beta.5 (v2 exports), https://unpkg.com/open-props@1.7.23/easings.min.css and shadows.min.css (bytes, gzip -9), https://raw.githubusercontent.com/argyleink/open-props/main/src/props.easing.js, .../src/props.gradients.css, .../package.json (1.7.23), .../README.md, https://registry.npmjs.org/opui-css/latest, https://registry.npmjs.org/postcss-jit-props/latest, https://tailwindcss.com/docs/font-family, local BCD 8.1.6 (`css.types.easing-function.linear-function`)
- NOT fetched: open-props.style.
