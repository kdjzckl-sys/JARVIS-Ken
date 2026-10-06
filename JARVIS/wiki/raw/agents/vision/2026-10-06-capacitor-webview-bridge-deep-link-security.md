---
agent: vision
query: Capacitor/WebView bridge security — which native plugins web content can call, allowNavigation and remote-content risk, deep-link/custom-scheme hijacking, and what the shipped bundle leaks to a device owner (Alt. Ego mobile)
date: 2026-10-06
mode: concept
domain: secure-coding
top_finding: The live risk in Alt. Ego's Capacitor shell is not custom-scheme interception, because no legitimate token travels over altego:// at all. The risks are (1) a pinned Capacitor 8.4.1 that is inside the affected range of a critical framework CVE, and (2) an appUrlOpen handler whose only possible inbound traffic is attacker-originated, which makes it a login-CSRF injector. Validating the injected token server-side does not fix (2), because the attacker's token is valid.
applies_to: [alt-ego, auctus, jarvis]
connects_to: [alt-ego, 2026-09-30-magic-link-passwordless-threat-model, 2026-10-02-cookie-prefixes-domain-scoping-session-fixation, 2026-09-01-authority-relative-urls-oauth-state, 2026-07-14-safe-redirect-validation, 2026-09-13-csp-nonce-strict-dynamic-nextjs-app-router, 2026-06-01-secrets-hygiene-end-to-end, on-device-mobile-agents]
---

VERIFY: (1) Alt. Ego's shipped/TestFlight builds resolve @capacitor/ios + core to 8.4.1, which GHSA-rvm3-566m-v7fv lists as affected; (2) Codemagic's `npm ci` fails on the package.json↔lockfile drift, so no CI build currently contains the @capacitor/app listener; (3) the packaged app cannot reach the backend by default (relative `backendUrl` + CSP `connect-src 'self'`), which needs testing on a device.

# Capacitor/WebView bridge security: plugin reach, navigation, deep links, and the bundle as a public artifact

## Mode
**Concept.** This is a technique cluster Kenneth will reuse on every hybrid app he ships. It is grounded dossier-style in the Capacitor 8 source, the GHSA advisory, and the real Alt. Ego tree at `4bc7c12`. I read `capacitor.config.ts`, the Android manifest and network config, `Info.plist`, the generated plugin manifests, `CapApp-SPM/Package.swift`, `codemagic.yaml`, `scripts/build-www.mjs`, `server/routes/auth.js`, `server/server.js`, `render.yaml`, and the auth seam in `alt-ego-app.html`.

## Answer
A Capacitor app gives **every native plugin it registers to any script that runs in the main frame at the app's origin**. The plugin set is the real permission boundary, so the questions that matter are "what can run at the app origin" and "what did I register." `allowNavigation` and the framework's own navigation guard decide the first question. CVE-2026-103922 (critical, published 2026-08-31) is precisely a hole in that guard, and Alt. Ego pins 8.4.1, which is affected [5].

Custom schemes like `altego://` are unverifiable. Any app can claim one, and any web page can fire one [3][6][7]. So a scheme handler must be treated as an **unauthenticated public input**, not as a callback from your server. Alt. Ego's handler stores whatever `#access_token` arrives, and the server never sends anything over `altego://`. That makes the handler a pure login-CSRF/session-swap primitive. The fix is to delete that branch, not to validate the token, because an attacker's own token validates.

Finally, the bundle (`www/`) is a public document. In Alt. Ego it is the full 19.8k-line unminified source with every security comment in it. Anything there, and anything the app writes to WebView storage, belongs to the device owner and, on Android, to the cloud backup [10].

## How it works

