---
title: Mantine
type: entity
created: 2026-10-16
last_updated: 2026-10-16
sources: [2026-10-16-vision-ui-libraries-batch-2]
tags: [ui-libraries, software, frontend]
status: stub
---

# Mantine

Software. Layer: **batteries-included React kit** (see [[ui-library-layers]]).

## What the wiki knows about it

- **Status (verified 2026-10-16):** `@mantine/core` 9.7.2; React 19.2+, all client components. Status lines are perishable; re-verify quarterly. ([[2026-10-16-vision-ui-libraries-batch-2]])
- **License:** MIT.
- **Worth taking:** `@mantine/form` + Zod v4 `schemaResolver`; `@mantine/hooks` drops into any shadcn app. Pick over shadcn only for a new operator app needing 3+ heavy widgets. MCP server and Claude skills need an Ultron audit.

Full reference, with setup, tokens and vanilla recipes: `.claude/skills/ui-libraries/references/mantine.md` (operational, not wiki).

## Connections

- [[jarvis]] — hosts the `ui-libraries` skill that carries the full reference (entity)
- [[auctus-systems-and-ops]] — operator apps / dashboards / marketing (entity)
- [[2026-10-16-vision-ui-libraries-batch-2]] — founding source
