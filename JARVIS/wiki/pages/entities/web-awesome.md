---
title: Web Awesome (formerly Shoelace)
type: entity
created: 2026-10-17
last_updated: 2026-10-18
sources: [2026-10-18-vision-ui-libraries-knowledge-base, 2026-10-17-vision-ui-libraries-batch-4]
tags: [ui-libraries, software, frontend]
status: stub
---

# Web Awesome (formerly Shoelace)

Software. Layer: **framework-agnostic web components** (see [[ui-library-layers]]).

## What the wiki knows about it

- **Status (verified 2026-10-17):** `@awesome.me/webawesome` 3.14.0; Shoelace archived (2.20.1 final). Status lines are perishable; re-verify quarterly. ([[2026-10-17-vision-ui-libraries-batch-4]])
- **License:** MIT for 73 components; Pro (17 tags, 8 themes) paid.
- **Worth taking:** No-build adopt via vendored `dist-cdn/`; theme through semantic `--wa-color-brand-fill-loud` tokens; patch reduced-motion and 43px controls. Use for closed widgets; Zag for own-markup surfaces.

Full reference: `.claude/skills/ui-libraries/references/web-awesome.md` (operational, not wiki).

## Connections

- [[jarvis]] — hosts the `ui-libraries` skill that carries the full reference (entity)
- [[alt-ego]] — production surface (entity)
- [[2026-10-17-vision-ui-libraries-batch-4]] — founding source

## Contradictions

- **Dialog ownership in Alt. Ego.** 2026-10-17 ([[2026-10-17-vision-ui-libraries-batch-4]]) said [[web-awesome]] handles closed widgets such as the dialog and [[ark-ui-zag]] handles own-markup surfaces. 2026-10-18 ([[2026-10-18-vision-ui-libraries-knowledge-base]]) says **Zag owns the dialog** in Alt. Ego (PRISM spike 10-17, ship with conditions, dialog + tabs bundle 23.3 KB gz), under one dialog engine per app; Web Awesome's dialog and drawer are out and it returns only for widgets Zag lacks. The earlier claim is kept above, not overwritten.

## Agent research feeds

- [[2026-10-18-vision-ui-libraries-knowledge-base]] — Per this source, Web Awesome's dialog and drawer are out in [[alt-ego]] (Zag owns the dialog); it returns only for widgets Zag lacks.
