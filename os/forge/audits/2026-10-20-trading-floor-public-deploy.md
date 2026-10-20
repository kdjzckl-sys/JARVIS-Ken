---
agent: ultron
mode: audit
surface: other
date: 2026-10-20
scope: Trading Floor public surface at 6559621 (deploy/vercel-public), plus the git-archive + vercel deploy --prod method, for a public no-login Vercel production deploy on kdjzckl-sys
verdict: SHIP
p0_count: 0
p1_count: 0
p2_count: 4
p3_count: 5
vision_topics: 1
top_finding: No P0/P1. /api/market is no longer a relay or SSRF vector. The real residuals are cost/availability: /api/rates accepts any query string (each one is a CDN miss and a function call), and both proxies retry upstream on every request while upstream is failing.
---

# Trading Floor: public deploy gate (2026-10-20)

**Verdict: SHIP at 6559621.** Nothing here blocks a public, no-login deploy. Two
things must happen first, and neither is a code change: confirm the Vercel plan
(precondition A) and link the project explicitly (precondition B). The four P2s
go in a follow-up commit this week. Each is a few lines, and none of them exposes
data. They bound cost and upstream load; they don't close a breach path.

Why it ships: there is no auth, no database, no secret, no env var, no
user-generated content, no server action, no middleware, no rewrite, and no
image optimization. The only server code reachable from outside is two GET
route handlers with fixed upstream hosts. On the market route, the one input
that reaches a URL is checked against a 6-symbol allowlist before any fetch.

## Preconditions before `vercel deploy --prod`

- **A. Plan check (I could not verify it).** The Vercel MCP whoami confirms the
  account is `kdjzckl-sys` (personal, no team) but doesn't report the plan. If
  it's **Hobby**, the worst case for abuse is that the project pauses when usage
  limits are hit, with no bill. If it's **Pro**, turn on Spend Management with a
  hard cap (Settings → Billing → Spend Management → pause projects at the cap)
  *before* the URL goes out. Hobby is licensed for non-commercial use, and a
  free feedback demo fits that.
- **B. Link explicitly.** No `trading-floor` project exists yet (the MCP project
  search returned 0). A bare `vercel deploy --prod --yes` from a scratch dir
  creates a project named after that **scratch directory**. Run
  `vercel link --yes --project trading-floor` in the scratch dir first, or name
  the dir `trading-floor`. Use the CLI's stored login. Never pass
  `--token <value>` on the command line, where it lands in shell history and the
  process list.

The deploy method itself is sound. `git archive 6559621` ships exactly the 135
committed files. I verified: no `.env*` (gitignored, and none in the tree), no
`*.pem`, no `data/lobster/` in the tree or anywhere in history
(`git log --all -- data/lobster` is empty), and every one of 252 lockfile
entries resolves from registry.npmjs.org with an integrity hash.

## Scope

In scope: every file in `git ls-tree -r 6559621` (135 files), both route
handlers, the client bundle sources (app/, components/, hooks/, lib/), the
`next.config.mjs` headers, the feedback mailto, the locked dependency versions
(`npm audit --omit=dev`, run against the lockfile), the deploy method, and
upstream data terms.

Access: read-only on the repo through `git show`/`git grep` at the commit. I
didn't modify the repo. I ran no `next build` and no dev server. The Vercel MCP
is read-only and dry-run (whoami, list_projects). `gh` confirmed the GitHub
repo `kdjzckl-sys/trading-floor` is **PRIVATE**.

## Threat model

1. **Scanners and griefers.** Bots that fuzz `/api/*`, plus anyone who finds the
   link and loops requests to burn the Hobby function and edge quotas, or to get
   Vercel's egress IPs rate-limited by Yahoo. There's no data to steal, so
   availability and cost are what's actually exposed.
2. **Someone hunting for a free market-data relay.** Before this commit,
   `/api/market` would proxy any 12-character symbol. That person now gets six
   fixed tickers and nothing else.
3. **The upstream data owner (Yahoo).** Their likeliest action is IP-blocking
   Vercel egress (429s). A takedown letter is possible but unlikely at this
   scale. See P2-4.

## Findings

### P0: none
### P1: none

### P2: fix this week (follow-up commit, re-gate is a diff read)

