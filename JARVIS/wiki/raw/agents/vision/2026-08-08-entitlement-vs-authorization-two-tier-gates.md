---
agent: vision
query: Entitlement vs authorization as distinct server-side gates in a two-service (Next BFF + Python engine) architecture — why the paywall must be re-enforced at the privileged engine, and why CORS is not an authz boundary for non-browser callers
date: 2026-08-08
mode: concept
domain: secure-coding
top_finding: Authorization and entitlement have different sources of truth and different lifetimes — a JWT proves identity and org membership at issue time, but plan tier is billing state that flips mid-token-life on a Stripe webhook, so it can never be carried in the token and must be read from the DB at the tier that performs the paid work. And CORS provably cannot be that gate: the Starlette CORSMiddleware PropSignal runs passes any request with no `Origin` header straight to the endpoint untouched (`if origin is None: await self.app(...); return`), and its own source comment says "it's up to the browser to enforce the CORS policy." curl never sends Origin.
applies_to: [auctus, alt-ego, jarvis, general]
connects_to: [propsignal-ai, supabase-rls, supabase-auth-model, supabase, alt-ego, jarvis, 2026-07-02-vision-supabase-service-role-vs-rls-client-split, 2026-06-30-vision-channel-aware-authorization-multi-entrypoint, 2026-06-09-vision-rate-limiting-per-user-per-ip-ai-cost-abuse, 2026-08-06-vision-app-level-multi-tenancy-fail-closed-tenant-resolution, 2026-06-29-ultron-propsignal-enterprise-shell]
---

VERIFY: (1) **RFC 9110 §15.5.3 says 402 Payment Required is "reserved for future use"** — Ultron's proposed `402/403` fix should ship as **403** with a machine-readable body; 402 is de-facto-but-nonstandard. (2) **Starlette's `CORSMiddleware` executes the endpoint for any request lacking an `Origin` header and for disallowed-origin simple requests** — i.e. FastAPI CORS config contributes exactly zero to the `/discovery/saved-search` finding. Verified against Starlette source, but against `master`, not PropSignal's pinned version.

---

# Entitlement vs authorization: two gates, two tiers

## Mode

**concept** — Kenneth hit this for real (Ultron P2, PropSignal, 2026-06-29), and the same shape appears four times in his security ledger on one surface. Concept mode: the distinction, the mechanics, where each gate belongs in a BFF+engine split, the canonical references, and the exact PropSignal fix. Builds on [[2026-07-02-vision-supabase-service-role-vs-rls-client-split]] rather than re-deriving service-role behavior.

## Answer

**Authorization** answers *"may this subject act on this object?"* — its inputs are identity and relationship (user → org membership → role → row). **Entitlement** answers *"does this subject's account pay for this capability?"* — its input is commercial state. They are different gates because they have **different sources of truth** (membership table / RLS predicate vs. `organizations.plan`, driven by a Stripe webhook) and **different lifetimes** (membership is stable for months; plan flips instantly and asynchronously, mid-JWT-life). A valid Supabase JWT proving `sub` + org membership + `owner` role proves *nothing* about plan tier — and you cannot fix that by stuffing `plan` into the token, because a self-contained token is a snapshot and the downgrade event doesn't reach it (OWASP ASVS 5.0 §8.3.2 [5]).

The governing rule: **each gate belongs at the tier that holds the capability, not the tier that renders the UI.** PropSignal's FastAPI engine is the privileged tier — it holds service-role DB access, and it is what spends RentCast budget. So the paywall must be enforced there, independently, reading `organizations.plan` at decision time. The Next server action's gate stays, but it's UX, not the control.

And CORS is not a substitute. Per the Fetch Standard, the CORS protocol exists "to allow sharing **responses** cross-origin… allows **responses** to declare they can be shared with other origins," and "requirements for user agents are part of the fetch algorithm" [1]. It is a browser-side read-permission protocol evaluated on the response, after the server has already executed the request. Starlette's implementation makes this unambiguous in source [3].

## How it works

### The four gates, and where each belongs in a BFF + engine split

