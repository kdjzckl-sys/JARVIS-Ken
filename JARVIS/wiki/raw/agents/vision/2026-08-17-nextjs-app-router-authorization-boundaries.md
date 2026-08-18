---
agent: vision
query: How authorization boundaries actually work in the Next.js App Router — why a layout is not an auth gate, how the RSC flight payload carries a "blocked" segment's output, and why the check belongs in the page/data-access layer
date: 2026-08-17
mode: concept
domain: secure-coding
top_finding: A layout and its page are sibling nodes in the router's segment tree, not a wrapper and a child — each node carries its own rendered output (`d.r`) in the flight transport, so a layout returning a login form instead of `{children}` changes only the layout's own bytes while the page segment still renders and ships its data; the only real gate is an authorization check that throws inside the page or its data-access function, placed before the data is read.
applies_to: [auctus, alt-ego, jarvis]
connects_to: [2026-05-31-nextjs-server-client-data-leak-boundary, 2026-08-08-entitlement-vs-authorization-two-tier-gates, 2026-06-30-channel-aware-authorization-multi-entrypoint, 2026-08-06-app-level-multi-tenancy-fail-closed-tenant-resolution, 2026-07-14-safe-redirect-validation, 2026-07-02-supabase-service-role-vs-rls-client-split, 2026-08-17-shadcn-radix-vs-handrolled-component-ownership, auctus-systems-and-ops, alt-ego, jarvis]
---

# Next.js App Router Authorization Boundaries: Why a Layout Is Not a Gate

`VERIFY: (1) "redirect() on an RSC request is not an HTTP status — it is an instruction inside the flight body" — this is the claim that makes a 307 on a plain GET look like proof of a gate when it isn't. (2) "notFound()/forbidden() are structural only because they throw before the data is read, not because of anything about the function itself" — if this is wrong, Kenneth's fix pattern is cargo-culted rather than understood.`

## Mode

**concept** — not a dossier on one artifact. The segment-tree render model is a mental model Kenneth has to carry into every App Router surface he touches (auctus-portal, Alt. Ego, wow-cockpit, jarvis-ui `/dash`), and he just paid for the lesson in a P0. Shaped for retention: the mechanism first, then why every "obvious" gate fails, then the one placement that works and exactly why.

## Answer

In the App Router a layout does **not** wrap its page in any sense that can stop it. The router builds a **segment tree** where each route segment — layout, page, parallel slot — is its own node, and the RSC transport format gives each node its *own* render output field. The child page's node is built by a recursive `await createComponentTreeInternal(...)` that completes **before** the parent layout element is even constructed, and it is attached to the parent's `children` map (`node.c`) independently of what the layout returns [8][9]. So a layout that returns `<AdminLogin/>` instead of `{children}` changes only the layout node's bytes. The page node still renders, still calls the database, and still ships every field it touched inside the flight payload — which is why Kenneth's anonymous `GET /admin/<id>` returned HTTP 200 with a visible login form *and* the full client record in the same 48,706 bytes.

Next.js says this in its own words as of v16.3.0: *"A layout also does not control whether the rest of the route renders. Route segments and parallel route slots are rendered by the router, so a layout that hides or swaps them does not stop them from running or from appearing in the RSC Payload"* [1]. That sentence **did not exist** in the docs shipped with Next.js 15.5.23, the version auctus-portal runs — I diffed the tags: absent at `v15.5.4`, `v15.5.23`, `v16.0.0`, `v16.1.0`, `v16.2.0`; present at `v16.3.0` (released 2026-08-03) [1][11]. What *was* there at 15.5.23 is the weaker, buried version: *"A common pattern in SPAs is to `return null` in a layout or a top-level component if a user is not authorized. This pattern is **not recommended** since Next.js applications have multiple entry points, which will not prevent nested route segments and Server Actions from being accessed"* [11]. Same bug, stated as a style tip in a "Good to know" callout rather than a security warning.

The correct gate is an authorization check that **throws inside the page (or inside the data-access function the page awaits), before the data is read**. That is not one option among several — it is the only placement where nothing sensitive has entered the render context at the moment the decision is made.

## How it works

### 1. The segment tree: layout and page are siblings, not parent and child

The rendering work is *"split into chunks, by individual route segments (layouts and pages), including parallel route slots **whether or not they are displayed**"* [3]. That last clause is the whole finding.

Read the source. In `create-component-tree.tsx`, for each parallel route key (`children` is just one of them), the child segment tree is built by a recursive call that is **awaited to completion**:

```ts
childNode = await createComponentTreeInternal(
  { loaderTree: parallelRoute, /* ... */ }, false, workUnitStore
)
```

Only *afterwards* is the layout element created, receiving the child as a prop:

