---
agent: ultron
mode: audit
surface: alt-ego
date: 2026-10-03
scope: Alt. Ego branch beta/friends-2026-10-05 @00d813c, diff vs 1d8c630 — auth.js Google scopes, events.js + 0002_events.sql, beta-metrics.mjs, server.js/render.yaml/.env.example, alt-ego-app.html JSON loads + CSP, privacy/terms claims, diff secret sweep
p0_count: 1
p1_count: 1
p2_count: 3
p3_count: 5
vision_topics: 1
top_finding: Google OAuth returnTo open redirect (auth.js:337) still unfixed. With Google sign-in on, one crafted link sends a friend's 14-day session token to the attacker's site.
---

# Alt. Ego friends beta: security audit — 2026-10-03

## Verdict: SHIP-WITH-FIXES

Don't ship Monday until **P0-1** is fixed (one line), or until Google sign-in is turned off for the beta by leaving `GOOGLE_CLIENT_ID`/`GOOGLE_CLIENT_SECRET` unset so only magic link works. **P1-1** is a known open risk carried forward. It should be fixed too, and the fix is small. If Kenneth chooses to accept it for a friends-only cohort, that has to be a decision he writes down, not a default. Everything else can ship.

The new code itself is mostly sound. The events router has the right trust model: user_id comes from the session, names and steps are allowlisted, every query is parameterized, props are flat and bounded. beta-metrics really is read-only. The scope reduction is correct, and the rule against overwriting a refresh token with null holds in both modes. The blocker is an older defect that this deploy makes live.

## Scope

Read-only review of `git diff 1d8c630 00d813c` plus the full text at 00d813c of: `server/routes/auth.js`, `server/routes/events.js`, `server/migrations/neon/0002_events.sql`, `server/scripts/beta-metrics.mjs`, `server/server.js`, `render.yaml`, `server/.env.example`, the telemetry/feedback/auth-boot blocks of `alt-ego-app.html`, `privacy.html`, `terms.html`. Read via `git show`; I did not touch the working tree. No DB connection: I did not touch prod Neon or any branch DB. Before starting I read the security ledger (`areas/learning/security-ledger.md`) to avoid duplicate findings.

## Threat model

1. **A curious or hostile friend-of-a-friend.** Beta links get forwarded. This person can craft a URL and has a reason to read someone's intake answers (failure, shame, self-talk). That data is the most sensitive in Kenneth's stack.
2. **Opportunistic bots / script kiddies** hitting a fresh public Render URL: public POST endpoints, storage-exhaustion spam, admin paths.
3. **Kenneth himself under deadline**: running `metrics:beta` against prod with the owner connection string, and privacy-policy claims drifting from what the code stores.

## Findings

### P0 — fix before Monday

#### [P0-1] Google OAuth `returnTo` open redirect hands the session token to an attacker's site (carried forward from 2026-08-17 P1-1, now LIVE)
- **Where:** `server/routes/auth.js:217` (caller-supplied `returnTo` signed into state), `auth.js:337-339` (`dest = st.returnTo.startsWith('/') ? ... ; res.redirect(dest + '#access_token=' + session)`).
- **What:** `'//evil.com'.startsWith('/')` is true. Express sends `302 Location: //evil.com#access_token=<14-day session>`, and the browser resolves that to `https://evil.com/#access_token=...`. The signed state makes it worse, because the CSRF defense vouches for the attacker's payload. In the 2026-08-17 ledger entry this was dormant because Google was unconfigured. This branch configures Google for the beta (render.yaml has GOOGLE_CLIENT_ID/SECRET; the scope reduction exists specifically so friends can sign in with Google). In identity-only mode the flow is `prompt=select_account`, which is one click on an account the friend already uses. That makes the lure smoother than the old forced-consent screen.
- **Why it matters:** The attacker sends `https://<altego>/api/auth/google/start?returnTo=//attacker.site`. The friend sees a real Google account picker on a real alt-ego domain, clicks once, and their session lands in the attacker's `location.hash`. The attacker then has full account takeover for 14 days: intake answers, profile, credentials. The only revocation is logout-all.
- **Fix (XS):** validate in both places, when the state is minted and when the redirect is read:
  ```js
  // auth.js
  function safeReturnTo(rt) {
    return typeof rt === 'string' && /^\/(?!\/)/.test(rt) && !rt.includes('\\') && rt.length <= 200
      ? rt : '';
  }
  // /google/start (line 217)
  const returnTo = safeReturnTo(req.query.returnTo);
  // /google/callback (line 337)
  const dest = safeReturnTo(st.returnTo) || '/app';
  ```
  Also add a smoke-auth assertion: `/google/start?returnTo=//evil.com` → callback Location must start with `/` and not `//`.
