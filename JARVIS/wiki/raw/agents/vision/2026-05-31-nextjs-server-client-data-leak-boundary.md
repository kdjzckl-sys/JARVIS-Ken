---
agent: vision
query: Next.js server vs client component data-leak boundary — how secrets escape into the bundle and how to prevent it
date: 2026-05-31
mode: concept
domain: stack-internals
top_finding: The leak vector is serialization — any prop a Server Component passes to a Client Component is serialized verbatim into the RSC payload and shipped to the browser, so passing a whole DB row (or a closed-over secret) silently exposes every field; the defense is a server-only Data Access Layer that returns minimal DTOs, with `server-only` and `experimental.taint` as backstops, never the primary control.
applies_to: [alt-ego, jarvis, auctus]
connects_to: [supabase-rls, supabase-auth-model, alt-ego, propsignal-ai, jarvis]
---

# Next.js Server vs Client Component Data-Leak Boundary

## Mode
**concept** — Kenneth is building Alt. Ego on exactly this stack (Next.js App Router + Supabase) and this is the single most common way a Next.js app leaks data Ultron would flag on audit. Shaped for retention: what the boundary actually is, the precise leak mechanic, the guard tools and their real limits, and the prevention pattern landed on Alt. Ego. Pairs with the RLS and JWT briefs — this is the *layer above* them: RLS controls what the server is *allowed to read*; this boundary controls what the server *accidentally ships to the browser* after reading it.

## Answer
The server/client boundary in the App Router is a **module-graph split marked by `"use client"`**, not a runtime firewall. A Server Component runs only on the server and can hold secrets; a Client Component's code (and everything it imports) gets bundled and sent to the browser. The leak happens at the seam between them: **every prop a Server Component passes to a Client Component is serialized by React into the RSC Payload and shipped to the client** [1][6]. If you pass a whole Supabase row to a `"use client"` component to render one field, all the other fields — internal flags, other users' joined data, tokens stored on the row — travel to the browser inside the RSC payload, readable in DevTools, even if they never appear on screen [6]. `NEXT_PUBLIC_`-prefixed env vars are *inlined into the bundle at build time* [1]; any non-prefixed env var is replaced with an empty string on the client, which is the one place Next.js protects you by default [1]. The fix, in priority order: (1) a **server-only Data Access Layer that returns minimal DTOs** — never raw rows — and is the only code that touches `process.env` [6]; (2) `import 'server-only'` to make accidental client imports a build error [1][6]; (3) `experimental.taint` + React's `taintObjectReference`/`taintUniqueValue` as a runtime tripwire — explicitly described by both React and Next.js as a *secondary* layer you must not rely on alone [3][4][6]. Functions and classes are already blocked from crossing the boundary by default [6], which is why the DAL example wraps the user in a `class User` rather than a plain object.

## How it works

**What `"use client"` actually marks.** It declares a **boundary between the server and client module graphs** [1]. Once a file has `"use client"` at the top, that file *and all of its imports and the components it directly renders* are included in the client bundle [1]. It is not a per-component flag you sprinkle everywhere — it marks an entry point into the client graph. Crucially: there is **no `"use server"` directive for Server Components** — Server Components are the default, and `"use server"` marks Server *Functions* (Server Actions), a different thing [react.dev RSC docs]. Server Components compile to a data format, never to browser JS.

**The two module systems are isolated, but the seam is serialized.** On render, Next.js produces:
- **Server Components** → rendered into the **RSC Payload**, "a compact binary representation of the rendered React Server Components tree" [1].
- **Client Components** → references to their JS files, plus placeholders for where they mount.

The RSC Payload, per the official "good to know" box [1], contains three things:
1. the rendered result of Server Components,
2. placeholders + references to Client Component JS files, and
3. **"Any props passed from a Server Component to a Client Component."**

That third item is the entire leak surface. The RSC payload is streamed to the browser (and cached for subsequent navigations) — it is fully inspectable client-side. Props passed across the boundary must be **serializable** [1]; functions and classes are *not* serializable and are blocked by default [6], which is a security feature, not just an ergonomic limit.

