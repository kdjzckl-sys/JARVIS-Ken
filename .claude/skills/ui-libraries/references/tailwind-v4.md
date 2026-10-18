# Tailwind CSS v4 (token and styling engine)

> Verified 2026-10-18 · `tailwindcss` 4.3.3 (npm registry; docs header v4.3) · MIT · status: the styling layer under shadcn, HeroUI, Konsta and daisyUI. **Core browser floor is Safari 16.4 / Chrome 111 / Firefox 128, so its OUTPUT cannot ship in Alt. Ego (iOS 15.0). Its token IDEAS can.**

## What it is

Not a component library. A build step that scans source files as plain text, generates utilities, and emits CSS. In v4 the configuration lives in CSS (`@theme`) instead of `tailwind.config.js`, and every theme value becomes a real CSS custom property on `:root` (only the ones used, unless `static`). That second fact is why it doubles as a token engine: the tokens exist at runtime, so inline styles, Motion, charts and plain CSS can all read `var(--color-...)`.

Facts that matter (all from the v4 blog/docs fetched this session):

- Default palette is **OKLCH** (moved from rgb).
- Spacing is one variable: `--spacing: 0.25rem`; `mt-8` = `calc(var(--spacing) * 8)`, and `w-17`, `pr-29` work with no config. Change `--spacing` and every spacing and sizing utility rescales.
- Output is organized with native layers: `@layer theme, base, components, utilities;`.
- Opacity modifiers compile to `color-mix()`: `bg-blue-500/50` becomes `color-mix(in oklab, var(--color-blue-500) 50%, transparent)`.
- Gradients register `@property --tw-gradient-from { syntax: "<color>"; inherits: false; initial-value: #0000 }`.
- Container queries are built in (`@container`, `@sm:`, `@min-md:@max-xl:`), no plugin.
- `starting:` variant exposes `@starting-style` (enter transitions with no JS).

## Setup

**Next.js App Router** (docs, framework guide):

```bash
npm install tailwindcss @tailwindcss/postcss postcss
```

```js
// postcss.config.mjs
const config = { plugins: { "@tailwindcss/postcss": {} } };
export default config;
```

```css
/* app/globals.css */
@import "tailwindcss";
```

Import `globals.css` in `app/layout.tsx`. Classes are found automatically: every file under the cwd except `.gitignore`d paths, `node_modules`, binaries, CSS files and lockfiles. A monorepo or a library in `node_modules` needs `@source "../node_modules/@acmecorp/ui-lib";`; `@import "tailwindcss" source("../src");` sets the base; `@source not "../src/legacy";` excludes; `@source inline("{hover:,}bg-red-{50,{100..900..100},950}");` safelists (replaces the v3 `safelist` option).

Dynamic class names are not detected (`bg-${color}-600`). Map the full string: `{ blue: "bg-blue-600", red: "bg-red-600" }`.

**Static HTML with no Node (standalone CLI).** The CLI docs state a standalone executable exists that runs without Node.js, downloaded from `github.com/tailwindlabs/tailwindcss/releases/latest`. The docs page gives no filenames or download command, and does not document `--minify`: check the release assets and `--help` before scripting it (UNVERIFIED: exact binary names, `--minify`). Documented flow with Node: `npx @tailwindcss/cli -i ./src/input.css -o ./src/output.css --watch`. This is the right fit for a one-file cockpit: one `input.css`, one built `output.css` committed next to the HTML, no `node_modules`.

**Play CDN (`@tailwindcss/browser`).** `<script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>`, custom CSS in `<style type="text/tailwindcss">`. The docs say: "designed for development purposes only, and is not intended for production." It compiles in the browser at load, needs network, and is unpinned (`@4`). Never in a shipped surface and never in a recipe (CONTRACT: no external network). Pin the exact version if you ever use it for a throwaway sketch.

**Back-compat.** `@config "../../tailwind.config.js";` loads a JS config explicitly (no auto-detection in v4). `corePlugins`, `safelist` and `separator` are not supported. `@plugin` loads a JS plugin from CSS. If you need browsers older than the floor, the upgrade guide says stay on v3.4.

## Token system