- **Effort:** XS. Alternative for Monday: ship with Google unset (magic link only) and fix next week.

### P1 — fix this week (blocks unless explicitly accepted)

#### [P1-1] Session fixation / login CSRF: a fragment token is stored before anything validates it, and the OAuth state is not bound to the browser (carried forward: 2026-10-02 P1 entries; the server half is new detail)
- **Where:** `alt-ego-app.html` boot, `captureFragment()` + `store({access_token: fragToken})` (~L18989-19025 at 00d813c); the native `appUrlOpen` listener (~L19190); `auth.js:216-218` / `_tokens.js:113-120` (state is a stateless signed nonce with no cookie or sessionStorage binding).
- **What:** Any URL ending in `#access_token=<valid token>` gets stored as the session. Separately, an attacker can start `/google/start` themselves and give the victim the resulting `/google/callback?code=<attacker's code>&state=<valid state>`. Both paths log the victim into the attacker's account without the victim noticing.
- **Why it matters:** For this product, fixation is a confidentiality bug, not a nuisance. The friend completes the 20-minute intake inside the attacker's account, and the attacker logs in and reads everything they wrote. Note that the ledger's suggested fix ("validate via /api/auth/session before store") rejects garbage tokens but does **not** stop this, because the attacker's token is valid.
- **Fix (S):** bind the flow to the initiating browser.
  ```js
  // client, signInWithOAuth: before redirect
  const n = crypto.randomUUID(); sessionStorage.setItem('altego.oauth.n', n);
  location.href = backendUrl('/api/auth/google/start?n=' + n + '&returnTo=' + encodeURIComponent(returnTo));
  // server /start: mintOAuthState(nonce, safeReturnTo(rt), String(req.query.n||'').slice(0,64))
  // server /callback: redirect to `${dest}#access_token=${session}&n=${st.n}`
  // client captureFragment: accept only if p.get('n') === sessionStorage.getItem('altego.oauth.n'); then remove it
  ```
  For the magic-link path, `/auth/callback` already runs in the same browser that receives the fragment, so set the same sessionStorage nonce there before it POSTs. As a beta-pragmatic fallback that covers both paths: on any fragment token, call `/api/auth/session` first and show "Signed in as <email> — continue?" before storing.
- **Effort:** S.

### P2 — fix this month

#### [P2-1] events.js rate limits key on the caller-supplied X-Forwarded-For, so the feedback 10/10min cap and the events 600/min cap are bypassable (a new instance of the 2026-08-17 P2-1 class)
- **Where:** `server/routes/events.js:100-103` (`clientIp` returns `x-forwarded-for.split(',')[0]`), used at `:199` and `:260`.
- **What:** The leftmost XFF entry is whatever the client sends. `server.js:76` already sets `trust proxy = TRUST_PROXY_HOPS` (render.yaml: 1), so `req.ip` is the correct, unspoofable value, and this file ignores it. A random XFF on each request gets a fresh bucket every time. The limiter is also IP-only, not per user, so friends on one campus NAT share 10 notes per 10 minutes.
- **Why it matters:** An unauthenticated script can write 50 rows per request with no limit to `events`, and unlimited free text to `feedback`. On a Neon plan with a storage cap, that is a path to the DB refusing writes, which also means nobody can sign in. It is availability only, not confidentiality, which is why this is P2 and not P1. It is also the specific control the gate asked about.
- **Fix (XS):** in events.js (and auth.js:50-53, the still-open original):
  ```js
  function clientIp(req) { return req.ip || 'local'; }
  // feedback: key on the user when present
  const uid = softUserId(req);
  if (!rateLimit(`fb:${uid || clientIp(req)}`, 10, 10 * 60_000)) ...
  ```
- **Effort:** XS. Worth doing before Monday since it's the same edit session as P0-1.

#### [P2-2] Privacy policy contradicts what events actually retain: archetype and dilemma choices survive account deletion
- **Where:** `privacy.html:135` ("These events never contain what you wrote"), `:218` (deletion removes "your computed identity"), `:221` (what remains is "anonymous usage record"). The code: `alt-ego-app.html` `AE.track('reveal_view', 'reveal', {primary, shadow})` and `AE.submitStep({choice: optionId})` on every philosophy dilemma. `0002_events.sql`: `user_id ... on delete set null`.
- **What:** Events store the computed primary and shadow archetype, plus each of the 20 philosophy-dilemma choices. When signed in, these are attributed to user_id. On deletion, user_id is nulled but anon_id stays, and anon_id is the same id that sits in the user's localStorage. So what survives deletion is not "someone reached step four". It is "this browser's identity is X with shadow Y, and it chose A/B/C on 20 dilemmas". Strictly, dilemma choices aren't "what you wrote", but a reader would take the policy to mean answers aren't logged.
- **Why it matters:** Not exploitable. It is a written promise to real users that the code breaks, and it is the kind of thing that matters at the first deletion request or press question.
- **Fix (XS, pick one):** (a) on account deletion, also `delete from public.events where user_id = $1 or anon_id in (select anon_id from public.events where user_id = $1)` and strip `props->'primary'/'shadow'/'choice'` from anon rows; or (b) amend privacy.html §2/§6 to say usage events include the computed archetype and multiple-choice dilemma selections, and that these survive deletion de-identified.
- **Effort:** XS.

#### [P2-3] `metrics:beta` runs as the owner role. The read-only transaction is real but only enforced by the script itself.
- **Where:** `server/scripts/beta-metrics.mjs:68,135-140`.
- **What:** Proven read-only as written: `begin transaction read only` + `rollback`, all argv bound as `$1/$2`, `--since` regex-validated, TZ a constant. There is no string-built SQL from argv. It prints counts only, with no emails, feedback text or ids. But it loads `server/.env`'s `DATABASE_URL`, which on Neon is the owner. Running it against prod means putting the prod owner string on the laptop, and the "cannot write" guarantee lives in code anyone can edit.
- **Fix (S):** create a Neon role once: `create role altego_metrics login password '...'; grant usage on schema public to altego_metrics; grant select on public.events, public.feedback, public.users, public.profiles to altego_metrics; alter role altego_metrics set default_transaction_read_only = on;` and have the script read `METRICS_DATABASE_URL` and refuse to fall back to `DATABASE_URL`.
- **Effort:** S. Not a blocker: as written, the script cannot write.

### P3 — backlog

- **[P3-1] `/api/events/funnel` uses `given !== expected`** (`events.js:290-296`) instead of the existing timing-safe `_admin-guard.js`. The endpoint returns raw feedback text. Swap to the shared guard (XS).
- **[P3-2] No DB-level backstop on events/feedback** (`0002_events.sql`): no CHECK on `name`, `length(body) <= 2000`, or `pg_column_size(props)`. Every bound lives only in the route. Add CHECKs so a future second writer can't bypass them. No grants were widened. Indexes are fine.
- **[P3-3] Stored attacker text has no renderer today, which is fine, but nothing enforces that.** `feedback.body`, `events.path`, and props strings are attacker-controlled up to 2000 and 200 chars, and `/funnel` returns them as JSON. When a cockpit view of feedback gets built, render with `textContent` only. The success `innerHTML` at `alt-ego-app.html` (feedback panel) is a static string, which is fine.
- **[P3-4] Retention claims have no mechanism.** privacy.html §7 promises 24-month event retention and 2-year inactivity deletion, but no job exists. Add a monthly `delete from events where created_at < now() - interval '24 months'` before the first anniversary.
- **[P3-5] Anonymous feedback isn't covered by the deletion promise.** Notes sent before sign-in have `user_id null`, so the `cascade` doesn't reach them, but privacy.html:218 says "any feedback you sent". Delete by anon_id too, in the same pass as P2-2(a).

## Checked and clean

- **Scope reduction:** `GOOGLE_SCOPES` is openid/email/profile unless `GOOGLE_CALENDAR_SCOPE === '1'`. render.yaml defaults it to `"0"` and .env.example to `0`. Identity mode drops `access_type=offline`/`prompt=consent` for `select_account`.
- **Refresh-token rule holds in both modes:** a refresh_token is written only when present (`auth.js:314`). The access-token-only branch updates only an existing row and never touches refresh_token. Minor: the `scopes` column isn't refreshed on that branch. That's cosmetic.
- **State, redirect_uri, id_token:** unchanged. The state is signed with a 10-minute expiry and verified before the code is spent. redirect_uri comes from APP_BASE_URL (Host-header derivation is refused in prod). `email_verified === false` is rejected. Identity is keyed on `(provider, sub)`.
- **Session cookie flags:** N/A. There is no session cookie. The session is a bearer token in localStorage, delivered by URL fragment (tracked: 2026-08-17 P2-4).
- **events.js:** user_id comes only from `softUserId` (verified bearer) and never from the body. Names allowlisted, `ph0..ph20` + `higher` allowlisted server-side (unknown steps become null, not rejected, which is correct). Batch ≤50, ≤12 flat primitive props, ≤200 chars each. Global `express.json({limit:'256kb'})`. One parameterized multi-row INSERT. There are no owner-private reads on these tables at all: `/funnel` is an admin aggregate, so there is no missing `where user_id = $1`.
- **server.js:** the new HTML CSP is a strict improvement: before this, no policy at all; now `frame-ancestors 'none'`, `object-src 'none'`, `base-uri 'none'`, and `connect-src 'self'`, with Loops allowed only on the landing page. `'unsafe-inline'` is a documented, accepted limitation. New routes `/app`, `/privacy`, `/terms` are static files only. The OAuth fallback `/alt-ego-app.html` is still routed.
- **New JSON loads** (`/assets/data/philosophy/*`, `/assets/data/higher-self/*`) are same-origin, committed static files, covered by `connect-src 'self'`.
- **render.yaml:** every new secret is `sync: false`. `TRUST_PROXY_HOPS=1`. The health check `/api/health` exposes booleans only (no key material). The CORS allowlist is explicit.
- **Secret sweep of the diff:** pattern sweep for Anthropic/Stripe/Resend/Google/GitHub/Slack keys, PEM blocks, credentialed `postgres://` URLs, and long opaque tokens found **zero hits**. `.env.example` has empty values plus a public Resend test sender.

## Not checked

- **Live Render behaviour:** whether Render's edge strips client XFF. If it does, P2-1's bypass shrinks. I assumed it appends, which is the common case. I also didn't check whether the live service's env actually has `GOOGLE_CALENDAR_SCOPE=0` and `NODE_ENV=production`.
- **The live Neon schema:** whether `0002` is applied as written, and the actual role and grants on the prod connection string.
- **Codemagic / Capacitor build, `www/` bundle, `CAP_DEV_SERVER_URL`:** not in this diff. The native `appUrlOpen` fixation is covered by P1-1, but the mobile checklist in `docs/mobile-shipping-rules.md` was not re-run.
- **Pre-existing surfaces outside the diff:** `/admin-drafts.html` and `/authoring.html` are still served publicly (their API calls are ADMIN_TOKEN-gated per the 2026-07-14 pass), the LLM routes, credentials, profile.js. Still-open ledger items not re-verified: 2026-08-17 P1-2 (NODE_ENV-gated auth; mitigated on Render because render.yaml sets production), P1-3 (credential content), P1-4 (abandoned Supabase keys in local .env). They are not touched by this diff, but they are still open.
- **Dependabot / code-scanning / secret-scanning alerts via `gh`:** not pulled. This was a read-only, diff-scoped dispatch.

## For Vision (knowledge-gap topics)

- Redirect-target validation as a class: why `startsWith('/')` is not a same-origin check (protocol-relative `//host`, backslash normalization, URL-parser differentials), and the single shared helper pattern that ends it across Next.js and Express callbacks  [ultron alt-ego 2026-10-03 P0]

(The XFF class already has a durable ledger lesson. Its reappearance in new code is a reuse problem, solved by a shared `clientIp` helper, not a missing mental model. No topic emitted for it.)

## Next pass

1. After the P0/P1 fix, add the two regression checks to `smoke-auth.mjs` (protocol-relative returnTo, and a fragment token without a matching nonce gets rejected), then re-run 18/18 → 20/20 on a Neon branch.
2. Run the mobile shipping checklist against the actual Codemagic build artifact (`www/` grep, `CAP_DEV_SERVER_URL`, deep-link handler) before any TestFlight or Play beta.

## Re-gate 2026-10-03 (c1fcbb1)

**Verdict: SHIP-WITH-FIXES.** P0-1 is closed. Before Monday, fix the new **P1-A**: a 2-line try/catch for an unauthenticated server crash that this fix introduced. **P1-1** is closed for Google but still open for the magic-link path. Close it with the email-confirm step below, or Kenneth accepts it in writing for the friends cohort. The native deep-link half of P1-1 is unchanged and blocks any TestFlight or Play build. It does not block a web-only beta.

Scope: `git diff 00d813c c1fcbb1` (3 files, +46/-2), read via `git show`. The working tree was not touched. No DB, no Neon. Local node-only tests ran against the verbatim committed `safeReturnTo`, plus a minimal Express 4.22.2 repro. **smoke:auth: NOT RUN.** Kenneth runs `smoke:auth` on a Neon branch before deploy.

### Prior findings

- **P0-1 open redirect: CLOSED (end to end), but held up by the second check alone (see P2-A).** I fuzzed 8.3M generated inputs across `/ . .. %2e %2f %5c ? # @ ; %00 %09 space fullwidth/∕` combinations, plus the named cases. Through two passes (sign-into-state, then callback re-check), zero outputs start with `//` or `/\` or leave the path. Encoded `%2F%2F`, `%5C`, `%09`, and `/%2F/host` stay percent-encoded inside the path, which is harmless. Raw tab, LF, and backslash are rejected. Fullwidth and division slashes get percent-encoded. A string over 512 chars falls back. The base is fixed (`http://same.invalid`) and origin is compared strictly. State is HMAC-signed, so an attacker cannot inject an unsanitized returnTo, and the callback re-validates anyway.
- **P1-1 login CSRF / fixation: PARTIALLY CLOSED.**
  - *OAuth server half: CLOSED.* The `ae_oauth_nonce` cookie uses `Path=/api/auth/google`, which covers `/api/auth/google/callback` (router mounted at `/api/auth`). `SameSite=Lax` is sent on Google's top-level GET redirect. `Secure` is gated on `NODE_ENV=production`, which render.yaml sets. Behind Render's TLS edge the browser sees HTTPS, so the flag is correct. The cookie is cleared on every post-state path, and a missing or mismatched cookie returns 400 before the code is spent. `!==` is fine. Constant-time comparison isn't needed: the nonce is 128-bit random and only the victim's own browser presents it, so there's no timing oracle.
  - *Raw `#access_token=` link on web: CLOSED.* The marker is per-tab sessionStorage, single-use, and valid for 15 minutes. There are exactly 3 references in the tree (`git grep`): the reader, signInWithOAuth, and auth-callback.html. No other same-origin writer exists.
  - *Magic-link path: STILL OPEN (P1).* The magic link still works. But the marker only proves "this tab ran auth-callback", not "this browser asked for the link". The attacker requests a magic link to **their own** email, never clicks it, and forwards the `/auth/callback?token=` URL. The victim clicks "Open Alt. Ego", auth-callback sets the marker, and the victim is now in the attacker's account and completes intake there. My 2026-10-03 recommendation ("set the nonce in auth-callback") had this same hole. That was my miss. **Fix (S):** have `/magic/verify` return the masked email. auth-callback shows "Signing in as k•••@gmail.com. Not you? Stop." and redirects only on a second click. Binding the link to the requesting browser (a localStorage nonce hashed into the token) is stronger, but it breaks the "request on laptop, open on phone" flow.
  - *Native `appUrlOpen`: STILL OPEN (P1 for mobile builds).* `alt-ego-app.html:19198-19208` still calls `store({access_token})` on any `altego://...#access_token=` URL with no marker check. It also exchanges any `?token=`, which is the same forwarded-magic-link vector. Any app or web page can fire the custom scheme. **Fix:** in the native handler, drop the `#access_token` branch entirely (OAuth on native should return a one-time code, not a session) and add the same email-confirm step before `exchangeMagicToken`.

### New findings

#### [P1-A] One unauthenticated request crashes the server: `readCookie` → `decodeURIComponent` throws inside an async Express 4 handler
- **Where:** `server/routes/auth.js` `readCookie()` (new), called at the callback before the `try`.
- **What:** `decodeURIComponent('%E0')` throws `URIError`. Express 4 doesn't catch async rejections, and `server.js` has no `unhandledRejection` handler. Node ≥15 exits on an unhandled rejection. **Reproduced locally:** Express 4.22.2 + Node 24 gives `PROCESS EXIT code 1`.
- **Exploit:** `curl -sI /api/auth/google/start` gives a valid signed `state` from the Location header. Then `curl '/api/auth/google/callback?state=<it>&code=x' -H 'Cookie: ae_oauth_nonce=%E0'` kills the process. Loop it and the beta stays down: nobody can sign in, and Render restart-loops. Availability only, but trivial, unauthenticated, and introduced by this diff.
- **Fix (XS):**
  ```js
  if (i > -1 && part.slice(0, i).trim() === name) {
    try { return decodeURIComponent(part.slice(i + 1).trim()); } catch { return null; }
  }
  ```
  Backstop (S, recommended): wrap async routes or add `process.on('unhandledRejection', e => console.error('[unhandled]', e))` so the next throw like this logs instead of exiting.

#### [P2-A] `safeReturnTo` validates the input but returns the *normalized* output unchecked. A single pass emits `//evil.com`.
- **What:** `safeReturnTo('/..//evil.com')`, `'/.//evil.com'`, `'/%2e%2e//evil.com'`, `'/a/..//evil.com'` and `'/.%2e//evil.com'` all return `"//evil.com"`, because WHATWG dot-segment resolution runs after the `v[1]==='/'` check. Today that value is signed into state, and the callback's second pass rejects it, so it isn't exploitable. But the guarantee lives entirely in the callback re-check. Drop that line in a refactor, or reuse the helper single-pass anywhere else, and it's P0 again. I confirmed `encodeurl` (inside `res.redirect`) emits `//evil.com#access_token=…` verbatim.
- **Fix (XS):** re-check the output:
  ```js
  const out = u.pathname + u.search;
  return out.startsWith('/') && !out.startsWith('//') ? out : FALLBACK;
  ```
  Add `'/..//evil.com'` and `'/%2e%2e//evil.com'` to smoke-auth next to `//evil.com`.

#### [P3-A] An abandoned sign-in leaves a live marker for 15 minutes
If the victim clicks Google sign-in and backs out, a page holding a `window` handle to that tab (an opener) can navigate it to `/alt-ego-app.html#access_token=<attacker>` within the window. This is narrow. Fix by clearing the marker on `pageshow`/boot whenever no fragment is present, and shorten the window to 5 minutes.

### Regressions: none
The diff is exactly 3 files. The refresh-token never-null-overwrite rule, `GOOGLE_SCOPES` gating, state minting, redirect_uri, and id_token checks are byte-identical outside the hunks above.

### Not checked (re-gate)
- Live Render: whether the client-facing origin equals `APP_BASE_URL`. If `backendUrl()` hits a different host than the redirect_uri, the nonce cookie won't come back and Google sign-in will 400 for everyone. That's a functional break, not a security one. Verify with one real sign-in on the deployed URL.
- smoke:auth: NOT RUN (Neon branch required, Kenneth runs it).
- Native build / `www/` bundle: not re-run.

## Re-gate #2 2026-10-03 (0c00a58)

**Verdict: SHIP-WITH-FIXES.** P1-A, P2-A and all four f8958cd items are closed and verified. **The magic-link P1 is still open.** The confirm screen exists and is ordered correctly, but it masks the email to `first char + *** + @domain`, which an attacker can spoof with one signup. The fix is XS: show the full email. Until it lands, the magic-link half either blocks Monday or Kenneth accepts it in writing for the friends cohort. The native `appUrlOpen` half is unchanged (alt-ego-app.html is not in this diff) and still blocks any TestFlight or Play build.

Scope: `git diff c1fcbb1 0c00a58` (f8958cd + 0c00a58, 7 files, +112/-19), read via `git show`. The committed `server/` tree was extracted with `git archive` into the scratchpad and run against the repo's own node_modules (express 4.22.2, Node 24.13.1). The working tree was not touched. No Neon, no DB: `DATABASE_URL` pointed at a dead `127.0.0.1:1` and nothing connected. **smoke:auth: NOT RUN. Kenneth runs it on a Neon branch before deploy.**

### Finding status

- **P1-A (unauth crash): CLOSED.** I booted the committed server (`NODE_ENV=production`), took a real signed `state` from `/google/start`, then called `/google/callback` with `Cookie: ae_oauth_nonce=` set to each of `%E0`, `%`, `%E0%A4%A` and `a%ZZ`. All four returned **400** and the **process stayed alive** (health returned 200 afterwards). The backstop:
  - *Patch timing: fine.* It replaces `Layer.prototype.handle_request`, which is resolved at call time, so the order in which routers are created doesn't matter. It loads at server.js:31, before any request. There is a single express copy in node_modules. If express 5 lands, the deep import `express/lib/router/layer.js` disappears and boot fails loudly, which is fail-closed.
  - *3-arg vs 4-arg.* `fn.length > 3 → next()` matches the original exactly, and `handle_error` is untouched. The consequence is that an **async 4-arg error handler** that throws still exits the process (harness: PROCESS EXIT 1). The repo has none today (`git grep`), so this is P3.
  - *Double next.* A handler that calls `next()` and then rejects fires `next(err)` a second time. In the harness the second route answered 200, and the error handler saw `headersSent` and returned. This is benign, and it matches `express-async-errors` semantics.
  - *Leaks.* `finalErrorHandler` returns `{"ok":false,"error":"server_error"}` and logs only the method, path and `err.message`. Nothing from the stack or message reaches the client. I verified this on a URIError, `throw undefined`, a sync JSON.parse, a malformed body and a 413.
  - *Remaining crash paths.* No other `decodeURIComponent` exists. Every `JSON.parse` on attacker input is wrapped (`_tokens.js:69`, `credentials.js:145`, and `_auth.js:68-69` inside a try), or it reads a server-side file or Google's id_token. There is still no `process.on('unhandledRejection')`, so a fire-and-forget promise outside the returned chain would still exit the process. That's a one-line P3 backstop.
- **Magic-link fixation P1: STILL OPEN (P1). The confirm screen can be bypassed.**
  - *Ordering: correct.* Nothing is POSTed or stored before the click. The payload is decoded client-side only. `/magic/verify` runs inside `btn.onclick`, and `altego.auth.pending` is set only after a successful verify. A token that doesn't decode, or carries no email, gets "This link is not valid" and an early `return` with no POST.
  - *Is the email honest?* Yes. It is the HMAC-signed `email` from `mintMagicToken`, and the server signs in by the ledger email that was signed together with it. A forged payload fails HMAC on click. So it really does show the attacker's account.
  - *The hole is the mask.* `maskEmail('kenneth@gmail.com')` and `maskEmail('k.anything@gmail.com')` both render `k***@gmail.com`. The attacker requests a magic link for any address they own that starts with the victim's first letter at the victim's domain, and gmail covers almost every friend. The victim sees what looks like their own masked address, clicks yes, and completes the intake inside the attacker's account. The bypass costs one free email signup. **Fix (XS):** show the full address, `who = payload.email`. This leaks nothing, because whoever holds the link can already sign in as that account. Lookalike domains (`gmai1.com`) stay a residual P3 that depends on the victim reading carefully.
  - *XSS:* none. Every write is `textContent`, and the email comes from a signed token bounded by `EMAIL_RE` and 254 characters.
  - *Expired token:* the page still shows "Sign in as …?". On click, the server returns 401 `invalid_link` and the page says "expired or already used". That's fine. Checking `payload.exp` client-side would be an optional UX improvement.
- **P2-A (single-pass normalization): CLOSED.** The output now passes the same structural checks as the input. Every named variant now returns the fallback on a single pass: `/..//evil.com`, `/.//`, `/%2e%2e//`, `/a/..//`, `/.%2e//`, `/%2E%2E//`, `/a/b/../..//`, `/./..//`, `/%2e/%2e%2e//` and `/../\evil.com`. A generated fuzz of 3.37M inputs (20 atoms incl. `%2f %5c %252e` fullwidth ; @ # space tab, depth 1-5) produced **0 unsafe single-pass outputs**. `/%2e%2e/%2f/evil.com` becomes `/%2f/evil.com`, which is a same-origin path and harmless. The two-pass guarantee still holds as well.
- **P2-1 (XFF limiter): CLOSED.** `clientIp = req.ip` in both events.js and auth.js. `app.set('trust proxy', Number(TRUST_PROXY_HOPS))` resolves to the number `1` from render.yaml, not `true`, so `req.ip` is the rightmost XFF entry, the one Render's edge adds, and a client can't spoof it. Feedback keys on `softUserId(req) || req.ip`. Events stay per IP at 600/min, which is fine.
- **P2-2 (privacy drift): CLOSED via option (b).** §2 and §6 now state that dilemma choices and the computed primary/shadow archetype are recorded and survive deletion. P3 residual: "detached from your identity" is slightly generous while `anon_id` also lives in the user's localStorage. P3-5 (anonymous feedback not covered by deletion) is still open.
- **P2-3 (metrics role): CLOSED.** The script reads only `METRICS_DATABASE_URL` and exits if it isn't set. There is no `DATABASE_URL` fallback anywhere. MONDAY-CHECKLIST step 8 creates the role. One wording note: `default_transaction_read_only` is a session default that a session can override. What actually stops writes is that the role has **SELECT-only grants**. The comment overstates the setting, but the control itself is real.
- **P3-1 (/funnel): CLOSED.** It now uses the shared `adminOnly`: SHA-256 then `timingSafeEqual`, 503 when unconfigured (verified live: `admin_routes_disabled` 503), 403 on a wrong token.

### Regressions: none security-relevant
The auth.js hunks touch only `clientIp`, `safeReturnTo` and `readCookie`. These are byte-identical: the refresh-token never-null rule, `GOOGLE_SCOPES` gating, state minting, the nonce-cookie set/clear/compare, and the id_token checks.

### New findings (all P3)
- **[P3-B] Body-parser errors now return 500 instead of 400/413.** `finalErrorHandler` ignores `err.status`. Verified: a malformed JSON body and a 300 KB body both return 500 `server_error`. This is a functional issue plus log noise, not a security one. Fix: `res.status(err.status >= 400 && err.status < 500 ? err.status : 500)` with the same generic body.
- **[P3-C] A rejection after headers are sent leaves the socket hanging.** When `headersSent` is true the handler returns without ending the response. Harness: an SSE-style route that rejects mid-stream hung until the client timed out. No streaming routes exist today. Fix: `if (res.headersSent) return _next(err);`. That hands the error to Express's finalhandler, which destroys the socket.
- **[P3-D] No process-level backstop.** Add `process.on('unhandledRejection', e => console.error('[unhandledRejection]', e))` in server.js. It covers async 4-arg handlers and fire-and-forget promises that the Layer patch can't see.

### Not checked (re-gate #2)
- smoke:auth: NOT RUN. Kenneth runs it on a Neon branch before deploy.
- Live Render hop count. If Cloudflare sits in front of Render's LB, `req.ip` becomes an edge IP, which means shared rate-limit buckets but still nothing spoofable. Also not checked: one real sign-in on the deployed origin.
- Native build, the `www/` bundle and `appUrlOpen`: not in this diff, unchanged.

### Ledger lines for the parent (Ultron is walled out of areas/learning/)
- Confirmed: `- 2026-10-03 | alt-ego (beta @0c00a58 re-gate #2) | unauth crash via readCookie URIError (P1-A) + single-pass returnTo normalization (P2-A) + leftmost-XFF limiter keying (P2-1) + metrics on owner role (P2-3) + non-constant-time /funnel (P3-1) | fixed | %E0 cookie 400 + process alive; async-errors patch, non-leaking 500; 3.37M single-pass fuzz 0 unsafe; req.ip w/ trust proxy=1; METRICS_DATABASE_URL only; shared adminOnly. smoke:auth NOT RUN.`
- Open: `- 2026-10-03 | alt-ego (beta @0c00a58) | magic-link confirm masks email to first-char+domain; attacker-owned k...@gmail.com renders identically to victim's | open | P1, forwarded-link fixation still open. Fix XS: show the full email.`

## Re-gate #3 2026-10-03 (bb11efb)

**Verdict: SHIP (web friends beta).** Scope: `git diff 0c00a58 bb11efb`, one file, `server/public/auth-callback.html`, +4/-3. Only `maskEmail` and its comment changed. Nothing else moved. Static review only, no Neon, nothing run against a DB.

- **Magic-link fixation P1: CLOSED.** `maskEmail(e)` now returns `e.lastIndexOf('@') > 0 ? e : null`, so the page shows the full signed address or falls through to "This link is not valid" with an early `return` and no POST. The prefix collision (`k***@gmail.com`) is gone.
  - *Rendering:* every write is still `textContent` (lines 98-105). No HTML sink.
  - *Ordering:* unchanged. Nothing is stored or POSTed before the click. `/magic/verify` runs only inside `btn.onclick`, and `altego.auth.pending` is set only after a successful verify.
  - *Can the displayed claim mislead?* The server constrains the email before signing: `trim().toLowerCase()`, `length <= 254`, `EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/` (routes/auth.js:113-114). EMAIL_RE does **not** strip bidi or zero-width characters, because U+202E, U+200B and U+200E are not `\s`. The client neutralises them anyway. `atob()` returns a Latin-1 byte string and the page never UTF-8-decodes it, so any non-ASCII character renders as visible mojibake. U+202E shows as `â€®`. Every UTF-8 lead byte (0xC2-0xF4) maps to a visible glyph (Â-ô), so no attacker input can turn into an invisible-only or direction-overriding character on screen. Cyrillic homoglyphs show up garbled, which makes them more conspicuous, not less. The HMAC means a forged claim fails on click. **Residual is P3, not P1:** an ASCII lookalike (`gmai1.com`, or `kenneth@gmail.com.evil.io` within 254 chars) still depends on the victim reading the address. For a friends cohort, with a server-signed token and an attacker who must own the mailbox, that is acceptable.
- **[P3-E] Long unbroken emails overflow the card on a phone.** `h1` has no `overflow-wrap`, so a 254-char address scrolls horizontally. It stays fully rendered and is not clipped, because nothing sets `overflow:hidden`. Fix: `h1 { overflow-wrap: anywhere; }`.
- **[P3-F] Legitimate non-ASCII (IDN/EAI) addresses display as mojibake.** This is UX only. If wanted: `new TextDecoder().decode(Uint8Array.from(atob(seg), c => c.charCodeAt(0)))`. **Do not** adopt it without also stripping `\p{Cf}` (bidi/format chars) from the display string, or the bidi defence above goes away.

### Monday launch status (web friends beta)

Open P0: **0**. Open P1 in web scope: **0**. The web gate is clear.

Closed across re-gates #1-#3: P1-A (unauth crash), magic-link fixation P1, P2-A (returnTo normalization), P2-1 (XFF limiter), P2-2 (privacy drift), P2-3 (metrics role), P3-1 (/funnel).

Remaining for Kenneth before deploy:
1. **Run `smoke:auth` on a Neon branch.** NOT RUN by Ultron in any re-gate. This is a hard precondition.
2. One real sign-in on the deployed origin (magic link + Google), plus confirming the Render hop count matches `TRUST_PROXY_HOPS=1`.
3. **Mobile `appUrlOpen` deep-link P1: OUT OF SCOPE for the web beta, still OPEN.** It blocks any TestFlight or Play build, not Monday's web launch.

P3 backlog (non-blocking): P3-B (body-parser 400/413 now 500), P3-C (headersSent socket hang), P3-D (no `unhandledRejection` backstop), P3-E, P3-F, P3-5 (anonymous feedback not covered by deletion), the async 4-arg error-handler exit, lookalike-domain residual.

### Ledger lines for the parent
- Confirmed: `- 2026-10-03 | alt-ego (beta @bb11efb re-gate #3) | magic-link forwarded-link fixation (masked email collided on first char + domain) | fixed | confirm screen shows full HMAC-signed email via textContent; atob Latin-1 render defangs bidi/zero-width; ASCII lookalike residual P3.`
- Remove the open-risk line for the magic-link mask.
