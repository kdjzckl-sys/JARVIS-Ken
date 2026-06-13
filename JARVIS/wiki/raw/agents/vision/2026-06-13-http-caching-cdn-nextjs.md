---
agent: vision
query: HTTP caching + CDN semantics — Cache-Control, ETags, stale-while-revalidate, and how they bite a Next.js deploy
date: 2026-06-13
mode: concept
domain: stack-internals
top_finding: A CDN is a shared cache and obeys HTTP cache directives literally — Next.js encodes its render strategy into exactly three Cache-Control shapes (static = s-maxage=1yr, ISR = s-maxage={revalidate}+stale-while-revalidate, dynamic = private,no-cache,no-store,must-revalidate); the two recurring footguns are (1) revalidateTag/revalidatePath invalidates the Next server cache but NOT the CDN copy, which keeps serving stale until s-maxage TTL expires, and (2) any user-specific response that escapes onto a non-private route gets cached by the shared CDN and served to the wrong user — a caching bug that is also an authz/data-leak bug.
applies_to: [alt-ego, propsignal-ai, auctus, jarvis]
connects_to: [nextjs-server-client-data-leak-boundary, supabase-auth-model, supabase-rls, alt-ego, propsignal-ai]
---

# HTTP Caching + CDN Semantics, and How They Bite a Next.js Deploy