#### [P2-1] `/api/rates` accepts any query string: cache-bust → function call, plus 3 upstream calls on a cold instance
- **Where:** `app/api/rates/route.ts:87` (`export async function GET()` ignores the request).
- **What:** The CDN keys on the full URL, so `/api/rates?x=<random>` misses the
  edge every time and invokes the function. A warm instance answers from its
  10-minute in-process cache. A cold instance, or any instance while all three
  legs are failing (the all-failed body is never stored in-process, line 108-112),
  fans out to NY Fed ×2 plus FRED on **every** request, each with a 6 s timeout.
  There's no attacker-controlled destination, so this is not SSRF. It's
  invocation and upstream amplification.
- **Why it matters:** One loop with random params turns Vercel into a steady
  3:1 reflector at two public government APIs, and burns the function quota.
  stark flagged it (report decision 3). The brief didn't ask for it.
- **Fix:** Use the same canonical-URL rule the market route has. The only caller
  (`app/desks/page.tsx:34`) sends no parameters.
  ```ts
  export async function GET(request: Request) {
    // One canonical URL. Any query string, even a bare '?', is its own CDN key.
    if (request.url.includes('?')) {
      return NextResponse.json(
        { error: 'no parameters are accepted' },
        { status: 400, headers: { 'Vercel-CDN-Cache-Control': 'no-store' } },
      );
    }
    ...
  ```
  Also cache the all-failed answer in-process for 60 s (the edge TTL already
  used), so a cold or failing instance stops re-polling all three legs on every
  call:
  ```ts
  let failedAt = 0;
  // top of GET, after the param check:
  if (Date.now() - failedAt < 60_000) return NextResponse.json(allFailedBody, { headers: edgeAllFailed });
  // in the failed.length === 3 branch: failedAt = Date.now(); allFailedBody = body;
  ```
  Add tests: `?x=1` → 400 with no fetch; `?` → 400; two all-failed calls inside
  60 s → one round of fetches.
- **Effort:** XS.

#### [P2-2] `/api/market` has no failure backoff: while upstream fails, every request is a new Yahoo call
- **Where:** `app/api/market/route.ts:253-292`.
- **What:** On failure nothing is remembered. The in-process entry isn't
  refreshed and 502/degraded responses are never edge-cached (correctly). Once
  the 4 s TTL lapses, every request calls `pull()`. Coalescing only covers the
  in-flight window, and a 429 comes back in ~100 ms, so that window is tiny.
- **Why it matters:** The likeliest failure on Vercel is Yahoo 429-ing datacenter
  IPs. Right then, with or without an attacker, the app hammers Yahoo at the
  incoming request rate, which keeps the IP on Yahoo's block list longer. The
  "bounded at ~1 call per instrument per 5 s" claim in the route's doc comment
  holds only while upstream is healthy.
- **Fix:** A per-symbol negative cache. It's keyed only by allowlisted symbols,
  so it's bounded at 6 entries.
  ```ts
  const FAIL_BACKOFF_MS = 15_000;
  const failed = new Map<string, { until: number; reason: string }>();

  // after the fresh-cache check, before the try:
  const f = failed.get(symbol);
  if (f && nowMs < f.until) {
    if (cached && nowMs - cached.storedAtMs < DEGRADED_MAX_AGE_MS) {
      return NextResponse.json(
        serve(cached, nowMs, { reason: f.reason, servedAgeSec: Math.round((nowMs - cached.storedAtMs) / 1000) }),
        { status: 200, headers: { ...edgeNever, 'X-Quote-Cache': 'degraded' } },
      );
    }
    return NextResponse.json({ error: f.reason, noFallback: true }, { status: 502, headers: edgeNever });
  }
  // success path: failed.delete(symbol);
  // catch: failed.set(symbol, { until: nowMs + FAIL_BACKOFF_MS, reason });
  ```
  Test: two requests inside 15 s after a mocked 429 produce one fetch. Update the
  doc comment so the bound covers the failure case too.
- **Effort:** S.

