# shadcn/ui — open-code component distribution system (copy-in source + registry CLI), not a package
> Verified 2026-10-16 · CLI `shadcn` 4.22.0 (npm) · MIT · maintained by shadcn (Vercel); repo `shadcn-ui/ui` ~125.7k stars, pushed 2026-10-16 · very active (monthly changelog entries through Oct 2026)

## What it is
- **Architecture: copy-paste via CLI.** `shadcn add button` writes `components/ui/button.tsx` into YOUR repo. You own and edit the source; there is no `@shadcn/ui` runtime package. Updates are pulled, not installed (`add button --diff` shows registry vs local).
- **Registry model.** Every component/block/theme/font is a JSON "registry item". The CLI can install from any namespaced registry declared in `components.json` (`"registries": {"@v0": "https://v0.dev/chat/b/{name}", "@private": {url, headers, params}}`, `${ENV}` expansion in headers). Item types seen in docs: `registry:base` (a whole design system in one payload), `registry:font`. Private GitHub registries via `gh` creds or `GH_TOKEN` (Aug 2026). Third-party kits (e.g. coss ui `@coss/ui`) ship as registries.
- **Built on:** primitives (behavior/a11y) + Tailwind v4 (styling) + `class-variance-authority` (variants) + `cn` (class merge). Primitive base is selectable:
  - **Base UI — default since July 2026** (`@base-ui/react`, 1.9.0 on npm).
  - **Radix** — still supported, "not being deprecated"; unified `radix-ui` package (1.8.1) since Feb 2026; select with `init -b radix` / `--base radix`.
  - **React Aria** — third first-class base since July 2026: `init --base aria`.
- **`cn` helper moved to its own package** (Sept 2026): `import { cn } from "cn"` replaces local `lib/utils.ts` `twMerge(clsx(...))`. Migrate with `pnpm dlx shadcn@latest migrate cn`. Current registry source (new-york-v4 button) already imports `from "cn"`.
- **Styles (visual geometry, not just color)** — 8 total, all available for Radix/Base UI/React Aria:
  Vega (classic shadcn look) · Nova (smaller padding, compact) · Maia (soft, rounded, generous spacing) · Lyra (boxy/sharp, pairs with mono fonts) · Mira (compact, dense) — all Dec 2025; **Luma** (Mar 2026: rounded geometry, soft elevation, airy, "macOS Tahoe without the glass") · **Sera** (Apr 2026: editorial/print — serif headings, square corners, uppercase, underlined controls) · **Rhea** (May 2026: "a more compact Luma"). `components.json` `style` still documents `"new-york"`; `"default"` style is deprecated.
- **Presets:** `shadcn/create` (web builder at `/create`) packs colors, theme, icon library, fonts, radius into a short code → `init --preset [CODE]`. Switching a preset on an existing app rewrites component code.
- **Theming:** semantic CSS variables (`--background`, `--primary`, …) in `:root`/`.dark`, bridged to Tailwind utilities via `@theme inline` (`bg-primary`, `text-muted-foreground`). OKLCH values since the v4 migration.
- **Other 2026 surface:** Blocks for Radix and Base UI (Feb 2026), RTL support (Jan 2026), `shadcn eject` (May 2026), chat/AI components — Trace, Code Block, AI Elements (Oct 2026; AI SDK Elements deprecated in favor of AI Elements), Questionnaire, `@shadcn/helpers`, MCP server (since CLI 3.0, Aug 2025), `pnpm dlx skills add shadcn/ui` agent skill.

