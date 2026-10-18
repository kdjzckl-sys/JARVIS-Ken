# HeroUI (formerly NextUI) — packaged React Aria component library with a framework-agnostic CSS layer (`@heroui/styles`)
> Verified 2026-10-16 · `@heroui/react` + `@heroui/styles` 3.2.6 (released 2026-09-17) · Apache-2.0 since v3.0.3 (2026-04-17; was MIT — npm `package.json` still says MIT, the repo LICENSE and release notes say Apache 2.0) · HeroUI Inc., repo `heroui-inc/heroui` (default branch `v3`, ~30.9k stars, pushed 2026-10-16) · active. **HeroUI Pro is a PAID, separately licensed product — never copy its code.**

## What it is
- **Package, not copy-paste.** `npm i @heroui/styles @heroui/react`. v3.0.0 (March 2026) was "a ground-up rewrite for React and React Native": 75+ web components, 37 native (`heroui-native`, Tailwind via Uniwind).
- **Built on:** React Aria Components (behavior/a11y; v3.2.x tracks RAC 1.18–1.19, react-aria externalized from the bundle since 3.2.1) + Tailwind CSS v4 + `tailwind-variants` (`tv`, re-exported from `@heroui/styles`).
- **Styles decoupled from logic.** `@heroui/styles` is plain CSS (BEM classes + CSS variables) usable "with any framework or vanilla HTML". Drop the styles import and `@heroui/react` is a headless library.
- **No Provider, no JS theme object** in v3 (v2 needed `HeroUIProvider` + a Tailwind plugin). Theming = CSS variables + BEM overrides in `@layer components`.
- **No Framer Motion.** v2 ran every animation through Framer Motion; v3 uses native CSS transitions/keyframes ("no JS animation runtime"). Bring-your-own Motion still works: `const MotionButton = motion(Button)`.
- **Compound API:** `<Accordion><AccordionItem><AccordionHeading><AccordionTrigger>…` — named exports and dot notation both work (`<Alert.Icon/>` = `<AlertIcon/>`). `asChild` removed (beta.3); DOM swaps use a `render` prop (`<Card render={(props) => <button {...props} />} />`, v3.0.3).
- **Reduced motion:** every animated component respects the OS setting; `data-reduce-motion="true|false"` on `<html>` overrides.
- **AI tooling:** MCP servers (`@heroui/native-mcp` for native; React MCP documented), agent skills, `llms.txt`, docs agent API — all free/read-only.
- **HeroUI Pro (paid):** "Premium components, templates, and AI tooling" — Command palette, Kanban, Stats dashboard, Filters, Agenda, DataGrid; templates Dashboard, Mail, Chat, Finances. One-time purchase, seat-tiered (Team ≤5, Organization ≤25 per heroui.pro). v2 Pro and v3 Pro are separate licenses. Exact v3 Pro prices: UNVERIFIED.

## Setup in Next.js App Router + Tailwind v4
Requirements: **React 19+**, **Tailwind CSS v4** (install Tailwind v4 first per its Next guide).
```bash
pnpm add @heroui/styles @heroui/react
```
`app/globals.css` — order matters, Tailwind first:
```css
@import "tailwindcss";
@import "@heroui/styles";
```
Import `globals.css` in `app/layout.tsx`. No provider. Custom theme file goes into the theme layer:
```css
@layer theme, base, components, utilities;
@import "tailwindcss";
@import "@heroui/styles";
@import "./themes/brand.css" layer(theme);
```
Dark mode: `<html class="dark" data-theme="dark">`; with next-themes use `attribute="class"` and `useTheme()` (HeroUI also ships a `useTheme` hook since 3.0.3, SSR fixes in 3.1.0).
**`"use client"`:** v3.0.0-alpha.35 added "React Server Components support for compound components". Docs examples that use state/handlers (Calendar, Table, toast) start with `"use client"`; static ones (Button, Card markup) don't. Treat anything with event handlers or RAC state as client. Exact per-component RSC matrix: UNVERIFIED.
v2 → v3 migration guides exist (`/docs/react/migration`, styling, hooks, an AI-assistant index) — v2 code does not run on v3.

