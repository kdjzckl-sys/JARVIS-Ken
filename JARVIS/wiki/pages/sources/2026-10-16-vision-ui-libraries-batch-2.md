---
title: Vision — UI libraries batch 2 (what a vanilla app can adopt)
type: source
created: 2026-10-16
last_updated: 2026-10-16
sources: []
raw: raw/agents/vision/2026-10-16-ui-libraries-batch-2.md
source_id: 2026-10-16-vision-ui-libraries-batch-2
author: vision lane (JARVIS session; 5 single-library research agents, synthesized)
published: 2026-10-16
tags: [ui-libraries, frontend, alt-ego, auctus, jarvis, vanilla-js, charts]
status: draft
---

# Vision — UI libraries batch 2

The follow-up to [[2026-10-16-vision-ui-libraries-landscape]]. It covers five libraries. Every package version was re-checked against npm the
same day, and Pico's archive status was confirmed through the GitHub API. Full references:
`.claude/skills/ui-libraries/references/` (`ark-zag`, `open-props`, `pico`, `mantine`, `recharts`).

## Key claims

- **load-bearing** — **[[alt-ego]] can adopt a headless library.** [[ark-ui-zag]] ships an official vanilla
  adapter (`@zag-js/vanilla` 1.46.0, MIT). In a single HTML file, a Zag dialog rendered with ARIA wired, locked scroll,
  closed on Escape and returned focus to the trigger (headless Chromium; initial focus was inconclusive). Cost is ~7–15 KB
  gzipped per machine. The same machines run in Next.js through Ark UI 5.39.3, so one behavior engine can serve both codebases.
- **load-bearing** — **Adopting it is a supply-chain event.** The npm files use bare imports, so they must be vendored at a
  pinned version into the Capacitor bundle (never a runtime CDN), audited by Ultron, and checked on WebKit hardware.
- **[[pico-css]] is final. The repo was archived 2026-10-04 (2.1.1).** Use it for internal one-file tools on a local copy only.
  Its reduced-motion rule `!important`-overrides all motion, which bans it from Alt. Ego.
- **[[open-props]]**: adopt `easings` + `shadows` only (~8.6 KB raw). Its shadows go dark only under the OS dark-mode
  setting, so a dark app on a light-mode phone gets near-invisible shadows unless `--shadow-color`/`--shadow-strength` are overridden.
  Pin 1.7.23 (v2 is in beta).
- **[[mantine]]** 9.7.2 beats [[shadcn-ui]] only for a *new* operator app that needs three or more of forms, dates, toasts, ⌘K,
  advanced charts, calendar, rich text, dropzone or app shell, with no Tailwind component styling. Version 9 ships an MCP server and
  Claude skills that need a pin + Ultron audit (CLAUDE.md §6).
- **[[recharts]]** 3.10.1 is what shadcn charts wrap. In v3, use `var(--chart-1)` (not `hsl(...)`), and give the container a height or
  the chart renders blank. Avoid 3.0.1. Above ~10k marks (rule of thumb), move to canvas.

## Contradictions

- [[2026-10-16-vision-ui-libraries-landscape]] said Alt. Ego "can only replicate, never import". **Superseded for framework-agnostic, no-build code** (Zag,
  Open Props). It still holds for every React library. [[ui-library-layers]] records both.

## Connections

- [[alt-ego]] — gains its first adoptable behavior layer (entity)
- [[jarvis]] — hosts the `ui-libraries` skill and lane (entity)
- [[auctus-systems-and-ops]] — operator apps and dashboards (Mantine, Recharts, Pico) (entity)
- Libraries (entities): [[ark-ui-zag]] · [[open-props]] · [[pico-css]] · [[mantine]] · [[recharts]]
- [[2026-10-16-vision-ui-libraries-landscape]] — batch 1 · [[ui-library-layers]] — concept updated

## Uncertainty flagged by the agent

- Zag: scroll lock on iOS WKWebView with the keyboard open; initial focus; whether mixed CDN bundles share one core.
- Open Props: whether Tailwind v4 default theme names collide with its tokens.
- Recharts: the point-count thresholds are rules of thumb, not official limits.
