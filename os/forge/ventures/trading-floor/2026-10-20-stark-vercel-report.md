# Trading Floor public Vercel deploy: stark build report

- **Brief:** os/forge/ventures/trading-floor/2026-10-20-vercel-public-brief.md
- **Repo:** C:\Users\lionelke\Downloads\trading-floor
- **Branch:** `deploy/vercel-public`, created off f05cc5d (working tree was clean on `derivatives-desks` @ f05cc5d). Other branches untouched. Nothing pushed, nothing deployed, no `next build`, no dev server.
- **Status:** IN PROGRESS

## Header choice (decided before writing code)

`Vercel-CDN-Cache-Control`, not `CDN-Cache-Control`. Source: vercel.com/docs/caching/cache-control-headers and /docs/caching/cdn-cache (fetched 2026-10-20, last_updated 2026-09-14):
- Priority: `Vercel-CDN-Cache-Control` > `CDN-Cache-Control` > `Cache-Control`.
- "`Vercel-CDN-Cache-Control` headers are not returned to the browser or forwarded to other CDNs." `CDN-Cache-Control` IS returned to the browser and honored by any downstream CDN. The Vercel-only header is the tighter fit: the browser keeps seeing only `Cache-Control: no-store`.
- Docs show it set directly from an App Router route handler `Response` (Next.js framework example).
- Cache is segmented by region; key includes the full URL (query string). Cacheable statuses are 200/404/410/30x only, so 400 and 502 are never stored regardless.

### Two things the docs do NOT settle (verify on the live deployment, ANVIL/ultron)
1. The "cacheable response criteria" list says a response with `no-store` in `Cache-Control` is not cached. The priority section says the targeted header wins when present. These read as compatible (RFC 9213 targeted fields override `Cache-Control` for the cache they target) but it is not stated in one sentence. **Check:** `curl -sI <prod>/api/market?symbol=AAPL` twice within 5 s; the second must show `x-vercel-cache: HIT`.
2. The app's own client fetches use `cache: 'no-store'`, which per the Fetch spec makes the browser send `Pragma: no-cache` + `Cache-Control: no-cache`. Docs say `Pragma: no-cache` only forces synchronous revalidation of a STALE entry; they say nothing about request `Cache-Control: no-cache` on a FRESH one. **Check:** repeat (1) with `-H 'Cache-Control: no-cache' -H 'Pragma: no-cache'`; the second must still be `HIT`. If it is `MISS`, the edge bound does not hold for real app traffic and the fix is to drop `cache: 'no-store'` from lib/engine/feed.ts (browser caching is already prevented by the response's `no-store`).
