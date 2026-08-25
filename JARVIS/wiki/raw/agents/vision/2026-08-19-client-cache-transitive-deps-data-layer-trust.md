---
agent: vision
query: the trust surface of the client-side data layer - browser caches that hold authorized rows across a session boundary, and the transitive dependency graph that arrives with a charting/table library
date: 2026-08-19
mode: dossier
domain: stack-internals
top_finding: "A client-side server-state cache is an authorization artifact, and the cost nobody prices at adoption time is the clear-on-session-change wiring. Measured: `@tanstack/query-core@5.101.4` `removable.js:19-21` keeps a query's data resident for `gcTime` = 5 minutes after its last observer unmounts (client default), and `queryClient.clear()` (`queryClient.js:296`) is opt-in - nothing in the library binds cache lifetime to a session. Worse, the official companion `@tanstack/query-sync-storage-persister@5.101.4` (`build/modern/index.js:6`) serializes the ENTIRE cache to `storage.setItem('REACT_QUERY_OFFLINE_CACHE', ...)` with no session key, no tenant key and no expiry tied to auth - one import turns every authorized row into origin-scoped, restart-surviving plaintext. Kenneth's three surfaces are clean today and the reason is worth naming precisely: zero hits for `localStorage` / `sessionStorage` / `indexedDB` across `jarvis-ui/apps/web`, `auctus-portal` and `wall-street-os` (grep, 2026-08-19), and auctus-portal has no client-side data layer at all - every `/portal/*` page is a `force-dynamic` Server Component, the only client component is `PortalNav.tsx` which receives two integers as props. Its logout is `<form action=/api/auth/logout method=post>` (`app/portal/layout.tsx:29`), a full-document navigation that destroys the JS heap and the Next Router Cache with it - a real security property that is a SIDE EFFECT of an implementation choice, not a control; switching that form to a client-side `router.push()` would silently retain the Router Cache across the session change. The server side is already right: `sessionEpoch` in `lib/session.ts:22` gives server-side revocation independent of signature validity, and `next@15.5.23` emits `Cache-Control: private, no-cache, no-store, max-age=0, must-revalidate` for every `revalidate: 0` page (`dist/server/lib/cache-control.js:12-17`) with `experimental.staleTimes.dynamic` defaulting to 0 (`dist/server/config-shared.js:201-204`). On the dependency axis, the right metric is not package count but publisher count: `recharts@3.10.1` resolves to 42 lockfile entries owned by 38 distinct npm maintainer accounts - `victory-vendor` alone has 9, and its entire job is repackaging d3 as CJS. Install-time surface is zero: 0/42 packages declare an install script, 0 are deprecated, 42/42 carry integrity hashes, and a full-tree OSV walk at resolved versions returned 0 advisories on 42/42. The injection finding is real but narrow: `recharts@3.10.1`'s own prop filter `svgPropertiesAndEvents()` (`es6/util/svgPropertiesAndEvents.js:9-21`) admits `dangerouslySetInnerHTML` onto the raw `<text>` element, because it is literally `EventKeys[0]` in `excludeEventProps.js:1` despite not being an event - verified by executing the filter. That is a prop-controlled footgun, not a data-controlled sink: chart values render as `<tspan>{words}</tspan>` (`es6/component/Text.js:263-280`), React-escaped, and recharts ships zero `foreignObject`. Kenneth's scraped deal data (`deals.json` title/subtitle/notes) renders as JSX children in `DealCard.tsx:239,260` and is safe. The one latent sink in his own code is `lib/qr.ts:374-379`, which string-concatenates four values into SVG attributes with no escaping - safe today only because all four call-site arguments are literals."
applies_to: [auctus, jarvis, alt-ego, general]
connects_to: [2026-07-30-shape-validation-at-trust-boundaries, 2026-08-09-version-range-lockfile-node-modules-drift, 2026-07-15-dependency-supply-chain-lockfile-scanners, 2026-08-06-app-level-multi-tenancy-fail-closed-tenant-resolution, 2026-06-06-input-validation-vs-output-encoding, 2026-05-31-nextjs-server-client-data-leak-boundary, 2026-06-13-http-caching-cdn-nextjs, 2026-08-17-shadcn-radix-vs-handrolled-component-ownership, auctus-systems-and-ops, jarvis, library-drift-governance]
---

# The Client-Side Data Layer as a Trust Surface

Stark's 2026-08-18 brief answered *is this library useful*. This one answers *what does this library do to my authorization model, and who can push code into my bundle*. Those are orthogonal questions, and the second does not go away when the answer to the first is "adopt none" — because the day a real chart or a real grid is specced, the trust properties are what should decide the pick, and they are not in any README.

**One-line verdict: today's posture is correct by accident, not by control.** Nothing persists authorized data past a session boundary on any of Kenneth's three surfaces, and the mechanisms guaranteeing that are (a) the total absence of a client-side cache and (b) a `<form method="post">` logout that performs a full-document navigation. Both are implementation details that a routine refactor would remove without any test failing.

---

## `VERIFY:`

The three claims worth an adversarial pass, ordered by cost-if-wrong:

1. **`@tanstack/query-sync-storage-persister` writes the whole query cache to `localStorage` under a fixed key with no session binding.** — CONFIRMED, source-read.
2. **`recharts@3.10.1` lets `dangerouslySetInnerHTML` survive its own prop filter onto a `<text>` element.** — CONFIRMED, executed.
3. **Nothing in Kenneth's three surfaces persists fetched data past a session boundary.** — CONFIRMED by grep for the storage APIs; **INFERRED** for the Next Router Cache, where I read the mechanism but did not run the server.

