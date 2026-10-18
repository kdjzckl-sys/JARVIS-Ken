---
title: Vision — UI libraries batch 4 (web components, Capacitor UI, data grids, GSAP, icons)
type: source
created: 2026-10-17
last_updated: 2026-10-18
sources: []
raw: raw/agents/vision/2026-10-17-ui-libraries-batch-4.md
source_id: 2026-10-17-vision-ui-libraries-batch-4
author: vision lane (JARVIS session; 6 single-target research agents, synthesized; data-grid recipe type-checked by JARVIS)
published: 2026-10-17
tags: [ui-libraries, web-components, capacitor, data-grids, motion, icons, alt-ego, auctus, jarvis, licensing]
status: draft
---

# Vision — UI libraries batch 4

Follows [[2026-10-16-vision-ui-libraries-landscape]] · [[2026-10-16-vision-ui-libraries-batch-2]] · [[2026-10-16-vision-ui-libraries-batch-3]]. All 14 npm versions were re-checked the same day, and Shoelace's archive was confirmed through the GitHub API. JARVIS
independently type-checked the data-grid recipe (`tsc --strict` against TanStack Table 9.3.1; a planted error was caught). Full
references: `.claude/skills/ui-libraries/references/` (`web-awesome`, `ionic`, `konsta-ui`, `data-grids`, `gsap`, `icons`).

## Key claims

- **load-bearing** — **[[alt-ego]] has two adoptable behavior layers with a split rule.** [[web-awesome]] (MIT, 73 free components,
  no-build through a vendored `dist-cdn/` with no import map, ~47 KB gz for a dialog) handles closed widgets: dialog, drawer, toast, tooltip, select, pickers.
  [[ark-ui-zag]] handles anything that must carry the app's own markup and cinematic CSS. One dialog engine per app.
- **load-bearing** — **[[tanstack-table]] went to v9 (GA 2026-08-04) and broke the v8 API**: `useTable`, explicit `tableFeatures`,
  `sortFn`, `pin('start')`. Most copy-paste table code, possibly including shadcn's Data Table docs, is stale.
- **load-bearing** — **[[gsap]] is free under Webflow's Standard License, with one bar**: no use in no-code visual animation builders that
  compete with Webflow. Commercial sites and reels are fine. Remotion supports GSAP timelines, without plugins.
- [[web-awesome]] gaps found in source: dialog and drawer ignore `prefers-reduced-motion`, and the default control height is 43px (under the 48px floor).
  Theme it through *semantic* tokens; overriding the color scale does nothing. Shoelace is archived (2.20.1 final).
- [[ionic-framework]] 9.0.8: don't use it as the app shell. At most take `ion-modal` as a multi-stop sheet (~38 KB gz). Its 4-line safe-area variable
  pattern is the steal. It does **not** fix the Chromium WebView <140 `env()` 0px bug.
- [[konsta-ui]] 5.5.0 is the fastest route to a few-screen React Capacitor demo. Ionic is the choice when navigation depth is real. Source-measured: iOS
  navbar 44px, tabbar 48/64, list row 52px, large button 48px.
- [[ag-grid]] 36.2.0: Community is MIT. Enterprise is $999 per developer perpetual (with Charts, $1,498) and covers grouping, pivot, server-side rows,
  Excel export, range selection and clipboard.
- Icons: [[lucide-icons]] (ISC + an MIT notice for Feather-derived icons; ship both), [[phosphor-icons]] (6 weights, MIT), [[tabler-icons]] (MIT),
  [[heroicons]] (MIT). A no-build app should use an inline `<symbol>` sprite (~10 KB for 40 icons), never an icon font (~300 KB for Lucide's).

## Connections

- [[alt-ego]] — second adopt candidate + split rule; icons per world (entity)
- [[auctus-systems-and-ops]] — deal book / pipeline tables, marketing motion, the GSAP license bar on client products (entity)
- [[jarvis]] — hosts the skill and lane; the git index-lock incident found during this batch (entity)
- New entities: [[web-awesome]] · [[ionic-framework]] · [[konsta-ui]] · [[tanstack-table]] · [[ag-grid]] · [[gsap]] · [[lucide-icons]] · [[phosphor-icons]] · [[tabler-icons]] · [[heroicons]]
- Touched: [[ark-ui-zag]] · [[shadcn-ui]] · [[motion-js]] · [[ui-library-layers]]

## Contradictions

- **Dialog ownership in Alt. Ego.** 2026-10-17 ([[2026-10-17-vision-ui-libraries-batch-4]]) said [[web-awesome]] handles closed widgets such as the dialog and [[ark-ui-zag]] handles own-markup surfaces. 2026-10-18 ([[2026-10-18-vision-ui-libraries-knowledge-base]]) says **Zag owns the dialog** in Alt. Ego (PRISM spike 10-17, ship with conditions, dialog + tabs bundle 23.3 KB gz), under one dialog engine per app; Web Awesome's dialog and drawer are out and it returns only for widgets Zag lacks. The earlier claim is kept above, not overwritten.

## Uncertainty flagged by the agents

- Whether shadcn's Data Table docs have moved to v9. Web Awesome Pro pricing. Ionic's reduced-motion behavior (not found in source).
- Whether WebKit supports scroll-driven animations (GSAP's CSS-equivalent path) on the iOS versions Alt. Ego targets.