**The canonical leak, verbatim from the Next.js Data Security guide** [6]. The "component-level data access" anti-pattern:
```tsx
const [rows] = await sql`SELECT * FROM user WHERE slug = ${slug}`
const userData = rows[0]
// EXPOSED: This exposes all the fields in userData to the client because
// we are passing the data from the Server Component to the Client.
return <Profile user={userData} />
```
The guide's own comment on the `Profile` prop interface: *"BAD: This is a bad props interface because it accepts way more data than the Client Component needs and it encourages server components to pass all that data down"* [6]. `SELECT *` → pass row → leak. The fields don't need to render; serialization ships them regardless.

**`NEXT_PUBLIC_` and build-time inlining.** The rule, quoted [1]: *"only environment variables prefixed with `NEXT_PUBLIC_` are included in the client bundle. If variables are not prefixed, Next.js replaces them with an empty string."* So `process.env.API_KEY` referenced in code that ends up client-side becomes `""` — the function silently fails rather than leaking, which is the one default-safe behavior [1]. The danger is the inverse: anything you *do* prefix `NEXT_PUBLIC_` is **literally string-substituted into the JS bundle at build time** and is permanently public. A secret accidentally given a `NEXT_PUBLIC_` name is baked into every deployed bundle. (This is why a `NEXT_PUBLIC_SUPABASE_ANON_KEY` is fine — the anon key is *designed* to be public and gated by RLS — but a `NEXT_PUBLIC_SUPABASE_SERVICE_ROLE_KEY` would be catastrophic, see stack section.)

**`server-only` and `client-only` guard packages.** Modules can be shared between both graphs, so it's possible to import server code into the client [1]. `import 'server-only'` at the top of a module causes a **build-time error** if that module is ever pulled into the client bundle [1][6]. Mechanically Next.js handles these imports internally — *"The contents of these packages from NPM are not used by Next.js"* [1][6]; the npm install is only to satisfy linters. `client-only` is the mirror (marks `window`-touching code). These convert a silent runtime leak into a loud build failure — the single highest-leverage guard because it fails closed at compile time.

**React Taint APIs — runtime tripwire, explicitly not a security boundary.** Enabled via `experimental.taint: true` in `next.config.js` [6]. Two functions:
- `experimental_taintObjectReference(message, object)` — marks a specific object instance so React throws (with your message) if it's passed to a Client Component [3].
- `experimental_taintUniqueValue(message, lifetime, value)` — marks a high-entropy string/bigint/TypedArray (token, key, hash, password) for as long as the `lifetime` object exists (e.g. `process` for app-lifetime) [4].

The load-bearing caveat, quoted from React [3]: *"Do not rely on just tainting for security. Tainting an object doesn't prevent leaking of every possible derived value. For example, the clone of a tainted object will create a new untainted object... `{secret: taintedObj.secret}` will create a new value or object that is not tainted. Tainting is a layer of protection; a secure app will have multiple layers of protection, well designed APIs, and isolation patterns."* And for values [4]: uppercasing, concatenating, base64-encoding, or substringing a tainted value produces an **untainted** result. So taint catches the dumb mistake (pass the whole object) but not the slightly-less-dumb one (`{...user}` or `user.token.slice(...)`). Next.js's own guidance: it's *"an additional layer of protection, you should still filter and sanitize the data in your DAL"* [6].

**Server Actions and closed-over variable leakage.** A Server Action defined inside a component closes over the outer scope. Quoted [6]: *"for this to happen, the captured variables are sent to the client and back to the server when the action is invoked. To prevent sensitive data from being exposed to the client, Next.js automatically encrypts the closed-over variables. A new private key is generated for each action every time a Next.js application is built."* Two things follow:
1. Closed-over variables **do travel to the client** — encrypted, but they're in the payload. Next.js's own warning [6]: *"We don't recommend relying on encryption alone to prevent sensitive values from being exposed on the client."* So don't close a Server Action over a raw secret/service key and assume it's safe.
2. The encryption key is **per-build**, so actions only work for one build. Self-hosting across multiple servers requires pinning `NEXT_SERVER_ACTIONS_ENCRYPTION_KEY` (base64 AES key, 16/24/32 bytes) so instances agree [6] — relevant if Alt. Ego ever leaves Vercel for multi-instance self-hosting.