| Gate | Question | Source of truth | Where it must run |
|---|---|---|---|
| **authn** | Is this token real and unexpired? | JWT signature / JWKS | **Both** tiers, independently. The engine never trusts "the BFF already checked." |
| **authz / tenant** | May this subject touch this org's rows? | membership table + RLS predicate | Data tier (RLS) **and** the engine — because the engine's service-role connection is `BYPASSRLS`, so RLS is dead code on that path [[2026-07-02-vision-supabase-service-role-vs-rls-client-split]] |
| **entitlement / plan** | Does this org pay for this capability? | `organizations.plan` (billing state) | The **privileged tier that performs the paid work** — read at decision time, never from the token |
| **quota / budget** | Has this org burned its allowance? | a **shared** counter store | A store all workers see (Postgres/Redis), plus a hard spending cap at the vendor |

ASVS 5.0 §8.3.1: "enforces authorization rules at a trusted service layer and doesn't rely on controls that an untrusted consumer could manipulate" [5]. §8.3.3 goes further and names the exact PropSignal shape: "access to an object is based on the **originating subject's** permissions, not on the permissions of any intermediary or service acting on their behalf… the second service will use the consumer's token, rather than a machine-to-machine token from the first service" [5]. An engine holding service-role that decides based on "the BFF called me" is a confused deputy — same family as [[2026-06-30-vision-channel-aware-authorization-multi-entrypoint]], different axis (tier instead of channel).

### Why plan tier can't live in the JWT

- A Supabase access token is a signed snapshot with ~1h life. A `customer.subscription.deleted` webhook downgrades the org *now*; every already-issued token keeps asserting `plan: pro` until refresh. That's a window of paid features on a cancelled plan — real revenue leakage, and worse, it fails **open**.
- ASVS §8.3.2 is explicit: "changes to values on which authorization decisions are made are applied immediately. Where changes cannot be applied immediately (such as when relying on data in self-contained tokens), there must be mitigating controls to alert when a consumer performs an action when they are no longer authorized" [5].
- Cost objection is weak: `SELECT plan FROM organizations WHERE id = $1` is one indexed PK read on a connection the engine already holds. Cache with a 30–60s TTL if you must; that bounds the stale window to something you can defend.

### The named vulnerability class

**OWASP API5:2023 Broken Function Level Authorization** is the closest fit. Its diagnostic questions are almost a transcript of the finding: "Can a user from group X access a function that should be exposed only to users from group Y, by simply guessing the endpoint URL and parameters?" and its prevention rule is "the enforcement mechanism(s) should **deny all access by default**, requiring explicit grants to specific roles for access to every function" [4]. The cost dimension is **API4:2023 Unrestricted Resource Consumption**, which specifically calls out "required resources… made available by service providers via API integrations, and paid for per request" and prescribes "configure spending limits for all service providers/API integrations. When setting spending limits is not possible, billing alerts should be configured instead" [6]. That is RentCast, exactly.

### Why CORS is not an authorization boundary — the mechanics

Three independent proofs, from the spec, the source, and the vendor docs.

**1. The spec.** Fetch Standard §3.3: "To allow sharing responses cross-origin and allow for more versatile fetches than possible with HTML's `form` element, the CORS protocol exists. It is layered on top of HTTP and allows **responses** to declare they can be shared with other origins… This section explains the CORS protocol as it pertains to server developers. **Requirements for user agents are part of the fetch algorithm**" [1]. The CORS check itself (§4.10) takes "a request **and response**" and reads `Access-Control-Allow-Origin` off the response header list [1]. By the time it runs, the server has already done the work.

**2. The source PropSignal actually runs.** Starlette `CORSMiddleware.__call__` [3]:

```python
origin = headers.get("origin")
if origin is None:
    await self.app(scope, receive, send)
    return
```

curl sends no `Origin`. The middleware is a straight pass-through — it is not in the request path at all. And for a request that *does* carry a disallowed origin but isn't preflighted, `simple_response` calls `await self.app(...)` and merely declines to add the `Access-Control-Allow-Origin` header to the response. The endpoint ran. The comment in the preflight branch says it out loud: *"We don't strictly need to use 400 responses here, since its up to the browser to enforce the CORS policy, but its more informative if we do."* [3]

