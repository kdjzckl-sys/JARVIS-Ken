# Mobile shipping — ground truth and locked decisions

> Lane opened 2026-08-30. Scope: getting Kenneth's web apps onto **iOS and
> Android** as installable, submittable apps. Capacitor is the delivery
> mechanism, not the subject — the subject is everything between "the web app
> works in Chrome" and "a stranger downloaded it from a store."
>
> **Out of lane:** the visual design of app surfaces (that is `app-ui/`), and
> Alt. Ego's own world/register design (that is `altego-ui/`).
>
> Every number below was read out of the repo on 2026-08-30, not recalled.
> Anything marked **[perishable]** has an expiry and lives in `store-gates.md`.

---

## 1. What actually ships today (verified in the repo)

`C:\Users\lionelke\Downloads\Alt.-Ego-` is a Capacitor wrapper around a single
HTML file. That is the whole architecture and it is worth saying plainly,
because most Capacitor advice on the internet assumes a bundler and a framework
router, and almost none of it applies.

| Thing | Value | Source |
|---|---|---|
| Capacitor | **8.4.1** (`core`, `android`, `ios`, `app`); CLI 8.4.1 | `package.json` |
| App ID | `com.altego.app` | `capacitor.config.ts` |
| App name | `Alt. Ego` | `capacitor.config.ts` |
| Web dir | `www` — built by `scripts/build-www.mjs` | `capacitor.config.ts` |
| Android min SDK | **24** (Android 7.0) | `android/variables.gradle` |
| Android compile / target SDK | **36 / 36** (Android 16) | `android/variables.gradle` |
| iOS deployment target | **15.0** | `ios/App/App.xcodeproj/project.pbxproj` |
| iOS CI | Codemagic, `mac_mini_m2`, node 20.18.3, `xcode: latest` | `codemagic.yaml` |
| iOS distribution | `app_store` → TestFlight | `codemagic.yaml` |
| Deep link | `altego://auth/callback`, handled by `@capacitor/app` `appUrlOpen` | `alt-ego-app.html` |

**Kenneth builds on Windows.** That is the single most consequential fact in
this lane and it drives almost every decision below.

---

## 2. The Windows constraint, stated once

There is no Xcode on this box and there never will be. Everything Apple-shaped
is therefore either **remote** or **impossible**:

- **Android: fully local.** `npm run cap:android` builds and runs on this
  machine. Android Studio, the emulator, a USB device — all available.
- **iOS: remote only.** `npm run cap:ios:sync` can prepare the native project
  on Windows, but **compiling, signing and submitting an iOS app requires
  macOS.** Codemagic's Mac Mini M2 is how that happens here, and the free tier
  is 500 build-minutes a month. That is the reason `codemagic.yaml` exists; it
  is not a convenience.
- **The iOS Simulator is not available on Windows either**, which is why the
  lane cannot answer "how does it look on an iPhone" locally by any means.

**Corollary that keeps being learned the hard way:** iOS problems are found
*late*, after a cloud build, in minute-denominated units. Front-load everything
that can be checked without a Mac.

---

## 3. Support is an engine question; cost is a hardware question

This distinction is the most useful thing this lane has produced, and it came
out of four items that had all been filed as "blocked on an on-device session"
when only two of them were.

- **"Does the engine implement X?"** is answerable *without a device.*
  Playwright ships a **WebKit** build that runs on Windows. On 2026-08-30 it
  answered the View Transitions question the `altego-ui` lane had been holding
  for a day, and the answer was a clean pass on all five capabilities with
  **zero differences from Chromium**. See `altego-ui/webkit-probe.mjs`.
- **"Does it hold frame rate?"** is *not*. You cannot buy a performance
  measurement with a better browser. Desktop Chromium returns 60fps for all
  four depth-stack tiers, which is the instrument reporting the wrong hardware
  rather than a pass — and an emulator does not fix this either, because
  emulator frame rates are the *host's* frame rates.

**Rule: before filing something as blocked on hardware, ask whether it is a
support question wearing a performance question's coat.** Half of them are.

**And the honest caveat on the engine half:** Playwright's WebKit is a build of
WebKit trunk with Playwright patches. It is not Safari and it is not iOS
WKWebView, which lags trunk. A PASS means "the engine family implements this"
— much stronger than a compatibility table, still not the shipping target. A
FAIL is close to decisive in the negative.

---

## 4. The deployment target is a reach decision, and nobody made it

`IPHONEOS_DEPLOYMENT_TARGET = 15.0` is the Capacitor default. It has never been
chosen. It is currently costing nothing and it is worth knowing why:

Same-document View Transitions shipped in **Safari 18** — so on iOS the API
exists from **iOS 18**. Per Apple's own App Store measurement (June 2026),
**14% of devices run iOS 18 and 7% run something older.** So roughly **93% of
iOS devices have the API** and about **7% get the instant-cut fallback** the
`altego-ui` lane built and verified.

That is a good outcome, and it is a *measured* one rather than a hopeful one.
The point of writing it down: **a deployment target is a statement about who
gets the fallback**, and it should be revisited whenever a feature's floor is
higher than the target. Raising the target does not add capability to old
devices — it removes those devices.

---

## 5. A runbook rots faster than a rule

`codemagic.yaml`'s setup checklist, step 6, says:

> Add `altego://auth/callback` to Supabase → Authentication → URL Configuration
> → Redirect URLs

Alt. Ego moved **off Supabase to Neon on 2026-08-17** with a self-hosted
magic-link + Google auth seam. The app says so in its own source: *"ALT. EGO
AUTH SEAM (self-hosted — replaces Supabase Auth)."* The deep link is handled by
the app's `appUrlOpen` listener, not by a Supabase redirect allowlist.

So a one-time setup checklist now points at a decommissioned backend. Anyone
following it configures a system that is not in the loop.

This is the same failure the `altego-ui` lane recorded as **ui-0049** — *a
brief's RULES survive being written away from the code; its CLAIMS about which
component exists do not.* A runbook is nothing but claims about which
components exist, so it rots fastest of all.

**Rule: every setup checklist gets a `verified: YYYY-MM-DD` line, and any step
naming a third-party service gets re-checked whenever that service changes.**

---

## 6. Standing constraints

- **Ship the working directory, not a commit** is a known trap in this stack
  (see the Auctus portal). For mobile the equivalent is worse: `npx cap sync`
  copies **`www/`**, which `build-www.mjs` regenerates. An uncommitted edit to
  `alt-ego-app.html` ships. A committed one that was never built does not.
  **Build, then sync, then verify what landed in `www/` — never assume.**
- **`CAP_DEV_SERVER_URL` must never be set in a production build.** It points
  the WebView at a remote URL with `cleartext: true`. `capacitor.config.ts`
  already says this in a comment; it is not enforced anywhere.
- **Capacitor version pins are exact (8.4.1) and should stay exact.** A floating
  Capacitor major across a Codemagic build is a remote failure that costs build
  minutes to discover.
- **Ultron gates the mobile surface** exactly as it gates a deploy — deep links,
  the WebView's allowed origins, the cleartext flag, and anything in the
  signing chain are all security surfaces (CLAUDE.md §6).