### CONFIRMED — measured, source-read, or API-queried on 2026-08-19

| # | Claim | Evidence |
|---|---|---|
| C1 | **Zero browser-persistence calls across all three surfaces.** `grep -rn -E "localStorage\|sessionStorage\|indexedDB\|IndexedDB\|document\.cookie"` over `JARVIS/jarvis-ui`, `auctus-portal`, `wall-street-os` (`--include=*.ts,*.tsx,*.js`, excluding `node_modules`, `.next`): **0 hits, all three.** | command output |
| C2 | **auctus-portal has no client-side data layer to secure.** Every route under `app/portal/` and `app/admin/` declares `export const dynamic = "force-dynamic"` (8 files). The only `"use client"` component in the app is `components/PortalNav.tsx`, and it receives `pendingDocs`/`unreadMessages` as **numbers**, not records. There is no `fetch` in any client component. | file read |
| C3 | **The portal's logout is a full-document navigation, not a client-side one.** `app/portal/layout.tsx:29` and `app/admin/layout.tsx:35` are both `<form action="/api/auth/logout" method="post">`. `app/api/auth/logout/route.ts` returns a **303** redirect and expires both cookies with `maxAge: 0`. It is POST-only, with the comment *"POST-only so a scanner or an `<img>` tag can't sign anyone out"* — i.e. CSRF-aware by design. | file read |
| C4 | **The portal already has server-side session revocation.** `lib/session.ts:22-23`: `if (client.sessionEpoch !== session.epoch) return null;` with the comment *"Signature validity is not enough on its own."* Every request re-reads the client record from the store rather than trusting the cookie's contents beyond the id. | file read |
| C5 | **`next@15.5.23` default `experimental.staleTimes` is `{ dynamic: 0, static: 300 }`.** | `node_modules/next/dist/server/config-shared.js:201-204` |
| C6 | **A `revalidate: 0` (i.e. `force-dynamic`) page emits `Cache-Control: private, no-cache, no-store, max-age=0, must-revalidate`.** | `node_modules/next/dist/server/lib/cache-control.js:12-17` — `if (revalidate === 0) return 'private, no-cache, no-store, max-age=0, must-revalidate'` |
| C7 | **The portal ships a real CSP and clickjacking/sniffing headers on every path.** `next.config.ts` `headers()`: `default-src 'self'`, `connect-src 'self'`, `frame-ancestors 'none'`, `form-action 'self'`, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`. `script-src` carries `'unsafe-inline'` (Next's bootstrap). Downloaded files are served `cache-control: private, no-store` (`app/api/files/[docId]/route.ts:37`). | file read |
| C8 | **`recharts@3` resolved tree = 42 lockfile entries.** `npm i --package-lock-only --ignore-scripts recharts@3` in a clean scratch package. Includes `recharts@3.10.1` itself plus the auto-installed peers `react@19.2.8`, `react-dom@19.2.8`, `react-is@19.2.8`, `scheduler@0.27.0`. **Net-new to jarvis-ui = 37 packages.** | lockfile |
| C9 | **0/42 packages declare an install script. 0/42 are deprecated. 42/42 carry an `integrity` hash.** | lockfile walk (`hasInstallScript`, `deprecated`, `integrity`) |
| C10 | **Full-tree OSV walk: 0 advisories on 42/42 packages at resolved versions.** `POST api.osv.dev/v1/query` per `{name, version}`, npm ecosystem, 2026-08-19. Includes `immer@11.1.18`, `@reduxjs/toolkit@2.12.0`, `es-toolkit@1.51.0`, `victory-vendor@37.3.6`, all 11 `d3-*`. | API output, 42 lines |
| C11 | **38 distinct npm maintainer accounts can publish into the recharts tree.** Union of `maintainers[]` from `registry.npmjs.org` for all 42 packages. `victory-vendor` = **9** accounts; `@reduxjs/toolkit`, `redux`, `reselect` = **6** each; `recharts` itself = **3** (`nikolasrieble`, `ckifer`, `corkscreewe`). | registry API |
| C12 | **`recharts@3.10.1`'s prop filter admits `dangerouslySetInnerHTML`.** `es6/util/svgPropertiesAndEvents.js:9-21` admits a key if `isSvgElementPropKey(key) \|\| isDataAttribute(key) \|\| isEventKey(key)`. `isEventKey` is backed by `EventKeys` in `excludeEventProps.js:1`, whose **first element is the string `'dangerouslySetInnerHTML'`** — not an event. Executed: `svgPropertiesAndEvents({dangerouslySetInnerHTML:{__html:'<img src=x onerror=alert(1)>'}, fill:'#fff', bogus:1})` → `{"dangerouslySetInnerHTML":{"__html":"<img src=x onerror=alert(1)>"},"fill":"#fff"}`. `isSvgElementPropKey('dangerouslySetInnerHTML')` → `false`; `isEventKey(...)` → `true`. | executed in node |
| C13 | **`href` and `xlinkHref` are both in recharts' SVG attribute allowlist.** `isSvgElementPropKey('href')` → `true`, `isSvgElementPropKey('xlinkHref')` → `true` (`svgPropertiesNoEvents.js`, `SVGElementPropKeys`). | executed in node |
| C14 | **Chart text content is React-escaped, and recharts ships no `foreignObject`.** `es6/component/Text.js:263-280` renders `React.createElement("text", {...svgPropertiesAndEvents(textProps)}, wordsByLines.map(... React.createElement("tspan", {...}, words)))` — the label value is a **child**, not an attribute. `grep -rn foreignObject es6/` → **0 hits**. | file read + grep |
| C15 | **`@tanstack/query-core@5.101.4` client `gcTime` default = 5 min.** `build/modern/removable.js:19-21`: `newGcTime ?? (isServer() ? Infinity : 5 * 60 * 1e3)`. `queryClient.clear()` exists at `build/modern/queryClient.js:296`; `removeQueries` :118, `resetQueries` :126, `invalidateQueries` :148 — all opt-in, none session-aware. | source-read |
| C16 | **`@tanstack/query-sync-storage-persister@5.101.4` serializes the whole cache to a fixed storage key.** `build/modern/index.js:6` → `key = 'REACT_QUERY_OFFLINE_CACHE'`; `trySave` → `storage.setItem(key, serialize(persistedClient))` where `serialize` defaults to `JSON.stringify`. No session id, no tenant id, no auth-bound expiry anywhere in the module. | source-read |
| C17 | **jarvis-ui binds to loopback and has no authorization layer at all.** `apps/web/package.json`: `"dev": "next dev -p 3001 -H 127.0.0.1"`, `"start": "next start -p 3001 -H 127.0.0.1"`. `grep -rn "cookies()\|getServerSession\|auth("` across `app/`, `components/`, `lib/` → **0 hits**. No `middleware.ts` anywhere. | file read + grep |
| C18 | **jarvis-ui has 8 `dangerouslySetInnerHTML` sites; all 8 are clean.** 6 pass through `renderMarkdownSafe` (`brief/page.tsx:87`, `InterviewConsole.tsx:90`, `AskKenny.tsx:124`, `CommentaryPanel.tsx:141`, `PodcastPanel.tsx:61`, and `LearnClient.tsx:295` via `LearnClient.tsx:125`); `TrainClient.tsx:169` renders `variantHtml`/`fallbackHtml` which are produced server-side by `renderMarkdownSafe` at `app/train/page.tsx:17,30`; `ReelsClient.tsx:462` renders a locally-generated QR SVG. | grep + trace |
| C19 | **`renderMarkdownSafe` is escape-first, not sanitize-after.** `lib/markdown.mjs`: `escapeHtml()` runs over the entire source before any tag emission, then a fixed tag whitelist is generated from markdown syntax only. `safeHref()` rejects any scheme outside `http`/`https`/`mailto` and rejects any URL containing a control char. Zero dependencies, pure string-in/string-out. | source-read |
| C20 | **`lib/qr.ts:374-379` interpolates four values into SVG attribute positions with no escaping.** `width="${size}" height="${size}" viewBox="0 0 ${dim} ${dim}"`, `fill="${light}"`, `fill="${dark}"`. The QR **payload** (`text`) is never interpolated — it only feeds `qrMatrix(text)` and emerges as a boolean grid rendered into a `d` path of `M{x},{y}h1v1h-1z` segments. Sole call site `ReelsClient.tsx:433` passes literals. | source-read |
| C21 | **`deals.json` third-party text renders as JSX children.** 860 deals; `title`, `subtitle`, `notes` are scraped/sourced free text (sample record carries mojibake `Â·` — evidence that untrusted bytes pass through un-normalized). `DealCard.tsx:239` renders `{deal.title \|\| "—"}`, `:260` renders `{deal.subtitle}` — React children, escaped. Every other use is a `title=` tooltip attribute, also escaped. | file read |

### INFERRED — reasoned from source, not observed at runtime

- **(inference)** With `staleTimes.dynamic: 0` (C5) and **zero `loading.tsx` files anywhere in jarvis-ui** (`find -name loading.tsx` → none) and none in the portal, Next 15's `<Link>` prefetch for a `force-dynamic` route has nothing renderable to cache — the router will not reuse a dynamic segment from the prefetch cache. **What would settle it:** `curl -H 'RSC: 1' -H 'Next-Router-Prefetch: 1' -b '<session cookie>' http://localhost:3042/portal/messages` against a running build, and inspect the flight payload for message bodies. Same methodology as Ultron's `/portal` re-verification.
- **(inference)** A full-document navigation destroys the Router Cache because that cache lives in the client router's in-memory reducer state (`dist/client/components/router-reducer/`), which does not survive a document unload. I read the module layout, not a heap dump.
- **(inference)** bfcache: `Cache-Control: no-store` (C6) is the strongest available signal against back-button restoration of a signed-out page, but the behavior is engine- and version-specific and I did **not** verify it in a browser. Treat "back after logout cannot show portal data" as **unverified**.