```ts
serverSegment = createElement(
  SegmentComponent,
  { ...parallelRouteProps, params },
  parallelRouteProps.children
)
```

And critically, the child node is attached to the transport node **beside** the layout's output, not inside it [8]:

```ts
node.d = { r: rsc, p: isPossiblyPartialResponse, v: varyParamsAccumulator }
if (children !== undefined) { node.c = children }   // <- the page segment lives here
```

The wire format's own doc comment makes the model explicit: *"A response carries a single tree, anchored at the root segment, where each node has both its identity and (optionally) its render output... an omitted `d` means the segment was not rendered as part of the response"* [9]. `d.r` is *"the React node for this segment"* [9]. The page's `d.r` is reachable from the flight root through `node.c` regardless of whether the layout's `d.r` ever mentions `children`.

So the intuition "if I don't render `{children}`, React never calls the child component" — which is correct in plain React — is **false here**, because the router, not the layout, holds the reference that Flight serializes. `parallelRouteProps.children` is a *second, redundant* path to the same element. Dropping it drops nothing.

### 2. What the flight payload actually is, and why "the login form was visible" proves nothing

The RSC Payload is *"a compact, serialized representation of the rendered React Server Components tree"* containing *"the rendered result of Server Components"*, placeholders and JS references for Client Components, and *"any props passed from a Server Component to a Client Component"* [3]. The RFC describes the format as *"like JSON, but with 'slots' that can be filled in later"* [10].

On the initial HTML response, that payload is inlined into the document as a stream of `self.__next_f.push(...)` calls so the client can hydrate. **The HTML and the flight payload are two representations of the same render, in one response body.** A conditional in the layout can suppress the visual half while the data half rides along untouched. Kenneth's probe is the clean demonstration: plain GET → 48,706 bytes, login form present, record present; same URL with `RSC: 1` → 39,444 bytes, login form *absent*, same record present. The second number is the honest one — it is the render with the HTML costume removed.

This is the same serialization seam as `[[2026-05-31-nextjs-server-client-data-leak-boundary]]`, one level up. That brief covered *props crossing to a Client Component*. This one is worse: here the **rendered Server Component output itself** is the leak, with no Client Component involved at all.

### 3. Four entry points to the same page segment, and only one of them looks like a page load

Markbåge's 2023 security guide named the failure mode before the mechanism was documented: *"it's common to only think about the HTML page. Next.js also supports client navigation that can load RSC/JSON payloads"* [4].

The four ways into a page segment:

| Entry | Shape |
|---|---|
| Full document load | `GET /admin/x` → HTML + inlined flight |
| Flight fetch | `GET /admin/x` with header `rsc: 1` → raw `text/x-component` |
| Client soft navigation | same URL + `?_rsc=<hash>` cache-buster, flight only [4][7] |
| `<Link>` prefetch | flight fetch fired on hover/viewport entry, before any click [5] |

The header is exactly `rsc: 1` — the source normalizer accepts **only** the literal string `"1"`: *"Only the literal string '1' is treated as a valid RSC request marker; malformed or repeated values are ignored"* [7]. Ultron's `-H 'RSC: 1'` was the correct probe, not an approximation of one.

Then in `app-render.tsx` the flight path short-circuits the entire HTML pipeline:

```ts
// MARK: RSC request
if (isRSCRequest) {
  ...
  return generateDynamicFlightRenderResult(req, ctx, requestStore)
}
```

Everything after that line — including the error-recovery block that sets `res.statusCode` and the `location` header — is **HTML-path-only** code [6]. Hold that thought; it is the next section.

Note also that prefetch means a page segment can be rendered on the server for a route the user **never navigated to**, purely because a `<Link>` to it entered the viewport [5]. An authorization check that only runs "when the user visits the page" has already lost.

### 4. Why `redirect()` in a layout is doubly not a gate — and the trap that nearly fooled the re-verification

Two independent failures stack:

**(a)** A `redirect()` thrown in a layout does not stop sibling segments, for exactly the section-1 reason.

**(b)** On a flight request, `redirect()` **is not an HTTP redirect at all.** Both places in `app-render.tsx` that do

```ts
} else if (isRedirectError(err)) {
  res.statusCode = getRedirectStatusCodeFromError(err)
  setHeader('location', redirectUrl)
```

sit inside the HTML render and the prerender paths, downstream of the `if (isRSCRequest) return generateDynamicFlightRenderResult(...)` short-circuit [6]. The flight path has no such handler. The redirect interrupt is serialized into the stream and resolved **on the client** by `RedirectErrorBoundary`, a `'use client'` error boundary whose `getDerivedStateFromError` extracts the URL and whose child calls `router.replace(redirect, {})` inside a `useEffect` [12]. The router's own fetch code confirms the split: *"This does not affect Server Action-based redirects; those are encoded differently, as part of the Flight body"* — i.e. the Flight body is a known redirect channel [13].

