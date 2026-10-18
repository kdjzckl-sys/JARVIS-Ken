# Tremor — dashboard/chart kit: copy-paste React + Tailwind v4 + Radix + Recharts components (Vercel-owned)
> Verified 2026-10-16 · npm `@tremor/react` latest **3.18.7** (legacy line, Tailwind v3) · copy-paste "Tremor" (internally `tremor-id="tremor-raw"`, repo `tremorlabs/tremor`) · Apache-2.0 (repo + npm 3.18.7); Blocks re-licensed "MIT" per Vercel's announcement · acquired by Vercel 2025-01-22; repo last push **2025-10-10** (~12 months quiet), not archived, 27 open issues

## What it is
Two products under one name — know which one a snippet came from before pasting it:

| | **Tremor (copy-paste, "Tremor Raw")** | **`@tremor/react` (npm)** |
|---|---|---|
| Site | tremor.so | npm.tremor.so |
| Repo | `tremorlabs/tremor` ("Copy & Paste React components…", 3,665 stars) | `tremorlabs/tremor-npm` (per npm `repository`) |
| Delivery | you copy `.tsx` files into `src/components` + utils into `src/lib` | `npm install @tremor/react` |
| Tailwind | **v4** (`@import "tailwindcss"`; docs run `npx @tailwindcss/upgrade`) | **v3 only** (`tailwindcss@^3`, v3.4+, `tailwind.config.ts`) |
| Primitives | Radix (`@radix-ui/react-*`), `tailwind-variants`, `clsx`, `tailwind-merge` | `@headlessui/react` 2.2.0, `@floating-ui/react` ^0.19.2 |
| Charts | `recharts` (unpinned in docs) | `recharts` ^2.13.3 |
| React | "requires React v18.2.0+" | peer `react ^18.0.0` (React 19 **outside** declared range) |
| Theming | plain Tailwind palette classes (`gray-*`, `blue-*`) + `dark:` | custom `tremor-*` / `dark-tremor-*` token namespace |

- **Acquisition (Vercel blog, 2025-01-22):** "Tremor Blocks" (formerly the paid Pro product, ~300 blocks) became free/open source "under an MIT license"; 35 components. Cofounders Severin Landolt and Christopher Kindl joined Vercel Design Engineering (Vercel Dashboard, v0). Blog counts: 16k+ stars, 300k monthly downloads, 5.5M installs (these are the npm-era numbers; the copy-paste repo has 3,665 stars).
- **Status read:** not deprecated, not archived, but effectively in maintenance. npm dist-tags show abandoned branches: `beta-tremor-v4` (4.0.0-beta-tremor-v4.4), `beta-headlessui`, `beta-typescript-rollup` — **there is no npm v4**; the v4 effort became the copy-paste line. Treat Tremor as a **source of good dashboard source code to own**, not a dependency to track.
- **License nuance:** repo and npm 3.18.7 say Apache-2.0 (earliest npm versions were MIT); Vercel's post says MIT for Blocks. Both are permissive; keep the NOTICE/attribution if you vendor files.

## Setup in Next.js App Router + Tailwind v4
Use the copy-paste line only. From tremor.so/docs/getting-started/installation/next:
```bash
# docs scaffold on Next 14.2.28 then upgrade Tailwind; on Next 15/16 Tailwind v4 is already the default
npx create-next-app@14.2.28 my-project --ts --tailwind --eslint --app --src-dir
npx @tailwindcss/upgrade
npm install tailwind-variants clsx tailwind-merge @remixicon/react
npm install -D @tailwindcss/forms
npm install geist                         # optional font used by the docs
npm install recharts                      # only if you copy chart components
npm install @radix-ui/react-hover-card    # Tracker; each component lists its own Radix dep
```
`src/app/globals.css` (shape per docs): `@import "tailwindcss";` · `@plugin "@tailwindcss/forms";` · a `dark` `@custom-variant` · an `@theme` block of animation tokens (hide, slide-down/up/left/right-and-fade, accordion open/close, dialog + drawer) with matching `@keyframes`.
`<html className="antialiased dark:bg-gray-950">` — docs: "For all examples, we use bg-gray-950 as the overall background color."