## Setup in Next.js App Router + Tailwind v4
```bash
# New project, scaffolded (Base UI by default)
pnpm dlx shadcn@latest init -t next
pnpm dlx shadcn@latest init -t next --monorepo
# Pin a base explicitly (do this in CI/scripts — non-interactive init now defaults to Base UI)
pnpm dlx shadcn@latest init -b radix
pnpm dlx shadcn@latest init --base aria
# From a shadcn/create preset
pnpm dlx shadcn@latest init --preset [CODE] --template next
# Existing Next app (create-next-app defaults give Tailwind + App Router + @/* alias)
pnpm dlx shadcn@latest init
pnpm dlx shadcn@latest add button card input chart
# Inspect before writing
pnpm dlx shadcn@latest add button --dry-run   # or --diff / --view
pnpm dlx shadcn@latest info                   # framework, CSS vars, installed comps
pnpm dlx shadcn@latest docs combobox
```
`components.json` (Tailwind v4 → `tailwind.config` is blank):
```json
{
  "$schema": "https://ui.shadcn.com/schema.json",
  "style": "new-york",
  "rsc": true,
  "tsx": true,
  "tailwind": { "config": "", "css": "app/globals.css", "baseColor": "neutral", "cssVariables": true, "prefix": "" },
  "aliases": { "components": "@/components", "ui": "@/components/ui", "lib": "@/lib", "hooks": "@/hooks", "utils": "@/lib/utils" }
}
```
- `style`, `baseColor`, `cssVariables` **cannot be changed after init** (cssVariables switch = delete + reinstall components). baseColor options: neutral, stone, zinc, mauve, olive, mist, taupe.
- **`"use client"`:** with `rsc: true` the CLI inserts `"use client"` into interactive components automatically. Pure-markup pieces (Card, Badge without asChild) stay server-renderable. Wrap anything using a client component's context (Dialog, Tooltip, Form) in a client boundary — don't sprinkle `"use client"` on pages.
- **Dark mode (Next):** `pnpm add next-themes`; `components/theme-provider.tsx` starts with `"use client"` and re-exports `NextThemesProvider`; in `app/layout.tsx` `<html lang="en" suppressHydrationWarning>` and `<ThemeProvider attribute="class" defaultTheme="system" enableSystem disableTransitionOnChange>`.
- **Charts:** `pnpm dlx shadcn@latest add chart` → Recharts **v3** wrappers. `ChartContainer` needs a height (`min-h-[200px]`, `h-*`, or `aspect-*`) or ResponsiveContainer measures 0 on first render.

## Token system
Default theme (neutral base, from /docs/theming). Pairs: surface token + `-foreground` text token; the `-background` suffix is dropped (`primary`/`primary-foreground`).

| Token | `:root` (light) | `.dark` | Role |
|---|---|---|---|
| `--radius` | `0.625rem` | — | base radius; whole scale derives |
| `--background` / `--foreground` | `oklch(1 0 0)` / `oklch(0.145 0 0)` | `oklch(0.145 0 0)` / `oklch(0.985 0 0)` | page |
| `--card` / `--card-foreground` | `oklch(1 0 0)` / `oklch(0.145 0 0)` | `oklch(0.205 0 0)` / `oklch(0.985 0 0)` | raised surface |
| `--popover` / `-foreground` | `oklch(1 0 0)` / `oklch(0.145 0 0)` | `oklch(0.205 0 0)` / `oklch(0.985 0 0)` | menus, popovers |
| `--primary` / `-foreground` | `oklch(0.205 0 0)` / `oklch(0.985 0 0)` | `oklch(0.922 0 0)` / `oklch(0.205 0 0)` | main CTA (inverts in dark) |
| `--secondary` / `-foreground` | `oklch(0.97 0 0)` / `oklch(0.205 0 0)` | `oklch(0.269 0 0)` / `oklch(0.985 0 0)` | secondary button |
| `--muted` / `-foreground` | `oklch(0.97 0 0)` / `oklch(0.556 0 0)` | `oklch(0.269 0 0)` / `oklch(0.708 0 0)` | subdued bg / helper text |
| `--accent` / `-foreground` | `oklch(0.97 0 0)` / `oklch(0.205 0 0)` | `oklch(0.269 0 0)` / `oklch(0.985 0 0)` | hover/selected rows |
| `--destructive` | `oklch(0.577 0.245 27.325)` | `oklch(0.704 0.191 22.216)` | danger (no `-foreground` mapped; buttons use `text-white`) |
| `--border` | `oklch(0.922 0 0)` | `oklch(1 0 0 / 10%)` | hairlines |
| `--input` | `oklch(0.922 0 0)` | `oklch(1 0 0 / 15%)` | field borders; dark fields use `bg-input/30` |
| `--ring` | `oklch(0.708 0 0)` | `oklch(0.556 0 0)` | focus ring (used at /50) |
| `--chart-1..5` | `oklch(0.646 0.222 41.116)`, `oklch(0.6 0.118 184.704)`, `oklch(0.398 0.07 227.392)`, `oklch(0.828 0.189 84.429)`, `oklch(0.769 0.188 70.08)` | `oklch(0.488 0.243 264.376)`, `oklch(0.696 0.17 162.48)`, `oklch(0.769 0.188 70.08)`, `oklch(0.627 0.265 303.9)`, `oklch(0.645 0.246 16.439)` | series |
| `--sidebar`, `-foreground`, `-primary`, `-primary-foreground`, `-accent`, `-accent-foreground`, `-border`, `-ring` | `oklch(0.985 0 0)`, `0.145`, `0.205`, `0.985`, `0.97`, `0.205`, `0.922`, `0.708` (all chroma 0) | `oklch(0.205 0 0)`, `0.985`, `oklch(0.488 0.243 264.376)`, `0.985`, `0.269`, `0.985`, `oklch(1 0 0 / 10%)`, `0.556` | app sidebar |