**Consequence:** a redirect on a flight request is a *request* that a cooperating browser navigate away. `curl` is not a cooperating browser. This is precisely why Kenneth's re-verification found all five `/portal` routes returning **plain = 307, `RSC: 1` = 200**. Reasoning from the 307 alone would have concluded "`/portal` is gated by its layout redirect." It isn't. `/portal` is safe for one reason only: **every one of its child pages independently calls `currentClient()`.** Ultron's note that testing beat reasoning here is correct, and now it has a mechanism behind it.

Generalize it: **an HTTP status is not evidence of a gate. Absence of the data in the body is.**

### 5. Why the fix is structural

```ts
export default async function AdminClientPage({ params }) {
  if (!(await isAdmin())) notFound();   // first statement
  const { clientId } = await params;
  const store = await readStore();
```

`notFound()` *"throws a `NEXT_HTTP_ERROR_FALLBACK;404` error and terminates rendering of the route segment where it was thrown"* [2]. The security property comes from **two** facts, and only the second one is about `notFound` specifically:

1. **It runs before `readStore()`.** The record is never loaded into the render context, so there is no serialized value for any boundary to leak — nothing to suppress, nothing to accidentally re-expose through a `<Suspense>` fallback or an error digest. This is the load-bearing half, and it is a *placement* property, not a *function* property. A plain `throw` in the same position gives the same guarantee.
2. **It throws rather than returning.** A `return <Login/>` produces render output; a throw replaces the segment's output with the nearest fallback boundary. `notFound()` also injects `<meta name="robots" content="noindex">` [2].

Kenneth's post-fix numbers are the signature of (1), not (2): plain 48,706 → 8,068 B, `RSC: 1` 39,444 → 4,486 B, `RSC: 1 /admin` 9,265 → 4,047 B, with 0/10 record markers across all four probes. Data gone from the body — not a status flipped in front of an unchanged body.

Three caveats worth internalizing:

- **The throw must be `await`ed.** *"Because it works by throwing, call it in the render path... A call left in an un-awaited promise throws where nothing catches it, and no not-found UI renders"* [2]. A floating `isAdmin()` promise is a silent hole.
- **A `try/catch` around the check swallows the interrupt.** *"A `try/catch` around the call suppresses it, and the not-found UI won't render"* — use `unstable_rethrow` if you must catch nearby [2].
- **Status codes stop being available once streaming starts.** If the check moves inside a `<Suspense>` boundary, *"the response has already begun streaming as a 200, and the status can't change"* [2][14]. Which reinforces the rule from §4: judge by bytes, not status.

`notFound()` over `forbidden()` here was the right call for a second reason: `forbidden()` requires `experimental.authInterrupts`, is flagged *"not recommended for production"*, and was introduced only in v15.1.0 [14]. And `notFound()` over `redirect()` avoids both the client-cooperation dependency and the existence oracle — which Kenneth checked and closed (the apparent 8,068 vs 8,080 delta was id *length*; normalized, real and fake ids were byte-identical).

### 6. The pattern Next.js actually wants: a Data Access Layer

Markbåge states the principle: *"Every API should accept the current user and check if the user can see this data before returning it. The principle is that a Server Component function body should only see data that the current user issuing the request is authorized to have access to"* [4]. The DAL is a `server-only` module that (a) runs only on the server, (b) performs authorization checks, (c) returns minimal DTOs [1][4][15], with `verifySession()` memoized through React `cache()` so re-checking in every component costs one query per request [1].

The reason this beats a page-level check is stated plainly: *"This guarantees that wherever `getUser()` is called within your application, the auth check is performed, and prevents developers from forgetting to check that the user is authorized to access the data"* [1]. The page-level check is correct but **opt-in**; the DAL check is **structural**. Kenneth's `readStore()` is the seam — it is his DAL-shaped function that currently performs no authorization, which is why the leak was driver-independent (file store or Postgres, same `Store`).

This lands squarely on OWASP A01:2021 — the most prevalent category, present in 94% of tested applications: *"Access control is only effective in trusted server-side code or server-less API"* and *"Except for public resources, deny by default"* [16]. A layout gate satisfies neither: it is a rendering decision, not an access-control decision, and it defaults to *render-then-hide*.

### 7. Middleware / Proxy is not a boundary either — and the framework knows it

Same class, adjacent surface, and already open in Kenneth's queue.

**CVE-2025-29927** (GHSA-**f82v-jwr5-mffw**, CVSS 9.1 CRITICAL, CWE-863/CWE-285, published 2025-03-21): *"It is possible to bypass authorization checks within a Next.js application, if the authorization check occurs in middleware"* — via the `x-middleware-subrequest` header. Affects 11.1.4 → <12.3.5, 13.x → <13.5.9, 14.x → <14.2.25, 15.x → <15.2.3 [17][18].

