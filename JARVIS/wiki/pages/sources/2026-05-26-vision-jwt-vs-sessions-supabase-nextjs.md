---
title: Vision — JWT vs server-side sessions for Next.js + Supabase auth
type: source
created: 2026-05-26
last_updated: 2026-05-26
sources: []
raw: raw/agents/vision/2026-05-26-jwt-vs-sessions-supabase-nextjs.md
source_id: 2026-05-26-vision-jwt-vs-sessions-supabase-nextjs
author: vision (security + coding learning agent)
published: 2026-05-26
tags: [alt-ego, auctus, supabase, security, auth, jwt, secure-coding]
status: mature
---

# Vision — JWT vs server-side sessions (Supabase + Next.js)

Concept-mode brief shaping the auth tradeoff space for Alt. Ego and PropSignal. The matched pair to the RLS brief: Ultron found the auth hole, Vision specifies the fill.

## Key claims

- **load-bearing** — **The "JWT vs server-session" framing is a false choice on this stack: Supabase Auth is JWT-based and you can't swap it for opaque server sessions.** What you control: (1) access-token expiry (default 1h), (2) refresh-token rotation (single-use, revocable), (3) token storage.
- **load-bearing** — **A Supabase access-token JWT cannot be revoked before it expires** (OWASP + Supabase docs converge). The refresh token *is* revocable (sign-out deletes the `auth.sessions` row). Refresh rotation is the revocation lever — exactly RFC 9700's mandate.
- **load-bearing** — **Store tokens in httpOnly cookies, never localStorage.** OWASP: anything in web storage is readable by any XSS. `@supabase/ssr` does this correctly by default (`sb-<ref>-auth-token` cookie, middleware-refreshed). "Store the JWT in localStorage" is dated folklore.
- **Asymmetric signing keys (new, 2026-relevant):** new Supabase projects default to RS256/ECC/Ed25519 from Oct 1, 2025 — JWTs verify locally via published JWKS, no Auth-server round-trip. Doesn't change revocation.
- **(inference)** The stateless model's one genuine bite for Alt. Ego: instant "ban a user mid-abuse" needs an app-side `banned`/`revoked` flag checked in RLS/middleware, because the access token stays valid up to ~1h regardless. Alt. Ego has moderation needs, so this matters.

## How this applies to Kenneth's stack

- **Alt. Ego:** use `@supabase/ssr`, httpOnly cookies, 1h expiry, asymmetric keys; add an app-side revocation flag for moderation. Any `localStorage` token read is the XSS-exfil bug Ultron should flag.
- **PropSignal:** this *is* the "real auth (Week 2-3)" punch-list fix — drop `service_role` in `db.py`, use anon key + per-user JWT so RLS binds.

## Connections

- [[alt-ego]] — first security/architecture brick on a product-theory-heavy page (entity)
- [[supabase]] — the backend (entity)
- [[supabase-auth-model]] — the concept hub this anchors
- [[propsignal-ai]] — specifies the auth model behind Ultron's P0-1/P0-2 fix
- [[2026-05-22-ultron-prop-signal-client-readiness]] — answers its "real auth" item with primary-sourced mechanics
- [[2026-05-25-vision-supabase-row-level-security]] — sibling brief (RLS binds to the per-user JWT this specifies)
- [[token-storage]] · [[jwt-vs-sessions]] — concept pages worth writing (dangling)
- [[vision]] — agent of origin

## Uncertainty flagged by the agent

- Asymmetric-key-by-default is only **new projects after Oct 1, 2025** — verify Alt. Ego's project isn't on the legacy HS256 secret.
- Did not confirm `@supabase/ssr` sets `HttpOnly` verbatim from source — **(needs primary source: inspect Set-Cookie on Alt. Ego)**.
