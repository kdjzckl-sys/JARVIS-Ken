# App UI — study/build queue

> One target per line, ranked. Top uncommented line goes next.
> In lane: interface craft true of ANY phone app — platform conventions, touch
> input, WebView-vs-browser differences.
> Out of lane: Alt. Ego's worlds, materials and art (`altego-ui/`); store
> submission and native build (`mobile-shipping/`).

## P0 — a mis-tap here is destructive, not annoying

# The accountability board's action row.  [done 2026-08-30 - `Complete` and `Miss` were adjacent 17px buttons and `Miss` was the NARROWEST control at 38px. A false `Miss` lands in computeUserStanding()'s reliability axis, weight 0.30, the heaviest - it corrupts a score he earned, it does not merely annoy. All three actions 48px with 12px separating affirmative from destructive (spacing as a SAFETY control). First attempt passed every target and was still wrong: it squeezed the commitment TEXT to 3 lines, content losing to controls. Wrapping the actions onto their own full-width line on phone restored one line of text and a 97px row vs 96px before - the density argument for tiny buttons was never real, the row was already 96px tall. ALSO FOUND: the file already had a 44px touch-target pass citing "iOS HIG + Android Material minimum: 44x44px" - wrong about Material (48dp), and sitting LATER in the sheet so it won on source order and made a new 48px rule look broken. One block decides the floor now.]

# The remaining 34.  [done 2026-08-30 - 36 flagged -> 0 real defects across 21 screens, zero JS errors. Includes the Roll's own scope tabs, shipped the same day by the session that wrote the rule. The hobby check-in button had NO class and inline styles, so no stylesheet rule could reach it - it has one now. Small affordances (checkbox, close button) keep their visual size and get a transparent 48px `::before` hit area instead.]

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

Re-run the audit after ANY control-sizing change, with `auditAllScreens()` from
`touch-target-audit.js` v2.1 — not the numbers in `state.md`, which are a
snapshot. Two tool behaviours to know before reading its output: a control can
legitimately PASS with a small box and an expanded hit area (`ok (hit area
expanded)`), and `UNKNOWN` means the probe could not place the element on
screen — it is never a pass. The clipped-text companion check reports any
hit-expanded control as clipped, because an absolutely-positioned `::before`
inflates `scrollWidth`; that is a known false positive.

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

# Hover-only affordances.  [done 2026-08-30 - TWO HALVES, one empty and one real. REVEALS: verified empty - exactly one rule hides something behind hover (`.world-portal::before`, a decorative glow) and nothing becomes unreachable. STICKY: real and totally unguarded - 73 :hover rules, `grep -c "hover: hover"` = 0, so on touch every one applies on tap and stays until you tap elsewhere. The visible class is the 11 that change transform/box-shadow on a real element; neutralised under `@media (hover: none)`, which is the right query rather than `pointer: coarse` (a touchscreen laptop has a coarse pointer AND real hover, and should keep it).]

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
