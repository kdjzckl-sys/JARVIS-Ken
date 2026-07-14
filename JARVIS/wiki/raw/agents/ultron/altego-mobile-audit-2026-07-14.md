---
agent: ultron
mode: audit
surface: alt-ego
date: 2026-07-14
scope: Capacitor 8.4.1 mobile app — Android/iOS platforms, www/ bundle, Node/Express backend (server/), Supabase project oinualxjxvyyysxypdfj. Specific focus: deep-link auth flow (F2), PKCE (F4), admin-guard (F5), geocode endpoint (F7), anon-key/RLS exposure (F1). Prior general audit findings from 2026-06-29 carried forward where still open.
p0_count: 0
p1_count: 1
p2_count: 1
p3_count: 3
vision_topics: 1
top_finding: "P1 — Android intent-filter android:autoVerify=false; any installed app can intercept altego:// auth callbacks"
---

# Alt. Ego Mobile: security audit — 2026-07-14

## Scope

Audited: Capacitor 8.4.1 app (`C:\Users\lionelke\Downloads\Alt.-Ego-\`), all findings from the pre-read brief (F1–F7), supplemented by live code reads of `server/routes/_admin-guard.js`, `server/routes/geocode.js`, and a grep across `alt-ego-app.html` for `appUrlOpen`, PKCE, and `exchangeCodeForSession`. Supabase security advisor queried live for project `oinualxjxvyyysxypdfj`.

Not audited: iOS runtime behavior (cloud-CI build only, no local device), Supabase edge functions (none deployed), production server TLS termination layer, push notification payload handling.

---

## Threat model

Three realistic attackers at this stage:

1. **Sideloaded-malicious-app on same device.** The most relevant mobile threat at beta. A user with a rooted or developer-mode Android device running a second app that registered `altego://` before or alongside the real app. The attacker intercepts magic-link email callbacks. This is the F2 threat.

2. **Opportunistic credential scanner.** Extracts the APK, decompiles `www/index.html`, reads the anon key, and probes the Supabase PostgREST surface directly with it. Whether this is exploitable depends entirely on RLS. Given three tables were flagged with no RLS in the prior audit (still unresolved), this is live risk.

3. **Insider admin-route abuse.** Kenneth is the sole operator but the admin routes are reachable from any host that knows the `ADMIN_TOKEN`. If the token leaks (`.env` commit, log, or shoulder-surfing), all course/credential authoring is open.

Nation-state, supply-chain deep attacks, and DoS at scale are not proportionate concerns pre-beta.

---

## Findings — new (this audit)

### P1 — fix before beta

#### [P1-1] Android intent-filter unverified — auth callback interceptable by any installed app

- **Where:** `android/app/src/main/AndroidManifest.xml:27` — `android:autoVerify="false"` on the `altego://` intent-filter
- **What:** The app receives magic-link and OAuth redirect callbacks via the custom URL scheme `altego://auth/callback?code=...`. Because `autoVerify` is false, Android applies no domain-ownership check. Any other installed app that registers `altego://` in its own manifest can receive this callback instead of (or alongside) Alt. Ego. On Android 11 and earlier this is a silent hijack; on Android 12+ the OS shows an app chooser, which is a social-engineering surface.
- **Why it matters:** The intercepting app receives the full `altego://auth/callback?code=...` URL. With PKCE (as implemented), the code alone cannot be exchanged for a token without the `code_verifier` stored inside the real app — so full account takeover via token is blocked. However, the auth flow is broken for the real user (the code is consumed/expired), and the intercepting app can observe which email triggered the link. For a malicious app pre-installed on a developer/beta device this is realistic and the auth-DoS-per-user is the minimum outcome. If any future auth path uses a non-PKCE flow (e.g., older Supabase magic-link versions that embed the token in the fragment), this becomes full session takeover.
- **Fix (App Links, S effort):**
  1. In `AndroidManifest.xml`, replace the custom-scheme filter with an HTTPS App Link filter pointing to your production domain (e.g., `https://altego.app/auth/callback`) and add `android:autoVerify="true"`.
  2. Host `/.well-known/assetlinks.json` on that domain with the app's signing key fingerprint.
  3. Update the Supabase redirect URL from `altego://auth/callback` to `https://altego.app/auth/callback`.
  4. Keep the custom scheme as a fallback for development only (guarded by a build variant, removed from release manifest).

  ```xml
  <!-- Release manifest — replace current block -->
  <intent-filter android:autoVerify="true">
    <action android:name="android.intent.action.VIEW" />
    <category android:name="android.intent.category.DEFAULT" />
    <category android:name="android.intent.category.BROWSABLE" />
    <data android:scheme="https"
          android:host="altego.app"
          android:pathPrefix="/auth/callback" />
  </intent-filter>
  ```
- **Effort:** S — one manifest edit + one static JSON file on the domain + Supabase redirect URL update

---

### P2 — ship with note

#### [P2-1] Anon key hardcoded in www/ bundle — risk entirely conditional on RLS coverage

- **Where:** `alt-ego-app.html:14018` — `DEFAULT_ANON` is a real Supabase JWT (role: anon) embedded as a string literal, which ships inside `www/index.html` and is therefore readable by anyone who decompiles the APK or IPA.
- **What:** This is Supabase's intended design — the anon key is publishable and is not a secret. However, the anon key grants direct PostgREST access to any table that does not have a Row Level Security policy denying it. The actual protection layer is RLS, not key secrecy.
- **Why it matters:** A Supabase security advisor query run today against project `oinualxjxvyyysxypdfj` returned **0 security lints**, which is either (a) all existing tables have RLS enabled, or (b) the three tables flagged in the prior audit (credentials, course_completions, module_completions) have not been migrated to the production project yet. The prior P0 from 2026-06-29 is still tracked as open in the security ledger. If those tables are created without RLS before beta, anyone with the APK can read all user credentials and completion records via the anon key and a direct PostgREST `curl`.
- **Fix:** The key itself does not change — it is by design. The gate is:
  - Verify the three tables from the prior P0 (credentials, course_completions, module_completions) exist in production AND have explicit RLS policies before beta.
  - Every future table must have an RLS policy in the same migration that creates it. There is no safe "add RLS later" for a table whose anon key is already in the wild.
  - To verify: re-run `mcp__claude_ai_Supabase__get_advisors` after tables are applied. Zero lints on confirmed-populated project = clean.
- **Effort:** XS (if tables are RLS-covered already); S (if RLS policies need to be written)

---

### P3 — backlog

#### [P3-1] @capacitor/assets devDependency carries 8 vulnerabilities (sharp/libvips)

- **Where:** `package.json` — `@capacitor/assets@3.0.5` devDependency
- **What:** `npm audit` surfaces 8 vulnerabilities in `sharp` and `libvips` bundled with `@capacitor/assets`. These are used only at build time (icon/splash asset generation), not in the runtime app.
- **Why it matters:** DevDeps don't ship in the APK/IPA. Exploitation requires a compromised build environment. Risk is low but non-zero in a CI pipeline.
- **Fix:** Run `npm audit --workspace` in the project, pin `@capacitor/assets` to a patched version if one exists. If not, note the accepted risk and revisit quarterly.
- **Effort:** XS

#### [P3-2] /api/geocode has no rate limiter

- **Where:** `server/server.js:150` — `app.use('/api/geocode', geocodeRouter)` with no `ipLimiter` middleware
- **What:** The `ipLimiter` and `boundInput` rate limits applied to `/api/llm` (the expensive AI path) are not applied to `/api/geocode`. The geocode endpoint proxies to Open-Meteo, which is free and keyless, so there is no API cost amplification risk. The endpoint has a 120-char input bound, a 6-second abort timeout, and a 1000-entry LRU cache (24h TTL), which limit abuse naturally.
- **Why it matters:** Without rate limiting, a bot can saturate the 1000-entry cache with unique city names and generate sustained upstream requests to Open-Meteo. Not a cost or security risk — a nuisance availability risk.
- **Fix:** Apply a loose rate limit (e.g., 60 requests/IP/minute) to the geocode route alongside the existing cache. One line in server.js:

  ```js
  // After ipLimiter is defined for the llm router:
  const geocodeLimiter = rateLimit({ windowMs: 60_000, max: 60 });
  app.use('/api/geocode', geocodeLimiter, geocodeRouter);
  ```
- **Effort:** XS

#### [P3-3] Admin token is a static shared secret — plan upgrade path

- **Where:** `server/routes/_admin-guard.js` — `ADMIN_TOKEN` env var, single static secret
- **What:** The implementation is correct (fail-closed on missing env, timing-safe compare via SHA-256 + `timingSafeEqual`, 403 on mismatch). The code already contains the comment: "When Supabase auth lands, replace this with a verified-JWT role check." No exploitable weakness today with a single operator.
- **Why it matters:** If `ADMIN_TOKEN` ever appears in a `.env` commit, a log line, or an error response, all admin routes (course authoring, cache reloads, LLM-on-Kenneth's-budget) are open to anyone with that string. A JWT role check tied to Supabase auth is structurally self-rotating (token expires) and independently logged (auth.uid in the JWT).
- **Fix:** When full Supabase auth is wired, replace `adminOnly` with a JWT verify + an `admins` table membership check, and drop the static token. The code comment already describes this — it's a planned upgrade, not an emergency.
- **Effort:** S (when Supabase auth is deployed)

---

## Verified clean (from pre-read + today's code reads)

| Item | Result |
|---|---|
| CORS (server.js:107) | Clean — explicit allowlist, fails closed |
| JWT auth (server/routes/_auth.js) | Clean — alg-confusion blocked, timing-safe, exp+nbf, anon-role rejected |
| Service-role key | Never in www/ bundle, never logged, never in HTTP response |
| Android cleartext | network_security_config.xml clean for release |
| Capacitor live-reload cleartext | Gated on CAP_DEV_SERVER_URL env var |
| Helmet + HSTS | Wired |
| LLM rate-limit + input bound | ipLimiter + boundInput on /api/llm |
| Credential minting | Server-verified, fail-closed, HMAC-signed, idempotent |
| Server-rendered cert CSP | script-src omitted, frame-ancestors none, escapeHtml on user data |
| FileProvider (Android) | android:exported=false |
| iOS URL scheme | CFBundleURLSchemes: altego — Kenneth-hands item to add redirect URL to Supabase |
| www/ bundle contents | Only index.html + /assets SVGs/PNGs — no .env, no server source |
| Proof-of-completion dev bypass | Guarded by NODE_ENV !== production |
| **F4: PKCE validation** | **Clean** — `exchangeCodeForSession(data.url)` passes full URL to SDK; SDK handles code_verifier internally; no raw token extraction from URL fragment |
| **F5: Admin guard** | **Clean** — fail-closed (503 if ADMIN_TOKEN unset), timing-safe (SHA-256 + timingSafeEqual), correct 403 path |
| **F7: Geocode endpoint** | **Clean** — Open-Meteo is keyless/free (zero cost amplification), 120-char input bound, 6s abort, 1000-entry LRU cache; only gap is missing rate limit (P3-2 above) |

---

## Carry-forward from 2026-06-29 audit (open, not re-ranked)

These are tracked in the security ledger as open. Not new findings — listed here so the full risk picture is visible when deciding GO/NO-GO.

- **P0 (open):** Missing migration + RLS on `credentials`, `course_completions`, `module_completions`. Supabase advisor returned 0 lints today — either tables are RLS-covered or they don't exist in production yet (likely the latter given "flat-file stores to migrate before beta"). Verify and apply before beta.
- **P1 (open):** `email` field in `profiles` is client-writable. Should mirror the JWT claim only — remove `email` from the `WRITABLE` list in `server/routes/profile.js`.
- **P1 (open):** `hexagon_snapshot` in credentials exposed by any future public SELECT policy. Never add anon/public SELECT to the credentials table. Use a view or RPC for any public-facing lookup.
- **P2 (open):** `user_id` type consistency (profiles = uuid, new tables pending). Resolved by migration using uuid uniformly; verify after apply.

---

## Kenneth-hands items (non-security, functional blockers)

- **F3 — Supabase redirect URL not registered.** Add `altego://auth/callback` to Supabase Dashboard → Authentication → URL Configuration → Redirect URLs. Without this, Supabase rejects the redirect and auth is non-functional. If P1-1 (App Links) is implemented before beta, this URL changes to the HTTPS scheme instead.
- **iOS build.** iOS platform is scaffolded but only cloud-CI can produce a signed IPA. iOS Universal Links (the iOS equivalent of Android App Links) should be implemented alongside P1-1 before TestFlight.

---

## Not checked

- iOS runtime behavior — no local build, no physical device. Universal Links behavior on iOS is structurally equivalent to App Links; assume P1-1 applies symmetrically.
- Production server TLS termination — Helmet is wired but HSTS only activates once TLS is terminated upstream. Verify at deployment.
- Supabase table enumeration — `list_tables` timed out; tables not confirmed via direct query. The 0 advisor lints is ambiguous (see P2-1).
- Push notification payload — not present in current codebase but a future surface to gate if user-targeted push is added.
- `server/routes/profile.js` WRITABLE list — read at a high level; the open P1 (email field) is from the prior audit and not reverified today.

---

## For Vision (knowledge-gap topics)

- How Android App Links (HTTPS + assetlinks.json) differ from custom URL scheme intent-filters for OAuth redirect security in mobile apps, and why PKCE partially (but not fully) mitigates scheme-hijacking attacks. [ultron alt-ego 2026-07-14 P1]

---

## GO/NO-GO verdict

**CONDITIONAL NO-GO for public beta.**

Two gates are blocking:

1. **P1-1 (new today):** Android intent-filter must be changed to App Links with `autoVerify="true"` before beta ships. The current scheme is interceptable by any installed app. PKCE protects against full token takeover but not auth-DoS and flow breakage.

2. **Carry-forward P0 (2026-06-29):** The three tables (`credentials`, `course_completions`, `module_completions`) need confirmed RLS before any user data is written to them. The 0 advisor lints today are ambiguous — verify by running `get_advisors` after migrations are applied.

If both gates are cleared: GO for limited/invited beta. The rest of the stack (JWT auth, CORS, service-role key isolation, PKCE flow, admin guard, geocode) is well-implemented.

---

## Next pass

1. Re-run this audit after the App Links migration and schema migrations are applied. Confirm: (a) advisor returns 0 lints on a project with confirmed tables, (b) Android `autoVerify="true"` live.
2. When full Supabase auth is deployed: audit the auth middleware coverage (every route, not just the LLM router), review `profile.js` WRITABLE list for the open P1 (email field), and retire the static `ADMIN_TOKEN`.