**1. Which origins can call which plugins (the bridge)**
- **Android.** The bridge registers through `WebViewCompat.addWebMessageListener(webView, "androidBridge", bridge.getAllowedOriginRules(), …)`. `allowedOriginRules` is the app's own `scheme://authority` plus every `server.allowNavigation` entry. Messages are processed only `if (isMainFrame)`, and subframes log "Plugin execution is allowed in Main Frame only" [2]. On a WebView without the WebMessageListener feature, or in legacy mode, it falls back to `addJavascriptInterface(this, "androidBridge")` [2]. (inference) That fallback has no origin rules.
- **iOS.** The bridge JS is injected with `forMainFrameOnly: true` [4]. The handler, however, is added with `contentController.add(self, name: handlerName)`, and `userContentController(_:didReceive:)` dispatches `handleJSCall` with **no `frameInfo.isMainFrame` or `securityOrigin` check** (source read verbatim) [4]. (inference) A subframe that posts to `window.webkit.messageHandlers` directly reaches the plugins, even though the convenience JS isn't injected there.
- **Consequence.** `allowNavigation: ['*.foo.com']` is not "may navigate". It is "may call every plugin": the host joins the Android origin allowlist [2] and loads in the main frame on iOS [4]. Remote content plus a bridge equals remote code with native reach. Capacitor's own docs scope `server.url` to live-reload [1].

**2. The navigation guard and CVE-2026-103922 / GHSA-rvm3-566m-v7fv**
- External URLs open in the system browser by default: Android `launchIntent` → `ACTION_VIEW` unless the host matches `appAllowNavigationMask`; iOS `UIApplication.shared.open` for top-level non-app navigations [1][2][4].
- The bug: the guard checked **host and scheme, not path**. A tapped link to the app's own host at `/_capacitor_http_interceptor_` made the native HTTP proxy fetch an attacker-chosen URL and return it **as a document at the app origin**. That gives it localStorage, cookies, and the plugins. The proxy path is served whether or not CapacitorHttp is enabled [5].
- Details: CVSS 3.1 9.3, `AV:N/AC:L/PR:N/UI:R/S:C/C:H/I:H/A:N`. Affected: @capacitor/android, @capacitor/ios, maven `core`, and `capacitor-swift-pm` across 6.0.0–<6.2.2, 7.0.0–<7.6.9, 8.0.0–<8.4.3 (as listed) and 8.5.0–<8.5.1. Patched: 6.2.2, 7.6.9, 8.4.3, 8.5.1. The workaround is a `shouldOverrideLoad` plugin that blocks the path, plus sanitizing user-controlled links [5]. Current `main` carries the fix inline in `decidePolicyFor` ("The proxy returns a remote body at the app origin, so block it before plugins can allow it") [4].
- Lesson: **escaping is not URL validation.** `escapeHtml(url)` inside an `href` stops attribute breakout. It does not stop a same-host path, a `javascript:` URL, or a custom scheme.

**3. Deep links: custom scheme vs verified links**
- **Custom scheme.** OWASP: "Any arbitrary application can declare control over the exact same deep link belonging to another application" (Android) [7]. On iOS, "iOS routes incoming requests to one of them without a guaranteed resolution order" [6]. Apple: "URL schemes offer a potential attack vector into your app… validate all URL parameters… don't allow other apps to directly… access sensitive information" and "universal links are strongly recommended" [8]. Capacitor: don't send sensitive data through custom schemes, and PKCE "must be used for oAuth2 in Capacitor apps" [3].
- There are two distinct attacks. Ledger items 07-14 and 09-30 are **interception**: a hostile app receives a token meant for you. Items 10-02 and 10-03 are **injection**: a hostile page or app sends your app a token you never asked for. Verified links (App Links / Universal Links) fix interception. **Nothing at the OS layer fixes injection.** The app must refuse any credential it did not initiate.
- **RFC 8252.** Private-use schemes MUST be reverse-domain (`org.altego.app`-style, §7.1). Claimed-https redirects are preferred because "the identity of the destination app is guaranteed… by the operating system" (§7.2). Native clients MUST use PKCE (§8.1) and MUST NOT run authorization in embedded user-agents (§8.12) [9].
- **Android App Links.** `autoVerify="true"` plus `https://<host>/.well-known/assetlinks.json` with `sha256_cert_fingerprints` and `delegate_permission/common.handle_all_urls` [11]. From Android 12, an unverified web intent opens the default browser [7].
- **iOS Universal Links.** The `applinks:<domain>` entitlement plus `https://<domain>/.well-known/apple-app-site-association`, served over https "with no redirects". It is fetched through Apple's CDN (within 24h, re-checked about weekly) [12]. A `components` rule with `"#"` can exclude fragments.
- `appUrlOpen` handles custom scheme, App Links and Universal Links alike [13]. A handler cannot tell which channel a URL arrived on, so all three must be treated as untrusted. (unverified) Cold-start launch URLs may need `getLaunchUrl()` [13]. The docs don't state whether `appUrlOpen` fires on a cold launch.