### Namespaces (what a variable name turns into)

| Define | Creates |
|---|---|
| `--color-*` | `bg-*`, `text-*`, `border-*`, `ring-*`, `fill-*` ... color utilities |
| `--font-*` / `--text-*` / `--font-weight-*` / `--tracking-*` / `--leading-*` | `font-sans`, `text-xl`, `font-bold`, `tracking-wide`, `leading-tight` |
| `--spacing` (single value; `--spacing-*` for named) | `px-4`, `max-h-16`, `size-*`, `gap-*` ... |
| `--radius-*` | `rounded-md` etc. |
| `--shadow-*`, `--inset-shadow-*`, `--drop-shadow-*`, `--blur-*` | shadow and filter utilities |
| `--breakpoint-*` | responsive variants (`3xl:` from `--breakpoint-3xl: 120rem`) |
| `--container-*` | container-query variants `@sm:` and sizes `max-w-md` |
| `--ease-*`, `--animate-*` | `ease-fluid`, `animate-spin`; add `@keyframes` inside `@theme` |
| `--aspect-*`, `--perspective-*`, `--tab-size-*`, `--zoom-*` | matching utilities |

Reset: `--color-*: initial;` drops the default palette (only your colors remain); `--*: initial;` drops the whole default theme.

### The three `@theme` modes (the thing people get wrong)

| Form | Emits variable to `:root` | Utility compiles to | Use when |
|---|---|---|---|
| `@theme { --color-x: oklch(...) }` | only if the utility is used | `var(--color-x)` | the value is a literal |
| `@theme inline { --color-x: var(--x) }` | n/a | the **referenced value** directly: `.bg-x { background: var(--x) }` | the value references another variable, esp. one that changes per scope (`[data-world]`, `.dark`) |
| `@theme static { ... }` | always, all of them | `var(--color-x)` | you read the variable from JS/other CSS and it may never appear in a class |

Why `inline` exists (docs): without it, `--font-sans: var(--font-inter)` is resolved on `:root`, where `--font-inter` may not be set yet, so a child that sets `--font-inter` still gets the fallback. Same trap for per-world accents: if `--color-accent: var(--w-accent)` is declared in plain `@theme` it is resolved at `:root`, and a `[data-world]` on a descendant will not re-tint it. Use `inline`.

### How shadcn maps its tokens (shadcn.md, read this session via grep)

Semantic variables live outside Tailwind: `:root { --background: oklch(1 0 0); --primary: ...; --radius: 0.625rem }` and `.dark { ... }`, kept **out of** `@layer base` in v4. A bridge turns them into utilities: `@theme inline { --color-background: var(--background); --color-primary: var(--primary); ... --radius-sm: calc(var(--radius) * 0.6); --radius-md: calc(var(--radius) * 0.8); --radius-lg: var(--radius); --radius-xl: calc(var(--radius) * 1.4); }` plus `@custom-variant dark (&:where(.dark, .dark *));`. Because the bridge is `inline`, `bg-primary` is literally `background: var(--primary)`, so flipping `.dark` re-resolves it. The radius scale all derives from one `--radius`. That is the architecture to copy: **raw tokens in plain CSS, a thin `@theme inline` alias layer, utilities on top.**

### Worked block: Kenneth's world accents

