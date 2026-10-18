# Apache ECharts — option-object charting engine on Canvas or SVG (zrender), built for big data and finance chart types
> Verified 2026-10-18 (version re-checked: npm `latest` still 6.1.0; `echarts-for-react` latest still 3.0.6) · `echarts@6.1.0` (npm `latest`, published 2026-05-19; v6.0.0 shipped 2025-07-30; 5.6.0 was the last v5 minor, 2024-12-28) · Apache-2.0 · Apache Software Foundation top-level project, active · deps: `zrender@6.1.0` + `tslib` · **bundle (esbuild 0.24 `--minify`, gzip -9, measured here): full `import * as echarts from 'echarts'` = 396 KB gz / 1.17 MB min; tree-shaken line+grid+canvas = 177 KB gz; candlestick+bar+line+dataZoom+tooltip+aria = 211 KB gz; + heatmap+scatter+sankey+visualMap = 235 KB gz** · official `dist/echarts.min.js` 368 KB gz, `echarts.common.min.js` 240 KB gz, `echarts.simple.min.js` 169 KB gz

Scope: the LIBRARY. Chart form, color formula, palette and mark specs live in the built-in `dataviz` skill — read that first. Siblings: `recharts.md` (SVG/JSX, small data), `uplot.md` (tiny, fastest time-series).

**Read the size line honestly:** the tree-shaking floor is ~177 KB gz because `echarts/core` + zrender is a fixed cost. Tree-shaking saves ~185 KB gz against the full build, but ECharts is never "small". It earns that weight only when you need what it carries.

## What it is
- **One option object, not components.** You build a plain JS object (`xAxis`, `yAxis`, `grid`, `series`, `dataZoom`, `tooltip`, `visualMap`, `dataset`, `aria`…) and call `chart.setOption(option)`. React is only the host; ECharts owns the DOM inside its div. Updates merge by default; `setOption(opt, { notMerge, replaceMerge, lazyUpdate, silent })` controls it (`replaceMerge` and `lazyUpdate` are in the 6.1 types).
- **Two renderers, chosen at `init`:** `renderer: 'canvas'` (default) or `'svg'`. Both ship as `CanvasRenderer` / `SVGRenderer` from `echarts/renderers`. Bundle cost is about the same (211 vs 215 KB gz in the finance build above), so choose on behavior. **Canvas** for many marks, live updates, dataZoom drag (and `useDirtyRect: true` to redraw only changed regions). **SVG** for few marks, crisp print/export, low memory on mobile, and server-side rendering to a string.
- **Init options (verified in `EChartsInitOpts`, 6.1):** `renderer`, `devicePixelRatio`, `useDirtyRect`, `useCoarsePointer`, `pointerSize`, `ssr`, `width`, `height`, `locale`.
- **Chart catalog, as exported from `echarts/charts` in 6.1.0:** Bar, Boxplot, Candlestick, Chord, Custom, EffectScatter, Funnel, Gauge, Graph, Heatmap, Line, Lines, Map, Parallel, PictorialBar, Pie, Radar, Sankey, Scatter, Sunburst, ThemeRiver, Tree, Treemap. For finance: Candlestick (OHLC), Bar (volume), Line (MAs, curves), Heatmap (correlation matrix, sector grid on a `calendar` or cartesian), Scatter (risk/return, 100k+ points with `large`), Sankey (M&A flows, sources and uses), Treemap (market map), Boxplot (return distributions), Custom (anything else, e.g. order-book depth).
- **New in v6 (release notes plus exports):** a new default theme; the `chord` series; a `matrix` coordinate system (any series/component can be laid out in matrix or calendar cells, useful for a sector × tenor grid); reusable custom series; and anti-overflow grid layout on by default. `echarts/features` exports `AxisBreak`, `LabelLayout`, `LegacyGridContainLabel`, `ScatterJitter`, `UniversalTransition`. `AxisBreak` installs broken axes: the 6.1 types declare an axis option `breaks?: AxisBreakOption[]` with `{ start, end, gap?, isExpanded? }` plus `breakArea`, and the dist source has break-aware tick pruning (verified in `types/dist/shared.d.ts` and `dist/echarts.js` of the 6.1.0 tarball). That fits overnight or weekend gaps on a value/time axis; rendering was not run.

