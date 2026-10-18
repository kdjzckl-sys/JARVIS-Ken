# uPlot — tiny, imperative Canvas 2D plotter for time series at tape volume
> Verified 2026-10-16 · `uplot@1.6.32` (npm `latest`, published 2025-03-14; nothing newer on npm) · MIT · single maintainer Leon Sorokin (leeoniya); master is very active (commits on 2026-10-16) but unreleased for ~19 months · dist `uPlot.iife.min.js` 51,081 B min / **~22 KB min+gz** (21,998 B, gzip -9, measured) + `uPlot.min.css` 1,857 B / 766 B gz · zero runtime deps

Scope: the LIBRARY. Chart form, color formula and mark specs live in the built-in `dataviz` skill; the SVG/React default lives in `recharts.md`. Read those first. This file is for when the cockpit outgrows them.

## What it is (canvas 2D, data layout = columnar arrays, what it deliberately doesn't do)
- **Canvas 2D, not SVG, not WebGL.** One `<canvas>` per chart; axes, grid and series are painted, so cost does not scale with DOM nodes. Legend, cursor lines, selection box and title ARE DOM (the legend is a real `<table>`, classes `.u-legend`, `.u-series`, `.u-value`).
- **Imperative and vanilla.** `new uPlot(opts, data, targetEl)`; then mutate with methods: `setData(data, resetScales?)`, `setSize({width,height})`, `setScale(key,{min,max})`, `setSeries(idx,{show,focus})`, `addSeries`/`delSeries`, `setCursor`, `setSelect`, `redraw(rebuildPaths?, recalcAxes?)`, `batch(fn)`, `destroy()`. Coordinate helpers: `posToIdx`, `posToVal`, `valToPos`, `valToIdx`. Statics: `uPlot.sync(key)` (cursor sync across charts), `uPlot.join(tables)` (align unaligned series), `uPlot.paths` (linear/spline/stepped/bars builders), `uPlot.tzDate`, `uPlot.fmtDate`. Extensible via `hooks` and `plugins`.
- **Data = columnar, aligned arrays** (`mode: 1`, the default): `[xs, ys1, ys2, ...]`. x-values must be numbers, unique and ascending; y-values numbers or `null` (gaps; `spanGaps: true` connects them); all arrays equal length. Typed arrays (`Float64Array` etc.) are accepted per `uPlot.d.ts`. `mode: 2` (faceted, per-series x) exists with different cursor/ranging behavior.
- **x is unix SECONDS by default.** `ms?: 1e-3 | 1` ("timestamp multiplier that yields 1 millisecond") switches to ms; or `scales.x.time = false` for plain numbers. For sub-second tape the docs recommend `time: false` with ms offsets, or float seconds like `1575354886.419`.
- **Chart types:** lines, areas, stepped, bars, OHLC (README/keywords), high/low bands, multiple y-axes and scales, log scales, IANA time zones + DST, stacking groups via `opts.stack.groups` (README).
- **Deliberate non-features (README):** no data parsing/aggregation/stats; **no transitions or animations**; **no tick-label collision avoidance**; spline smoothing "strongly discouraged"; **no built-in drag-pan** (add via plugin demos `zoom-wheel`, `zoom-touch`). No pie/donut, treemap, geo, or tooltip component; a hover tooltip is a hook/plugin you write.

