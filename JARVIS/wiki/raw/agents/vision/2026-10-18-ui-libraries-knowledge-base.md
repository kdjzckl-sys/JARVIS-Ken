---
agent: vision
query: UI/UX knowledge base build-out (Kenneth, 2026-10-18 — "6 hours ... the knowledge base of a masterpiece"). Turn the 31-library catalog into five layers — pattern atlas with tested recipes, platform primitives with exact engine floors, cross-library systems, more libraries and studied products, and a verification harness.
date: 2026-10-18
mode: litreview + build + verification
domain: software-engineering
top_finding: Alt. Ego's iOS deployment target is 15.0, a Capacitor default nobody chose. That floor has no <dialog>, :has(), @layer, :focus-visible or oklch() (all iOS 15.4), and 79% of all iPhones already run iOS 26 (Apple, June 7 2026). Raising the floor to 15.4 is near-free and deletes the largest fallback layer. Separately, 18 component patterns now ship as vanilla recipes that pass an automated Chromium + WebKit harness covering the APG keyboard contract, 48px targets, focus rings (WCAG 2.4.7) and field contrast (1.4.11), with and without reduced motion and under an iOS 15.0 simulation.
applies_to: [alt-ego, auctus, jarvis, general]
surface: .claude/skills/ui-libraries (patterns/, recipes/, systems/, references/platform-*.md, 13 new references, tools/bcd.py, recipes/run.mjs, recipes/mutate.mjs)
connects_to: [2026-10-16-ui-libraries-landscape, 2026-10-16-ui-libraries-batch-2, 2026-10-16-ui-libraries-batch-3, 2026-10-17-ui-libraries-batch-4, alt-ego, auctus-systems-and-ops, jarvis]
---

# UI/UX knowledge base build-out (2026-10-18)

## Mode

About 40 single-target agents, each writing one file against a shared contract (`areas/learning/ui-libraries/CONTRACT.md`), integrated and verified by JARVIS. Engine versions come from MDN browser-compat-data 8.1.6. JARVIS independently re-checked 23 of them, and all matched. Recipes run in Playwright 1.62.1 (Chromium 151, WebKit 26.5). Mutation testing broke each recipe on purpose to prove its own test plan catches it: 26 of 27 mutants were caught, and the one gap was closed. Nothing was run on a physical device.

## Load-bearing claims

1. **The iOS floor decides Alt. Ego's UI architecture.** `IPHONEOS_DEPLOYMENT_TARGET = 15.0`, and Capacitor 8's documented minimum is "iOS 15+". Engine floors (BCD 8.1.6) are below; every one needs a fallback at 15.0:

   | iOS | Features |
   |---|---|
   | 15.4 | `<dialog>`, `:has()`, `@layer`, `:focus-visible`, `oklch()`, `dvh` |
   | 15.5 | `inert` |
   | 16.0 | container queries |
   | 16.2 | `color-mix()` |
   | 17.0 | Popover API |
   | 17.2 | `linear()` |
   | 17.5 | `@starting-style` |
   | 18.0 | View Transitions, relative color syntax |
   | 26 | anchor positioning, scroll-driven animations |
   | never in WebKit | `interpolate-size` / `calc-size()` |

   Adoption (Apple, devices that transacted June 7, 2026): **79% of all iPhones on iOS 26**, 86% of those from the last four years. Recommendation: raise to 15.4 now; decide 17.x with real device analytics. Three bugs happen silently at 15.0–15.3: an `@layer` block is dropped whole; a bare `:focus-visible` rule gives no focus ring; and an `oklch` `@supports` gate passes on 15.4–17.x but then enables relative-color code that fails.
2. **WebKit does not focus a `<button>` on click.** `<dialog>`'s native focus restore therefore lands on `<body>` in WebKit but on the trigger in Chromium. The two-engine harness proved this. Recipes must return focus to the trigger themselves.
3. **"axe clean" is not WCAG 2.2 clean.** axe 4.14 has no rules for 1.4.10, 1.4.11, 1.4.13, 2.4.7, 2.4.11 or 2.5.7. The harness now checks focus rings and field boundaries itself. Its first run found 12 real defects in 10 recipes the agents had written blind:
   - hairline field borders at 1.27–2.22:1, against the 3:1 minimum;
   - slider thumbs with no focus ring;
   - a segmented-control ring missing only in WebKit;
   - a date-validation bug.

   All were routed back for fixes.