### NOT VERIFIED — say so rather than split the difference

- I did **not** re-measure any bundle byte count. Stark's 107,282 B gzip for recharts@3 stands on stark's harness, unreviewed here; bytes are not this brief's axis.
- I did **not** audit `wall-street-os`'s `next-auth` session handling. C1 (no browser storage) is the only claim I make about it.
- I did **not** walk the transitive graph of `@tanstack/react-table@9` or `@tanstack/react-virtual@3` for maintainer counts — only recharts, because it is the only candidate with a graph large enough for the metric to matter.
- **Zero WebSearch / WebFetch calls.** Everything here is local filesystem, installed package source, `registry.npmjs.org`, or `api.osv.dev`. Flip side: no upstream issue threads, no maintainer statements, no CVE narrative — a known-but-unadvised behavior in recharts or TanStack Query would not have been visible to me.

---

## 1. A client-side cache is an authorization artifact

The framing that makes this tractable: **a fetched row is authorized at the moment the server issued it, for the principal the server believed was asking.** A cache extends that row's life past the moment. Every cache therefore inherits an obligation the fetch layer never had — to notice when the principal changes and invalidate accordingly. Libraries in this category almost universally decline that obligation, because it is an application concern and they are trying to be application-agnostic.

TanStack Query is the honest case study, and honest in the pejorative sense — its docs are correct and its defaults are wrong for a multi-principal app:

