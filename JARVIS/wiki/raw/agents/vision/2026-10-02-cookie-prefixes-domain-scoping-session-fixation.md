---
agent: vision
query: Cookie security attributes in depth — __Host-/__Secure- prefixes, Domain scoping and subdomain takeover, Partitioned (CHIPS), and session fixation: rotating the session identifier on every privilege change
date: 2026-10-02
mode: concept
domain: secure-coding
top_finding: The Domain attribute is the dangerous one, not the missing one — a host-only cookie is already right, but only the __Host- prefix makes the browser REFUSE a sibling-subdomain cookie of the same name, and fixation in 2026 mostly lives outside cookies (Alt. Ego accepts any #access_token fragment unconditionally, which is a session-swap primitive).
applies_to: [alt-ego, auctus, jarvis]
connects_to: [2026-05-26-vision-jwt-vs-sessions-supabase-nextjs, 2026-09-30-magic-link-passwordless-threat-model, 2026-09-01-authority-relative-urls-oauth-state, 2026-09-08-fail-closed-configuration-design, alt-ego, auctus-systems-and-ops]
---

# Cookie security attributes in depth — prefixes, Domain scoping, CHIPS, and session fixation

## Mode
concept — a technique cluster Kenneth is applying across two live auth surfaces; the value is in the stack application, not a survey. (Run note: executed inline by the vision seat itself — the runner now denies `Agent(vision)` self-spawn, `bin/agents/_runner.ps1:490`.)

## Answer
Cookie integrity is weaker than cookie confidentiality: any host under the registrable domain can *set* a cookie with `Domain=<parent>` that the target host will then receive, and the spec says so outright (rfc6265bis §8.6 "Weak Integrity") [1]. Omitting `Domain` (host-only) stops *your* cookie leaking to siblings, but it does **not** stop a sibling from planting a same-named cookie you'll also receive. The `__Host-` prefix is the only browser-enforced control that closes that: a `__Host-` cookie must be `Secure`, `Path=/`, and carry no `Domain`, so a sibling can never mint one [1][2]. Session fixation is defeated by issuing a brand-new identifier at every privilege change (login, role elevation, password change) [2] — Kenneth's signed-stateless-token designs get that for free at login, but the same class reappears wherever a client *accepts* a session from somewhere it didn't request it, which is exactly what Alt. Ego's `#access_token` fragment handler does today. CHIPS/`Partitioned` is irrelevant to both first-party apps [3].

## How it works

**Prefixes (rfc6265bis-22, Dec 2025) [1]**
- `__Secure-` → the UA rejects the cookie unless it was set with `Secure` from a secure origin.
- `__Host-` → additionally `Path=/` and **no `Domain` attribute**. Result: the cookie is pinned to exactly one host (ports aside — "Ports are the only piece of the origin model that `__Host-` cookies continue to ignore", §4.1.3.2).
- UAs match the prefix **case-insensitively** (§5.4), closing the old `__HOST-` / `__host-` bypass. Servers must still emit the canonical case.
- There is no `__Http-`/`__Host-Http-` prefix in -22 [1]; an "HttpOnly-enforcing" prefix has been discussed in the WG but is not in the draft (flag: watch future revisions).

**Domain scoping [1]**
- No `Domain` → host-only flag set; only the exact host receives it. This is the correct default for a session.
- `Domain=example.com` → every subdomain receives it *and* every subdomain can overwrite it. One XSS or one taken-over subdomain anywhere under the apex becomes a read primitive (for Domain-scoped cookies) and a write primitive (for all of them, via tossing).
- **Cookie tossing:** `evil.example.com` sets `sid=attacker; Domain=example.com; Path=/app`. The browser now sends *two* `sid` cookies to `app.example.com`; ordering is longest-path-first then oldest-creation-first (§5.8.3), so a narrower `Path` wins position. Most frameworks read the first value. That plants the attacker's session (login CSRF / fixation) or shadows a CSRF token.
- **Subdomain takeover** is how an attacker gets that sibling without breaching anything: a dangling DNS CNAME to a deprovisioned Vercel/Netlify/S3/Heroku target gets claimed by whoever re-registers it. (OWASP WSTG-CONF-10; inference: the typical Kenneth exposure is an old marketing/preview subdomain left pointing at a deleted project.)

**SameSite [1][2]** — absent attribute = "Default", enforced as Lax-equivalent in the draft. OWASP still says set it explicitly (`Strict` preferred, `Lax` acceptable) [2]. SameSite is a *site* boundary, not an origin boundary: a sibling subdomain is same-site, so SameSite does nothing against tossing.

**Partitioned / CHIPS [3]** — double-keys a cookie by (host, top-level site) so an embedded third-party iframe gets per-embedder state. Requires `Secure`; `__Host-` recommended. Baseline across current browsers since Dec 2025 per MDN. It is for third-party embeds (chat widgets, embedded maps). A first-party session cookie should **not** be Partitioned.

**Session fixation [2]** — attacker gets the victim to authenticate into a session id the attacker already knows (or already owns). OWASP: "The session ID must be renewed or regenerated by the web application after any privilege level change", explicitly naming login, password change, permission change and user→admin [2]. Two shapes:
1. *Classic:* server keeps a pre-auth id across login. Kills: mint a fresh id at login.
2. *Reverse / login-CSRF (session swap):* attacker plants **their own valid** session in the victim's client. The victim then works inside the attacker's account — anything they type (journal entries, payment details, uploaded files) lands where the attacker can read it. Rotation at login does not help, because the victim never logs in; the defence is refusing to accept a session the client did not request.
- Plus: ≥64 bits entropy for ids, `Cache-Control: no-store` on responses carrying ids, `Clear-Site-Data` on logout, real server-side invalidation [2].

**Canonical session cookie [2]:** `Set-Cookie: __Host-SessionID=<v>; Secure; HttpOnly; SameSite=Strict; Path=/`

## How this applies to Kenneth's stack

**auctus-portal (portal.auctussystemsops.com)** — `lib/auth.ts:259-267` `cookieOptions()`:
```ts
httpOnly: true, sameSite: "lax", secure: process.env.NODE_ENV === "production", path: "/", maxAge: ...
```
Cookie names `auctus_portal_session` / `auctus_portal_admin` (`lib/auth.ts:15-16`).
- **Already right:** host-only (no `domain`), `HttpOnly`, explicit `SameSite=lax`, `Path=/`. Fixation at login is structurally closed: the session value is a fresh HMAC-signed `{sub, epoch, exp}` minted inside the same `mutate()` that burns the magic token (ledger, 2026-08-17), and `currentClient()` re-checks `sessionEpoch` per request (`lib/session.ts:12-26`), so "revoke all sessions" genuinely rotates. The admin cookie's `kf` fingerprint (P1 fix) is privilege-change rotation done right.
- **Gap 1 — no `__Host-` prefix (P3, XS).** Without it, anyone who controls *any* `*.auctussystemsops.com` host can toss `auctus_portal_session=<their own valid client session>; Domain=auctussystemsops.com; Path=/portal`, and a client visiting the portal is silently working in the attacker's client record (uploads, messages, signed docs). They'd need a valid session to plant, so the realistic attacker is a former/current client or a takeover of a dangling sibling (the marketing site lives in a separate repo/host — inference: check its DNS and any `www`/preview CNAMEs for dangling targets). Fix: rename to `__Host-auctus_portal_session` / `__Host-auctus_portal_admin`. Renaming signs everyone out once — acceptable.
- **Gap 2 — `secure` gated on `NODE_ENV` (same class as [[2026-09-08-fail-closed-configuration-design]]).** Vercel sets `NODE_ENV=production`, so prod is fine today; but the gate is "on unless the shell says otherwise", the inverted default. `__Host-` fixes both at once: the browser *refuses* a `__Host-` cookie without `Secure`, so a misconfigured deploy fails loudly (no login) instead of quietly shipping a non-Secure session cookie. Local dev: Chrome and Firefox treat `http://localhost` as a secure context and accept `Secure` cookies there (flag: verify in Kenneth's browser before relying on it; Safari has historically differed).

**Alt. Ego (server/routes/auth.js + alt-ego-app.html)** — session is a bearer token in `localStorage['altego.auth.session']`, not a cookie, so prefixes don't apply; the fixation class does.
- **Session-swap via fragment (new, needs Ultron confirmation — P2).** `alt-ego-app.html:18475-18477`:
  ```js
  const fragToken = captureFragment();
  if (fragToken) { store({ access_token: fragToken, user: null }); }
  ```
  Any page load carrying `#access_token=<X>` overwrites the current session with X — no check that this browser started an OAuth/magic flow. An attacker who has their own Alt. Ego account sends `https://<app>/alt-ego-app.html#access_token=<attacker's session>`; the victim's app is now signed into the attacker's account, and every Astra/Higher-Self input (identity data — the most sensitive thing Alt. Ego holds) is written where the attacker reads it. This is reverse fixation; rotation at login doesn't help because the victim never logs in. Fix (the OAuth `state` idea applied to the last hop): before redirecting to Google/magic-link, put a random nonce in `sessionStorage`; have the server echo it in the fragment (`#access_token=…&n=<nonce>`); `captureFragment()` accepts the token only if `n` matches and then deletes the nonce. Unsolicited fragments get scrubbed and dropped.
- **Interaction with the open P1** (`server/routes/auth.js:333`, `startsWith('/')` returnTo, ledger 2026-09-30): the fragment is preserved across the cross-origin redirect, so that bug *exfiltrates* the token; this one *plants* one. Fix both together.
- `mintSession(user.id, user.session_epoch)` (`auth.js:334`) — epoch binding means a password/role change can bump the epoch and kill old tokens. Confirm that every privilege change (role elevation in the admin guard, account linking) actually bumps `session_epoch`; that is OWASP's "renew after any privilege level change" in bearer form.
- Capacitor build: the WebView origin is `capacitor://localhost`/`https://localhost` — host-only cookies there are moot; the fragment issue still applies to deep-link entry (see [[project_mobile_shipping_lane]] memory; app-links route URLs into the WebView).

**JARVIS** — jarvis-ui cockpit has no session at all (ledger open risk 2026-07-08), so nothing to rotate; the relevant rule is: if the cockpit is ever exposed past loopback (Tailscale URL), add auth with a `__Host-` cookie from day one, and never use `Domain=` across the `*.ts.net` tailnet name.

**What to do, ranked:** (1) Alt. Ego fragment nonce — P2, S. (2) Portal `__Host-` rename — P3, XS, also retires the NODE_ENV gate. (3) Audit `*.auctussystemsops.com` DNS for dangling CNAMEs — XS, no code.

## How this connects to the wiki
- Strengthens: `[[2026-05-26-vision-jwt-vs-sessions-supabase-nextjs]]` — httpOnly-cookie vs localStorage tradeoff; this adds the integrity side (tossing) that the confidentiality framing misses.
- Strengthens: `[[2026-09-30-magic-link-passwordless-threat-model]]` — "bind the link to the requesting browser" is the same nonce fix applied here to the OAuth fragment hop.
- Strengthens: `[[2026-09-01-authority-relative-urls-oauth-state]]` — the returnTo bug and the fragment-accept bug are the two halves of one token-transport channel.
- Strengthens: `[[2026-09-08-fail-closed-configuration-design]]` — `secure: NODE_ENV==='production'` is a fifth instance of the class; `__Host-` turns it into a browser-enforced fail-closed.
- New page worth writing: `[[cookie-tossing]]` — integrity weakness of cookies under a shared registrable domain.
- New page worth writing: `[[session-fixation]]` — classic vs reverse (session swap), and why login rotation only covers the first.

## Where we're uncertain
- rfc6265bis is still an Internet-Draft (-22, Dec 2025), not an RFC; browser behaviour for prefixes is long-shipped, but the "Default ≈ Lax" SameSite enforcement differs by browser (Chrome enforces Lax-by-default; Safari/Firefox have historically not). Set it explicitly regardless.
- Which duplicate cookie Next.js `cookies().get()` returns when two same-named cookies arrive — (inference) first in header order, consistent with most parsers; not verified against Next 15.5 source.
- Whether `*.auctussystemsops.com` has any dangling subdomain — not checked (no DNS enumeration this run).
- The Alt. Ego session-swap is confirmed in code but not runtime-probed; Alt. Ego has never had a real user (memory), so current exposure is latent.
- CHIPS per-browser support details were taken from MDN's Baseline summary, not each vendor's release notes.

## If Kenneth wants to push further
- `Clear-Site-Data` + `Cache-Control: no-store` on logout for the portal — what it actually wipes per browser.
- Device-bound session credentials (DBSC, Chrome) — binding a session cookie to a TPM key so a stolen cookie is useless off-device; the next step past rotation.

## Sources

Accessed 2026-10-02.

1. **IETF draft-ietf-httpbis-rfc6265bis-22 (Dec 2025), "Cookies: HTTP State Management Mechanism."** https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-rfc6265bis — §4.1.3 prefixes, §5.4 case-insensitive UA matching, §5.7 host-only flag and SameSite default, §8.6 Weak Integrity / tossing. Tier: primary.
2. **OWASP Session Management Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html — renewal after any privilege change, fixation, attribute and prefix guidance, 64-bit entropy, logout invalidation. Tier: primary (OWASP guidance).
3. **MDN, "Cookies Having Independent Partitioned State (CHIPS)."** https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/Privacy_sandbox/Partitioned_cookies — partition key, Secure requirement, third-party-embed use cases, Baseline Dec 2025. Tier: trade (orientation; CHIPS explainer/spec is the primary).
4. **Kenneth's code (read 2026-10-02):** `auctus-portal/lib/auth.ts:15-16,259-267`, `auctus-portal/lib/session.ts:12-31`, `Alt.-Ego-/server/routes/auth.js:330-335`, `Alt.-Ego-/alt-ego-app.html:18438-18477`. Tier: primary (source).
5. **areas/learning/security-ledger.md** — 2026-08-17 portal auth audit + re-verify; 2026-09-30 Alt. Ego returnTo P1. Tier: primary (internal audit record).
6. **OWASP WSTG-CONF-10, Test for Subdomain Takeover.** https://owasp.org/www-project-web-security-testing-guide/ — dangling-DNS takeover mechanics. Tier: primary (OWASP guidance; cited from prior knowledge, not re-fetched this run).

Save to: JARVIS/wiki/raw/agents/vision/2026-10-02-cookie-prefixes-domain-scoping-session-fixation.md — ready to /ingest after save.