4. **Keyboard support does not satisfy WCAG 2.5.7 (Dragging Movements).** Its Understanding page says keyboard equivalence "does not automatically meet" the criterion. Every drag (sortable lists, sliders, sheets) needs a single-pointer alternative: Move up/down buttons, tap-on-track, or a real handle button.
5. **Progress indicators in long forms** (Villar et al. 2013, meta-analysis of 32 experiments, via the stepper research): a constant-speed bar did not reduce drop-off, fast-to-slow reduced it, and slow-to-fast increased it. For Alt. Ego's 25-minute intake: count sections, put short easy ones first, and never fake progress.
6. **Birth dates are three text fields, never a calendar grid** (GOV.UK date input research: accepting month names cut errors "dramatically"). Store a plain `YYYY-MM-DD`. A `Date` at midnight UTC causes the off-by-one-day bug, and shadcn's own docs show that symptom.
7. **A disappearing toast is a time limit (WCAG 2.2.1).** Any action a toast offers (Undo) must also exist somewhere permanent. A marquee that pauses only while hovered fails 2.2.2; it needs a visible pause control.
8. **Dark-UI contrast facts for the three worlds:** dark text `#0B0B12` on the accents measures 6.46:1 (violet `#9D7FFF`), 13.07:1 (cyan `#6FE2FF`) and 10.64:1 (gold `#E8B84B`). White on violet is 3.04:1 and fails, so text on an accent fill is always dark. Radix-style step 7 borders are too faint on dark scales (2.5–2.7:1); use step 8 (3.5–3.8:1). A field boundary needs at least 3:1 (`#73738B` on the recipe surfaces gives 3.47–4.25:1).
9. **Library facts that change a default:**
   - Tailwind v4 output needs Safari 16.4, so it can't ship in Alt. Ego.
   - DTCG reached its first stable version (2025.10), but it is not a W3C Standard. Style Dictionary 5 supports it only partly.
   - shadcn's Data Table docs moved to TanStack v9.
   - Zag bundles `@floating-ui/dom`, so never vendor it twice.
   - Ionic 9 needs iOS 16+, so it's blocked at Alt. Ego's floor.
   - daisyUI's checkbox and anchor modals are "legacy" (no Escape, no scroll lock).
   - `@dnd-kit/react` is pre-1.0.
   - Open Props v2 beta has been stalled since January 2024.
   - Material 3's focus/pressed state layer is 0.10 in Compose source but 0.12 in material-web; use 0.12 in CSS.
10. **Studied products:**
    - **Duolingo** documents its own guilt mechanic (the widget mascot "gets more and more desperate"), and its streak repair is a revenue line. All of its retention metrics are company-reported with no method, so they aren't design evidence. Higher-Self grace should be free.
    - **Co-Star** lets one user enter a non-user's birth data, and it links contacts. So Brotherhood comparison should be mutual opt-in, with no contact import.
    - **Stripe** exposes about 8 customer-facing tokens and derives every "on" color from them. Its color system is a distance rule: colors 5 or more steps apart pass for small text.
11. **The motion system:** durations are 0/80/150/240/380/700 ms, and an exit is one step below its enter. Reduced motion zeroes distance, not duration, so components become short crossfades instead of losing all feedback. `linear()` springs default to a cubic-bezier and upgrade under a JS-set `html.has-linear` class, because writing them the other way round silently falls back to `ease`.
12. **Sizing:** the visible control can shrink below 48px, but the hit area can't (a pseudo-element extender, with neighbors at least 16px apart). Touch never goes compact. Inputs are 16px at every width.

## What exists now

`.claude/skills/ui-libraries/` holds 44 references (4 platform, 35 libraries, 5 studied products), 18 pattern files with 18 recipes, and 5 systems files: `ios-floor`, `motion`, `density-and-type`, `accessibility`, `adoption-ledger`. It also has three tools:
- `run.mjs`: the Chromium + WebKit harness, with `--floor` iOS 15.0 simulation, 48px, 2.4.7 and 1.4.11 checks.
- `mutate.mjs`: the test-plan mutation tester.
- `tools/bcd.py`: a one-command engine-version lookup against BCD.

The hub `SKILL.md` routes task → file.

## Supersedes

Batch 4's split rule ("Web Awesome for closed widgets like the dialog, Zag for own markup"). PRISM's Zag spike (10-17, ship with conditions, dialog + tabs bundle 23.3 KB gz) means **Zag owns the dialog** in Alt. Ego. Under one dialog engine per app, Web Awesome's dialog and drawer are out; it returns only for widgets Zag lacks.

## Open / unverified

About 430 inline UNVERIFIED marks remain. Most are device-only: VoiceOver/TalkBack wording, WKWebView scroll lock, Capacitor keyboard modes. iOS version share below iOS 26 isn't published by Apple. No recipe has run on a physical iPhone or Android phone. The floor simulation removes APIs and drops 15.4+ selectors; it does not reproduce old-engine bugs.
