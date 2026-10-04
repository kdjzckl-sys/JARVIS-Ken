---
agent: vision
query: Next.js Server Actions as public POST endpoints: action-ID exposure, closure-captured value encryption, per-action authz + validation, and what dead-code elimination actually guarantees
date: 2026-10-01
mode: dossier
domain: secure-coding
top_finding: A Server Action ID is a routing handle, not a credential. It ships in public `/_next/static` chunks that no auth gate covers. The Origin==Host check passes any request that has no `Origin` header, so it stops only cross-site browsers. Closure encryption gives integrity and confidentiality per build but not freshness, replay protection or caller binding. That leaves an auth check plus input validation inside each action as the only boundary. Finding (5)'s "Failed to find Server Action" means the ID was well-formed but missing from the running build's manifest, which points to a build/ID mismatch rather than a body-encoding error.
applies_to: [auctus, jarvis, alt-ego]
connects_to: [2026-08-17-nextjs-app-router-authorization-boundaries, 2026-05-31-nextjs-server-client-data-leak-boundary, 2026-07-01-jarvis-cockpit-csrf-hardening, 2026-06-30-channel-aware-authorization-multi-entrypoint, 2026-07-30-shape-validation-at-trust-boundaries, 2026-08-20-trusted-hop-client-ip-derivation, 2026-08-23-rate-limiter-retention-horizon-shared-state, 2026-08-25-regression-tests-that-can-fail, 2026-09-18-allowlist-vs-denylist-fail-direction, stateful-authorization-effects, auctus-systems-and-ops, jarvis, alt-ego]
---

# Next.js Server Actions as Public POST Endpoints

`VERIFY: (1) "A Server Action request with no Origin header is allowed through with a warning." This is in the 16.3.8 docs and canary source, but I have not checked it against 15.5.23, the version auctus-portal runs. (2) "Failed to find Server Action means the ID format was valid but the ID is not in this build", which is the diagnosis for finding (5). (3) "Closure ciphertext carries no timestamp or caller binding, so it can be replayed for the life of the build." I read this from source; nobody has tested it.`

## Mode
**dossier.** The subject is one concrete mechanism: the Server Action wire protocol and the framework protections around it. I read it at the docs and source level, from `action-handler.ts`, `server-action-request-meta.ts` and `encryption.ts`. The layout-gate model is already covered in `[[2026-08-17-nextjs-app-router-authorization-boundaries]]` and is not repeated here.

## Answer
Every `'use server'` export that ends up referenced from the client is a POST endpoint on the page URL. The client sends an action ID, and the server looks that ID up in the build's server-reference manifest [2][5]. Next ships four framework protections: non-deterministic IDs that rotate between builds, removal of unused actions from the client bundle, an Origin-vs-Host CSRF check, and a 1 MB body cap. It also encrypts closure-captured variables per build [1][2][3]. **None of these is access control.** The IDs live in static JS chunks that anyone can download. The Origin check exists to stop browsers on other sites and lets requests without an `Origin` header through [3][5]. Closure encryption stops the client from reading or editing captured values, but it does not stop replay. The docs say this directly: "Treat every action as an untrusted entry point" and "verify authentication and authorization inside each one" [1][2].

## How it works

### 1. What an action is on the wire
- At build time, `'use server'` "tells the compiler to swap the function's implementation in client bundles for a reference (an action ID plus a dispatcher) that POSTs back to the server" [2].
- On the server, a request counts as an action only if it is a **POST**. The checks in `server-action-request-meta.ts` are: a fetch action is `actionId` present AND `req.method === 'POST'`; an MPA (no-JS) form action is POST with `multipart/form-data`; a URL-encoded action is POST with `application/x-www-form-urlencoded` [6]. URL-encoded actions are detected and then rejected: "We don't currently support URL encoded actions" [5].
- Fetch actions (the JS path) carry the ID in the `Next-Action` request header (`ACTION_HEADER`) and POST to the **current page's path** [6][9]. MPA submissions carry it as a form field whose name starts with `$ACTION_ID_` (or `$ACTION_REF_` for stateful forms) [5].
- Arguments are serialized with React's Flight reply encoding: multipart when a `FormData` is present, otherwise a Flight-encoded body. React's own rule is that arguments "are fully client-controlled… always treat them as untrusted input" [4]. TypeScript annotations are not enforced at runtime [9].