Two more Server Action facts that matter for the boundary [6]: (a) actions are **reachable as direct POST endpoints** even if never wired to UI — Next.js mitigates with encrypted, non-deterministic action IDs (recalculated between builds, cached ≤14 days) and dead-code-eliminates unused actions, but *"you should still treat Server Actions as reachable via direct POST requests and verify authentication and authorization inside each one"* [6]; (b) **return values are serialized to the client** — *"Only return what the UI needs, not raw database records"* [6]. Same leak vector as props, just on the way back.

**Interleaving (the safe pattern that looks unsafe).** You *can* pass a Server Component as `children` to a Client Component. This does **not** pull the Server Component into the client graph — it's rendered on the server and its *output* is slotted in via the RSC payload [1]. So `<Modal><Cart /></Modal>` keeps `Cart`'s server data on the server. The boundary is about the *module graph*, not the render tree.

## How this applies to Kenneth's stack

**Alt. Ego (Next.js + Supabase) — directly load-bearing, the #1 audit finding waiting to happen.** Alt. Ego renders user personas, progression, journaling-type content — exactly the data you fetch server-side and render in interactive (client) components. Concrete rules, in order of how badly they bite:

1. **Never pass a Supabase row to a `"use client"` component.** A `select('*')` on a personas or profiles table, passed as a prop, ships every column — including anything you later add (a `stripe_customer_id`, an internal `moderation_flags`, a soft-deleted sibling row from a join) — into the RSC payload, readable in DevTools regardless of what renders. Shape a DTO server-side first. This is the `EXPOSED`/`BAD` anti-pattern [6] one-to-one with Alt. Ego's schema.
2. **Build a server-only Data Access Layer now, before the schema grows.** The DAL pattern [6]: a `import 'server-only'` module that runs auth checks and returns *minimal DTOs* (`{ username, avatarUrl }`, not the row). Per the guide, *"only the Data Access Layer should access `process.env`"* [6] — so the Supabase service-key read lives in exactly one audited module. This is the same conclusion the RLS brief reached from the DB side: [[supabase-rls]] says the service_role key must live in *one audited admin module*; this brief says `process.env` access lives in *one DAL*. Same module, same discipline — the DAL is where RLS-bypass power and secret access are concentrated and contained.
3. **The `NEXT_PUBLIC_` line is the service-key tripwire.** Alt. Ego *should* expose `NEXT_PUBLIC_SUPABASE_URL` and `NEXT_PUBLIC_SUPABASE_ANON_KEY` — those are public-by-design and gated by RLS (see [[supabase-auth-model]], [[supabase-rls]]). The catastrophic mistake is ever naming the service-role key with a `NEXT_PUBLIC_` prefix or importing the service-role client into anything reachable from a `"use client"` file — that inlines a full RLS-bypass credential into the public bundle [1]. Wrap the service-role client module in `import 'server-only'` so this fails the build [6].
4. **Server Actions: re-auth inside every action, return DTOs not rows.** Page-level auth does not protect the action — *"the Server Action is a separate entry point and must verify the caller on its own"* [6]. For Alt. Ego, every persona-mutation action needs its own `auth()` check *and* an ownership check (IDOR prevention: does this user own *this* persona?) [6] — which is the app-layer twin of the RLS `WITH CHECK` the RLS brief flagged as the silent multi-tenant hole. Belt (RLS) and suspenders (action-level authz). And don't close actions over secrets relying on the per-build encryption [6].
5. **Turn on `experimental.taint` and taint the user/session object** — as a tripwire, not the wall. It'll catch a junior-mistake "pass the whole user," but you still shape DTOs because `{...user}` defeats it [3][4].