```css
@import "tailwindcss";

/* 1. Variant: dark via data-theme (docs show this exact selector shape) */
@custom-variant dark (&:where([data-theme=dark], [data-theme=dark] *));
/* 2. Variant per world, so classes like astra:ring-2 work if ever wanted */
@custom-variant world-astra (&:where([data-world=astra], [data-world=astra] *));

/* 3. Raw tokens: plain CSS, NOT inside @theme, NOT inside @layer base */
:root {
  color-scheme: dark;
  --w-accent: #9D7FFF;              /* Astra, ratified default */
  --w-accent-ink: #0B0B12;          /* text ON the accent fill: all three accents are light */
  --bg: oklch(0.14 0.01 285);
  --surface-1: oklch(0.18 0.012 285);
  --surface-2: oklch(0.22 0.014 285);
  --fg: oklch(0.97 0.005 285);
  --fg-muted: oklch(0.72 0.01 285);
  --line: oklch(1 0 0 / 0.10);
  --radius: 0.875rem;
}
[data-world="astra"]       { --w-accent: #9D7FFF; }
[data-world="higher-self"] { --w-accent: #6FE2FF; }
[data-world="brotherhood"] { --w-accent: #E8B84B; }

/* 4. Alias layer: inline, so [data-world] re-tints every utility */
@theme inline {
  --color-background: var(--bg);
  --color-foreground: var(--fg);
  --color-muted-foreground: var(--fg-muted);
  --color-surface: var(--surface-1);
  --color-surface-2: var(--surface-2);
  --color-line: var(--line);
  --color-accent: var(--w-accent);
  --color-accent-foreground: var(--w-accent-ink);
  --radius-sm: calc(var(--radius) * 0.6);
  --radius-md: calc(var(--radius) * 0.8);
  --radius-lg: var(--radius);
  --radius-xl: calc(var(--radius) * 1.4);
}

/* 5. Literal tokens (no references): plain @theme */
@theme {
  --font-display: "Fraunces", ui-serif, Georgia, serif;   /* in-app display (Kenneth 2026-10-18) */
  --font-brand: "Michroma", ui-sans-serif, system-ui, sans-serif;   /* logo / wordmark only */
  --spacing: 0.25rem;               /* default; 12 = 48px, the touch floor */
  --breakpoint-3xl: 120rem;
  --ease-cinematic: cubic-bezier(0.32, 0.72, 0, 1);
  --animate-rise: rise 0.4s var(--ease-cinematic) both;
  @keyframes rise { from { opacity: 0; transform: translateY(6px) } to { opacity: 1; transform: none } }
}

/* 6. Derived states: opacity modifiers already use color-mix; this does the same by hand */
@utility accent-glow {
  box-shadow: 0 0 0 1px color-mix(in oklab, var(--w-accent) 40%, transparent),
              0 8px 32px color-mix(in oklab, var(--w-accent) 18%, transparent);
}
```

Usage: `<main data-world="higher-self" data-theme="dark" class="bg-background text-foreground"><button class="min-h-12 min-w-12 rounded-md bg-accent text-accent-foreground hover:bg-accent/90 focus-visible:outline-2 focus-visible:outline-accent animate-rise">`. `min-h-12` = 12 × `--spacing` = 48px. The `@keyframes` inside `@theme` and the hex values in `--w-accent` are mine; the structure (`inline` alias, `@custom-variant` with `data-theme`, `@keyframes` allowed with `--animate-*`) follows the docs. UNVERIFIED: that `@keyframes` nested inside `@theme` is accepted exactly as written here (the v4 blog shows `--animate-*` in the namespace table; the nesting form was not fetched), run the build once.

## Signature patterns

- **`@utility`** for one-off CSS that must work with variants: `@utility content-auto { content-visibility: auto; }` then `hover:content-auto`. Functional form: `@utility tab-* { tab-size: --value(--tab-size-*); }` (also `--value(integer)`, `--value([integer])`, literals).
- **`@variant`** applies a built-in variant inside hand-written CSS: `.card { @variant dark { background: black } }`.
- **`@custom-variant`** shorthand: `@custom-variant theme-midnight (&:where([data-theme="midnight"] *));`.
- **`@layer components`** for classes a utility can still override (`class="card rounded-none"`); `@layer base` for element defaults.
- **Opacity modifier on any token**, including CSS variables and `currentColor`: `bg-accent/20`.
- **Container queries**: `@container` on the parent, `@sm:grid-cols-3`, `@min-md:@max-xl:hidden`. Component-level responsiveness without viewport coupling.
- **`hover:`** is wrapped in `@media (hover: hover)` in v4, which is what you want on a phone (no sticky hover). Restore v3 with `@custom-variant hover (&:hover);` only if a test needs it.
- **`!` suffix** for important: `flex!`.

## Replicate without the dependency (Alt. Ego, iOS 15.0)

**Why Tailwind's output cannot run on iOS 15.0, from the facts:**

