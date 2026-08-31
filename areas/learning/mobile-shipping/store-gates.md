# Store gates — the perishable facts

> **Everything on this page has an expiry.** Store requirements are dated
> policy, not knowledge; a fact here that is six months old is a liability, not
> a reference. Treat an unverified row exactly like a dead model pin: *a listing
> is not an entitlement, and a policy you read last quarter is not a policy.*
>
> Each row carries the date it was verified and the source. **Re-verify before
> any submission**, not on a schedule.

---

## Google Play

| Gate | Requirement | Status here | Verified |
|---|---|---|---|
| Target API — **new apps and updates** | **API 36 (Android 16)** from **2026-08-31** | ✅ repo is `targetSdkVersion = 36` | 2026-08-30 |
| Target API — **existing apps** | **API 35+** to stay available to new users on newer devices | ✅ | 2026-08-30 |
| Extension | Requestable to **2026-11-01** | not needed | 2026-08-30 |

**The deadline is 2026-08-31 — tomorrow — and Alt. Ego already clears it.**
`android/variables.gradle` has carried `targetSdkVersion = 36` since before this
was checked, so this is a near-miss that was already handled rather than a fire.
Worth noting *why* it was fine: Capacitor 8.4.1 ships a modern target by
default. Staying current on Capacitor is, in practice, how this gate keeps
getting met without anyone thinking about it — which is also why a stale
Capacitor pin is a store risk and not just a tooling risk.

Sources: [Play Console Help — target API level requirements](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en) ·
[Median.co summary](https://median.co/blog/google-plays-target-api-level-requirement-for-android-apps)

---

## Apple App Store

| Gate | Requirement | Status here | Verified |
|---|---|---|---|
| Build toolchain | **Xcode 26+ / iOS 26 SDK** for any submission, from **2026-04-28** | ⚠️ **unverified** — `codemagic.yaml` says `xcode: latest` | 2026-08-30 |
| Age rating questionnaire | Answers required, was due **2026-01-31** | ⚠️ **unknown** — no app record confirmed | 2026-08-30 |
| Deployment target | Free choice; building with the iOS 26 SDK does **not** force a higher floor | ✅ 15.0, deliberate as of `principles.md` §4 | 2026-08-30 |

**The one to actually check.** `xcode: latest` is *probably* fine — Codemagic
tracks current Xcode — but "probably" is how you spend build minutes on a
rejection. `latest` is also a **floating pin**, which this repo's own routing law
forbids elsewhere for exactly this reason (CLAUDE.md §8: never float an alias
under work that matters). Two options, and the second is better:

1. Leave `latest` and accept that a Codemagic-side Xcode bump can change a build
   with no commit on this side.
2. **Pin the Xcode version explicitly** and bump it deliberately. A pinned
   toolchain that is one version stale fails loudly at submission; a floating
   one fails silently at build time, remotely, on the free tier's clock.

Sources: [Apple Developer — upcoming SDK minimum requirements](https://developer.apple.com/news/?id=ueeok6yw) ·
[Apple Developer — upcoming requirements](https://www.developer.apple.com/news/upcoming-requirements/) ·
[Capawesome — Xcode 26 requirement for Capacitor apps](https://capawesome.io/blog/xcode-26-requirement-for-capacitor-apps/)

---

## iOS version reach (drives the deployment-target decision)

Per Apple's own App Store measurement, **June 2026**: iOS 26 dominant,
**iOS 18 = 14%**, **older than iOS 18 = 7%**.

Consequence for the current build: same-document View Transitions require
Safari 18 / iOS 18, so **~93% of iOS devices get the world-crossing motion and
~7% get the verified instant-cut fallback.** That is a measurement, not an
estimate, and it is the number to re-pull before deciding the fallback is no
longer worth maintaining.

Sources: [AppleInsider — iOS 26 vs iOS 18 update rates](https://appleinsider.com/articles/26/06/10/fewer-iphone-users-are-updating-to-ios-26-than-they-did-with-ios-18) ·
[caniuse — View Transitions (single-document)](https://caniuse.com/view-transitions) ·
[WebKit — features in Safari 18.2](https://webkit.org/blog/16301/webkit-features-in-safari-18-2/)

---

## What is NOT verified here

- Whether an **App Store Connect app record** exists for `com.altego.app`.
- Whether the **bundle ID is registered** in the Apple Developer Portal.
- Whether the four Codemagic secrets are set (`APP_STORE_CONNECT_*`,
  `APPLE_TEAM_ID`).
- Whether Kenneth has a **paid Apple Developer Program** membership at all,
  which everything above presumes.
- Any **Play Console** account state.

All five are account facts, not repo facts, and none of them can be read from
this box. They are the real gate before any of the above matters — listed here
so nobody mistakes a green repo for a shippable app.
