---
title: Ark UI and Zag.js
type: entity
created: 2026-10-16
last_updated: 2026-10-18
sources: [2026-10-18-vision-ui-libraries-knowledge-base, 2026-10-17-vision-ui-libraries-batch-4, 2026-10-16-vision-ui-libraries-batch-2]
tags: [ui-libraries, software, frontend]
status: stub
---

# Ark UI and Zag.js

Software. Layer: **headless primitives (framework-agnostic state machines)** (see [[ui-library-layers]]).

## What the wiki knows about it

- **Status (verified 2026-10-16):** `@zag-js/core` + `@zag-js/vanilla` 1.46.0, `@ark-ui/react` 5.39.3; Chakra Systems, active. Status lines are perishable; re-verify quarterly. ([[2026-10-16-vision-ui-libraries-batch-2]])
- **License:** MIT.
- **Worth taking:** The only headless library Alt. Ego can **adopt**: official vanilla adapter, dialog tested working in a single HTML file, ~7–15 KB gz per machine. Same machines in Next.js through Ark. Zag rewrites element ids, so style by `data-scope`/`data-part`.

Full reference, with setup, tokens and vanilla recipes: `.claude/skills/ui-libraries/references/ark-zag.md` (operational, not wiki).

- **Split rule (batch 4):** Zag for own-markup / cinematic surfaces (tabs, accordion, menu, popover); [[web-awesome]] for closed widgets. One dialog engine per app. ([[2026-10-17-vision-ui-libraries-batch-4]])

## Connections

- [[jarvis]] — hosts the `ui-libraries` skill that carries the full reference (entity)
- [[alt-ego]] — production surface (entity)
- [[auctus-systems-and-ops]] — operator apps / dashboards / marketing (entity)
- [[2026-10-16-vision-ui-libraries-batch-2]] — founding source

## Contradictions

- **Dialog ownership in Alt. Ego.** 2026-10-17 ([[2026-10-17-vision-ui-libraries-batch-4]]) said [[web-awesome]] handles closed widgets such as the dialog and [[ark-ui-zag]] handles own-markup surfaces. 2026-10-18 ([[2026-10-18-vision-ui-libraries-knowledge-base]]) says **Zag owns the dialog** in Alt. Ego (PRISM spike 10-17, ship with conditions, dialog + tabs bundle 23.3 KB gz), under one dialog engine per app; Web Awesome's dialog and drawer are out and it returns only for widgets Zag lacks. The earlier claim is kept above, not overwritten.

## Agent research feeds

- [[2026-10-18-vision-ui-libraries-knowledge-base]] — Zag owns the dialog in [[alt-ego]] (PRISM spike 10-17, ship with conditions, dialog + tabs bundle 23.3 KB gz). Zag bundles `@floating-ui/dom` ([[floating-ui]]), so never vendor it twice.