## Setup
The three TS blocks in this file (component, OHLCV recipe, theme) pass `tsc --strict` (TS 5.6.3, `@types/react@19`) against the `echarts@6.1.0` types. They were not run in a browser.
### Next.js App Router (React 19, TS), tree-shaken, no wrapper
```tsx
"use client";
import { useEffect, useRef } from "react";
import * as echarts from "echarts/core";
import { CandlestickChart, BarChart, LineChart } from "echarts/charts";
import {
  GridComponent, TooltipComponent, DataZoomComponent,
  AxisPointerComponent, AriaComponent, DatasetComponent,
} from "echarts/components";
import { CanvasRenderer } from "echarts/renderers";
import type { ComposeOption } from "echarts/core";
import type { CandlestickSeriesOption, BarSeriesOption, LineSeriesOption } from "echarts/charts";
import type {
  GridComponentOption, TooltipComponentOption, DataZoomComponentOption, AriaComponentOption,
} from "echarts/components";

echarts.use([CandlestickChart, BarChart, LineChart, GridComponent, TooltipComponent,
  DataZoomComponent, AxisPointerComponent, AriaComponent, DatasetComponent, CanvasRenderer]);

export type ECOption = ComposeOption<
  CandlestickSeriesOption | BarSeriesOption | LineSeriesOption |
  GridComponentOption | TooltipComponentOption | DataZoomComponentOption | AriaComponentOption
>;

export function EChart({ option, theme, className }: { option: ECOption; theme?: string; className?: string }) {
  const el = useRef<HTMLDivElement>(null);
  const chart = useRef<echarts.ECharts | null>(null);

  useEffect(() => {                                  // mount once per theme
    if (!el.current) return;
    const c = echarts.init(el.current, theme, { renderer: "canvas", useDirtyRect: true });
    chart.current = c;
    const ro = new ResizeObserver(() => c.resize());
    ro.observe(el.current);
    return () => { ro.disconnect(); c.dispose(); chart.current = null; };
  }, [theme]);

  useEffect(() => {                                  // push data/option changes
    chart.current?.setOption(option, { lazyUpdate: true });
  }, [option]);

  return <div ref={el} className={className ?? "h-[420px] w-full"} />;
}
```
Use it from a Server Component through `next/dynamic(() => import("./EChart"), { ssr: false })` when the page should not pay for ECharts in the server pass, or import it directly: the `"use client"` file never touches `window` outside effects, so it is SSR-safe as written. Give the div an explicit height. ECharts renders nothing into a 0-px box.

### echarts-for-react
`echarts-for-react@3.0.6` (latest, published 2026-01-21) · MIT · peer `react: ^15.0.0 || >=16.0.0`, `echarts: ^3 || ^4 || ^5 || ^6`, so it accepts v6 and React 19. It is a class component (`PureComponent`) that uses `size-sensor` for auto-resize and disposes on unmount. For tree-shaking, import `echarts-for-react/lib/core` and pass your trimmed core as the `echarts` prop: `<ReactEChartsCore echarts={echarts} option={opt} notMerge lazyUpdate />`. The default `echarts-for-react` entry imports the full `echarts` and costs the full 396 KB gz. **Verdict:** usable. The 30-line hook above gives you the same thing with no class component and full control of `dispose`, so prefer the hook in cockpits.

### Vanilla single-file HTML
```html
<div id="c" style="height:420px"></div>
<script src="https://cdn.jsdelivr.net/npm/echarts@6.1.0/dist/echarts.min.js"></script>
<script>
  const chart = echarts.init(document.getElementById('c'), 'dark', { renderer: 'canvas' });
  chart.setOption({ xAxis: { type: 'category', data: ['A','B','C'] }, yAxis: {}, series: [{ type: 'bar', data: [3, 7, 5] }] });
  addEventListener('resize', () => chart.resize());
</script>
```
`echarts.common.min.js` (240 KB gz) installs only Line, Bar, Pie and Scatter, plus grid, tooltip, axisPointer, dataZoom, aria, dataset, legend, title, markers and toolbox (verified from `index.common.js`). It has **no candlestick, heatmap or sankey**, so finance tools need the full `echarts.min.js` (368 KB gz). The `'dark'` theme name is registered in `echarts.js`, `echarts.common.js` and `echarts.simple.js` alike (`registerTheme('dark', theme)` found in all three 6.1.0 dist files).

