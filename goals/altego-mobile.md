# Goal: Alt. Ego shipped as an installable mobile app (Capacitor) — phone is the launch artifact
owner: stark
verify: ultron
gate: cmd `powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/altego-smoke.ps1` exits 0
require_checklist: true
status: active
review: once

Repo: `C:\Users\lionelke\Downloads\Alt.-Ego-\`. Supabase: Alt-Ego (oinualxjxvyyysxypdfj).
Stack decision (Kenneth, 2026-07-12): **Capacitor** — wrap the existing web app (`alt-ego-app.html`
+ Node `server/`) into a real installable iOS/Android app. Reuses 100% of current code, hits the
~1-month beta window, gives true on-device testing via live-reload. (Expo/RN = post-beta native
rebuild if traction warrants; not now.)

The web-app smoke gate (JS syntax + server boots + /api/health) keeps this loopable WITHOUT risking
the app: every Capacitor increment must keep the web app green. Done = smoke green AND every box
checked. Additive/wrapper work only; real auth/feature changes stay in reviewed /build sessions.

## HARD PLATFORM CONSTRAINT (do not paper over — Kenneth is on Windows 11)
- **Android** builds + tests fully LOCAL (Android Studio + emulator/USB device). Loopable.
- **iOS** CANNOT build on Windows — it needs macOS + Xcode. The loop can scaffold the iOS platform
  and prep config, but the actual iOS build/run/store-submit is EITHER a cloud-Mac CI
  (Codemagic / Ionic Appflow / EAS — free tiers exist) OR a Mac. This is a Kenneth decision +
  hands item (below). The loop must NOT spin trying to `npx cap run ios` on this box.
- **See it on your phone TODAY** (no new tooling): the running web app over Tailscale in your
  phone browser. Capacitor live-reload is the dev-loop upgrade once the platform is scaffolded.

## Loopable this sprint (gated by smoke; these are the checklist)
- [ ] **Install + init Capacitor** in the Alt.-Ego- repo — `@capacitor/core` + `@capacitor/cli`,
      `capacitor.config.ts` (appId `com.altego.app` [confirm], appName "Alt. Ego", webDir pointing at
      the built web bundle / served `alt-ego-app.html`). Pin versions. Keep smoke green.
- [ ] **Add the Android platform** — `@capacitor/android`, `npx cap add android`, `npx cap sync`.
      Verify the Android project generates cleanly (build config present). Document `npx cap run
      android` for local device testing.
- [ ] **Scaffold the iOS platform (config only)** — `@capacitor/ios`, `npx cap add ios`, `npx cap
      sync`. This generates the Xcode project + config; DO NOT attempt to build/run it on Windows.
      Note in the file that the iOS build runs on cloud-Mac CI or a Mac (Kenneth's-hands below).
- [ ] **Live-reload dev config** — wire `server.url` (Capacitor live-reload) so a physical device
      loads the dev server over LAN/Tailscale with hot reload; document the one-command dev flow.
- [ ] **Mobile-responsive UI pass** — audit `alt-ego-app.html` for phone viewport: safe-area insets,
      touch targets, no horizontal scroll, the three worlds (Astra/Higher-Self/Brotherhood) usable on
      a phone screen. Dark/cinematic/premium preserved. This is the biggest UX lift for "phone = launch".
- [ ] **App identity assets** — app icon + splash screen (dark/cinematic, on-brand) generated and
      wired via `@capacitor/assets`. Placeholder-quality is fine for beta; flag for a real design pass.
- [ ] **Native config hardening** — HTTPS-only, no cleartext, correct CORS_ORIGIN for the packaged
      app, Supabase auth redirect works inside the webview. Ultron gates the auth/redirect/CSP surface.
- [ ] **Cloud-Mac CI for iOS (if Kenneth picks CI over a Mac)** — a Codemagic/Appflow config
      (`codemagic.yaml` or equivalent) that builds the iOS app in the cloud from this repo. Loopable to
      WRITE the config; the actual run needs Kenneth's Apple credentials (below).
- [ ] **Ultron mobile audit** — packaged-app attack surface (webview config, deep links, secrets not
      shipped in the bundle, Supabase keys are anon-only + RLS-backed). GO in a wiki/raw/agents/ultron/ brief.

## Kenneth's hands — NOT loopable (plain bullets so they don't gate)
- **iOS build path decision:** cloud-Mac CI (Codemagic/Appflow/EAS free tier — no Mac needed) OR buy/
  borrow a Mac. Nothing iOS ships without this.
- **Apple Developer Program** ($99/yr) for TestFlight + App Store — required for any iOS distribution.
- **Google Play Developer** ($25 one-time) for Android Play Store (sideload/APK works without it for beta).
- Physical-device testing on your actual phone; App Store / Play Store submission + review.
- Confirm the `appId` (`com.altego.app`?) before the platforms are added (changing it later is churn).
