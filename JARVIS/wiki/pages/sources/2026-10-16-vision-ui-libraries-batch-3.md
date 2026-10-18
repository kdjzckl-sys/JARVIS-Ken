---
title: Vision — UI libraries batch 3 (chart tiers, Linear and Raycast studied)
type: source
created: 2026-10-16
last_updated: 2026-10-16
sources: []
raw: raw/agents/vision/2026-10-16-ui-libraries-batch-3.md
source_id: 2026-10-16-vision-ui-libraries-batch-3
author: vision lane (JARVIS session; 4 single-item research agents, synthesized)
published: 2026-10-16
tags: [ui-libraries, charts, interaction-design, keyboard, auctus, alt-ego, jarvis]
status: draft
---

# Vision — UI libraries batch 3

Follows [[2026-10-16-vision-ui-libraries-landscape]] and [[2026-10-16-vision-ui-libraries-batch-2]]. Four npm versions were re-checked the same day. Bundle sizes were measured locally with esbuild and gzip.
Linear's two JS recipes were run in Node, and the ECharts TS recipes pass `tsc --strict` against the 6.1 types. Nothing was run in a browser. Full references are in
`.claude/skills/ui-libraries/references/` (`uplot`, `echarts`, `linear`, `raycast`).

## Key claims

- **load-bearing** — **Charts form three tiers.** [[recharts]] under ~10k marks (rule of thumb), [[uplot]] for high-rate time series
  from 10k to 100k+ points (~22 KB gz, no runtime dependencies), and [[apache-echarts]] when the chart *type* is the need (candlestick + volume + linked
  dataZoom, heatmap, sankey). ECharts measured: full 396 KB gz, tree-shaken floor 177 KB, finance set 211 KB.
- **load-bearing** — **[[raycast]]'s ActionPanel rule:** the first action runs on ↵ and the second on ⌘↵ (Form: ⌘↵ / ⌘⇧↵). There's one documented
  shortcut table with destructive actions on ⌃, push/pop navigation, and a footer that shows the current keys. Store review *enforces* the
  conventions, which is why thousands of third-party extensions feel like one app.
- **load-bearing** — **[[linear-app]] generates themes rather than authoring them:** three inputs (base, accent, contrast) in LCH replaced
  "98 specific variables" per theme, according to Linear's redesign post. Turning up contrast gives a high-contrast theme for free.
- Linear's marketing-site CSS: hover appears instantly and fades out over .15s; transitions are mostly ease-out-quad at .1–.16s; depth comes from background
  steps about 1–2% apart in lightness with shadows off by default; a named z-index ladder puts the command menu at 650, under dialogs at 700. Grammar from the docs: J/K to move, X to select,
  then a one-letter action, also reachable through ⌘K and right-click. G-navigation is unverified (those docs returned 404).
- uPlot's own benchmark (2023, v1.6.24, not re-run): 166,650 points cold in 25 ms, and streaming 3,600 points at 60fps at 10% CPU / 12.3 MB,
  against Chart.js at 40% / 77 MB and ECharts at 70% / 85 MB. Its npm release (1.6.32) is 19 months old while master moves, so pin it and trust the
  shipped type definitions.
- ECharts' CDN `common` build has no candlestick. Use the full build for vanilla finance tools.

## Evidence quality

The studied-product values come from **marketing-site** CSS (48 stylesheets for Linear, six for Raycast), not the logged-in
apps. Both references say so. The recipes are clean-room: never Linear's indigo, wordmark or paid fonts, and no Raycast assets.

## How this applies

- **[[auctus-systems-and-ops]] / cockpits**: Kenny's terminal and the trading-floor sim are uPlot-shaped. Wall Street OS candlesticks or
  heatmaps go to ECharts. A JARVIS-wide command-bar convention (first action = ↵, select-then-letter, a key footer) is queued as a build for ANVIL.
- **[[alt-ego]]**: three-input theme generation maps onto the three world accents over one base. On touch, tap runs the first action
  and a sheet replaces ⌘K.

## Connections

- [[jarvis]] — hosts the skill and lane; cockpit command-bar convention target (entity)
- [[auctus-systems-and-ops]] — cockpits, WSO, markets terminal (entity)
- [[alt-ego]] — theme generation, touch transfer (entity)
- New entities: [[uplot]] · [[apache-echarts]] · [[linear-app]] · [[raycast]] · touched: [[recharts]]
- [[2026-10-16-vision-ui-libraries-landscape]] · [[2026-10-16-vision-ui-libraries-batch-2]] · [[ui-library-layers]]

## Uncertainty flagged by the agents

- Marketing-site tokens vs the in-app tokens (both products). uPlot legend keyboard access. ECharts `appendData` with `dataset` in v6.