> **Ledger correction:** `areas/learning/security-ledger.md` records the advisory as `GHSA-f82v-jwr5-maa4`. That ID returns **404** from the GitHub advisory API. The correct ID is **`GHSA-f82v-jwr5-mffw`** (verified 200 via GitHub API and OSV) [18]. Worth fixing in the ledger — a wrong advisory ID is a dead end for whoever reads it next.

auctus-portal on 15.5.23 (released 2026-08-06) is well past 15.2.3, so it is **not** vulnerable to this CVE. It also has no middleware at all — which, given the above, is a feature.

Two current-docs facts sharpen the middleware picture:

- **Next.js deliberately hides the flight headers from middleware.** *"During RSC requests, Next.js strips internal Flight headers from the `request` instance in Proxy. For example, headers like `rsc`, `next-router-state-tree`, and `next-router-prefetch` are not exposed through `request.headers`. This is to prevent accidentally handling an RSC request differently than the HTML request as both need to align"* [19]. The framework removes your ability to make exactly the HTML-vs-flight mistake Kenneth's layout made. Same for data routes: *"Even when `_next/data` is excluded in a negative matcher pattern, proxy will still be invoked for `_next/data` routes. This is intentional behavior to prevent accidental security issues where you might protect a page but forget to protect the corresponding data route"* [19].
- **A matcher is a silent-failure surface.** *"A matcher change or a refactor that moves a Server Function to a different route can silently remove Proxy coverage. Always verify authentication and authorization inside each Server Function rather than relying on Proxy alone"* [19].

Also a version fact Kenneth will hit on his next Next.js upgrade: **`middleware.ts` is deprecated and renamed to `proxy.ts` as of v16.0.0**, defaulting to the Node runtime, with a codemod (`npx @next/codemod@canary middleware-to-proxy .`). Vercel's stated rationale: *"We recommend users avoid relying on Middleware unless no other options exist"* [19]. Kenneth's wow-cockpit convention — middleware as redirect-only, `requireUser()` as the first statement of every page and API route — is the officially correct posture and survives the rename unchanged.

## How this applies to Kenneth's stack

### auctus-portal — the finding is closed; the *class* is what to keep

The P0 is fixed and re-verified at `@5c8e326`. What's worth carrying forward:

1. **The invariant to write down in the repo README, in these words:** *every `page.tsx` under a gated route calls its authorization function as the first statement, before `params` is awaited and before any store read.* Kenneth is at 8 of 9 (the 9th, `app/access/page.tsx`, is the intentionally public magic-link landing) with only 3 layouts total. That is a genuinely closed surface — rare. The way it stays closed is a stated invariant, not memory.
2. **Move the check into `readStore()`.** Right now the class is closed by discipline across 8 files. Per [1][4], the durable form is a `server-only` DAL where `readStore()` itself takes the caller and refuses. Then a new admin page written six months from now that forgets `isAdmin()` fails closed instead of leaking. Effort is small; `readStore()` is already the single seam every path goes through — Ultron identified it as such.
3. **Add `import 'server-only'` to `lib/session.ts`, `lib/auth.ts`, and the store module.** Build-time failure beats runtime leak, and it costs nothing [3][15].
4. **The probe belongs in the pre-deploy gate, not in an audit.** Four curls, no cookies, grep for known record markers:
   ```
   curl -s http://HOST/admin/<known-id>            | grep -c '<marker>'   # expect 0
   curl -s -H 'rsc: 1' http://HOST/admin/<known-id> | grep -c '<marker>'   # expect 0
   curl -s -H 'rsc: 1' http://HOST/admin            | grep -c '<marker>'   # expect 0
   ```
   Assert on **byte-count and marker-count**, never on status. Wire it into `/predeploy` alongside the production-stack checklist. And remember the trap Ultron hit: an empty store returns clean for the wrong reason. **Probe against a store with a known record in it**, or the test passes vacuously.

### Alt. Ego — this is now the highest-stakes surface in the stack

Per the 2026-08-17 migration, Alt. Ego is **off Supabase and on self-hosted Neon, with no RLS — the connection string is the boundary.** That change deleted the database-layer backstop. Under Supabase RLS ([[supabase-rls]], `[[2026-07-02-supabase-service-role-vs-rls-client-split]]`), a page that forgot its check would still hit an RLS policy and come back empty — the leak in this brief would have been contained at the data layer. **That safety net is gone.** Every Alt. Ego App Router page is now structurally identical to `app/admin/[clientId]/page.tsx` before the fix: one missing check between an anonymous flight request and a user's Astra/Higher-Self/Brotherhood data.