**4. What the bundle and the device give the owner**
- Capacitor: "Never embed secrets in your app code"; keep sensitive values in memory or in Keychain/Keystore [3]. The device owner can unzip the APK/IPA, read `www/`, attach a debugger to debug builds (`webContentsDebuggingEnabled` is automatic in development and off in release unless set [1]), and rewrite localStorage. **Every client-side gate is UX, not security.**
- Android Auto Backup is on by default (`allowBackup` defaults to true). It includes files under `getFilesDir()`, **`getDir()`**, databases, and shared prefs. Google advises against storing auth tokens in files or prefs for that reason (use Block Store) [10]. (inference) WebView localStorage lives under the app's `app_webview` data directory, which is a `getDir()` path and so is in scope.

## How this applies to Kenneth's stack

**Alt. Ego.** Repo `C:\Users\lionelke\Downloads\Alt.-Ego-` @`4bc7c12`. Line numbers have drifted since the ledger entries; the appUrlOpen handler is now at `alt-ego-app.html:19774-19797`, not `18640-18652`.

- **NEW P1 (version confirmed; reachability is inference): CVE-2026-103922.** `package.json` pins `@capacitor/android`, `/ios`, `/core` at exact `8.4.1`. `node_modules/@capacitor/android` is 8.4.1, and `ios/App/CapApp-SPM/Package.swift:14` pins `capacitor-swift-pm` `exact: "8.4.1"`. All of these are in the affected range [5]. The precondition is "a victim activates a link inside the WebView". Alt. Ego renders backend- and scraper-sourced URLs as `href`s that are escaped but not scheme- or host-validated: `alt-ego-app.html:13725` (`src.deepLink`), `14252`/`14259`/`14277` (course and platform URLs), `14698` (career `c.url`). (inference) A poisoned catalog URL is the delivery path. The CSP doesn't help here, because the proxied document is served *at the app origin*. **Fix (XS):** bump all four to ≥8.4.3 (or 8.5.1), re-run `cap sync`, and commit the regenerated `Package.swift`. Then add a URL allowlist at render: `https:` only and never the app's own host. The security ledger has no entry for this CVE.
- **Corrects the ledger (confirmed by code read): no legitimate traffic uses `altego://`.** `auth.js:138` builds magic links as `${appUrl}/auth/callback?token=…` from `APP_BASE_URL`, and `render.yaml:120` documents the production origins as `alt-ego.org`/`www.alt-ego.org`. The Android App Link filter claims a different host, **`app.altego.com`**. There is no `assetlinks.json` and no iOS `.entitlements` (so no `applinks:`) anywhere in the repo, and nothing in `server/` emits `altego://`. The runbook in `codemagic.yaml:36-46` says the issuer *must* emit the scheme; it doesn't. So:
  - **07-14 / 09-30 (interception):** currently moot, because no token travels the scheme. They become live the moment someone "fixes" mobile sign-in by emitting `altego://…?token=`. **Do not do that.** Instead, point the App Link and the Universal Link at the host that actually serves `/auth/callback` (the `APP_BASE_URL` host), serve `assetlinks.json` and the AASA from it, and add `applinks:` to an entitlements file. Deleting the `altego://` filter (its own comment says "Remove before Play Store release") and the `CFBundleURLSchemes` entry also deletes the injection surface below. If a scheme is ever needed, it MUST be reverse-domain per RFC 8252 §7.1 [9].
  - **10-02 / 10-03 (injection): confirmed in source, and the only traffic the handler can receive.** `19790-19791`: `if (u.searchParams.get('token')) await exchangeMagicToken(token); else store({ access_token: token, user: null });`. The browser path at `19574-19592` has since gained a single-use `altego.auth.pending` marker (15-minute window). **The native path has no such marker. That asymmetry is the bug.** Both branches are login CSRF: the `?token=` branch redeems an attacker's *magic* token, and the `#access_token` branch installs an attacker's *session*. Either one puts the victim's archetype and shadow data into the attacker's account.
  - **Pushback on the 10-02 fix.** "Validate via `/api/auth/session` before `store()`" does not stop this. The attacker's JWT is real and passes validation. Validation stops *forged* tokens; this attack uses *genuine foreign* ones. The correct fix is 10-03's: delete the `#access_token` branch from `appUrlOpen`, and gate the `?token=` branch on the same pending marker the web path uses (set when the user taps "send link" in the app). If a marker is present but stale, show a masked-email confirmation ("Signing in as k•••@gmail.com") before exchanging. The 09-30 brief already recommends this pattern [ref: magic-link brief §5].
