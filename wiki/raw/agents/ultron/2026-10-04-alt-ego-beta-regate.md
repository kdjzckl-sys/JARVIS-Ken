---
agent: ultron
mode: audit
surface: alt-ego
date: 2026-10-04
scope: Commits c1fcbb1..0c00a58 in Alt.-Ego- repo (pushed 2026-10-03). Re-gate of P0/P1 fixes before friends-beta deploy on MONDAY-CHECKLIST.md. Server layer only — two open P1s in the Capacitor mobile layer tracked separately.
p0_count: 0
p1_count: 0
p2_count: 0
p3_count: 1
vision_topics: 0
top_finding: Two open P1s (appUrlOpen + fragment token session fixation) are in the mobile layer, not the server — not a server-deploy blocker, but block mobile distribution to friends.
---

# Alt. Ego: security re-gate — 2026-10-04

## Scope

Re-gate of commits c1fcbb1..0c00a58 (two commits: f8958cd, 0c00a58) against four named P0/P1 fixes before MONDAY-CHECKLIST.md execution. Files changed:

```
server/routes/_async-errors.js   (new)
server/routes/auth.js
server/routes/events.js
server/scripts/beta-metrics.mjs
server/server.js
server/public/auth-callback.html
privacy.html
```

Auth stack: Next.js App Router + Neon, self-hosted auth seam, no RLS. Security ledger entry from 2026-10-03 already confirmed P0-1 (open redirect) and P0-2 (login CSRF) in the base commit c1fcbb1. This audit verifies the remaining fixes and checks for introduced regressions.

**Not in scope this pass:** Capacitor mobile bundle, iOS/Android signing chain, deep-link scheme in the mobile layer (open P1s tracked in ledger from 2026-10-02 and still open).

## Threat model

- **Beta-phase realistic adversaries:** A malicious invited friend who wants to session-fixate Kenneth; opportunistic bots scanning for exposed endpoints; a forwarded magic link landing in the wrong inbox.
- **Not realistic for friends-beta:** nation-state, automated token-harvesting (no public user base yet).

## Findings

### P0 — fix before next deploy

*None.* All four named P0/P1 issues from the prior audit are verified fixed. See confirmations below.

---

### Confirmed fixes (verified, not suppressed)

#### [FIXED] P0-1: Open redirect in safeReturnTo

`server/routes/auth.js:217-231`

**Before:** `new URL(v, base).pathname + search` returned without re-validating the normalised output. URL normalisation can manufacture a bad value: `/..//evil.com` → `//evil.com`, which passes as a relative path but redirects off-origin.

**After:** Post-normalisation check added. `out` must satisfy the exact same structural rules as the raw input (`out[0] === '/'`, `out[1] !== '/'`, `out[1] !== '\\'`, no control chars). Fails closed to `FALLBACK = '/alt-ego-app.html'` rather than looping. Applied at both mint time (state signing) and read time (callback redirect) — defense in depth.

**Verdict: genuine fix.** The double-pass approach closes the normalization manufacturing class. The only alternative that beats this is an allowlist of known paths, which is overkill for a redirect-to-after-login.

---

#### [FIXED] P0-2: OAuth login CSRF (state not browser-bound)

`server/routes/auth.js:235-296`

**Before:** OAuth `state` was signed but not bound to the specific browser session. An attacker could inject their own `code` at the callback and bind it to the victim's session.

**After:**
- `/api/auth/google/start` mints 16-byte random nonce, signs it into state (HMAC-SHA256 with `AUTH_SESSION_SECRET`), and sets `ae_oauth_nonce` as an HttpOnly, SameSite=Lax, Path-scoped cookie (600s TTL).
- `/api/auth/google/callback` verifies state signature **before** spending the code, then reads the cookie and asserts `cookieNonce === st.nonce`. Cookie cleared immediately (Max-Age=0).

`SameSite=Lax` (not Strict) is correct for OAuth — Strict would break the callback redirect from Google. The nonce cookie is Path-scoped to `/api/auth/google` only.

`decodeURIComponent` wrapped in try/catch — a malformed `%E0` cookie value previously threw an unhandled URIError; now returns null (treated as missing nonce, flow rejected). This was a crash vector and it's closed.

**Verdict: genuine fix.** State signature + cookie nonce is the standard PKCE-adjacent defense for server-side OAuth flows.

---

#### [FIXED] P1-A: Async handler crash (unhandled rejections → process exit)

`server/routes/_async-errors.js`, `server/server.js`

