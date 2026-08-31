# App UI — sources

> Verified sources only. Where a claim is a platform vendor's own, that is the
> source cited; where it is an observation from Kenneth's repo, it says so.

## Platform-authoritative

- [Material Design 3 — accessibility structure](https://m3.material.io/foundations/designing/structure) — first-party for the 48dp target floor and 8dp spacing.
- **The local `apple-design` skill family** (`apple-design`, `-foundations`, `-materials`, `-motion`, `-os`, `-tactics`) — already on this box and authoritative for HIG. **Read these instead of sweeping the web for iOS guidance.** They cover the 44pt floor, Dynamic Type, safe areas, sheets/detents and the accessibility bar.
- [Android Developers — window insets in WebView](https://developer.android.com/develop/ui/views/layout/webapps/understand-window-insets) — first-party for the two-viewport model and how insets reach web content.

## The WebView-specific traps

- [capacitor-community/safe-area](https://github.com/capacitor-community/safe-area) — the plugin, and the clearest statement of the underlying bugs: `env(safe-area-inset-*)` reporting **0px below Chromium 140**, and the keyboard's bottom inset being mis-reported until a Chromium 144 fix. **This is the single highest-value source in the lane** because the failure is silent and no desktop browser reproduces it.

## Secondary, useful for the human factors

- [LogRocket — accessible touch target sizes](https://blog.logrocket.com/ux-design/all-accessible-touch-target-sizes/) — the finger-pad measurements (10–14mm pad, 8–10mm tip, 7–10mm recommended target) that explain *why* the platform numbers are what they are. Worth knowing so the floor is a reasoned number rather than a quoted one.

## Tools this lane owns

- `areas/learning/app-ui/touch-target-audit.js` — `auditAllScreens()` drives every world/sub-screen; `coveredTargets()` finds targets hidden under `position: fixed` chrome.

## Deliberately not used

Web-design galleries and "mobile UI trends" listicles. The `altego-ui` lane
already established these return nothing usable and burned a sweep proving it
(2026-08-22). The useful sources here are platform vendors, the plugin authors
who hit the bugs, and this repo's own measurements.