#### [P2-3] `next@15.5.19` carries 12 advisories (2 critical). None is reachable in this app. Bump anyway.
- **Where:** `package.json:20`, `package-lock.json`.
- **What:** `npm audit --omit=dev` (live, 2026-10-20) reports next as critical,
  fixed in **15.5.28** (non-major). I checked reachability against the code at
  6559621:
  - GHSA-2xp9-vwfh-vxw4 (critical, RCE via libheif when AVIF is optimized): **not reachable.** No `next/image`, no `images` config, no `public/` dir, and Vercel serves `/_next/image` from its own optimizer, not the function's sharp.
  - GHSA-p293-qw3h-jr36 (critical, RCE on Windows-hosted servers): **not reachable.** Vercel runs Linux.
  - GHSA-m99w (Server Action DoS), GHSA-89xv (Server Action SSRF, custom servers), GHSA-955p (Server Function ID disclosure), GHSA-4c39 (Edge Server Action payload): **not reachable.** There's no `'use server'` anywhere (grep-verified), no custom server, no edge runtime.
  - GHSA-p9j2 (SSRF via rewrites): **not reachable.** No rewrites.
  - GHSA-mcj8 (cache poisoning with a root catch-all plus SSG/ISR): **not reachable.** The routes are `/` and `/desks`, with no catch-all.
  - GHSA-4jqv (Pages Router SSG, self-hosted): **not reachable.** App Router, and "Vercel not affected" per the advisory.
  - GHSA-68g3 / GHSA-4633 (fetch cache confusion on requests with bodies): **not reachable.** Server fetches are GET only.
  - GHSA-q8wf (SVG image-optimizer DoS): **not reachable.**
  - The postcss, sharp and source-map-js advisories are build-time or image-optimizer paths. Not reachable at runtime.
  - The 2025 middleware bypass (CVE-2025-29927) and the RSC RCE line (React2Shell, CVE-2025-55182, fixed in 15.5.7) are both patched at 15.5.19. There's no middleware in any case.
- **Why it's P2, not P0:** Nothing in the list is exploitable against this code
  today. It still goes this week, because the first `'use server'` anyone adds
  makes GHSA-m99w live on a public URL, and the bump is free.
- **Fix:** `npm --prefix C:\Users\lionelke\Downloads\trading-floor install next@15.5.28 --save-exact`
  (lockfile only, no build), then the same time-boxed tsc + vitest. Optionally
  bump the `postcss` devDep to the current 8.5.x at the same time.
- **Effort:** XS.

#### [P2-4] Public proxy to Yahoo's unofficial chart endpoint: data-terms exposure (Kenneth's call)
- **Where:** `app/api/market/route.ts:185`. Also `data/instruments.json`
  (`source: "Yahoo Finance chart API (v8)"`, 6 × 120 daily closes, imported into
  the client bundle at `app/page.tsx:4`).
- **What:** `query1.finance.yahoo.com/v8/finance/chart` is undocumented and
  unlicensed for redistribution. Yahoo's terms bar automated access outside
  official interfaces, and Yahoo itself licenses intraday exchange data with
  display and redistribution limits. A public URL serving those 1-minute bars to
  anyone is redistribution, even with a 5 s edge cache and six tickers.
- **Realistic outcomes, most likely first:** (1) Yahoo 429s or blocks Vercel
  egress. Live and Replay go dark and the app falls back to Simulated, which it
  already handles and labels. (2) A takedown request: low probability at this
  scale for a non-commercial demo. (3) Reputational: the app carries Kenneth's
  name and student email while he's recruiting for S&T seats. A desk or
  compliance reader would notice "scraped Yahoo intraday on a public site."
- **Mitigations, cheapest first (Kenneth picks):** keep it non-commercial and
  unbranded (no Auctus); add a visible line such as "Market data: Yahoo Finance,
  unofficial endpoint, for practice only, may be delayed or unavailable";
  watch for 429s and accept that the outcome is a graceful downgrade. If he
  wants Live to be durable, he needs a licensed feed. Most free vendor tiers
  also restrict public redistribution, so read the specific terms before
  swapping one unofficial source for another. The bundled `recentCloses` are
  end-of-day closes (facts, small). That's the same exposure at lower stakes.
- **Effort:** XS for the disclosure line; L for a licensed feed.

### P3: backlog

#### [P3-1] Kenneth's student email ships in the bundle and on every page (his explicit instruction, not a block)
- **Where:** `lib/feedback.ts:9`, links at `app/page.tsx:1214` and `components/Debrief.tsx:241`.
- **Header injection: none.** The subject is a constant. The body (scenario,
  mode, tape date, symbol, and the **user-typed** seed from `app/page.tsx:1160`)
  goes through `encodeURIComponent`, which encodes `& = ? # %` and CR/LF, so no
  `&cc=`/`&bcc=` or extra header can be smuggled in. `test/feedback.test.ts`
  proves the `&cc=` case. The href is always the `mailto:` scheme, so there's no
  `javascript:` vector.
