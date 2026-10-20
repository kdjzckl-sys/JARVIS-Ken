# Trading Floor P2 fixes: stark report (2026-10-20)

- **Brief:** os/forge/ventures/trading-floor/2026-10-20-p2-fixes-brief.md
- **Findings:** os/forge/audits/2026-10-20-trading-floor-public-deploy.md P2-1, P2-2, P2-3
- **Repo:** C:/Users/lionelke/Downloads/trading-floor, branch deploy/vercel-public, starting head 6559621
- **Not done by design:** no push, no deploy, no Vercel, no next build, no dev server. Not self-certified; ultron re-gates the diff.

## Baseline (6559621)

- Resources at start: 3439 MB free RAM, 1.39 GB free on C: (better than the brief's 15:20 figure).
- `tsconfig.tsbuildinfo` was present; deleted before any tsc run.
- `npx vitest run`: 17 files, **369 passed**, 8.2 s.

## P2-1: /api/rates canonical URL + all-failed memo (commit 0f8dbb2)

**Files:** `app/api/rates/route.ts`, `test/rates-route.test.ts`.

**What changed**
- `GET(request: Request)`: if `request.url.includes('?')`, return 400 `{ error: 'no parameters are accepted' }` with `Vercel-CDN-Cache-Control: no-store`, before the in-process cache or any fetch.
- New module-scoped `failedCache` with `FAILED_TTL_MS = 60_000`. Set in the `failed.length === 3` branch; checked after the live cache; cleared (`null`) as soon as any leg comes back. Served with `edgeAllFailed` (60 s), never written into the 10-minute live cache.
- Route doc comment gains "One canonical URL" and "When every leg fails" sections.

**Finding the audit didn't have: a bare `?` does not reach the 400 in production.** Next passes a `NextRequest`, and `NextRequest.url` is `nextUrl.toString()`, which drops an empty query. Verified against the installed next 15.5.19: `new NextRequest('https://x/api/rates?').url === 'https://x/api/rates'`, while a plain `Request` keeps the `?`. So `?x=1` (the real cache-bust vector, unbounded) is refused, but `/api/rates?` is answered as canonical. That's one fixed extra CDN key, edge-cached for 10 minutes like the canonical one, and it can't be varied, so it's not amplification. I kept the audit's exact check and didn't reach for the raw `Request.prototype.url` getter: that depends on what URL the Vercel runtime constructs the request from, which I can't verify without a deploy. Ultron's call whether this needs more. Live check to settle it: `curl -sI <prod>/api/rates?` twice, and expect the second to be HIT.

**New tests (12 in the file now, up from 4; 8 new)**
- `canonical URL`, `?x=1` / `?` / `?=` (3 cases, plain Request): 400, string `error`, `fetch` never called, `Vercel-CDN-Cache-Control: no-store`.
- `canonical URL`, NextRequest with `?x=1`: 400 and no fetch. This is the request type production actually passes.
- `canonical URL`, documented residual: `NextRequest('…?').url` equals the bare URL, and the response is a 200 with the 600 s edge TTL. This pins the behavior so a Next upgrade that changes it fails loudly.
- `canonical URL`, the canonical URL is still served: 200, `source: 'live'`.
- `all-failed memo`, two all-failed calls 30 s apart: exactly 3 fetches in total (one round), second body is the snapshot with `degraded`, and edge 60 s.
- `all-failed memo`, after 61 s it polls again (6 fetches), and the recovery is served `live` with edge 600 s.
- Existing 4 tests updated to pass a `Request` (signature change only, same assertions).

**Can these tests fail?** Yes. With both guards replaced by `if (false)`, 5 of the 12 went red: the three 400 cases, the NextRequest 400, and the one-round memo. Restored after.

**Gates:** `rates-route.test.ts` 12/12. tsc `--noEmit` EXIT 0 after deleting `tsconfig.tsbuildinfo`.