## Setup (vanilla single HTML file; React/Next "use client" wrapper with resize + cleanup)
**Vanilla single-file tool** (uPlot's native habitat; the IIFE exposes global `uPlot`):
```html
<link rel="stylesheet" href="https://unpkg.com/uplot@1.6.32/dist/uPlot.min.css">
<script src="https://unpkg.com/uplot@1.6.32/dist/uPlot.iife.min.js"></script>
<div id="chart" style="height:320px"></div>
<script>
  const el = document.getElementById("chart");
  const data = [[1760600000, 1760600060, 1760600120], [101.2, 101.6, 101.1]]; // seconds
  const u = new uPlot({
    width: el.clientWidth, height: el.clientHeight,
    series: [{}, { label: "Last", stroke: "#4cc9f0", width: 1.5 }],
  }, data, el);
  new ResizeObserver(() => u.setSize({ width: el.clientWidth, height: el.clientHeight })).observe(el);
</script>
```
Always load the CSS; without it legend, cursor and overlay layout break. Pin the exact version in the URL.

**Next.js App Router + React 19 + TS.** `npm i uplot@1.6.32` (types ship in `dist/uPlot.d.ts`; ESM entry `dist/uPlot.esm.js`). The dist guards globals with `typeof window` checks (seen in the 1.6.32 build), so a top-level import inside a Client Component should survive SSR; the chart is only constructed in an effect anyway. No official React wrapper; third-party `skalinichev/uplot-wrappers` is listed in the README (not evaluated here). A 30-line wrapper is better than a dependency:
```tsx
"use client";
import { useEffect, useRef } from "react";
import uPlot from "uplot";
import "uplot/dist/uPlot.min.css";

type Props = {
  opts: Omit<uPlot.Options, "width" | "height">; // MEMOIZE: new identity = chart rebuilt
  data: uPlot.AlignedData;
  label: string;                                  // text alternative, see Accessibility
  className?: string;                             // must give the host a real height
  onReady?: (u: uPlot) => void;                   // hand the instance to a streaming loop
};

export function UPlotChart({ opts, data, label, className, onReady }: Props) {
  const hostRef = useRef<HTMLDivElement>(null);
  const plotRef = useRef<uPlot | null>(null);
  const dataRef = useRef(data);

  // declared first: on mount it runs before the create effect and seeds dataRef
  useEffect(() => {
    dataRef.current = data;
    plotRef.current?.setData(data);
  }, [data]);

  useEffect(() => {
    const host = hostRef.current!;
    const size = () => ({
      width: Math.max(1, Math.floor(host.clientWidth)),
      height: Math.max(1, Math.floor(host.clientHeight)),
    });
    const u = new uPlot({ ...opts, ...size() }, dataRef.current, host);
    plotRef.current = u;
    onReady?.(u);
    const ro = new ResizeObserver(() => u.setSize(size()));
    ro.observe(host);
    return () => { ro.disconnect(); u.destroy(); plotRef.current = null; };
  }, [opts, onReady]);

  return <div ref={hostRef} className={className} role="img" aria-label={label} />;
}
```
`width`/`height` are the plot + axes only, **excluding title and legend**. In a fixed-height pane either set `legend: { show: false }` or size a separate inner host, or the legend overflows. StrictMode double-mount is fine because cleanup calls `destroy()` ("destroys DOM, removes resize & scroll listeners").

## Streaming / live updates (setData, append patterns, perf claims)
**Published numbers (README; vendor's own bench, not independently re-run here):**
- Cold start: interactive chart with **166,650 points in 25 ms**, then "scaling linearly at **~100,000 pts/ms**".
- Streaming: "In most sane cases, you can live-stream data with uPlot at 60fps, though it may begin to struggle **beyond 100k in-view points**." Updating **3,600 points at 60fps: 10% CPU, 12.3 MB RAM**, vs Chart.js 40% / 77 MB and ECharts 70% / 85 MB on the same demo.
- Bench table (2023-03-11, Ryzen 7 PRO 5850U, Chrome 113, uPlot **v1.6.24**, not the current release): uPlot 47.9 KB, 34 ms done, heap peak/final 21 MB / 3 MB; Chart.js v4.2.1 254 KB, 38 ms; ECharts v5.4.1 1000 KB, 55 ms, 17 MB / 3 MB; Plotly.js 3600 KB, 310 ms. Note ECharts' heap is comparable; uPlot's lead is size, startup and mousemove cost.
- If CPU pegs near 100%, the README blames CPU rasterization: check `chrome://gpu`, try "Canvas out-of-process rasterization" in `chrome://flags`. Beyond that, reduce update rate or go WebGL (it names webgl-plot, TimeChart, implot).

**Rules for a live tape:**
1. **Never route ticks through React state.** Keep the instance (`onReady`) and push from the socket handler; coalesce to one `setData` per animation frame.
2. **`setData(data, resetScales)`**: default `true` re-ranges scales to the data (what "follow live" wants). Pass `false` when the user has zoomed or paused, or every tick yanks them back.
3. **Keep x strictly ascending.** Two prints in the same timestamp break the contract; merge them (update the last point) or carry ms precision (`ms: 1` or float seconds).
4. **Mutating arrays then calling `redraw()` is not enough**; call `setData()` after any data change (master docs say this explicitly).
5. **Cap the window** and trim in chunks so you don't pay an O(n) `splice` every frame.
```ts
const CAP = 50_000, SLACK = 5_000;
const xs: number[] = [], ys: number[] = [];
let follow = true, queued = false;

function onTick(tSec: number, px: number) {
  if (xs.length && tSec <= xs[xs.length - 1]) ys[ys.length - 1] = px; // same stamp: replace
  else { xs.push(tSec); ys.push(px); }
  if (xs.length > CAP + SLACK) { xs.splice(0, xs.length - CAP); ys.splice(0, ys.length - CAP); }
  if (!queued) { queued = true; requestAnimationFrame(flush); }
}
function flush() { queued = false; plot.setData([xs, ys], follow); } // follow=false while user zooms
```
Multiple panes (price, volume, spread) on one clock: give each `cursor: { sync: { key: "tape" } }` so crosshairs move together. For the trading-floor sim replaying tape at speed multiples, the frame cap (one `setData` per rAF) is what keeps 10x replay from becoming 10x paint cost.

## Theming for a dark cockpit (axes/grid/series stroke options, reading CSS vars at runtime)
Canvas cannot resolve `var(--x)` or Tailwind classes. Read tokens with `getComputedStyle` and pass literal colors. Option names (from `uPlot.d.ts`): axis `stroke` (values + label color), `font`, `labelFont` (canvas font strings), `grid: { show, stroke, width, dash }`, `ticks: { show, stroke, width, dash }`, `border`; series `stroke`, `fill`, `width`, `dash`, `points`, `spanGaps`. Series/axis `stroke`/`fill` also accept a function `(self, idx) => color`.
```ts
function chartTheme(el: HTMLElement) {
  const cs = getComputedStyle(el);
  const v = (n: string) => cs.getPropertyValue(n).trim();
  const font = `12px ${cs.fontFamily}`; // next/font family names are hashed; read, don't hardcode
  const axis: uPlot.Axis = {
    stroke: v("--chart-fg"), font,
    grid: { stroke: v("--chart-grid"), width: 1 },
    ticks: { stroke: v("--chart-grid"), width: 1 },
  };
  return { axes: [axis, axis], series: [{}, { label: "Last", stroke: v("--chart-s1"), width: 1.5 }] };
}
```
Tailwind v4 already emits theme tokens as CSS custom properties, so `--chart-*` can alias `--color-*`. On theme switch, rebuild `opts` (memo keyed on theme) and let the wrapper recreate, or use function strokes over a cached palette plus `u.redraw()`. The DOM layers need CSS, not options: the default `.u-select` is `rgba(0,0,0,0.07)` (invisible on dark) and cursor lines are `1px dashed #607D8B`; override `.u-select`, `.u-cursor-x`, `.u-cursor-y`, `.u-legend` in your stylesheet. Palette and contrast choices: `dataviz` skill.

## Accessibility (canvas has no DOM — table/summary fallback recipe)
The canvas is an image to assistive tech. WCAG 2.2 AA needs (1.1.1) a text alternative, (1.4.1) not color alone, (1.4.11) 3:1 non-text contrast for lines and gridlines that carry meaning.
- **Name it:** `role="img"` + `aria-label` on the host (the wrapper above does this), stating what the chart is: "SPY last price, 1-minute, today".
- **Summarize, don't stream:** a visually hidden `<p>` with last, change, session high/low, updated on a throttle (e.g. every 30–60 s or on user request). Do **not** put a per-tick region under `aria-live`; announcing a tape is hostile. Use `aria-live="polite"` only on discrete events (alert crossed, replay finished).
- **Table fallback:** a "View as table" toggle rendering the last N rows (time, value per series) as a real `<table>` with `<caption>` and `<th scope="col">`, built from the same arrays. For replay tools, the table is also the audit trail.
- **Second series ≠ second color only:** vary `dash` (e.g. `[4, 4]`) and label it in the legend.
- **Keyboard:** the cursor and drag-zoom are pointer-driven. The legend `<th>` toggles series on click; whether it is keyboard-focusable is UNVERIFIED (CSS gives it `cursor: pointer`, nothing implies `tabindex`). Provide your own buttons for series toggles and zoom presets (1D/5D/All via `setScale("x", {min,max})`).
- No animations exist, so `prefers-reduced-motion` has nothing to disable.

## Gotchas
- **Seconds, not ms.** Passing `Date.now()` without `ms: 1` puts every point ~50,000 years out.
- **Unsorted or duplicate x silently corrupts the plot.** Sort and dedupe server-side; `uPlot.join()` aligns series sampled on different clocks.
- **Zero-height host draws nothing.** Give the container a real height; legend/title are outside `height`.
- **New `opts` object every render = destroy + rebuild every render.** Memoize options; push data through `setData`.
- **`setData` default resets zoom.** Pass `false` while the user is inspecting.
- **Master docs are ahead of npm.** `docs/README.md` on master documents `dom` (e.g. `dom: { uplot: false }`), `setPxRatio()`, `cache` / `clearCache()`; none of `setPxRatio` exists in the 1.6.32 `uPlot.d.ts`. Check the `.d.ts` you installed, not GitHub master.
- **Bus factor 1, slow releases.** 1.6.30 (2024-01), 1.6.31 (2024-09), 1.6.32 (2025-03). Pin the exact version; a future 1.7/2.0 may change options (unverified).
- **No tick-label collision avoidance:** long custom labels overlap; tune axis `space`, `size`, `values` formatter, or `rotate`.
- **No tooltips, pan or animations out of the box;** budget a hook/plugin (see `/demos`).
- **Docs are self-described "WIP";** the real API reference is the comments in `dist/uPlot.d.ts` plus the demos.
- **Hidden tabs:** rAF pauses in background tabs, so the buffer keeps growing and the first frame back paints the backlog; the CAP above bounds it.

## uPlot vs Recharts vs ECharts decision rule
- **Recharts** (default, see `recharts.md`): dashboards, KPI panels, mixed chart types, < ~10k marks per chart, React-declarative composition, shadcn/Tremor styling. Stop when SVG node count, not your code, is the bottleneck.
- **uPlot:** time-series/line/area/bar/OHLC where points per chart reach 10k–100k+, updates arrive faster than ~1/s, many charts share one page, or the tool is a single-file vanilla HTML page. Kenny's markets terminal (:3001) and the trading-floor sim (:3043) fit this exactly. Cost: you write tooltips, theming glue and a11y yourself.
- **ECharts:** when you need breadth uPlot refuses (heatmaps, candlestick with brushing/dataZoom UI, treemaps, geo, rich built-in tooltips) at mid-high volume and can afford the bundle (1000 KB in uPlot's 2023 bench for v5.4.1; current size UNVERIFIED this run). Uses ~7x uPlot's CPU on uPlot's own streaming demo.
- **Past uPlot (>100k in-view points at 60fps):** downsample server-side first; if that's not acceptable, WebGL (webgl-plot, TimeChart).
- One page can mix them: Recharts for the summary cards, uPlot for the tape.

## Sources (URLs actually fetched)
- https://registry.npmjs.org/uplot/latest and https://registry.npmjs.org/uplot (version, license, publish times, maintainer, unpacked size 545,468 B)
- https://raw.githubusercontent.com/leeoniya/uPlot/master/README.md (features, non-features, perf claims, bench table)
- https://raw.githubusercontent.com/leeoniya/uPlot/master/docs/README.md (data format, `ms`/`time`, master-only APIs)
- https://unpkg.com/uplot@1.6.32/dist/uPlot.d.ts (method and option names)
- https://unpkg.com/uplot@1.6.32/dist/uPlot.iife.min.js and https://unpkg.com/uplot@1.6.32/dist/uPlot.min.css (sizes measured locally with gzip -9; CSS class defaults)
- https://api.github.com/repos/leeoniya/uPlot/commits?per_page=3 (master activity, latest commit 2026-10-16)
