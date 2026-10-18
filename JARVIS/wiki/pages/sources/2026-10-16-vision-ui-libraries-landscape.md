---
title: Vision — the UI library landscape, October 2026 (batch 1, 16 libraries)
type: source
created: 2026-10-16
last_updated: 2026-10-16
sources: []
raw: raw/agents/vision/2026-10-16-ui-libraries-landscape.md
source_id: 2026-10-16-vision-ui-libraries-landscape
author: vision lane (JARVIS session; 16 single-library research agents, synthesized)
published: 2026-10-16
tags: [ui-libraries, design-systems, frontend, alt-ego, auctus, jarvis, licensing]
status: draft
---

# Vision — the UI library landscape, October 2026

A literature review of 16 UI libraries and design systems, one researcher per
library. Each was checked against npm, the repo's LICENSE file and first-party docs.
The operational output, with per-library references and vanilla code recipes, is the project skill
`.claude/skills/ui-libraries/`. The lane state lives in `areas/learning/ui-libraries/`. This
source page holds the durable claims. Seven of the version numbers were independently re-checked
against the npm registry on the same day, and all seven matched.

## Key claims

- **load-bearing** — **The behavior layer is the valuable part of a UI library.** That means focus traps,
  dismiss layers, roving tabindex, press semantics and gesture physics. Styling is the cheap
  part. Alt. Ego is a vanilla single-document app on Capacitor, so it can only *replicate* this layer, never
  import it. → [[ui-library-layers]]
- **load-bearing** — **shadcn/ui's default primitive base is now Base UI (since 2026-07), not Radix.**
  Radix is "not being deprecated", and React Aria became a third base the same month. Any script that runs
  `init` without choosing silently gets Base UI. (CLI 4.22.0, npm-verified.) → [[shadcn-ui]], [[base-ui]], [[radix-ui]]
- **load-bearing** — **Origin UI became coss ui, owned by Cal.com and built on Base UI.** One repo carries two licenses:
  MIT only in `apps/origin` and `apps/ui`, AGPL-3.0 everywhere else. The 600+ component Radix set
  is a frozen legacy snapshot. → [[coss-ui]]
- **load-bearing** — **Vaul (the drawer/bottom-sheet library) is unmaintained**, per its own README. Its last release, 1.1.2, was 2024-12. Base UI's Drawer or
  React Aria Components 1.22's new Sheet replace it. → [[sonner-vaul-cmdk]]
- **load-bearing** — **Aceternity's free tier is proprietary, not MIT.** It's free to use but can't be redistributed. Magic UI's
  free tier *is* MIT. Both sell paid Pro tiers whose code is never copied. → [[aceternity-ui]], [[magic-ui]]
- **Tremor split after Vercel acquired it (2025-01-22).** The npm package (3.18.7) is stuck on Tailwind v3 /
  React 18. The copy-paste line hasn't been pushed since 2025-10. Copy its files, never depend on it. → [[tremor]]
- **HeroUI relicensed from MIT to Apache-2.0 at 3.0.3**, and the repo LICENSE confirms it. Its npm metadata still says MIT, which shows that
  the npm `license` field is not ground truth. → [[heroui]]
- **Headless UI is fixes-only in practice.** Its last release was 2.2.10, on 2026-04, and the catalog is small and frozen. → [[headless-ui]]
- **`@material/web` is in maintenance mode** "pending new maintainers". M3 Expressive exists in Compose
  (springs, emphasized type, 20/32/48 corners). → [[material-3]]
- **Vercel Geist publishes token names and their roles but no color values.** `@vercel/geistcn` is not on
  public npm. The Geist fonts are OFL-1.1. → [[vercel-geist]]
- **Fluent 2 defaults to a 32px button and 14px body text.** Mica can't be reproduced on the web because it samples the desktop wallpaper.
  → [[fluent-2]]
- **IBM Carbon's contextual `--layer` tokens give dark-mode depth without shadows.** A nested
  card steps up one gray on its own (g100 #161616 → #262626 → #393939 → #525252). Table rows come in five sizes, xs 24 to xl 64px, with lg 48 as the default. → [[ibm-carbon]]
- **Most kits ship 32–36px controls.** A 48px touch floor has to be added on adoption, every time.
- **React Aria is the most rigorous behavior layer.** Its `press()` semantics give no sticky hover, and scrolling cancels
  a press. That makes it the single most valuable thing for Alt. Ego to replicate. → [[react-aria]]
- **The craft numbers are the knowledge in the motion layer.** Sonner stacks each older toast 14px up at 0.05 smaller and uses
  interruptible transitions. Vaul closes on velocity above 0.4px/ms or a drag of at least 25%, with `cubic-bezier(.32,.72,0,1)` over 500ms. Magic UI's blur fade is 6px
  over 0.4s. Motion is 14.3.0. → [[motion-js]], [[magic-ui]]

## Evidence quality

Every reference file marks the claims its author couldn't fetch as `UNVERIFIED`, and 14 of the 16 files have some. Geist's color values and Fluent's
acrylic numbers were chosen by the agent, and the files say so. Material 3's hex values were *generated*
by running Google's own color library, and Fluent's were resolved from its npm token package. Both are stronger
evidence than doc pages. No code recipe has been run on WebKit/Capacitor hardware.

## How this applies to Kenneth's stack

- **[[alt-ego]]**: import nothing. Replicate React Aria's `press()`, Headless UI's
  `data-closed/enter/leave` motion contract, Base UI's starting/ending-style lifecycle, and Vaul/Sonner
  physics in CSS plus minimal vanilla JS. Use Material 3's dark surface-container ladder for depth.
- **[[auctus-systems-and-ops]]**: Next.js production (portal, PropSignal, WSO) uses shadcn with a pinned
  base. The marketing site gets one signature effect from Magic UI (MIT) before Aceternity. Internal dashboards borrow
  Carbon's layering and Geist's step roles.
- **[[jarvis]]**: the skill is now loaded by stark and any dispatched build agent. Never stack two
  primitive libraries in one app.

## Connections

- [[jarvis]] — the system that hosts the `ui-libraries` skill and lane (entity)
- [[alt-ego]] — production surface that can only replicate, never import (entity)
- [[auctus-systems-and-ops]] — Next.js production and marketing surfaces that adopt (entity)
- Libraries (entities): [[radix-ui]] · [[base-ui]] · [[react-aria]] · [[headless-ui]] · [[shadcn-ui]] · [[heroui]] · [[tremor]] · [[coss-ui]] · [[motion-js]] · [[aceternity-ui]] · [[magic-ui]] · [[sonner-vaul-cmdk]] · [[material-3]] · [[vercel-geist]] · [[ibm-carbon]] · [[fluent-2]]
- [[ui-library-layers]] — the concept this brief founds
- [[supabase]] — sibling stack entity (vision's earlier briefs)

## Uncertainty flagged by the agent

- No recipe has been run on a device. `linear()`, scroll-driven animations, View Transitions and `:has()` each need
  a named WebKit floor before they ship to Alt. Ego.
- Owning organizations (WorkOS, MUI, Adobe, Tailwind Labs, Vercel, Cal.com, Google, IBM, Microsoft) are named in
  text but not given entity pages. They appear only as library owners, so their library's page carries the fact.