- **Exposure:** a `.edu` address in public HTML gets scraped into spam lists
  within weeks. If that becomes noise, swap in a dedicated forwarding alias.
  It's one constant, and nothing else changes.
- **Effort:** XS.

#### [P3-2] No CSP. Acceptable for this app.
- **Where:** `next.config.mjs:10-22`.
- **Why it's acceptable:** No `dangerouslySetInnerHTML`, `innerHTML`, `eval`,
  `new Function`, `document.write` or `srcdoc` anywhere in the shipped tree
  (grep-verified). Every `/api/*` value, including upstream `error`/`degraded`
  strings, is rendered as React text, which is escaped. There's no auth cookie
  or token in the browser to steal, no third-party script, and fonts are
  self-hosted through next/font. localStorage holds only game state, parsed
  defensively (`lib/engine/ledger.ts:379`, `scenarios.ts:639`, `player.ts:362`).
  An XSS would buy an attacker almost nothing. `X-Frame-Options: DENY` covers
  clickjacking. Revisit with a nonce-based CSP the day the app gets accounts,
  user-generated content, or a third-party script.

#### [P3-3] Client `cache: 'no-store'` may make every real browser request bypass the edge (verify live, then decide)
- **Where:** `lib/engine/feed.ts:253-255`, `app/desks/page.tsx:34`.
- **What:** stark's open question. A browser fetch with `cache: 'no-store'` sends
  request `Cache-Control: no-cache` + `Pragma: no-cache`. If Vercel's CDN treats
  that as a bypass for a fresh entry, the edge bound doesn't hold for real app
  traffic. Live check L2 settles it. **If L2 shows MISS, this becomes P2.** The
  fix is to drop the `cache` option in both calls: the responses' own
  `Cache-Control: no-store` still stops the browser storing them, and the
  request carries no bypass directive.
- **Effort:** XS.

#### [P3-4] Non-app material ships to Vercel's build (not served publicly)
- **Where:** `strategies/uber-nba/**` (a separate strategy backtest with params,
  `out/equity_base.csv` 290 KB, and a README with
  `C:\Users\lionelke\Downloads\...` paths), plus `scripts/`, `docs/`, `test/`,
  `README.md`.
- **Exposure:** Next serves only `app/` routes and the build output, and there's
  no `public/` dir. Vercel deployment source is visible only to account members.
  So none of this is reachable from the public URL (live check L6 confirms
  `/_src`). It is uploaded to a third party and kept with every deployment.
- **Fix:** In a `.gitattributes`, add `strategies/ export-ignore` (and optionally
  `docs/ export-ignore`). `git archive` then leaves them out, and the gate
  method stays the same. Keep `test/` and `scripts/`, since `tsconfig` includes
  `**/*.ts` and the Vercel type-check must see the same program tsc saw.
- **Effort:** XS.

#### [P3-5] Path-spelling variants may still be separate CDN keys
- **Where:** edge cache key vs `parseMarketRequest` (`lib/engine/market-request.ts:28-53`), which canonicalizes only the query.
- **What:** If Vercel routes `/api/mark%65t?symbol=AAPL` to the function, each
  path spelling is its own cache key. Upstream is still bounded per instance by
  the 4 s in-process cache plus coalescing, so this is a function-invocation
  residual, not an upstream one. Live check L4. If it routes, add a Vercel
  Firewall custom rule (it runs at the edge, before the function) allowing
  `/api/market` only with `symbol` in the six tickers, and the same for
  `/api/rates` with an empty query.

## Verified clean (recorded so the next pass doesn't re-derive it)

- **SSRF / relay on `/api/market`: closed.** The symbol is matched exactly against
  `data/instruments.json` (`SPY AAPL NVDA JPM TSLA XOM`, all `[A-Z]+`, nothing
  that needs encoding). Any other parameter, a repeated or missing `symbol`, or
  any non-canonical spelling (`url.search !== '?symbol=' + symbol`) gets a 400
  before the cache or the network. The host is a constant. No error echoes caller
  input; the unknown-symbol error lists the six allowed tickers, which are public
  anyway. The cache Map is bounded by the allowlist (plus a 24-entry backstop).
  The client's `encodeURIComponent` of an allowlisted symbol produces the
  canonical form, so the gate can't reject legitimate traffic.