| Mechanism | Default (verified) | Authorization consequence |
|---|---|---|
| `gcTime` | `5 * 60 * 1000` ms on client, `Infinity` on server (`removable.js:19-21`) | Authorized rows stay resident **5 minutes after the last component using them unmounts.** Unmounting is not logging out; navigating away is not logging out. |
| `staleTime` | `0` | Data is refetched on remount — but the **stale copy renders first**, from cache, before the refetch resolves. Post-logout that render happens with no server round-trip to stop it. |
| `queryClient.clear()` | exists (`queryClient.js:296`), never called by the library | Clearing the cache is a thing **you** must remember on every auth transition. |
| `QueryClient` instance lifetime | app-root React state / module singleton | Survives every client-side navigation, including the one after a logout if logout is client-side. |
| Persister (`query-sync-storage-persister`) | key `REACT_QUERY_OFFLINE_CACHE`, `JSON.stringify` (`index.js:6`) | Writes the **entire** cache to whatever `storage` you hand it. No session key, no tenant key, no auth-bound TTL. |

That last row is the one that matters. The moment you add offline support or "instant load on refresh," you have moved every row the server ever authorized for this principal into origin-scoped plaintext that survives tab close, browser restart, and logout, readable by any script executing on the origin. **`localStorage` has exactly one access-control dimension — the origin.** No notion of user, session, tenant, or expiry. Putting authorized data there is a deliberate downgrade of your authorization model to "whoever controls this browser profile," and it happens via one import statement in a file about performance.

The correct wiring, if a cache is ever adopted:

1. `queryClient.clear()` on **every** auth transition — logout, magic-link re-auth, account/tenant switch. Not `invalidateQueries` (which refetches, i.e. keeps the keys and their stale data) — `clear()`.
2. Include the principal in the query key: `['messages', clientId]`, never `['messages']`. Then a tenant switch cannot serve the previous tenant's rows even if step 1 is missed. This is the client-side mirror of `[[2026-08-06-app-level-multi-tenancy-fail-closed-tenant-resolution]]` — **the tenant must be a required component of the identity, not an ambient assumption.**
3. Never persist to `localStorage`/`sessionStorage`. If offline is a genuine requirement, the persisted blob must be keyed by session id and dropped on any epoch change — which is enough work that you should first ask whether offline is actually a requirement.

Note the ordering: (2) is the structural fix, (1) is the operational one. A brief that only says "call `clear()` on logout" is describing a control that fails the first time someone adds a new auth transition and forgets. Keying by principal makes the failure **unrepresentable** — the same escape-first philosophy `lib/markdown.mjs` already uses against XSS, applied to cache identity.

---

## 2. What Kenneth's surfaces actually do today

### auctus-portal — the interesting case, clean for a structural reason

**There is no client-side data layer.** All eight `/portal/*` and `/admin/*` pages are `force-dynamic` Server Components (C2). No client component in the app fetches anything. `PortalNav.tsx` — the sole `"use client"` file — takes two integers. So the entire "cached authorized rows in the browser" question reduces, on this surface, to one question about the Next Router Cache, and the answer is a stack of independent defenses:

- **Server:** `currentClient()` re-reads the record from the store on every request and rejects on `sessionEpoch` mismatch (C4). This is the right shape and it is what makes the rest of the stack recoverable — **the server can revoke unilaterally**, without depending on any client-side cleanup succeeding. Compare `[[2026-05-26-jwt-vs-sessions-supabase-nextjs]]`: a signature-only check makes revocation impossible until expiry.
- **HTTP:** every dynamic page emits `private, no-cache, no-store, max-age=0, must-revalidate` (C6); file downloads add their own `private, no-store` (C7).
- **Router Cache:** `staleTimes.dynamic: 0` (C5) — dynamic segments are not reused. With no `loading.tsx` anywhere, there is no partial-prefetch shell to hold either *(inference)*.
- **Heap:** the logout form is a document POST → 303 (C3). The JS context, the router reducer state, and the Router Cache all die with the document.

**The load-bearing observation is that the last one is not a control.** Nothing in the codebase asserts "logout must be a full navigation." Nobody wrote a test for it. It reads like a styling choice — a `<form>` inside a header. Convert it to a `"use client"` button doing `await fetch('/api/auth/logout', {method:'POST'}); router.push('/')` — which is exactly what anyone would do the moment they want a loading spinner on the sign-out button — and the Router Cache, the React tree, and any future client-side cache all survive the session change. The server would still refuse the next request (C4), so this is not an exploitable hole today. It is a **latent** one: the property is real, the guarantee is accidental, and the refactor that removes it looks like a UX improvement.

**Concrete recommendation, cheap:** put a comment on `app/portal/layout.tsx:29` in the same voice as the ones already there (`lib/session.ts`, the logout route and `next.config.ts` all carry excellent why-comments). Something like: *"Document POST, not a client-side fetch + router.push. The full navigation is what tears down the Router Cache and every client cache on sign-out. If this becomes a client-side button, explicit cache teardown becomes mandatory."* That is the whole fix. One comment, and it converts an accident into a documented invariant.