Concretely, before beta:

- **The DAL is not optional for Alt. Ego, it is the replacement for RLS.** Every Neon query goes through one `server-only` module that takes the session, scopes by `user_id` in the query itself, and returns DTOs. Not "should" — this is the only remaining boundary.
- **Every page under `/astra`, `/higher-self`, `/brotherhood` gets its own check as the first statement.** Three worlds, presumably three layouts. Three layouts gate nothing.
- **Brotherhood is the multi-tenant shape** — content scoped to a circle, not just a user. That is `[[2026-08-06-app-level-multi-tenancy-fail-closed-tenant-resolution]]` and it is exactly the "client A reads client B" adversary from Ultron's threat model, one level up in blast radius.
- **Tiering** — if the three worlds gate on plan, that's `[[2026-08-08-entitlement-vs-authorization-two-tier-gates]]`: entitlement (is this plan allowed) and authorization (is this *your* row) are separate checks, and rendering a locked world's content behind a paywall UI is the identical layout-gate mistake with a billing label on it.
- **The Capacitor mobile build makes this worse, not better.** A native shell hitting the same routes is another entry point with no browser to honor a `redirect()`.

### JARVIS surfaces

`jarvis-ui` `/dash`, `/pipeline`, `/network`, `/markets`, `/studio`, the `:3040` office floor, and wow-cockpit are all App Router. wow-cockpit already has the right convention (`requireUser()` first statement everywhere, and the comments say why) — **it is the reference implementation; point new work at it.** wow-cockpit is also multi-tenant, so it carries both risks at once.

The one to actually check: **`jarvis-ui` is largely single-operator and localhost-bound, which is a deployment property, not a code property.** Anything reachable over Tailscale (`pf5j1vpp.tailbd7b13.ts.net:8080`) is reachable by anything on the tailnet. A page that renders `deals.json`, `leads.csv`, outreach drafts, or the network CRM with no per-page check is one port-exposure away from being auctus-portal. Worth a `rsc: 1` sweep across the cockpit routes — cheap, and it's four curls.

### The meta-lesson to institutionalize

Ultron's own note: *a remediation is new code and deserves the same audit as the code it replaces* — the P2-1 fix in that same audit shipped a regression (`x-vercel-forwarded-for` trusted with no check that the app is actually on Vercel) worse than the original finding on the non-Vercel deploy mode. That belongs in the `/predeploy` gate as a hard rule: **re-audit the diff, not just re-run the original probe.** A fix verified only against the exact test that caught the bug is a fix verified against one input.

## How this connects to the wiki

- **Strengthens:** `[[2026-05-31-nextjs-server-client-data-leak-boundary]]` — that brief covered props crossing to a Client Component; this is the same serialization surface one level up, where the *rendered Server Component output itself* is the payload and no Client Component is needed. Both reduce to the same fix: a `server-only` DAL returning DTOs.
- **Strengthens:** `[[2026-06-30-channel-aware-authorization-multi-entrypoint]]` — the canonical statement of this class. HTML GET / `rsc: 1` GET / soft nav `?_rsc=` / prefetch are four channels into one page segment; auctus-portal gated the channel a human uses and left three open.
- **Strengthens:** `[[2026-08-08-entitlement-vs-authorization-two-tier-gates]]` — a layout that swaps content for an upsell is the paywall-flavored instance of the identical bug; the content is in the payload behind the upsell.
- **Strengthens:** `[[2026-08-06-app-level-multi-tenancy-fail-closed-tenant-resolution]]` — `/admin` needed no tenant at all to enumerate every tenant; the render path was the resolution failure.
- **Strengthens:** `[[2026-07-02-supabase-service-role-vs-rls-client-split]]` and `[[supabase-rls]]` — sharply, by contrast. RLS would have contained this at the data layer. Alt. Ego's Neon migration removed that containment, which promotes the app-layer check from defense-in-depth to sole defense.
- **Qualifies (does not contradict):** `[[2026-07-14-safe-redirect-validation]]` — that brief is about *where* a redirect may point. This one adds that in the App Router a redirect may not be an HTTP redirect at all on a flight request, so it cannot be relied on as a gate regardless of target validation.
- **Weakly connects:** `[[2026-08-17-shadcn-radix-vs-handrolled-component-ownership]]` — same theme of owning your primitives: a hand-rolled layout gate *looks* like ownership and is actually an abdication to a render model you didn't read.
- **New page worth writing:** `[[nextjs-app-router-segment-tree]]` — the render model itself (segment nodes, `d.r` / `c` transport shape, flight vs HTML, prefetch, layouts not re-rendering). It is the shared prerequisite for at least four briefs and it does not exist yet; `pages/concepts/` currently has no Next.js page at all.
- **New page worth writing:** `[[data-access-layer-pattern]]` — the `server-only` + `cache()` + DTO pattern as the general answer, linking Supabase RLS, Neon-without-RLS, and the taint APIs as layered fallbacks.
- **New entity worth writing:** `[[auctus-portal]]` — a real deployed surface (own repo outside JARVIS, `portal.auctus.co`) with an audit history, currently absent from `pages/entities/`. It should hang off `[[auctus-systems-and-ops]]`.