### 2. Action IDs: what the docs promise, and how it changed by version
- **Next 14 (Oct 2023):** the ID "is currently a hash of the source code location. As long as a user gets the handle to the id of an action, it can invoke it with any arguments" [9]. These IDs were deterministic and could be guessed from source.
- **Next 15 (2024-10-21):** "unguessable, non-deterministic IDs… periodically recalculated between builds", plus dead-code elimination of unused actions [10]. The current docs say IDs "are cached for a maximum of 14 days" and regenerate on a new build or when the build cache is invalidated [1][2].
- **What DCE actually guarantees:** an action that is **never referenced** in a shipped graph gets no client-exposed ID and no public endpoint [1][10]. It does **not** guarantee that a *referenced* action is visible only to authorized users. Any action used by any Client Component, or passed as a prop from a rendered Server Component, has its ID in a JS chunk or the RSC payload. `/_next/static` chunks are public files with no auth in front of them *(inference: auth gates in Next run on page renders and actions, not on static asset serving, and no primary source I read says otherwise)*. Ultron recovering `60e2006…` from a client chunk without authenticating demonstrates this. The docs describe the protection only as something that "reduces the risk in cases where an authentication layer is missing" [1]. It narrows the surface and does not act as a gate.

### 3. Lookup and its error messages (the key to finding 5)
`getActionModIdOrError` looks the ID up in `serverModuleMap`. If the lookup misses, it throws one of two errors. **"Server Reference ID did not match the expected format"** means a malformed ID (HTTP 400). **"Failed to find Server Action"** means the ID looks right but is not in this build (409) [5][7]. The official message page says the second case "commonly happens when the client and server are using different builds" [7]. The status codes come from canary only; the version caveat is below. So finding (5) points at **ID provenance**, not body encoding: the ID was read from a chunk that came from a different build than the one handling the request. Likely causes, in order: a rebuild or `next dev` vs `next start` between reading the ID and sending the probe; the 14-day rotation or a cache invalidation; or, on multi-instance or self-hosted setups, a different `NEXT_SERVER_ACTIONS_ENCRYPTION_KEY` per instance [7][8].

### 4. Closure capture and its encryption
- An inline `'use server'` function that closes over render-time variables sends them **to the client and back** [1][9].
- Source (`encryption.ts`, canary): the captured args are Flight-serialized, the **action ID is prepended to the plaintext**, a random 16-byte IV is generated, and IV + ciphertext is base64'd. On decrypt, the server rejects any result that does not `startsWith(actionId)` ("Invalid Server Action payload: failed to decrypt") [11]. The cipher itself is in `encryption-utils`, which I did not read. The docs call the key an "AES key size (16, 24, or 32 bytes)" [1]. GCM is likely but unconfirmed.
- The key is generated per build by default. `NEXT_SERVER_ACTIONS_ENCRYPTION_KEY` overrides it, must be set **at build time**, and "is embedded in the build output" [7][8].

**What it protects:** reading captured values from the page, and swapping a ciphertext from action A into action B (the ID prefix check).
**What it does not protect** (from reading the source; not exercised):
- **Replay.** Nothing time-bound or caller-bound goes into the plaintext [11]. The plaintext is just the action ID plus the serialized args, so a captured ciphertext stays valid for every request made against that build.
- **The explicit arguments** that travel next to it. Those are plain hostile input [4].
- **`.bind()` arguments.** The 2023 security post says "These are NOT encrypted" [9]. The current docs mention only closures, so this is dated but not contradicted. I have not verified it on 15.5.x.
- **Anyone holding `.next/`.** The key is in the build output [8], so build artifacts are secret material.
- Next's own advice: "We don't recommend relying on encryption alone" [1].

### 5. CSRF: the Origin/Host check and `allowedOrigins`
- Next compares the host in the request's `Origin` header against `x-forwarded-host` or `host`. On a mismatch it aborts, unless the origin matches `serverActions.allowedOrigins` (exact host[:port], `*` = one label, `**` = one or more, leading only, ports never wildcarded) [3][5]. The check runs in production as well as dev [3].
- **A request with no `Origin` header is allowed through with a warning** [3][5]. That is reasonable for CSRF, since modern browsers send `Origin` on cross-site POSTs. It also means the check does nothing against curl, scripts, other local processes or server-to-server callers.
- History: the check arrived with Next 14 [9]. The 2023 post adds: "Server Actions doesn't use CSRF tokens" [9].
- **DNS rebinding** *(inference, no Next primary source)*: a rebinding attacker's page sends `Origin: evil.example` and `Host: evil.example`. The two headers match, so the check passes. An equality check between two headers that the attacker's own name controls does not defend a localhost or LAN service. Only a **Host allowlist** does.
- The SameSite cookie default is the other layer [1][9].

