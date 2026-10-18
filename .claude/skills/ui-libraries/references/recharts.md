# Recharts — declarative React charting: JSX components over SVG, D3 scales underneath
> Verified 2026-10-16 · `recharts@3.10.1` (latest tag, published 2026-07-25; `3.11.0-canary.6` on canary 2026-10-13) · MIT · community-maintained (PavelVanecek + ckifer ship most 3.x releases), active: minor every 1–2 months

Scope: the LIBRARY. Chart form, color formula, palette and mark specs live in the built-in `dataviz` skill — read that first, then use this file to implement.

## What it is (composition model, rendering, deps)
- **Composition, not config.** A chart is a JSX tree: a chart root (`BarChart`, `LineChart`, `AreaChart`, `PieChart`, `ScatterChart`, …) holding axes, grid, series, `Tooltip`, `Legend`, `Brush`, reference elements. Each series binds to your rows by `dataKey`. No options object.
- **3.0 (2025-06-23) rewrote state management** (migration guide): internal React state broken into small chunks in a Redux store (`@reduxjs/toolkit`, `react-redux`, `reselect`, `immer` are runtime deps of 3.10.1). Practical effects:
  - **Custom components work as children.** In 2.x `<MyCustomAxes/>` returning `<XAxis/><YAxis/>` silently broke; in 3.x it works. `<Customized/>` is now optional.
  - `CategoricalChartState` is gone; internal props (`activeIndex`, Scatter/Area `points`, Legend `payload`) removed. Read state through hooks instead: `useActiveTooltipLabel` (3.0), `useOffset`, `usePlotArea`, `useActiveTooltipDataPoints` (3.1), `useXAxisDomain`, `useYAxisDomain`, `useMargin` (3.2), `useIsTooltipActive`, `useActiveTooltipCoordinate` (3.7), `useXAxisScale` + `getRelativeCoordinate` (3.8).
  - Removed deps `recharts-scale` and `react-smooth` (scales and animation now in-house; `getNiceTickValues` exported from `recharts`). D3 shapes/scales come via `victory-vendor`.
  - Minimums: React ≥16.8, TS ≥5, Node ≥18, ES6 target. Peer range covers React 16–19.
- **Renders SVG** in the DOM. One node per mark, so cost scales with point count (see Performance).
- **3.x feature trail worth knowing:** `responsive` prop on any chart root (3.3, replaces wrapping in `ResponsiveContainer`, which "will continue to work for the life of 3.x"); `zIndex` + `ZIndexLayer`/`DefaultZIndexes` (3.4); Pie `shape` (3.5, deprecates `activeShape`/`inactiveShape`); `BarStack` + ranged stacked bars (3.6); **`Cell` deprecated** in 3.7, to be removed next major — use each element's `shape` prop; typed `data`/`dataKey` generics (3.8); customizable animations (3.9); Legend `position`/`offset` replacing `align`/`verticalAlign`, and `XAxis height="auto"` (3.10).
- **Who wraps it:** shadcn/ui `chart` ("We use Recharts under the hood… We do not wrap Recharts") — now on Recharts v3. Tremor is also Recharts-based (UNVERIFIED this run).

## Setup in Next.js App Router + Tailwind v4 (incl. "use client", ResponsiveContainer/sizing, hydration)
1. `npm i recharts` (or `npx shadcn@latest add chart`, which installs it and writes `components/ui/chart.tsx`).
2. **Every chart file is a Client Component.** shadcn's `chart.tsx` starts with `"use client"`; Recharts uses context, a store, and DOM measurement. Fetch data in a Server Component, pass plain serializable rows as props into the client chart. Never pass functions or Dates across the boundary — format to ISO strings or epoch numbers server-side.
3. **Sizing is the #1 failure.** A responsive chart measures its parent; a parent with no height measures 0 and draws nothing.
   - Recharts 3.3+: `<BarChart data={d} responsive height={300} width="100%">` — no wrapper needed.
   - Legacy/shadcn: `ResponsiveContainer` inside a parent with an explicit height. shadcn's `ChartContainer` renders `ResponsiveContainer initialDimension={{width:320,height:200}}` and its base class is `aspect-video`; the docs say keep a height, `min-h-*`, or `aspect-*` on `ChartContainer` "so `ResponsiveContainer` can measure on first render."
   - Inside CSS grid/flex cockpit tiles give the cell `min-w-0` (or `minmax(0,1fr)` tracks) or the chart can't shrink. (Standard CSS behavior, not Recharts-specific.)
