---
name: ui-libraries
description: "Use when building, choosing, adopting, replicating or reviewing ANY UI component, pattern, design system or front-end library — and before shipping UI to Alt. Ego's Capacitor app (iOS 15.0 floor). Five layers: PATTERN ATLAS with harness-tested vanilla recipes (dialog, alertdialog, bottom sheet/drawer, menu, tabs, combobox, select/listbox, toast, tooltip/toggletip, accordion/disclosure, command palette ⌘K, toggles/switch/checkbox/radio/segmented control, slider/range, app navigation/tab bar/Android back, loading/empty/error states, stepper/multi-step form, form validation/error summary, carousel, date picker/birthday input); PLATFORM primitives with exact WebKit/iOS versions (<dialog>, inert, Popover API, anchor positioning, @starting-style, View Transitions, scroll-driven animations, linear(), :has, @layer, container queries, color-mix, OKLCH, relative color, forms/inputmode/one-time-code/VisualViewport); SYSTEMS (iOS floor decision, motion tokens, density/sizing/type scales, WCAG 2.2 accessibility + testing, adoption ledger of licenses/sizes/verdicts); LIBRARIES (Radix, Base UI, React Aria, Headless UI, Ark/Zag, Floating UI, shadcn, HeroUI, Tremor, coss/Origin UI, daisyUI, Mantine, Web Awesome, Ionic, Konsta, Pico, Open Props, Tailwind v4, design tokens/DTCG/Style Dictionary, Radix Colors, Motion, GSAP, Aceternity, Magic UI, Sonner/Vaul/cmdk, Recharts, uPlot, ECharts, TanStack Table/AG Grid, dnd-kit/Pragmatic drag and drop, icons/Lucide, Material 3, Geist, Carbon, Fluent 2); STUDIED PRODUCTS (Linear, Raycast, Stripe, Duolingo, Co-Star). Keywords: how do I build, accessible component, aria, apg, keyboard, focus trap, focus ring, wcag, contrast, 48px touch target, design system, design tokens, theme, dark mode, world accent, motion, easing, spring, reduced motion, ios 15, webkit, safari, capacitor, webview, replicate component, which library should I use, ui library, component library."
---

# UI/UX knowledge base (family hub)

Five layers, built to answer two questions: **what should I use**, and **how do I build it well**. Everything lives under this folder. Read the file you need, not the set.

| Layer | Folder | Count | Answers |
|---|---|---|---|
| **Patterns** | `patterns/` + `recipes/` | 18 patterns, 18 tested recipes | How do I build *this component*: the APG contract, the numbers, how the best libraries differ, one recipe that passes the harness |
| **Platform** | `references/platform-*.md` | 4 | What the browser gives me for free, from which engine version, against Alt. Ego's iOS 15.0 floor |
| **Systems** | `systems/` | 6 | What every library agrees on: **the canonical theme**, the iOS floor, motion, sizing and type, accessibility, licenses and sizes |
| **Libraries** | `references/` | 40 | Can I adopt it, what do I steal, what's the license |
| **Verification** | `recipes/run.mjs`, `recipes/mutate.mjs`, `tools/bcd.py` | 3 tools | Which claims ran, where, and passed |

Lane state, queue, principles and the agent contract: `areas/learning/ui-libraries/` (`CONTRACT.md` is the quality bar for anything added). Apple HIG is **not** here: use the `apple-design` family. Phone-app obligations (insets, keyboard, WebView traps): the `webview-ui` skill.

## Start here