### 6. Body size
The default `bodySizeLimit` is 1 MB. It is enforced as the stream is read, throws 413, and counts multipart overhead [3][5]. The setting is **app-wide**, so raising it for one upload action raises it for every action, including unauthenticated ones, *before* any auth check in your code runs. Next's self-hosting guide also recommends a reverse proxy to handle "payload size limits, rate limiting" [8].

### 7. Advisories relevant to this surface
- **CVE-2024-34351** (GHSA-fr5h-rqp8-mj6g, CVSS 7.5, 2024-05-09). SSRF via the Host header when a self-hosted app's Server Action calls `redirect()` to a relative `/` path. Affects 13.4.0 to <14.1.1 [12].
- **CVE-2025-55182** (CVSS 10.0, disclosed 2025-12-03). Unauthenticated RCE in React's decoding of payloads sent to Server Function endpoints. Affects apps that support RSC **even with no Server Functions defined**. The 15.5.x fix is `next@15.5.10`. Follow-ups: CVE-2025-55184 / CVE-2025-67779 (DoS), CVE-2025-55183 (source exposure), CVE-2026-23864 (DoS, 2026-01-26) [13]. Any deserializer this close to the network is unauthenticated attack surface. An authz check inside the action does not help when the bug sits in argument decoding, which runs before your code. The defense against that class is the version floor.

### 8. The per-action pattern Next wants
Inside every action, in this order: authenticate, authorize the specific resource (the IDOR check), validate input shape, then mutate and return a minimal DTO [1][2]. "Schema validation (zod or similar) only checks the *shape*… A well-formed `Item` object can still refer to a row the caller does not own" [2]. A page-level check "does not extend to the Server Actions defined within it" [1]. The durable form is a `server-only` DAL that the thin action delegates to [1].

## How this applies to Kenneth's stack

**auctus-portal: closing finding (5).** The cheapest fix is the one the ledger already proposed: drive the real form, not hand-built bytes. A Playwright case in `scripts/smoke.mjs` (or a sibling spec) does this:
1. Start a **disposable** instance: `next build && next start` on a fresh file store or a throwaway Postgres DB. Off Vercel, `PORTAL_TRUSTED_PROXY_HOPS=0` puts every caller in one bucket, so the test locks the real admin out for 15 minutes on any shared instance.
2. Load `/admin` and submit a wrong key 10 times through the real `AdminLogin` form. Assert the error text each time.
3. Attempt 11: submit the **correct** key and assert it is **refused**. This proves the count runs before the comparison, which is the property the P2-2 fix claims and the one that matters.
4. Use `page.on('request')` to record the `Next-Action` header and request URL. That captured request is the ground-truth wire format for this build, and it doubles as a check that the action is POSTed to `/admin`.
5. Negative-test it as the 08-17 canary was ([[2026-08-25-regression-tests-that-can-fail]]): remove the `rateLimit` call, rebuild, and confirm step 3 fails.

If a raw-HTTP probe is ever needed, take the ID from the **running build's** `.next/server/server-reference-manifest.json`, or from the captured browser request, never from a chunk that may be stale. Include an `Origin` that matches the host, because omitting it relies on the warn-and-allow behavior, which is not verified at 15.5.23. If "Failed to find" comes back again, the build changed; it is not an encoding problem.

**auctus-portal: other items.**
- 15.5.23 is past both 15.5.10 (CVE-2025-55182) and 14.1.1 (CVE-2024-34351). I did not confirm whether the CVE-2026-23864 fix landed in the 15.5 line.
- The 25 MB `MAX_BYTES` vs 1 MB `bodySizeLimit` mismatch Ultron noted: **do not raise `bodySizeLimit` to 25 MB.** That gives every anonymous action, `adminLogin` included, a 25 MB parse budget before your code runs. Move document upload to a Route Handler with its own auth-then-size check.
- All 17 actions gate correctly. Keep that true structurally by having `withClient`/`requireAdmin` live in the DAL ([[stateful-authorization-effects]]).

