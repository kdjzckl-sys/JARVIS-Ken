# UI Libraries — what we take from other people's component systems

> Lane opened 2026-10-16. Scope: **third-party UI/UX libraries and design
> systems, studied so their patterns can be reproduced or adopted** in Kenneth's
> stack. The operational output is the project skill
> `.claude/skills/ui-libraries/` (hub + one reference per library), which stark,
> ultron and any dispatched build agent load. This folder holds the lane's
> state, queue and sources. The skill holds the knowledge.
>
> **Not this lane:** `altego-ui/` (what Alt. Ego should look like: worlds,
> registers, art), `app-ui/` (what any phone app owes its user: insets, touch,
> WebView traps), and the user-scope `apple-design` family (HIG, which is
> already covered and is not re-researched here).

---

## 1. Learn the behavior before the look

Every library in the set falls into one of four layers, and the value we can
take from each is different:

| Layer | Examples | What is worth taking |
|---|---|---|
| Headless primitives | Radix, Base UI, React Aria, Headless UI | **Behavior**: focus management, dismiss layers, roving tabindex, ARIA wiring. This is the hard part. Styling is trivial by comparison. |
| Styled kits | shadcn/ui, HeroUI, Tremor, Origin UI | **Token blocks and proportions**: radius, border, density, type. Mostly copyable as a CSS variable block. |
| Motion / effects | Motion, Aceternity, Magic UI, Sonner/Vaul/cmdk | **Timing decisions**: springs, durations, gesture physics. The code is replaceable. The numbers are the knowledge. |
| Design systems | Material 3, Geist, Carbon, Fluent 2 | **Token architecture**: how ref → system → component tiers are named, and which system to borrow from for which surface. |

## 2. Replicate vs adopt is a stack question

- **Alt. Ego production** is a single-document HTML/CSS/vanilla-JS app on
  Capacitor. CSS-only motion and no WebGL are locked (`altego-ui/principles.md`).
  React libraries cannot be adopted there. They can only be **replicated** as
  vanilla recipes, and every reference file carries a "Replicate without the
  dependency" section for that reason. **Exception found in batch 2:** framework-
  agnostic code that runs with no build can be *adopted*. That means Zag.js through its
  official `@zag-js/vanilla` adapter, and Open Props' `easings` + `shadows`. An
  adopt is vendored at a pinned version into the bundle and audited by Ultron
  first, because it is new third-party code inside a shipping app.
- **Prototypes** (React + TS + Tailwind v4 + Framer) can **adopt** directly:
  shadcn + Motion is the default.
- **Next.js production** (PropSignal, Auctus portal, WSO): adopt headless
  primitives, and own the styling.

## 3. License is part of the knowledge

Aceternity and Magic UI each ship a free tier and a paid Pro tier. **Pro source is
never copied.** A recipe that reproduces a Pro effect is written clean-room from
the visual idea. Every reference file records the license split. A library
recommended without its license is an unfinished entry.

## 4. A recipe is not verified until it runs where it ships

The same rule as `app-ui`: a recipe that works in desktop Chromium has not been
tested on WebKit. `linear()` easing, scroll-driven animations and View
Transitions all have engine gaps. A reference that claims a feature works in
"all browsers" without naming the WebKit version is a defect.

## 5. No fabrication

Version numbers, token names and API names are quoted only from docs that were
actually fetched. Anything else is marked `UNVERIFIED` in the reference file,
and that mark stays until someone checks it.