**3. The vendor doc.** FastAPI: "the **browser** will send an HTTP `OPTIONS` request… and if the backend sends the appropriate headers authorizing the communication from this different origin then the `:8080`-**browser** will let the JavaScript in the frontend send its request" [2].

So Ultron's phrasing — "CORS is fail-closed for browsers but CORS does not stop a non-browser request" — is precisely right, and the "fail-closed for browsers" half is irrelevant to the threat model. The modeled attacker is *a paying customer with a valid JWT and a terminal*, not a hostile web page.

**What CORS does protect:** a script on `evil.com` reading a response from your API using the victim's ambient cookies. Real, but a different attack.

### What actually replaces it, in order

1. **Network isolation** — bind uvicorn to `127.0.0.1` or a private network; don't publish `:8000`. Necessary, cheap, and it collapses the blast radius. **Not sufficient**: ASVS §8.4.2 requires "network location or trusted endpoints are not the sole factors for authorization" [5], and one SSRF or one BFF route that proxies a user-controlled path to the engine erases it.
2. **Service identity on the hop** — mTLS ("each microservice in the deployment has to carry a public/private key pair and use that key pair to authenticate to the recipient microservices via mTLS" [7], per NIST SP 800-204) or, for a two-service deployment, a shared internal service token in a header, **constant-time compared**, rotated, never in the client bundle. This proves *the caller is the BFF*.
3. **End-user identity propagation, independently verified** — the caller's JWT still travels and the engine verifies the signature itself. OWASP warns against reusing the raw external token internally and recommends "an internal entity representation structure signed… by a trusted issuer" (the Netflix Passport pattern) [7]; for a two-service system that's over-engineering, forwarding the verified JWT is fine.
   **(2) and (3) are orthogonal and you need both.** The common mistake is treating the service token as the auth — that makes the engine a deputy acting on its own authority, which ASVS §8.3.3 explicitly forbids [5].
4. **Re-check entitlement against the DB at the privileged tier.** The actual fix.

### Status codes: 401 vs 403 vs 402

RFC 9110, verbatim [8]:
- **401**: "the request has not been applied because it **lacks valid authentication credentials**… The server generating a 401 response **MUST** send a `WWW-Authenticate` header field." → wrong for an entitlement failure, and the MUST makes a naked 401 non-conformant.
- **403**: "the server understood the request but refuses to fulfill it… If authentication credentials were provided in the request, the server considers them **insufficient** to grant access. The client SHOULD NOT automatically repeat the request with the same credentials." → correct. A free-plan owner holds valid credentials that are insufficient.
- **402**: "**reserved for future use.**" (§15.5.3) → Stripe/GitHub use it as a de-facto paywall signal, but it is not standardized. If you want a distinct client branch, get it from the body, not the code.

Ship **403** + `{"error":"plan_upgrade_required","feature":"scheduled_discovery","current_plan":"free"}`.

## How this applies to Kenneth's stack

### PropSignal — this is the surface, and four ledger findings are one disease

Every one of these is *the enforcement point and the capability living in different processes*:

**1. The P2 itself — `scheduledDiscovery` (2026-06-29).** `web/app/(app)/leads/actions.ts:168` holds the only paywall; `api/main.py:1128 POST /discovery/saved-search` runs `_authorize_org_run` (owner/admin — authz ✅) and no plan read (entitlement ❌). Fix, concretely:
- Inside the handler, immediately after `_authorize_org_run` passes, read `organizations.plan` over the service-role connection the engine already has (`api/main.py:186`) and evaluate against a `PLAN_FEATURES` map.
- **Make that map one artifact, not two.** If the Next gate and the Python gate each hardcode their own feature list, they drift on the next pricing change and you're back here. Either put it in a DB table both tiers read, or generate the Python constant from the TS source at build. This is the durable half of the fix.
- Return **403** with `plan_upgrade_required`.
- **Enumerate every other paid engine path and gate all of them in the same pass.** API5's prevention rule is "deny all access by default, requiring explicit grants… for **every** function" [4]. Patching one endpoint leaves the class open.
- Keep the BFF gate. It's a fast, good-UX pre-check that saves a round trip. It is not the security control, and after this change it doesn't have to be.

