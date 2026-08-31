# Mobile shipping — sources

> Verified sources only. A source that could not be checked is not listed.
> **Store policy is dated, not permanent** — a link here is where to RE-CHECK,
> never a fact to quote from memory. See `store-gates.md` for the dated rows.

## Primary — the repo itself (highest trust, re-readable)

The most reliable source in this lane is `C:\Users\lionelke\Downloads\Alt.-Ego-`.
Everything in `principles.md` §1 was read out of it on 2026-08-30:
`package.json`, `capacitor.config.ts`, `android/variables.gradle`,
`ios/App/App.xcodeproj/project.pbxproj`, `codemagic.yaml`, `alt-ego-app.html`.

**Read the repo before reading anything below.** The 2026-08-30 session found a
setup checklist pointing at a backend decommissioned five months earlier — an
external source would never have caught that, and a confident answer from
memory would have repeated it.

## Store policy (re-check before every submission)

- [Play Console Help — target API level requirements](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en) — first-party, authoritative.
- [Apple Developer — upcoming SDK minimum requirements](https://developer.apple.com/news/?id=ueeok6yw) and [upcoming requirements](https://www.developer.apple.com/news/upcoming-requirements/) — first-party.
- [Median.co — Play target API summary](https://median.co/blog/google-plays-target-api-level-requirement-for-android-apps) — secondary, useful for the dates in one table. Confirm against the first-party page.
- [Capawesome — Xcode 26 requirement for Capacitor apps](https://capawesome.io/blog/xcode-26-requirement-for-capacitor-apps/) — secondary, but specifically about Capacitor, which is the relevant framing here.

## Engine capability and reach

- [caniuse — View Transitions (single-document)](https://caniuse.com/view-transitions) — support matrix. **A matrix is a claim, not a measurement**; the lane's own `altego-ui/webkit-probe.mjs` outranks it, and a device outranks both.
- [WebKit blog — features in Safari 18.2](https://webkit.org/blog/16301/webkit-features-in-safari-18-2/) — first-party for what shipped when.
- [AppleInsider — iOS 26 vs iOS 18 update rates](https://appleinsider.com/articles/26/06/10/fewer-iphone-users-are-updating-to-ios-26-than-they-did-with-ios-18) — secondary, reporting Apple's own App Store figures. Prefer Apple's page directly when a decision rides on it.

## Tools this lane owns

- `areas/learning/altego-ui/webkit-probe.mjs` — runs the app in Playwright's WebKit and Chromium, diffs capability support and page errors. **Answers support, never cost.**

## Deliberately not used

Generic "how to build a Capacitor app" tutorials. This app is a Capacitor
wrapper around **one HTML file** with no bundler and no framework router;
nearly all such material assumes both. It has produced nothing usable and
should not be re-swept.
