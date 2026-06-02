---
agent: vision
query: JWT vs server-side sessions for Next.js + Supabase auth — revocation, storage (httpOnly cookie vs localStorage), real tradeoffs
date: 2026-05-26
mode: concept
domain: secure-coding
top_finding: Supabase Auth is JWT-based by design — short-lived (1h default) access tokens you cannot revoke mid-life, plus single-use rotating refresh tokens that ARE revocable; the real security lever is short expiry + refresh rotation + correct cookie storage, not "switch to server sessions."
applies_to: [alt-ego, auctus, jarvis]
connects_to: [propsignal-ai, alt-ego, jarvis, auctus-systems-and-ops]
---

# JWT vs Server-Side Sessions for Next.js + Supabase Auth

## Mode
**Concept** — Kenneth is choosing/operating an auth model for Alt. Ego and PropSignal and needs the tradeoff space shaped for retention plus landed on his actual stack, not a one-off lookup. This is the foundational brick Ultron will cite when it audits Alt. Ego auth.

## Answer
The "JWT vs server-side session" framing is partly a false choice on his stack: **Supabase Auth is JWT-based and you don't get to swap it for opaque server sessions** [1][2]. What you actually control is the three real levers — (1) **access-token expiry** (default 1h), (2) **refresh-token rotation** (single-use, revocable), and (3) **where the tokens live** (httpOnly cookies vs localStorage). The load-bearing facts: a Supabase access-token JWT **cannot be revoked before it expires** [1][5] — that's the inherent cost of stateless tokens. The refresh token *can* be revoked (sign-out deletes the session row) [1]. And tokens **must** live in httpOnly cookies, not localStorage, because OWASP is explicit that anything in web storage is readable by any XSS [3][4]. On `@supabase/ssr` in Next.js, cookies are the default and correct path [2]. Verdict: keep the JWT model, set expiry to 1h (don't go below 5 min) [1], rely on refresh rotation for revocation, and store tokens in httpOnly cookies via `@supabase/ssr` — never localStorage.

## How it works

**The two models, mechanically:**

- **Server-side (stateful) sessions:** the server stores session state (in Postgres/Redis), hands the client an opaque random ID in a cookie. Every request, the server looks up the ID. **Revocation is trivial** — delete the row, the next lookup fails. Cost: a datastore read per request, and you must share that store across all app instances.
- **JWT (stateless) sessions:** the server signs a token containing the claims (user id, role, expiry). The client sends it back; the server **verifies the signature** and trusts the claims without a lookup. No per-request DB hit. Cost: **you cannot un-issue a signed token** — it's valid until `exp`. OWASP states this plainly: stateless JWTs "cannot be revoked before expiration" [5].

**How Supabase resolves the revocation problem** — it splits the difference with two tokens [1]:
- **Access token** = short-lived JWT, default **1 hour** [1]. Used on every request. Supabase explicitly recommends against expiry below 5 minutes (clock skew, server load) [1]. This token is the un-revocable part — if it leaks, it's valid until it expires.
- **Refresh token** = a unique opaque string that **never expires but is single-use** [1]. You exchange it once for a new access+refresh pair ("refreshing the session"). There's a ~10-second reuse grace window for SSR/network-retry races [1]. The refresh token is the *stateful* part — sign-out deletes the `auth.sessions` row, and a refresh against a deleted session fails [1]. This is your revocation lever.

So the effective security model is: **a stolen access token is exploitable for at most ~1 hour; a stolen refresh token is exploitable until you revoke the session OR until rotation detects reuse.** Refresh-token rotation is exactly what RFC 9700 (the OAuth 2.0 Security BCP) mandates: refresh tokens for public clients "MUST be sender-constrained or use refresh token rotation," and the AS should detect reuse of an already-used token [6]. Supabase's single-use refresh model is this pattern.

**The asymmetric-key shift (recent, load-bearing for 2026):** Until 2025 Supabase signed JWTs with a shared **symmetric** secret (HS256), which meant only the Auth server could verify a token — you had to call `supabase.auth.getUser()` over the network to validate [7]. As of the JWT Signing Keys rollout, **new projects default to asymmetric keys (RS256/ECC/Ed25519) starting Oct 1, 2025** [7][8]. The public key is published at `/.well-known/jwks.json`, so you can verify the JWT signature **locally** with the Web Crypto API — no Auth-server round-trip [7][8]. In the Next.js SSR docs this is why `getClaims()` is now "safe to trust": it verifies the signature against the published public keys every request [2]. This is a real performance + resilience win, but **it doesn't change revocation** — local verification still can't see that a session was deleted mid-token-life.

**Storage — the part most people get wrong:**
- **localStorage / sessionStorage**: OWASP is unambiguous — "Do not store session identifiers in local storage as the data is always accessible by JavaScript" [4]. A single XSS reads *everything* in web storage and can also poison it [4]. The older JWT cheat sheet's "use sessionStorage" advice [3] is the weaker, dated guidance; the HTML5 cheat sheet [4] and the cookie-based SSR model are the current bar. Treat any "store the JWT in localStorage" tutorial as `scraped`-tier folklore.
- **httpOnly cookies**: an `HttpOnly; Secure; SameSite` cookie is **not readable by JavaScript**, so XSS can't exfiltrate it [4]. The cost is CSRF exposure (cookies auto-send), which `SameSite=Lax/Strict` plus standard CSRF defenses handle. This is what `@supabase/ssr` does: tokens go in a cookie named `sb-<project_ref>-auth-token`, set server-side, and Next.js middleware refreshes the token and re-writes the cookie on each pass [2].
- The token-sidejacking hardening OWASP describes (a random fingerprint in a hardened cookie, its hash embedded in the token) [3] is a defense-in-depth layer if you ever hand-roll JWT handling — not needed when you use `@supabase/ssr` correctly.

## How this applies to Kenneth's stack

**Alt. Ego (Next.js + Supabase) — the surface that matters most.** This is the decision he's actually making. Concretely:
- **Don't reinvent the auth model.** Use `@supabase/ssr`, store tokens in httpOnly cookies, never localStorage. If any Alt. Ego code path reads `supabase.auth` tokens from `localStorage` or hand-passes a JWT to the client, that's the XSS-exfiltration bug Ultron should flag on audit.
- **Set access-token expiry to 1h, leave it there.** Going shorter buys marginal revocation speed at real cost (clock skew, refresh storms) [1]; going longer widens the stolen-token window.
- **Know your revocation reality:** "log this user out everywhere / kill a compromised session" works on the *refresh* token (delete the session), but the *access* token stays valid up to its `exp`. If Alt. Ego ever needs hard, instant kill (e.g., ban a user mid-abuse, or a leaked-token incident), you need an app-side check — a `banned`/`session_revoked` flag checked in RLS or middleware — because the JWT alone won't honor it for up to an hour. **(inference)** This is the one place the stateless model genuinely bites a consumer app with moderation needs, which Alt. Ego has.
- **Use the asymmetric-key project default.** A project created after Oct 2025 verifies locally [7][8]; this keeps RSC/server-action/middleware auth fast and resilient. Verify Alt. Ego's project is on JWT signing keys, not the legacy shared secret.

**PropSignal AI (Auctus) — this brief directly answers the open P0.** Ultron's audit ([[2026-05-22-ultron-prop-signal-client-readiness]]) found the app runs every request as **service_role, bypassing RLS, with no app-level auth** [P0-1, P0-2]. The "real auth (Week 2-3)" fix on that punch-list **is exactly this brief's model**: stop using the service_role key in `db.py`, switch to the anon key + per-user JWTs so RLS actually applies, and let Supabase Auth issue the access/refresh pair. The storage question is moot for the Streamlit UI (server-rendered, no browser token), but the *concept* — per-user JWT scoped by RLS instead of an all-powerful service key — is the whole multi-tenancy fix. This brief is the reference for that work.

**JARVIS.** Mostly local/CLI, so no browser-session surface today. The transferable lesson: the agent dispatch and any future remote-trigger/webhook surface should treat bearer tokens as short-lived and never log them — the same "tokens cannot be un-issued, so minimize their lifetime and blast radius" discipline.

## How this connects to the wiki
- **Strengthens:** [[propsignal-ai]] — gives the concrete auth model behind Ultron's P0-1/P0-2 "real auth" fix (anon key + per-user JWT so RLS binds). The two briefs are now a matched pair: Ultron found the hole, Vision specifies the fill.
- **Strengthens:** [[alt-ego]] — adds the first security/architecture brick to a page that's currently all product-theory; auth is on Alt. Ego's critical path to beta.
- **Strengthens:** [[2026-05-22-ultron-prop-signal-client-readiness]] — directly answers the "Real auth (Week 2-3)" punch-list item with primary-sourced mechanics.
- **New page worth writing:** [[supabase-auth-model]] — concept hub: JWT access + rotating refresh, asymmetric signing keys, RLS-via-JWT. Will be cited by every future Alt. Ego/PropSignal auth audit.
- **New page worth writing:** [[token-storage]] — concept: httpOnly cookie vs web storage, the XSS/CSRF tradeoff, why localStorage-for-tokens is folklore. Stack-agnostic, reusable.
- **New page worth writing:** [[jwt-vs-sessions]] — the stateless/stateful revocation tradeoff as a standalone CS/security concept.
- **New entity worth writing:** [[supabase]] — currently referenced in tags across multiple pages but has no entity page; it's the backend for both ventures and deserves a hub.

## Where we're uncertain
- **Version/date caveat:** asymmetric-key-by-default is **new projects after Oct 1, 2025** [7][8]. A Supabase project created earlier may still be on the legacy HS256 shared secret unless migrated — verify Alt. Ego's project directly before assuming local verification works.
- The OWASP **JWT cheat sheet's "use sessionStorage"** advice [3] conflicts with the **HTML5 cheat sheet's "don't store session IDs in web storage, use httpOnly cookies"** [4]. I'm treating the cookie guidance as correct and current; the sessionStorage line is the older/weaker stance for SPAs that can't use cookies. Flagging the disagreement explicitly.
- I did **not** read the `@supabase/ssr` source to confirm the `HttpOnly` flag is set by default — the Next.js docs imply server-side cookie handling but don't state the flag verbatim [2]. **(needs primary source — read the package source or inspect Set-Cookie headers on Alt. Ego.)**
- The ~10-second refresh-reuse grace window [1] is a documented convenience; I have not verified whether it widens any practical replay window beyond what RFC 9700 rotation tolerates.

## If Kenneth wants to push further
1. **Hard-revocation pattern for Alt. Ego:** a focused dossier on implementing instant session-kill on a stateless JWT stack — a `revoked_at`/`banned` column checked in an RLS policy or middleware, the cost (re-introduces a per-request lookup), and when it's worth it for a consumer app with moderation. This is the one genuine gap in the Supabase model for his use case.
2. **CSRF on the cookie model:** since httpOnly cookies trade XSS-exfiltration risk for CSRF risk, a pulse on what `SameSite=Lax` does and doesn't cover for Next.js server actions, and whether Alt. Ego needs explicit CSRF tokens on top.

## Sources

Accessed 2026-05-26. Tiers: **primary** (spec/RFC/source/official docs/CVE/paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (SO/blog/marketing/Wikipedia).

1. **Supabase Docs — Sessions.** https://supabase.com/docs/guides/auth/sessions — JWT-based model, 1h default access-token expiry, single-use refresh tokens, no pre-expiration access-token revocation, sign-out deletes session. Tier: **primary**.
2. **Supabase Docs — Server-Side Auth for Next.js.** https://supabase.com/docs/guides/auth/server-side/nextjs — `@supabase/ssr` stores tokens in cookies (`sb-<ref>-auth-token`), middleware refreshes, `getClaims()` verifies signature locally. Tier: **primary**.
3. **OWASP — JSON Web Token Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_for_Java_Cheat_Sheet.html — JWTs can't be revoked before expiry; denylist for revocation; token-sidejacking fingerprint; the (dated) sessionStorage advice. Tier: **primary**.
4. **OWASP — HTML5 Security Cheat Sheet (Web Storage).** https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html — "Do not store session identifiers in local storage"; web storage is XSS-readable and poisonable; use httpOnly cookies. Tier: **primary**.
5. **OWASP — JWT weaknesses** (same cheat sheet as [3]) — explicit "tokens cannot be revoked before expiration" enumeration. Tier: **primary**.
6. **RFC 9700 — OAuth 2.0 Security Best Current Practice.** https://datatracker.ietf.org/doc/html/rfc9700 — refresh tokens for public clients MUST be sender-constrained or rotated; detect reuse (§4.14). Tier: **primary**.
7. **Supabase Blog — Introducing JWT Signing Keys.** https://supabase.com/blog/jwt-signing-keys — symmetric-secret model forced `getUser()` round-trips; asymmetric keys enable local verification via JWKS; revocation/rotation via published public keys. Tier: **primary** (vendor engineering blog, official).
8. **Supabase Docs — JWT Signing Keys.** https://supabase.com/docs/guides/auth/signing-keys — asymmetric (RS256/ECC/Ed25519) opt-in now, default for new projects from Oct 1, 2025. Tier: **primary**.

### Triangulation notes
- **"You cannot revoke a JWT access token before it expires"**: triangulated across Supabase Sessions docs [1], OWASP JWT cheat sheet [5], and the implicit logic of local verification in [2][7]. All converge — the only mitigations are short expiry or an app-side denylist/flag. No source disagrees.
- **"Store tokens in httpOnly cookies, not localStorage"**: OWASP HTML5 cheat sheet [4] (strong, current) and the `@supabase/ssr` cookie default [2] converge. The older OWASP JWT cheat sheet's sessionStorage line [3] is the lone dissent and is the weaker/dated guidance — noted in Uncertainty.
- **"Refresh-token rotation is the standard revocation lever"**: Supabase single-use refresh model [1] aligns directly with RFC 9700 §4.14's rotation-or-sender-constraint mandate [6]. Spec and implementation agree.