- **Latent, not live (confirmed): the listener isn't in any build right now.** `@capacitor/app` is in `package.json` (added 2026-08-30) but **absent from `package-lock.json`** and from `node_modules`. The committed `android/app/src/main/assets/capacitor.plugins.json` is `[]`, and the iOS `packageClassList` is `[]`. `npm ci` "will exit with an error" on that mismatch [14], so Codemagic's `npm ci` step (`codemagic.yaml:103/177`) should fail before `cap sync ios`. (unverified) I have not checked Codemagic's last run. The handler logs "@capacitor/app not available" and no-ops. **That makes now the cheap moment to fix it:** the first `npm install && npx cap sync` arms the injection path.
- **Bridge blast radius today: small.** The only plugin declared is App (`exitApp`, `getInfo`, `getState`, `getLaunchUrl`, `minimizeApp`, `getAppLanguage`, `toggleBackButtonHandler`, listeners) [13]. `allowNavigation` is unset and `server.url` is absent unless `CAP_DEV_SERVER_URL` is set at build time (`capacitor.config.ts`). Cleartext is off (`network_security_config.xml`). What XSS reaches today is the **localStorage bearer** (`SESSION_KEY = 'altego.auth.session'`, `:19518`; ledger P2-4, 14-day TTL). `script-src 'unsafe-inline'` (`:41`) means the CSP stops no XSS. **Rule going forward: every plugin added (Filesystem, Camera, Haptics, Preferences, Push) is a capability granted to any future XSS.** Count plugins in the next Ultron mobile audit the way you'd count OAuth scopes.
- **Make the build fail closed (P3).** Have Codemagic assert `CAP_DEV_SERVER_URL` is empty and that the generated `capacitor.config.json` has no `server` key. A dev-only remote `server.url` with `cleartext: true` that leaks into a release build is precisely the remote-content-plus-bridge failure, and today one env var is all that stands between them.
- **Bundle leakage (confirmed): what the device owner gets.** `scripts/build-www.mjs` copies `alt-ego-app.html` verbatim to `www/index.html` and copies the whole `assets/` tree. That ships:
  - the full commented source, including the dev escape hatch `?nologin=1`/`?demo=1` → `altego.auth.disable` (`:19529-19535`), the `x-dev-user`/`x-admin-token` header names, and the defense commentary;
  - `assets/brand/source/` with `build.js`, `gen.js` and fonts;
  - the Higher-Self, philosophy and shadow content datasets (`assets/data`, about 270 KB).

  A regex scan for API-key, JWT, `postgres://` and `sk_live` patterns found **no embedded secrets** (confirmed for those patterns only). The only `apiKey` is the user's own BYO key in localStorage. Under CLAUDE.md, Alt. Ego proprietary source is Class A, yet the shipped bundle publishes it by construction; minification would be obfuscation, not a boundary. Decide consciously which logic must move server-side, starting with the scoring and standing algorithms that gate Brotherhood status. Then (XS) exclude `assets/brand/source` from `www`.