### jarvis-ui — no authorization model, so the cache question is moot; the injection question is not

`jarvis-ui` binds `-H 127.0.0.1` and contains **zero** authorization code (C17). There is no principal, so there is no such thing as a cached authorized row. **The loopback bind is the entire authorization boundary.** The three module-level caches that do exist (`lib/markets.ts:140` `avCache`, `:416` `tvCache`, `:758` `crumbCache`) live on the **server**, hold upstream market-data responses, and are not per-user because there are no users.

The consequence to internalize rather than the finding to fix: **the moment jarvis-ui is reachable from anything but loopback, every one of its API routes is anonymous-readable** — the pipeline with 860 sourced deals, the network CRM, the goals board. Given the Tailscale layer already in the stack, "proxy the cockpit for phone access" is a one-line change with total authorization collapse behind it. That belongs in `/board`, not a code fix, but it should be written down where the proxy decision gets made.

`jarvis-ui` is also where the real HTML sinks are — eight of them (C18) — and all eight are clean. `renderMarkdownSafe` (C19) is genuinely good work: escape-first means the XSS class is *unrepresentable* rather than filtered, which is the distinction `[[2026-06-06-input-validation-vs-output-encoding]]` draws, and the `safeHref` scheme allowlist closes the `javascript:`/`data:` half. It also has the property that matters most in a system where agents write the markdown: it treats agent output as untrusted by default, the posture `[[2026-07-31-fail-closed-gates-over-llm-written-data]]` argues for.

The one thing to watch is `lib/qr.ts:374-379` (C20). It is an SVG **string builder** feeding `dangerouslySetInnerHTML` at `ReelsClient.tsx:462`, interpolating `size`, `dim`, `light`, `dark` straight into attribute positions with no escaping. A `"` in `dark` closes the attribute. It is safe **only** because the single call site passes hardcoded literals — a property of the caller, not of the function. If a theme picker ever feeds a color in, or a second caller appears, that is an XSS. Two-line fix: reject anything not matching `/^#[0-9a-fA-F]{3,8}$/` for the colors and coerce the numerics with `Number()`.

### wall-street-os

No browser storage (C1), six exact-pinned dependencies, no data-dense surface. Nothing in this brief applies until it grows one. Its exact-pinning is the posture the other two should copy — `[[2026-08-09-version-range-lockfile-node-modules-drift]]`, and see §3 for a one-day demonstration of why.

---

## 3. The transitive graph — count publishers, not packages

Stark's "42 packages, and it installs Redux" is directionally right and needs two corrections plus one reframe.

**Correction 1 — the count includes React.** 42 is the total lockfile entry count for a clean `recharts@3` install, including `recharts` itself plus the auto-installed peers `react@19.2.8`, `react-dom@19.2.8`, `react-is@19.2.8`, `scheduler@0.27.0`. Kenneth already has all four. **Net-new to jarvis-ui is 37 packages** (C8). Still large; not 42.

**Correction 2 — there is no `lodash`.** The premise handed to me asked about "lodash/d3-* subpackages." `recharts@3.10.1` ships **`es-toolkit@1.51.0`**, a lodash-API-compatible replacement from the Toss org, not lodash. `lodash` was a `recharts@2` dependency. If a lodash advisory is what you're watching for, you're watching the wrong tree — and `es-toolkit` is published by `toss-build-bot` / `raon0211` / `toss-public`, a **completely different trust anchor** from lodash's.

**Correction 3, and it is the cheapest lesson here.** Stark measured `immer@11.1.17` on 2026-08-18. I resolved `immer@11.1.18` on 2026-08-19. **One day, one caret, one version drift** — in the one package in the tree with any OSV history at all. That is `[[2026-08-09-version-range-lockfile-node-modules-drift]]` demonstrated live at 24-hour resolution, and it is the argument for exact-pinning stated better than prose could.

### The reframe: 38 publishers, not 42 packages

A dependency's runtime trust surface is not how many folders land in `node_modules`. It is **how many npm accounts can publish code that ends up executing on your origin, with your session cookie in scope.** For `recharts@3.10.1` that number is **38** (C11):

| Package | Maintainer accounts | Note |
|---|---|---|
| `victory-vendor` | **9** | `sarmeyer`, `mariano-formidable`, `ryan.roemer`, `formidable-owner`, `formidablelabs`, `sarahformidable`, `ceceppa`, `victory-ci`, `beccanelson` |
| `@reduxjs/toolkit`, `redux`, `reselect` | **6** each | overlapping Redux org accounts |
| `react-redux`, `redux-thunk` | **5** each | same org |
| `recharts` | **3** | `nikolasrieble`, `ckifer`, `corkscreewe` |
| `es-toolkit` | **3** | includes a bot account, `toss-build-bot` |
| 11 × `d3-*` | 2 each | `mbostock`, `recifs` |
| 9 × `@types/d3-*` | 1 | `types` (DefinitelyTyped bot) |
| `react`, `react-dom`, `react-is`, `scheduler` | 2 | `fb`, `react-bot` — already trusted |
| `clsx`, `decimal.js-light`, `internmap`, `tiny-invariant`, `use-sync-external-store` | 1 each | single-maintainer packages |

**Net-new publisher trust ≈ 34 accounts** after removing React's two and the DefinitelyTyped bot. Every one is an account whose npm 2FA posture, email security and CI token hygiene you have now taken a dependency on, in order to draw a line.