- **Edge headers do what the brief asked:** `Vercel-CDN-Cache-Control: public, max-age=5`
  only on fresh/hit/coalesced 200s. Explicit `no-store` on 400, 502 and degraded
  200. Browser-facing `Cache-Control: no-store, max-age=0` on every market
  response. Neither route's output depends on any request header, cookie or Host,
  so there's no unkeyed-input cache poisoning.
- **`/api/rates` destinations are fixed** (NY Fed ×2, FRED). The FRED URL is built
  only from constants and a server-computed date. No SSRF.
- **Secrets / env:** zero `process.env`, `NEXT_PUBLIC_*` or `import.meta.env`
  reads in the tree. A pattern scan (keys, tokens, AWS/GitHub/Slack prefixes,
  PEM headers) returned no hits. Nothing in the client bundle sources is
  sensitive beyond P3-1.
- **LOBSTER:** `data/benchmark.json` (7.5 KB) holds aggregate statistics only (counts, means,
  percentiles, five-lag ACFs, decile counts). Raw samples are gitignored and were
  never committed on any branch.
- **Headers** (`next.config.mjs`): nosniff, strict-origin-when-cross-origin, XFO
  DENY, and Permissions-Policy denying camera, mic and geolocation, applied on
  `/:path*`.
- **No server actions, middleware, rewrites, redirects, images config or custom
  server.** Pages `/` and `/desks` are client pages, prerendered and served
  from the CDN without a function invocation.

## Post-deploy live checks (ANVIL runs these, `<prod>` = the production alias)

- **L1, edge HIT:** `curl -sI "<prod>/api/market?symbol=AAPL"` twice within 5 s.
  The second must show `x-vercel-cache: HIT`. Same for `/api/rates` (a 10-min window).
- **L2, request no-cache:** repeat L1 with `-H "Cache-Control: no-cache" -H "Pragma: no-cache"`.
  The second must still be `HIT`. A `MISS` promotes P3-3 to P2. Ship the feed.ts change.
- **L3, header leakage:** `Vercel-CDN-Cache-Control` must NOT appear in any
  client-visible response. `curl -sI <prod>/` must show the four security
  headers plus `strict-transport-security` (Vercel adds it on `*.vercel.app`).
- **L4, canonical gate on the real request URL:** `?symbol=AAPL` → 200 (proves
  Vercel adds nothing to `request.url`; if this 400s, Live and Replay are dead).
  `?symbol=aapl`, `?symbol=AAPL&x=1`, `?symbol=FOO` → 400, never HIT.
  `/api/mark%65t?symbol=AAPL` → note whether it reaches the function (P3-5).
- **L5, failure paths not cached:** if Yahoo 429s from Vercel (likely at some
  point), confirm the 502/degraded responses show no `HIT`, and that the UI says
  "only Simulated is available."
- **L6, source not public:** `curl -sI <prod>/_src` must not return a source
  listing (expect a 404 or a redirect to login). Open `<prod>/` in a logged-out
  browser. It must load without Vercel Authentication, while the per-deployment
  URL may be protected.
- **L7, usage after 24 h:** Vercel dashboard → Usage. Function invocations on
  `/api/market` should sit near the edge-miss rate, not the request rate.

## Not checked

- **Vercel plan** (Hobby vs Pro) and Spend Management: not visible through the MCP. Precondition A.
- **Live Vercel CDN behaviour** (L1-L6): needs the deployment.
- **The rendered page and hydration under the new headers:** no build or dev server, per the RAM constraint. tsc and vitest (369 tests) are stark's results; I didn't re-run them.
- **Dependabot / code-scanning / secret-scanning on GitHub:** not pulled. The local `npm audit` covers the dependency question, and the deploy uploads the archive, not the repo.
- **Yahoo's current terms text:** P2-4 is a business-risk reading, not legal advice.

## For Vision (knowledge-gap topics)

- How the real cost/upstream bound of a public serverless proxy is set by the CDN cache key (full URL, path and query spelling), request-side cache directives (`no-cache`/`Pragma` from `fetch({cache:'no-store'})`), and negative caching of upstream failures, on Vercel specifically  [ultron other 2026-10-20 P2]

## Next pass

Re-gate the P2 follow-up commit as a diff read (rates canonical-URL gate plus
all-failed memo, market failure backoff, next 15.5.28). Then run L1-L7 against
the live alias and fold the results into this brief's ledger lines.