- **Backup exfil (new P2; source confirmed, path inference).** The manifest has `android:allowBackup="true"` with no `dataExtractionRules`/`fullBackupContent`. The 14-day bearer and any BYO LLM key in WebView storage go into the user's Google Drive backup and restore onto another device [10]. Fix: `allowBackup="false"` plus `dataExtractionRules` excluding the webview directory. Note that on API 31+ `allowBackup="false"` doesn't stop some OEM device-to-device transfers [10]. Longer term, keep the session token in the Keystore/Keychain through a secure-storage plugin [3], which is one more plugin on the bridge, so it's a deliberate trade.
- **Probable functional gap (inference, test on device).** Native `backendUrl()` defaults to `''`, which is relative to `https://localhost`/`capacitor://localhost`, and the CSP's `connect-src 'self'` would block an absolute backend URL anyway. As shipped, the packaged app likely cannot reach the auth server at all, and any server-validation fix depends on that path. The CORS comment in `server.js:140` gives the Android origin as `http://localhost`. Capacitor ≥6 defaults to `https` (unverified for 8.4.1 config defaults; the config docs [1] didn't state the default).
- **Google OAuth on native: correct by accident (inference).** The guard opens `accounts.google.com` in the system browser [2][4], as RFC 8252 §8.12 requires [9]. But the callback lands at `APP_BASE_URL` in the browser and never returns to the app. Native Google sign-in needs the same verified-https callback as above.

**Auctus.** The portal (`auctus-portal`) has no native shell, so the bridge is out of scope. The transferable rule is the injection-vs-interception split: any "accept a credential from a link" handler (the `/access` route) must check that *this browser* asked. That is the binding cookie from the 09-30 brief.

**JARVIS.** The FRIDAY HUD and any future Tauri/Electron/Capacitor surface follow the same model: the bridge's registered capabilities are the authorization boundary, and navigation allowlists decide who gets them. Put this on Ultron's audit checklist as "enumerate plugins/IPC handlers × origins that can reach them".

## How this connects to the wiki
- Strengthens: `[[alt-ego]]`. It adds the mobile threat model; its Security section is still stale on Supabase (flagged 09-30).
- Strengthens: `2026-09-30-magic-link-passwordless-threat-model`. Binding via a pending marker or cookie is the fix for the native path too; its "typed code for Capacitor" recommendation stands.
- Strengthens: `2026-10-02-cookie-prefixes-domain-scoping-session-fixation`. That brief flagged the `#access_token` fragment as a session-swap primitive and noted deep links route into the WebView. This brief confirms the native branch is still unguarded and corrects the proposed fix.
- Strengthens: `2026-09-13-csp-nonce-strict-dynamic-nextjs-app-router`. `'unsafe-inline'` is now a mobile issue too, because XSS in the WebView inherits the bridge.
- Strengthens: `2026-06-01-secrets-hygiene-end-to-end`. "The bundle is public" applies to native packaging as well as JS bundles.
- Strengthens: `[[on-device-mobile-agents]]`. Typed device tools with explicit execution boundaries are the same idea as a Capacitor plugin registry seen as a permission set.
- Contradicts: security ledger 2026-10-02 remediation ("validate via /api/auth/session before store()"). It is insufficient against genuine foreign tokens.
- New page worth writing: `[[capacitor]]`. Entity page covering the version pin, the plugin set, the CVE history, and the bridge model.
- New page worth writing: `[[deep-link-injection-vs-interception]]`. Concept page on the two attack directions and why OS verification fixes only one.
- New page worth writing: `[[login-csrf]]`. Already proposed 09-30; now there are three instances (web fragment, native fragment, native magic token).

