# System: the iOS floor decides Alt. Ego's UI architecture

> Synthesis, JARVIS 2026-10-18. Built from the four platform references (`platform-overlays.md`, `platform-motion.md`, `platform-css.md`, `platform-forms-input.md`, all from MDN browser-compat-data 8.1.6) plus two facts fetched today. Adoption numbers from Apple's App Store page; Capacitor's minimum from capacitorjs.com/docs/ios. **This is a recommendation for PRISM and Kenneth, not a decision.**

## The facts

- **Alt. Ego ships with `IPHONEOS_DEPLOYMENT_TARGET = 15.0`** (all 48 entries in the Xcode project, read 2026-10-18). On iOS, WKWebView is the OS's WebKit, so **15.0 is the engine floor for every line of CSS and JS in the app.**
- **Capacitor 8 supports "iOS 15+"** (capacitorjs.com/docs/ios, v8 docs). So 15.0 is **Capacitor's minimum, inherited by default.** Nobody chose it for Alt. Ego.
- **Apple, devices that transacted on the App Store on June 7, 2026: 79% of all iPhones use iOS 26; 86% of iPhones introduced in the last four years use iOS 26** (developer.apple.com/support/app-store). Apple no longer publishes the split of the remaining 21%. How much of that sits on iOS 18 vs 17 vs ≤16 is **UNVERIFIED**.
- Android is not the constraint. The WebView is evergreen Chromium (minSdk 24 sets the OS, not the engine). Every feature below is in Chrome/WebView ≤ 134, except the Chromium-only items noted in the platform files.

## What iOS 15.0 costs you today

At 15.0, Alt. Ego has **no native overlay primitive** (`<dialog>` is 15.4, `inert` 15.5, Popover 17.0), **no `:has()`, `@layer`, `:focus-visible`, `oklch()` or `dvh`** (all 15.4), **no container queries** (16.0), **no `color-mix()`** (16.2), **no `linear()` springs** (17.2), **no `@starting-style`** (17.5), **no View Transitions** (18.0), and **no relative color syntax** (18.0). Three of those bite silently rather than degrade:

1. **An `@layer` block is dropped whole** on 15.0–15.3: an unstyled page, not a degraded one (`platform-css.md`).
2. **A rule written only with `:focus-visible` gives no focus ring** on 15.0–15.3. Use the `:focus` + `:focus:not(:focus-visible)` pair (`platform-css.md`).
3. **A `@supports (color: oklch(...))` gate passes on 15.4–17.x and then enables relative-color code that fails.** Gate relative color on `oklch(from red l c h)` itself (`platform-css.md`).

## The unified ladder: what each floor deletes

Cumulative. Each step includes everything above it. "Delete" means fallback code that exists only for devices below the step.

| Floor | Overlays | Motion | CSS | Forms | What you delete |
|---|---|---|---|---|---|
| **15.0** (now) | nothing native | WAAPI, individual transforms, reduced-motion | `color-scheme`, `env()`, `@supports selector()` | Constraint Validation, `inputmode`, `enterkeyhint`, one-time-code, VisualViewport | n/a |
| **15.4** | `<dialog>` + `showModal` + `::backdrop` | `scroll-behavior` | `:has()`, `@layer`, `:focus-visible`, `oklch()`, `dvh/svh/lvh` | unprefixed `appearance` | **The div-modal + focus-trap fallback, the focus-ring pair, hex-before-oklch, `vh` pairs, no-`@layer` discipline. The biggest single step.** |
| 15.5–15.6 | `inert`, `:modal` | | | | aria-hidden sibling hiding |
| 16.0–16.4 | `overscroll-behavior: contain` | `@property` (16.4) | container queries, subgrid, `color-mix()` (16.2), media range syntax (16.4) | `:user-invalid` (16.5) | media-query-only cards, precomputed hover hexes, `data-touched` CSS |
| **17.0** | **Popover API** | | `size-adjust` | `<search>` | **menu/popover open-close JS, outside-click, Escape wiring** |
| 17.2–17.5 | `allow-discrete` (17.4), `@starting-style` (17.5) | `linear()` springs (17.2) | native nesting (17.2), `text-wrap`, `light-dark()` | `<details name>` (17.2) | **JS enter-animation state, cubic-bezier spring fallbacks** |
| **18.0–18.4** | `display` transitions, `requestClose()` (18.4) | **View Transitions** (18.0), `types`/class (18.2) | **relative color syntax** (18.0) | `::details-content` (18.4) | **the world-switch fallback, the whole static per-world theme block** |
| **26.x** | **anchor positioning**, `command`/`commandfor` (26.2) | **scroll-driven animations** | `field-sizing` (26.2), `@scope` (26.4) | `hidden=until-found` (26.2) | **JS positioning (Floating UI tier), IntersectionObserver reveals** |
| never (per BCD today) | `popover="hint"`, `closedby`, `overlay` | `interpolate-size` / `calc-size()` | | `base-select` is 27 | n/a: keep the JS |