## Live check results (ANVIL, 2026-10-20 ~15:20 ET)

Deployed by Kenneth's approval: `dpl_GqLjkUd2Zs5LZoKLToH73zGFBBbg`, commit 6559621, alias https://trading-floor-black.vercel.app (READY, production).

- **L1 PASS.** /api/market?symbol=AAPL went MISS then HIT (Age 2). /api/rates went MISS then HIT.
- **L2 PASS.** With request `Cache-Control: no-cache` + `Pragma: no-cache`, the second call is still HIT, so P3-3 stays P3.
- **L3 PASS.** Root sends Permissions-Policy, Referrer-Policy, X-Content-Type-Options nosniff, X-Frame-Options DENY and Strict-Transport-Security (max-age=63072000; includeSubDomains; preload). `Vercel-CDN-Cache-Control` appears on 0 client responses. No CSP header (none was in scope).
- **L4 PASS.** `?symbol=AAPL` 200 with real Yahoo bars (Vercel adds nothing to request.url). `aapl`, `AAPL&x=1` and `FOO` each return 400 MISS, never HIT. `/api/mark%65t` returns 404 and never reaches the function, so P3-5 is moot.
- **L5 PENDING.** Yahoo is answering from Vercel right now, so there's no failure path to observe. Re-check the first time Live degrades.
- **L6 PASS.** `/_src` returns a 307 redirect, not a listing. The alias root loads logged out ("Trading Floor — paper trading simulator"). The per-deployment URL returns 302 (protected).
- **L7 DUE 2026-10-21.** Look at Vercel Usage for /api/market invocations against the request rate.

Modes working at deploy time: Simulated (always), Live (Yahoo answering), Replay (rides quote.bars, which are present). A Yahoo block would drop Live and Replay together.
- **Alias added 2026-10-20:** trading-floor-sim.vercel.app is a project domain (it follows production). On it, root 200 with HSTS, `?symbol=AAPL` 200, `FOO` 400, and `/_src` 307. trading-floor-black.vercel.app stays attached.

## Re-gate 2026-10-20 (diff 6559621..f39bef2)

**Verdict: SHIP f39bef2 for the production redeploy.** There are no new P0, P1
or P2 findings. P2-1, P2-2 and P2-3 are closed in code. They close in
production once f39bef2 is live and R1-R5 below pass. P2-4 (Yahoo terms) is
unchanged and stays Kenneth's call.

**What I checked myself, not taken from stark's report.** The diff is 3
commits and 7 files: two route handlers, `lib/engine/quote.ts`, two test files,
`package.json` and `package-lock.json`. Nothing else moves, so `git archive
f39bef2` ships the same file set as before plus the edits. vitest: 17 files,
**383/383** (4.6 s), re-run on the installed tree. `tsc --noEmit`: **exit 0**,
starting with no `tsconfig.tsbuildinfo`; I deleted the one the run wrote, and
the tree was clean afterwards. The installed next 15.5.28 and postcss 8.5.29
match the lockfile. `npm audit --omit=dev`: 0 critical, 2 high, 1 moderate,
which matches stark.

### Q1: does each fix close its finding without opening a new issue?

**P2-1 (`/api/rates`): closed.**
- Any non-empty query (`?x=1`, `?=`, `?&`) gets a 400 before the in-process
  cache or any fetch. The 400 carries `Vercel-CDN-Cache-Control: no-store`.
  Its body is a constant, with no caller echo.
- The 400 sets no browser `Cache-Control`. That's harmless: 400 is not
  heuristically cacheable (RFC 9111 §4.2.2), and this route has never set a
  browser header on any response.
- The memo can't be poisoned. It's written only when all three legs fail, and
  no caller input reaches any upstream URL. It's a scalar, not a map. Any live
  leg clears it, and it's never written into the 10-minute live slot.
- The error-path body is the same string as before: `<status> from <constant
  host>`, or a JSON-parse message carrying a few characters of upstream body.
  There's no stack, no internal path and no caller input.
- **New P3 (doc accuracy, not security).** The 60 s memo and the 60 s edge TTL
  stack. After upstream recovers, the all-failed snapshot can still be served
  for up to about 120 s, but the route comment (line 21) says "within a minute."
  Fix: change the comment to say about 2 minutes, or serve the memo with
  `max-age=<seconds left on the memo>`.

