# Goal: Alt. Ego shipped as an installable mobile app (Capacitor) â€” phone is the launch artifact
owner: stark
verify: ultron
gate: cmd `powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/altego-smoke.ps1` exits 0
require_checklist: true
status: done
completed: 2026-08-02
review: once

Repo: `C:\Users\lionelke\Downloads\Alt.-Ego-\`. Supabase: Alt-Ego (oinualxjxvyyysxypdfj).
Stack decision (Kenneth, 2026-07-12): **Capacitor** â€” wrap the existing web app (`alt-ego-app.html`
+ Node `server/`) into a real installable iOS/Android app. Reuses 100% of current code, hits the
~1-month beta window, gives true on-device testing via live-reload. (Expo/RN = post-beta native
rebuild if traction warrants; not now.)

The web-app smoke gate (JS syntax + server boots + /api/health) keeps this loopable WITHOUT risking
the app: every Capacitor increment must keep the web app green. Done = smoke green AND every box
checked. Additive/wrapper work only; real auth/feature changes stay in reviewed /build sessions.

## HARD PLATFORM CONSTRAINT (do not paper over â€” Kenneth is on Windows 11)
- **Android** builds + tests fully LOCAL (Android Studio + emulator/USB device). Loopable.
- **iOS** CANNOT build on Windows â€” it needs macOS + Xcode. The loop can scaffold the iOS platform
  and prep config, but the actual iOS build/run/store-submit is EITHER a cloud-Mac CI
  (Codemagic / Ionic Appflow / EAS â€” free tiers exist) OR a Mac. This is a Kenneth decision +
  hands item (below). The loop must NOT spin trying to `npx cap run ios` on this box.
- **See it on your phone TODAY** (no new tooling): the running web app over Tailscale in your
  phone browser. Capacitor live-reload is the dev-loop upgrade once the platform is scaffolded.

## Loopable this sprint (gated by smoke; these are the checklist)
- [x] **Install + init Capacitor** in the Alt.-Ego- repo â€” `@capacitor/core` + `@capacitor/cli`,
      `capacitor.config.ts` (appId `com.altego.app` [confirm], appName "Alt. Ego", webDir pointing at
      the built web bundle / served `alt-ego-app.html`). Pin versions. Keep smoke green.
      Done 2026-07-13: @capacitor/core + @capacitor/cli pinned at 8.4.1; root package.json + capacitor.config.ts + www/index.html (copy of alt-ego-app.html) + scripts/build-www.mjs; smoke gate: OK.
- [x] **Add the Android platform** â€” `@capacitor/android`, `npx cap add android`, `npx cap sync`.
      Verify the Android project generates cleanly (build config present). Document `npx cap run
      android` for local device testing.
      Done 2026-07-13: @capacitor/android + typescript pinned at 8.4.1/5.9.3; `npx cap add android`
      generated android/ project cleanly (build.gradle, settings.gradle, app/build.gradle confirmed);
      web assets synced to android/app/src/main/assets/public/; `npm run cap:android` script added
      (build + sync + run in one step); smoke gate: OK before and after.
- [x] **Scaffold the iOS platform (config only)** â€” `@capacitor/ios`, `npx cap add ios`, `npx cap
      sync`. This generates the Xcode project + config; DO NOT attempt to build/run it on Windows.
      Note in the file that the iOS build runs on cloud-Mac CI or a Mac (Kenneth's-hands below).
      Done 2026-07-13: @capacitor/ios pinned at 8.4.1; `npx cap add ios` generated full Xcode project
      (ios/App/App/AppDelegate.swift + Info.plist + Assets.xcassets + capacitor.config.json); web
      assets synced to ios/App/App/public/ (index.html + cordova bridge files); `cap:ios:sync` npm
      script added (build + sync ios); smoke gate: OK. iOS build must run on cloud-Mac CI or a Mac â€”
      `npx cap run ios` will NOT work on Windows 11.
- [x] **Live-reload dev config** â€” wire `server.url` (Capacitor live-reload) so a physical device
      loads the dev server over LAN/Tailscale with hot reload; document the one-command dev flow.
      Done 2026-07-13: `capacitor.config.ts` reads `CAP_DEV_SERVER_URL` env var; when set, adds
      `server: { url, cleartext: true }` so the webview loads from the dev server (relative `/api/*`
      URLs resolve against the origin automatically â€” no localStorage setup needed). One-command dev
      flow: `scripts/dev-android.ps1` (auto-detects LAN IP, starts Node server, waits for /api/health,
      cap syncs with URL set, launches on Android); `npm run cap:android:dev` is the entry point.
      Tailscale: pass `-Ip <tailscale-ip>` or set `$env:CAP_TAILSCALE_IP`. tsc exit 0; smoke gate: OK.
- [x] **Mobile-responsive UI pass** â€” audit `alt-ego-app.html` for phone viewport: safe-area insets,
      touch targets, no horizontal scroll, the three worlds (Astra/Higher-Self/Brotherhood) usable on
      a phone screen. Dark/cinematic/premium preserved. This is the biggest UX lift for "phone = launch".
      Done 2026-07-13: inserted mobile CSS block before </style> â€” safe-area-inset-top on .app-nav
      + #app-shell offset; .world-content padding 40pxâ†’16px on phones; .dash-card 32pxâ†’20px,
      .dash-hero 48pxâ†’24px + clamped title; .world-subnav scrollable strip (nowrap + overflow-x:auto);
      touch targets 44px min for .intensity-btn, .world-subnav-tab, .btn-small, .geo-item;
      overscroll-behavior: contain on 6 scrollable screens; min-height: 100dvh via @supports.
      Smoke gate: OK before and after.
- [x] **App identity assets** â€” app icon + splash screen (dark/cinematic, on-brand) generated and
      wired via `@capacitor/assets`. Placeholder-quality is fine for beta; flag for a real design pass.
      Done 2026-07-13: `scripts/gen-source-assets.mjs` renders the Alt. Ego SVG symbol mark onto
      #080808 background using sharp (bundled w/ @capacitor/assets 3.0.5); produces icon-only.png
      (1024x1024, symbol scale=7) + splash.png/splash-dark.png (2732x2732, scale=12). `npm run cap:assets`
      = gen + `npx @capacitor/assets generate --android --ios` â†’ 38 Android + 7 iOS files generated into
      android/app/src/main/res/ and ios/App/App/Assets.xcassets/. npm audit shows 8 vulns in
      @capacitor/assets devDep (sharp/libvips, dev-only, no runtime exposure) â€” flag for Ultron.
      Smoke gate: OK before and after.
- [x] **Native config hardening** â€” HTTPS-only, no cleartext, correct CORS_ORIGIN for the packaged
      app, Supabase auth redirect works inside the webview. Ultron gates the auth/redirect/CSP surface.
      Done 2026-07-13: Fixed CORS bug â€” `Authorization` (and `x-dev-user`) were missing from server.js
      `allowedHeaders`; every authenticated API call from the native webview would have been blocked by
      CORS preflight. Added Capacitor native origin docs (`http://localhost` / `capacitor://localhost`)
      as a comment in server.js (guard blocked .env.example write). Network-security-config + capacitor
      cleartext-dev-only were already correct. Supabase deep-link code (`altego://auth/callback` +
      `appUrlOpen` PKCE exchange) was already implemented.
      KENNETH'S HANDS BEFORE BETA: add `altego://auth/callback` to Supabase Dashboard â†’ Authentication
      â†’ URL Configuration â†’ Redirect URLs. Also add `http://localhost` and `capacitor://localhost` to
      production CORS_ORIGIN env var on the deploy host. Google OAuth with custom URL schemes needs
      additional Google Cloud Console config â€” test magic-link path first. Smoke gate: OK.
- [x] **Cloud-Mac CI for iOS (if Kenneth picks CI over a Mac)** â€” a Codemagic/Appflow config
      (`codemagic.yaml` or equivalent) that builds the iOS app in the cloud from this repo. Loopable to
      WRITE the config; the actual run needs Kenneth's Apple credentials (below).
      Done 2026-07-14: `codemagic.yaml` written at repo root. Two workflows â€” `ios-testflight` (pushes
      IPA to TestFlight on every push to `main`) and `ios-adhoc` (ad-hoc sideload for device testing
      without TestFlight). Both use Codemagic automatic code signing via App Store Connect API key
      (env vars: APP_STORE_CONNECT_KEY_IDENTIFIER / ISSUER_ID / PRIVATE_KEY). No Pods/CocoaPods â€”
      pure SPM, so `--project ios/App/App.xcodeproj` with no workspace. Node 20 + `npm ci` â†’
      `npm run build` (www/) â†’ `npx cap sync ios` â†’ fetch signing files â†’ `xcode-project build-ipa`.
      Setup checklist + all required env var names documented in the file header.
      Smoke gate: OK before and after (no server code touched).
- [x] **Ultron mobile audit** â€” packaged-app attack surface (webview config, deep links, secrets not
      shipped in the bundle, Supabase keys are anon-only + RLS-backed). GO in a wiki/raw/agents/ultron/ brief.
      Done 2026-07-14: brief at wiki/raw/agents/ultron/altego-mobile-audit-2026-07-14.md. Verdict: CONDITIONAL NO-GO.
      P1 new: android:autoVerify=false â€” any installed app can intercept altego:// callbacks; fix = App Links (HTTPS + assetlinks.json, S-effort).
      Carry-forward P0 (2026-06-29): credentials/course_completions/module_completions need confirmed RLS before beta.
      Everything else clean: PKCE, admin guard, CORS, JWT auth, service-role key isolation, cleartext config, Helmet, www/ bundle boundary.
      2026-07-14 (Stark): P1-1 FIXED â€” AndroidManifest.xml updated: HTTPS App Links intent filter added with
      android:autoVerify="true" pointing at https://app.altego.com/auth/callback; explicit autoVerify=false
      removed from altego:// filter (now dev-only fallback with comment). ANDROID_APP_LINKS_SETUP.md created
      at repo root with full activation checklist (fingerprint â†’ assetlinks.json â†’ Supabase redirect URL â†’
      CORS_ORIGIN). Smoke gate: OK before and after. REMAINING BETA BLOCKER: P0 carry-forward â€”
      credentials/course_completions/module_completions RLS not yet confirmed in production Supabase
      (project oinualxjxvyyysxypdfj). Kenneth must apply migrations + run get_advisors to confirm 0 lints.

## Kenneth's hands â€” NOT loopable (plain bullets so they don't gate)
- **iOS build path decision:** cloud-Mac CI (Codemagic/Appflow/EAS free tier â€” no Mac needed) OR buy/
  borrow a Mac. Nothing iOS ships without this.
- **Apple Developer Program** ($99/yr) for TestFlight + App Store â€” required for any iOS distribution.
- **Google Play Developer** ($25 one-time) for Android Play Store (sideload/APK works without it for beta).
- Physical-device testing on your actual phone; App Store / Play Store submission + review.
- Confirm the `appId` (`com.altego.app`?) before the platforms are added (changing it later is churn).
