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


## 2026-08-30 (later) — the config P0s, and an instrument for the session I cannot run

### Fixed, both P0s

**Pinned the Xcode toolchain.** `xcode: latest` → `26.4` in both workflows.
Apple has required an Xcode 26 / iOS 26 SDK build for every submission since
2026-04-28, so that line sits under a **submission gate** — and a floating alias
there lets a Codemagic-side bump change the build with no commit on this side,
failing remotely on a 500-minute monthly budget. A pinned toolchain one version
stale fails *loudly at submission*, which is strictly better. Codemagic resolves
patch precision, so `26.4` tracks 26.4.x; their default was 26.4.x on this date.

**Fixed the runbook step and dated the checklist.** Step 6 said to add
`altego://auth/callback` to **Supabase → Redirect URLs**. Alt. Ego left Supabase
on 2026-08-17. Rewritten to say what actually has to be true — the scheme is
registered in the iOS project, and whatever issues the magic link emits the
custom scheme for a native build, because a packaged app's origin is
`capacitor://localhost` and cannot be clicked from an email. The checklist now
carries `verified: 2026-08-30`.

### The finding I did not expect

**Every commit made today is on a local branch with no upstream.**
`deploy/altego-backend-render`, **12 commits ahead of `main`, zero pushed.**
Codemagic triggers only on a push to `main`, so none of today's work is visible
to any build, any deploy, or anyone else.

This is the mirror of the trap already recorded for the Auctus portal — there,
*deploys ship the working directory, so an unmerged branch is a prod risk*. Here
it is the opposite failure with the same root: **the branch and the pipeline
disagree about where work lives.** Left alone deliberately; merging and pushing
is outward-facing and Kenneth's call, and pushing to `main` also spends a build
minute by design.

The trigger itself is correctly scoped (`main` only) and I have annotated it
with what it costs, since widening it to feature branches would spend the
month's budget on work-in-progress.

### The instrument: `device-probe.html`

Three items are blocked on hardware. Without an instrument, that session is
exploratory fumbling on a borrowed phone. This answers all three in one run and
emits copyable JSON: engine + Chromium/WebKit version, the four safe-area
insets, a keyboard test driven off `visualViewport`, the capability set, and a
three-tier frame-rate harness (plain / parallax / grain).

Two things designed in from what this lane has already paid for:

- **`viewport-fit=cover` is on the meta tag**, and the comment says why: without
  it `env(safe-area-inset-*)` is zero on *every* device, correctly — so probing
  insets on a page that has not opted into the full screen measures the meta
  tag, not the WebView.
- **Sampling opens on the first scroll, never on page load.** The depth-stack
  harness returned "do NOT ship" on a 59fps run by counting load-time long
  tasks; a verdict that never changes is not a measurement.

**And the probe had a real bug, caught by testing it before trusting it.**
`worst5pctFps` took the value *at* the 5% boundary index — which lands just past
the bad frames. Fed 15 samples at 34fps and 285 at 59.5, it reported **59.5 as
the "worst" against a mean of 58.2**: an instrument that flatters the result.
Now it takes the **mean of the worst 5%**. Verified against three synthetic
cases — mixed (58.2 mean / 34 worst), uniformly smooth (60/60), uniformly bad
(28/28). **A synthetic input is how you find this before a device run you
cannot repeat.**

Also added a sampling progress readout: this gets run once, on a borrowed
phone, by someone who will not sit through an ambiguous pause.

## 2026-08-30 (fourth) — merged to main, and the pipeline was never runnable

Kenneth said merge. `main` fast-forwarded from `d222447` to the branch tip — a
strict fast-forward (`HEAD..main` was empty, so no conflict was possible), done
with `git branch -f` rather than a checkout so the dirty working tree was never
touched.

### Then the real finding

`codemagic.yaml` is tracked. **Every file its script steps need was not.**

| what CI runs | needs | was it on main |
|---|---|---|
| `npm ci` | `package.json`, `package-lock.json` | **no** |
| `npm run build` | `scripts/build-www.mjs` | **no** |
| `npx cap sync ios` | `capacitor.config.ts`, `ios/` | **no** |
| `xcode-project build-ipa` | `ios/App/App.xcodeproj` | **no** |

A build triggered from `main` would have failed **on the first line**. The iOS
pipeline has never been runnable from the repository — and this lane recorded it
two entries ago as functional-but-unverified. It was neither. **Reading a config
file tells you what a pipeline intends; only checking the tree tells you whether
it can run.**

Nothing was deliberately ignored, either — `.gitignore` had no entry for any of
it. It was simply never added.

### And a worse one, found while fixing that

`alt-ego-app.html` references `assets/archetypes/` in **three** places — the
reveal's ambient layer, the Astra cards, the nav avatar. **None of the twelve
portraits were tracked.** The art was wired in on 2026-08-23; for a week anyone
cloning `main` got broken images on the app's first screen. The lane that
generated, gated, regenerated and shipped that cast never checked whether it was
in the repo.

### Fixed

Added `package.json`, `package-lock.json`, `capacitor.config.ts`, `scripts/`,
`android/` (71 files), `ios/` (25) and `assets/` (15) — 119 files. Scanned the
staged diff for secret-shaped strings first; the only hits were the `js-tokens`
npm package and a comment. No keystores, no `.p8`, no provisioning profiles;
`android/gradle.properties` is the Capacitor default.

**Ignored `www/`** — `npm run build` and `cap sync` regenerate it, and
committing build output means a stale copy can ship instead of the real one.
Also ignored the local `*.bak` snapshots, which duplicate history git holds.

**Deliberately excluded: the `server/` Neon migration** (auth routes, migrations,
env example). That is a security surface and belongs behind Ultron's gate as its
own change, not swept in with a build fix.

### Verified by doing it, not by reasoning

Cloned `main` into a temp directory as a bare checkout and ran the exact build
step CI runs. `node scripts/build-www.mjs` → `www/index.html` written, **12/12
archetype JPEGs carried into the bundle**. `build-www.mjs` imports only
`node:fs`, so it runs before `npm ci` has fetched anything.

Still not pushed. `origin/main` is unchanged, and a push spends a build minute
by design.
