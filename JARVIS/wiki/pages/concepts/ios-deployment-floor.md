---
title: iOS deployment floor
type: concept
created: 2026-10-18
last_updated: 2026-10-18
sources: [2026-10-18-vision-ui-libraries-knowledge-base]
tags: [ui-libraries, ios, capacitor, platform, alt-ego]
status: stub
---

# iOS deployment floor

**The claim.** [[alt-ego]]'s `IPHONEOS_DEPLOYMENT_TARGET` is 15.0, a Capacitor default nobody chose (Capacitor 8's documented minimum is "iOS 15+"). iOS 15.0 has no `<dialog>`, `:has()`, `@layer`, `:focus-visible` or `oklch()` (all iOS 15.4), and 79% of all iPhones already run iOS 26 (Apple, devices that transacted June 7, 2026; 86% of those from the last four years). (2026-10-18-vision-ui-libraries-knowledge-base)

**Recommendation.** Raise the floor to 15.4 now: near-free, and it deletes the largest fallback layer. Decide 17.x with real device analytics. Apple does not publish the iOS version share below iOS 26.

**Later floors** (BCD 8.1.6, see [[mdn-browser-compat-data]]): 15.5 `inert`; 16.0 container queries; 16.2 `color-mix()`; 17.0 Popover API; 17.2 `linear()`; 17.5 `@starting-style`; 18.0 View Transitions and relative color syntax; 26 anchor positioning and scroll-driven animations; never in WebKit `interpolate-size` / `calc-size()`.

**Silent failures at 15.0–15.3:** an `@layer` block is dropped whole; a bare `:focus-visible` rule gives no focus ring; an `oklch` `@supports` gate passes on 15.4–17.x but then enables relative-color code that fails.

**Library consequences:** [[tailwind-css]] v4 needs Safari 16.4 (blocked); [[ionic-framework]] 9 needs iOS 16+ (blocked). The floor simulation in [[recipe-verification-harness]] drops 15.4+ selectors and removes APIs but does not reproduce old-engine bugs. Nothing was run on a physical device.

## Connections

- [[alt-ego]] — the app that ships with the floor (entity)
- [[jarvis]] — hosts the `ios-floor` systems file in the `ui-libraries` skill (entity)
- [[ui-library-layers]] · [[2026-10-18-vision-ui-libraries-knowledge-base]]