## Where we're uncertain

- **Version-pinned source reading.** The `create-component-tree.tsx` / `rsc-transport.ts` internals I quote are from **canary** (Next 16.x line), not from the `v15.5.23` tree auctus-portal runs. The transport format has been actively refactored for PPR and segment prefetching. I am confident the *behavior* is the same at 15.5.23 because Ultron measured it empirically at that exact version — but the field names (`d.r`, `c`) are canary's, and the 15.5.x flight encoding was a `FlightDataPath` tuple array rather than this node tree. Don't quote the field names as 15.x internals.
- **Exact HTTP status of `notFound()` on a flight request.** In the HTML path, `isHTTPAccessFallbackError` sets `res.statusCode` explicitly [6]. The flight path short-circuits before that block, so *(inference)* the RSC response is likely still 200 with the interrupt encoded in the body. Ultron measured post-fix byte counts, not statuses, so this is unconfirmed. It does not change anything — the security property is byte-absence — but do not claim "`RSC: 1` returns 404 now."
- **Whether `x-middleware-subrequest`-class bypasses have successors.** CVE-2025-29927 is one instance of "middleware can be talked out of running." I found no current unpatched equivalent, but I did not attempt an exhaustive advisory sweep of the Next.js security history. Treat "middleware is not a boundary" as an architectural rule, not as "that one CVE is patched."
- **`taintObjectReference` under the layout-gate scenario.** Would tainting the client record have tripped on this leak? The taint APIs are documented as blocking values *passed to a Client Component* [15][4], and this leak was pure Server Component render output with no client boundary crossed. *(inference)* Tainting would likely **not** have caught it — which, if right, is a meaningful limit on taint as a backstop and is worth confirming. Untested.
- **Docs-history claim scope.** I verified the "layout does not control whether the rest of the route renders" sentence's presence/absence at six specific git tags. I did not bisect commits, so "landed between v16.2.0 and v16.3.0" is tag-granular, not commit-granular.

## If Kenneth wants to push further

1. **Build the four-curl RSC probe into `/predeploy` as a reusable script** that takes a host, a route list, and a marker list, asserts 0 markers and a byte-count ceiling on both plain and `rsc: 1`, and **fails closed if the fixture store is empty** (the exact trap that made the first :3042 probe look clean). Then point it at Alt. Ego and every jarvis-ui cockpit route reachable over Tailscale. That converts this brief from knowledge into a gate — which is the point.
2. **Answer the taint question with an experiment.** Enable `experimental.taint`, taint a record object in a `readStore()`-shaped function, render it in a page with no Client Component, and see whether it throws. Confirming or refuting the inference above settles whether taint is worth enabling on Alt. Ego at all, or whether the DAL is genuinely the only layer that does work. Small, self-contained, and it produces a primary result rather than a citation.

## Sources

