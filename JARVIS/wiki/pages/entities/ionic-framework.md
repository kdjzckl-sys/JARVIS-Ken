---
title: Ionic Framework
type: entity
created: 2026-10-17
last_updated: 2026-10-18
sources: [2026-10-18-vision-ui-libraries-knowledge-base, 2026-10-17-vision-ui-libraries-batch-4]
tags: [ui-libraries, software, frontend]
status: stub
---

# Ionic Framework

Software. Layer: **Capacitor mobile UI (web components)** (see [[ui-library-layers]]).

## What the wiki knows about it

- **Status (verified 2026-10-17):** `@ionic/core` 9.0.8 (v9 2026-08-19; Capacitor 7+, iOS 16+); OutSystems. Status lines are perishable; re-verify quarterly. ([[2026-10-17-vision-ui-libraries-batch-4]])
- **License:** MIT.
- **Worth taking:** Don't adopt as shell; at most `ion-modal` sheet (~38 KB gz). Steal the safe-area variable pattern; call `@capacitor/app` / `@capacitor/keyboard` directly for back and keyboard.

Full reference: `.claude/skills/ui-libraries/references/ionic.md` (operational, not wiki).

## Connections

- [[jarvis]] — hosts the `ui-libraries` skill that carries the full reference (entity)
- [[alt-ego]] — production surface (entity)
- [[2026-10-17-vision-ui-libraries-batch-4]] — founding source

## Agent research feeds

- [[2026-10-18-vision-ui-libraries-knowledge-base]] — Ionic 9 needs iOS 16+, so it is blocked at [[alt-ego]]'s 15.0 floor ([[ios-deployment-floor]]).
