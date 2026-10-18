---
title: TanStack Table (+ TanStack Virtual)
type: entity
created: 2026-10-17
last_updated: 2026-10-18
sources: [2026-10-18-vision-ui-libraries-knowledge-base, 2026-10-17-vision-ui-libraries-batch-4]
tags: [ui-libraries, software, frontend]
status: stub
---

# TanStack Table (+ TanStack Virtual)

Software. Layer: **headless data-grid engine** (see [[ui-library-layers]]).

## What the wiki knows about it

- **Status (verified 2026-10-17):** `@tanstack/react-table` 9.3.1 (v9 GA 2026-08-04); react-virtual 3.14.21. Status lines are perishable; re-verify quarterly. ([[2026-10-17-vision-ui-libraries-batch-4]])
- **License:** MIT.
- **Worth taking:** v9 broke the v8 API (`useTable`, `tableFeatures`, `sortFn`, `pin('start')`). Default for the deal book and the virtualized pipeline; grouping/aggregation free.

Full reference: `.claude/skills/ui-libraries/references/data-grids.md` (operational, not wiki).

## Connections

- [[jarvis]] — hosts the `ui-libraries` skill that carries the full reference (entity)
- [[auctus-systems-and-ops]] — operator apps / dashboards / marketing (entity)
- [[2026-10-17-vision-ui-libraries-batch-4]] — founding source

## Agent research feeds

- [[2026-10-18-vision-ui-libraries-knowledge-base]] — shadcn's Data Table docs moved to TanStack v9 (resolves the batch-4 open question on that point).
