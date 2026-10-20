# Trading Floor: public Vercel deploy (build brief for stark)

- **Asked by:** Kenneth, 2026-10-20, via OUTCRY (os/career/routed/2026-10-20-trading-floor-vercel.md): "put the trading game on Vercel" so traders can open it and send feedback.
- **Repo:** `C:\Users\lionelke\Downloads\trading-floor`. Ship base = f05cc5d (`derivatives-desks` and `ui-redo` both point at it). Make a new branch `deploy/vercel-public` off f05cc5d and work there only. Don't touch the other branches. Don't push; ANVIL pushes after the gate.
- **Target:** a Vercel production deployment on personal account kdjzckl-sys, public with no login. ANVIL deploys it from a `git archive` of the gated commit, so only committed files ship.
- **Box is tight:** about 400 MB free RAM, 1.8 GB free on C:. Do NOT run `next build` locally (Vercel builds it). Do NOT start a dev server. Run `npx tsc --noEmit --incremental false` and `npx vitest run`, each time-boxed (240 s). Call everything by absolute path or `git -C`; never `cd` (it breaks the repo hooks).

## Changes (all in one commit, or a few small ones)

### 1. `/api/market` stops being an open relay
Today it proxies any 12-char symbol to Yahoo, with `no-store` everywhere. On the public internet every request is a function invocation and, past the per-instance cache, an upstream Yahoo call.
- **Allowlist:** accept only symbols listed in `data/instruments.json` (import the JSON; don't hard-code a list). The symbol must equal an allowlisted value EXACTLY (canonical uppercase). Anything else, including a lowercase variant, gets 400 `{error, noFallback:true}` before any fetch. Reject any query param other than `symbol` with 400 too. The CDN cache key includes the full query string, so a stray param is a cache-buster that would otherwise reach upstream.
- **Edge cache:** add `CDN-Cache-Control: public, max-age=5` (or `Vercel-CDN-Cache-Control`; pick the one Vercel documents for Next 15 route handlers and say which) on 200 responses only, and keep the browser-facing `Cache-Control: no-store`. Never cache a 502 or a `degraded` response at the edge. That bounds upstream load at about 6 symbols per 5 s per region, whatever the traffic. `priceAgeSec` can then be up to ~5 s old in a CDN copy. Note that in the route's doc comment; freshness is date-based, so it doesn't flip.
- **UA:** keep the existing one. Yahoo may 429 datacenter IPs; the existing 502/degraded path already handles that honestly.
- Update the comment that calls this a "single-box practice tool" to describe the public reality: in-process Map per serverless instance, the allowlist + edge cache as the real bound.
- Unit-test the allowlist and query-param rejection (exact match, lowercase rejected, unknown symbol rejected, extra param rejected, no fetch called on reject; mock `fetch`).

### 2. `/api/rates`
It has no user input and fixed upstreams (NY Fed, FRED, public data). Add the same edge cache with `max-age=600` on fully-live and partially-degraded 200s; when all three legs fail, use a short edge TTL (60 s) so recovery is quick.

### 3. Feedback path a stranger can use
- A visible **Feedback** link in the lobby header and on the debrief screen: `mailto:kenneth.lionel@student.shu.edu?subject=Trading%20Floor%20feedback&body=...`. Prefill the body with 3 short prompts (what you traded / what felt wrong or unrealistic / would you use it again) plus, from the debrief, the scenario name, mode and seed so a report is reproducible. No form backend, no third-party service, nothing auto-sends.
- Plain wording. No marketing copy.

### 4. Honesty copy check
`app/page.tsx` ~1038 says "Live is off: the quote proxy could not reach upstream... Replay and simulated do not need it." Replay DOES need it (`canReplay` reads `quote.bars` from `/api/market`). Fix the copy so it is true: when the proxy fails, only Simulated is available. Don't change the mode logic.

### 5. Response headers (small)
In `next.config.mjs` `headers()`: `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, `X-Frame-Options: DENY` (or CSP `frame-ancestors 'none'`), `Permissions-Policy` denying camera/mic/geolocation. Don't write a full CSP. Fonts load via next/font at build time, so nothing external is needed at runtime, but don't break hydration.

## Out of scope
No bundled 1-min bar files. Redistributing Yahoo intraday bars in a public bundle is a terms question for Kenneth, not a build default. No analytics, no auth, no database, no new runtime dependency.

## Report back (write it to os/forge/ventures/trading-floor/2026-10-20-stark-vercel-report.md as you go, incrementally)
Branch + commit SHA(s), files changed, tsc result, vitest count (was 310), the exact header names used, and anything you could not do. Do NOT self-certify security: ultron gates this before it goes public.