## Where we're uncertain
- **The CVE's version ranges** are quoted as listed. The advisory lists "≥8.0.0 <8.3.5" and "≥8.3.5 <8.4.3" as separate ranges, with 8.3.5 also given as a patched version. 8.4.1 falls inside "<8.4.3" either way. NVD's own record wasn't fetched; the GHSA page is primary.
- **iOS subframe reachability** is (inference). The source confirms there's no frame check in `didReceive`, but I didn't verify against Apple docs that page-world handlers are exposed to cross-origin subframes. Alt. Ego has no iframes and CSP `default-src 'self'` limits framing, so this doesn't change the verdict.
- **Codemagic build state** is not checked. "`npm ci` fails" is from npm's docs plus the lockfile read, not from a build log.
- **WebView storage path inside Auto Backup** is (inference) from `getDir()` scope. I didn't confirm it on a device.
- **Cold-start deep links:** the docs don't say whether `appUrlOpen` fires on launch, so I can't say whether the handler misses cold launches.
- **Production `APP_BASE_URL`** is inferred from `render.yaml` comments (`alt-ego.org`), not from the live env.
- **MASTG v2 tests** ("Use of Unverified App Links", "Missing Input Validation in Custom URL Scheme Handlers") exist per the index but weren't read in full.

## If Kenneth wants to push further
1. **One mobile-auth pass (about 2–3 hours) that closes five ledger items at once:**
   - Bump Capacitor to ≥8.4.3.
   - Fix the lockfile.
   - Move the App Link to the real `APP_BASE_URL` host, serve `assetlinks.json` and the AASA, and add the `applinks:` entitlement.
   - Delete the `altego://` filter and plist entry.
   - Drop the native `#access_token` branch and gate `?token=` on the pending marker.
   - Set `allowBackup=false`.

   Then write the test that can fail: fire `adb shell am start -a android.intent.action.VIEW -d "<app-link>#access_token=<a valid token for account B>"` at an app signed in as A, and assert it is still A.
2. **Ask Ultron for a "plugins × origins" mobile audit** before any second plugin lands. The inventory should list every registered plugin method, every origin or frame that can reach it, and every URL sink the app renders.

## Sources

Accessed 2026-10-06. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade**, **scraped**.