## Token system
Default theme (`packages/styles/themes/default/variables.css`, v3 branch). Common (identical light/dark, also on `:host` for shadow DOM):
`--white: oklch(100% 0 0)` · `--black: oklch(0% 0 0)` · `--snow: oklch(0.9911 0 0)` · `--eclipse: oklch(0.2103 0.0059 285.89)` · `--spacing: 0.25rem` · `--border-width: 1px` · `--field-border-width: 0px` · `--disabled-opacity: 0.5` · `--ring-offset-width: 2px` · `--cursor-interactive: pointer` · `--cursor-disabled: not-allowed` · **`--radius: 0.5rem`** · `--field-radius: calc(var(--radius) * 1.5)` · **`--accent: oklch(0.6204 0.195 253.83)`** (blue) / `--accent-foreground: var(--snow)` · `--success: oklch(0.7329 0.1935 150.81)` · `--field-border: transparent` · `--skeleton-animation: shimmer` · `--tooltip-delay: 1500ms` · `--tooltip-close-delay: 500ms`.

| Token | Light | Dark | Role |
|---|---|---|---|
| `--background` | `oklch(0.9702 0 0)` | `oklch(12% 0.005 285.823)` | page (light page is off-white; cards are white) |
| `--foreground` | `var(--eclipse)` | `var(--snow)` | text |
| `--surface` / `-secondary` / `-tertiary` | `var(--white)` / `oklch(0.9524 0.0013 286.37)` / `oklch(0.9373 0.0013 286.37)` | `oklch(0.2103 0.0059 285.89)` / `oklch(0.257 0.0037 286.14)` / `oklch(0.2721 0.0024 247.91)` | non-overlay containers (cards, accordions) |
| `--overlay` | `var(--white)` | `oklch(0.2103 0.0059 285.89)` | popovers, modals, menus, tooltips |
| `--muted` | `oklch(0.5517 0.0138 285.94)` | `oklch(70.5% 0.015 286.067)` | secondary text (it IS a text color here, unlike shadcn) |
| `--default` / `-foreground` | `oklch(94% 0.001 286.375)` / eclipse | `oklch(27.4% 0.006 286.033)` / snow | neutral fills (secondary/tertiary buttons, chips) |
| `--field-background` / `-foreground` / `-placeholder` | `var(--white)` / `oklch(0.2103 0.0059 285.89)` / `var(--muted)` | `oklch(0.2103 0.0059 285.89)` / foreground / muted | inputs |
| `--warning` | `oklch(0.7819 0.1585 72.33)` | `oklch(0.8203 0.1388 76.34)` | |
| `--danger` / `-foreground` | `oklch(0.6532 0.2328 25.74)` / snow | `oklch(0.594 0.1967 24.63)` / snow | |
| `--segment` | white | `oklch(0.3964 0.01 285.93)` | segmented-control thumb |
| `--border` | `oklch(90% 0.004 286.32)` | `oklch(28% 0.006 286.033)` | |
| `--separator` | `oklch(92% 0.004 286.32)` | `oklch(25% 0.006 286.033)` | |
| `--focus` / `--link` | `var(--accent)` / `var(--foreground)` | same | |
| `--backdrop` | `rgba(0,0,0,0.5)` | `rgba(0,0,0,0.6)` | modal scrim |
| `--surface-shadow` | `0 2px 4px 0 rgba(0,0,0,.04), 0 1px 2px 0 rgba(0,0,0,.06), 0 0 1px 0 rgba(0,0,0,.06)` | `0 0 0 0 transparent inset` (none) | |
| `--overlay-shadow` | `0 2px 8px 0 rgba(0,0,0,.06), 0 -6px 12px 0 rgba(0,0,0,.03), 0 14px 28px 0 rgba(0,0,0,.08)` | `0 0 1px 0 rgba(255,255,255,0.3) inset` | dark overlays get a hairline inner glow instead of a shadow |

**Calculated tokens (light block; the pattern to steal):** `--accent-hover: color-mix(in oklab, var(--accent) 90%, var(--accent-foreground) 10%)` (same formula for default/success/warning/danger) · `--accent-soft: color-mix(in oklab, var(--accent) 15%, transparent)` · `--accent-soft-hover: … 20%` · `--accent-soft-foreground: color-mix(in oklab, var(--accent) 70%, var(--foreground) 30%)` · `--surface-hover: color-mix(in oklab, var(--surface) 92%, var(--surface-foreground) 8%)` · `--background-secondary/-tertiary` (4%/8% foreground mix) · `--field-border-hover/-focus` (10%/22% foreground mix) · `--border-secondary/-tertiary`, `--separator-secondary/-tertiary`. Every hover/soft state derives from one base color.
**Radius scale** (`themes/shared/theme.css`): `--radius-xs: *0.25` (2px) · `-sm: *0.5` (4px) · `-md: *0.75` (6px) · `-lg: *1` (8px) · `-xl: *1.5` (12px) · `-2xl: *2` (16px) · `-3xl: *3` (24px) · `-4xl: *4` (32px) · `--radius-field` = field radius. **Easing tokens:** `--ease-out-quart: cubic-bezier(0.165,0.84,0.44,1)`, `--ease-out-quint: cubic-bezier(0.23,1,0.32,1)`, `--ease-out-expo: cubic-bezier(0.19,1,0.22,1)`, `--ease-out-fluid: cubic-bezier(0.32,0.72,0,1)`, `--ease-smooth: ease`, plus the full in/out/in-out quad→circ set.
**Dark mechanism:** selectors `.dark, [data-theme="dark"]` (light: `:root, .light, .default, [data-theme="light"], [data-theme="default"]`); each block sets `color-scheme`. Custom themes = `[data-theme="ocean"]` / `[data-theme="ocean-dark"]` blocks in `@layer base`. Add new colors to Tailwind with `@theme inline { --color-info: var(--info); }`.

