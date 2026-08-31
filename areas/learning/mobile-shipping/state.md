# Mobile shipping — run log

> One entry per session, appended newest-last.

## 2026-08-30 — lane opened, and one "blocked" item turned out not to be

Opened because four `altego-ui` items were all filed as *blocked on an on-device
session*, and the framing was wrong for two of them.

### The finding that opened the lane

**Support is an engine question; cost is a hardware question.** Those are
different problems and they had been filed under one label.

Playwright ships a **WebKit** build that runs on Windows. Installed it (59.6 MB,
WebKit 26.5 / playwright build 2336) and wrote
`altego-ui/webkit-probe.mjs`. Result — WebKit passes **every** capability the
view-transition and scroll work depend on, with **zero differences from
Chromium**:

`startViewTransition` ✓ · `view-transition-name` ✓ · `view-transition-class` ✓ ·
`@view-transition` parses ✓ · `animation-timeline: view()` ✓ — plus `:has()`,
`backdrop-filter`, `font-variant-numeric`, `position: sticky`, CSS nesting.

A live three-world crossing entered a transition with the correct destination
key each time and landed with the Roll rendering 47 rows and 5 carriers.

**The honest limit, which must travel with the result:** Playwright's WebKit is
WebKit trunk with Playwright patches. It is not Safari and not iOS WKWebView,
which lags trunk. A PASS means the engine family implements it — far stronger
than a compatibility table, still not the shipping target. A FAIL would have
been close to decisive in the negative.

The on-device session drops from four items to three. The remaining three are
all **paint cost**, which no browser choice can answer — and an emulator cannot
either, because emulator frame rates are the host's.

### A real bug, found only because WebKit ran

The probe reported page errors on both engines during a rapid world switch:

- WebKit: `AbortError: Old view transition aborted by new view transition.`
- Chromium: `Transition was skipped` ×2

`switchWorld()` used `t.finished.finally(...)`. **`.finally()` does not consume a
rejection — it re-throws.** An interrupted transition rejects *by design*, and
interrupting is exactly what tapping a second world does. So every fast world
tap had been raising an unhandled promise rejection since 2026-08-29.

The 08-29 rapid-tap test passed because it asserted on the **key state** and
never read the console. *A test that checks the state you were worried about
will not notice the failure you were not worried about.*

Then a second layer: catching only `finished` silenced Chromium and left WebKit
still throwing. **The two engines reject on different members of the
ViewTransition object** (`ready`, `updateCallbackDone`, `finished`). All three
are consumed now; both engines report zero page errors. Committed to the
Alt.-Ego- repo as `69e8e92`.

**This is the argument for the whole lane in one bug:** it was invisible in
Chromium's happy path, invisible in the lane's own test, and would have been
*completely* invisible on a packaged device where no console exists.

### Ground truth read out of the repo

Capacitor **8.4.1** · `com.altego.app` · webDir `www` · Android **minSdk 24,
compile/target 36** · iOS deployment target **15.0** · Codemagic `mac_mini_m2`,
node 20.18.3, `xcode: latest`, app_store → TestFlight. Full table in
`principles.md` §1.

### Store gates, checked today

- **Google Play: new apps and updates must target API 36 from 2026-08-31 —
  tomorrow.** The repo already carries `targetSdkVersion = 36`, so this clears.
  Worth noting *why*: Capacitor 8.4.1 ships a modern target by default, which
  makes a stale Capacitor pin a **store** risk, not just a tooling one.
- **Apple: submissions must be built with Xcode 26 / iOS 26 SDK since
  2026-04-28.** `codemagic.yaml` says `xcode: latest` — a **floating pin under a
  submission gate**, which is the thing CLAUDE.md §8 forbids everywhere else. It
  probably passes today and it fails remotely and silently the day it doesn't.
- **The deployment target is a reach decision nobody made.** iOS 15.0 is the
  Capacitor default. View Transitions need iOS 18; per Apple's June 2026 App
  Store data, 14% of devices are on iOS 18 and 7% older — so **~93% get the
  motion, ~7% get the verified fallback.** Good outcome, now a measured one.

### A runbook pointing at a decommissioned backend

`codemagic.yaml` step 6 tells you to add `altego://auth/callback` to **Supabase →
Authentication → Redirect URLs**. Alt. Ego left Supabase on 2026-08-17; the app
source says so in its own header (*"ALT. EGO AUTH SEAM (self-hosted — replaces
Supabase Auth)"*) and the deep link is handled by an `appUrlOpen` listener.

Same failure as ui-0049 — *a brief's RULES survive being written away from the
code; its CLAIMS about which component exists do not.* **A runbook is nothing
but claims about which components exist, so it rots fastest of all.** Every
checklist in this lane carries a `verified:` date from now on.

### Not done, deliberately

No build was run and no store was touched. The five **account** facts in
`store-gates.md` — Apple Developer membership, bundle-ID registration, App Store
Connect record, the four Codemagic secrets, Play Console — cannot be read from
this box and gate everything else. A green repo is not a shippable app, and
guessing at account state would be exactly the fabrication CLAUDE.md §3 rule 10
forbids.
