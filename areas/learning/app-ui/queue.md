# App UI — study/build queue

> One target per line, ranked. Top uncommented line goes next.
> In lane: interface craft true of ANY phone app — platform conventions, touch
> input, WebView-vs-browser differences.
> Out of lane: Alt. Ego's worlds, materials and art (`altego-ui/`); store
> submission and native build (`mobile-shipping/`).

## P0 — a mis-tap here is destructive, not annoying

The accountability board's action row. `Withdraw` (66×**17**) sits beside
`Submit proof` (84×**17**), and the commitment checkbox is **15×15**. These
actions mean opposite things and the targets are a third of the 48px floor
against a 10–14mm finger pad. Fix this one first not because it is the smallest
but because it is the only place in the app where the wrong tap **destroys
state the user earned**. Raise the hit area without changing the ink — padding,
not font size — and keep the compact board's visual density, which was a
deliberate choice.

## P1 — the WebView traps, which desktop cannot show you

`env(safe-area-inset-*)` returns **0px on Chromium WebView < 140**, and the
`env()` fallback never fires because the variable is defined-but-wrong. Six
usages in the app, including the mobile tab bar and the Roll's docked row. Decide
between `@capacitor-community/safe-area` (patches natively below 140, defers at
140+) and accepting the drift on old WebViews. **Do not decide this from a
desktop browser — it cannot reproduce the failure.** Pairs with the on-device
session in `mobile-shipping/queue.md`.

Keyboard-over-input sweep. The WebView does not report the bottom inset
correctly while the keyboard is up (Chromium 144 fix pending). Alt. Ego has at
least four bottom-anchored inputs — the attestation textarea, the commitment
input, the Inner Circle invite field, the mentor composer. Establish for each:
does the field stay visible, does the submit button stay reachable, does the
page scroll or resize. This is an on-device item; an emulator is acceptable here
because it is a layout question, not a performance one.

The remaining 34 undersized targets, ranked by consequence rather than by size.
Full list from `touch-target-audit.js` → `auditAllScreens()`; re-run it rather
than trusting the numbers in `state.md`, which are a snapshot. **Includes the
Roll's own scope tabs (78×28), shipped 2026-08-30 by the same session that wrote
the 48px rule** — fix those with the batch, not specially.

## P2 — conventions this app has not decided

Android system back. A WebView app that ignores the back gesture feels broken in
a way users blame on the app. Capacitor surfaces it via `@capacitor/app`.
Establish what back should DO at each level — sub-screen → world → home → exit —
before wiring it, because "go back" in a four-world app with sub-navs is a
product question first.

Cold-start state survival. `saveState()` writes to **sessionStorage**, which does
not survive a process kill — and a phone kills apps constantly. The durable path
exists (`pushProfile()` mirrors the whole state object to the server profile)
but only when authed. So an unauthed user loses everything to a backgrounded
app. Decide whether that is acceptable; if not, the fix is a store change, not a
UI change. *(Discovered 2026-08-30 while checking that an attestation persists.)*

Hover-only affordances. Any `:hover` reveal does not exist on a phone, and any
`:hover` style that sticks after a tap is worse than none. Sweep for both —
`.world-portal:hover`, `.dash-card:hover .dash-card-meta` and the `.btn-small`
hovers are the known ones.

## P3 — the layer above craft

Platform-native conventions worth knowing but not yet needed: iOS sheet detents
and the Android bottom-sheet equivalent, pull-to-refresh semantics, haptics
through Capacitor, and what a "settings" screen is expected to contain on each
platform. Read the local `apple-design` skill family for the iOS half rather
than sweeping the web — it is authoritative and already on the box.

Offline as a state. An installed app is expected to open with no network. Alt.
Ego currently loads two CDN scripts (`luxon`, `astronomy-engine`) and calls
`/api/*`. Establish what the app is when all of that fails — a designed state, or
a broken screen.