`victory-vendor` deserves a specific callout. It is not a charting library and not a d3 library — it is a **repackaging shim** whose only purpose is re-exporting d3 in CJS form for Victory's build. Recharts depends on it to get d3. So the path by which d3 code reaches Kenneth's bundle runs `recharts → victory-vendor → d3-*`, and the middle hop is a build-tooling artifact from a different company with **nine** publish-capable accounts. It is the highest publisher-count node in the tree and the one nobody would think to audit, because it is not a package anyone chose. That is the concrete shape of the risk `[[2026-07-15-dependency-supply-chain-lockfile-scanners]]` names abstractly.

### What is *not* wrong with the tree

Be precise about severity, because "42 packages" invites a lazy read:

- **0/42 packages declare an install script** (C9). The `npm install` step for recharts executes **no** third-party code. The `--ignore-scripts` hygiene from `[[2026-06-27-npm-electron-install-time-supply-chain]]` costs nothing here because there is nothing to ignore. Materially better than the shadcn CLI, which was the reject-driver in `[[2026-08-17-shadcn-radix-vs-handrolled-component-ownership]]`.
- **0/42 deprecated, 42/42 with integrity hashes** (C9) — `npm ci` is reproducible and SRI-verified.
- **0 advisories on 42/42** at resolved versions (C10), full-tree walk, not just direct dependencies.

So the accurate statement is: **install-time surface is zero, known-vulnerability surface is zero; the surface is ~34 new publisher accounts whose code executes at runtime in your origin, forever, on every page that renders a chart.** A real cost — just a different one from what "42 packages" implies.

---

## 4. Chart and table rendering as an injection surface

### The finding

`recharts@3.10.1` filters props before spreading them onto raw SVG elements — good design, and the allowlist (`SVGElementPropKeys`, ~300 entries) is thorough. But `svgPropertiesAndEvents()`, the variant used for interactive elements, admits a key if it passes **any** of three predicates, and the third — `isEventKey` — is backed by a list named `EventKeys` whose **first element is `'dangerouslySetInnerHTML'`** (C12). It is not an event. Someone building the "props React lets you pass to a DOM element that aren't SVG attributes" list included it and named the list after the other 200 entries.

Executed against the shipped build:

```
isEventKey('dangerouslySetInnerHTML')            -> true
isSvgElementPropKey('dangerouslySetInnerHTML')   -> false
svgPropertiesAndEvents({ dangerouslySetInnerHTML: {__html: '<img src=x onerror=alert(1)>'}, fill:'#fff', bogus:1 })
  -> {"dangerouslySetInnerHTML":{"__html":"<img src=x onerror=alert(1)>"},"fill":"#fff"}
```

`Text.js:263` spreads that result directly onto `React.createElement("text", ...)`. So a `dangerouslySetInnerHTML` passed to a recharts `<Text>` reaches the DOM element.

The library's authors clearly know this is a hazard: `XAxis.js:116` and `YAxis.js:113` **explicitly destructure `dangerouslySetInnerHTML` out** via `_excluded2` before spreading, and it appears in `Omit<...>` in five `.d.ts` definitions. The defense exists per-component and is not centralized.

### Scoping it honestly — footgun, not data path

**Your chart data cannot reach this sink.** To exploit it an application developer must explicitly write `dangerouslySetInnerHTML={{__html: attackerString}}` on a recharts component — at which point the library is not the problem. The severity is: *recharts will not catch you doing something dangerous, in a place where its sibling components will.* Worth knowing; not a reportable vulnerability.

**The data path is genuinely safe** (C14). Labels, ticks and tooltip values render as `<tspan>{words}</tspan>` — React **children**. React's escaping for children is not string escaping; it creates a DOM text node. `document.createTextNode` cannot produce markup, in any namespace. That answers the SVG-boundary question directly: **React's default escaping fully covers SVG `<text>`, because the mechanism is node creation rather than serialization.** And recharts ships **zero** `foreignObject` — the one SVG element that reopens the HTML parser inside an SVG document — so there is no path from a chart value into HTML parsing at all.

Two residual notes:
- `href` and `xlinkHref` are both in the SVG allowlist (C13). If a future recharts version renders an `<a>` inside a chart, a data-driven `href` becomes a `javascript:` sink. Not reachable today; note it for a version bump.
- Recharts already defends one adjacent case: `Text.js:268` does `fill.includes('url') ? DEFAULT_FILL : fill`, refusing a `fill="url(#...)"` reference from untrusted props. Evidence the maintainers think about this class.

### Kenneth's data

`deals.json` `title` / `subtitle` / `notes` are attacker-influencable — scraped from third-party pages, and the sample record's mojibake (`Bruno Ricciotti Â· CEO`) proves untrusted bytes traverse the pipeline without normalization. They render as JSX children (C21). Safe. Every other use is a `title=` attribute, also escaped.

Two things follow. First, if a table library is ever adopted, **the rule is: cell renderers return React children, never HTML strings.** A `cell: row => \`<b>${row.title}</b>\`` that gets `dangerouslySetInnerHTML`'d is the entire vulnerability, and it is the shape every "make this cell bold" ticket naturally takes. Second, the mojibake is a smaller finding belonging to `[[2026-07-30-shape-validation-at-trust-boundaries]]` and `[[2026-08-04-unicode-security-human-review-controls]]`: if UTF-8 is being mis-decoded at ingest, then bidi overrides, zero-width joiners and confusables are also passing through unexamined into a surface Kenneth reads to make call decisions. Escaping stops XSS; it does not stop a business name that *renders* as something other than what it is.

