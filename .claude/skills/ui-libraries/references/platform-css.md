# Platform CSS: what a component library's styling layer reduces to

> Verified 2026-10-18 · sources: MDN browser-compat-data (BCD) per-feature JSON under `css/` (list in Sources), plus existing references `shadcn.md`, `heroui.md`, `origin-ui.md`, `linear.md` · Alt. Ego floor = iOS 15.0

Every library in this skill (shadcn, HeroUI, coss/Origin UI, Linear's generator, Open Props, Carbon) is, at the styling layer, the same short list of browser features. Learn the list once and a library stops being magic: tokens are custom properties, states are `color-mix()` / relative color, focus rings are `:has(:focus-visible)`, density is container queries, ordering is `@layer`. This file gives the engine version for each, the iOS 15.0 verdict, the fallback, and one theme engine that turns `--w-accent` into a full token set.

**How to read the version columns.** BCD does not store `safari_ios` or `webview_android` for most CSS features; it mirrors them. iOS Safari = the Safari number (iOS N ships Safari N). Android WebView = the Chrome number. Both columns below are those mirrors, not separate measurements. Alt. Ego's WKWebView is the device's system WebKit, so a user on iOS 15.0 to 15.3 gets Safari 15.0 to 15.3 behavior even if the deployment target says 15.0. Android is evergreen Chromium; the only known WebView trap is safe-area insets reading 0px below WebView 140 (CONTRACT, not re-verified here).

## FLOOR TABLE

| Feature | Chrome | Firefox | Safari | iOS Safari | Android WebView | Alt. Ego verdict vs iOS 15.0 |
|---|---|---|---|---|---|---|
| Container queries (size), `@container` | 105 | 110 | 16 | 16 | 105 | ships with fallback: media queries as base, `@supports (container-type: inline-size)` enhances |
| Container length units `cqi` `cqb` | 105 | 110 | 16 | 16 | 105 | ships with fallback: `%` / `vw` / `clamp()` declared first |
| Style queries on custom properties `@container style(--x: y)` | 111 | 151 | 18 | 18 | 111 | ships with fallback: `[data-x="y"]` attribute selector. Blocked until 18 as written |
| `:has()` | 105 | 121 | 15.4 | 15.4 | 105 | ships with fallback: `:focus-within`, or JS-toggled class, gated by `@supports selector(:has(a))` |
| `@layer` | 99 | 97 | 15.4 | 15.4 | 99 | blocked until 15.4 for layered production CSS. Unlayered CSS is the 15.0 path (see Gotchas) |
| `@scope` | 118 | 146 | 26.4 | 26.4 | 118 | blocked until 26.4. Use a class prefix (BEM) |
| CSS nesting | 120 | 117 | 17.2 | 17.2 | 120 | ships with fallback: flatten at authoring time. Nested rules are dropped silently on 15.0 |
| `color-mix()` | 111 | 113 | 16.2 | 16.2 | 111 | ships with fallback: precomputed colour first, `color-mix()` in an `@supports` override |
| `oklch()` / `oklab()` | 111 | 113 | 15.4 | 15.4 | 111 | ships with fallback: hex declared before the `oklch()` line |
| Relative color syntax `oklch(from x l c h)` | 122 | 128 | 18 | 18 | 122 | ships with fallback: static token block, `@supports` override |
| Relative color for `oklab()` / `lab()` | 122 / 119 | 128 | 16.4 | 16.4 | 122 / 119 | blocked until 16.4. Not a 15.0 path |
| `light-dark()` | 123 | 120 | 17.5 | 17.5 | 123 | ships with fallback: `prefers-color-scheme` or `[data-theme]` custom properties. Moot for dark-only Alt. Ego |
| `color-scheme` | 81 | 96 | 13 | 13 | 81 | ships as-is |
| `text-wrap: balance` | 114 | 121 | 17.5 | 17.5 | 114 | ships as-is (unknown value ignored, text wraps normally) |
| `text-wrap: pretty` | 117 | none | 26 | 26 | 117 | ships as-is (cosmetic) |
| Subgrid (`grid-template-columns: subgrid`) | 117 | 71 | 16 | 16 | 117 | ships with fallback: `repeat()` with shared fixed tracks or `display: contents`-free duplication |
| Dynamic viewport units `dvh` `svh` `lvh` (also `dvw`/`dvi`) | 108 | 101 | 15.4 | 15.4 | 108 | ships with fallback: `100vh` line first, `100dvh` second |
| `env(safe-area-inset-*)` | 69 | 65 | 11.1 | 11.1 | 69 | ships as-is (needs `viewport-fit=cover`, UNVERIFIED, see below) |
| `accent-color` | 93 | 92 | 26.2 for the property; `auto`, `currentColor`, `transparent` values 15.4 | same | 93 | ships as-is (decorative). BCD's two Safari numbers disagree; treat as UNVERIFIED which one gates tinting on 15.x |
| `field-sizing: content` | 123 | 152 | 26.2 | 26.2 | 123 | blocked until 26.2. Fallback: `rows` + a 4-line JS autosize |
| `@font-face size-adjust` | 92 | 92 | 17 | 17 | 92 | ships as-is (descriptor ignored on 15.0; bundled fonts make it moot) |
| `@font-face ascent-override` / `descent-override` / `line-gap-override` | 87 | 89 | preview only | none shipped | 87 | ships as-is (ignored on every iOS). Never rely on it for Alt. Ego |
| `:focus-visible` | 86 | 85 | 15.4 | 15.4 | 86 | ships with fallback: `:focus` ring, then `:focus:not(:focus-visible)` removes it where supported |
| `@media (forced-colors)` | 89 | 89 | 16 | 16 | 89 | ships as-is (query is false on 15.0, rules never apply; same for Android unless a user mode exists, UNVERIFIED) |
| `@media (prefers-contrast)` | 96 | 101 | 14.1 | 14.1 | 96 | ships as-is |
| `@supports selector()` | 83 | 69 | 14.1 | 14.1 | 83 | ships as-is. This is the gate for `:has()` and `:focus-visible` |

Extra rows used below: `@media` range syntax (`width >= 40rem`) C104 / FF102 / S16.4; `@supports` `font-format`/`font-tech` S17; `text-wrap: stable` S17.5; `contrast-color()` C147 / FF146 / S26; `@container` without a name (container-query_optional) C148 / FF149 / S26.4.

**What the table says about the 15.0 floor.** Four features that every modern kit assumes are not in a 15.0 WebView: `:has()`, `@layer`, `:focus-visible` and `dvh` all arrive at 15.4; `color-mix()` at 16.2. That one 15.0 to 15.4 step is the single most valuable floor change (see the ladder).

---

## Container queries

**What:** a component sizes itself by its container, not the viewport. `container-type: inline-size` on the parent, `@container (min-width: 28rem)` on the child. Size queries and `cqi`/`cqb` units ship together (BCD `container_query_length_units`: C105 / FF110 / S16).

**Libraries:** shadcn's Card header is a container-query grid (shadcn.md, Card recipe). Tailwind v4 exposes it as `@container` / `@md:` variants. Use it for anything that renders in more than one slot: a stat tile in a sidebar and in a full-width grid.

```css
.tile-wrap { container: tile / inline-size; }
.tile      { display: grid; gap: .5rem; padding: clamp(.75rem, 4cqi, 1.5rem); }
@container tile (min-width: 22rem) { .tile { grid-template-columns: auto 1fr; } }
```

`cqi` is 1% of the container's inline size; `cqb` the block size (block needs `container-type: size`, which forbids content-sized height; avoid it).

**Style queries.** `@container style(--density: compact)` queries a custom property on the container. Custom-property style queries are Chrome 111, Firefox 151, Safari 18 (BCD `style_queries_for_custom_properties`); the range form `style(--n > 3)` is Chrome 142 / Firefox 151 / Safari none. Style queries of non-custom properties are not in the table; UNVERIFIED.

**WebKit gotchas.** A container cannot query itself, only descendants. `container-type: inline-size` applies size containment on the inline axis, so the container needs a width from its parent (a shrink-wrapped flex child collapses). UNVERIFIED (not fetched): older WebKit bugs with container units inside pseudo-elements.

**iOS 15 fallback.** Write the mobile single-column layout as the base. Wrap the enhancement:

```css
.tile { display: grid; }                                  /* base: works on 15.0 */
@supports (container-type: inline-size) {
  .tile-wrap { container: tile / inline-size; }
  @container tile (min-width: 22rem) { .tile { grid-template-columns: auto 1fr; } }
}
```

Alt. Ego is a phone-first single column with a handful of breakpoints, so the real cost of no container queries is small.

## `:has()`

**What:** a parent selector. C105 / FF121 / S15.4.

**Libraries:** coss/Origin UI draws the field's focus ring from the parent: `has-focus-visible:border-ring has-focus-visible:ring-[3px]` (origin-ui.md); the timeline trick colours a separator when the next item is complete, `has-[+[data-completed]]` (origin-ui.md). HeroUI and shadcn use it for label/checkbox groupings.

```css
.field:has(:focus-visible) { border-color: var(--ring); box-shadow: 0 0 0 3px color-mix(in oklch, var(--ring) 40%, transparent); }
.field:has([aria-invalid="true"]) { border-color: var(--danger); }
.field:has(:disabled) { opacity: .64; }
```

**WebKit gotchas.** Cost grows with how far up the tree the subject sits; keep `:has()` anchored to a specific small element (`.field:has(...)`), never `body:has(...)` or `*:has(...)`. A `:has()` selector in a list with an unsupported selector invalidates the whole rule on old engines (use `:is()`/separate rules sparingly, one selector per rule for fallbacks). Performance claims beyond that: UNVERIFIED.

**iOS 15 fallback.** On 15.0 to 15.3 the rule is invalid and dropped. Provide the equivalent without `:has()` first:

```css
.field:focus-within { border-color: var(--ring); }           /* 15.0: any focus, includes mouse; acceptable on touch */
@supports selector(:has(a)) {
  .field:focus-within { border-color: var(--line); }         /* undo broad rule */
  .field:has(:focus-visible) { border-color: var(--ring); }
}
```

Or toggle `.is-focus` on focusin/focusout, as `origin-ui.md` recommends.

## Cascade layers `@layer`

**What:** explicit precedence between groups of rules independent of specificity. `@layer reset, tokens, components, utilities;`. C99 / FF97 / S15.4.

**Libraries:** HeroUI v3 declares `@layer theme, base, components, utilities;` and puts overrides in `@layer components` (heroui.md). shadcn's CSS uses `@layer base` (shadcn.md), and its Tailwind v4 upgrade note says to move `:root`/`.dark` out of `@layer base`. Tailwind v4 is built on layers.

**The 15.0 trap.** An engine without `@layer` does not treat the content as unlayered; it drops the entire `@layer name { ... }` block. On iOS 15.0 to 15.3 a layered stylesheet renders as unstyled HTML. Three ways out: (1) do not use block `@layer` in Alt. Ego CSS until the floor is 15.4; (2) flatten at build (UNVERIFIED: a PostCSS cascade-layers plugin exists but was not fetched or tested); (3) keep layers only in the Next.js surfaces (Auctus portal, PropSignal), which run in evergreen browsers. Alt. Ego's no-bundler vanilla CSS should use low-specificity class selectors and source order.

Unlayered styles beat layered styles of any specificity, which is why a layered kit can be overridden by plain CSS.

## `@scope`

**What:** style a subtree with a donut: `@scope (.card) to (.card .nested) { ... }`. C118 / FF146 / S26.4 (and `@scope` inside nesting S26.2).

**Libraries:** none of the studied kits depend on it yet. UNVERIFIED which libraries ship it.

**Verdict:** blocked until iOS 26.4. Do not use in Alt. Ego. Use a class prefix. Fine in an internal desktop cockpit built for Chromium only.

## CSS nesting

**What:** `.card { & .title { ... } &:hover { ... } }`. C120 / FF117 / S17.2 per BCD (the `css.selectors.nesting` row). Whether Safari 16.5 to 17.1 accepts a restricted form: UNVERIFIED (BCD sub-rows for the earlier relaxed/strict parser were not fetched).

**Libraries:** which studied kits ship nested source: UNVERIFIED (not checked).

**Gotcha.** Unsupported nesting drops the inner rules silently while the outer declarations survive, producing a half-styled component, not an error. **iOS 15 fallback:** flatten. Keep nesting out of Alt. Ego shipping CSS until the floor is 17.2, or run a build-time flatten.

## `color-mix()`, OKLCH, OKLab

**What:** `oklch(L C H / a)` is a perceptually even colour space: equal L steps look equal in lightness, so a ladder of surfaces and a hover shift of +0.06 L work across hues. `color-mix(in oklch, A 40%, B)` interpolates in that space. `oklch()`/`oklab()` C111 / FF113 / S15.4. `color-mix()` C111 / FF113 / S16.2.

**Libraries:**
- shadcn v4 stores every token as `oklch(...)` and derives states with `color-mix(in oklch, var(--primary) 90%, transparent)` (shadcn.md recipes: hover = 90% primary, outline hover = 50% input, ghost hover = 50% accent).
- HeroUI v3 tokens are `oklch(...)` (heroui.md token table).
- coss/Origin UI uses `color-mix(in srgb, var(--color-neutral-950) 95%, var(--color-white))` for dark surfaces (origin-ui.md).
- Linear's shipped CSS uses `color-mix(in lch, var(--color-brand-bg), black 10%)` and the three-input theme generator emits OKLCH (linear.md).

**Gotchas.** Mixing with `transparent` in `oklch` is premultiplied, so `color-mix(in oklch, red 50%, transparent)` is red at 50% alpha, which is the intent. In `srgb` mixing a dark colour with white drifts in hue less visibly but is not perceptually even; pick one space and keep it. High-chroma OKLCH values can fall outside sRGB; the browser gamut-maps, so two near values can render identical. Check chroma against the display. `hue` interpolation for `oklch` takes the shorter arc by default; mixing two different hues can sweep through a third colour.

**iOS 15 fallback.**
1. Declare a hex first; the browser drops an `oklch()` line it cannot parse and keeps the hex.
2. For `color-mix`, gate with `@supports (color: color-mix(in oklch, red, blue))` and place the precomputed colour in the base rule.

```css
.btn:hover { background: #b58dff; }   /* static hover, works on 15.0 */
@supports (color: color-mix(in oklch, red, blue)) {   /* placed after, so it overrides */
  .btn:hover { background: color-mix(in oklch, var(--w-accent) 90%, white); }
}
```

## Relative color syntax

**What:** derive a colour from another: `oklch(from var(--w-accent) calc(l + 0.06) c h)`, `oklch(from var(--w-accent) l c h / 0.5)`. Channels `l c h` are keywords inside the function. `oklch` relative: C122 / FF128 / S18. `rgb`/`hsl`/`hwb` relative: C122 to 125 / FF128 / S18. `lab`/`oklab` relative: S16.4. `from currentcolor`: C131 / FF133 / S18.

**Why it matters:** one input colour becomes a whole state set with no preprocessor and no JS. It replaces the `generateTheme()` JS function in `linear.md` for the common case, and replaces per-state hex tables in shadcn-style kits.

**Gotchas.** Channel keywords are numbers (L is 0 to 1 in `oklch`), so `calc()` mixes are plain arithmetic. `oklch` clamps L to [0, 1], which makes the contrast-flip trick work (see recipe). A relative colour whose origin is a `var()` that is itself unresolved makes the declaration invalid at computed-value time (it falls back to the inherited or initial value, not to an earlier declaration). That is why the `@supports` gate, not cascade fallback, is the safe pattern for an `--w-accent` chain.

**iOS 15 fallback:** `@supports (color: oklch(from red l c h))` selects the live engine; the base block has precomputed hex per world.

## `light-dark()` and `color-scheme`

**What:** `color-scheme: light dark` tells the UA to style scrollbars and form controls for both; `light-dark(a, b)` picks by the used scheme. `light-dark()` C123 / FF120 / S17.5; `color-scheme` C81 / FF96 / S13 (`only` keyword C98).

**Libraries:** modern kits that dropped the `.dark` class lean on it. shadcn still ships separate `:root` and `.dark` blocks (shadcn.md); Linear's generator inverts via direction (linear.md).

**Gotchas.** `light-dark()` only takes colours (images from C150 / FF150 / S27). It requires `color-scheme` to be set or inherited, otherwise it resolves as light. Setting `color-scheme: dark` on `:root` also fixes the white flash and dark native scrollbars in a WebView, and is safe on 15.0 (S13). A `[data-theme]` attribute override needs `color-scheme` set from it too.

**iOS 15 fallback:** `:root{ --text: #111 } @media (prefers-color-scheme: dark){ :root{ --text: #f5f4fa } }` (`prefers-color-scheme` S12.1), or set tokens from `[data-theme]`. Alt. Ego is dark-only: set `color-scheme: dark` and skip `light-dark()`.

## `text-wrap: balance | pretty`

**What:** `balance` evens out line lengths in short blocks (headings). `pretty` avoids a one-word last line (orphan control). `balance` C114 / FF121 / S17.5; `pretty` C117 / FF none / S26; `stable` S17.5 (BCD).

**Libraries:** Tailwind ships `text-balance` / `text-pretty`; marketing pages set `h1,h2,h3 { text-wrap: balance }`. Chromium limits balance to a few lines (the exact line limit: UNVERIFIED, not fetched).

**iOS 15 fallback:** none needed. Unknown value is ignored; text wraps greedily. Keep a `max-inline-size: 22ch` on hero headings if a ragged break would look bad, and test at 375px.

## Subgrid

**What:** a grid item's own grid reuses the parent's tracks, so card contents line up across a row: `grid-template-rows: subgrid; grid-row: span 3`. C117 / FF71 / S16.

**Libraries:** card grids where title/body/CTA must align across cards (pricing tables, Tremor-style KPI rows). UNVERIFIED which studied kit ships it.

**Gotcha.** The child's `gap` can be overridden; row spans must be declared on the child. **iOS 15 fallback:** give each card a fixed `grid-template-rows` (e.g. `auto 1fr auto`) and let the card stretch; alignment is by structure, not shared tracks.

## Dynamic viewport units: `dvh` `svh` `lvh`

**What:** `svh` = viewport with browser chrome showing; `lvh` = chrome hidden; `dvh` follows the live state. C108 / FF101 / S15.4. In BCD this is `viewport_percentage_units_dynamic|large|small`; the logical `vi`/`vb` units share the same versions.

```css
.screen { min-height: 100vh; min-height: 100dvh; }   /* vh first for 15.0, dvh overrides where supported */
```

**WebKit gotcha.** In a Capacitor WKWebView there is no Safari toolbar, so `100vh` is usually correct on iOS; the `vh` problem is a mobile-browser problem. Anything pinned to the bottom must still respect the keyboard and safe-area inset (see `webview-ui` skill). `dvh` re-lays out on toolbar movement; avoid it for large animating blocks.

## `env(safe-area-inset-*)` and `viewport-fit=cover`

**What:** `env(safe-area-inset-top|right|bottom|left)` reports notch and home-indicator insets. C69 / FF65 / S11.1 (BCD `css.types.env.safe-area-inset-*`).

```css
.tabbar { padding-bottom: calc(.5rem + env(safe-area-inset-bottom, 0px)); }
```

`viewport-fit=cover` on `<meta name="viewport">` is what makes the page extend under the notch and gives `env()` nonzero values on iOS. That is an HTML meta, not a CSS feature in BCD; its engine version was not fetched: UNVERIFIED. With Capacitor 8.4.1 the WebView may also be configured natively, so verify on a device (the `webview-ui` skill's rule: desktop cannot falsify mobile). Android: insets read 0px on WebView < 140 (CONTRACT). `env()` also has `keyboard-inset-*` (Chrome 94 only; Safari none), so do not use it for keyboard avoidance.

## `accent-color`

**What:** tints native checkboxes, radios, range, progress. C93 / FF92. For Safari the BCD property row says 26.2 while the `auto`/`currentColor`/`transparent` rows say 15.4; I cannot tell from BCD alone which version tints controls. Treat as UNVERIFIED for 15.x and test on a device.

**Libraries:** which kits use it: UNVERIFIED (not read). **Fallback:** appearance-reset custom controls (shadcn/coss style) when brand-exact colour matters; otherwise ship it as a progressive enhancement.

## `field-sizing: content`

**What:** `textarea`/`input` grow to fit text without JS. C123 / FF152 / S26.2.

**Libraries:** chat inputs and comment boxes in modern kits. **Verdict:** blocked until iOS 26.2. **Fallback for 15.0:** `rows="1"` plus a small input handler setting `style.height = 'auto'; style.height = scrollHeight + 'px'`, gated by `@supports not (field-sizing: content)`. On iOS keep the input at 16px or Safari zooms on focus (shadcn.md notes 16px inputs).

## `@font-face` `size-adjust` and metric overrides

**What:** reduce font-swap layout shift by scaling and re-metricking a fallback face so it occupies the same box as the web font.

```css
@font-face { font-family: "Fraunces Fallback"; src: local("Georgia"); size-adjust: 104%; ascent-override: 92%; descent-override: 24%; line-gap-override: 0%; }
h1, h2, .display { font-family: "Fraunces", "Fraunces Fallback", serif; }
```

The numbers above are placeholders for the shape, not measured values for Fraunces (Alt. Ego's display face; Michroma is brand-only); compute them from the real font file. Support: `size-adjust` C92 / FF92 / S17; `ascent-override`, `descent-override`, `line-gap-override` C87 / FF89 / Safari "preview" only.

**For Alt. Ego this is nearly moot.** The app is a Capacitor bundle with fonts shipped locally and no network, so there is no swap, no FOUT. Use `font-display: block` or `swap` with a bundled WOFF2 (WOFF2 iOS 10+). The technique earns its keep on Next.js and the Auctus static site, where Chrome and Firefox honour it and Safari does not (so Safari still shifts).

## `:focus-visible`

**What:** focus ring only when the UA thinks it helps (keyboard, not mouse tap). C86 / FF85 / S15.4.

**Libraries:** every kit; shadcn rings at `ring-[3px] ring-ring/50` on `focus-visible` (shadcn.md); coss draws it via `:has(:focus-visible)` (origin-ui.md).

**15.0 fallback (the safe pattern):**

```css
:focus { outline: 2px solid var(--ring); outline-offset: 2px; }          /* 15.0 shows it always */
:focus:not(:focus-visible) { outline: none; }                             /* dropped on 15.0, applied where supported */
```

Do not write `:focus-visible` as the only selector on a rule that carries the ring, or 15.0 to 15.3 shows no ring at all (an a11y failure). Keep the ring in `outline`, not just `box-shadow`, because `box-shadow` is removed in forced-colors mode.

## `forced-colors` and `prefers-contrast`

**What:** `@media (forced-colors: active)` fires when the OS replaces author colours (Windows High Contrast); `prefers-contrast: more | less | custom` reflects a user setting. `forced-colors` C89 / FF89 / S16; `prefers-contrast` C96 / FF101 / S14.1.

**Gotchas.** In forced colors, `box-shadow` and background images vanish and colours become system colours (`CanvasText`, `Highlight`, `ButtonText`). A component that expresses state only through a shadow or background tint becomes invisible. Give every interactive element a real `border` or `outline` that survives (transparent borders turn visible in forced-colors, a common trick). For `prefers-contrast: more`, raise border opacity and drop `text-muted`.

```css
@media (forced-colors: active) {
  .btn, .field { border: 1px solid ButtonText; }
  :focus-visible { outline: 2px solid Highlight; }
  .chip[aria-selected="true"] { outline: 2px solid Highlight; }
}
@media (prefers-contrast: more) { :root { --line: oklch(1 0 0 / .4); --text-muted: var(--text); } }
```

iOS has no forced-colors mode as far as I know (UNVERIFIED); the rules are inert there but cost nothing.

## `@supports selector()`

**What:** feature-detect a selector: `@supports selector(:has(a))`, `@supports selector(:focus-visible)`. C83 / FF69 / S14.1, so it works on iOS 15.0 and is the gate for the selector features above. Note it detects parsing, not correctness; BCD `supports.at-rule` form (`@supports at-rule(@scope)`) is C148 / FF157 / Safari preview, so do not use it to gate `@scope` on iOS.

---

## Theme engine in 30 lines

One input `--w-accent`, one hue per world (Astra / Higher-Self / Brotherhood). The live path derives the full token set with relative color syntax and `color-mix()`; the fallback block is a precomputed static set for engines without relative color syntax (iOS < 18, which includes the whole 15.0 floor). The fallback hex values were computed with a small OKLCH-to-sRGB script this session (violet L .68 C .19 H 295; cyan .78 .13 210; gold .82 .15 85), not guessed. The live block has not been executed in a browser here: JARVIS runs the harness.

```css
:root{color-scheme:dark;--w-accent:oklch(.68 .19 295)}
/* 1. STATIC FALLBACK (iOS 15.0 to 17.x, anything without relative color): violet world */
:root{--bg:#09080f;--s1:#121018;--s2:#1b1921;--s3:#24222c;--line:rgb(239 237 245/.10);
  --text:#f5f4fa;--muted:#aba9b6;--accent:#a37aff;--accent-hover:#b58dff;--accent-active:#9167ea;
  --accent-off:#443865;--accent-fg:#000;--ring:#cbb1ff;--sel:rgb(163 122 255/.22)}
[data-world=astra]{--w-accent:oklch(.78 .13 210);--bg:#030b0c;--s1:#0a1315;--s2:#121d1f;--s3:#1a2629;
  --line:rgb(231 240 242/.10);--text:#eff7f8;--muted:#9dafb2;--accent:#22cde5;--accent-hover:#44e1f9;
  --accent-active:#00bad1;--accent-off:#29575f;--ring:#13dcf6;--sel:rgb(34 205 229/.22)}
[data-world=brotherhood]{--w-accent:oklch(.82 .15 85);--bg:#0c0904;--s1:#15110a;--s2:#1e1a12;--s3:#28231b;
  --line:rgb(241 238 231/.10);--text:#f8f5ef;--muted:#b1aa9d;--accent:#f0bb3b;--accent-hover:#ffcf53;
  --accent-active:#dca81c;--accent-off:#65532d;--ring:#eebc4a;--sel:rgb(240 187 59/.22)}
/* 2. LIVE ENGINE (Safari 18+, Chrome 122+, Firefox 128+): everything derives from --w-accent */
@supports (color:oklch(from red l c h)){:root,[data-world]{
  --bg:oklch(from var(--w-accent) .14 .015 h);  --s1:oklch(from var(--w-accent) .18 .015 h);
  --s2:oklch(from var(--w-accent) .22 .016 h);  --s3:oklch(from var(--w-accent) .26 .017 h);
  --line:oklch(from var(--w-accent) .95 .01 h/.10);
  --text:oklch(from var(--w-accent) .97 .008 h); --muted:oklch(from var(--w-accent) .74 .02 h);
  --accent:var(--w-accent);
  --accent-hover:oklch(from var(--w-accent) calc(l + .06) c h);
  --accent-active:oklch(from var(--w-accent) calc(l - .06) c h);
  --accent-off:oklch(from var(--w-accent) calc(l * .55) calc(c * .4) h);
  --accent-fg:oklch(from var(--w-accent) clamp(0, (.65 - l) * 1000, 1) 0 h);  /* flips black/white at L .65 */
  --ring:oklch(from var(--w-accent) .82 .14 h);
  --sel:color-mix(in oklch,var(--w-accent) 22%,transparent)}}
/* 3. COMPONENTS read tokens only; one focus rule, forced-colors safe */
.btn{background:var(--accent);color:var(--accent-fg);border:1px solid transparent;min-block-size:48px}
.btn:hover{background:var(--accent-hover)}.btn:active{background:var(--accent-active)}
.btn:disabled{background:var(--accent-off);color:var(--muted)}
:focus{outline:2px solid var(--ring);outline-offset:2px}:focus:not(:focus-visible){outline:none}
::selection{background:var(--sel)}
@media (forced-colors:active){.btn{border-color:ButtonText}:focus{outline-color:Highlight}}
@media (prefers-contrast:more){:root{--line:rgb(255 255 255/.4);--muted:var(--text)}}
```

Notes on the recipe:
- Surface ladder is four L steps (.14, .18, .22, .26) at near-zero chroma tinted by the accent hue, matching the 0.155 to 0.222 style ladder in `linear.md` and the neutral-950-plus-lift in `origin-ui.md`.
- Hover/active use +/- 0.06 L; the state set is the same idea as shadcn's 90%/80% `color-mix` hover (shadcn.md) but needs no mix partner.
- For a light variant (internal tools), set `color-scheme: light dark` and write `--text: light-dark(oklch(.2 .01 295), oklch(.97 .008 295))`. Needs Safari 17.5; fallback via `prefers-color-scheme`.
- To add a fourth world, add one `--w-accent` line; the static fallback needs one more precomputed block (rerun the OKLCH-to-hex conversion). That is the real cost of supporting iOS < 18.
- Gamut: the cyan ring `#13dcf6` was clipped to sRGB by my converter; on Display P3 devices the live engine will render a slightly more saturated colour than the fallback.
- If you want WCAG contrast guaranteed instead of the L-threshold trick, `contrast-color()` is C147 / FF146 / S26 (BCD); too new for the floor.

## What raising the iOS floor buys (CSS)

Safari and iOS numbers are the same; features per BCD above.

| Floor | CSS unlocked | Fallback code you can delete |
|---|---|---|
| 15.0 (today) | `color-scheme`, `@supports selector()`, `prefers-contrast`, `env()`, `accent-color` values, `color()`/`lab()`/`lch()` | nothing |
| **15.4** | `:has()`, `@layer`, `:focus-visible`, `oklch()`/`oklab()`, `dvh`/`svh`/`lvh`, `vi`/`vb`, `ic` | `:focus-within` shim, `:focus:not(:focus-visible)` pair, hex-before-oklch, `vh` pairs, no-layer discipline. Biggest single step. |
| 16.0 | container queries + `cqi`/`cqb`, subgrid, `forced-colors` | media-query-only layouts, fixed-row cards |
| 16.2 | `color-mix()`, `oklab/oklch` mixed-type params | precomputed hover/border hexes |
| 16.4 | relative color for `lab()`/`oklab()`, `lh`/`rlh`, `@media` range syntax (`width >= 40rem`) and `or` syntax | |
| 17.0 to 17.2 | `size-adjust` (17), native CSS nesting (17.2) | flattened selectors |
| 17.4 to 17.5 | `text-wrap` (17.4), `balance`/`stable` (17.5), `light-dark()` (17.5) | `prefers-color-scheme` token pairs |
| 18 | relative color for `oklch`/`rgb`/`hsl`, style queries on custom properties, `from currentcolor` | the whole static theme fallback block |
| 26 | `text-wrap: pretty`, `contrast-color()`, `accent-color` (property), `field-sizing` (26.2), `@scope` (26.4), unnamed `@container` (26.4) | JS textarea autosize, BEM prefixes |

Recommendation: the 15.0 to 15.4 step costs the fewest users and removes the most fallback code. The 18 step is where the theme engine stops needing a static block. Whether to raise the floor is an adoption-data question this file cannot answer (iOS version share of Alt. Ego users: UNVERIFIED, no data).

## Gotchas

1. **`@layer` blocks vanish on 15.0 to 15.3.** The engine does not understand the at-rule and drops everything inside. Do not wrap Alt. Ego CSS in layers.
2. **Unsupported nesting drops inner rules silently** (outer declarations survive). Half-styled components, no console error.
3. **Declaration-level fallback works only for parse-time failures.** `background:#a37aff; background:oklch(...)` is safe (second line is invalid on old engines and dropped). A `var()` that resolves to an unsupported value is only caught at computed-value time and falls to `initial`/inherited. Always gate var-driven derivations with `@supports`.
4. **`@supports (color: oklch(from red l c h))` is the relative-color gate**; a plain `@supports (color: oklch(0 0 0))` passes on 15.4 to 17.x and would enable a broken block.
5. **`:focus-visible` alone loses the ring on 15.0 to 15.3.** Use the `:focus` then `:not(:focus-visible)` pair.
6. **`box-shadow` rings disappear in forced-colors.** Pair with `outline`.
7. **16px inputs.** Smaller font on an iOS input triggers a focus zoom (also noted in shadcn.md).
8. **Desktop cannot falsify mobile.** Container, dvh and safe-area behavior must be checked in a WKWebView; BCD says whether the engine parses the feature, not whether it behaves.
9. **BCD gaps.** `safari_ios` and `webview_android` are mirrored, `accent-color` has contradicting Safari rows, and Safari font metric overrides are "preview". When a number matters, test on a device.

## Use / don't use per surface

| Surface | Use | Don't |
|---|---|---|
| **Alt. Ego production (iOS 15.0 floor)** | `color-scheme`, `@supports selector()`, `env()`, hex-then-oklch, `:focus`/`:not(:focus-visible)` pair, `text-wrap: balance` as free enhancement, `vh` then `dvh`, static theme block + `@supports` live engine, `forced-colors`/`prefers-contrast` blocks | `@layer`, native nesting, `:has()` without the `:focus-within` fallback, `light-dark()`, `@scope`, `field-sizing`, style queries, reliance on `ascent-override` |
| **Next.js production** (Auctus portal, PropSignal, Wall Street OS) | `@layer` (Tailwind v4 uses it), OKLCH tokens, `color-mix`, `:has()`, container queries, `text-wrap`, `light-dark()` where evergreen browsers are the target | `@scope` until Safari 26.4 reach is confirmed; anything past Safari 17 without checking the audience |
| **Prototypes** (React + TS + Tailwind v4 + Motion) | everything in the table; treat as evergreen | shipping a prototype's CSS to Alt. Ego unchanged |
| **Internal one-file tools / cockpits** | everything (Chromium); `@scope`, style queries, `field-sizing`, relative colour, `light-dark()` | |
| **Marketing** (Auctus static site) | `text-wrap`, `size-adjust` + metric overrides for font fallback, container queries, `dvh`, OKLCH gradients | `@layer` is fine; `@scope` skip until Safari 26.4 share is known |

## Sources

All fetched 2026-10-18 from `https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/`:
- `at-rules/container.json`, `at-rules/layer.json`, `at-rules/scope.json`, `at-rules/font-face.json`, `at-rules/media.json`, `at-rules/supports.json`
- `selectors/has.json`, `selectors/nesting.json`, `selectors/focus-visible.json`
- `types/color.json` (color-mix, oklch, oklab, relative syntax, light-dark, contrast-color), `types/length.json` (container and dynamic viewport units), `types/env.json`
- `properties/text-wrap.json`, `properties/text-wrap-style.json`, `properties/grid-template-columns.json` (subgrid), `properties/accent-color.json`, `properties/field-sizing.json`, `properties/color-scheme.json`

Internal references cited: `shadcn.md`, `heroui.md`, `origin-ui.md`, `linear.md`, `open-props.md`, `pico.md` (filenames only; `open-props.md`, `carbon.md`, `pico.md` were grepped, not read in full; no specific claim about them was verified beyond the pico.md/open-props.md mentions above, which are UNVERIFIED).
