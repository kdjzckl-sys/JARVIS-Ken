---
agent: ultron
mode: audit
surface: alt-ego
date: 2026-10-04
scope: Alt.-Ego- beta/friends-2026-10-05 @ c9cc6ff, server/server.js canonical-host 301 middleware (post-ship review, dispatched by ANVIL on a PRISM route)
p0_count: 0
p1_count: 0
p2_count: 0
p3_count: 3
vision_topics: 0
top_finding: No open redirect. Remaining gap is functional, not security - /api/auth/google/start on onrender still starts a sign-in that can't finish.
---

# Alt. Ego: onrender to canonical redirect, post-ship audit (2026-10-04)

**Verdict: SHIP.** It's already live, and nothing here needs a rollback.

## Scope

In scope: the 25-line middleware added in c9cc6ff (server/server.js:95-118), read alongside trust proxy (l.69-77), CORS (l.132-150), route mounts (l.156-260), `/auth/callback` (l.193), and the Google and magic-link code in server/routes/auth.js (l.32-47, 138, 210-296, 385). Live checks were HEAD-only `curl -sI` against `altego-backend.onrender.com` and `www.alt-ego.org`. Nothing in the repo was edited.

Out of scope: the deferred P2 about XFF rate-limit keying (TRUST_PROXY_HOPS=1), the Capacitor or native auth path, and `safeReturnTo` internals.

## Threat model

1. **Phisher looking for a trusted-domain bounce.** They want `altego-backend.onrender.com/<x>` to 301 to a host they control, so a link that looks trusted lands on a credential page.
2. **Header spoofer or cache poisoner.** They forge Host or X-Forwarded-Host, hoping to steer the Location header or get a redirect cached against the canonical host.
3. **Friend-beta user on a stale link.** Not hostile. This is the person the patch exists for, so any onrender path that still breaks sign-in is the real cost.

## Q1. Open redirect: NONE (verified)

The Location is always `CANONICAL_ORIGIN + req.originalUrl` (l.117). `CANONICAL_ORIGIN` comes from `new URL(APP_BASE_URL).origin` (l.106), which has no trailing slash. `originalUrl` must start with `/` (l.116). So the authority part of the Location always ends at the `/` right after `www.alt-ego.org`, and whatever follows is path, never host.

| Vector | Result | Evidence |
|---|---|---|
| Backslash `/\evil.com`, `/%5Cevil.com` | Stays in the path. WHATWG reads `\` as `/` in the path, so the host stays www | live: `location: https://www.alt-ego.org/%5Cevil.com`; raw `\` gets 404 at the Render edge before the app sees it |
| `@` userinfo trick | Stays in the path, because the `/` after the host ends the authority first | live: `location: https://www.alt-ego.org/@evil.com` |
| Encoded slashes `%2F%2F` | Stays in the path. `originalUrl` isn't decoded, and even a literal `//` would give `https://www.alt-ego.org//evil.com`, which is still the www host. The `//` guard is extra safety, not load-bearing | l.116 |
| Absolute-form target `GET https://evil.com/x` | Node sets `req.url` to `https://...`, which fails `startsWith('/')`, so next() runs. The Render edge also refuses it | live: `403 Forbidden` |
| CR/LF | Node's HTTP parser rejects raw CR/LF in the request target with a 400. `res.redirect` also runs `encodeurl` | Express internals |
| Host spoofing | Host only decides *whether* to redirect, never *where* | l.111-112 |
| X-Forwarded-Host | Never read. The code doesn't use `req.hostname` or `req.get('x-forwarded-host')` | l.109-118 |

The only theoretical way to reach a hostile host is an `originalUrl` that doesn't start with `/` (for example `@evil.com` or `.evil.com` glued onto the origin). That case is exactly what the l.116 guard blocks, and GET/HEAD can't use the asterisk-form request target.

## Q2. Auth flow on the canonical host: NO EFFECT. Onrender-started Google sign-in still breaks, no worse than before

- **www.alt-ego.org:** the Host doesn't end with `.onrender.com`, so next() runs at l.112 before anything else. Google start and callback, the nonce cookie (`Path=/api/auth/google; HttpOnly; SameSite=Lax; Secure`, auth.js l.249), magic-link request and verify, and sessions all behave exactly as before. Live: `www /` returns 200.
- **Magic links:** the email link is built from `APP_URL`, which is www (auth.js l.138). An old link pointing at onrender now 301s to `https://www.alt-ego.org/auth/callback?token=...` with the query intact (live-verified). The page there POSTs to the same-origin `/api/auth/magic/verify`, so the flow now works where it used to land on the wrong origin. That's a net improvement. The token appears in a Location header, but it was already in the URL, so nothing new is exposed.
- **Google callback:** `redirect_uri` is always `${APP_URL}/api/auth/google/callback`, which is www (auth.js l.210-211), regardless of which host started the flow.
- **Still broken, not worse:** `GET /api/auth/google/start` on onrender is skipped as `/api/*`. Live, it returns a `302` to Google with `redirect_uri=https://www.alt-ego.org/...` and sets the nonce cookie on the **onrender** origin. The callback on www has no cookie, so it fails at auth.js l.296 with "Sign-in must finish in the browser that started it." It's reachable through a bookmarked or shared absolute start URL, or through a client whose `localStorage['altego.backend.baseUrl']` points at onrender (alt-ego-app.html l.8200, l.18959, l.19170). On the web the default base is empty, so the start URL is relative and goes to www. This is the P3-1 below.

