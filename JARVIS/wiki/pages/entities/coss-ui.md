---
title: coss ui (formerly Origin UI)
type: entity
created: 2026-10-16
last_updated: 2026-10-16
sources: [2026-10-16-vision-ui-libraries-landscape]
tags: [ui-libraries, software, frontend]
status: stub
---

# coss ui (formerly Origin UI)

Software. Layer: **Tailwind component kit on Base UI** (see [[ui-library-layers]]).

## What the wiki knows about it

- **Status (verified 2026-10-16):** renamed from Origin UI, owned by Cal.com; legacy Radix set frozen. Status lines are perishable; re-verify quarterly. ([[2026-10-16-vision-ui-libraries-landscape]])
- **License:** MIT only in `apps/origin` + `apps/ui`; rest of repo AGPL-3.0.
- **Worth taking:** Alpha borders, wrapper `:has()` focus ring, width-stable loading button, CSS-only timeline fill. Controls 34-36px, so raise to 48.

Full reference, with setup, tokens and vanilla recipes: `.claude/skills/ui-libraries/references/origin-ui.md` (operational, not wiki).

## Connections

- [[jarvis]] — hosts the `ui-libraries` skill that carries the full reference (entity)
- [[auctus-systems-and-ops]] — Next.js production / marketing / dashboards that adopt or borrow from it (entity)
- [[2026-10-16-vision-ui-libraries-landscape]] — founding source