4. **Hydration.** The server has no layout, so responsive charts paint at `initialDimension` (or nothing) and resize after mount. To avoid a jump, give the container a fixed-ratio box (`aspect-[16/9]` or `h-64`) so the frame is stable and only the SVG fills in. Keep `tickFormatter` deterministic — `toLocaleString()` without an explicit locale/timezone differs server vs client. If a chart is heavy and below the fold, `next/dynamic(() => import("./Chart"), { ssr: false })` from inside a Client Component (App Router disallows `ssr:false` in Server Components).
5. **Tailwind v4:** shadcn's container restyles Recharts internals with arbitrary variants on class names, e.g. `[&_.recharts-cartesian-axis-tick_text]:fill-muted-foreground`, `[&_.recharts-cartesian-grid_line[stroke='#ccc']]:stroke-border/50`. Use the same trick for one-off overrides; v4 syntax `fill-(--color-desktop)` reads a CSS variable directly.

## Theming (CSS variables, shadcn ChartConfig mapping to --chart-*)
- Recharts itself takes colors as props (`fill`, `stroke`). Any CSS color string works, including `var(--x)` — so theme by pointing props at variables and flipping the variables on `.dark`.
- **shadcn's pipeline (verified from `chart.tsx`):**
  1. Global tokens in `globals.css`: `--chart-1` … `--chart-5` under `:root` and `.dark` (oklch values in the current docs).
  2. A `ChartConfig` keyed by series: `{ desktop: { label: "Desktop", color: "var(--chart-1)" } } satisfies ChartConfig`. Each entry may carry `label`, `icon`, and either `color` or `theme: { light, dark }`.
  3. `ChartContainer` generates a scoped `<style>`: for each config key it emits `--color-<key>: <color>` under `[data-chart=<id>]`, and for `theme` entries a second block under `.dark [data-chart=<id>]`.
  4. Series reference the scoped var: `<Bar dataKey="desktop" fill="var(--color-desktop)" />`; per-row colors go in data: `{ browser: "chrome", fill: "var(--color-chrome)" }`.
- **v3 upgrade rule from shadcn:** use `var(--chart-1)`, not `hsl(var(--chart-1))` (tokens are now full oklch colors).
- `ChartTooltipContent` / `ChartLegendContent` read labels and colors from the config; props `labelKey`, `nameKey`, `indicator` (`dot` | `line` | `dashed`), `hideLabel`, `hideIndicator`.
- The 5 slots are a starting set, not a palette spec — derive and validate values with the `dataviz` color formula, then write them into `--chart-*`.
- Dark-mode selector is hard-coded `THEMES = { light: "", dark: ".dark" }`. If the app themes via `[data-theme=dark]`, edit that constant in your copy of `chart.tsx`.