1. Docs state core functionality depends on **Safari 16.4**; the upgrade guide says v4 "depends on features like `@property` and `color-mix()` and won't work in older browsers."
2. BCD (fetched): `@property` = Safari/iOS **16.4**. `color-mix()` = iOS **16.2**. `oklch()` = iOS 15.4. From `platform-css.md` (BCD): `@layer` = iOS **15.4**.
3. Tailwind's generated stylesheet is wrapped in `@layer theme, base, components, utilities`. iOS 15.0 to 15.3 has no `@layer`, so (inference from the BCD row, not a tested run) the layered rules are dropped wholesale: you do not get a degraded Tailwind page, you get most of the stylesheet missing. Even at 15.4 to 16.1, `@property` registrations (gradients, `--tw-*` initial values) and `color-mix()` opacity modifiers are missing. The Tailwind docs do not describe sub-floor behavior (the compatibility page is silent), so treat the exact failure as UNVERIFIED; the direction is not in doubt.
4. Alt. Ego has no bundler, so there is also no place to run a CSS build that targets 15.0 (Lightning CSS can flatten nesting, but not turn `@layer` or `@property` semantics into iOS 15 behaviour). Do not bolt one on.

**What you take instead: the token architecture, not the engine.** Same names, plain custom properties, hex fallbacks before `oklch()`, `@supports` for `color-mix`:

```css
/* alt-ego.css: no @layer, no @property, no @theme */
:root {
  color-scheme: dark;
  --w-accent: #9D7FFF;           /* Astra */
  --w-accent-ink: #0B0B12;
  --w-accent-soft: rgba(157,127,255,.18);   /* precomputed hex/rgba: iOS 15.0 path */
  --bg: #0d0b14;  --surface-1: #15121f;  --surface-2: #1d1929;
  --fg: #f5f4fa;  --fg-muted: #b3adc4;   --line: rgba(255,255,255,.10);
  --radius: 14px;  --radius-md: 11px;  --radius-sm: 8px;   /* radius * .8, * .6 */
  --space: 4px;                                  /* the --spacing idea */
  --ease-cinematic: cubic-bezier(.32,.72,0,1);
}
[data-world="astra"]       { --w-accent:#9D7FFF; --w-accent-soft:rgba(157,127,255,.18); }
[data-world="higher-self"] { --w-accent:#6FE2FF; --w-accent-soft:rgba(111,226,255,.18); }
[data-world="brotherhood"] { --w-accent:#E8B84B; --w-accent-soft:rgba(232,184,75,.18); }

body { background: var(--bg); color: var(--fg); }
.btn { min-height: calc(var(--space) * 12); min-width: calc(var(--space) * 12);   /* 48px */
       border-radius: var(--radius-md); background: var(--w-accent); color: var(--w-accent-ink);
       transition: background-color .15s var(--ease-cinematic); }
.btn:focus-visible { outline: 2px solid var(--w-accent); outline-offset: 2px; }  /* :focus-visible is 15.4: also add .btn:focus fallback */
@supports (color: color-mix(in oklab, red, blue)) {        /* iOS 16.2+ */
  .btn:hover { background: color-mix(in oklab, var(--w-accent) 90%, transparent); }
}
@media (prefers-reduced-motion: reduce) { .btn { transition: none; } }
```

Notes: `calc(var(--space) * 12)` is the `--spacing` multiplier idea and works on 15.0 (`calc()` with custom properties is old). Per-world `-soft` colors are precomputed because `color-mix`/relative color are not on 15.0 (see `platform-css.md` fallback ladder). Dark-only, so skip `dark:` entirely. `:focus-visible` is iOS 15.4 per `platform-css.md`: on 15.0 to 15.3 the rule is dropped, so pair it with a plain `:focus` ring.

**Hybrid that does work:** use Tailwind only on surfaces with a floor at 16.4+ (Next.js web), and generate Alt. Ego's token file from the same source of truth (a small script that reads the `:root` block above and writes hex). Not built; UNVERIFIED as a workflow.

## Gotchas

