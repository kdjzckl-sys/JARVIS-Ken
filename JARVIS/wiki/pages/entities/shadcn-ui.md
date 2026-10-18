---
title: shadcn/ui
type: entity
created: 2026-10-16
last_updated: 2026-10-18
sources: [2026-10-18-vision-ui-libraries-knowledge-base, 2026-10-17-vision-ui-libraries-batch-4, 2026-10-16-vision-ui-libraries-landscape]
tags: [ui-libraries, software, frontend]
status: stub
---

# shadcn/ui

Software. Layer: **Tailwind component kit (distribution system)** (see [[ui-library-layers]]).

## What the wiki knows about it

- **Status (verified 2026-10-16):** CLI `shadcn` 4.22.0, very active. Status lines are perishable; re-verify quarterly. ([[2026-10-16-vision-ui-libraries-landscape]])
- **License:** MIT.
- **Worth taking:** Copy-in source + registry CLI; OKLCH semantic tokens; default base Base UI since 2026-07 (Radix and React Aria selectable); 8 visual styles.

Full reference, with setup, tokens and vanilla recipes: `.claude/skills/ui-libraries/references/shadcn.md` (operational, not wiki).

- **Batch 4:** shadcn's Data Table builds on [[tanstack-table]], which went to v9 and broke the v8 API. Check that any copied snippet is v9. ([[2026-10-17-vision-ui-libraries-batch-4]])

## Connections

- [[jarvis]] — hosts the `ui-libraries` skill that carries the full reference (entity)
- [[auctus-systems-and-ops]] — Next.js production / marketing / dashboards that adopt or borrow from it (entity)
- [[2026-10-16-vision-ui-libraries-landscape]] — founding source

## Agent research feeds

- [[2026-10-18-vision-ui-libraries-knowledge-base]] — shadcn's Data Table docs moved to TanStack v9; its own docs show the `Date`-at-midnight-UTC off-by-one-day symptom behind the three-text-field birth-date rule.