**Auctus deliverables (PropSignal AI is Streamlit, but client work increasingly ships Next.js).** PropSignal itself is server-rendered Streamlit — no RSC boundary, so this brief doesn't touch its current leak surface (its problem is the service_role/RLS bypass per [[propsignal-ai]]). But any Auctus client deliverable built in Next.js inherits this exact boundary. The DAL-returns-DTOs pattern is a clean, auditable standard to impose on client builds — and the audit checklist at the end of the Data Security guide [6] (DAL isolation, are `"use client"` prop types overly broad, are `"use server"` actions re-authorizing) is a ready-made review rubric Ultron can run on any Next.js deliverable.

**JARVIS — N/A today, one forward watch.** JARVIS is local CLI + Obsidian, no Next.js render surface. If a future JARVIS web dashboard or remote-trigger UI is ever built in Next.js, this boundary becomes live for it — any agent-held secret (Supabase MCP creds, API keys) must stay server-side behind a DAL and never be a client prop or a `NEXT_PUBLIC_` var. Connects to [[jarvis]]'s config-hygiene principle: a `NEXT_PUBLIC_`-leaked secret is the web-bundle equivalent of the permission-wildcard footgun.

## How this connects to the wiki
- **Strengthens:** [[supabase-rls]] — this is the layer *above* RLS. RLS governs what the server may read; this boundary governs what the server then accidentally ships. The "service_role key in one audited module" rule and the "DAL is the only thing touching `process.env`" rule are the same containment from two directions.
- **Strengthens:** [[supabase-auth-model]] / the JWT brief — confirms why `NEXT_PUBLIC_SUPABASE_ANON_KEY` is *safe* to inline (public-by-design, RLS-gated) and sharpens the contrast with the never-public service key; complements the httpOnly-cookie token-storage point (tokens never become client props).
- **Strengthens:** [[alt-ego]] — second concrete security/architecture brick after auth; the DAL+DTO pattern is a beta-blocking architecture decision, not a nice-to-have.
- **Strengthens:** [[propsignal-ai]] — sets the standard for if/when PropSignal's UI moves off Streamlit to Next.js.
- **New page worth writing:** [[nextjs-server-client-boundary]] — the concept hub the RLS brief already proposed; this brief is its seed. Covers: `"use client"` as module-graph marker, RSC-payload serialization as the leak vector, `NEXT_PUBLIC_` inlining, `server-only`/`client-only`, taint APIs, Server Action closures.
- **New page worth writing:** [[data-access-layer-dto]] — the DAL+DTO pattern as a reusable, stack-spanning concept (it's the same idea as "never return raw ORM objects from an API"); Ultron's audit rubric attaches here.

## Where we're uncertain
- **Version/date:** all Next.js docs read are **v16.2.6, last-updated 2026-05-28** [1][6]. The boundary mechanics (RSC payload, `"use client"`, `NEXT_PUBLIC_`) have been stable since App Router GA and are unlikely to shift, but `experimental.taint` is *experimental* — the API surface (`experimental_` prefix, config flag) can change and is not guaranteed stable [3][4][6]. Don't build load-bearing controls on it.
- **Closure-encryption strength:** Next.js states it encrypts closed-over variables with a per-build AES key [6] but explicitly says don't rely on it [6]. I did **not** read the Next.js source to verify the cipher mode / key handling beyond the doc's "AES key size (16/24/32 bytes)" note — the *behavioral* claim (vars travel to client, encrypted, per-build key) is doc-confirmed; the crypto internals are unverified. **(needs source read if it ever becomes load-bearing.)**
- **No specific CVE cited:** the canonical Next.js Server Actions advisory history (e.g. CVE-2025-29927 middleware-bypass, the Server Actions DoS/SSRF class) is adjacent but not the *data-leak boundary* per se. I deliberately scoped to the boundary mechanic and did not pull individual CVEs; if Kenneth wants the advisory timeline that's a separate dossier. **(inference that the boundary itself has had no dedicated CVE — the leaks are app-author mistakes, not framework bugs; not independently triangulated.)**
- **Taint derived-value gaps:** the React caveats are explicit and quoted [3][4], but I have not tested the exact set of transformations that defeat tainting — treat the documented list (clone, spread, slice, base64, concat, uppercase) as illustrative, not exhaustive.

## If Kenneth wants to push further
1. **A dossier on the Next.js Server Actions / middleware CVE timeline** — CVE-2025-29927 (middleware auth bypass) and the Server Action SSRF/DoS class — so Alt. Ego's middleware-based auth gating isn't relying on a known-bypassable pattern. This pairs with the "verify auth inside the action, not just the page/middleware" rule [6].
2. **A concrete Alt. Ego DAL build doc** — the exact `data/` module layout: `server-only` DAL returning typed DTOs, the single service-role-vs-anon client split, `react.cache()`-wrapped `getCurrentUser`, and a taint-on-session tripwire wired to `experimental.taint`. This is the buildable artifact that turns this brief into code, and the thing Ultron audits against.

## Sources

Accessed 2026-05-31. Tiers: **primary** (spec/RFC/source/official docs), **trade** (recognized practitioner writing/talks), **scraped** (SO/blog/marketing/Wikipedia).

1. **Next.js Docs — Server and Client Components** (v16.2.6, updated 2026-05-28). https://nextjs.org/docs/app/getting-started/server-and-client-components — `"use client"` as module-graph boundary; RSC Payload contents incl. "Any props passed from a Server Component to a Client Component"; `NEXT_PUBLIC_` inlining + empty-string replacement; `server-only`/`client-only` packages; environment-poisoning section. Tier: **primary**.
2. **React Docs — Server Components** (`react.dev/reference/rsc/server-components`). Server Components are default, no `"use server"` directive for them; `"use server"` marks Server Functions; Client Components see Server Component *output* passed as props. Tier: **primary**.
3. **React Docs — `experimental_taintObjectReference`.** https://react.dev/reference/react/experimental_taintObjectReference — signature `(message, object)`; the "Do not rely on just tainting for security" caveat verbatim; clone/spread/derived-value bypass. Tier: **primary**.
4. **React Docs — `experimental_taintUniqueValue`.** https://react.dev/reference/react/experimental_taintUniqueValue — signature `(message, lifetime, value)`; string/bigint/TypedArray; `lifetime` semantics; uppercase/concat/base64/substring defeat tainting. Tier: **primary**.
5. **Next.js Docs — Forms / Server Actions** (v16.2.6, updated 2026-05-28). https://nextjs.org/docs/app/guides/forms — "always verify authn/authz inside each Server Action"; `bind` arguments; hidden-input values are unencoded HTML; `useActionState` flow. Tier: **primary**.
6. **Next.js Docs — How to think about data security** (v16.2.6, updated 2026-05-28). https://nextjs.org/docs/app/guides/data-security — DAL + DTO pattern; the `SELECT *` → "EXPOSED" anti-pattern; `process.env` only in DAL; `experimental.taint` flag; closures-and-encryption (per-build AES key, "don't rely on encryption alone"); secure action IDs + dead-code elimination; "treat Server Actions as reachable via direct POST"; controlling return values; IDOR/ownership checks; the audit checklist. Tier: **primary**.

### Triangulation notes
- **"Props from Server → Client Component are serialized into the RSC payload and shipped to the browser":** triangulated across [1] (explicit RSC-payload contents box), [2] (Client Components see Server output as props), and [6] (the EXPOSED `SELECT *` example demonstrating it). Full convergence — this is the firmest claim in the brief and the core leak mechanic.
- **"Taint is a secondary layer, not a security boundary":** stated independently by React [3][4] ("Do not rely on just tainting") and Next.js [6] ("an additional layer of protection, you should still filter and sanitize in your DAL"). Vendor and framework agree; no dissent.
- **"Closed-over Server Action variables travel to the client (encrypted, per-build key)":** single-source-but-authoritative [6]; the *behavior* is doc-stated, the crypto internals unverified (flagged in Uncertainty). The "don't rely on encryption alone" warning is the practitioner-safe reading.