Accessed 2026-08-17. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **Next.js Docs — "How to implement authentication in Next.js"** (v16.3.1, lastUpdated 2026-08-13). https://nextjs.org/docs/app/guides/authentication — source of the load-bearing "a layout also does not control whether the rest of the route renders... or from appearing in the RSC Payload" statement, the DAL/DTO pattern, the partial-rendering warning, and the "return null in a layout is not recommended" note. Tier: **primary**.
2. **Next.js Docs — `notFound` API reference** (v16.3.1, lastUpdated 2026-07-24). https://nextjs.org/docs/app/api-reference/functions/not-found — `NEXT_HTTP_ERROR_FALLBACK;404` throw semantics, segment termination, `noindex` injection, the un-awaited-promise and `try/catch` failure modes, and the streaming/status-code tradeoff. Tier: **primary**.
3. **Next.js Docs — "Server and Client Components"** (v16.3.1, lastUpdated 2026-08-11). https://nextjs.org/docs/app/getting-started/server-and-client-components — RSC Payload definition and contents; the "split into chunks, by individual route segments... whether or not they are displayed" statement; `server-only` semantics. Tier: **primary**.
4. **Sebastian Markbåge, "How to Think About Security in Next.js"** (Vercel, published 2023-10-23). https://nextjs.org/blog/security-nextjs-server-components-actions — the DAL principle ("a Server Component function body should only see data that the current user issuing the request is authorized to have access to"), the RSC/JSON payload warning about middleware allowlists, `?_rsc=` cache-breaking, taint limits. Tier: **primary**.
5. **Next.js Docs — "Linking and Navigating"** (v16.3.1, lastUpdated 2026-07-28). https://nextjs.org/docs/app/getting-started/linking-and-navigating — prefetch-on-viewport, client-side transitions keeping shared layouts, RSC payload prefetched and cached. The basis for "a page segment renders for routes never visited." Tier: **primary**.
6. **Next.js source — `packages/next/src/server/app-render/app-render.tsx`** (canary, 10,556 lines). https://raw.githubusercontent.com/vercel/next.js/canary/packages/next/src/server/app-render/app-render.tsx — the `if (isRSCRequest) return generateDynamicFlightRenderResult(...)` short-circuit (~L3015) and the two `isRedirectError` / `isHTTPAccessFallbackError` status-setting blocks (~L4354, ~L9668) that live only in the HTML and prerender paths. Tier: **primary**.
7. **Next.js source — `app-router-headers.ts` and `lib/is-rsc-request.ts`** (canary). https://raw.githubusercontent.com/vercel/next.js/canary/packages/next/src/client/components/app-router-headers.ts — `RSC_HEADER = 'rsc'`, `FLIGHT_HEADERS`, `NEXT_RSC_UNION_QUERY = '_rsc'`, `RSC_CONTENT_TYPE_HEADER = 'text/x-component'`; and the normalizer accepting only the literal `"1"`. Tier: **primary**.
8. **Next.js source — `packages/next/src/server/app-render/create-component-tree.tsx`** (canary, 1,334 lines). https://raw.githubusercontent.com/vercel/next.js/canary/packages/next/src/server/app-render/create-component-tree.tsx — the awaited recursive `createComponentTreeInternal` for each parallel route (L620), `parallelRouteNodes` assembly (L749-756), and `createTransportNode` setting `node.d.r` and `node.c` (L1294-1334). The mechanical proof that the page node is a sibling. Tier: **primary**.
9. **Next.js source — `packages/next/src/shared/lib/rsc-transport.ts`** (canary). https://raw.githubusercontent.com/vercel/next.js/canary/packages/next/src/shared/lib/rsc-transport.ts — the wire-format doc comment: "A response carries a single tree, anchored at the root segment, where each node has both its identity and (optionally) its render output"; `TransportSegmentData.r` = "the React node for this segment". Tier: **primary**.
10. **React RFC 0188 — Server Components.** https://github.com/reactjs/rfcs/blob/main/text/0188-server-components.md — the serialization model: server returns a serialized description of UI as data, "like JSON, but with 'slots' that can be filled in later"; props to Client Components must be serializable. Tier: **primary**.
11. **Next.js docs history — `docs/01-app/02-guides/authentication.mdx` across git tags** `v15.5.4`, `v15.5.23`, `v16.0.0`, `v16.1.0`, `v16.2.0`, `v16.3.0`. https://raw.githubusercontent.com/vercel/next.js/v15.5.23/docs/01-app/02-guides/authentication.mdx — establishes that the explicit layout/RSC-payload sentence is absent through v16.2.0 and present at v16.3.0, while the "return null in a layout... not recommended" note (L1402) was already present at v15.5.23. Tier: **primary**.
12. **Next.js source — `packages/next/src/client/components/redirect-boundary.tsx`** (canary). https://raw.githubusercontent.com/vercel/next.js/canary/packages/next/src/client/components/redirect-boundary.tsx — `RedirectErrorBoundary.getDerivedStateFromError` extracting the URL, and `HandleRedirect` calling `router.replace()` in a `useEffect`. Proof the flight-path redirect resolves client-side. Tier: **primary**.
13. **Next.js source — `router-reducer/fetch-server-response.ts`** (canary). https://raw.githubusercontent.com/vercel/next.js/canary/packages/next/src/client/components/router-reducer/fetch-server-response.ts — the redirect-replay logic and the comment "those are encoded differently, as part of the Flight body." Tier: **primary**.
14. **Next.js Docs — `forbidden` API reference** (v16.3.1, lastUpdated 2026-07-24). https://nextjs.org/docs/app/api-reference/functions/forbidden — `NEXT_HTTP_ERROR_FALLBACK;403`, the `experimental.authInterrupts` requirement, the "not recommended for production" banner, v15.1.0 introduction, and the streaming/status tradeoff. Tier: **primary**.
15. **Next.js Docs — "How to think about data security in Next.js"** (v16.3.1, lastUpdated 2026-08-10). https://nextjs.org/docs/app/guides/data-security — the three data-fetching models, the DAL definition ("only run on the server / perform authorization checks / return safe, minimal DTOs"), taint APIs as a secondary layer, the IDOR/ownership check, and the audit checklist. Tier: **primary**.
16. **OWASP Top 10:2021 — A01 Broken Access Control.** https://owasp.org/Top10/2021/A01_2021-Broken_Access_Control/ — "Access control is only effective in trusted server-side code"; "Except for public resources, deny by default"; 34 CWEs, 318k+ occurrences, tested in 94% of applications. Tier: **primary**.
17. **NVD — CVE-2025-29927.** https://nvd.nist.gov/vuln/detail/CVE-2025-29927 — CVSS 3.1 9.1 CRITICAL (AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N), CWE-863/CWE-285, affected and fixed version ranges, published 2025-03-21. Tier: **primary**.
18. **GitHub Security Advisory GHSA-f82v-jwr5-mffw** (+ OSV mirror). https://github.com/advisories/GHSA-f82v-jwr5-mffw — impact statement, per-branch patched versions, the `x-middleware-subrequest` workaround, Vercel-hosted auto-protection, credits (Allam Rachid / Allam Yasser). ID verified live: `mffw` → 200, `maa4` → 404. Tier: **primary**.
19. **Next.js Docs — `proxy.js` file convention** (v16.3.1, lastUpdated 2026-08-04). https://nextjs.org/docs/app/api-reference/file-conventions/proxy — flight-header stripping during RSC requests, forced `_next/data` matching "to prevent accidental security issues," the Server Function matcher-coverage warning, the v16.0.0 middleware→proxy rename and rationale ("recommended to be used as a last resort"). Tier: **primary**.
20. **npm registry — `next` release times.** https://registry.npmjs.org/next — 15.2.3 → 2025-03-18; 16.2.0 → 2026-03-18; 16.3.0 → 2026-08-03; 15.5.23 → 2026-08-06; 16.3.1 → 2026-08-13. Used to date the docs change relative to Kenneth's build. Tier: **primary**.
21. **Ultron audit — `2026-08-17-auctus-portal-auth-files.md`** (`JARVIS/wiki/raw/agents/ultron/`), scope auctus-portal @db604c6, re-verified @5c8e326. Internal. The empirical measurements on Next.js 15.5.23 that this brief explains mechanically. Tier: **primary** (own-system measurement).