## Q3. /api/*: UNCHANGED for every lowercase path. Uppercase variants redirect, harmlessly

- `/api` and `/api/...` hit next() at l.113 before the redirect. Live: `GET /api/health` on onrender returns 200, so Render's `healthCheckPath: /api/health` (render.yaml l.40) is unaffected. POST, PUT and DELETE never reach the redirect because of the l.110 method gate.
- `GET /API/health` on onrender gets a 301 to `https://www.alt-ego.org/API/health` (live). Express matches routes case-insensitively, so on www that URL is served by the `/api/health` handler, and a client that follows redirects gets the same answer. It isn't served on onrender itself. **Does it matter? No.** No client, health check or native path uses uppercase. The method gate means no state-changing request is affected. A 301 on GET can't turn into a POST or replay a body. Fold it into P3-3 for consistency.
- `/api/../x` dodges the redirect and is served on onrender, but browsers normalize `../` before sending, and the result is just the pre-patch behaviour. This is a bypass, not an exploit.

## Findings

No P0, P1 or P2.

### P3 (backlog)

#### [P3-1] Google start on onrender still begins a sign-in that can't finish
- **Where:** server/server.js:113 (the `/api/*` skip), plus auth.js:253-278
- **What:** The middleware deliberately skips `/api/*`, which includes `/api/auth/google/start`. That route is a top-level GET navigation, not an API call, so it's the one `/api` path that should follow the page loads to www.
- **Why it matters:** This is a functional gap, not a security one. Any onrender-based start URL (an old link, or a client with an onrender backend base) still dead-ends at the nonce check. It's the bug the commit set out to kill, and it's still reachable through one door.
- **Fix:** redirect just this route with a 302, so a permanent redirect never gets cached on an API path:
  ```js
  if (req.path === '/api' || req.path.startsWith('/api/')) {
    if (req.path.toLowerCase() !== '/api/auth/google/start') return next();
    return res.redirect(302, CANONICAL_ORIGIN + req.originalUrl);
  }
  ```
  `returnTo` is carried in the query and still goes through `safeReturnTo` on www. The target is still the fixed origin, so this doesn't open a redirect.
- **Effort:** XS

#### [P3-2] 301 has no Cache-Control, so browsers cache it indefinitely
- **Where:** server/server.js:117. Live response headers contain no `cache-control`.
- **What:** Browsers cache a 301 heuristically with no expiry. If APP_BASE_URL ever moves (apex domain, rebrand, a staging switch), every browser that hit onrender stays pinned to the old target until the user clears their cache. There's no server-side undo.
- **Fix:** `res.set('Cache-Control', 'public, max-age=86400'); res.redirect(301, ...)`. Alternatively, use 302 until the domain is settled.
- **Effort:** XS

#### [P3-3] Host and path matching is looser than it looks
- **Where:** server/server.js:111-113
- **What:** A trailing-dot Host (`altego-backend.onrender.com.`) or one with an explicit port (`...onrender.com:443`) fails `endsWith('.onrender.com')`, and `/API/...` misses the case-sensitive `/api` check. Both fail safe: the first is served on onrender as before the patch, the second redirects to www. Neither is exploitable, but the routing behaviour differs from what the comment promises.
- **Fix:** normalize with `const host = String(req.headers.host||'').toLowerCase().replace(/:\d+$/,'').replace(/\.$/,'');` and use `const p = req.path.toLowerCase();` for the `/api` check.
- **Effort:** XS

### Ruled out
- **Cache poisoning against www:** a poisoned entry needs a shared cache that keys without Host. The Render edge doesn't cache dynamic responses by default and keys on Host. Even if poisoned, the 301 points to the same URL on www, which would cause a loop (DoS), not a steer. Not reachable as deployed.
- **HSTS interplay:** both hosts send `max-age=31536000; includeSubDomains`. The Location is absolute `https://`, so there's no downgrade window. HSTS sent from onrender only covers `altego-backend.onrender.com` and its subdomains, not the rest of onrender.com.

## Not checked
- Whether the Capacitor or native build sets `altego.backend.baseUrl` to onrender. If it does, in-app Google sign-in hits P3-1, plus the separate cookie-in-WebView problem. That belongs in a mobile-surface audit.
- `safeReturnTo` correctness (auth.js). It wasn't touched by this commit.
- Render edge caching config beyond its defaults. I have no dashboard access.

## For Vision (knowledge-gap topics)
None. The redirect was built correctly: fixed origin, path-only splice, header-independent. That's the right mental model, and there's no gap to emit.

## Next pass
Fold P3-1 to P3-3 into one XS commit before the friend-beta link goes out on 10-05. P3-1 is the only one a user could actually hit. The next surface to audit is native auth on Capacitor, since it decides whether in-app sign-in has the same split-origin cookie problem.

## Ledger lines for Kenneth (Ultron is walled out of areas/learning/security-ledger.md)
```
## Ruled-out false positives
- 2026-10-04 | alt-ego | open redirect (onrender->canonical 301) | false-positive | target is fixed APP_BASE_URL origin + originalUrl forced to start with "/"; backslash/@/encoded/absolute-form/Host/XFH all land in path or skip; live-verified
- 2026-10-04 | alt-ego | redirect cache poisoning | false-positive | Render edge does not cache dynamic responses and keys on Host; worst case is a self-loop, not a steer
```
(No open P1 or P2 to add. The P3s are backlog, and the ledger doesn't track P3.)