**Before:** Express 4 only catches synchronous throws from route handlers. An async handler that throws returns a rejected Promise Express never sees. On Node ≥15 an unhandled rejection exits the process — one malformed cookie or DB timeout could kill the server for all users.

**After:**
- `_async-errors.js` patches `Layer.prototype.handle_request` once at boot: if a handler returns a thenable, its rejection is routed to `next(err)` identically to a sync throw. Idempotent via `Symbol.for('altego.asyncErrorsPatched')` guard.
- `finalErrorHandler(err, req, res, _next)` is mounted as the last middleware. It logs `[method] [path] [err.message]` server-side and returns `{"ok":false,"error":"server_error"}` — no stack trace, no internals. Guards `res.headersSent` to avoid double-send.
- Imported **before** any route registration (`server.js:30`) so the patch is process-wide from the first request.

**Inlined rather than `npm i express-async-errors`** — same mechanism, zero new dependency, no supply-chain surface. Matches the comment author's stated reasoning and is correct.

**Verdict: genuine fix.** Error handlers (fn.length > 3) are correctly excluded from the async wrap path. No path to double-wrapping (Symbol guard). No information leak to the client.

---

#### [FIXED] P1-B: Magic-link session fixation (UX layer)

`server/public/auth-callback.html:76-110`

**Before:** A user who received someone else's forwarded magic link would silently be signed into the sender's account.

**After:** Before the sign-in click, the page decodes the JWT payload client-side and shows `"Sign in as k***@example.com?"`. If the JWT is unparseable or has no email claim, the button reads "Back to sign-in" and the flow terminates. The actual POST to `/api/auth/magic/verify` only fires on affirmative click.

**Important nuance:** This is UX-level, not cryptographic. A malicious recipient who **wants** to sign in as the sender will just click Yes. The server-side protection is independent: `/api/auth/magic/verify` burns the JTI atomically on first use (a second attempt on the same token is rejected regardless of the confirmation screen). The server also trusts the **ledger's** email on verify, not the token's claim.

**What this actually fixes:** the *accidental* fixation case — someone who forwarded their own link, or a link that landed in the wrong inbox. The *deliberate* case is already handled server-side by single-use JTI.

**Verdict: correct fix for the stated P1.** The server-side magic link was already protected; this closes the user-confusion vector at the UI layer, which is where it lived.

---

### Secondary fixes (verified clean)

#### clientIp / X-Forwarded-For bypass — auth.js and events.js

**Before:** `fwd.split(',')[0].trim()` on raw `X-Forwarded-For` — attacker-controlled. A request with `X-Forwarded-For: 1.2.3.4` would key the rate limiter on the attacker's chosen IP.

**After:** `return req.ip || 'local'` — uses Express's `req.ip` which honours `app.set('trust proxy', TRUST_PROXY_HOPS)`.

**Verified:** `render.yaml` sets `TRUST_PROXY_HOPS: "1"` (exactly one Render edge proxy). With trust proxy = 1, Express peels exactly one hop from the right of XFF, which is the Render edge address (not user-controlled). This is correct for single-proxy deployments.

#### Admin guard centralisation — events.js

`/funnel` route migrated from inline `ADMIN_TOKEN` check to shared `adminOnly` middleware from `_admin-guard.js`.

`_admin-guard.js` is better than the inline check in every dimension: constant-time comparison via SHA-256 hash + `crypto.timingSafeEqual` (prevents timing leak on wrong tokens), 503 on unconfigured (fail-closed vs. prior `!expected` fail-closed which was equivalent), 403 on wrong token. No functional regression.

#### Feedback rate limit by user — events.js

`rateLimit` key for POST /feedback is now `softUserId(req) || clientIp(req)`. Per signed-in user when authenticated. Not a security regression; prevents friends on the same campus NAT from sharing a 10-note bucket.

#### METRICS_DATABASE_URL enforcement — beta-metrics.mjs

Script now exits with a clear error message if `METRICS_DATABASE_URL` is not set and explicitly refuses to fall back to `DATABASE_URL`. This enforces the principle of least privilege at the script level, independently of whether the caller correctly set up the read-only role. Combined with `default_transaction_read_only = on` on the `altego_metrics` role, there are two independent guards against accidentally running metrics with write access.

---

### P3 — backlog

#### [P3-1] Privacy policy doc-drift: hexagon_snapshot doc comment