---

## 5. Verdict

**On the cache axis:** no code change needed; one comment needed. The portal's clean posture rests on a `<form method="post">` that nobody has documented as load-bearing. Write it down (§2). If a client-side cache is ever adopted anywhere, the non-negotiables are: principal in every query key, `clear()` on every auth transition, and **never** a `localStorage` persister.

**On the dependency axis:** stark's reject stands, but for a sharper reason than package count. Install-time surface is zero and advisory surface is zero; the actual cost is **~34 new npm publisher accounts with permanent runtime code execution on your origin**, routed partly through a repackaging shim (`victory-vendor`, 9 accounts) that nobody deliberately chose. If a chart library is ever needed, the selection criterion should be *publisher count and dependency-graph shape*, not gzip bytes — and `@visx/scale` + `@visx/shape` as primitives is a better shape for that reason, independent of its smaller size.

**On the injection axis:** nothing to fix in Kenneth's rendering today — 8/8 HTML sinks traced clean, escape-first markdown, chart data as JSX children. One two-line hardening worth doing: input-check the colors in `lib/qr.ts:374-379` so its safety stops depending on its single caller.

### Kill conditions

- **The `<form method="post">` logout invariant** — kill check when `app/portal/layout.tsx` next changes. If the sign-out button becomes client-side, the §2 comment is the trigger to add explicit teardown, and this brief is wrong until that teardown exists.
- **`lib/qr.ts` single-caller assumption** — kill the "safe" verdict the moment `qrSvg` has a second call site or any non-literal color argument.
- **The recharts `svgPropertiesAndEvents` finding** — re-verify on any recharts major bump; if `EventKeys[0]` changes, so does the finding.

---

## How this connects to the wiki

- **Strengthens** `[[2026-08-06-app-level-multi-tenancy-fail-closed-tenant-resolution]]` — the client-side mirror: an unkeyed query cache is ambient-tenant resolution in the browser.
- **Strengthens** `[[2026-08-09-version-range-lockfile-node-modules-drift]]` — `immer@11.1.17` → `11.1.18` inside 24 hours, in the one package in the tree with advisory history.
- **Strengthens** `[[2026-07-15-dependency-supply-chain-lockfile-scanners]]` — adds the publisher-count metric; a scanner reporting "0 vulnerabilities" (which `npm audit` did) says nothing about 34 accounts.
- **Strengthens** `[[2026-06-06-input-validation-vs-output-encoding]]` — `renderMarkdownSafe`'s escape-first design as the worked example of making a class unrepresentable.
- **Strengthens** `[[2026-07-30-shape-validation-at-trust-boundaries]]` — the `deals.json` mojibake is a shape-validation gap at the scrape boundary, not a rendering gap.
- **Nuances** `[[2026-06-13-http-caching-cdn-nextjs]]` — adds the two Next 15.5 defaults (`staleTimes.dynamic: 0`, `revalidate:0` → `no-store`) with file:line, plus the point that the Router Cache is heap state, not HTTP cache, so HTTP headers do not govern it.
- **New page worth writing:** `[[client-cache-session-boundary]]` — the general rule (principal in key, clear on transition, never persist authorized data to origin storage), stack-independent.
- **New page worth writing:** `[[dependency-publisher-surface]]` — publisher count as the runtime trust metric, with recharts' 38 as the worked example.

## Where we're uncertain

- The Router Cache claim is source-read, not runtime-observed. The one INFERRED item that a 30-second `curl` would settle.
- bfcache behavior after logout is **unverified** and engine-specific.
- The 38-publisher figure is single-method (registry `maintainers[]`); it undercounts org-token publishers and overcounts bots. Right order of magnitude, not an exact headcount.
- Everything about recharts is pinned to **3.10.1** and everything about Next to **15.5.23**. Both move.

## If Kenneth wants to push further

1. **Settle the Router Cache inference empirically.** Boot the portal, sign in as one client, `curl -H 'RSC: 1' -H 'Next-Router-Prefetch: 1'` each `/portal/*` route with the cookie, and diff flight payloads against HTML bodies. Closes the one INFERRED item and reuses Ultron's `/portal` methodology.
2. **Run the publisher-count metric across the whole fleet**, not just recharts. `jarvis-ui` has 11 runtime deps including `googleapis` and `three`; the number for the current tree is unknown and is a better baseline for any future adoption argument than bytes.

---

## Sources

Accessed 2026-08-19. Tiers: **Tier 1** = source code / official docs / registry + OSV API / measured locally. **Tier 2** = maintainer statements, established practitioner writing, internal prior work. **Tier 3** = community.

