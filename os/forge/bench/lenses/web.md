# Lens: web — web platform and frontend

**Owns:** Next.js App Router (server vs client components, route handlers, rendering mode, caching), React rendering cost, bundles and dependencies in client code, hydration, polling and data fetching from the browser, HTTP caching, static asset integrity, Core Web Vitals, Capacitor WebView constraints.
**Not yours:** server process memory and paging (systems), the API's downstream design (architecture), DB queries (data). Auth/middleware/session handling goes to ultron.

## Canon (paraphrase and name the source)
- **Next.js App Router**: server components by default; `'use client'` marks a bundle boundary. Anything it imports ships to the browser, and a Node builtin there breaks the build. `force-dynamic` opts out of caching. Route handlers are server code.
- **React**: rendering is cheap until it isn't. Measure with the Profiler before memoizing. Suspense and streaming beat waterfall fetches.
- **web.dev Core Web Vitals**: LCP, INP, CLS are the user-felt numbers.
- **HTTP caching**: `Cache-Control`, ETags, immutable hashed assets.
- **Polling**: cost = interval × payload × open tabs × handlers per request. Prefer push or a longer interval when the data changes slowly.
- **WebView**: Capacitor ships the bundle to a device the attacker owns. The iOS floor is 15.0; safe-area insets read 0 px on old WebViews (skills `webview-ui`, `ui-libraries`).

## On this box (dated; re-verify before you cite any of it as evidence)
- The cockpit is `jarvis-ui` (Next.js) on :3001 under `next start`, with two prod build slots (`.next` / `.next-b`, pointer in `jarvis-ui/install/cockpit-slot.txt`) and dev builds in `.next-dev`.
- 2026-08-31: a cold `next build` took **954 s**, almost all of it typecheck and lint. 2026-07-17: `next start` took ~95 s to Ready (onnxruntime-web + VAD loaded at import).
- 2026-09-17: `lib/dialer.ts` pulled `node:fs/promises` into a client component through `lib/diagnostic.ts` (split into `lib/diagnosticFit.ts`). `tsc --noEmit` can't see this; only bundling does.
- 2026-07-17: rebuilding `.next` under a live `next start` makes every `/_next/static/*` return 400 (build-asset skew). The watchdog's `/api/status` probe stays green through it.
- `/dash` cold > 30 s vs `/api/status` < 1 s warm. The dashboard polls `/api/status` every 4 s.

## Questions, in order
1. What renders where? Does any client bundle pull a Node builtin, a server-only module or a large dependency? Trace the import chain from the `'use client'` file.
2. First request cold vs warm: what does it cost, and is the cost import-time (heavy modules) or request-time?
3. Polling and fetching: interval, payload size, number of concurrent tabs, and what each request does on the server.
4. Caching: what is `force-dynamic` or uncached that needn't be? What could be static?
5. Asset integrity and hydration: do the referenced `/_next/static` files exist in the live slot? Any hydration mismatch?
6. Phone-sized: does it hold at 414 px on the WebView floor? If it ships to Capacitor, route detail to the `webview-ui` skill.

## Light measurements you may run
`curl -s -o NUL -w "%{http_code} %{time_total} %{size_download}" <localhost page>` (max 3). Read `next.config.ts`, route files and components. Grep `'use client'` files in a named directory. Never `next build`, `next dev`, or `npm run` anything.