1. **Capacitor docs, Configuration.** https://capacitorjs.com/docs/config — `allowNavigation` ("by default, all external URLs are opened in the external browser"), `server.url` for live-reload, `cleartext`, `webContentsDebuggingEnabled`. Tier: primary.
2. **Capacitor source (main), Android `Bridge.java` + `MessageHandler.java`.** https://github.com/ionic-team/capacitor/tree/main/android/capacitor/src/main/java/com/getcapacitor — `allowedOriginRules`, `addWebMessageListener`, main-frame-only check, `addJavascriptInterface` fallback, `launchIntent`. Tier: primary.
3. **Capacitor docs, Security.** https://capacitorjs.com/docs/guides/security — custom-scheme interception, no secrets in app code, Keychain/Keystore, PKCE required. Tier: primary.
4. **Capacitor source (main), iOS `WebViewDelegationHandler.swift`, `JSExport.swift`.** https://github.com/ionic-team/capacitor/tree/main/ios/Capacitor/Capacitor — `didReceive` with no frame or origin check, `forMainFrameOnly: true`, `decidePolicyFor` with the interceptor block. Tier: primary.
5. **GHSA-rvm3-566m-v7fv / CVE-2026-103922 (2026-08-31).** https://github.com/ionic-team/capacitor/security/advisories/GHSA-rvm3-566m-v7fv — description, ranges, CVSS 9.3, preconditions, workaround. Tier: primary. (Orientation: securityonline.info, borncity.com. Tier: scraped.)
6. **OWASP MASTG-KNOW-0079, iOS Custom URL Schemes.** https://github.com/OWASP/mastg/blob/master/knowledge/ios/MASVS-PLATFORM/MASTG-KNOW-0079.md — no guaranteed resolution order. Tier: primary.
7. **OWASP MASTG-KNOW-0019, Android Deep Links.** https://github.com/OWASP/mastg/blob/master/knowledge/android/MASVS-PLATFORM/MASTG-KNOW-0019.md — any app can claim a deep link; Android 12 unverified web-intent behavior; any app can send a matching intent. Tier: primary.
8. **Apple, Defining a custom URL scheme for your app.** https://developer.apple.com/documentation/xcode/defining-a-custom-url-scheme-for-your-app — "potential attack vector", validate parameters, universal links "strongly recommended". Tier: primary.
9. **RFC 8252, OAuth 2.0 for Native Apps.** https://www.rfc-editor.org/rfc/rfc8252.html — §7.1 reverse-domain schemes, §7.2 claimed https, §8.1 PKCE, §8.12 no embedded user-agents. Tier: primary.
10. **Android, Back up user data with Auto Backup.** https://developer.android.com/identity/data/autobackup — default inclusions incl. `getDir()`, `allowBackup` default true, API 31 D2D caveat, tokens → Block Store. Tier: primary.
11. **Android, Verify Android App Links.** https://developer.android.com/training/app-links/verify-android-applinks — `autoVerify`, `assetlinks.json` location and fields. Tier: primary.
12. **Apple, Supporting associated domains.** https://developer.apple.com/documentation/xcode/supporting-associated-domains — AASA path, https with no redirects, `applinks:` format, Apple CDN fetch cadence, `components`. Tier: primary.
13. **Capacitor docs, App plugin API.** https://capacitorjs.com/docs/apis/app — `appUrlOpen` covers schemes, Universal Links and App Links; method list; `getLaunchUrl`. Tier: primary.
14. **npm docs, `npm ci`.** https://docs.npmjs.com/cli/v10/commands/npm-ci — exits with an error when the lockfile and package.json don't match. Tier: primary.
15. **Source read:** `Alt.-Ego-` @`4bc7c12`: `capacitor.config.ts`, `package.json`/`package-lock.json`, `android/app/src/main/AndroidManifest.xml`, `res/xml/network_security_config.xml`, `assets/capacitor.plugins.json`, `ios/App/App/Info.plist`, `ios/App/App/capacitor.config.json`, `ios/App/CapApp-SPM/Package.swift`, `codemagic.yaml`, `scripts/build-www.mjs`, `render.yaml`, `server/server.js`, `server/routes/auth.js`, `alt-ego-app.html` (CSP `:37-47`, href sinks, `backendUrl` `:19523`, `captureFragment` `:19574`, `appUrlOpen` `:19774-19797`). Ledger: `areas/learning/security-ledger.md`. Tier: primary.

### Triangulation notes
- **Custom schemes are claimable by any app and can't be trusted as a channel:** Capacitor [3], OWASP Android [7], OWASP iOS [6], Apple [8], RFC 8252 [9]. These converge.
- **Verified https links are the fix for interception:** RFC 8252 §7.2 [9], Android [11], Apple [12], Capacitor [3]. These converge. None claims to stop *injection*; that conclusion is my own reasoning (each source covers only who *receives* the link) and is consistent with MASTG's "any app can send an Intent" [7].
- **Plugin reach = main-frame scripts at allowed origins:** Android source [2] is explicit. On iOS, source [4] shows main-frame injection and an unchecked handler, and the cross-frame exposure is (inference). The CVE [5] independently confirms that "content at the app origin gets plugins".
- **Alt. Ego 8.4.1 is affected:** the advisory range [5] matches three local artifacts (`package.json`, `node_modules/@capacitor/android/package.json`, `Package.swift:14`).
- **Tokens in app storage leak through backup:** Android docs [10] plus Capacitor's Keychain/Keystore guidance [3]. The specific WebView path is (inference).

Save to: JARVIS/wiki/raw/agents/vision/2026-10-06-capacitor-webview-bridge-deep-link-security.md