**JARVIS web cockpit, `captureAction` (2026-07-08, P2).** The Origin check does **nothing** here. Any local process, anything on the tailnet, or a DNS-rebinding page *(inference)* can call it, and the service-role insert runs. Fix order:
1. Bind to 127.0.0.1.
2. Add an auth check inside the action, not only on the page.
3. Add a Host allowlist in `proxy.ts`/middleware: reject requests whose `Host` is not `localhost:<port>` or the exact tailnet name. This is what actually defeats rebinding.
4. Add zod length/shape validation plus the `char_length` DB constraint Ultron proposed.

Trim-only validation is not validation ([[2026-07-30-shape-validation-at-trust-boundaries]]).

**Alt. Ego.** It now runs on Neon with no RLS, so a missing check inside an action is a direct write into another user's data. Every Astra/Higher-Self/Brotherhood mutation needs `session → ownership lookup by (id, user_id) → zod → DTO`. Never accept a client-supplied `userId` or object body as truth [2].
- Inline closures for "snapshot" values are fine. Do not close over anything whose replay matters, such as a one-time entitlement or a price. Re-read it server-side instead.
- If Alt. Ego ever runs more than one self-hosted instance, set `NEXT_SERVER_ACTIONS_ENCRYPTION_KEY` at build time and treat `.next/` as secret.

## How this connects to the wiki
- Strengthens: `[[2026-08-17-nextjs-app-router-authorization-boundaries]]`. That brief is the read-side half and this is the write side. Same lesson: no render-time decision gates an entry point.
- Strengthens: `[[2026-06-30-channel-aware-authorization-multi-entrypoint]]`. A Server Action is a fifth channel into a page URL (POST plus `Next-Action`).
- Strengthens: `[[2026-07-01-jarvis-cockpit-csrf-hardening]]`. It adds the "missing Origin passes" and DNS-rebinding limits of Next's built-in check.
- Strengthens: `[[2026-08-20-trusted-hop-client-ip-derivation]]` and `[[2026-08-23-rate-limiter-retention-horizon-shared-state]]`. The `adminLogin` lockout depends on both.
- Qualifies: `[[2026-05-31-nextjs-server-client-data-leak-boundary]]`. Closure-captured values are a third serialization path to the client next to props and return values. They are encrypted, but still leave the server.
- Hubs: `[[auctus-systems-and-ops]]` (auctus-portal), `[[jarvis]]` (cockpit), `[[alt-ego]]`.
- New page worth writing: `[[nextjs-server-actions]]`, a concept page covering the wire protocol, the protection table and the per-action checklist.
- New page worth writing: `[[auctus-portal]]`, still missing as an entity.

## Where we're uncertain
- **Version split.** Docs are 16.3.8 (Aug–Sep 2026) and the source is canary. Kenneth runs 15.5.23. Not verified at 15.5.23: the missing-Origin warn-and-allow, the 400/409 status split, and the `**` wildcard syntax. Bisecting these across tags is the routine check from les-00003 and was not done.
- **Cipher mode.** I did not read `encryption-utils`. AES is documented; GCM is unconfirmed.
- **`.bind()` encryption** on 15.x/16.x. The 2023 post says no and the current docs are silent.
- **Replayability of closure ciphertext** is from reading the source only and has not been exercised.
- **Static chunk auth.** I am confident no auth runs on `/_next/static`, but no Next doc I read states it outright.
- **Cross-page invocation.** Whether an action ID can be POSTed to a page other than the one that references it is unverified. Do not rely on either answer.
- **DNS rebinding vs Origin==Host** is inference from header semantics. There is no Next advisory on it.

## If Kenneth wants to push further
1. Run the version bisection on 15.5.23 locally: POST to an own-system action with no `Origin`, a mismatched `Origin`, and a stale ID, and record status and log for each. That turns three `(unverified)` claims into measured facts for the version that actually ships.
2. Test closure replay on a local lab app: render a closure-captured value, capture the request, rebuild with the same `NEXT_SERVER_ACTIONS_ENCRYPTION_KEY`, and replay. That shows whether a fixed key makes ciphertext outlive builds. Decide the Alt. Ego key policy on that result.

## Sources