## Signature patterns (composed charts, tooltips, brush, synchronized charts, accessibilityLayer)
```tsx
"use client"
import { Area, Bar, CartesianGrid, ComposedChart, Line, XAxis, YAxis } from "recharts"
import { ChartContainer, ChartTooltip, ChartTooltipContent, type ChartConfig } from "@/components/ui/chart"

const config = {
  volume: { label: "Volume", color: "var(--chart-2)" },
  price:  { label: "Price",  color: "var(--chart-1)" },
} satisfies ChartConfig

export function PriceVolume({ rows }: { rows: { t: string; price: number; volume: number }[] }) {
  return (
    <ChartContainer config={config} className="h-64 w-full">
      <ComposedChart data={rows} accessibilityLayer>
        <CartesianGrid vertical={false} />
        <XAxis dataKey="t" tickLine={false} axisLine={false} minTickGap={24} />
        <YAxis yAxisId="px" width="auto" />
        <YAxis yAxisId="vol" orientation="right" hide />
        <Bar yAxisId="vol" dataKey="volume" fill="var(--color-volume)" isAnimationActive={false} />
        <Line yAxisId="px" dataKey="price" stroke="var(--color-price)" dot={false} isAnimationActive={false} />
        <ChartTooltip content={<ChartTooltipContent indicator="line" />} />
      </ComposedChart>
    </ChartContainer>
  )
}
```
- **Composed charts:** mix `Bar`/`Line`/`Area` in `ComposedChart`; dual axes via `yAxisId` (3.x renders multiple Y axes alphabetically by id; `CartesianGrid` needs matching `xAxisId`/`yAxisId` if you change the default, or grid lines vanish). `YAxis width="auto"` (3.0) and `XAxis height="auto"` (3.10) end margin-guessing.
- **Tooltips:** custom `content` receives `TooltipContentProps` (renamed from `TooltipProps` in 3.0). `portal` prop renders the tooltip into any DOM node (useful when the chart sits in an `overflow:hidden` card). Multi-axis charts: `Tooltip axisId` picks the axis it follows. shadcn: `ChartTooltip.defaultIndex` for initial tooltip only — keep a persistent active mark in your own state.
- **Brush:** `<Brush dataKey="t" height={24} />` adds a range slider for long series. Pair with a pre-aggregated dataset; brushing doesn't reduce DOM cost of what is shown.
- **Synchronized charts:** give stacked panels the same `syncId` so hover/brush moves together (`syncId`/`syncMethod` both in the 3.10.1 typings; use `syncMethod="value"` to sync by matching x value instead of index when panels have different row arrays).
- **Stacking:** `stackId` on series; `BarStack` (3.6) for stack-wide `radius`; `reverseStackOrder` restored in 3.5.
- **accessibilityLayer:** **default `true` in 3.x** (was `false` in 2.x). Adds a11y attributes and arrow-key navigation across data points; keyboard input no longer fires `onMouseMove`. It is not a full text alternative — still wrap each chart in a `<figure>` with a `<figcaption>` stating the takeaway, and offer the numbers as a table (visually hidden or a "View data" toggle) for WCAG 2.2 AA 1.1.1. Check 1.4.11 non-text contrast (≥3:1) for lines/bars against the card, and 2.4.7/2.4.11 for a visible focus ring on the focused point (shadcn sets `[&_.recharts-surface]:outline-hidden` — you must restore a focus style yourself).

## Performance + limits (point counts, animation cost, when to switch libraries)
- SVG = one DOM node per bar/dot plus path segments; hover recomputation runs through the store/selectors. 3.9.1 cut ScatterChart hover re-renders from O(n) to O(1), and 3.1.2 added an LRU cache for text measurement — the team is actively attacking this, but SVG node count is the ceiling.
- Working thresholds (heuristic, UNVERIFIED — no official numbers published): lines/areas comfortable to ~5–10k points total per chart with `dot={false}`; bars/scatter comfortable to ~1–2k marks; a cockpit page with 12+ live-updating charts will jank before any single chart does.
- **Turn off animation for dense or live data:** `isAnimationActive={false}` on every series (typed `boolean | 'auto'`, default `"auto"` on `Line` in 3.10.1; animation was rewritten and made customizable in 3.9 — see the animations guide). Animation also hurts `prefers-reduced-motion` users; gate it on that media query.
- Pre-aggregate server-side (LTTB / min-max per pixel bucket) to ≤ ~2× pixel width points. Memoize `data` and inline `content`/`shape` components so props are referentially stable.
- **Switch when:** > ~10k visible marks or streaming at > ~4 Hz → canvas/WebGL (uPlot, ECharts canvas renderer — UNVERIFIED versions, not researched here); bespoke encodings (custom glyphs, non-cartesian layouts, small multiples with shared scales you control) → visx; exploratory/notebook-grade statistical views → Observable Plot.

