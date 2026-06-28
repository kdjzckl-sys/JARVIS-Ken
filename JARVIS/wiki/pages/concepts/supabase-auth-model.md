---
title: Supabase Auth model (JWT access + rotating refresh)
type: concept
created: 2026-05-26
last_updated: 2026-06-27
sources: [2026-05-26-vision-jwt-vs-sessions-supabase-nextjs, 2026-06-27-chai-agentic-discovery-of-cryptographic-misuse-vulnerabiliti]
tags: [supabase, security, auth, jwt, sessions]
status: stub
---

# Supabase Auth model

How Supabase resolves the stateless-vs-stateful auth tradeoff — the reference for every future Alt. Ego / PropSignal auth audit.

- **JWT-based by design** — you don't swap it for opaque server sessions. Three levers: access-token expiry, refresh-token rotation, token storage.
- **Access token**: short-lived JWT (default 1h), **cannot be revoked before expiry**. Don't go below 5 min.
- **Refresh token**: single-use, never-expires, **revocable** (sign-out deletes the `auth.sessions` row). Rotation = the revocation lever, per RFC 9700.
- **Storage**: httpOnly cookies via `@supabase/ssr`, never localStorage (XSS-readable). See [[token-storage]].
- **Asymmetric signing keys** (new projects from Oct 1, 2025): RS256/ECC/Ed25519, verified locally via JWKS — no Auth-server round-trip.
- **Hard-revocation gap**: instant ban needs an app-side `banned`/`revoked` flag in RLS/middleware — the access token alone stays valid up to ~1h. Matters for [[alt-ego]]'s moderation needs.

## JWT as a cryptographic misuse target

Chai (arXiv:2606.26933) names JWT as one of three protocol classes evaluated for library-level cryptographic misuse (alongside X.509 and SAML). Misuse vulnerabilities in JWT libraries propagate to all downstream consumers — including Supabase Auth users. This does not imply Supabase's JWT implementation is vulnerable, but it does mean the JWT library dependency chain warrants monitoring as Chai-class tooling matures. (2026-06-27-chai-agentic-discovery-of-cryptographic-misuse-vulnerabiliti — one source, abstract only)

## Connections

- [[supabase]] — the platform (entity)
- [[alt-ego]] — the app making this auth decision (entity)
- [[supabase-rls]] — RLS binds to the per-user JWT this issues
- [[cryptographic-misuse]] — JWT is a named misuse target class in Chai
- [[jwt-vs-sessions]] · [[token-storage]] — generalized concept pages worth writing (dangling)
- [[2026-05-26-vision-jwt-vs-sessions-supabase-nextjs]] — source (Supabase JWT internals)
- [[2026-06-27-chai-agentic-discovery-of-cryptographic-misuse-vulnerabiliti]] — source (JWT as cryptographic misuse target)
