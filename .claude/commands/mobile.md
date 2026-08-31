---
description: The mobile front door — audit, build, or gate the iOS/Android app. Reads the store gates, runs the phone-width audits, and never guesses account state.
---

# /mobile [audit | gates | build | probe]

Front door to the mobile lane. Alt. Ego ships as a **Capacitor 8.4.1** wrapper
around a single HTML file: Android is fully local on Windows, **iOS is
remote-only** via Codemagic's free tier (500 min/month → TestFlight).

If the argument is empty, ask once which of the four modes — do not guess, they
cost very different things.

## Read first

- `docs/mobile-shipping-rules.md` — the ten standing rules (R1–R10) and Ultron's
  mobile checklist. This is the short form; act on it.
- `areas/learning/mobile-shipping/store-gates.md` — the **perishable** facts.
  Anything here older than the last submission is a liability, not a reference.
- `areas/learning/app-ui/principles.md` — the WebView traps.
- The `webview-ui` skill for any UI work.

---

## `audit` — is the app phone-ready

Serve the app locally and drive it at **414 × 896**, then:

1. `areas/learning/app-ui/touch-target-audit.js` → **`auditAllScreens()`**, not
   the single-screen function. Hidden sub-screens live in the DOM; a one-screen
   audit under-reports ~5x.
2. `coveredTargets()` — a 48px target under a `position: fixed` element is
   unreachable.
3. Clipped text: `scrollWidth > clientWidth` on every leaf.
4. Every `env(safe-area-inset-*)` usage — state what each becomes when the inset
   is **0px**, which is what Chromium WebView < 140 reports. **The `env()`
   fallback does not fire**, because the variable is defined-and-wrong.

Report findings **ranked by consequence, not by size**. Two adjacent small
buttons that mean opposite things outrank a small decorative one.

## `gates` — can this be submitted

Re-verify every row in `store-gates.md` against the live policy pages and stamp
today's date. Then check the repo against them: Android `targetSdkVersion`, the
Xcode pin in `codemagic.yaml`, the iOS deployment target.

**Then stop and ask Kenneth about the five account facts** — Apple Developer
membership, bundle-ID registration, App Store Connect record, the four Codemagic
secrets, Play Console. None are readable from this box. **A green repo is not a
shippable app, and inferring account state is fabrication** (CLAUDE.md §3
rule 10).

## `build` — produce a build

Android is local; iOS burns metered minutes, so **R1: front-load everything that
does not need a Mac.** Before any Codemagic run, everything findable on Android
or in a browser must already be found.

- `npm run build` → `npx cap sync` → verify **what actually landed in `www/`**.
  `sync` copies the working tree, so an uncommitted edit ships and a committed
  but unbuilt one does not (R4).
- Confirm `CAP_DEV_SERVER_URL` is **absent** (R5) — it points the WebView at a
  remote origin with cleartext on.
- Hand the deep-link, signing and bundle-secret surfaces to **Ultron** before
  submission (CLAUDE.md §6; checklist at the foot of the rules doc).

## `probe` — answer an engine question without a device

`node areas/learning/altego-ui/webkit-probe.mjs` (set `PW_ROOT` if Playwright
has moved). Runs the page in **WebKit and Chromium** side by side and diffs
capability support plus page errors.

**R2: support is an engine question, cost is a hardware question.** Use this for
"does WebKit implement X". Do **not** use it for frame rate — Playwright's
WebKit is trunk + patches, not iOS WKWebView, and no browser choice answers a
performance question. Say which one you answered.

---

## Never

- Assume account, store or signing state. Ask.
- Call insets, keyboard behaviour or frame rate **verified** from a desktop run
  — flag them on-device-unverified.
- Submit anything. This command prepares and gates; Kenneth submits.