## Alternatives: visx, Observable Plot (versions, when each wins)
**visx** (`@visx/*@4.0.0`, published 2026-06-11, MIT, Airbnb). Low-level React primitives — `@visx/shape`, `@visx/scale`, `@visx/axis`, plus the higher-level `@visx/xychart` (peers: React 18/19, `@react-spring/web` 9 or 10). You own layout, tooltips, and legends; nothing is styled for you. Wins when the chart is a product surface with a custom visual grammar, when you need tight control over every SVG node for a11y, or when you want D3 math with React rendering and no chart-library state store. Cost: 3–5× the code of a Recharts chart for a standard bar/line.

**Observable Plot** (`@observablehq/plot@0.6.17`, published 2025-02-14, ISC, Observable). Grammar-of-graphics API: `Plot.plot({ marks: [Plot.lineY(data, {x, y})] })` returns an SVG element; framework-agnostic, so in React you mount it in a `useEffect` into a ref. Concise for faceting, binning, regression, and statistical transforms that would be pages of Recharts code. Wins for analysis views, research briefs, and one-off internal tools — and works in vanilla HTML (Alt. Ego tooling) without React. Loses on rich interactivity (tooltips/brush are basic) and has had no release in ~20 months, so treat it as stable-but-quiet.

## Replicate without the dependency (1–2 real inline-SVG recipes for Alt. Ego/one-file tools)
Alt. Ego is vanilla HTML on Capacitor — no React, so no Recharts. These two cover 80% of in-app needs. Colors come from CSS custom properties so light/dark flips for free.

**Sparkline** (trend at a glance, ~1 KB):
```html
<figure class="spark">
  <svg id="spark" viewBox="0 0 120 32" width="120" height="32" role="img" aria-labelledby="spark-t">
    <title id="spark-t"></title>
    <path class="line" fill="none" stroke="var(--chart-1)" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke"/>
    <circle class="end" r="2.5" fill="var(--chart-1)"/>
  </svg>
</figure>
<script>
function sparkline(svg, values, label) {
  const W = 120, H = 32, P = 3;
  const min = Math.min(...values), max = Math.max(...values), span = max - min || 1;
  const x = i => P + (i * (W - 2 * P)) / Math.max(values.length - 1, 1);
  const y = v => H - P - ((v - min) / span) * (H - 2 * P);
  svg.querySelector(".line").setAttribute("d", values.map((v, i) => (i ? "L" : "M") + x(i).toFixed(1) + " " + y(v).toFixed(1)).join(""));
  const end = svg.querySelector(".end"), last = values.length - 1;
  end.setAttribute("cx", x(last)); end.setAttribute("cy", y(values[last]));
  svg.querySelector("title").textContent = `${label}: ${values[0]} to ${values[last]}, low ${min}, high ${max}`;
}
sparkline(document.getElementById("spark"), [4, 6, 5, 8, 7, 9, 12], "Streak, last 7 days");
</script>
```

**Bar chart with a real text alternative** (labels in HTML, so they reflow with Dynamic Type):
```html
<figure class="bars">
  <figcaption id="bars-cap">Sessions per day this week</figcaption>
  <ol class="bars-list" aria-labelledby="bars-cap"></ol>
</figure>
<style>
  .bars-list { list-style: none; margin: 0; padding: 0; display: grid; gap: 6px; }
  .bars-list li { display: grid; grid-template-columns: 3ch 1fr 4ch; align-items: center; gap: 8px; font: 13px/1.2 system-ui; }
  .bars-list svg { width: 100%; height: 14px; display: block; }
  .bars-list rect { fill: var(--chart-1); }
  .bars-list .track { fill: var(--chart-track, color-mix(in oklch, currentColor 10%, transparent)); }
</style>
<script>
function bars(ol, rows) {
  const max = Math.max(...rows.map(r => r.v)) || 1;
  ol.innerHTML = rows.map(r => `<li><span>${r.k}</span>
    <svg viewBox="0 0 100 14" preserveAspectRatio="none" aria-hidden="true">
      <rect class="track" width="100" height="14" rx="3"/><rect width="${(r.v / max * 100).toFixed(1)}" height="14" rx="3"/>
    </svg><span>${r.v}</span></li>`).join("");
}
bars(document.querySelector(".bars-list"), [{k:"Mon",v:3},{k:"Tue",v:5},{k:"Wed",v:2},{k:"Thu",v:6},{k:"Fri",v:4}]);
</script>
```
Why this shape: each value is real text in an ordered list (screen readers read "Mon 3"), the SVG is decorative (`aria-hidden`), and `preserveAspectRatio="none"` stretches bars to any width without re-computing. Escape `r.k` if it can ever hold user input.