Accessed 2026-10-01. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **Next.js Docs: "How to think about data security"** (v16.3.8, updated 2026-08-25). https://nextjs.org/docs/app/guides/data-security. Secure IDs, DCE, 14-day ID cache, closure encryption, key override, Origin check, per-action authz/IDOR, audit list. Tier: primary.
2. **Next.js Docs: "Server Actions and Mutations"** (v16.3.8, updated 2026-06-17). https://nextjs.org/docs/app/guides/server-actions. Compiler swap to ID + dispatcher, the protection list, "treat every action as an untrusted entry point", zod-is-shape-only, ID rotation and "Failed to find". Tier: primary.
3. **Next.js Docs: `serverActions` config** (v16.3.8, updated 2026-09-07). https://nextjs.org/docs/app/api-reference/config/next-config-js/serverActions. `allowedOrigins` semantics and wildcards, the missing-Origin warn-and-allow, prod enforcement, the 1 MB default including multipart overhead. Tier: primary.
4. **React Docs: `'use server'`.** https://react.dev/reference/rsc/use-server. Arguments fully client-controlled, authorize in every function, serializable types. Tier: primary.
5. **Next.js source: `server/app-render/action-handler.ts`** (canary). https://github.com/vercel/next.js/blob/canary/packages/next/src/server/app-render/action-handler.ts. Origin/host comparison and missing-Origin warning, `isCsrfOriginAllowed`, body limit 413, `$ACTION_ID_`, `getActionModIdOrError` 400/409. Tier: primary.
6. **Next.js source: `server/lib/server-action-request-meta.ts`** (canary). https://github.com/vercel/next.js/blob/canary/packages/next/src/server/lib/server-action-request-meta.ts. The POST-only checks, `ACTION_HEADER`, content-type classification. Tier: primary.
7. **Next.js error page: "Failed to find Server Action".** https://nextjs.org/docs/messages/failed-to-find-server-action. Not-found vs bad-format split, build mismatch as the common cause, key set at build time. Tier: primary.
8. **Next.js Docs: Self-hosting** (v16.3.8, updated 2026-08-25). https://nextjs.org/docs/app/guides/self-hosting. Per-build key, multi-instance "Failed to find", key embedded in build output, `deploymentId` skew, reverse proxy for size and rate limits. Tier: primary.
9. **Sebastian Markbåge, "How to Think About Security in Next.js"** (2023-10-23). https://nextjs.org/blog/security-nextjs-server-components-actions. Next 14 IDs as a source-location hash, closures encrypted, `.bind()` NOT encrypted, Origin/Host check, no CSRF tokens. Dated; superseded on IDs by [10]. Tier: primary.
10. **Next.js 15 release post** (2024-10-21). https://nextjs.org/blog/next-15. The unguessable non-deterministic IDs and DCE introduction. Tier: primary.
11. **Next.js source: `server/app-render/encryption.ts`** (canary). https://github.com/vercel/next.js/blob/canary/packages/next/src/server/app-render/encryption.ts. Flight-serialize args, action-ID prefix, 16-byte random IV, `startsWith(actionId)` check on decrypt. Tier: primary.
12. **GHSA-fr5h-rqp8-mj6g / CVE-2024-34351.** https://github.com/advisories/GHSA-fr5h-rqp8-mj6g. Host-header SSRF via a Server Action `redirect()`, 13.4.0 to <14.1.1, CVSS 7.5. Tier: primary.
13. **React blog: critical RSC vulnerability** (2025-12-03, updated 2026-01-26). https://react.dev/blog/2025/12/03/critical-security-vulnerability-in-react-server-components. CVE-2025-55182 RCE plus follow-up CVEs, Next patch matrix (15.5.x → 15.5.10). NVD page did not render through the fetch tool. Tier: primary.
14. **Ultron, `2026-08-17-auctus-portal-auth-files.md`** plus security-ledger entries for 2026-07-08 and 2026-08-17. Internal own-system findings (1)–(5). Tier: primary (own-system).

### Triangulation notes
- **"Every action needs its own authz."** [1], [2], [4] and [9] agree across Next docs, React docs and the framework author's post. No disagreement found.
- **"IDs are not secret enough to gate."** [1] ("reduces the risk… you should still"), [10] ("still treat as public HTTP endpoints") and [14] (ID recovered from a public chunk) agree.
- **"Missing Origin passes."** [3] (docs) and [5] (source) agree, both from the 16.x/canary line only. No 15.5.x confirmation.
- **"Failed to find = build mismatch."** [7], [2], [8] and [5] (the distinct error paths) agree.
- **Contested or dated:** the ID scheme in [9] (source-location hash) is replaced by [10]. `.bind()` being unencrypted appears only in [9].

Save to: JARVIS/wiki/raw/agents/vision/2026-10-01-nextjs-server-actions-public-endpoints.md — ready to /ingest after save.