## Recommendation

1. **Raise to iOS 15.4 now. It's no-regret.** It deletes the largest fallback (the modal) and the three silent-failure traps above. Devices that can run 15.0 can generally update to 15.x, and 15.0–15.3 is a vanishing share of a population that is 79% on iOS 26. One line in the Xcode project. Cost: near zero. Ship it with the next build.
2. **Seriously consider iOS 17.0–17.5 before the App Store launch.** It deletes the popover and menu JS (17.0) and the JS enter-animation state (17.5), and it gives you `linear()` springs. Whether it's worth it depends on the unknown split of the non-iOS-26 21%. **Get that number from Alt. Ego's own analytics, or from the first TestFlight cohort, before deciding.** Don't guess.
3. **Don't move to 18 or 26 for UI reasons alone.** Every recipe in `patterns/` already carries a tested fallback (`recipes/run.mjs --floor`). Raising the floor deletes code that works. It doesn't fix anything. Revisit iOS 18 only if world switching becomes the product's signature and the fallback looks worse in front of reviewers.
4. **Whatever the floor, write code to it.** Every recipe feature-detects with the exact checks the harness's floor shim removes (`'showModal' in HTMLDialogElement.prototype`, `'inert' in HTMLElement.prototype`, `'showPopover' in HTMLElement.prototype`, `document.startViewTransition`, `CSS.supports('anchor-name: --a')`, `CSS.supports('color: oklch(from red l c h)')`).

**Kill condition for recommendation 1:** if Alt. Ego analytics (or Codemagic/TestFlight device data) show ≥ 2% of iOS sessions on 15.0–15.3, hold at 15.0.

## How to verify a floor claim

- **Feature support:** `node .claude/skills/ui-libraries/recipes/run.mjs --engines webkit`. Playwright WebKit 26.5 says whether the engine family implements it, and `--floor` simulates the absence of the 15.4+ APIs. **Neither is iOS 15.** A FAIL in WebKit is decisive; a PASS is not proof for an old iOS.
- **The real floor:** a TestFlight build on the oldest device in hand. Codemagic is the only iOS path from this Windows box (`project_mobile_shipping_lane` memory).

## Sources

- https://developer.apple.com/support/app-store/ (iOS 26 share, measured June 7, 2026), fetched 2026-10-18
- https://capacitorjs.com/docs/ios (Capacitor v8: "iOS 15+ is supported", Xcode 26.0+), fetched 2026-10-18
- `references/platform-overlays.md`, `platform-motion.md`, `platform-css.md`, `platform-forms-input.md` (BCD 8.1.6 versions and their own sources)
- `C:/Users/lionelke/Downloads/altego-wt/*/ios/App/App.xcodeproj/project.pbxproj` (deployment target, read 2026-10-18)