Utilities you copy to `src/lib/utils.ts` (names verified, bodies summarized):
- `cx(...args)` = `twMerge(clsx(...args))` — Tremor's `cn`.
- `focusRing` = `"outline outline-offset-2 outline-0 focus-visible:outline-2"` + `outline-blue-500 dark:outline-blue-500`.
- `focusInput` (blue ring + border on focus), `hasErrorInput` (red border + ring, dark variants).
`src/lib/chartUtils.ts`: `chartColors` (9 keys: **blue, emerald, violet, amber, gray, cyan, pink, lime, fuchsia**, each with `bg`/`stroke`/`fill`/`text` class strings), `AvailableChartColors`, `constructCategoryColors`, `getColorClassName`, `getYAxisDomain`, `hasOnlyOneValueForKey`.
Charts are Recharts → mark the file `"use client"`; render cards/KPIs as Server Components and pass data down.

## Token system (exact CSS vars/Tailwind tokens and roles; dark mode mechanism)
**Copy-paste line: no custom tokens.** It styles with stock Tailwind palette utilities and `dark:` variants (class strategy via the `dark` custom variant). Effective roles, read from source:
- Page bg: `dark:bg-gray-950` · Card: `bg-white dark:bg-[#090E1A]`, `border-gray-200 dark:border-gray-900`
- Tooltip (inverted): `bg-gray-900 dark:bg-gray-50`, `text-white dark:text-gray-900`
- Focus: `outline-blue-500` (both modes) · Neutral fill (Tracker default): `bg-gray-400 dark:bg-gray-400`
- Categorical series: the 9 `chartColors` keys above, in that order (`AvailableChartColors`).

**npm v3 line: semantic tokens in `tailwind.config.ts`** (used as `bg-tremor-background`, `text-tremor-content-strong`, `dark:bg-dark-tremor-brand`, …):

| Role | `tremor` (light) | `dark-tremor` |
|---|---|---|
| brand faint/muted/subtle/DEFAULT/emphasis/inverted | blue-50 / blue-200 / blue-400 / blue-500 / blue-700 / white | #0B1229 / blue-950 / blue-800 / blue-500 / blue-400 / blue-950 |
| background muted/subtle/DEFAULT/emphasis | gray-50 / gray-100 / white / gray-700 | #131A2B / gray-800 / gray-900 / gray-300 |
| border · ring | gray-200 · gray-200 | gray-800 · gray-800 |
| content subtle/DEFAULT/emphasis/strong/inverted | gray-400 / gray-500 / gray-700 / gray-900 / white | gray-600 / gray-500 / gray-200 / gray-50 / gray-950 |

Radius `tremor-small` .375rem · `tremor-default` .5rem · `tremor-full` 9999px. Type `tremor-label` .75/1rem · `tremor-default` .875/1.25rem · `tremor-title` 1.125/1.75rem · `tremor-metric` 1.875/2.25rem. Shadows `tremor-input` (1px/2px @5%), `tremor-card`, `tremor-dropdown` (two-layer @10%). A `safelist` regex covers bg/text/border (+hover, `data-[selected]`) and ring/stroke/fill across all palette families 50–950 — because chart colors are passed as strings at runtime and the JIT can't see them. **That 4-level content ramp (subtle → default → emphasis → strong) is the most portable idea in Tremor.**