Radius scale (`@theme inline`): `--radius-sm: calc(var(--radius) * 0.6)` · `-md: *0.8` · `-lg: var(--radius)` · `-xl: *1.4` · `-2xl: *1.8` · `-3xl: *2.2` · `-4xl: *2.6`. With 0.625rem: sm 6px, md 8px, lg 10px, xl 14px.
Bridge: `@theme inline { --color-background: var(--background); --color-primary: var(--primary); … }` (no `hsl()` wrapper in v4). Dark mode = `.dark` class on `<html>` + `@custom-variant dark` in the scaffold CSS. Chart config references `var(--chart-1)`; inside charts use `var(--color-KEY)` (e.g. `fill="var(--color-desktop)"`).

## Signature components & patterns worth replicating
Values from `apps/v4/registry/new-york-v4/ui/*.tsx` (current main):
- **Achromatic-first.** Default palette is pure greyscale (chroma 0). Brand color appears only where you put it. Primary inverts in dark (near-white button on near-black page) — the single biggest reason it reads "premium neutral".
- **Button:** `h-9 px-4 py-2 rounded-md text-sm font-medium gap-2`, sizes xs `h-6`, sm `h-8`, lg `h-10`, icon `size-9`. Hover is opacity on the fill (`hover:bg-primary/90`), not a different color. Focus: `focus-visible:border-ring focus-visible:ring-[3px] focus-visible:ring-ring/50` — a wide, soft, semi-transparent halo, no offset. `disabled:opacity-50 disabled:pointer-events-none`. Icons auto-sized `[&_svg:not([class*='size-'])]:size-4`. Invalid: `aria-invalid:border-destructive aria-invalid:ring-destructive/20`. Outline variant in dark: `dark:bg-input/30 dark:border-input dark:hover:bg-input/50`.
- **Card:** `flex flex-col gap-6 rounded-xl border bg-card py-6 shadow-sm`; header/content/footer each `px-6`; title `leading-none font-semibold`; description `text-sm text-muted-foreground`. Header is a container-query grid that auto-adds an action column when a `data-slot=card-action` child exists.
- **Input:** `h-9 rounded-md border border-input bg-transparent px-3 py-1 text-base md:text-sm shadow-xs dark:bg-input/30`, same 3px ring focus, `placeholder:text-muted-foreground`.
- **Badge:** `rounded-full border border-transparent px-2 py-0.5 text-xs font-medium`.
- **Density & type:** 14px (`text-sm`) UI text, 36px controls, 24px card padding, 1px borders everywhere, shadows only `shadow-xs` (inputs/outline buttons) and `shadow-sm` (cards). In dark mode borders are 10% white, not grey — surfaces separate by alpha, not by drop shadow.
- **`data-slot` on every part** (`data-slot="card-header"`) — style children from parents with `has-data-[slot=…]:` / `*:data-[slot=…]:` instead of prop drilling.

