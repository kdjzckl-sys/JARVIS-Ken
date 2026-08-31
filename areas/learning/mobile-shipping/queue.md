# Mobile shipping — study/build queue

> One target per line, ranked. Top uncommented line goes next.
> Consumed entries get `# `-commented with a `[done YYYY-MM-DD]` stamp.
> In lane: everything between "the web app works in a browser" and "a stranger
> installed it from a store."
> Out of lane: app visual design (`app-ui/`), Alt. Ego's worlds (`altego-ui/`).

## P0 — blocks a submission

The five ACCOUNT facts in `store-gates.md` §"What is NOT verified". Does Kenneth
have a paid Apple Developer Program membership; is `com.altego.app` registered;
does an App Store Connect record exist; are the four Codemagic secrets set; is
there a Play Console account. None can be read from this box, all five gate
everything else, and a green repo means nothing without them. **Answer these
before spending a single build minute.** This is a Kenneth-hands item, not an
agent item.

# Pin the Xcode version.  [done 2026-08-30 - `latest` -> `26.4` in BOTH workflows. Codemagic resolves patch precision so this tracks 26.4.x; their default was 26.4.x on this date. Re-check docs.codemagic.io/specs/versions-macos/ when bumping.]

# Fix the stale Supabase runbook step.  [done 2026-08-30 - step 6 rewritten to describe what actually has to be true (scheme registered in the iOS project; the magic link must emit the custom scheme for native builds, because a packaged app's origin is capacitor://localhost and cannot be clicked from an email). Checklist now carries `verified: 2026-08-30`.]

# Merge to main.  [done 2026-08-30 - fast-forwarded d222447 -> 116d594 via `git branch -f`, so the dirty working tree was never touched. `HEAD..main` was empty, so no conflict was possible.]

# The pipeline was never runnable.  [done 2026-08-30 - codemagic.yaml was tracked and EVERY file its scripts need was not: package.json, package-lock.json, capacitor.config.ts, scripts/, ios/, android/. A build from main would have failed on `npm ci`, the first line. Nothing was gitignored - it was never added. Committed 119 files (no signing material; staged diff secret-scanned). www/ is now IGNORED because build output that can go stale must not outrank its source. ALSO: alt-ego-app.html referenced assets/archetypes/ in 3 places and none of the 12 portraits were tracked - a week of clones had broken images on the first screen. Verified by cloning main to a temp dir and running `node scripts/build-www.mjs`: www/index.html written, 12/12 art files in the bundle. LESSON: reading a config tells you what a pipeline INTENDS; only checking the tree tells you whether it can RUN.]

STILL NOT PUSHED - `origin/main` is unchanged. Kenneth's call: a push to main triggers Codemagic and spends a build minute by design. Before pushing, answer the five ACCOUNT facts above, or the minute buys a signing failure instead of an IPA.

The `server/` Neon migration is still uncommitted and deliberately so - auth routes, migrations and the env example are a security surface that belongs behind Ultron's gate as its own change. It is 14 modified/untracked paths including a DELETED server/routes/_supabase.js.

## P1 — the on-device session (the one thing this box cannot do)

ON-DEVICE MEASUREMENT SESSION — one sitting, one mid-tier Android, one iPhone.
**The instrument exists now: `device-probe.html` in this folder.** Serve it and
open on the phone, then run it AGAIN inside the Capacitor build — the two can
disagree and the Capacitor number is the one that counts. It emits copyable JSON
covering engine, all four insets, the keyboard (use the ON-SCREEN keyboard; a
Bluetooth one reports nothing), capabilities, and three frame-rate tiers.
Do not "improve" it without re-testing on synthetic inputs — its percentile was
wrong on the first write and reported a number better than the mean.
**Reduced from four items to three on 2026-08-30**: the WebKit *support*
question was answered off-device with Playwright WebKit and is closed. What
remains is genuinely hardware-bound and cannot be faked by a better browser or
an emulator (emulator frame rates are the host's):
  1. View-transition paint cost through Capacitor on a mid-tier Android.
  2. The `altego-ui` depth stack (`depth-stack.html`) tier separation — desktop
     Chromium returns 60fps for all four tiers, which is the instrument saying
     wrong hardware, not a pass.
  3. Real WKWebView confirmation of the view-transition behaviour Playwright's
     WebKit passed. Trunk WebKit is not iOS WebKit.
Run `altego-ui/accent-leak-probe.js` and the capability probe in
`altego-ui/evidence/2026-08-29-view-transitions.json` while there.

Android-first proving run. Android is fully local on Windows and iOS is not, so
every class of bug that is not Apple-specific should be found on Android for
free before a build minute is spent. Establish what that pass actually covers:
deep link round-trip, WebView storage persistence across cold start, back-button
behaviour, safe areas, keyboard-over-input, offline load. Write it down as a
checklist — the value is that it is repeatable, not that it is clever.

## P2 — build and release mechanics

`www/` provenance. `npx cap sync` copies `www/`, which `build-www.mjs`
regenerates from the working tree — so an *uncommitted* edit ships and a
*committed but unbuilt* one does not. Same class as the Auctus portal's
"deploys ship the working dir, not a commit." Decide whether the build script
should refuse on a dirty tree, or stamp the commit SHA into the bundle so a
shipped build can be traced back. Prefer the stamp: refusing blocks legitimate
dev, a stamp costs nothing and answers "what is actually on this phone."

`CAP_DEV_SERVER_URL` guard. A production build with it set points the WebView at
a remote origin with `cleartext: true`. Today that is prevented by a comment.
Make it structural — fail the build if the variable is present outside dev.
Ultron gate.

App icons and splash. `npm run cap:assets` exists (`@capacitor/assets` 3.0.5 +
`scripts/gen-source-assets.mjs`). Never run in this lane; unknown whether the
generated set is current with the app icon. Verify before submission — a wrong
icon is a resubmission.

## P3 — once something is actually in a store

Crash and error reporting from the WebView. A packaged Capacitor app has no
console anyone can read; a JS error that would be visible in dev is invisible in
the wild. The unhandled-rejection bug fixed on 2026-08-30 is the case in point —
it was found by running WebKit locally and would have been *completely silent*
on a real device. Decide the reporting path before shipping, not after.

Update strategy. A Capacitor app's web layer can be updated through the store
or, with a live-update mechanism, out of band. Out-of-band updates are a review
policy question as much as a technical one. Research before assuming it is
available.
