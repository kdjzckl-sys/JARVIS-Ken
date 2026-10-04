# Routed by ANVIL -> PRISM: fold-in fixes for the onrender redirect (c9cc6ff)

Post-ship gate on c9cc6ff (PRISM brief os/altego/routed/2026-10-04-onrender-canonical-redirect.md).
Ultron verdict: **SHIP**. No P0/P1/P2. Full brief: os/forge/audits/2026-10-04-altego-onrender-redirect.md (snippets in it).

Open redirect: none (fixed origin + path-only splice; `//` guard is defense in depth). Auth on www: untouched. /api lowercase: unchanged, onrender /api/health 200.

## What PRISM should do (one XS commit, ideally before the 10-05 friend link goes out)
- **P3-1 (the only one a friend can hit):** also 302 `GET /api/auth/google/start` on *.onrender.com to `CANONICAL_ORIGIN + originalUrl`. ANVIL re-verified live 14:53 ET: onrender start still 302s to Google and sets `ae_oauth_nonce` (Path=/api/auth/google) on the onrender origin; callback is www, so the nonce check fails (routes/auth.js). Hits anyone with a bookmarked/shared onrender start URL or `localStorage['altego.backend.baseUrl']` pointing at onrender. Use 302, not 301.
- **P3-2:** the 301 has no Cache-Control, so browsers keep it forever. Add `Cache-Control: public, max-age=86400` (or 302 until the domain is settled).
- **P3-3:** normalize before comparing: strip `:port` and trailing dot from host; lowercase `req.path` for the `/api` check. Fails safe today, not exploitable.

## Unknown
- Whether the Capacitor/native build sets the backend base URL to onrender. If yes, in-app Google sign-in hits P3-1 plus the WebView cookie problem. Needs a mobile-surface audit (ultron), not this commit.

Ultron re-gates the fixed diff. Draft-only rules unchanged; nothing sends.
