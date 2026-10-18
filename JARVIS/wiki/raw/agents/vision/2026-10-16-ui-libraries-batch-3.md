---
agent: vision
query: UI libraries batch 3. Chart tiers past Recharts for high-volume cockpits (uPlot, Apache ECharts), and two studied products with no public design system (Linear, Raycast), learned from public evidence for cockpit interaction design
date: 2026-10-16
mode: litreview
domain: software-engineering
top_finding: Charts become three tiers. Recharts under ~10k marks, uPlot (~22 KB gz) for high-rate time series, ECharts (≥177 KB gz even tree-shaken) when the chart type itself is the need. The two studied products give a cockpit interaction grammar. From Raycast, the first action is ↵ and the second is ⌘↵, with one shared shortcut table. From Linear, select the item and then press a one-letter action, with themes generated from three inputs (base, accent, contrast) instead of authored.
applies_to: [auctus, alt-ego, general]
surface: .claude/skills/ui-libraries (references uplot, echarts, linear, raycast)
connects_to: [2026-10-16-ui-libraries-landscape, 2026-10-16-ui-libraries-batch-2, jarvis, auctus-systems-and-ops, alt-ego]
---

# UI libraries, batch 3: chart tiers and two studied products

## Mode
Literature review, one researcher per item. The four npm versions were re-checked the same day
(uplot 1.6.32, echarts 6.1.0, echarts-for-react 3.0.6, @raycast/api 2.8.2). Bundle sizes were measured
locally with esbuild + gzip. Linear's two JS recipes were run in Node. The ECharts TS recipes pass
`tsc --strict` against the 6.1 types. Nothing was run in a browser.

## Answer

**Charts: three tiers.**
- **Recharts** stays the default under ~10k marks (rule of thumb).
- **uPlot** 1.6.32 (MIT, no runtime dependencies, ~22 KB gz) covers high-rate time series from 10k to 100k+ points, many
  charts per page, and single-file tools. uPlot's own benchmark: 166,650 points cold in 25 ms, and streaming 3,600 points at 60fps
  at 10% CPU / 12.3 MB, against Chart.js at 40% / 77 MB and ECharts at 70% / 85 MB. That bench dates from 2023 on v1.6.24 and wasn't re-run. Caveat: npm's
  latest release is 19 months old while GitHub master moves on, and master's docs describe APIs that 1.6.32
  doesn't ship. Pin the version and trust the shipped type definitions.
- **ECharts** 6.1.0 (Apache-2.0; v6 since 2025-07) is for when the chart type itself is the need: candlestick +
  volume with linked dataZoom, heatmap, sankey, treemap, large scatter. It has a built-in `aria` option and decal
  patterns, and can render SVG on the server. Measured bundle sizes, gzipped: full 396 KB, tree-shaken floor 177 KB, finance set 211 KB.
  The CDN `echarts.common.min.js` has no candlestick.

**Linear (studied)**: the redesign post describes three theme inputs (base, accent, contrast) in LCH,
replacing "98 specific variables" per theme. Its marketing-site CSS shows hover appearing instantly and fading out
over .15s, transitions mostly ease-out-quad at .1–.16s, depth from background steps about 1–2% apart in lightness with
shadows off by default, 13px text in dense UI, and a named z-index ladder (command menu 650, under dialogs at 700).
The docs confirm the grammar: J/K to move, X to select, then a one-letter action, with the same action also in ⌘K
and the right-click menu. G-then-letter navigation is unverified because those docs pages returned 404.

**Raycast (studied)**: the API's ActionPanel rule is that the first action runs on ↵ and the second on ⌘↵
(Form: ⌘↵ / ⌘⇧↵). There is one documented shortcut table with destructive actions on ⌃, push/pop
navigation, and a footer bar that shows the current actions and their keys. Store review enforces these
conventions (Verb Noun command names, Title Case actions, loading instead of a "No results" flash), which is
why thousands of third-party extensions feel like one app.

## Implications for Kenneth
- **Cockpits / [[auctus-systems-and-ops]] tools**: Kenny's terminal and the trading-floor sim are uPlot-shaped.
  Wall Street OS candlesticks or heatmaps go to ECharts. A JARVIS-wide command-bar convention (actions[0] = ↵,
  select-then-letter, a key footer) is the transferable build. It's queued for ANVIL, not done.
- **[[alt-ego]]**: Linear's three-input theme generator maps onto the three world accents over one base. For touch,
  tap runs the first action, a sheet replaces ⌘K, and a visible back control replaces Esc.

## Open questions
- Whether Linear's marketing-site tokens match the logged-in app (unverified for both Linear and Raycast).
- uPlot's legend keyboard reachability. ECharts' `appendData` in v6 with `dataset`.
