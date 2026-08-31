---
name: webview-ui
description: Rules and audit tools for UI that runs as an installed phone app rather than a browser tab — Capacitor/WebView safe-area and keyboard traps, touch-target floors, and the desktop-cannot-falsify-mobile rule. Use whenever building, restyling, reviewing or debugging any surface that ships to iOS or Android (Alt. Ego, a Capacitor build, a WebView, anything phone-sized), when a layout looks right on desktop but wrong on a phone, when something is pinned to the bottom of the screen, when a tap target may be too small, or before claiming a mobile layout works. Keywords: capacitor, webview, wkwebview, safe area, env(safe-area-inset), notch, home indicator, keyboard inset, visual viewport, touch target, tap target, 44pt, 48dp, mobile layout, phone width, 414px, ios, android, native app, sticky bottom, bottom bar, tab bar.
---

# WebView UI — what changes when a web UI becomes an app

Full reasoning and evidence: `areas/learning/app-ui/`. Store and build rules:
`docs/mobile-shipping-rules.md`. This file is what you act on.

## The one rule everything else follows from

**Desktop cannot falsify a mobile layout claim.** A desktop browser has one
viewport, no software keyboard, no safe-area insets, no touch, and the wrong
hardware for any performance question. If a claim is about a phone, it has to be
measured at phone width at minimum, and on a device when it is about insets,
keyboard or frame rate.

## 1. A defaulted `env()` is not a safe `env()`

`env(safe-area-inset-*)` returns **`0px`** on Chromium WebView below version
140. The variable is **defined and wrong**, so the fallback in
`env(safe-area-inset-bottom, 0px)` **never fires**. Anything computing against
it silently loses the term and drifts under the home indicator.

The software keyboard's bottom inset is also mis-reported (Chromium 144 fix
pending), so every bottom-anchored text input is exposed.

There are two viewports — **layout** (page size, mostly static; what `100vh`
measures) and **visual** (what the user can actually see; moves with zoom,
scroll and system UI). Anything pinned to the bottom of the *visible* area needs
the visual viewport, not `vh`.

When you write a bottom-anchored rule, say in a comment what happens when the
inset is 0, and check whether the result is merely ugly or actually unusable.

## 2. Touch targets: design to 48, not 44

iOS HIG says 44pt; Material 3 says 48dp. **48 satisfies both and removes a
decision.** Keep targets ≥ 8px apart.

**Measure the box, not the ink.** A 12px icon inside a 48px hit area is correct;
a 48px icon with a 20px hit area is not. The hit area is the product of padding,
line-height and flex sizing — no stylesheet read tells you how big a button
actually is.

Audit with `areas/learning/app-ui/touch-target-audit.js`:

- `await auditAllScreens()` — drives every world/sub-screen. **Use this one.**
  Apps that keep hidden sub-screens in the DOM under-report ~5x on a single
  screen.
- `coveredTargets()` — a target can be a perfect 48px and still be unreachable
  because something `position: fixed` sits on top of it.

**Reading its output.** A control can legitimately pass with a *small box and a
large hit area* — a transparent `::before` is the right way to give a small
affordance a real target, and the audit reports that as `ok (hit area
expanded)`. `UNKNOWN` means the probe could not place the element on screen; it
is **never** a pass. And the clipped-text check flags every hit-expanded control,
because an absolutely-positioned `::before` inflates `scrollWidth` — a known
false positive, do not chase it.

**Before adding a floor, search for an existing one.** This app already had a
44px pass whose comment misquoted Material as 44dp, sitting later in the sheet
so it beat a newer 48px rule on source order and made it look broken. *A second
opinion about a floor is worse than either opinion.*

**Raising a target can break the layout around it.** Giving the accountability
board real hit areas first squeezed the commitment text into a 3-line column —
every target passed and the screen got worse. Check what lost the space.

**Rank fixes by consequence, not by size.** Two 17px buttons meaning opposite
things ("Withdraw" beside "Submit proof") is a real defect. A small decorative
close button is not.

## 3. What a phone app owes its user

- **The system back gesture works.** Ignoring it reads as a broken app, not a
  platform quirk. Capacitor: `@capacitor/app`.
- **State survives a cold start.** Phones kill apps constantly. `sessionStorage`
  does **not** survive a process kill — check where state actually lands before
  promising the user anything is saved.
- **Offline is a designed state, not an error.** An installed app is expected to
  open with no network. Audit CDN scripts and API calls for what happens when
  they all fail.
- **No hover.** A `:hover`-only affordance does not exist on a phone, and a
  `:hover` style that sticks after a tap is worse than none.
- **The bottom strip is contested** by the home indicator, the keyboard and the
  tab bar. Treat it as expensive.

## 4. Measuring, not looking

Every mobile layout claim this repo got wrong was wrong because someone looked
at a render instead of measuring a rect. Use `getBoundingClientRect`, and:

- **Only what is rendered counts.** Filter on `offsetParent` and drive every
  screen, or the audit silently under-reports.
- **Never measure a hidden surface by force-unhiding its ancestors** — it
  reports the right width and the wrong wrap. Drive the app's own navigation.
- **Read in a later frame.** A measurement taken in the same synchronous tick as
  the DOM write can report stale geometry. Use a double `requestAnimationFrame`.
- **Three visibility tests exist and are not interchangeable:** `offsetParent`
  is *layout*, opacity/visibility is *paint*, `pointer-events` is *interaction*.
  A panel hidden with `opacity: 0; pointer-events: none` is still in layout, so
  an audit keyed on `offsetParent` alone will report its controls as broken.
- **`elementFromPoint` is viewport-relative**, so an off-screen element returns
  `null` — indistinguishable from "covered by something". Scroll first, and
  report *unknown* rather than a verdict when you could not place it.
- **Check a tool's UNIT before quoting its number.** A probe that counts CSS
  properties is not counting elements — the same audit overstated a defect ~9x
  that way.

## 5. Before claiming a mobile surface works

1. Measured at **414 × 896** (and 360px if the design is dense).
2. Zero clipped text — `scrollWidth > clientWidth` on every leaf node.
3. Bottom-anchored elements clear the tab bar, measured, not assumed.
4. `auditAllScreens()` run and the new surface's targets accounted for.
5. Insets, keyboard behaviour and frame rate flagged as **on-device unverified**
   if no device was used. Do not call those verified from a desktop run.