## Replicate without the dependency
**1. Drop-in token block (plain HTML, dark-first, matches shadcn neutral).**
```css
:root {
  color-scheme: dark;
  --radius: 0.625rem;
  --background: oklch(0.145 0 0); --foreground: oklch(0.985 0 0);
  --card: oklch(0.205 0 0); --card-foreground: oklch(0.985 0 0);
  --popover: oklch(0.205 0 0); --popover-foreground: oklch(0.985 0 0);
  --primary: oklch(0.922 0 0); --primary-foreground: oklch(0.205 0 0);
  --secondary: oklch(0.269 0 0); --secondary-foreground: oklch(0.985 0 0);
  --muted: oklch(0.269 0 0); --muted-foreground: oklch(0.708 0 0);
  --accent: oklch(0.269 0 0); --accent-foreground: oklch(0.985 0 0);
  --destructive: oklch(0.704 0.191 22.216);
  --border: oklch(1 0 0 / 10%); --input: oklch(1 0 0 / 15%); --ring: oklch(0.556 0 0);
  --radius-sm: calc(var(--radius) * 0.6); --radius-md: calc(var(--radius) * 0.8);
  --radius-lg: var(--radius); --radius-xl: calc(var(--radius) * 1.4);
  --shadow-xs: 0 1px 2px 0 rgb(0 0 0 / 0.05);                                   /* Tailwind v4 default */
  --shadow-sm: 0 1px 3px 0 rgb(0 0 0 / 0.1), 0 1px 2px -1px rgb(0 0 0 / 0.1);   /* Tailwind v4 default */
  --ring-halo: 0 0 0 3px color-mix(in oklch, var(--ring) 50%, transparent);
  --font-sans: ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
}
:root[data-theme="light"] {
  color-scheme: light;
  --background: oklch(1 0 0); --foreground: oklch(0.145 0 0);
  --card: oklch(1 0 0); --card-foreground: oklch(0.145 0 0);
  --primary: oklch(0.205 0 0); --primary-foreground: oklch(0.985 0 0);
  --secondary: oklch(0.97 0 0); --secondary-foreground: oklch(0.205 0 0);
  --muted: oklch(0.97 0 0); --muted-foreground: oklch(0.556 0 0);
  --accent: oklch(0.97 0 0); --accent-foreground: oklch(0.205 0 0);
  --destructive: oklch(0.577 0.245 27.325);
  --border: oklch(0.922 0 0); --input: oklch(0.922 0 0); --ring: oklch(0.708 0 0);
}
body { background: var(--background); color: var(--foreground); font: 400 0.875rem/1.5 var(--font-sans); -webkit-font-smoothing: antialiased; }
```
**2. Button / card / input in plain CSS (touch-safe: 48px on coarse pointers per Kenneth's floor; shadcn's own default is 36px).**
```css
.btn { display:inline-flex; align-items:center; justify-content:center; gap:.5rem; height:2.25rem; padding:0 1rem;
  border:1px solid transparent; border-radius:var(--radius-md); font:500 .875rem/1 var(--font-sans); white-space:nowrap;
  background:var(--primary); color:var(--primary-foreground); cursor:pointer; outline:none;
  transition:background-color .15s, box-shadow .15s, border-color .15s; }
.btn:hover { background:color-mix(in oklch, var(--primary) 90%, transparent); }
.btn:focus-visible { border-color:var(--ring); box-shadow:var(--ring-halo); }
.btn:disabled { opacity:.5; pointer-events:none; }
.btn svg { width:1rem; height:1rem; flex-shrink:0; pointer-events:none; }
.btn--secondary { background:var(--secondary); color:var(--secondary-foreground); }
.btn--secondary:hover { background:color-mix(in oklch, var(--secondary) 80%, transparent); }
.btn--outline { background:color-mix(in oklch, var(--input) 30%, transparent); border-color:var(--input); color:var(--foreground); box-shadow:var(--shadow-xs); }
.btn--outline:hover { background:color-mix(in oklch, var(--input) 50%, transparent); }
.btn--ghost { background:transparent; color:var(--foreground); }
.btn--ghost:hover { background:color-mix(in oklch, var(--accent) 50%, transparent); }
.btn--destructive { background:color-mix(in oklch, var(--destructive) 60%, transparent); color:#fff; }
@media (pointer: coarse) { .btn, .input { min-height:3rem; } }

.card { display:flex; flex-direction:column; gap:1.5rem; padding:1.5rem 0; border:1px solid var(--border);
  border-radius:var(--radius-xl); background:var(--card); color:var(--card-foreground); box-shadow:var(--shadow-sm); }
.card > * { padding-inline:1.5rem; }
.card__title { font-weight:600; line-height:1; }
.card__desc { font-size:.875rem; color:var(--muted-foreground); }

.input { width:100%; min-width:0; height:2.25rem; padding:.25rem .75rem; border:1px solid var(--input); border-radius:var(--radius-md);
  background:color-mix(in oklch, var(--input) 30%, transparent); color:var(--foreground);
  font-size:1rem; /* 16px: stops iOS WKWebView focus-zoom; shadcn drops to 14px only at md+ */
  box-shadow:var(--shadow-xs); outline:none; transition:box-shadow .15s, border-color .15s; }
@media (min-width: 768px) { .input { font-size:.875rem; } }
.input::placeholder { color:var(--muted-foreground); }
.input:focus-visible { border-color:var(--ring); box-shadow:var(--ring-halo); }
.input[aria-invalid="true"] { border-color:var(--destructive); box-shadow:0 0 0 3px color-mix(in oklch, var(--destructive) 40%, transparent); }
```
**3. Same set as Tailwind v4 classes (no shadcn install; needs the token block + `@theme inline` bridge).**
```css
@import "tailwindcss";
@custom-variant dark (&:where(.dark, .dark *));
@theme inline {
  --color-background: var(--background); --color-foreground: var(--foreground);
  --color-card: var(--card); --color-card-foreground: var(--card-foreground);
  --color-primary: var(--primary); --color-primary-foreground: var(--primary-foreground);
  --color-secondary: var(--secondary); --color-secondary-foreground: var(--secondary-foreground);
  --color-muted: var(--muted); --color-muted-foreground: var(--muted-foreground);
  --color-accent: var(--accent); --color-accent-foreground: var(--accent-foreground);
  --color-destructive: var(--destructive); --color-border: var(--border); --color-input: var(--input); --color-ring: var(--ring);
  --radius-sm: calc(var(--radius) * 0.6); --radius-md: calc(var(--radius) * 0.8); --radius-lg: var(--radius); --radius-xl: calc(var(--radius) * 1.4);
}
@layer base { * { @apply border-border; } body { @apply bg-background text-foreground; } }
```
```html
<button class="inline-flex h-9 items-center justify-center gap-2 rounded-md bg-primary px-4 text-sm font-medium text-primary-foreground outline-none transition-all hover:bg-primary/90 focus-visible:border-ring focus-visible:ring-[3px] focus-visible:ring-ring/50 disabled:pointer-events-none disabled:opacity-50 pointer-coarse:h-12">Save</button>
<div class="flex flex-col gap-6 rounded-xl border bg-card py-6 text-card-foreground shadow-sm">
  <div class="grid gap-2 px-6"><div class="leading-none font-semibold">Pipeline</div><div class="text-sm text-muted-foreground">Last 30 days</div></div>
  <div class="px-6">…</div>
</div>
<input class="h-9 w-full min-w-0 rounded-md border border-input bg-transparent px-3 py-1 text-base shadow-xs outline-none placeholder:text-muted-foreground focus-visible:border-ring focus-visible:ring-[3px] focus-visible:ring-ring/50 md:text-sm dark:bg-input/30 pointer-coarse:h-12" placeholder="Email">
```

