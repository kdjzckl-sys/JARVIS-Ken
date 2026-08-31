# App UI — what changes when a web UI becomes an app

> Lane opened 2026-08-30. Scope: **interface craft for software that runs as an
> installed app on a phone** — platform conventions, touch input, and the
> specific ways a WebView is *not* a browser tab.
>
> **This lane is not `altego-ui`.** That lane owns Alt. Ego's three worlds,
> their materials and registers, and its own art pipeline — the question "what
> should this product look like." This lane owns the question "what does any
> phone app owe its user regardless of how it looks." A rule here should be
> true for Alt. Ego, for a future Auctus client app, and for something Kenneth
> has not built yet. If it is only true for Alt. Ego, it belongs in `altego-ui`.
>
> Numbers below are cited. Where a claim is Apple's or Google's own, the source
> is linked; where it is an observation from this repo, it says so.

---

## 1. The premise: a WebView is not a browser, and that is where the bugs are

Alt. Ego ships as a Capacitor app — the same HTML that runs in Chrome runs
inside an Android System WebView or an iOS WKWebView. It is tempting to treat
those as "Chrome and Safari with no address bar." They are not, and the
differences cluster in exactly the places a designer touches last: **insets,
the keyboard, and the viewport.**

### `env(safe-area-inset-*)` can silently be zero

**Chromium WebView below version 140 reports `0px` for the safe-area inset CSS
variables** — not an error, not a warning, just zero. Anything written as
`calc(72px + env(safe-area-inset-bottom, 0px))` quietly becomes `72px`.

This is live in Alt. Ego today. The mobile tab bar uses
`padding: 6px 4px calc(6px + env(safe-area-inset-bottom, 0px))`, and the
Brotherhood Roll's docked row (built 2026-08-30) offsets against the same
variable. On an affected WebView both lose their safe-area term and drift under
the home indicator. **The fallback value in `env()` does not save you** — the
variable is *defined*, it is just wrong, so the fallback never fires. That is
the trap: a defaulted `env()` reads as defensive and is not.

`@capacitor-community/safe-area` exists precisely to patch this, applying native
padding below Chromium 140 and deferring to the native handling at 140+.

### The keyboard does not report its inset correctly

**The WebView has a known bug where bottom insets are not properly reported
while the software keyboard is shown — slated for a Chromium 144 fix.** Any
surface with a text input near the bottom of the screen is exposed. Alt. Ego has
several: the attestation textarea, the commitment input, the Inner Circle invite
field, the mentor chat composer.

### Two viewports, not one

A WebView tracks a **layout viewport** (page size, mostly static) and a **visual
viewport** (what the user can actually see, which moves with zoom, scroll and
system UI). `100vh` is a layout-viewport measurement. Anything pinned to the
bottom of the *visible* area needs the visual viewport, not `vh`.

**Rule: never verify a bottom-anchored element on desktop alone.** Desktop has
one viewport, no keyboard, and no insets, so it cannot show you any of these
three failures.

Sources: [capacitor-community/safe-area](https://github.com/capacitor-community/safe-area) ·
[Android Developers — window insets in WebView](https://developer.android.com/develop/ui/views/layout/webapps/understand-window-insets)

---

## 2. Touch targets are a floor, and the two platforms disagree

| Platform | Minimum | Note |
|---|---|---|
| **iOS (HIG)** | **44 × 44 pt** | points, not CSS pixels |
| **Android (Material 3)** | **48 × 48 dp** | ≈ 9mm physical, independent of screen size |
| **Spacing between targets** | **≥ 8dp / 16px** | |

Design to **48**, not 44 — it satisfies both, and the cost of the extra 4px is
almost always nothing. The human factor behind the number: an average finger
pad is 10–14mm and a fingertip 8–10mm, and the recommended physical target is
7–10mm, which is what 48dp produces.

**The target is not the ink.** A 12px icon inside a 48px hit area is fine; a
48px icon with a 20px hit area is not. Measure the *hit* area — which means
measuring the box, not looking at the render.

Sources: [Material Design 3 — accessibility structure](https://m3.material.io/foundations/designing/structure) ·
[LogRocket — accessible touch target sizes](https://blog.logrocket.com/ux-design/all-accessible-touch-target-sizes/)

---

## 3. What a phone app owes the user that a web page does not

These are the conventions a user brings *from other apps* and will judge yours
against without being able to name them:

- **A back gesture that works.** Android has a system back button/gesture; a
  WebView app that ignores it feels broken in a way users attribute to the app,
  not the platform. Capacitor surfaces this via `@capacitor/app`.
- **State that survives a cold start.** A phone app is killed and resumed
  constantly. Anything the user typed and did not submit should still be there.
  *(Alt. Ego's `saveState` writes to `sessionStorage` — which does not survive a
  process kill. It mirrors to a server profile when authed, so the durable path
  exists; the unauthed path does not. Noted, not yet a decided problem.)*
- **Offline is a state, not an error.** An installed app is expected to open.
- **The bottom of the screen is expensive and the top is cheap.** Thumbs reach
  the bottom; system UI also lives there. Every pixel of the bottom strip is
  contested by the home indicator, the keyboard, and the tab bar.
- **No hover.** Any affordance that only appears on `:hover` does not exist on a
  phone. Any `:hover` style that persists after a tap is worse than none.

---

## 4. Working rules for this lane

1. **Measure the box, not the render.** Every layout claim in the `altego-ui`
   lane that turned out to be wrong was wrong because someone looked instead of
   measuring — the plate band, the phone-invisible pathway phases, the carrier
   grid collapse. All three were visible only to `getBoundingClientRect`.
2. **Desktop cannot falsify a mobile claim.** It has one viewport, no keyboard,
   no insets, no touch, and — per `mobile-shipping/principles.md` §3 — the wrong
   hardware for any performance question.
3. **A defaulted `env()` is not a safe `env()`.** See §1.
4. **Prefer the stricter platform number.** 48 over 44. It removes a decision.
5. **A rule that is only true for Alt. Ego belongs in `altego-ui`.**