## Signature components & patterns worth replicating
From `packages/styles/components/*.css`:
- **Pill buttons, mobile-first heights.** `.button`: `h-10 md:h-9 rounded-3xl px-4 text-sm font-medium gap-2` → with `--radius: .5rem`, radius = 24px = fully round at 40px. `--sm`: `h-9 md:h-8 px-3`; `--lg`: `h-11 md:h-10 text-base`. Taller on touch, tighter at md+.
- **Physical press.** `:active, [data-pressed=true] { transform: scale(0.97) }` (sm 0.98, lg 0.96), `transition: transform 250ms ease, background-color 100ms ease-out, box-shadow 100ms ease-out`, `motion-reduce:transition-none`. Hover only under `@media (hover: hover)` — no sticky hover on phones.
- **Variant = custom properties only.** `.button--primary { --button-bg: var(--accent); --button-bg-hover: var(--accent-hover); --button-fg: var(--accent-foreground); }`; secondary uses `--default` bg + `--accent-soft-foreground` text; tertiary `--default`; ghost/outline transparent → `--default` on hover.
- **Focus:** `ring-2 ring-focus` with `--tw-ring-offset-width: var(--ring-offset-width)` (2px) on buttons; fields use the ring with 0 offset. Invalid field = 1px `outline-danger`. Disabled = `opacity: var(--disabled-opacity); cursor: var(--cursor-disabled); pointer-events: none`.
- **Borderless filled fields.** `.input`: `rounded-field` (12px) `bg-field px-3 py-2 text-base sm:text-sm shadow-field`, border width 0 by default; hover → `--field-hover`, focus → `--field-focus` + border `--field-border-focus`; 150ms transitions.
- **Cards:** `.card` = `flex flex-col gap-3 p-4`, `border-radius: min(32px, var(--radius-3xl))` (24px default), `shadow-surface`, `bg-surface`; title `text-sm leading-6 font-medium`, description `text-sm leading-5 text-muted`. Big radius + small padding + tiny 14px titles = the HeroUI "soft app" look.
- **Elevation model:** light mode separates surfaces by layered 3-part shadows on an off-white page; dark mode drops shadows entirely and separates by lightness steps (12% page → 21% surface → 26%/27% secondary/tertiary). Overlays in dark get `inset 0 0 1px rgba(255,255,255,.3)`.