- **v3 to v4 defaults that bite** (upgrade guide, fetched): `border-*`/`divide-*` default to `currentColor` (was `gray-200`); `ring` is 1px and `currentColor` (was 3px blue-500), so `ring` becomes `ring-3` and add a color; renames `shadow-sm` to `shadow-xs`, `shadow` to `shadow-sm`, same shift for `blur`, `drop-shadow`, `backdrop-blur`, `rounded`; `outline-none` to `outline-hidden`; `bg-opacity-*`, `text-opacity-*` etc. removed (use `bg-black/50`); `flex-shrink-*` to `shrink-*`, `flex-grow-*` to `grow-*`, `overflow-ellipsis` to `text-ellipsis`.
- **`!` goes at the end** (`flex!`); variants stack **left to right** (`*:first:pt-0`, not `first:*:pt-0`); `space-x/y-*` selector changed to `> :not(:last-child)` with margin-bottom, so prefer `gap`.
- **`hover:` only on hover-capable devices.** On a touch-only WebView, `hover:` styles never apply. This is correct, but it surprises people porting v3 screens.
- **`container` lost `center` and `padding`**: define `@utility container { margin-inline: auto; padding-inline: 2rem; }`.
- **Tokens that reference variables need `@theme inline`** or they resolve at `:root` and ignore scoped overrides (the `[data-world]` case above).
- **Unused theme variables are not emitted** unless `@theme static`. If JS or a chart reads `var(--color-accent)` and no class uses it, it is undefined. Use `static`.
- **shadcn trap:** do not wrap `:root`/`.dark` in `@layer base` in v4, and drop `hsl(var(--x))` wrappers (shadcn.md).
- **Content scan is plain text**: class strings built by concatenation vanish; third-party class strings in `node_modules` need `@source`.
- **Safari floor is a hard line, not a degradation curve.** Safari/iOS 16.4 is what the docs name; anything under it is "won't work."
- **CSS files are not scanned** for classes (default exclusion); put `@apply`-able or safelisted classes through `@source`/`@source inline()`.
- **Ring colors on dark**: `ring` default is `currentColor`; set `ring-accent` explicitly or focus rings pick up text color.

## Use / don't use (per surface)

| Surface | Verdict |
|---|---|
| **Alt. Ego production** | **Do not use the output.** Floor iOS 15.0 vs required Safari 16.4 (`@property`), plus `@layer` 15.4 and `color-mix` 16.2. Replicate the token architecture as plain CSS (above). Blocked until floor is at least iOS 16.4. |
| **Next.js production** (Auctus portal, PropSignal, WSO) | **Adopt.** `tailwindcss` + `@tailwindcss/postcss`, shadcn-style `@theme inline` bridge, `@custom-variant dark` on `data-theme`. Check each product's actual browser analytics against Safari 16.4 before shipping. |
| **Prototypes** | Adopt. Tokens first, one dark page. |
| **Internal one-file tools / cockpits** | Adopt via the **standalone CLI** (no Node) when the machine is a modern desktop browser; commit the built CSS beside the HTML. Not the Play CDN (network + dev-only). |
| **Marketing (static Auctus site)** | Adopt with the CLI if the audience is modern; otherwise hand-written CSS. |
| **New Capacitor app (not Alt. Ego)** | Fine if the iOS target is 16.4+; Konsta needs it anyway (see `konsta-ui.md`). Set the deployment target to match. |

## Sources

- https://registry.npmjs.org/tailwindcss/latest (4.3.3, MIT)
- https://tailwindcss.com/docs/compatibility (Safari 16.4 / Chrome 111 / Firefox 128)
- https://tailwindcss.com/docs/upgrade-guide
- https://tailwindcss.com/docs/theme
- https://tailwindcss.com/docs/adding-custom-styles
- https://tailwindcss.com/docs/detecting-classes-in-source-files
- https://tailwindcss.com/docs/dark-mode
- https://tailwindcss.com/docs/installation/play-cdn
- https://tailwindcss.com/docs/installation/tailwind-cli
- https://tailwindcss.com/docs/installation/framework-guides/nextjs
- https://tailwindcss.com/blog/tailwindcss-v4
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/at-rules/property.json
- https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/types/color.json
- Existing references: `shadcn.md`, `platform-css.md` (read via grep, not fully re-read; `@layer` iOS 15.4 comes from there, from BCD)