**2. Deploy topology.** Ultron left this open as the P1/P2 pivot, and it's still the single highest-leverage unknown. Bind uvicorn to loopback/private and add the internal service token on the BFF→engine hop. That's mitigation, not a fix — the modeled attacker already has a valid JWT and, if `:8000` is ever reachable (a container network, a debug port-forward, a future mobile client talking to the engine directly), the paywall is the only thing standing there.

**3. `toggleSavedSearch` / `deleteSavedSearch` (2026-06-24/06-29).** Same disease, opposite direction: two discovery writes go BFF→Supabase directly and skip `_authorize_org_run` entirely, leaving RLS as the sole tenant boundary. The added `.eq(org_id)` belt is correct defense-in-depth, but the structural fix is **one write path per resource** — either both writes route through the engine, or the authz predicate is extracted into a single shared, unit-tested function both tiers call. Otherwise every future discovery write is a coin flip on which gate it happens to inherit.

**4. The single-process in-memory rate limiter (2026-06-24).** Effective limit = limit × uvicorn worker count. Same shape: budget protection in a layer that doesn't own the budget. Move the counter to Postgres — `usage_events` already exists from migration 019 and already has an `is_org_member(org_id)` INSERT policy — or Redis. Then, per API4:2023, **set the hard spending cap at RentCast itself** [6]; that's the only limit an application bug can't bypass. Cross-reference [[2026-06-09-vision-rate-limiting-per-user-per-ip-ai-cost-abuse]] on key choice.

**5. Invite `token_hash` SELECTable by the invitee (P3, 2026-06-29).** This is the **field-level** cousin: ASVS §8.2.3 (BOPLA) [5]. The `invitations_select` RLS policy correctly grants the invitee **row** access — but row access is not column access, and hash-at-rest only buys anything when the reader of the hash isn't the presenter of the secret. Fix: expose invitations to the invitee through a view or a `SECURITY DEFINER` RPC that returns every column except `token_hash`, and revoke direct SELECT.

**6. Next.js 14.2.35 and CVE-2025-29927.** You are **patched** — the middleware authorization bypass (CVSS 9.1, `x-middleware-subrequest`) was fixed in 14.2.25 [9]. Keep it as the argument, not the bug: an entire CVE existed because people put their only auth gate in middleware. Next's own docs now say the Proxy/middleware check "should not be your only line of defense in protecting your data. The majority of security checks should be performed as close as possible to your data source," and warn that "Next.js applications have multiple entry points, which will not prevent nested route segments and Server Actions from being accessed" [10]. Same sentence, one tier up: your BFF should not be the only line of defense for the engine.

### Alt. Ego

The Astra / Higher-Self / Brotherhood tier split **is** an entitlement problem, and [[alt-ego]] is heading for the same two-service shape (Next + Supabase + a Node service). Two rules to set now, before beta, while it's free: (a) `tier` never goes in the JWT — read it from the DB at the privileged tier; (b) when a second service appears, it verifies the user JWT itself and re-checks tier; the Next app's check is UX. Getting this in the architecture now costs nothing; retrofitting it cost PropSignal a P2 plus three siblings.

### JARVIS

The "privileged tier holds service-role and must therefore re-derive its own gates" pattern is the agent bus. Any agent process holding a service-role key or a Hermes profile key is a privileged tier; the dispatcher's allow-list is a BFF-tier gate — advisory, bypassable by anything that can talk to the agent directly. Route it the same way: identity of the caller + re-verified authority at the capability.

## How this connects to the wiki