## Mode
**concept** — Kenneth ships Alt. Ego on Next.js App Router behind a CDN (Vercel's edge by default), and this is the layer that decides what gets cached *where* and served *to whom*. Shaped for retention: the RFC semantics first (because the CDN obeys them literally), then exactly how Next.js encodes its render strategies into those directives, then the specific ways it bites. This is the *transport/edge* sibling of the server/client boundary brief — that one governs what the server ships to one browser; this one governs what the shared edge cache ships to *everyone*.

## Answer
HTTP caching is governed by **RFC 9111** (the core spec) plus the **RFC 5861** extensions (`stale-while-revalidate`, `stale-if-error`). The single most important distinction is **shared cache vs private cache** [1]: a CDN is a *shared* cache serving many users, and it obeys `Cache-Control` directives literally. `max-age` sets freshness for any cache; `s-maxage` overrides it *for shared caches only*; `private` forbids shared caches from storing at all; `no-store` forbids any storage [1]. `stale-while-revalidate=N` lets a cache serve a stale response immediately for N seconds past expiry while it revalidates in the background — non-blocking freshness [2]. **ETags** are opaque validators: the client sends the stored ETag back as `If-None-Match`, and the origin answers `304 Not Modified` (no body) if it still matches, saving bandwidth but not a round trip [1].

Next.js encodes its render strategy into exactly three `Cache-Control` shapes [4]: **static** → `s-maxage=31536000` (1 year); **ISR / time-revalidate** → `s-maxage={revalidate}, stale-while-revalidate={expire - revalidate}`; **dynamic** → `private, no-cache, no-store, max-age=0, must-revalidate`. The two bites that matter: (1) `revalidateTag`/`revalidatePath` purge the **Next server cache, not the CDN** — the edge keeps serving stale until `s-maxage` expires unless you also call the CDN's purge API [4]; and (2) Next 15 flipped the `fetch` default to **uncached** [5][7], so data you assumed was cached now hits origin every request (a cost/latency surprise), while the inverse — a user-specific page that accidentally renders *static* — gets stored by the shared CDN and served to other users (an authz bug wearing a caching costume).

## How it works

**Shared vs private cache — the load-bearing distinction [1].** RFC 9111 §1: a *shared cache* "stores responses for reuse by more than one user" (this is your CDN / Vercel edge / any proxy); a *private cache* is "dedicated to a single user" (the browser's own cache). Every directive below has to be read through this lens — "is this a rule for the browser, the CDN, or both?"

**Cache-Control response directives, exact semantics [1]:**
- `max-age=N` — "the response is to be considered stale after its age is greater than N seconds." Applies to *any* cache.
- `s-maxage=N` — overrides `max-age` and `Expires` *for a shared cache only*. This is how you tell the CDN one thing and the browser another.
- `no-cache` — may be *stored*, but "MUST NOT be used to satisfy any other request without forwarding it for validation and receiving a successful response." So `no-cache` ≠ "don't cache"; it means "cache but always revalidate."
- `no-store` — "MUST NOT store any part of either the immediate request or the response." This is the real "don't cache."
- `private` — "a shared cache MUST NOT store the response." The browser still can. This is the directive that keeps per-user pages off the CDN.
- `public` — may store "even if it would otherwise be prohibited" (e.g. responses to authenticated requests, which shared caches otherwise won't store by default — §3.5).
- `must-revalidate` — once stale, "MUST NOT reuse that response... until it has been successfully validated by the origin." Kills stale-serving.
- `immutable` — content won't change for the freshness lifetime, so the cache shouldn't even conditionally revalidate. This is why hashed assets (`/_next/static/...`) ship `public, max-age=31536000, immutable` [4] — the filename hash *is* the version, so the byte content is permanently safe to cache.

**Fresh vs stale, and Age [1].** `response_is_fresh = (freshness_lifetime > current_age)` (§4.2). `current_age` accounts for time spent in upstream caches via the `Age` header, not just time since *you* stored it (§4.2.3) — so a response can arrive at your cache already partly aged. When a response goes stale, the default is to revalidate before reuse — *unless* a stale-serving extension applies.

**stale-while-revalidate (RFC 5861) [2].** `stale-while-revalidate=N`: caches "MAY serve the response... after it becomes stale, up to N seconds," and "SHOULD attempt to revalidate it while still serving stale responses (i.e., without blocking)." This is the magic behind ISR feeling instant: the first request after expiry gets the *stale* page immediately, and a background fetch refreshes it for the next visitor. The stale response is still marked stale (non-zero `Age`). `stale-if-error=N` is the sibling: serve stale on a 500/502/503/504 origin error within N seconds — graceful degradation when origin is down [2].

**ETags and conditional requests [1].** An ETag is an opaque validator the origin attaches to a response. On revalidation the cache sends `If-None-Match: "<etag>"`; if the resource is unchanged the origin returns **`304 Not Modified` with no body**, and the cache (per §4.3.3) "updates and reuses" the stored response with fresh headers. Strong vs weak ETags: strong (`"abc"`) means byte-identical; weak (`W/"abc"`) means semantically equivalent. ETags save *bandwidth* (no body re-sent) but not the *round trip* — you still pay one RTT to origin. That's the trade vs `max-age`, which saves the round trip entirely but risks serving stale.

**Vary — the cache-key dimension that silently breaks correctness [1].** §4.1: a cache "MUST NOT use that stored response without revalidation unless all the presented request header fields nominated by that Vary field value match." `Vary` adds request headers to the cache key. The classic bug: a response that varies by `Authorization` or `Cookie` but doesn't declare `Vary` (or declares `Vary: *`, which disables caching) — the shared cache then serves one user's response to another. Next.js sets `Vary` on App Router responses for its internal headers (`rsc`, `next-router-state-tree`, `next-router-prefetch`, etc.) and, because many CDNs ignore `Vary`, *also* encodes those into a `_rsc` search-param hash so variants get distinct cache keys even on Vary-blind CDNs [4]. Practical consequence: **if your CDN strips query params from the cache key, you'll serve an HTML response to a request that wanted RSC** — Next's docs flag `_rsc` as mandatory-to-preserve [4].

**The three Next.js Cache-Control shapes, verbatim [4]:**
- **Static** (no revalidation): `s-maxage=31536000` (one year). CDN caches it ~forever; the build is the version.
- **ISR** (time-based `revalidate`): `s-maxage={revalidate}, stale-while-revalidate={expire - revalidate}`. Default `expire` is one year, so `stale-while-revalidate` is present by default [4][5]. Example: `revalidate=60` → `s-maxage=60, stale-while-revalidate=31535940` — fresh for 60s, then serve-stale-and-refresh.
- **Dynamic** (no caching): `private, no-cache, no-store, max-age=0, must-revalidate`. Note `private` — this is the directive that keeps per-user pages *off* the shared CDN. If a route that should be dynamic accidentally renders static, it loses `private` and the CDN starts caching it.
- **Hashed static assets** (`/_next/static/`): `public, max-age=31536000, immutable` [4].

**Next 15's default flip [5][7].** Pre-15, App Router `fetch()` was cached by default (`force-cache`), which produced a long tail of "why is my data stale?" bugs. Next 15 made `fetch` **uncached by default** — you opt *in* with `{ cache: 'force-cache' }` or `{ next: { revalidate: N } }` [5][7]. (Caveat: the *exact* default surface keeps moving — Next 16 introduces a `cacheComponents` flag and a "previous model" doc split [6]; the brief below is anchored on the 15→16 line. Verify the default against your installed version, not folklore.)

**Why on-demand revalidation doesn't reach the CDN [4].** `revalidateTag()`/`revalidatePath()` invalidate the **Next.js server cache**. The CDN copy is governed purely by the `s-maxage` TTL it was handed — it has no idea you revalidated. Next's own docs: the CDN "will continue serving its cached copy until the `s-maxage` TTL expires." The fix is explicit: after `revalidateTag()`, call your CDN's purge API for the affected keys, **including both HTML and RSC variants** [4]. On Vercel this is wired for you; self-hosted or third-party CDN, it's on you.

## How this applies to Kenneth's stack

**Alt. Ego (Next.js + Supabase) — the authz-disguised-as-caching bite.** Any authenticated, per-user page (a user's persona dashboard, their progression state) **must render dynamically** so it ships `private, no-cache, no-store` [4] and the shared CDN refuses to store it. The failure mode is silent: if such a page has no request-time signal (no `cookies()`, no `headers()`, no uncached fetch) Next may prerender it *static* → `s-maxage=1yr` → the Vercel edge caches user A's dashboard and serves it to user B. This is the **same data-leak as the server/client boundary brief** [[nextjs-server-client-data-leak-boundary]], one layer out: there the leak was props serialized into one RSC payload; here it's a whole rendered page cached at the edge for everyone. Concrete guard: any route reading Supabase session must touch `cookies()` (the `@supabase/ssr` server client does this), which forces dynamic rendering and the `private` header. Treat "is this page accidentally static?" as an authz check, not a perf check. RLS [[supabase-rls]] protects the *database row*; it does **not** protect a rendered HTML page already sitting in the CDN — RLS ran once, at render, for whichever user triggered the cache fill.

**Alt. Ego — `revalidateTag` won't refresh the edge.** If Kenneth uses ISR for any shared content (leaderboards, public persona templates, marketing/content pages) and mutates it, `revalidateTag()` clears the server cache but the edge keeps serving the old copy until `s-maxage` expires. For content that must update *now*, either (a) keep `revalidate` short enough that staleness is acceptable, or (b) pair the revalidate call with a CDN purge [4]. On Vercel this is handled; if Alt. Ego ever moves off Vercel (the self-host path the auth brief already flagged re: `NEXT_SERVER_ACTIONS_ENCRYPTION_KEY`), this becomes a manual wire.

**PropSignal AI — the Streamlit caveat + the future Next migration.** PropSignal is Streamlit today [[propsignal-ai]], so Next's cache model doesn't apply yet — but the *shared-cache discipline* does the moment any per-customer report is served through a proxy/CDN. The Ultron P0 finding (service_role bypasses RLS, no auth in front of the URL) compounds with caching: a multi-tenant report served with a cacheable, non-`private` header would let the CDN serve tenant A's report to tenant B. When PropSignal moves to the Next.js + FastAPI stack (the customer-#2 gate), every per-tenant route ships `private`/dynamic, and the FastAPI report endpoints must set `Cache-Control: private, no-store` explicitly — FastAPI sets no cache headers by default, so an upstream CDN may apply its own.

**Auctus deliverables.** Client-facing dashboards/microsites Kenneth ships: hashed static assets get `immutable` for free (fast, cheap), but any client-data view must be `private, no-store`. A one-line audit before handoff — "does any URL with client data return a cacheable, non-private `Cache-Control`?" — is a cheap deliverable-quality gate and a differentiator.

**JARVIS.** Mostly local, low surface here. The one place it matters: any web-facing JARVIS surface (the jarvis-ui dashboard, a future phone-app endpoint) serving Kenneth-specific data must be `private, no-store` so no intermediary caches his attention state. Foundational for now; names the surface to watch if jarvis-ui ever sits behind a proxy.

## How this connects to the wiki
- Strengthens: `[[nextjs-server-client-data-leak-boundary]]` — same leak family (server ships data it shouldn't), but at the edge-cache layer instead of the prop-serialization layer; "accidentally static authenticated page" is the page-level analogue of "passing a whole row across the boundary."
- Strengthens: `[[supabase-rls]]` — sharpens its limit: RLS guards the row at query time; it cannot guard a fully-rendered page already cached at the CDN. Caching can serve a page whose RLS check ran for a *different* user.
- Strengthens: `[[supabase-auth-model]]` — the `private` Cache-Control directive is the transport-layer complement to httpOnly cookies: cookies keep the token out of JS; `private` keeps the authenticated *response* out of shared caches.
- New page worth writing: `[[http-caching-semantics]]` — concept hub for RFC 9111/5861: shared-vs-private, the directive table, fresh/stale/Age, ETags, stale-while-revalidate. The reusable core that this Next.js-specific brief sits on top of.
- New page worth writing: `[[nextjs-render-strategies]]` — static vs ISR vs dynamic and the exact Cache-Control each emits; the thing Ultron cites when auditing whether an Alt. Ego route is accidentally cacheable.

## Where we're uncertain
- **Version drift is real here.** Next's caching defaults moved between 14, 15, and 16 (the 15 `fetch` flip [5][7]; the 16 `cacheComponents` flag and the "previous model" doc split [6]). The three Cache-Control shapes [4] are from docs versioned 16.2.9 (lastUpdated 2026-04-02) and are stable across the 15/16 line, but the *`fetch` default* and `cacheLife`/`expire` knobs are exactly where to check your installed version rather than trust this brief. Pin the version when Kenneth tells you which Alt. Ego is on.
- **Vercel vs self-host divergence.** The CDN-purge-on-revalidate wiring [4] is automatic on Vercel and manual elsewhere. This brief assumes Vercel-default unless Alt. Ego self-hosts; the self-host path changes the on-demand-revalidation story materially.
- **`_rsc` cache-key behavior** [4] is described as "active design" moving toward pathname-based keying — the exact mechanics may change. Load-bearing claim ("preserve `_rsc` in the cache key") is current and safe; the *future* mechanism is explicitly in flux per Next's own docs.
- Did not pull the actual Next.js source (`next/dist` cache handlers) — claims rest on official docs + RFCs, which is the right tier for semantics, but the precise header-emission code path is unverified against source.

## If Kenneth wants to push further
- **Dossier on Next.js's four-cache stack** (Request Memoization → Data Cache → Full Route Cache → Router Cache): where each lives, what invalidates each, and the precise interaction with the CDN as a *fifth* cache on top. This brief treats the CDN edge; the four internal caches are a separate, equally bite-prone layer.
- **Hands-on**: deploy a deliberately-misconfigured route (authenticated page with no request-time API) and read the actual `Cache-Control` it emits with `curl -I`, to *see* the static-leak header rather than reason about it. The fastest way to make the "authz-as-caching-bug" intuition permanent.

## Sources

Accessed 2026-06-13. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **RFC 9111 — HTTP Caching (IETF, June 2022).** https://www.rfc-editor.org/rfc/rfc9111.html — authoritative semantics for Cache-Control directives, shared vs private caches, fresh/stale, Age, conditional requests/304, Vary. Tier: primary.
2. **RFC 5861 — HTTP Cache-Control Extensions for Stale Content (IETF, May 2010).** https://www.rfc-editor.org/rfc/rfc5861.html — exact definitions of `stale-while-revalidate` and `stale-if-error`. Tier: primary.
3. **RFC 9110 — HTTP Semantics (IETF, 2022).** https://www.rfc-editor.org/rfc/rfc9110.html — ETag / If-None-Match / 304 semantics (referenced via 9111's validation model). Tier: primary. *(Not separately fetched this run; cited for the validator/conditional-request model.)*
4. **Next.js Docs — Using a CDN with Next.js (v16.2.9, lastUpdated 2026-04-02).** https://nextjs.org/docs/app/guides/cdn-caching — the three exact Cache-Control shapes, immutable assets header, Vary/`_rsc` cache-key handling, and the "revalidate doesn't purge the CDN" warning. Tier: primary.
5. **Next.js Docs — Caching and Revalidating / Previous Model (v16.2.9).** https://nextjs.org/docs/app/guides/caching-without-cache-components — `fetch` default uncached, `revalidate`/`fetchCache`/`dynamic` segment configs, `revalidateTag`/`revalidatePath`, `unstable_cache`. Tier: primary.
6. **Next.js 16 / Cache Components flag.** https://nextjs.org/docs/app/getting-started/caching — context for the 16-era `cacheComponents` model and doc split. Tier: primary.
7. **Next.js 15 release blog.** https://nextjs.org/blog/next-15 — official record of the default `fetch` caching change and `expireTime` default → one year (so `stale-while-revalidate` ships by default). Tier: primary (vendor release notes).

### Triangulation notes
- **"CDN is a shared cache and obeys directives literally; `private` keeps per-user responses off it"**: RFC 9111 §1 + §5.2.2.7 [1] defines shared cache and the `private` rule; Next.js docs [4] independently emit `private, no-cache, no-store` on dynamic routes — spec and implementation converge.
- **"stale-while-revalidate = serve-stale-then-refresh, non-blocking"**: RFC 5861 [2] defines it; Next.js docs [4] use it as the ISR header (`s-maxage={revalidate}, stale-while-revalidate={expire-revalidate}`) — the implementation is a direct application of the RFC, confirming the reading.
- **"revalidateTag invalidates server cache, not CDN"**: stated explicitly in Next.js CDN docs [4]; consistent with RFC 9111's model [1] where a downstream shared cache's freshness is governed solely by the directives it received (`s-maxage`), with no upstream invalidation channel in the base spec — the two sources agree on mechanism, not just outcome.