## Gotchas
- **Non-interactive init changed defaults** (July 2026): scripts that ran `shadcn init` expecting Radix now get Base UI. Always pass `-b radix|base|aria` in automation. Base UI uses a `render` prop where Radix used `asChild` — snippets from 2024–25 blogs won't paste cleanly.
- **`cn` package**: new registry code imports `from "cn"`; mixing with an old `@/lib/utils` cn works but run `shadcn migrate cn` to avoid two helpers.
- **Tailwind v4 upgrade traps:** move `:root`/`.dark` OUT of `@layer base`; drop `hsl(var(--x))` wrappers everywhere incl. chart configs; `tailwindcss-animate` → `tw-animate-css` (`@import "tw-animate-css";`); `w-4 h-4` → `size-4`; `forwardRef` removed (React 19 `ComponentProps` + `data-slot`); `toast` → `sonner`. Codemods: `@tailwindcss/upgrade`, `remove-forward-ref`.
- **`style`/`baseColor`/`cssVariables` are frozen at init** — pick deliberately.
- **Dark-mode flash:** next-themes needs `suppressHydrationWarning` on `<html>`; in a static/Capacitor HTML app set the class with an inline `<head>` script before first paint instead.
- **Touch targets:** default controls are 32–36px (sm/default) — below the 48px floor. Override per project (e.g. `pointer-coarse:h-12`) rather than editing every call site.
- **iOS input zoom:** inputs are `text-base` (16px) under `md` on purpose; don't "fix" them to `text-sm` globally.
- **Bundle:** each component pulls its primitive (Base UI/Radix/Aria) + `cva` + `cn` — fine for Next, irrelevant to copy, heavy for a vanilla-JS Capacitor bundle (it's React-only).
- **Recharts v3**: `ChartContainer` must have a height; remove `layout` from `<Bar>` when the parent sets it.
- `--destructive-foreground` is not in the default token set — don't reference it unless you define it.

## Use / don't use
- **Next.js production (Auctus portal, PropSignal, Wall Street OS):** USE. Init with an explicit base (Base UI default is fine; pick Radix only if extending an existing Radix codebase). Keep tokens in `globals.css`, brand via `--primary`/`--ring`/`--chart-*` only.
- **React + Tailwind v4 prototypes:** USE the classes/tokens; optional to run the CLI. Framer Motion layers on top without conflict (shadcn ships no JS animation).
- **Alt. Ego (vanilla HTML/CSS/JS in Capacitor):** DON'T install (React-only). DO steal recipe 1–2: the greyscale OKLCH token set, alpha borders in dark, 3px soft focus halo, 16px inputs. Re-tint `--primary`/`--ring` to the ratified violet/cyan/gold accents and raise touch targets to 48px.
- Pick **Rhea/Mira/Nova** for data-dense consoles (cockpit, /dash); **Luma/Maia** for consumer-facing calm surfaces; **Sera** for editorial pages. Visual specs for these styles beyond the one-line descriptions are UNVERIFIED (not published as values).

## Sources
- https://ui.shadcn.com/docs/theming
- https://ui.shadcn.com/docs/changelog
- https://ui.shadcn.com/docs/changelog/2026-07-base-ui-default
- https://ui.shadcn.com/docs/changelog/2026-07-react-aria
- https://ui.shadcn.com/docs/changelog/2026-03-cli-v4
- https://ui.shadcn.com/docs/changelog/2026-09-cn
- https://ui.shadcn.com/docs/changelog/2025-12-shadcn-create
- https://ui.shadcn.com/docs/changelog/2026-03-luma
- https://ui.shadcn.com/docs/changelog/2026-04-sera
- https://ui.shadcn.com/docs/changelog/2026-05-rhea
- https://ui.shadcn.com/docs/installation/next
- https://ui.shadcn.com/docs/components-json
- https://ui.shadcn.com/docs/tailwind-v4
- https://ui.shadcn.com/docs/dark-mode/next
- https://ui.shadcn.com/docs/components/chart
- https://raw.githubusercontent.com/shadcn-ui/ui/main/apps/v4/registry/new-york-v4/ui/button.tsx (also card.tsx, input.tsx, badge.tsx)
- https://registry.npmjs.org/shadcn/latest · https://registry.npmjs.org/@base-ui/react/latest · https://registry.npmjs.org/radix-ui/latest · https://registry.npmjs.org/cn/latest
- https://api.github.com/repos/shadcn-ui/ui