## Large data + streaming
All names below were confirmed in the 6.1 type definitions (`types/dist/shared.d.ts`).
- **`large: true` + `largeThreshold`** (`SeriesLargeOptionMixin`): on **candlestick, scatter, lines, bar**. Above the threshold ECharts batch-draws marks as one path. You lose per-item styles and per-item emphasis, and tooltip still works via the axis pointer. Default `largeThreshold` in the 6.1.0 dist source: bar 400, scatter 2000, candlestick 600, lines 2000, and `large` only engages when the series has at least that many points. Turn it on for >~5k candles or >~10k scatter points, and set the threshold explicitly rather than rely on these defaults.
- **`progressive` / `progressiveThreshold` / `progressiveChunkMode: 'mod'`** (on every `SeriesOption`): renders in chunks across frames so the main thread does not freeze. `progressive: false` disables it. It shows as a progressive "fill in", so disable it for live tape where you redraw every tick.
- **`sampling`** (`SeriesSamplingOptionMixin`, on Line and Bar): `'none' | 'average' | 'min' | 'max' | 'minmax' | 'sum' | 'lttb' | fn`. Use `'lttb'` for price lines (keeps the shape), `'minmax'` to keep spikes. This is downsampling at render time to pixel width; the data is untouched.
- **`appendData({ seriesIndex, data })`** on the instance: appends without re-processing the whole series. Built for chunked loads of huge scatter/lines sets. In the 6.1.0 source the base `SeriesModel.appendData` appends to the raw data of any series (`Lines` overrides it for flat coord arrays), but a code comment marks dataset-backed append as unsupported (FIXME), `seriesLayoutBy: 'row'` throws, and `ECharts.appendData` notes it does not update axis scale extent. So do not combine it with `dataset`; runtime behavior was not run. For a live tape, the safer pattern is a fixed-length ring buffer plus `setOption({ series: [{ data }] }, { lazyUpdate: true })`, at most once per animation frame.
- **`dataZoom`**: `type: 'inside'` (wheel/drag) plus `type: 'slider'`, both bound to every x axis with `xAxisIndex: [0, 1]`. Use `filterMode: 'filter' | 'weakFilter' | 'empty' | 'none'` (`'none'` is fastest for pure zoom, `'weakFilter'` is the candlestick default in examples), `throttle` (ms), and `start`/`end` (%) to open on the last N bars.
- **Other levers:** `animation: false` on live charts. `hoverLayerThreshold` per series. `useDirtyRect: true` at init. Typed arrays (`Float64Array`) as `data` for scatter/line.

## Finance recipes
### Candlestick + volume + linked dataZoom (data: `[ts, open, close, low, high, vol]`)
```ts
const up = "#22c55e", down = "#ef4444";               // swap for dataviz-validated tokens
export function ohlcvOption(rows: [string, number, number, number, number, number][]): ECOption {
  const t = rows.map(r => r[0]);
  return {
    animation: false,
    aria: { enabled: true, description: "Daily OHLC candlesticks with volume bars below." },
    tooltip: { trigger: "axis", axisPointer: { type: "cross" } },
    axisPointer: { link: [{ xAxisIndex: "all" }] },
    grid: [{ left: 56, right: 16, top: 16, height: "62%" },
           { left: 56, right: 16, top: "78%", height: "14%" }],
    xAxis: [{ type: "category", data: t, boundaryGap: true, axisLabel: { show: false } },
            { type: "category", data: t, gridIndex: 1, boundaryGap: true }],
    yAxis: [{ scale: true, splitNumber: 4 },
            { scale: true, gridIndex: 1, splitNumber: 2, axisLabel: { show: false } }],
    dataZoom: [{ type: "inside", xAxisIndex: [0, 1], start: 70, end: 100, filterMode: "weakFilter" },
               { type: "slider", xAxisIndex: [0, 1], bottom: 4, height: 18 }],
    series: [
      { name: "OHLC", type: "candlestick", large: true, largeThreshold: 2000,
        data: rows.map(r => [r[1], r[2], r[3], r[4]]),          // ECharts order: open, close, low, high
        itemStyle: { color: up, color0: down, borderColor: up, borderColor0: down } },
      { name: "Volume", type: "bar", xAxisIndex: 1, yAxisIndex: 1, large: true,
        data: rows.map(r => ({ value: r[5], itemStyle: { color: r[2] >= r[1] ? up : down } })) },
    ],
  };
}
```
`color`/`borderColor` paint the **rising** candle (close > open), and `color0`/`borderColor0` paint the falling one. Per-item `itemStyle` on volume bars is ignored once `large` kicks in. For a large series, color volume with two stacked series (up/down) or a `visualMap` instead. Add moving averages as `type: "line"` series on axis 0 with `showSymbol: false, sampling: "lttb"`.

