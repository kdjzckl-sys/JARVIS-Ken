---
agent: vision
query: App Store + Google Play review requirements for Alt. Ego (Capacitor 8 WebView, Google + magic-link auth, AI reveals, Brotherhood UGC, 16+ floor)
date: 2026-10-17
mode: dossier
domain: devsecops
top_finding: Apple's guidelines were revised 2026-10-16. 1.2 now covers AI content apps and 5.1.2(i) requires consent before sharing data with third-party AI. Account deletion must also delete UGC shared with others, and an EULA minimum age above the calculated rating forces an age-rating override. For Alt. Ego that makes deletion with an attestation cascade, report/block on Brotherhood, and a native (non-browser) auth path the three certain-rejection blockers.
applies_to: [alt-ego]
connects_to: [alt-ego, 2026-10-06-capacitor-webview-bridge-deep-link-security, 2026-09-30-magic-link-passwordless-threat-model, 2026-10-14-aead-envelope-encryption-secrets-at-rest]
saved_by: ANVIL on Kenneth's approval 2026-10-18 (vision's own wiki write was denied by its walls)
---
# App Store + Play review bar for a Capacitor WebView app

## Mode
Dossier. Built from live first-party policy pages only, fetched 2026-10-17.

## Answer
The full checklist (24 Apple rows, 9 Play rows, 7 HIG rows) is at `os/forge/audits/2026-10-17-altego-app-store-checklist.md`.

- Load-bearing finding 1: Apple's deletion page requires deleting "user-generated content that's shared with others".
- Load-bearing finding 2: browser-based sign-in is called inappropriate under Guideline 4.
- Load-bearing finding 3: 4.8 names Google Sign-In, and its "exclusively own login" exemption doesn't cover an app that also offers Google.
- Load-bearing finding 4: 5.1.2(i) now names "third-party AI".
- Load-bearing finding 5: on the age-rating page, an EULA minimum age above the calculated rating forces an override.
- Load-bearing finding 6: Play requires an in-app deletion path plus a web link, and the Data safety form counts data collected by a WebView the app controls.
- Build floors: Xcode 26 (since 2026-04-28) and Play target API 36.

### Top 5 rejection risks for Alt. Ego (ranked)
1. No in-app account deletion (Apple 5.1.1(v), Play User Data). Deletion must cascade to attestations a user wrote about other members, and Play also needs a public web deletion page naming "Alt. Ego" as the listing does.
2. Brotherhood has no report, block, filter or published contact (Apple 1.2, Play UGC). Attestations about a real person are the bullying shape 1.2 names. The reviewer needs seeded demo content.
3. 4.2 "repackaged website", plus sign-in that leaves for the browser. Fix with native Google PKCE in an in-app auth sheet and the design-token pass.
4. 4.8 Login Services: add Sign in with Apple, plus Apple's `/auth/revoke` call inside the delete cascade.
5. 5.1.2(i) third-party AI consent before the first intake call. The privacy policy, the App Privacy label and Play's Data safety form must agree.

## How this connects to the wiki
- Strengthens: [[2026-10-06-capacitor-webview-bridge-deep-link-security]]. The CVE bump and loading the bundle locally rather than from server.url are also 2.5.2/4.2 hygiene.
- New page worth writing: [[app-store-review-webview-apps]]. A reusable bar for any hybrid app Kenneth ships.

## Where we're uncertain
- The full list of changes in the 10-16 revision (only partly read).
- The IARC questionnaire was not fetched. Play age signals were not fetched.
- Magic link as the 4.8 "equivalent option" is a reviewer judgment.
- Whether server-held Google tokens conflict with 5.1.1(v) is for ultron.

## Sources (accessed 2026-10-17, all primary)
1. developer.apple.com/app-store/review/guidelines/
2. developer.apple.com/help/app-review/guideline-reference/5-1-1-account-deletion
3. developer.apple.com/documentation/signinwithapplerestapi/revoke-tokens
4. developer.apple.com/app-store/app-privacy-details/
5. developer.apple.com/help/app-store-connect/reference/app-information/age-ratings-values-and-definitions/
6. developer.apple.com/help/app-store-connect/manage-app-information/set-an-app-age-rating/
7. developer.apple.com/news/upcoming-requirements/
8. HIG pages: layout, accessibility, typography, dark-mode, launching, buttons
9. support.google.com/googleplay/android-developer/answer/ 13327111, 10787469, 9876937, 9899034, 9898783, 11926878, 9867159, 9893335