**P2-2 (`/api/market` backoff): closed.**
- The bound holds: after a failure, one upstream call per symbol per 15 s per
  instance.
- Both backoff responses (the degraded 200 and the 502) use `edgeNever`: edge
  `no-store` plus browser `no-store, max-age=0`. Nothing new reaches the edge.
- **Negative-cache poisoning: ruled out.**
  - The upstream URL is a constant plus an allowlisted symbol.
  - The fetch signal is `AbortSignal.timeout` only. A client that disconnects
    can't make the shared promise fail and arm the backoff.
  - The reason string comes from the upstream response or the runtime, never
    from the caller.
  - The most a caller gets is a 15 s degraded window, which is what a real
    outage produces anyway.
- **Maps.** `failed` and `inflight` are written only after `parseMarketRequest`
  passes the allowlist, so each holds at most 6 keys. `cache` still has its
  24-entry cap.
- **Error-path info.** The backoff replays the reason string the existing catch
  path already served, so no new class of information is exposed.
- **Coalesced requests.** Requests that joined the failed fetch each re-arm the
  window, all in the same tick. That's harmless. A success deletes the entry.
- **Tests.** I read the 6 new tests. They assert the fetch counts and the edge
  headers. stark's mutation check (backoff guard removed, tests 1-3 go red)
  matches the code.

**P2-3 (next 15.5.28): closed.**
- All 12 next advisories are cleared, including both criticals.
- The 3 left are unreachable at runtime:
  - **next's nested `postcss@8.4.31`:** it only processes the repo's own CSS at
    build time. The sourceMappingURL file-read advisories need
    attacker-controlled CSS.
  - **`sharp@0.34.5`:** it's used only by the image optimizer, which this app
    doesn't use. Vercel doesn't run sharp in the function.
- 15.5.28 still drops a bare `?` from `NextRequest.url` (stark's residual test
  pins it), so the P2-1 gate behaves identically on the new version.

### Q2: stark's deviations and open items

1. **A bare `?` is served, not refused.** Accepted, and not a finding. It's one
   fixed extra cache key, edge-cached for 10 minutes, and it can't be varied, so
   it can't bust the cache. R2 confirms it live.
2. **sharp 0.34.5.** P3. Bump it lockfile-only to 0.35.5 in its own commit and
   re-run the tests. Keep it out of this redeploy: it swaps a native binary,
   it's unrelated to the findings, and nothing about it is reachable.
3. **next's nested postcss.** Accepted. P3, won't fix until a next 16
   migration.
4. **The backoff bound is per instance.** Accepted, P3. I'd add one point:
   during an upstream outage the edge holds nothing, so function invocations
   track the request rate. Each one is now cheap (no fetch, a few ms). If L7
   shows abuse, the edge control is a Vercel Firewall rate-limit rule on
   `/api/*`. The optional code alternative is to edge-cache the backoff 502 for
   min(5 s, time left in the window). Not required.
5. **No rendered build on 15.5.28.** Accepted. Vercel promotes only a
   successful build, so a failed build leaves 6559621 serving. A build that
   succeeds but renders wrong is caught by R1-R5. Rollback: promote
   `dpl_GqLjkUd2Zs5LZoKLToH73zGFBBbg`.
6. **The backoff is timed from the failure, not the request.** Accepted. It's
   strictly more conservative: timing from the request would let a 6 s timeout
   cut the window to about 9 s.
7. **Dev-only advisories.** Accepted, P3 backlog. Those packages are installed
   in Vercel's build container, but `next build` runs neither vitest nor a vite
   dev server.

**New P3 (an existing gap the diff made visible):** `/api/rates` has no
in-flight coalescing. On a cold instance, while upstream hangs into its 6 s
timeouts and before the memo is set, every request that arrives in that window
fans out 3 upstream calls. The window and the edge bound it, so the impact is
low. Fix (XS): a module-level in-flight promise, the same pattern the market
route uses. Backlog.

### Q3: lockfile

- **13 entries changed**, all version bumps. They're `next`, `@next/env`, the 8
  `@next/swc-*` binaries, `postcss`, `nanoid` (3.3.18 to 3.3.20) and
  `source-map-js` (1.2.1 to 1.2.2).
- **Registry and integrity:** every `resolved` URL is
  `https://registry.npmjs.org/...` with a sha512 `integrity` hash.