1. **[Tier 1 — source-read, installed package]** `auctus-portal/node_modules/next@15.5.23`: `dist/server/config-shared.js:201-204` (`staleTimes: {dynamic:0, static:300}`); `dist/server/lib/cache-control.js:12-17` (`revalidate===0` → `private, no-cache, no-store, max-age=0, must-revalidate`); `dist/build/templates/app-page.js:586`; `dist/client/components/router-reducer/{fetch-server-response.js:45,111-112,164, prefetch-cache-utils.js:206,241-262, create-initial-router-state.js:97}`.
2. **[Tier 1 — source-read, measured locally]** `auctus-portal` working tree: `lib/session.ts:14-27` (`sessionEpoch` check), `app/api/auth/logout/route.ts` (POST-only, 303, `maxAge:0`), `app/portal/layout.tsx:7,29`, `app/admin/layout.tsx:6,35`, `components/PortalNav.tsx`, `next.config.ts` (CSP + headers), `app/api/files/[docId]/route.ts:37`, `package.json`.
3. **[Tier 1 — source-read, measured locally]** `jarvis-ui/apps/web`: `package.json` (`-H 127.0.0.1`), `lib/markdown.mjs` (`escapeHtml`, `safeHref`), `lib/qr.ts:358-380`, `lib/markets.ts:140,416,758`, `components/pipeline/DealCard.tsx:239,260`, `components/markets/CurveBreadth.tsx`, `components/reels/ReelsClient.tsx:431-462`, `components/learn/LearnClient.tsx:125,295`, `app/train/page.tsx:17,30` + `app/train/TrainClient.tsx:58,169`, `app/brief/page.tsx:87`, `components/interview/InterviewConsole.tsx:90`, `components/markets/{AskKenny.tsx:124, CommentaryPanel.tsx:141, PodcastPanel.tsx:61}`.
4. **[Tier 1 — measured locally]** `grep -rn -E "localStorage|sessionStorage|indexedDB|IndexedDB|document\.cookie"` across all three repos, `--include=*.ts,*.tsx,*.js`, excluding `node_modules`/`.next` — 0 hits. `find -name loading.tsx` — 0 hits in both Next apps. `grep -rn "cookies()|getServerSession|auth("` in jarvis-ui — 0 hits, no `middleware.ts`.
5. **[Tier 1 — source-read + executed]** `recharts@3.10.1` (clean scratch install, `--ignore-scripts`): `es6/util/svgPropertiesAndEvents.js:9-21`, `es6/util/excludeEventProps.js:1` (`EventKeys[0] === 'dangerouslySetInnerHTML'`), `es6/util/svgPropertiesNoEvents.js` (`SVGElementPropKeys`, `isSvgElementPropKey`), `es6/component/Text.js:263-280`, `es6/cartesian/XAxis.js:2,116` and `YAxis.js:2,113` (`_excluded2` strips the sink). Filter behavior confirmed by executing `svgPropertiesAndEvents`, `isEventKey`, `isSvgElementPropKey` in node against the shipped `lib/` build.
6. **[Tier 1 — source-read]** `@tanstack/query-core@5.101.4` `build/modern/removable.js:19-21` (gcTime default), `build/modern/queryClient.js:118,126,148,296`. `@tanstack/query-sync-storage-persister@5.101.4` `build/modern/index.js:1-40` (`key = 'REACT_QUERY_OFFLINE_CACHE'`, `storage.setItem(key, JSON.stringify(...))`).
7. **[Tier 1 — tool output]** `npm i --package-lock-only --ignore-scripts recharts@3` → 42 lockfile entries; programmatic walk for `hasInstallScript` (0), `deprecated` (0), `integrity` (42/42). `npm audit` on the same tree: "found 0 vulnerabilities."
8. **[Tier 1 — vendor API]** `api.osv.dev/v1/query` (npm ecosystem), one POST per `{name, version}` for all 42 packages, 2026-08-19 — 0 advisories, 42/42.
9. **[Tier 1 — registry API]** `registry.npmjs.org` package documents for all 42 packages, `maintainers[]` field, 2026-08-19 — 38 distinct accounts; per-package breakdown in §3.
10. **[Tier 1 — measured locally]** `JARVIS/areas/auctus/lambo/deals.json` — 860 records; field shape and mojibake evidence read from record `bond-new-york`.
11. **[Tier 2 — internal prior work]** `JARVIS/wiki/raw/agents/stark/2026-08-18-data-dense-ui-tables-server-state-charts-virtualization.md` — the utility-axis "adopt none" verdict this brief builds past; source of the unreviewed gzip figures and of the `immer@11.1.17` datum corrected in §3.
12. **[Tier 2 — internal prior work]** `JARVIS/wiki/raw/agents/vision/2026-08-17-shadcn-radix-vs-handrolled-component-ownership.md` — the install-time-execution surface framing, contrasted in §3.
13. **[Tier 2 — internal prior work]** `bin/loops/lessons/vision-briefs.md` `les-00001` — status-code-is-not-an-auth-gate; applied in §5's follow-up as the body-diff methodology for settling the Router Cache inference.
14. **[Tier 2 — internal policy]** `JARVIS/CLAUDE.md` §6 — pin versions, prefer official sources, ultron audits before anything lands.

### Triangulation notes

- **"Nothing persists authorized data past a session boundary"**: converges from three independent directions — the storage-API grep (0 hits, all three repos), the architectural read (portal has no client fetch at all), and the Next source (`staleTimes.dynamic:0` + `revalidate:0` → `no-store`). The fourth leg, a live flight-payload diff, is not done and is the named follow-up. No source disagrees; the residual risk is that all three legs are static analysis.
- **"recharts admits `dangerouslySetInnerHTML`"**: source-read (`svgPropertiesAndEvents.js` + `excludeEventProps.js`) and runtime execution agree exactly. The counter-evidence — `XAxis`/`YAxis` stripping it, five `.d.ts` `Omit<>`s — does not contradict the finding; it shows the defense is per-component rather than centralized, which is precisely what makes the generic `Text` path the gap.
- **"38 publishers"**: single-method (registry `maintainers[]`). Undercounts anyone publishing via an org token rather than a listed maintainer account; overcounts bots (`types`, `react-bot`, `toss-build-bot`, `victory-ci`, `formidable-owner`). Treat 38 as the right order of magnitude, not an exact headcount.