## Replicate without the dependency
**1. Drop-in token block (plain HTML, dark default; HeroUI default values).**
```css
:root {
  color-scheme: dark;
  --snow: oklch(0.9911 0 0); --eclipse: oklch(0.2103 0.0059 285.89);
  --radius: 0.5rem; --field-radius: calc(var(--radius) * 1.5);
  --background: oklch(12% 0.005 285.823); --foreground: var(--snow);
  --surface: oklch(0.2103 0.0059 285.89); --surface-secondary: oklch(0.257 0.0037 286.14); --surface-tertiary: oklch(0.2721 0.0024 247.91);
  --overlay: oklch(0.2103 0.0059 285.89); --muted: oklch(70.5% 0.015 286.067);
  --default: oklch(27.4% 0.006 286.033); --default-foreground: var(--snow);
  --accent: oklch(0.6204 0.195 253.83); --accent-foreground: var(--snow);
  --danger: oklch(0.594 0.1967 24.63); --success: oklch(0.7329 0.1935 150.81); --warning: oklch(0.8203 0.1388 76.34);
  --field-background: oklch(0.2103 0.0059 285.89); --field-foreground: var(--foreground); --field-placeholder: var(--muted);
  --border: oklch(28% 0.006 286.033); --separator: oklch(25% 0.006 286.033); --focus: var(--accent);
  --backdrop: rgba(0,0,0,.6);
  --accent-hover: color-mix(in oklab, var(--accent) 90%, var(--accent-foreground) 10%);
  --default-hover: color-mix(in oklab, var(--default) 96%, var(--default-foreground) 4%);
  --accent-soft: color-mix(in oklab, var(--accent) 15%, transparent);
  --accent-soft-foreground: color-mix(in oklab, var(--accent) 70%, var(--foreground) 30%);
  --field-hover: color-mix(in oklab, var(--field-background) 90%, var(--field-foreground) 2%);
  --surface-shadow: 0 0 0 0 transparent inset;
  --overlay-shadow: 0 0 1px 0 rgba(255,255,255,.3) inset;
  --ease-out: cubic-bezier(0.215, 0.61, 0.355, 1); --ease-out-fluid: cubic-bezier(0.32, 0.72, 0, 1);
}
body { background: var(--background); color: var(--foreground); font: 400 .875rem/1.5 system-ui, -apple-system, "Segoe UI", sans-serif; }
```
**2. Pill button with press-scale + card + filled input (plain CSS, BEM like HeroUI).**
```css
.button { --button-bg: transparent; --button-bg-hover: var(--button-bg); --button-fg: currentColor;
  position:relative; display:inline-flex; align-items:center; justify-content:center; gap:.5rem;
  height:3rem; /* 48px touch floor; HeroUI default is 40px mobile / 36px md+ */ padding:0 1rem;
  border:0; border-radius:calc(var(--radius) * 3); font:500 .875rem/1 inherit; white-space:nowrap; user-select:none;
  background:var(--button-bg); color:var(--button-fg); cursor:pointer; outline:none;
  transition:transform 250ms ease, background-color 100ms var(--ease-out), box-shadow 100ms var(--ease-out); }
@media (hover:hover) { .button:hover { background:var(--button-bg-hover); } }
.button:active { transform:scale(.97); }
.button:focus-visible { box-shadow:0 0 0 2px var(--background), 0 0 0 4px var(--focus); }
.button:disabled, .button[aria-disabled="true"] { opacity:.5; cursor:not-allowed; pointer-events:none; }
.button--primary { --button-bg: var(--accent); --button-bg-hover: var(--accent-hover); --button-fg: var(--accent-foreground); }
.button--secondary { --button-bg: var(--default); --button-bg-hover: var(--default-hover); --button-fg: var(--accent-soft-foreground); }
.button--ghost { --button-bg: transparent; --button-bg-hover: var(--default); --button-fg: var(--foreground); }
@media (prefers-reduced-motion: reduce) { .button { transition:none; } .button:active { transform:none; } }

.card { display:flex; flex-direction:column; gap:.75rem; padding:1rem; background:var(--surface);
  border-radius:min(32px, calc(var(--radius) * 3)); box-shadow:var(--surface-shadow); }
.card__title { font-size:.875rem; line-height:1.5rem; font-weight:500; }
.card__description { font-size:.875rem; line-height:1.25rem; color:var(--muted); }

.input { width:100%; min-height:3rem; padding:.5rem .75rem; border:0; border-radius:var(--field-radius);
  background:var(--field-background); color:var(--field-foreground); font-size:1rem; outline:none;
  transition:background-color 150ms ease, box-shadow 150ms var(--ease-out); }
.input::placeholder { color:var(--field-placeholder); }
@media (hover:hover) { .input:hover:not(:focus) { background:var(--field-hover); } }
.input:focus { box-shadow:0 0 0 2px var(--focus); }
.input[aria-invalid="true"] { outline:1px solid var(--danger); }
```
**3. Tailwind v4 version (tokens above + bridge).**
```css
@theme inline {
  --color-background: var(--background); --color-foreground: var(--foreground);
  --color-surface: var(--surface); --color-default: var(--default); --color-muted: var(--muted);
  --color-accent: var(--accent); --color-accent-hover: var(--accent-hover); --color-accent-foreground: var(--accent-foreground);
  --color-field: var(--field-background); --color-focus: var(--focus);
  --radius-3xl: calc(var(--radius) * 3); --radius-field: var(--field-radius);
}
```
```html
<button class="inline-flex h-12 md:h-9 items-center gap-2 rounded-3xl bg-accent px-4 text-sm font-medium text-accent-foreground transition-[transform,background-color] duration-[250ms,100ms] active:scale-[.97] hover:bg-accent-hover focus-visible:ring-2 focus-visible:ring-focus focus-visible:ring-offset-2 focus-visible:ring-offset-background motion-reduce:transition-none">Continue</button>
<div class="flex flex-col gap-3 rounded-3xl bg-surface p-4"><p class="text-sm leading-6 font-medium">Streak</p><p class="text-sm leading-5 text-muted">12 days</p></div>
<input class="h-12 w-full rounded-field bg-field px-3 text-base outline-none placeholder:text-muted focus:ring-2 focus:ring-focus sm:text-sm" placeholder="Name">
```