### Others, one line each
Correlation heatmap: `type: 'heatmap'` on two category axes plus `visualMap: { min: -1, max: 1 }` (needs `HeatmapChart`, `VisualMapComponent`). Sources and uses or deal flow: `type: 'sankey'` with `data: [{name}]`, `links: [{source, target, value}]`. Risk/return cloud: `type: 'scatter', large: true, symbolSize: 3`.

## Theming for a dark cockpit
Canvas cannot read CSS custom properties, so resolve them to concrete strings before `init`:
```ts
function cssVar(n: string) { return getComputedStyle(document.documentElement).getPropertyValue(n).trim(); }
export function registerCockpitTheme() {
  const fg = cssVar("--fg-muted"), grid = cssVar("--border"), bg = "transparent";
  echarts.registerTheme("cockpit", {
    backgroundColor: bg,
    textStyle: { color: fg, fontFamily: cssVar("--font-mono") || "ui-monospace" },
    color: [cssVar("--series-1"), cssVar("--series-2"), cssVar("--series-3")],
    categoryAxis: { axisLine: { lineStyle: { color: grid } }, splitLine: { lineStyle: { color: grid } } },
    valueAxis:    { axisLine: { lineStyle: { color: grid } }, splitLine: { lineStyle: { color: grid } } },
    tooltip: { backgroundColor: cssVar("--surface-2"), borderColor: grid, textStyle: { color: cssVar("--fg") } },
  });
}
```
Call it once on the client, then `echarts.init(el, "cockpit")`. On a light/dark toggle you can **dispose and re-init** (the hook above does this by keying the effect on `theme`). The 6.1 instance types also declare `chart.setTheme(theme: string | ThemeOption, opts?: SetThemeOpts)` ("update theme … and repaint"), which keeps zoom state; that is verified in the types, but its runtime behavior is untested here. The built-in `'dark'` theme is a decent start. `backgroundColor: 'transparent'` lets the Tailwind surface show through. Theme JSON keys beyond those shown (`categoryAxis`, `valueAxis`, `candlestick`) follow the ECharts theme-builder format; check them against `node_modules/echarts/theme/dark.js`.

## Accessibility (WCAG 2.2 AA)
- **`aria`** (`AriaOption`, verified): `aria: { enabled: true, description?: string, label?: { general, series: { maxCount, single, multiple }, data: { maxCount } }, decal: { show: true, decals? } }`. With `enabled`, ECharts sets an `aria-label` on the chart container. That label is either auto-generated from title, series and data (capped by `maxCount`) or set to your `description`. Requires `AriaComponent` in `echarts.use` when tree-shaking. For candles, write the `description` yourself (range, last close, change), because the auto summary of 500 OHLC tuples is noise.
- **Decal** (`DecalObject`: `symbol`, `symbolSize`, `color`, `backgroundColor`, `dashArrayX/Y`, `rotation`, `maxTileWidth/Height`): `aria.decal.show: true` overlays patterns on bar/pie/area fills so series are distinguishable without color (SC 1.4.1). It is set globally or per series via `itemStyle.decal`.
- **What it does NOT do:** no keyboard focus on data points and no per-point screen-reader navigation (canvas). For AA, pair every chart with a visible text summary or an accessible `<table>` toggle of the same data, and keep the up/down encoding redundant (color plus hollow/filled or plus a sign in the tooltip). Respect `prefers-reduced-motion` by setting `animation: false`.

