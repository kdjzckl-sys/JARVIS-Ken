---
title: Recharts
type: entity
created: 2026-10-16
last_updated: 2026-10-16
sources: [2026-10-16-vision-ui-libraries-batch-3, 2026-10-16-vision-ui-libraries-batch-2]
tags: [ui-libraries, software, frontend]
status: stub
---

# Recharts

Software. Layer: **React chart library** (see [[ui-library-layers]]).

## What the wiki knows about it

- **Status (verified 2026-10-16):** 3.10.1, active (canary 3.11). Status lines are perishable; re-verify quarterly. ([[2026-10-16-vision-ui-libraries-batch-2]])
- **License:** MIT.
- **Worth taking:** What shadcn charts wrap: `ChartContainer` → scoped `--color-<key>` vars. v3: `var(--chart-1)`, give the container a height, avoid 3.0.1. Canvas above ~10k marks. Alternatives: visx 4.0.0, Observable Plot 0.6.17.

Full reference, with setup, tokens and vanilla recipes: `.claude/skills/ui-libraries/references/recharts.md` (operational, not wiki).

- **Tier (batch 3):** the bottom of three chart tiers. Above ~10k marks move to [[uplot]] (time series) or [[apache-echarts]] (chart types). ([[2026-10-16-vision-ui-libraries-batch-3]])

## Connections

- [[jarvis]] — hosts the `ui-libraries` skill that carries the full reference (entity)
- [[auctus-systems-and-ops]] — operator apps / dashboards / marketing (entity)
- [[2026-10-16-vision-ui-libraries-batch-2]] — founding source