`server/migrations/neon/0001_init.sql:244` still reads `hexagon_snapshot jsonb, -- PII: per-axis scores at completion. Never public.` but `credentials.js:495-506` serves it as part of a public cert page by design (capability URL, `pm_<YYYY>Q<n>_<12 hex>` — 48-bit random). Not exploitable; it's a comment that contradicts implemented behaviour. The `privacy.html` update in this commit set correctly reflects that dilemma choices and archetype results are stored. Update the SQL comment to match.

- **Where:** `server/migrations/neon/0001_init.sql:244`
- **Fix:** `-- Included in public cert page (capability URL: /api/credentials/cert/:id). 48-bit random id.`
- **Effort:** XS

---

## Open risks (not addressed in these commits)

The following two P1s from the 2026-10-02 mobile audit remain open in the ledger. They are **in the Capacitor mobile layer** (alt-ego-app.html), not in the server. They do not block the Render server deployment.

**P1-A (mobile): appUrlOpen deep-link handler** — `app.addListener('appUrlOpen', ...)` calls `store()` on the fragment token delivered via `altego://auth/callback#access_token=<JWT>` without server-side validation. An attacker with a valid session token can send this URL to Kenneth's phone; the Capacitor app stores the attacker's session as the active session. Fix: validate the token via `/api/auth/session` before calling `store()`.

**P1-B (mobile): Web boot fragment token** — Same class; the browser boot path in alt-ego-app.html reads `location.hash` and stores the token before server validation. A 503/blip on the server during this window leaves an unvalidated attacker token in localStorage.

**These block step 7 (send link to friends).** Once there is more than one user with a valid token, the exploit becomes: invited friend X signs in, captures their own token, sends `altego://auth/callback#access_token=X_token` to Kenneth. Kenneth's app session becomes X. Low probability in a friends circle but a real P1 class.

## Not checked

- Live Render deployment (no Render credentials). The smoke test in step 5 of the checklist will verify this end-to-end.
- iOS/Android app signing chain (not in scope for server deploy).
- Neon main branch schema state post-migration (step 2 of checklist runs db:push; verify 12-table count matches expected).
- GitHub Actions / Codemagic pipeline (out of scope this pass).
- Neon branch `smoke-signup-2026-09-05` (br-soft-field-aybwelfy) — still needs deletion per the routing brief. Not a security blocker but clutter.

## MONDAY-CHECKLIST security posture assessment

**`altego_metrics` read-only role (step 8):** Yes, this is sufficient security posture for the smoke test. The role has SELECT on events/feedback/users/profiles only, `default_transaction_read_only = on` enforced at the DB level, and `beta-metrics.mjs` now requires `METRICS_DATABASE_URL` (refuses `DATABASE_URL`). Two independent guards against owner-credential misuse. This is proportionate for a first-user smoke test.

**server/.env unset vars:** The local dev `.env` has blank `RESEND_API_KEY` and `AUTH_MAIL_FROM`. These are only needed for email magic-link; if step 3 picks Google OAuth, they can stay blank. The Render secrets in step 4 are the authoritative production values. The dev `.env` file is properly gitignored (verified: `server/.env` absent from `git ls-files`; not in commit history).

**`DATABASE_URL` in dev .env:** Contains a real Neon connection string pointing at the smoke branch. Gitignored. Not a concern.

## VERDICT

**GO for steps 1–6 (Render deploy + smoke test with Kenneth as first user).**

All four named P0/P1 fixes are verified. The fixes are genuine — none are suppressions (no disabled checks, no catch-and-ignore, no bypass flags). No new vulnerabilities introduced by the fixes.

**GATE on step 7 (send link to friends):** The two open mobile-layer P1s (appUrlOpen + fragment token) need to land before Kenneth invites anyone else. With zero users other than Kenneth, these P1s are unexploitable — there are no foreign tokens to deliver. The moment a second user exists, the attack surface opens. Fix both before step 7.

## For Vision (knowledge-gap topics)

None. Every finding in this audit is either a confirmed fix (no knowledge gap driving it) or a mobile-layer residual from the prior audit. The async-errors pattern is a well-known Express 4 footgun but Kenneth didn't introduce it — it was found and fixed in the same cycle. No conceptual gap to build curriculum around.

## Next pass

1. Verify the two mobile P1s (appUrlOpen + fragment token) after Kenneth addresses them — these need a re-gate before friends distribution.
2. Run `smoke:auth 18/18` against the live Render deployment once step 5 of the checklist completes (step 5 explicitly asks for this).