- **Strengthens** `[[2026-07-02-vision-supabase-service-role-vs-rls-client-split]]` — the engine's `BYPASSRLS` connection is precisely *why* it must independently re-derive tenant **and** entitlement; RLS protects nothing on that path.
- **Strengthens** `[[2026-06-30-vision-channel-aware-authorization-multi-entrypoint]]` — same confused-deputy family, new axis. There it was capability × channel; here it's capability × tier. The unifying rule: the gate belongs at the capability, and it keys off *who is asking*, not off which caller happened to wire it.
- **Strengthens** `[[2026-06-09-vision-rate-limiting-per-user-per-ip-ai-cost-abuse]]` — supplies the API4:2023 primary citation for "set the cap at the vendor," and the per-worker multiplication is a live instance.
- **Strengthens** `[[2026-08-06-vision-app-level-multi-tenancy-fail-closed-tenant-resolution]]` — deny-by-default at every function (API5) is the same fail-closed discipline one layer up from tenant resolution.
- **Strengthens** `[[propsignal-ai]]`, `[[supabase-rls]]`, `[[supabase-auth-model]]`, `[[2026-06-29-ultron-propsignal-enterprise-shell]]` (closes the Vision topic that audit routed here).
- **New page worth writing:** `[[entitlement-vs-authorization]]` — the distinction as a first-class concept page, since it now recurs across PropSignal and Alt. Ego.
- **New page worth writing:** `[[service-to-service-trust-boundary]]` — mTLS vs internal service token vs identity propagation, with the ASVS §8.3.3 rule that the service token never replaces the user token.
- **New page worth writing:** `[[cors-is-not-authorization]]` — short, high-value, with the Fetch §3.3 and Starlette-source quotes. Kenneth will need this again the first time someone on an Auctus deliverable says "we locked it down with CORS."

## Where we're uncertain

- **Is uvicorn `:8000` internet-exposed in the current PropSignal deploy?** Still unresolved from the 2026-06-29 audit. This is the P1/P2 pivot and only Kenneth can answer it. It changes urgency, not the fix.
- **I did not read PropSignal source this run.** All line references (`actions.ts:168`, `api/main.py:1128`, `:186`) come from Ultron's audit against branch `feat/enterprise-shell`. They may have moved since 2026-06-29 — verify before patching. *(inference)* The `PLAN_FEATURES` map I recommend may already exist in some form in the TS layer; if so, the work is making Python read it, not authoring it.
- **Starlette version.** I read `CORSMiddleware` from `master` on 2026-08-08, not the version pinned in PropSignal's `requirements.txt`. The `if origin is None → pass through` behavior has been stable for years, but the exact source lines are from `master`. *(unverified for the pinned version)*
- **NIST SP 800-204 quotes are secondhand.** PDF text extraction failed in this environment; the mTLS and service-level-authorization quotes come from the OWASP Microservices Security Cheat Sheet, which cites SP 800-204 as its foundation [7]. Treat those as trade-tier until read from the PDF directly. The ASVS, Fetch, RFC 9110, OWASP API Top 10, Starlette, Next.js and FastAPI quotes are all first-hand.
- **ASVS 5.0 read from the GitHub `master` branch**, not a tagged release artifact.
- **402 in practice.** RFC 9110 reserves it, but a meaningful share of SaaS APIs ship it for paywalls. If a future PropSignal client SDK wants a distinct branch, 402 is defensible — just know it's convention, not standard.

## If Kenneth wants to push further

1. **Write the enforcement matrix for PropSignal as an artifact, not prose.** One table: every engine endpoint × {authn, tenant authz, entitlement, quota} × where each is enforced today. That's a half-hour of grepping and it turns "did we cover them all?" from a judgment call into a diff. It's also the thing Ultron audits against next time, and the template Alt. Ego inherits.
2. **Dossier on internal service authentication for a two-service deploy** — mTLS (cert issuance, rotation, who terminates TLS on a Vercel/Railway-style host) vs. a shared HMAC-signed internal header, with a decision for PropSignal specifically. The honest question is whether mTLS is worth it below ~5 services; my prior is no, a rotated service token plus loopback binding is the right cost/benefit at Kenneth's scale, but that's *(inference)* and worth a real pass.

## Sources