| You are… | Read, in order |
|---|---|
| **Building a component** | `patterns/<component>.md` (atlas below), then open `recipes/<component>.html`. Copy the recipe, not memory. |
| **Shipping anything to Alt. Ego** | `systems/ios-floor.md` (the floor is iOS **15.0**: no `<dialog>`, `:has`, `@layer`, `:focus-visible`, `oklch`; feature-detect everything), then the pattern, then `platform-*.md` for the primitive. |
| **Choosing or adopting a library** | `systems/adoption-ledger.md` (version, license, paid-tier traps, size, verdict per surface), then `references/<lib>.md`. |
| **Theming / tokens / dark mode / world accents** | **`systems/theme.md` first**: the one canonical token set, every pair's contrast measured, with the iOS 15.0 static block, the Tailwind v4 + shadcn mapping and the DTCG source. Three shadcn defaults fail and are overridden there: `ring/50` (2.42:1), dark `--input` (1.50:1), white on destructive (2.37:1). Then `references/design-tokens.md` (DTCG pipeline), `references/radix-colors.md` (12-step scales computed for the three worlds), `references/platform-css.md` (30-line theme engine + iOS 15 static fallback), `references/tailwind-v4.md` (`@theme inline`), `systems/density-and-type.md`. |
| **Animating anything** | `systems/motion.md` (the tokens: 0/80/150/240/380/700 ms, exit one step down, reduced motion zeroes distance not duration), then `references/platform-motion.md`. |
| **Reviewing for accessibility** | `systems/accessibility.md` (WCAG 2.2 AA × every pattern, what axe can't see, the release gate). |
| **Dense dashboards / money UI** | `references/stripe.md`, `carbon.md`, `data-grids.md`, `systems/density-and-type.md` (compact density, never on touch). |
| **Gamified progression (Higher-Self)** | `references/duolingo.md` (incl. the don't-copy list), `patterns/stepper.md`, `systems/motion.md`. |
| **Identity / daily-insight UI (Astra)** | `references/co-star.md`, `patterns/date-picker.md` (birthdays are three fields, never a calendar). |

## Layer 1: the pattern atlas

Each pattern file follows one template (`areas/learning/ui-libraries/CONTRACT.md`): pick the right pattern → APG contract → numbers canon → library comparison → phone specifics → failure modes → recipe → per surface. Each recipe is a standalone vanilla page with an embedded test plan, run by `recipes/run.mjs` in **Chromium and WebKit**, with and without reduced motion, normally and under `--floor` (iOS 15.0 simulation). **Last full run (2026-10-18): 144/144 runs pass** (18 recipes × Chromium 151 / WebKit 26.5 × motion / reduced × modern / `--floor`), and **46/46 applicable mutants are caught** by the recipes' own plans. Details: `recipes/results.json` / `results-floor.json`.

| Pattern | Use it for | Not for (use instead) |
|---|---|---|
| `dialog` | Modal task or confirm (alertdialog: destructive, safe button first, no backdrop dismiss) | Non-blocking info → `toast`; anchored choices → `menu` |
| `sheet` | Phone modal from the bottom, snap points, drag-to-dismiss with a real handle button | Desktop side panels with no drag (a `dialog` variant) |
| `menu` | Actions on a thing (menu button, checkbox items, destructive item) | Picking a value → `select` / `combobox` |
| `tabs` | Sibling panels inside one screen; segmented control = radio group | Whole screens / Alt. Ego world switcher → `navigation` |
| `combobox` | Type-to-filter a long list (autocomplete) | ≤ ~15 fixed options → `select` |
| `select` | Pick one value; **native `<select>` first on phones** | Rich-content options with search → `combobox` |
| `toast` | Transient confirmation with optional Undo (which must also exist somewhere permanent) | Errors the user must fix → inline `form` errors |
| `tooltip` | Desktop description of an icon button; **toggletip on touch** | Names (use `aria-label`); anything interactive → `menu`/`dialog` |
| `accordion` | Progressive disclosure, button + region, WAAPI height | Navigation between sections → `tabs` |
| `command-palette` | ⌘K over commands and pages, ranked fuzzy match, nested pages | A single search field → `combobox` |
| `toggles` | Switch, checkbox (mixed), radio group, segmented control, toggle button: **native inputs styled** | — |
| `slider` | Continuous value with a non-drag path (steppers / tap-on-track, WCAG 2.5.7) | Exact numbers → a number field |
| `navigation` | Bottom tab bar, per-tab stacks, one back ladder (overlay → pop → first root → exit) for Android back | In-screen sections → `tabs` |
| `feedback-states` | Loading (250 ms delay, 400 ms min), skeleton, empty vs filtered-empty, error + retry, busy button, optimistic rollback | — |
| `stepper` | Multi-step intake (Alt. Ego's 25-minute test): autosave, resume, error summary, review + edit | A short form → `form` |
| `form` | Field anatomy, validation timing, error summary (GOV.UK model), password show/hide | Multi-step flows → `stepper` |
| `carousel` | Swipe-through onboarding / card previews on native scroll-snap, no auto-rotation by default | Homepage content (NN/g: usually the wrong answer) |
| `date-picker` | Near-future dates → grid in a dialog; **birthdays → three fields** (GOV.UK) | — |

## Layer 2: platform (native primitives, exact engine versions)

`platform-overlays.md` (`<dialog>` 15.4, `inert` 15.5, Popover 17.0, `@starting-style` 17.5, anchor positioning 26) · `platform-motion.md` (WAAPI ships at 15.0; `linear()` 17.2, View Transitions 18, scroll-driven 26, `interpolate-size` never in WebKit) · `platform-css.md` (the 15.4 step: `:has`, `@layer`, `:focus-visible`, `oklch`, `dvh`; `color-mix` 16.2; relative color 18) · `platform-forms-input.md` (constraint validation, `inputmode`, `one-time-code` (false on Android WebView), `:user-invalid` 16.5, VisualViewport is the only cross-engine keyboard path). Every version is from MDN browser-compat-data 8.1.6. Check any of them in one command: `python .claude/skills/ui-libraries/tools/bcd.py <bcd.path>`.

## Layer 3: systems

`theme.md` (the canonical tokens: neutrals, text, decorative vs `--field-line` vs focus borders, world accents with dark on-accent text, status colors, spacing, radius, type, motion, elevation, z-index; `data-world="astra|higher-self|brotherhood"` on `<html>`) · `ios-floor.md` (what each floor bump deletes; **recommendation: raise to iOS 15.4 now**, 79% of iPhones run iOS 26) · `motion.md` (tokens, canon of every timing, reduced-motion policy) · `density-and-type.md` (spacing / control-height / radius / type scales, 48px hit areas around smaller visuals, 16px inputs everywhere) · `accessibility.md` (WCAG 2.2 AA × patterns, VoiceOver/TalkBack scripts, release gate) · `adoption-ledger.md` (every library: version, status, license, never-copy, notices, size, verdict per surface).

## Step 1 (libraries): which surface are you building?

| Surface | Rule | Default picks |
|---|---|---|
| **Alt. Ego production** (one HTML document, vanilla JS, Capacitor 8.4.1, **iOS 15.0 floor**, CSS-only motion, **no WebGL**) | **Replicate by default; recipes in `recipes/` are the starting point.** No React library can ship here, and **Tailwind v4 output can't either** (needs Safari 16.4). **Vetted adopts:** `ark-zag` (official `@zag-js/vanilla`; PRISM's spike: dialog + tabs bundle **23.3 KB gz**, vendor as `.js` not `.mjs`, SHIP-WITH-CONDITIONS), `open-props` (easings + shadows only, **1,959 B gz** inlined; springs need the `html.has-linear` class rule), `icons` (Lucide `<symbol>` sprite, ~0.2 KB per icon measured, ship ISC + Feather MIT notices). **One dialog engine per app:** Zag owns the dialog in Alt. Ego, so Web Awesome's dialog/drawer are out; WA only for a widget Zag lacks (pickers, tag-input, rating), each its own audit. **Zag already bundles `@floating-ui/dom`: never vendor it twice.** Ionic 9 needs iOS 16+, so `ion-modal` is **blocked at the 15.0 floor**. Every adopt is vendored into `www/vendor/` at a pin and passes an Ultron audit first. | Patterns: the atlas. Behavior when replicating: `ark-zag`, `react-aria` (`press()`), `base-ui` (drawer, hiddenUntilFound). Colors: `radix-colors.md` world scales. Motion: `systems/motion.md`. Charts: `recharts.md` inline-SVG recipes. |
| **New Capacitor app** (not Alt. Ego) | Pick by navigation depth. | Few screens in React + Tailwind → `konsta-ui` (set `theme` from `Capacitor.getPlatform()`). Real page stack / swipe-back → `ionic` 9 (iOS 16+). Brand-first web app → `shadcn`. |
| **Internal one-file tools** (cockpits, reports) | **Adopt a classless base.** | `pico` 2.1.1 pinned locally (archived 2026-10-04, final). Override to dark, 48px floor. daisyUI only via its prebuilt CSS, and its CDN path loads a runtime compiler: avoid. Tailwind standalone CLI if you need utilities without Node. |
| **Prototype** (React + TS + Tailwind v4 + Motion) | **Adopt.** | `shadcn` + `motion` (`MotionConfig reducedMotion="user"`). Effects: `magic-ui` (MIT) before `aceternity` (free tier not MIT). |
| **Next.js production** (Auctus portal, PropSignal, WSO) | **Adopt the primitives, own the styling.** | `shadcn` with an explicit base: Base UI default (note: its Tabs default to manual activation; set `activateOnFocus`), Radix for existing Radix codebases, `--base aria` for form/date/i18n. Tokens via `tailwind-v4.md` `@theme inline`. Money UI: `stripe.md`. Tables: `data-grids.md` (TanStack v9). Drag: `drag-and-drop.md` (every drag needs Move buttons, WCAG 2.5.7). |
| **Dense dashboards / cockpits** | Borrow token architecture and density modes. | `carbon` (layering, row sizes), `fluent-2`, `geist`, `tremor` (copy files). Charts: `recharts` < ~10k marks → `uplot` for high-rate series → `echarts` for chart types. Interaction: `linear`, `raycast`, `patterns/command-palette.md`. |
| **Marketing / landing** | One signature effect, not five. | `magic-ui` / `aceternity` free effects; `gsap` for scene choreography (free; no no-code builders); `motion` for component state. |

## Step 2 (libraries): the map

| Ref file | Layer | Status (verified) | License | Steal this |
|---|---|---|---|---|
| `radix.md` | Headless | `radix-ui` 1.8.1, WorkOS, active | MIT | Dismiss-layer stack; `--radix-*-content-height` vars. No Drawer primitive. |
| `base-ui.md` | Headless | `@base-ui/react` 1.9.0, stable since 2025-12, MUI | MIT | Drawer with snap/swipe/keyboard inset; OTP, Combobox, NumberField. shadcn's default base since 2026-07. |
| `react-aria.md` | Headless | RAC 1.22.1 / hooks 3.53.1, Adobe | Apache-2.0 | `press()` semantics; most rigorous ARIA; Sheet. |
| `headless-ui.md` | Headless | 2.2.10, maintenance in practice | MIT | `data-closed/enter/leave` contract. Don't start new prod on it. |
| `ark-zag.md` | Headless (any framework) | `@zag-js/vanilla` 1.46.0 · `@ark-ui/react` 5.39.3 (re-verified 2026-10-18) | MIT | **Alt. Ego's adopt.** Same machines in Next (Ark) and vanilla (Zag). Style by `data-scope`/`data-part`, never `#id`. |
| `floating-ui.md` | Positioning | `@floating-ui/dom` (MIT; `@floating-ui/react` 0.27.20, pin exact) | MIT | Under Radix, Base UI, Zag. Three-tier recipe: CSS anchor → vendored `computePosition` → 35-line flip+clamp. `autoUpdate` only while open. |
| `shadcn.md` | Kit | CLI 4.22.0 | MIT | OKLCH semantic tokens; registry model. Data Table docs are on TanStack **v9** (2026-10-18). |
| `heroui.md` | Kit | 3.2.6 on React Aria | Apache-2.0 since 3.0.3 (npm field still says MIT); Pro paid | `color-mix` state derivation from one accent. |
| `tremor.md` | Kit (dashboards) | npm 3.18.7 is Tailwind v3 / React 18 only | Apache-2.0 | Copy files, never depend. |
| `origin-ui.md` | Kit | Renamed coss ui (Cal.com), on Base UI | MIT only in `apps/origin` + `apps/ui`; rest AGPL-3.0 | Alpha borders, `:has()` focus ring (iOS 15.4+), width-stable loading button. |
| `daisyui.md` | Kit (CSS classes) | 5.7.50 (Tailwind v4 plugin) | MIT | Role-based theme block (base-100/200/300, *-content). Default button 40px; checkbox/anchor modals are "legacy" (no Esc, no scroll lock); drawer is still a checkbox hack. |
| `mantine.md` | Batteries-included | `@mantine/core` 9.7.2, React 19.2+ | MIT | `@mantine/form` + Zod; hooks. Its MCP server needs an Ultron audit (§6). |
| `web-awesome.md` | Web components | 3.14.0 · Shoelace archived | MIT (73 components); Pro paid (combobox, date-picker, data-grid) | No-build vendor via `dist-cdn/`; map `--w-accent` to semantic `--wa-color-brand-*`. Dialog/drawer lack reduced motion. |
| `ionic.md` | Capacitor UI | `@ionic/core` 9.0.8 (**iOS 16+**) | MIT | Safe-area variable pattern; don't adopt as shell. |
| `konsta-ui.md` | Capacitor UI (React/Tailwind) | 5.5.0 | MIT | Source-measured iOS/MD bar and row sizes. |
| `pico.md` | Classless CSS | 2.1.1, **archived 2026-10-04** | MIT | ARIA attributes as the styling API. |
| `open-props.md` | CSS tokens | 1.7.23 (v2 beta stalled since 2024-01; re-verified 2026-10-18) | MIT | `linear()` springs (iOS 17.2: default to the bezier, upgrade with `html.has-linear`); parametric shadows (override `--shadow-color`). |
| `tailwind-v4.md` | Token / styling engine | `tailwindcss` 4.3.3 | MIT | `@theme inline` for any token that references a `var()` (per-world re-tint); `hover:` is wrapped in `@media (hover: hover)`. Floor Safari 16.4. |
| `design-tokens.md` | Token format + pipeline | DTCG **2025.10** (first stable, not a W3C Standard) · Style Dictionary 5.7.0 | Apache-2.0 (SD) | One JSON → CSS vars + Tailwind `@theme`. A `var(--w-accent)` alias resolves where it's declared: put `data-world` on `<html>` or redeclare dependents. |
| `radix-colors.md` | Color scales | `@radix-ui/colors` 3.0.0 | MIT | 12-step role scale; **computed world scales** (step 9 needs dark text; use step 8, not 7, for borders: 3.5–3.8:1). |
| `motion.md` | Motion | `motion` 14.3.0 | MIT; Motion+ paid | Springs, `layout`, AnimatePresence. Map to `systems/motion.md` tokens. |
| `gsap.md` | Motion (timelines) | `gsap` 3.15.0 | Webflow no-charge license; **no no-code animation builders** | Scenes and scroll choreography; `@remotion/gsap`. |
| `aceternity.md` | Effects | shadcn registry | **Free tier not MIT**; Pro paid | Spotlight, Aurora. WebGL ones banned for Alt. Ego. |
| `magic-ui.md` | Effects | shadcn registry | MIT; Pro paid | Blur Fade, Border Beam, Number Ticker. |
| `emil-kowalski-libs.md` | Micro-libs | Sonner 2.0.8 · **Vaul unmaintained** · cmdk 1.1.1 | MIT | Sonner stack math, Vaul release math, cmdk ranking. |
| `drag-and-drop.md` | Interaction | `@dnd-kit/core` 6.3.1 (`@dnd-kit/react` 0.5.1 pre-1.0) · Pragmatic DnD | MIT / Apache-2.0 | **Keyboard drag ≠ WCAG 2.5.7**: always add Move up/down. Vanilla pointer sortable recipe. |
| `recharts.md` | Charts | 3.10.1 (avoid 3.0.1) | MIT | `var(--chart-1)` in v3; container needs a height. |
| `uplot.md` | Charts (canvas) | 1.6.32 | MIT | ~22 KB gz, high-rate series. |
| `echarts.md` | Charts | 6.1.0 | Apache-2.0 | Candlestick/heatmap/sankey; 177 KB gz floor. |
| `data-grids.md` | Tables | TanStack Table **9.3.1** · AG Grid 36.2.0 | MIT; AG Enterprise $999/dev | v9 broke the v8 API; deal-book recipe type-checks. |
| `icons.md` | Icons | Lucide · Phosphor · Tabler · Heroicons (re-verified 2026-10-18) | Lucide ISC **+ Feather MIT (ship both)** | Measured: 42-icon sprite 2,392 B gz; sprite + `<use>` beats inline from the first reuse. Never icon fonts. |
| `material-3.md` | System | Tokens from Compose + material-web source | Apache-2.0 | State layers (hover .08, focus/pressed **.12 in CSS**: Compose says .10), dark surface ladder, **component token values from source** (sheet handle 32×4, snackbar 4 s / 10 s, nav bar 80 px…). |
| `geist.md` | System | `geist` font 1.8.1 | Fonts OFL-1.1 | Step-role scale. No published color values. |
| `carbon.md` | System | `@carbon/react` 1.118.0 | Apache-2.0 | Contextual layers; row sizes xs24…xl64; productive easing. |
| `fluent-2.md` | System | 9.74.9 | MIT | Neutral layers, 2-layer shadows, HCM focus ring. |
| `linear.md` | Studied | marketing-site CSS + redesign post | clean-room only | 3-input theme generation; hover in 0 / out .15 s; z-ladder. |
| `raycast.md` | Studied | `@raycast/api` 2.8.2 | clean-room only | ↵ = first action, ⌘↵ = second; shared shortcut table. |
| `stripe.md` | Studied | Stripe Apps design docs + Elements Appearance API | clean-room only | ~8 customer-facing tokens, on-colors derived; status pills by "does the user have to act"; empty-state copy rules; color distance rule. |
| `duolingo.md` | Studied | Duolingo blog + reporting | clean-room only | Streak/milestone/celebration mechanics; **don't copy the guilt mechanics** (the desperate-mascot widget, paid repair). All metrics company-reported. |
| `co-star.md` | Studied | App Store + press | clean-room only | Type-led hierarchy, one accent mark, restated daily reading; **mutual opt-in, no contact import** for comparison features. |

## Rules that outrank any single file

1. **License before code.** Never copy Pro/paid source, AGPL folders, or studied-product assets. Clean-room from the idea. `systems/adoption-ledger.md` lists every trap.
2. **`UNVERIFIED` means unverified.** Never promote one into code as fact. Most remaining marks are device-only claims (VoiceOver wording, WKWebView quirks) that only a phone can settle.
3. **48px hit area everywhere.** The *visual* can be smaller; the target can't (`systems/density-and-type.md`). Most kits ship 32–40px.
4. **Write to the floor.** Alt. Ego is iOS 15.0 until `systems/ios-floor.md`'s recommendation is ratified. Feature-detect in JS and gate CSS with a class JS sets on `<html>`, never with `@supports` alone. Use the `:focus` + `:focus:not(:focus-visible)` pair; a bare `:focus-visible` rule is dropped whole below iOS 15.4.
5. **WebKit doesn't focus a button on click.** Native `<dialog>` focus restore lands on `<body>` there. Always return focus to the trigger yourself.
6. **A recipe isn't verified until the harness passes it, and the harness isn't proof of a phone.** Playwright WebKit 26.5 is trunk, not iOS 15 WKWebView; `--floor` simulates API absence, not old-engine bugs. A device pass is the only real one.
7. **A status line is perishable.** Re-verify headers quarterly (next 2027-01-16) with the registry and `tools/bcd.py`.
8. **Don't stack primitive libraries.** One of Radix / Base UI / React Aria / Ark per app; one dialog engine per vanilla app.
9. **An adopt into a packaged app is a supply-chain event.** Vendor at a pin, Ultron `/audit` first (CLAUDE.md §6).
10. **Studied products are learned, never cloned.** Own hue, open-license fonts, no brand assets.
11. **"axe clean" isn't WCAG 2.2 clean.** axe 4.14 has no rules for 1.4.10, 1.4.11, 1.4.13, 2.4.7, 2.4.11 or 2.5.7; the harness checks 2.4.7 focus rings and 1.4.11 field boundaries itself (`systems/accessibility.md`).

## Verification (the commands)

```
node .claude/skills/ui-libraries/recipes/run.mjs                 # every recipe: Chromium + WebKit, motion + reduced
node .claude/skills/ui-libraries/recipes/run.mjs --floor         # same, with the iOS 15.0 API/selector floor simulated
node .claude/skills/ui-libraries/recipes/mutate.mjs              # break each recipe on purpose; its own plan must catch it
python .claude/skills/ui-libraries/tools/bcd.py <path> [--floor 15.4] [--search word] [--refresh]
```

The harness fails a recipe on: any test-plan step, any console error, any visible target < 48×48, any keyboard-focused control without a visible ring (2.4.7), and any text field/select/combobox whose boundary or fill is under 3:1 (1.4.11). Needs `playwright-core@1.62.1` at `%LOCALAPPDATA%/jarvis-tools/pw-1.62.1` (matches chromium-1234 / webkit-2336); `PW_ROOT` overrides.

## Adding to the knowledge base

- **A library:** take the top of `areas/learning/ui-libraries/queue.md`; write `references/<slug>.md` per the CONTRACT (header `> Verified <date> · version · license · status`, What it is, Setup, Token/behavior model, Signature patterns, Replicate without the dependency, Gotchas, Use/don't use per surface, Sources); add a map row here and a ledger row in `systems/adoption-ledger.md`.
- **A pattern:** follow the pattern template in the CONTRACT; the recipe must pass `run.mjs` normally **and** under `--floor`, and survive `mutate.mjs`.
- **Every run:** log it in the lane's `state.md`. When a recipe ships in a real surface, record where and what broke. That outcome is the evidence; the reference alone is only research.
