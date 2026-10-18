---
title: UI library layers (behavior vs look)
type: concept
created: 2026-10-16
last_updated: 2026-10-18
sources: [2026-10-18-vision-ui-libraries-knowledge-base, 2026-10-17-vision-ui-libraries-batch-4, 2026-10-16-vision-ui-libraries-batch-3, 2026-10-16-vision-ui-libraries-batch-2, 2026-10-16-vision-ui-libraries-landscape]
tags: [ui-libraries, design-systems, frontend, accessibility, ios-floor]
status: draft
---

# UI library layers

Every UI library sits in one of four layers. The value worth taking is different in each ([[2026-10-16-vision-ui-libraries-landscape]]):

| Layer | Examples | What is worth taking |
|---|---|---|
| Headless primitives | [[radix-ui]], [[base-ui]], [[react-aria]], [[headless-ui]] | **Behavior**: focus traps, dismiss layers, roving tabindex, ARIA wiring, press semantics. The expensive part. |
| Styled kits | [[shadcn-ui]], [[heroui]], [[tremor]], [[coss-ui]] | **Token sets and proportions**: radius, border, density, type. Mostly copyable as a CSS variable block. |
| Motion / effects | [[motion-js]], [[aceternity-ui]], [[magic-ui]], [[sonner-vaul-cmdk]] | **Timing decisions**: springs, durations, gesture thresholds. The numbers are the knowledge. The code is replaceable. |
| Design systems | [[material-3]], [[vercel-geist]], [[ibm-carbon]], [[fluent-2]] | **Token architecture**: ref → system → component tiers, step-role scales, layering for depth. |

## Adopt vs replicate

Which one you can do depends on the stack, not on taste. [[alt-ego]] is a no-build vanilla document on Capacitor, so it can only
**replicate**. A React library cannot ship there, and its value has to be rebuilt in CSS plus minimal JS. React
prototypes and the Next.js surfaces of [[auctus-systems-and-ops]] can **adopt**, but only one primitive library
per app. Two means two focus and dismiss stacks fighting each other.

## License is part of the knowledge

Free tiers are not uniformly MIT ([[aceternity-ui]] is proprietary-free; [[coss-ui]] is MIT in two
folders and AGPL in the rest), and npm's `license` field can lag the repo ([[heroui]]). A recommendation
that leaves out the license is incomplete.

## Update — batch 2 (2026-10-16): the vanilla-adopt exception

Batch 1 said [[alt-ego]] can only replicate. That holds for every React library. But **framework-agnostic code that runs with no build** can be adopted: [[ark-ui-zag]] through its official vanilla adapter (dialog tested working), and [[open-props]]' easings + shadows. An adopt is vendored at a pinned version and audited by Ultron first, because it is new third-party code in a shipping app ([[2026-10-16-vision-ui-libraries-batch-2]]).

## Update — batch 3 (2026-10-16): studied products

Products with no public system can be studied as a fifth kind of source: [[linear-app]] and [[raycast]]. Learn from their own writing, their docs, and their shipped marketing-site CSS. What transfers is **interaction grammar** and numbers, never brand. Charts also split into three tiers: [[recharts]] → [[uplot]] → [[apache-echarts]] ([[2026-10-16-vision-ui-libraries-batch-3]]).

## Update — batch 4 (2026-10-17): two vanilla adopt layers

Alt. Ego's adopt path now has two engines with a split: [[web-awesome]] web components for closed widgets, [[ark-ui-zag]] for surfaces that must keep the app's own markup and CSS motion. Never both for the same widget class ([[2026-10-17-vision-ui-libraries-batch-4]]).

## Update — 2026-10-18: five layers of the knowledge base

The table above sorts *libraries* by what is worth taking. The 2026-10-18 build-out ([[2026-10-18-vision-ui-libraries-knowledge-base]]) organizes the whole `ui-libraries` skill into five layers, of which libraries is one:

| Layer | What it holds |
|---|---|
| Patterns | 18 pattern files with 18 harness-tested vanilla recipes (dialog, sheet, menu, tabs, combobox, toast, stepper, date input, and others) |
| Platform | Exact WebKit/iOS version floors for web-platform features ([[ios-deployment-floor]]) |
| Systems | iOS floor, motion, density and type, accessibility, adoption ledger |
| Libraries | 35 library references and 5 studied products ([[duolingo]], [[co-star]], [[stripe]] among them) |
| Verification | `run.mjs`, `mutate.mjs`, `bcd.py` ([[recipe-verification-harness]]) |

Dialog ownership changed: under one dialog engine per app, [[ark-ui-zag]] owns the dialog in [[alt-ego]] (PRISM spike 10-17), and the batch-4 split rule above (Web Awesome for the dialog) is superseded; see the Contradictions section on [[2026-10-17-vision-ui-libraries-batch-4]].

## Connections

- [[jarvis]] — the `ui-libraries` skill and `areas/learning/ui-libraries/` lane operationalize this (entity)
- [[alt-ego]] · [[auctus-systems-and-ops]] — the two surfaces the adopt/replicate split is drawn for (entities)
