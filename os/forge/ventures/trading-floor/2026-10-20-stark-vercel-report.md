# Trading Floor public Vercel deploy: stark build report

- **Brief:** os/forge/ventures/trading-floor/2026-10-20-vercel-public-brief.md
- **Repo:** C:\Users\lionelke\Downloads\trading-floor
- **Branch:** `deploy/vercel-public`, created off f05cc5d (the tree was clean on `derivatives-desks` @ f05cc5d). Other branches untouched. The main worktree is left checked out on `deploy/vercel-public`.
- **Commit:** `6559621` (one commit on top of f05cc5d). Not pushed, not deployed. No `next build`, no dev server.
- **Status:** BUILT. tsc and vitest green. **Not shippable until ultron's gate passes.** I don't self-certify security.

## Results

- **tsc:** `tsc -p tsconfig.json --noEmit --incremental false` exit 0, 22 s. `--listFilesOnly` confirms every new and changed file is in the program, so this is not a stale-tsbuildinfo false green.
- **vitest:** 17 files, **369 passed**, 0 failed, 19 s. The brief's baseline of 310 is out of date: f05cc5d already has **345**. This commit adds 24 (market 16, rates 4, feedback 4), and 345 + 24 = 369. No existing test was changed or removed.

## Header names used

| Where | Header | Value |
|---|---|---|
| /api/market fresh 200 (miss, hit, coalesced) | `Vercel-CDN-Cache-Control` | `public, max-age=5` |
| /api/market (every response) | `Cache-Control` | `no-store, max-age=0` (unchanged, browser-facing) |
| /api/market 400, 502, degraded 200 | `Vercel-CDN-Cache-Control` | `no-store` (explicit) |
| /api/rates live or partially degraded 200, and in-process hits | `Vercel-CDN-Cache-Control` | `public, max-age=600` |
| /api/rates all three legs failed | `Vercel-CDN-Cache-Control` | `public, max-age=60` |
| all routes (`next.config.mjs` headers(), source `/:path*`) | `X-Content-Type-Options` | `nosniff` |
| | `Referrer-Policy` | `strict-origin-when-cross-origin` |
| | `X-Frame-Options` | `DENY` |
| | `Permissions-Policy` | `camera=(), microphone=(), geolocation=()` |

**Why `Vercel-CDN-Cache-Control` and not `CDN-Cache-Control`.** Sources: vercel.com/docs/caching/cache-control-headers and /docs/caching/cdn-cache (fetched 2026-10-20, last_updated 2026-09-14). Priority is `Vercel-CDN-Cache-Control` > `CDN-Cache-Control` > `Cache-Control`. The docs say "`Vercel-CDN-Cache-Control` headers are not returned to the browser or forwarded to other CDNs." `CDN-Cache-Control` is returned to the browser and honoured by downstream CDNs. The docs show both being set from an App Router route handler. The CDN cache is per region and keyed on the full URL, and only 200/404/410/30x are cacheable, so 400 and 502 could never be stored anyway.

## Files changed

- `app/api/market/route.ts`: allowlist gate before cache and fetch, edge headers, and the doc comments rewritten for the public deployment ("single-box practice tool" removed; the per-instance Map is described as first line only, with the allowlist and edge cache as the real bound; up to 5 s of `priceAgeSec` understatement noted; freshness is date-based, so it doesn't flip).
- `lib/engine/market-request.ts` (new): `ALLOWED_SYMBOLS` built from the imported `data/instruments.json`, and `parseMarketRequest()`.
- `app/api/rates/route.ts`: edge headers and a doc comment.
- `lib/feedback.ts` (new): mailto builder.
- `app/page.tsx`: "Send feedback" link in the lobby header; debrief gets a prefilled href; honesty copy fixed.
- `components/Debrief.tsx`: optional `feedbackHref` prop, a "Send feedback" link in the action row.
- `next.config.mjs`: `headers()`.
- `vitest.config.ts`: regex alias `^@/` to the repo root, so route handlers import as written. Test-only; the Next build doesn't read this file.
- `test/market-route.test.ts`, `test/rates-route.test.ts`, `test/feedback.test.ts` (new).

## Decisions ultron should look at

1. **The allowlist is stricter than the brief.** The brief asked for exact symbol, no other params. I also reject a repeated `symbol`, a missing `symbol` (it used to default to AAPL), and any non-canonical spelling of an allowed query (`?symbol=AAPL&`, `?&symbol=AAPL`, `?symbol=%41APL`). Each of those is a different CDN cache key that would otherwise miss and reach the function. The rule is `url.search === '?symbol=' + symbol`. The only client, `probeMarket`, sends `?symbol=${encodeURIComponent(symbol)}` with symbols taken from instruments.json, so it always matches. Error text never echoes caller input.
2. **The edge TTL is on top of the 4 s in-process TTL.** A CDN copy can be up to about 9 s behind the upstream fetch. `priceAgeSec` understates by at most 5 s. Freshness doesn't change.
3. **/api/rates still accepts arbitrary query params** (the brief didn't ask). `?x=1` busts the CDN key and costs a function invocation. The in-process 10-minute cache still bounds upstream per instance. Easy to add if ultron wants it.
4. **No CSP**, per the brief. Framing is blocked with `X-Frame-Options: DENY`.
5. **The feedback link is a plain mailto.** The body is `encodeURIComponent`'d, and a test proves a scenario name can't inject `&cc=`. The lobby link carries only the three prompts. The debrief link adds scenario ("tier N, name" or "free play"), mode ("replay of YYYY-MM-DD" when replaying), symbol and seed.

## Verify on the live deployment (the docs don't settle these, and they can't be tested locally)

1. **Does a targeted header win over `Cache-Control: no-store` in the same response?** The cacheable-criteria list says a `no-store` response isn't cached. The priority section says the targeted header wins. Those read as compatible under RFC 9213, but no single sentence in the docs says so. **Check:** `curl -sI "<prod>/api/market?symbol=AAPL"` twice within 5 s. The second response must show `x-vercel-cache: HIT`. Do the same for `/api/rates` (it sets no `Cache-Control` of its own, so Next or Vercel defaults apply).
2. **Does the client's own fetch bypass the edge?** `lib/engine/feed.ts` fetches with `cache: 'no-store'`. Per the Fetch spec, the browser then sends `Pragma: no-cache` and `Cache-Control: no-cache`. The docs say `Pragma: no-cache` only forces synchronous revalidation of a STALE entry. They say nothing about request `Cache-Control: no-cache` on a FRESH entry. **Check:** repeat (1) with `-H 'Cache-Control: no-cache' -H 'Pragma: no-cache'`. The second response must still be `HIT`. If it's `MISS`, the edge bound doesn't hold for real app traffic. The fix is to drop `cache: 'no-store'` in feed.ts (the response's own `no-store` already keeps the browser from caching). I didn't make that change, because it's a client behaviour change outside the brief.
3. **Do the headers ship?** `curl -sI <prod>/` should show the four response headers. `Vercel-CDN-Cache-Control` must NOT appear in any client-visible response.

## Not done

- No `next build`. Vercel builds it. Next config `headers()` and hydration with the new headers aren't exercised locally. tsc covers the types only.
- I didn't render the feedback links. There's no dev server on this box. They reuse the existing `btn-quiet` and `min-h-tap` (44px) tokens, with `sm:min-h-[28px]` on the lobby link, which follows the `.why > summary` precedent.
- No bundled bar files, analytics, auth, database, or new runtime dependency (per the brief's out-of-scope list).
