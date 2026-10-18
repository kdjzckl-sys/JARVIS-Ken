---
agent: vision
query: The 2026 UI/UX library landscape. Which component libraries and design systems to adopt or replicate across Kenneth's surfaces (Alt. Ego vanilla/Capacitor, React prototypes, Next.js production, internal dashboards, marketing)
date: 2026-10-16
mode: litreview
domain: software-engineering
top_finding: The behavior layer (focus, dismiss, press, gesture physics) is the hard, valuable part of a UI library, and it is the part Alt. Ego can only replicate, never import. Four default-changing facts as of Oct 2026. shadcn's default primitive base is now Base UI, not Radix. Origin UI became coss ui (Cal.com), with an MIT/AGPL split inside one repo. Vaul is unmaintained. Aceternity's free tier is proprietary, not MIT.
applies_to: [alt-ego, auctus, general]
surface: .claude/skills/ui-libraries (hub + 16 references)
connects_to: [alt-ego, jarvis, auctus-systems-and-ops]
---

# The UI library landscape, October 2026: what to adopt, what to replicate

## Mode
Literature review across 16 libraries, one researcher per library, each
verified against npm, repo LICENSE files and first-party docs. The full
per-library references, with clean-room code recipes, live in the project skill
`.claude/skills/ui-libraries/`. This brief is the durable *knowledge* (the
map and the claims). The skill is the operational *how*.

## Answer
UI libraries split into four layers, and the value of each is different:

- **Headless primitives** (Radix, Base UI, React Aria, Headless UI) carry
  **behavior**: focus traps, dismiss layers, roving tabindex, ARIA wiring,
  press semantics. This is the expensive knowledge. React Aria is the most
  rigorous. Base UI (stable since 2025-12, MUI) has the best mobile overlays
  (Drawer with snap points and keyboard inset). Radix (now WorkOS) is the most
  battle-tested. Headless UI is fixes-only and shouldn't seed new production work.
- **Styled kits** (shadcn/ui, HeroUI, Tremor, coss ui) carry **token sets and
  proportions**. shadcn is a distribution system (a CLI plus a registry of copied
  source), not a package, and since 2026-07 it defaults to Base UI with Radix and
  React Aria as alternatives. HeroUI moved from MIT to Apache-2.0 at 3.0.3. Tremor
  split in two after Vercel bought it (2025-01): the npm package is frozen on
  Tailwind v3 / React 18, and the copy-paste line is in maintenance.
- **Motion and effects** (Motion, Aceternity, Magic UI, Sonner/Vaul/cmdk) carry
  **timing decisions**. The numbers are the knowledge: Sonner's 14px/−0.05
  stack, Vaul's 0.4px/ms or 25% release with `cubic-bezier(.32,.72,0,1)`,
  Magic UI's 6px/0.4s blur fade. Any developer can rewrite the code.
- **Design systems** (Material 3, Geist, Carbon, Fluent 2) carry **token
  architecture**: ref → system → component tiers, step-role scales, layering
  for dark-mode depth without shadows, density modes for data tables.

## Claims (each sourced in the skill references)

1. shadcn CLI 4.22.0 defaults `init` to Base UI. Radix is "not being deprecated".
   React Aria became a third base in 2026-07.
2. Origin UI → coss ui (Cal.com, on Base UI). MIT applies only in `apps/origin`
   and `apps/ui`. The rest of the repo is AGPL-3.0.
3. Vaul 1.1.2 (2024-12) is unmaintained by its README's own statement.
4. Aceternity's free components are proprietary free-to-use (no
   redistribution). Magic UI's free components are MIT. Both sell Pro tiers.
5. `@material/web` is in maintenance mode pending new maintainers. M3 Expressive
   exists in Compose (springs, emphasized type, corners 20/32/48).
6. Vercel Geist publishes token names and roles but no color values.
   `@vercel/geistcn` is not on public npm. The Geist fonts are OFL-1.1.
7. Fluent 2 (`@fluentui/react-components` 9.74.9, MIT) defaults to a 32px button
   and 14px body text. Mica cannot be reproduced on the web.
8. Most kits ship 32–36px controls. A 48px touch floor has to be added on
   adoption, every time.

## Implications for Kenneth
- **Alt. Ego**: import nothing. Replicate behavior from React Aria's `press()`,
  Headless UI's `data-closed/enter/leave` motion contract, Base UI's
  starting/ending-style lifecycle, and Vaul/Sonner physics, all in CSS + minimal
  vanilla JS. Use Material 3's dark surface-container ladder for depth.
- **Prototypes**: shadcn + Motion + Magic UI (MIT) first.
- **Next.js production**: shadcn with a pinned base. Never stack two primitive libraries.
- **Dashboards**: borrow Carbon's layering and table sizes, and Geist's step roles.

## Open questions
- No recipe has been run on WebKit/Capacitor hardware. `linear()`,
  scroll-driven animations, View Transitions and `:has()` all need a named
  WebKit floor before they ship to Alt. Ego.
- Batch 2 candidates: Ark UI / Zag.js (framework-agnostic state machines, and the
  only headless library that might be *adopted* in vanilla), Open Props, Pico, Mantine.
