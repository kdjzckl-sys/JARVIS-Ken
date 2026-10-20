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

## P2-2: /api/market failure backoff (commit 138d160)

**Files:** `app/api/market/route.ts`, `lib/engine/quote.ts`, `test/market-route.test.ts`.

**What changed**
- `lib/engine/quote.ts`: new `export const FAIL_BACKOFF_MS = 15_000`, beside `CACHE_TTL_MS` and `DEGRADED_MAX_AGE_MS`. It lives there and not in the route because a Next App Router route module may only export route fields; any other export fails the Vercel build's type step.
- `route.ts`: module-scoped `failed = new Map<string, { until; reason }>()`. It's checked after the fresh-cache check and before the fetch. Inside the window: if the cached payload is younger than `DEGRADED_MAX_AGE_MS`, serve a degraded 200 (`X-Quote-Cache: degraded`, `edgeNever`, `degraded.reason` = the failure reason); otherwise return a 502 `{ error: reason, noFallback: true }` with `edgeNever`. No fetch either way.
- Catch sets `failed.set(symbol, { until: Date.now() + FAIL_BACKOFF_MS, reason })`. One deviation from the audit snippet: the window is timed from the failure (`Date.now()`), not the request start (`nowMs`). An upstream timeout takes 6 s, and the request-start clock would cut the backoff to about 9 s.
- Success path: `failed.delete(symbol)` after `remember`.
- The map is keyed only by the symbol returned from `parseMarketRequest`, so it's written only after the allowlist check. Bounded at 6.
- Doc comment, "Caching, two layers": the 5 s edge bound now says "while upstream is healthy," and a new paragraph gives the failure-case bound. That's at most 1 upstream call per instrument per 15 s per warm instance; a cold instance makes its own first call; a success clears the backoff.
- Edge headers are unchanged. Every backoff response uses the existing `edgeNever`.

**New tests (22 in the file now, up from 16; 6 new, in `GET /api/market failure backoff`)**
1. Two requests inside 15 s after a mocked 429 (14 s apart, nothing cached): `fetch` called exactly once. Both are 502, the second body is exactly `{ error: 'upstream 429', noFallback: true }`, and `Vercel-CDN-Cache-Control: no-store` plus browser `no-store` are set. **This is the brief's required test.**
2. Inside the backoff with a cached payload: degraded 200 with no extra fetch, `X-Quote-Cache: degraded`, edge `no-store`, `degraded.reason === 'upstream 429'`, and `servedAgeSec` equal to the true age (10 s).
3. Inside the backoff with a cached payload older than `DEGRADED_MAX_AGE_MS`: 502, no fetch.
4. Per symbol: a 429-ing SPY doesn't block AAPL (AAPL 200, 2 fetches total).
5. After 15 s it retries upstream (200 `miss`), and the normal TTL path resumes afterward (the next miss past 4 s fetches again). Stated honestly in the test: with per-symbol in-flight coalescing, a success can only land after the backoff has expired, so `failed.delete` is hygiene and this test can't tell it apart from expiry.
6. Allowlist-refused requests (`MSFT`, `aapl`) never fetch, even while upstream would 429.

**Can these tests fail?** Yes. With the backoff guard replaced by `if (false)`, tests 1-3 went red (3 of 22). Restored after. Tests 4-6 are regression guards: they pass with or without the guard, by design.

**Gates:** `market-route.test.ts` 22/22. tsc `--noEmit` EXIT 0 after deleting `tsconfig.tsbuildinfo`.

## P2-3: next 15.5.28 + postcss 8.5.29 (commit f39bef2)

**Files:** `package.json`, `package-lock.json` only.

**What changed**
- `next` 15.5.19 → **15.5.28** (exact). Published 2026-10-14.
- `postcss` devDep 8.4.49 → **8.5.29** (exact). The current release is 8.5.31, published 2026-10-18 (2 days old). All four postcss advisories are fixed above 8.5.22, so 8.5.29 (2026-10-05) clears them and is the newest 8.5.x more than two weeks old. If ultron prefers the absolute latest, it's a one-line change.
- Lockfile movement (13 entries, 53+/53-): next, @next/env and @next/swc-* to 15.5.28; postcss 8.5.29; its deps nanoid 3.3.18 → 3.3.20 and source-map-js 1.2.1 → 1.2.2. **No packages added or removed.** All 13 changed `resolved` URLs are registry.npmjs.org, each with a sha512 `integrity`.
- Full `npm install`, not lockfile-only. Free disk was 1.58 GB at the time, so the installed tree is the real 15.5.28 and tsc/vitest ran against it. npm's allowScripts gate skipped install scripts for esbuild and sharp; both were already installed from before, and the tests don't exercise either native path.

**npm audit --omit=dev:** before, next critical (12 advisories) plus postcss, sharp and source-map-js. After, **3 (0 critical, 2 high, 1 moderate):**
- `next/node_modules/postcss@8.4.31` (high; next also shows moderate *only* through this). next pins its own postcss exactly, and the only fix is next 16 (a major). It's build-time CSS processing, not reachable at runtime, consistent with ultron's P2-3 reachability read.
- `sharp@0.34.5` (high). Optional dep of next, image-optimizer only. No `next/image`, no `images` config, and Vercel serves `/_next/image` itself. next 15.5.28 accepts `^0.35.5`, so `npm audit fix` would move it lockfile-only. **Left alone:** the brief allows no dependency changes beyond next and postcss. Flagged for ultron/Kenneth.

**Gates (against the installed 15.5.28)**
- tsc `--noEmit`: **EXIT 0** after deleting `tsconfig.tsbuildinfo`. False-green probe: a temporary `lib/__tsc_probe.ts` with a string assigned to a number made tsc exit 2 (TS2322). Probe deleted, tsbuildinfo deleted again.
- vitest: **17 files, 383 passed** (369 baseline + 8 rates + 6 market). The NextRequest bare-`?` residual test still passes on 15.5.28, so the normalization is unchanged.

## Summary

| Commit | Finding | Files |
|---|---|---|
| 0f8dbb2 | P2-1 rates canonical URL + 60 s all-failed memo | app/api/rates/route.ts, test/rates-route.test.ts |
| 138d160 | P2-2 market 15 s per-symbol failure backoff | app/api/market/route.ts, lib/engine/quote.ts, test/market-route.test.ts |
| f39bef2 | P2-3 next 15.5.28, postcss 8.5.29 | package.json, package-lock.json |

All three are on `deploy/vercel-public`, local only. Not pushed, not deployed, Vercel not touched. No next build, no dev server.

**Open, for ultron's re-gate**
1. **A bare `?` on /api/rates is served, not 400'd, in production** (P2-1 section). NextRequest drops the empty query. It's one fixed extra CDN key, not a cache-bust. Live check: `curl -sI <prod>/api/rates?` twice, and expect HIT on the second.
2. **sharp 0.34.5 is still in the lockfile** (high, unreachable). Fixing it is a lockfile-only `npm audit fix`, outside this brief's dependency allowance.
3. **next's nested postcss 8.4.31** (high, build-time only). Only next 16 fixes it.
4. **The P2-2 bound is per warm instance.** The backoff lives in process memory, so N cold or warm instances can each make one call per symbol per 15 s. That's the same caveat as the existing cache, and it's stated in the doc comment.
5. **Not verified:** a rendered build on 15.5.28 (no `next build`, per the RAM constraint). Vercel's build will be the first full compile on the new version.
6. **Deviation from the audit snippet:** the backoff is timed from the failure, not the request start (see P2-2).
7. **Dev-only advisories** (vitest, vite, esbuild, tinypool, tailwind chain) are untouched and outside this brief.