Accessed 2026-08-08. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **WHATWG Fetch Standard, §3.3 CORS protocol and §4.10 CORS check.** https://fetch.spec.whatwg.org/#http-cors-protocol — the normative statement that CORS governs *response* sharing and that enforcement is a user-agent requirement. Tier: **primary**.
2. **FastAPI official docs — CORS (Cross-Origin Resource Sharing).** https://fastapi.tiangolo.com/tutorial/cors/ — vendor confirmation that the browser is the enforcing party; `CORSMiddleware` behavior for preflight vs simple requests. Tier: **primary**.
3. **Starlette source, `starlette/middleware/cors.py` (`master`, read 2026-08-08).** https://github.com/encode/starlette/blob/master/starlette/middleware/cors.py — the load-bearing proof: no-`Origin` pass-through, `simple_response` executes the app, and the in-source comment "it's up to the browser to enforce the CORS policy." Tier: **primary**.
4. **OWASP API Security Top 10 2023 — API5:2023 Broken Function Level Authorization.** https://owasp.org/API-Security/editions/2023/en/0xa5-broken-function-level-authorization/ — the named class; deny-by-default-per-function prevention rule. Tier: **primary**.
5. **OWASP ASVS 5.0, V8 Authorization.** https://github.com/OWASP/ASVS/blob/master/5.0/en/0x17-V8-Authorization.md — §8.3.1 trusted service layer, §8.3.2 immediacy of authz-input changes (the JWT-staleness rule), §8.3.3 originating-subject permissions (the intermediary rule), §8.2.3 field-level/BOPLA, §8.4.1 cross-tenant, §8.4.2 network location must not be the sole factor. Tier: **primary**.
6. **OWASP API Security Top 10 2023 — API4:2023 Unrestricted Resource Consumption.** https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/ — per-request paid third-party integrations; "configure spending limits for all service providers/API integrations." Tier: **primary**.
7. **OWASP Microservices Security Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Microservices_Security_Cheat_Sheet.html — edge-level vs service-level authorization, why gateway-only violates defense-in-depth, mTLS and identity-propagation patterns; cites NIST SP 800-204 as its foundation. Tier: **trade** (OWASP guidance; the NIST quotes within it are secondhand — see uncertainty).
8. **RFC 9110, HTTP Semantics, §15.5.2 / §15.5.3 / §15.5.4.** https://www.rfc-editor.org/rfc/rfc9110.txt — 401 requires `WWW-Authenticate`; 402 is "reserved for future use"; 403 is the correct code for valid-but-insufficient credentials. Tier: **primary**.
9. **GitHub Security Advisory GHSA-f82v-jwr5-mffw (CVE-2025-29927), Next.js middleware authorization bypass.** https://github.com/vercel/next.js/security/advisories/GHSA-f82v-jwr5-mffw — CVSS 9.1; patched in 14.2.25 (PropSignal's 14.2.35 is clear). Tier: **primary**.
10. **Next.js official docs — "How to implement authentication in Next.js" (v16.3.0, updated 2026-08-07).** https://nextjs.org/docs/app/guides/authentication — "should not be your only line of defense… checks as close as possible to your data source"; "multiple entry points"; Server Actions treated as public API endpoints. Tier: **primary**.
11. **Ultron audit, PropSignal enterprise shell, 2026-06-29** — `JARVIS/wiki/raw/agents/ultron/2026-06-29-propsignal-enterprise-shell.md`. The originating P2-1, plus threat model and file/line references. Tier: **primary** (first-party audit of Kenneth's own code).

### Triangulation notes

- **"CORS does not stop a non-browser caller"**: triangulated across [1] (spec assigns enforcement to the user agent; CORS check operates on the response), [3] (implementation passes no-`Origin` requests straight through; source comment states the browser enforces), and [2] (vendor doc describes the browser as the gate). Three independent levels — normative spec, running code, vendor doc — fully converge. No dissent found.
- **"Entitlement must be re-checked at the privileged tier"**: triangulated across [5] §8.3.1/§8.3.3, [4] (deny-by-default for every function), and [7] (edge-level authorization alone violates defense-in-depth). [7] adds the operational argument (gateway ownership vs. dev velocity) that the others omit; all three agree on the structural conclusion.
- **"Plan tier cannot live in a self-contained token"**: [5] §8.3.2 states the requirement and explicitly names self-contained tokens as the failure case. Second corroboration is mechanical rather than textual (Supabase token TTL + async webhook → unavoidable stale window), documented in [[2026-05-26-vision-jwt-vs-sessions-supabase-nextjs]]. Single strong normative source plus a derivation — flagged as such, but I could not refute it.
- **402 status**: [8] is unambiguous and dispositive. The counter-evidence is purely observed industry practice (Stripe, GitHub), which is convention, not a spec claim. No conflict — 402 is nonstandard *and* widely used.

Save to: JARVIS/wiki/raw/agents/vision/2026-08-08-entitlement-vs-authorization-two-tier-gates.md — ready to /ingest after save.