## Gotchas
- **License drift:** repo + release notes say Apache-2.0 (3.0.3+), npm metadata says MIT. Apache-2.0 is permissive (adds patent grant + NOTICE retention) — fine to replicate patterns; attribute if you vendor CSS verbatim.
- **Pro boundary:** Pro components/templates (DataGrid, Kanban, Command palette, dashboards) are paid and licensed against redistribution. Don't copy from heroui.pro, its docs, or Pro MCP output into Kenneth's repos.
- **v2 vs v3 confusion:** most blog posts/LLM training data are v2 (`NextUIProvider`/`HeroUIProvider`, `heroui()` Tailwind plugin, framer-motion peer dep, Tailwind v3). None of that applies to v3. `@heroui/theme`/`@heroui/system` (2.4.x) are v2 packages.
- **Breaking changes inside v3:** `Text` → `Typography` (3.0.5), Radio/Checkbox/Switch `*.Content` composition (3.2.0), `.text-field` → `.textfield` CSS class. Pin minor versions.
- **CSS import order:** `@import "tailwindcss"` must precede `@import "@heroui/styles"` or utilities lose the cascade.
- **Dark mode is dual-keyed:** set BOTH `class="dark"` and `data-theme="dark"` if you mix HeroUI defaults with custom `[data-theme]` themes; custom dark themes don't key off `.dark`.
- **Default touch heights are 40px mobile / 36px desktop** — under the 48px floor.
- **Default focus color = accent blue** (`--focus: var(--accent)`); retinting accent retints focus — re-check 3:1 non-text contrast against the dark surface.
- **Capacitor/WebKit:** the CSS uses `color-mix(in oklab)`, `oklch()`, CSS nesting via Tailwind build. Fine on iOS 16.4+/modern Android WebView; older WebViews (Android System WebView < 111) mis-render `color-mix` — UNVERIFIED exact floor for HeroUI, but these are the standard support lines for those features.
- Bundle: React Aria is substantial; v3.2.1 externalized it so it dedupes, but HeroUI is still heavier than copy-paste kits for a single page.

## Use / don't use
- **Alt. Ego (vanilla + Capacitor, CSS-only motion):** DON'T ship the React package. DO steal: the custom-property variant pattern (`--button-bg/-hover/-fg`), the `color-mix` derived hover/soft tokens (one accent → full state set; works for violet/cyan/gold), press `scale(.97)` + `@media (hover:hover)`, dark elevation by lightness steps + 1px inset glow on overlays. `@heroui/styles` itself is plain CSS and could in principle be imported into a non-React page, but it's built for Tailwind v4 compilation — treat that as UNVERIFIED for a no-build single HTML file.
- **Next.js production:** viable when you want RAC-grade a11y (date/range pickers, color pickers, virtualized tables are strong) as a dependency instead of owned source. Choose shadcn (`--base aria` gives React Aria too) if you want to own the code; choose HeroUI if you want upstream maintenance and the softer pill aesthetic.
- **Prototypes:** fine, but its rounded consumer look fights a dark/cinematic brief unless you drop radius to ~0.375rem and retint.

## Sources
- https://www.heroui.com/docs/react/getting-started/quick-start
- https://www.heroui.com/docs/react/getting-started/theming
- https://www.heroui.com/docs/react/getting-started/design-principles
- https://www.heroui.com/docs/react/releases
- https://heroui.com/en/docs/react/releases/v3-0-0
- https://heroui.com/en/docs/react/releases/v3-0-3
- https://heroui.com/llms.txt
- https://www.heroui.com
- https://heroui.pro/pricing (via search result summary; prices not captured)
- https://raw.githubusercontent.com/heroui-inc/heroui/v3/packages/styles/themes/default/variables.css
- https://raw.githubusercontent.com/heroui-inc/heroui/v3/packages/styles/themes/shared/theme.css
- https://raw.githubusercontent.com/heroui-inc/heroui/v3/packages/styles/components/button.css (also card.css, input.css)
- https://raw.githubusercontent.com/heroui-inc/heroui/v3/packages/styles/utilities/index.css
- https://raw.githubusercontent.com/heroui-inc/heroui/v3/LICENSE · https://raw.githubusercontent.com/heroui-inc/heroui/v3/packages/styles/package.json
- https://registry.npmjs.org/@heroui/react · https://api.github.com/repos/heroui-inc/heroui
