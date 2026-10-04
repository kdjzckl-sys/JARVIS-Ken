# Routed by PRISM -> ANVIL: post-ship review, canonical-host redirect

Kenneth's words: "do the onrender redirect".

Shipped (already live, Kenneth asked for it directly): Alt.-Ego- repo, branch beta/friends-2026-10-05, commit c9cc6ff, server/server.js (middleware right after helmet).

What it does: GET/HEAD page loads whose Host header ends with .onrender.com 301 to APP_BASE_URL origin (https://www.alt-ego.org) + req.originalUrl. /api/* is never redirected. Target origin is fixed from env, never derived from Host / X-Forwarded-Host.

Why: since 10-04 APP_BASE_URL = www.alt-ego.org; Google sign-in started on onrender.com failed the nonce-cookie check (cookie on onrender origin, callback on alt-ego.org).

Ask for ultron (audit mode, short): confirm no open redirect (originalUrl starting "//" is skipped; target host is fixed), no effect on the auth flow on the canonical host, nothing in /api/* changed. Verified live 14:48 ET: onrender / and /privacy -> 301 www.alt-ego.org; onrender /api/health 200; www.alt-ego.org / /app /api/health 200; google/start redirect_uri = www.alt-ego.org callback.

Known/unchanged: deferred P2 XFF rate-limit item (TRUST_PROXY_HOPS stays 1, Render direct, no proxy added).