- **Nothing added or removed.** I diffed the set of `node_modules/*` keys
  between the two commits, and it's identical.
- **Other changed lines are dependency ranges only.** These are the root pins,
  next's pins on its own subpackages, next's optional `sharp` range widened to
  `^0.34.3 || ^0.35.5`, and postcss's `nanoid ^3.3.19` and
  `source-map-js ^1.2.2`.

### Q4: verdict

**SHIP f39bef2.** Use the same method as 6559621: `git archive f39bef2` into
the scratch dir that's already linked to `trading-floor`. Use the CLI's stored
login, and don't pass `--token` on the command line.

### Post-redeploy live checks (`<prod>` = https://trading-floor-sim.vercel.app)

- **R0. Right build.** The production deployment shows commit f39bef2 and
  READY, and the alias points at it.
- **R1. The canonical rates URL still works.** This is the check that matters
  most. `curl -sI <prod>/api/rates` twice: 200 both times, second `HIT`. A 400
  means Vercel put a query string into `request.url`, so `/desks` is broken.
  Roll back immediately.
- **R2. Bare `?`.** `curl -sI "<prod>/api/rates?"` twice: 200 with a `HIT` on
  the second. It must never 400.
- **R3. Cache-busting is refused.** `?x=1`, then `?x=2`: each returns a 400,
  never a `HIT`. The body is exactly `{"error":"no parameters are accepted"}`.
  No `Vercel-CDN-Cache-Control` header is visible on the response.
- **R4. Market regression on 15.5.28.** Re-run L1, L3 and L4. AAPL goes MISS
  then HIT. `aapl`, `AAPL&x=1` and `FOO` return 400 and never HIT. The root
  shows the four security headers plus HSTS. `Vercel-CDN-Cache-Control` appears
  on no client-visible response.
- **R5. The app works.** `/` and `/desks` load logged out. Desks shows rates
  with `source` live. Live mode streams AAPL bars.
- **R6 (was L5, still pending).** The first time Yahoo degrades, confirm that
  no 502 or degraded response shows `HIT`. In the function logs, expect at most
  one Yahoo call per symbol per ~15 s per instance, with
  `X-Quote-Cache: degraded` responses in between.
- **R7 (was L7).** Look at Vercel Usage 24 h after the redeploy.

### Ledger and Vision

- **Ledger:** the write to `areas/learning/security-ledger.md` was denied by
  permissions this run. I've handed two lines to the parent to append: the
  P2-4 open risk, and the negative-cache poisoning ruled out as a false
  positive.
- **Vision:** no new topics. The fixes follow the mental model the first
  pass's topic already covers.

## Redeploy live checks (ANVIL, 2026-10-20 ~16:15 ET)

f39bef2 went to production with Kenneth's /permissions approval: `dpl_2tEALiRi9fP6je1sfcXdHoRNP53t`, READY. The alias trading-floor-sim.vercel.app points to it. Rollback target: `dpl_GqLjkUd2Zs5LZoKLToH73zGFBBbg` (6559621).

- **R0 PASS.** The alias resolves to dpl_2tEALiRi9fP6je1sfcXdHoRNP53t.
- **R1 PASS.** Plain /api/rates returns 200 MISS, then 200 HIT. Vercel adds no query string, and /desks is intact.
- **R2 PASS.** `/api/rates?` returns 200 HIT twice, never a 400.
- **R3 PASS.** `?x=1`, `?x=2`, `?x=1` each return 400 and are never a HIT. The body is exactly `{"error":"no parameters are accepted"}`, and no Vercel-CDN-Cache-Control is visible.
- **R4 PASS.** Market AAPL returns MISS, then HIT. `aapl`, `AAPL&x=1` and `FOO` each return 400 and are never a HIT. The root shows the 4 security headers plus HSTS.
- **R5 PASS (by API).** `/` and `/desks` return 200 logged out. Rates `source: "live"` (SOFR 3.87, EFFR 3.88). Market AAPL returns a quote. The in-browser Live stream was not driven (RAM).
- **L6 PASS.** `/_src` returns 307.
- **R6 PENDING.** Needs the first Yahoo degradation.
- **R7 DUE 2026-10-21.** Check Vercel Usage.

**P2-1, P2-2 and P2-3 are CLOSED in production.** P2-4 (Yahoo terms) is still open and is Kenneth's call.