### Triangulation notes

- **"A layout does not stop its page segment from rendering."** Triangulated across [1] (docs, explicit as of v16.3.0), [8]+[9] (source: the child node is awaited to completion and attached to `node.c` beside the layout's own `d.r`), and [21] (live measurement on 15.5.23: anonymous 200 with record present in flight while the login form rendered). Docs, source, and empirical result converge with no tension. [11] adds the honest wrinkle that the docs did not say it plainly at Kenneth's version — the *behavior* was constant, the *documentation* lagged.
- **"`redirect()` on a flight request is not an HTTP redirect."** Triangulated across [6] (both status-setting blocks sit downstream of the `isRSCRequest` short-circuit), [12] (a client-side error boundary calls `router.replace()`), and [21] (all five `/portal` routes: plain 307, `rsc: 1` 200). [13] converges from a fourth angle by naming the Flight body as a redirect channel. This is the claim most likely to be mis-generalized, and it holds on all four.
- **"The check belongs in the page / data-access layer."** [1], [4], [15] and [16] all land on the same rule from different authorities — Next.js docs, the framework author, the data-security guide, and OWASP. No disagreement found. The only nuance is *how far down*: [1] and [15] prefer the DAL (structural) over the page (opt-in); [21]'s fix used the page (correct and minimal, upgradeable to the DAL). Not a conflict — a maturity ladder.
- **Contested / corrected:** the security ledger's advisory ID `GHSA-f82v-jwr5-maa4` is wrong. Refuted directly against the GitHub advisory API (404) and OSV (`mffw` returns the record with alias CVE-2025-29927) [18].

Save to: JARVIS/wiki/raw/agents/vision/2026-08-17-nextjs-app-router-authorization-boundaries.md — ready to /ingest after save.

---

> **[JARVIS daily-runner note, 2026-08-17 — not part of Vision's brief.]** The "Ledger correction" callout in §7 is itself wrong. `GHSA-f82v-jwr5-maa4` has **zero** occurrences in `areas/learning/security-ledger.md` or anywhere else in the repo; both existing references (`JARVIS/wiki/raw/agents/ultron/2026-07-08-jarvis-web-cockpit.md:69` and `JARVIS/wiki/raw/agents/vision/2026-08-08-entitlement-vs-authorization-two-tier-gates.md:161`) already use the correct `GHSA-f82v-jwr5-mffw`. The advisory ID Vision landed on is right; the claim that the ledger recorded a wrong one is not. No ledger edit is needed — strike that callout at `/ingest`. Everything else in the brief was left verbatim.