## Signature components & patterns worth replicating (KPI cards, charts, trackers — concrete values: radius, spacing, type, color)
- **Card** (verified source): `relative w-full rounded-lg border p-6 text-left shadow-xs` + bg/border above. Radius 0.5rem, padding 1.5rem, 1px border, near-flat shadow. `asChild` via Radix `Slot`. The dark card is *one step lighter than the page* (#090E1A on gray-950) — elevation by luminance, not shadow.
- **KPI card pattern** (composition inferred, not fetched; sizes are the verified npm token scale): label `tremor-default`/`text-tremor-content` → metric `tremor-metric` (30px/36px) `text-tremor-content-strong` font-semibold → delta badge / sub-line in `tremor-label`. Three type steps, nothing else.
- **Tracker** (verified source): root `group flex h-8 w-full items-center` (32px tall). Each block: `size-full overflow-hidden px-[0.5px] sm:px-px` with `first:rounded-l-[4px] first:pl-0 last:rounded-r-[4px] last:pr-0`; inner fill `rounded-[1px]`; `hover:opacity-50` when `hoverEffect`. Gaps are *padding on the block*, not `gap` — so the bar's outer ends stay square-to-the-edge and only the ends round. Tooltip: Radix HoverCard, `side="top"`, `sideOffset={10}`, zero delays, `rounded-md px-2 py-1 text-sm shadow-md`. API: `data: {key?, color?, tooltip?}[]`, `defaultBackgroundColor` (default `"bg-gray-400 dark:bg-gray-400"`), `hoverEffect` (default false). Docs' responsive trick: render 90 / 60 / 30 blocks at lg / sm / base by slicing data (`hidden w-full lg:flex` etc.).
- **Chart color discipline:** fixed 9-hue order, each hue exposed as bg/stroke/fill/text so legend dot, line and label always match.
- **Other catalog components** (names from prior knowledge, NOT seen in this run's fetches — UNVERIFIED, check tremor.so nav before citing): AreaChart, BarChart, LineChart, DonutChart, BarList, CategoryBar, ProgressBar, ProgressCircle, SparkChart family.

## Replicate without the dependency (2–4 real working recipes: plain CSS token block + e.g. KPI tile, tracker bar, spark bar in plain HTML/CSS/inline SVG)
Hex values below are standard Tailwind v3 palette hexes chosen to mirror Tremor's roles (not copied from Tremor source); #090E1A and #131A2B are Tremor's own.
```css
:root{
  --t-page:#f9fafb; --t-card:#fff; --t-border:#e5e7eb;
  --t-subtle:#9ca3af; --t-content:#6b7280; --t-emph:#374151; --t-strong:#111827;
  --t-brand:#3b82f6; --t-ok:#059669; --t-warn:#ca8a04; --t-bad:#dc2626; --t-neutral:#9ca3af;
  --t-radius:.5rem; --t-pad:1.5rem; --t-label:.75rem/1rem; --t-metric:1.875rem/2.25rem;
}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){
  --t-page:#030712; --t-card:#090E1A; --t-border:#111827;
  --t-subtle:#4b5563; --t-content:#6b7280; --t-emph:#e5e7eb; --t-strong:#f9fafb;}}
:root[data-theme="dark"]{--t-page:#030712; --t-card:#090E1A; --t-border:#111827;
  --t-subtle:#4b5563; --t-content:#6b7280; --t-emph:#e5e7eb; --t-strong:#f9fafb;}
body{background:var(--t-page);color:var(--t-emph);-webkit-font-smoothing:antialiased}
.card{position:relative;background:var(--t-card);border:1px solid var(--t-border);
  border-radius:var(--t-radius);padding:var(--t-pad);box-shadow:0 1px 2px rgb(0 0 0/.05)}
```
**1 · KPI tile** (3-step type scale, delta carries text + sign, not color alone):
```html
<section class="card kpi" aria-labelledby="k1">
  <p id="k1" class="kpi-label">Qualified calls / week</p>
  <p class="kpi-metric">14</p>
  <p class="kpi-delta up"><span aria-hidden="true">▲</span> +3 vs last week</p>
</section>
<style>
.kpi-label{font:500 .875rem/1.25rem system-ui;color:var(--t-content);margin:0}
.kpi-metric{font:600 var(--t-metric) system-ui;color:var(--t-strong);margin:.25rem 0 0;
  font-variant-numeric:tabular-nums}
.kpi-delta{font:500 var(--t-label) system-ui;margin:.5rem 0 0}
.kpi-delta.up{color:var(--t-ok)} .kpi-delta.down{color:var(--t-bad)}
</style>
```
**2 · Tracker bar** (Tremor geometry: 32px tall, half-pixel side padding, 4px outer radius, 1px inner radius; native `title` + a text summary instead of HoverCard so it works on touch/WebKit):
```html
<div class="tracker" role="img" aria-label="Uptime last 30 days: 28 ok, 1 warn, 1 down">
  <span class="ok" title="Oct 1 · ok"></span><span class="ok" title="Oct 2 · ok"></span>
  <span class="warn" title="Oct 3 · degraded"></span><span class="bad" title="Oct 4 · down"></span>
  <span title="Oct 5 · no data"></span>
</div>
<style>
.tracker{display:flex;height:2rem;width:100%}
.tracker>span{flex:1;padding:0 .5px;display:block}
.tracker>span:first-child{padding-left:0} .tracker>span:last-child{padding-right:0}
.tracker>span::before{content:"";display:block;height:100%;border-radius:1px;background:var(--t-neutral)}
.tracker>span:first-child::before{border-radius:4px 1px 1px 4px}
.tracker>span:last-child::before{border-radius:1px 4px 4px 1px}
.tracker>.ok::before{background:var(--t-ok)} .tracker>.warn::before{background:var(--t-warn)}
.tracker>.bad::before{background:var(--t-bad)}
@media (min-width:640px){.tracker>span{padding:0 1px}}
@media (hover:hover){.tracker>span:hover::before{opacity:.5}}
</style>
```
**3 · Spark bars** (inline SVG, no chart lib; scale in the viewBox, last bar emphasized):
```html
<svg class="spark" viewBox="0 0 70 24" preserveAspectRatio="none" role="img"
     aria-label="Daily reach, 7 days, latest 1.9k, up from 1.1k">
  <rect x="0"  y="14" width="8" height="10" rx="1"/><rect x="10" y="11" width="8" height="13" rx="1"/>
  <rect x="20" y="16" width="8" height="8"  rx="1"/><rect x="30" y="9"  width="8" height="15" rx="1"/>
  <rect x="40" y="12" width="8" height="12" rx="1"/><rect x="50" y="6"  width="8" height="18" rx="1"/>
  <rect x="60" y="2"  width="8" height="22" rx="1" class="now"/>
</svg>
<style>.spark{width:5rem;height:1.5rem;fill:var(--t-subtle)} .spark .now{fill:var(--t-brand)}</style>
```
Height = `round(v / max * 22)`, `y = 24 - height`; compute server-side or in 3 lines of vanilla JS.
**4 · Category bar** (segmented share, pure CSS; legend carries the numbers in text):
```html
<div class="cat" role="img" aria-label="Pipeline mix: brokerage 61%, title 24%, other 15%">
  <i style="flex:61;background:var(--t-brand)"></i><i style="flex:24;background:var(--t-ok)"></i>
  <i style="flex:15;background:var(--t-neutral)"></i>
</div>
<ul class="cat-legend"><li>Brokerage 61%</li><li>Title 24%</li><li>Other 15%</li></ul>
<style>.cat{display:flex;height:.5rem;gap:2px}.cat>i{border-radius:2px}
.cat-legend{display:flex;gap:1rem;list-style:none;padding:0;margin:.5rem 0 0;font:var(--t-label) system-ui;color:var(--t-content)}</style>
```

## Gotchas
- **Two incompatible lines share one name.** Any snippet using `text-tremor-content`, `bg-tremor-background` or `import { … } from "@tremor/react"` is the Tailwind-v3 npm line; it will not theme under Tailwind v4 without porting the `tailwind.config` tokens into `@theme`. Copy-paste snippets use plain `gray-*` classes.
- **npm 3.18.7 declares `react ^18.0.0`** — Next 15/16 ships React 19, so expect peer-dependency conflicts (`--legacy-peer-deps`). Another reason to stay off the npm package.
- **Dynamic color strings are invisible to Tailwind's scanner.** npm needed a safelist; copy-paste `chartColors` keeps full literal class strings in a map. If you add a hue, write the literal classes — never build `bg-${c}-500`.
- **HoverCard tooltips are hover-only.** On touch (Capacitor/WebKit, phones) Tracker tooltips don't open; blocks are a few px wide — far below a 48px target. Provide a text summary/table; never let the tracker be the only carrier of the data (WCAG 1.4.1 color-alone, 2.5.8 target size).
- **Recharts = client components + SVG weight.** Every chart file needs `"use client"`; dense cockpits with dozens of charts pay hydration cost. Spark/tracker visuals don't need Recharts at all (recipes above).
- **Default focus/brand is blue-500.** For dark/cinematic surfaces retheme `focusRing` and `chartColors` once in `src/lib`, not per component.
- **Maintenance risk:** last repo push 2025-10-10. You own the copied code — upstream fixes are unlikely; pin the Radix/Recharts versions you tested.

## Use / don't use (for Kenneth's stack)
- **Use (copy-paste line, selectively)** for internal Next.js + Tailwind v4 cockpits (/dash, Lambo board, /markets, WSO): Card, Tracker, BarList, CategoryBar, chart wrappers + `chartUtils.ts` give a dense, quiet dashboard grammar fast. Copy individual files; don't adopt wholesale. Pairs fine with shadcn (both Radix + `cx`/`cn`) — standardize on one class-merge helper.
- **Don't use `@tremor/react`** anywhere new: Tailwind v3 only, React 18 peer range, frozen.
- **Alt. Ego (vanilla HTML/CSS/JS on Capacitor):** no Tremor at all — it's React. Steal the geometry and type scale via the recipes above; CSS-only motion; 48px tap zones around any tracker/spark (wrap in a full-row button that opens a detail sheet).
- **Production Alt. Ego / PropSignal UI:** prefer recipes + own components over vendored Recharts unless a real interactive chart is needed.
- **Not a fit** for cinematic marketing visuals — Tremor's aesthetic is deliberately flat/gray; treat it as the data layer, put motion/atmosphere around it.

**UNVERIFIED this run:** npm 3.18.7 publish date; catalog component names beyond Card/Tracker; KPI-card composition; "Next 15/16 ships React 19" (general knowledge); exact `globals.css` keyframe/token values; whether copy-paste chart components target Recharts 2 or 3; props of AreaChart/BarChart/BarList/CategoryBar/SparkChart/ProgressCircle; exact box-shadow values of `tremor-card`/`tremor-dropdown`; whether Vercel ported any Tremor code into shadcn/v0; Tailwind hex values in recipes (standard v3 palette, not re-fetched).

## Sources (URLs actually fetched)
- https://registry.npmjs.org/@tremor/react/latest — version 3.18.7, Apache-2.0, peers, deps, repo `tremor-npm`
- https://registry.npmjs.org/@tremor/react — dist-tags (beta-tremor-v4 etc.), maintainers, early MIT (page truncated)
- https://api.github.com/repos/tremorlabs/tremor — description, stars, pushed_at, license, not archived
- https://tremor.so/docs/getting-started/installation/next — copy-paste setup, deps, utils, chartColors
- https://npm.tremor.so/docs/getting-started/installation — npm v3 setup + `tremor`/`dark-tremor` tokens
- https://tremor.so/docs/visualizations/tracker — Tracker source classes + API
- https://raw.githubusercontent.com/tremorlabs/tremor/main/src/components/Card/Card.tsx — Card classes
- https://vercel.com/blog/vercel-acquires-tremor — 2025-01-22, MIT Blocks, team, counts