## Gotchas
- **SSR:** `echarts.init` needs a DOM element. Never call it at module scope or during render, only in `useEffect`. Real server rendering exists: `echarts.init(null, null, { renderer: 'svg', ssr: true, width: 800, height: 400 })` then `chart.renderToSVGString()` (both verified in the 6.1 types), and `chart.dispose()` after. A lightweight `echarts/ssr/client` entry ships in the package for client-side interaction on SSR'd SVG; its types export `hydrate(dom: HTMLElement, options: { on?: { mouseover?, mouseout?, click? } })`, with handlers receiving `{ type, ssrType: 'legend' | 'chart', seriesIndex?, dataIndex?, event }` (verified in `ssr/client/types/index.d.ts`; not run). Use SSR for static report images, OG cards and email, not for live cockpits.
- **Dispose or leak:** every `init` allocates a zrender instance plus listeners. Missing `dispose()` on unmount leaks it, and React 19 StrictMode double-mounts in dev, so the effect cleanup must dispose. Calling `init` twice on the same div warns and reuses the instance; use `echarts.getInstanceByDom(el)` to check.
- **Resize:** ECharts does not watch its container. Use `ResizeObserver` → `chart.resize()`, and add `chart.resize()` after a hidden tab or panel becomes visible, because a chart inited at 0×0 stays blank.
- **Option identity:** passing a new object literal every render re-runs `setOption`. Memoize the option (`useMemo`) and push only `series.data` on ticks.
- **Merge semantics:** removing a series needs `notMerge: true` or `replaceMerge: ['series']`. Otherwise the old series lingers.
- **Bundle:** `import * as echarts from 'echarts'` anywhere in the client graph (including the default `echarts-for-react` entry) pulls the full 396 KB gz. Import only from `echarts/core`, `echarts/charts`, `echarts/components`, `echarts/renderers`, and `echarts/features`. Lazy-load the chart component with `next/dynamic` so the cost lands on the route that needs it.
- **v5 → v6 breaking changes (from the 6.0.0 release notes):** (1) The default theme changed, including the default positions (legend now at the bottom). Restore it with `echarts/theme/v5.js`, and note that v5's `light` theme is now `theme/rainbow.js`. (2) Anti-overflow axis layout is now the default, so axes may shift slightly. Opt out with `grid.outerBoundsMode: 'none'` and `axisLabel.nameMoveOverlap: false`. (3) Rich label styles now inherit plain label styles; opt out with `richInheritPlainLabel: false`. (4) The `center` % base changed on geo/map/graph/tree (`legacyViewCoordSysCenterBase: true`). Kenneth's cockpits should start on v6 and set legend/grid explicitly rather than rely on defaults.
- **6.1.0 (2026-05-19) additions relevant here:** axis `dataMin`/`dataMax` for nice extents, and `containShape` plus `clip` so bar/candlestick/boxplot no longer overflow on any axis type (including category with `boundaryGap: false`).

## Decision rule vs Recharts / uPlot
- **Recharts** when it is a React dashboard with standard forms (line/bar/area/pie), <~10k SVG marks, and you want JSX composition and Tailwind-native styling. It is the cheapest cognitive load. Wall Street OS KPI tiles and pipeline charts belong here.
- **uPlot** when it is a pure time-series (lines/bars on a time axis) at very high point counts or tick rates and bundle size matters, i.e. the live tape sparkline wall in Kenny's terminal. It is far smaller than ECharts but you hand-build candles, tooltips and a11y.
- **ECharts** when you need the **catalog**: real candlestick + volume + linked dataZoom with no plugins, heatmaps, sankey, treemap, 100k-point scatter (`large`), progressive rendering, or SVG/PNG server-rendered report images. Budget 210–240 KB gz per route that uses it. The trading-floor sim and the markets terminal's main chart are the natural fits; a single KPI sparkline is not.
- Never two charting engines on one route without a reason; pick per surface.

## Sources (actually fetched 2026-10-16, plus 2026-10-18 sweep)
- 2026-10-18: https://registry.npmjs.org/echarts/latest, https://registry.npmjs.org/echarts-for-react/latest, and https://registry.npmjs.org/echarts/-/echarts-6.1.0.tgz (unpacked: `dist/echarts*.js`, `types/dist/shared.d.ts`, `types/dist/features.d.ts`, `ssr/client/types/index.d.ts`)
- https://registry.npmjs.org/echarts/latest and https://registry.npmjs.org/echarts (version, license, deps, dist-tags, publish dates)
- https://registry.npmjs.org/echarts-for-react/latest and https://registry.npmjs.org/echarts-for-react (version, peers, date)
- https://api.github.com/repos/apache/echarts/releases (6.1.0 and 6.0.0 notes incl. the v6 breaking-changes list) · https://github.com/apache/echarts/releases
- https://cdn.jsdelivr.net/npm/echarts@6.1.0/dist/echarts.min.js, `echarts.common.min.js`, `echarts.simple.min.js` (sizes measured locally)
- https://cdn.jsdelivr.net/npm/echarts@6.1.0/types/dist/shared.d.ts and `echarts.d.ts` (every option name above)
- `npm i echarts@6.1.0 echarts-for-react@3.0.6` + esbuild 0.24 bundles (tree-shaken sizes, `echarts/charts` exports, `features`, `theme/`, `ssr/client`, `sideEffects`)