## Gotchas
- **Blank chart** = parent height 0. Set `h-*`/`min-h-*`/`aspect-*` on the container, `min-w-0` on grid/flex children.
- **3.0.1 doesn't render in `React.StrictMode`** — pin ≥3.0.2 (release notes). Next.js dev runs StrictMode.
- **Z-order = JSX order** in 3.x (SVG has no z-index); put `Tooltip` below `Legend` in JSX if they overlap, or use the 3.4 `zIndex` prop.
- `Area` with `connectNulls` treats `null` as 0 in 3.x — a gap becomes a dip to zero. Decide deliberately.
- `activeLabel` became `string | number` in 3.5.1 — may break types that assumed string.
- `Cell` is deprecated (3.7); new code uses `shape`. Old shadcn/StackOverflow snippets still use `Cell`.
- Labels/ticks rendered by custom components must be SVG elements (`<text>`, `<g>`), not HTML (3.9.2 docs note). A `Label` inside a custom wrapper needs `displayName = 'Label'`.
- shadcn's `hsl(var(--chart-1))` snippets from 2024 render black under v3 tokens — strip the `hsl()`.
- `ResponsiveContainer` `ref.current.current` removed in 3.0.
- Removing focus outlines (`outline-hidden` in shadcn's container) fails WCAG 2.4.7 once `accessibilityLayer` makes points focusable — add a `:focus-visible` style back.

## Use / don't use
**Use** for Next.js cockpits and dashboards with standard forms (line, area, bar, stacked, composed, pie/radial, scatter, Sankey) at ≤ a few thousand marks per chart, especially with shadcn already in the project — `ChartConfig` + `--chart-*` gives themed, dark-mode-correct charts in minutes and the code stays yours.
**Don't use** for: non-React surfaces (Alt. Ego, one-file HTML tools → inline SVG above or Observable Plot); >10k points or high-frequency streaming (→ canvas/WebGL); custom visual grammars (→ visx); notebook-style statistical exploration (→ Observable Plot); a single sparkline in a stat tile (inline SVG beats shipping a charting runtime plus Redux).

## Sources (URLs actually fetched)
- https://registry.npmjs.org/recharts/latest and https://registry.npmjs.org/recharts (version, license, deps, dist-tags, publish dates)
- https://raw.githubusercontent.com/wiki/recharts/recharts/3.0-migration-guide.md (3.0 breaking changes + new features)
- https://api.github.com/repos/recharts/recharts/releases?per_page=30 (v3.0.0 → v3.10.1 release notes)
- https://raw.githubusercontent.com/shadcn-ui/ui/main/apps/v4/content/docs/components/radix/chart.mdx (source of ui.shadcn.com/docs/components/chart)
- https://raw.githubusercontent.com/shadcn-ui/ui/main/apps/v4/registry/new-york-v4/ui/chart.tsx (ChartContainer / ChartStyle source)
- https://unpkg.com/recharts@3.10.1/types/index.d.ts, …/types/util/types.d.ts, …/types/cartesian/Line.d.ts (confirmed `ComposedChart`, `Brush`, `ResponsiveContainer`, `syncId`, `syncMethod`, `isAnimationActive`)
- https://registry.npmjs.org/@visx/xychart/latest, https://registry.npmjs.org/@visx/shape/latest, https://registry.npmjs.org/@observablehq/plot/latest (+ full docs for publish dates)
