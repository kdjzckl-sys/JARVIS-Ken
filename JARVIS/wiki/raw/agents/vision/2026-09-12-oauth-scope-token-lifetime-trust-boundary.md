---
agent: vision
query: OAuth 2.0 scope design and token lifetime as the real trust boundary — least-privilege scope selection, why an in-process `writable:false` flag is not a boundary when the refresh token holds write scope, and revocation/rotation mechanics
date: 2026-09-12
mode: concept
domain: secure-coding
top_finding: "RFC 6749 §6 settles it mechanically: a client may request a NARROWER scope at refresh time, but `If a new refresh token is issued, the refresh token scope MUST be identical to that of the refresh token included by the client in the request` — the refresh token's scope is a floor that no runtime code can lower, only the authorization server can. So `writable:false` can never be a boundary. Verified against live source: `jarvis-mcp-calendar` requests write scope on all three OAuth accounts while all three are `writable:false` — but NO token.json exists for any of them yet (`%LOCALAPPDATA%\\jarvis\\calendar-mcp\\` is absent), so the defect is LATENT and the fix is currently free. After the first consent it costs a re-consent plus a revoke."
applies_to: [jarvis, alt-ego, auctus, general]
connects_to: [2026-07-11-lethal-trifecta-account-scoped-mcp-isolation, 2026-09-08-fail-closed-configuration-design, 2026-08-19-structural-vs-procedural-invariants-client-boundary, 2026-09-01-authority-relative-urls-oauth-state, 2026-06-01-secrets-hygiene-end-to-end, 2026-08-08-entitlement-vs-authorization-two-tier-gates, 2026-07-02-supabase-service-role-vs-rls-client-split, 2026-05-26-jwt-vs-sessions-supabase-nextjs, supabase-auth-model, mcp-tool-poisoning, llm-agent-isolation-taxonomy, jarvis, alt-ego, auctus-systems-and-ops]
---

VERIFY: three load-bearing claims worth an adversarial pass before Kenneth writes code against them. **(1)** The 2026-08-04 calendar P2 is **latent, not live**: `ls %LOCALAPPDATA%\jarvis\calendar-mcp\` returns nothing and no `token.json` exists for `google-personal`, `google-business`, or `school-outlook`. No over-scoped refresh token has been minted yet. **(2)** The ledger's statement that `.claude/settings.json` has "ZERO deny rules" is **stale as of 2026-09-12** — it now has 6 deny rules (`allow: 61, deny: 6, ask: 0`). All six are Gmail/Outlook *send* verbs; none protect `config/`, so the finding's conclusion (any agent with Write can flip `writable`) still stands, but the stated fact does not. **(3)** The ledger's proposed Supabase fix `--project-ref=<ref>` is **an in-process flag, not a credential boundary** — read from `@supabase/mcp-server-supabase@0.8.2` dist source, it is parsed by `parseArgs` and passed as `projectId` into the server factory; the PAT itself still reaches every project. Supabase now ships **scoped personal access tokens**, which is the actual fix.

---

# OAuth scope and token lifetime: the credential is the boundary, the flag is the description

## Mode

**concept** — Kenneth has hit this class five times across five surfaces in ten weeks, so the goal is a structural rule he can apply without re-deriving, not a sixth finding. It carries dossier density in two places: I read the actual RFC text (6749, 9700, 7009, 8252) rather than summaries, and I read the live source of `jarvis-mcp-calendar`, `.mcp.json`, and the installed `@supabase/mcp-server-supabase@0.8.2` bundle rather than trusting the audit text. Two of the three things I checked against reality came back different from the ledger.

## Answer

An OAuth grant has exactly one enforcement point that an attacker on Kenneth's box cannot move: **the scope the authorization server recorded at consent time, carried by the refresh token.** Everything downstream of that — `writable:false`, `CALENDAR_ALLOW_WRITE`, `LINKEDIN_ALLOW_POST`, `VERCEL_ALLOW_WRITE`, `--project-ref` — is a predicate evaluated inside a process that already holds the credential. Anything that can read `token.json` can start its own process, skip the predicate, and exercise the full grant. RFC 9700 §4.14.1 states this as the reason refresh tokens are the prize: *"Refresh tokens are an attractive target for attackers because they represent the full scope of access granted to a certain client, and they are not further constrained to a specific resource"* [1].

The mechanical proof that runtime code can never fix an over-broad grant is RFC 6749 §6. A client **may** request a narrower scope on refresh — *"The requested scope MUST NOT include any scope not originally granted"* — so you can get a weaker access token. But the refresh token itself does not narrow: *"If a new refresh token is issued, the refresh token scope MUST be identical to that of the refresh token included by the client in the request"* [2]. Downscoping at runtime is voluntary and per-call; the floor only moves at consent. **Scope is set once, by a human, in a browser. That is the only moment it is cheap.**

For Kenneth specifically: the calendar MCP's over-scope is **not yet real** — no token has been minted — which makes this the one instance in the ledger that can still be fixed for free. Once consent happens, the fix costs a re-consent *plus* an explicit revoke of the old grant, because re-running `get-token.mjs` with narrower scopes does not retract the wider grant already recorded at Google.

## How it works

### 1. The three layers, and which one is load-bearing

| Layer | Example in Kenneth's stack | Enforced where | Movable by a local attacker? |
|---|---|---|---|
| Grant scope (refresh token) | `calendar.events`, `Calendars.ReadWrite`, `w_member_social` | Google / Microsoft / LinkedIn servers | **No** — only by revoke + re-consent |
| Credential scope | Stripe `rk_` restricted key, Supabase scoped PAT | Vendor server | **No** — but only if the vendor offers it |
| In-process flag | `writable:false`, `CALENDAR_ALLOW_WRITE`, `--read-only`, `--project-ref` | The MCP process | **Yes** — trivially |

The repo already says this out loud. `jarvis-mcp-calendar/lib/google.mjs:9-11`, written as a design note:

> *"get-token.mjs requests both so one consent covers both, but the real guard on writes is the `CALENDAR_ALLOW_WRITE` + `writable` gate, not the scope (see accounts.mjs)."*

That sentence is exactly inverted. The scope is the guard; the gate is the convenience. Ultron's through-line — *guards in this repo keep constraining the description of a thing rather than the thing* — is here in the repo's own comments, filed as intent rather than as a defect.

### 2. The calendar MCP, read from source

`get-token.mjs:73-76` requests from Google:
```
https://www.googleapis.com/auth/calendar.readonly
https://www.googleapis.com/auth/calendar.events
```
`get-token.mjs:174` requests from Microsoft: `offline_access Calendars.ReadWrite`.

All three OAuth accounts in `config/calendar-accounts.json` are `writable: false`. Google publishes `calendar.events.readonly` — *"View events on all your calendars"* — as a distinct scope [7], and `calendar.readonly` (*"See and download any calendar you can access"*) already covers every read path the server uses. So `calendar.events` buys **nothing** for a read-only account. Microsoft publishes `Calendars.Read` (*"Allows the app to read events in user calendars"*) with **AdminConsentRequired: No** [11], so the read-only variant is available without going through Seton Hall IT.

The sharpest line in the whole surface: `config/calendar-accounts.json` declares

> `"delete": "FORBIDDEN — no delete/cancel verb exists in the server. Cancelling is a human action."`

while `Calendars.ReadWrite` is documented as *"create, read, update, **and delete** events in user calendars"* [11]. The config forbids delete in the description. The credential it mints grants delete at Graph. If that `token.json` ever lands on disk, "no delete verb exists in the server" is true of *this* server and irrelevant to anything else running as Kenneth.

### 3. A finding the ledger doesn't have: the stored scope is also a description

`get-token.mjs:151` and `:223` write `scopes: SCOPE` into `token.json` — the **requested** scope string. RFC 6749 §3.3 exists precisely because these can differ: *"The authorization server MAY fully or partially ignore the scope requested... If the issued access token scope is different from the one requested, the authorization server MUST include the `scope` response parameter"* [2]. Google's token response carries that `scope` field [9]. `authStatus()` in `lib/accounts.mjs:139` reports `scopes: r.creds.scopes` to the `calendar_accounts` tool — so the tool tells the model what the client **asked for**, never what the server **granted**. Same class, one layer deeper, and it would mask a partial grant silently.

Fix is two lines: record `json.scope ?? SCOPE`, and fail the run if the granted set is a superset of what the account's `writable` bit justifies.

### 4. Rotation and reuse detection — what each provider actually does

RFC 9700 §4.14.2 gives authorization servers exactly two acceptable anti-replay mechanisms for public clients, and it is a **MUST**: *"Authorization servers MUST utilize one of these methods to detect refresh token replay by malicious actors for public clients"* — sender-constrained refresh tokens (mTLS per RFC 8705, or DPoP per RFC 9449), **or** refresh token rotation [1]. Rotation works by invalidating the previous token while retaining the relationship: if both attacker and legitimate client redeem, one presents an invalidated token, *"which will inform the authorization server of the breach... it will revoke the active refresh token. This stops the attack at the cost of forcing the legitimate client to obtain a fresh authorization grant"* [1].

**Microsoft does not do this.** Its own docs, updated 2026-06-15: *"Refresh tokens replace themselves with a fresh token upon every use. The Microsoft identity platform doesn't revoke old refresh tokens when used to fetch new access tokens"* [12]. That is rotation **without reuse detection** — the mechanism's entire security value is the invalidation, and Microsoft skips it. Note the consequence for `jarvis-mcp-calendar/lib/microsoft.mjs:48-49`, which comments *"Graph rotates refresh tokens; the new one is only kept in memory for this process"* and keeps replaying the on-disk one forever. That works **only because** Microsoft doesn't detect reuse. Against any RFC-9700-conformant AS, that code would trip the breach signal on the second process start and self-revoke the grant. It is correct by accident on this provider and portable to none.

Microsoft's refresh token is also broader than Google's by construction: *"Refresh tokens are bound to a combination of user and client, but aren't tied to a resource or tenant. A client can use a refresh token to acquire access tokens across any combination of resource and tenant where it has permission to do so"* [12]. So the Seton Hall grant is bounded by the **app registration's** consented permission set, not by what the calendar server asks for.

### 5. Lifetime — the second half of the boundary

| Provider | Refresh token dies when | Source |
|---|---|---|
| Google | user revokes; **6 months unused**; password change *if Gmail scopes*; >100 live tokens per account per client ID; admin restricts the service; **7 days if the consent screen is still in Testing** | [8] |
| Microsoft | **90 days** default (24h for SPA / email-OTP); revoked on user/admin revoke-all, and on password change only for password-based public-client tokens | [12] |
| Vercel PAT (self-hosted MCP) | **never, per Kenneth's config** | — |

Lifetime is the control that bounds a *missed* revocation. This is why the 2026-08-17 Alt. Ego P1-4 is the worst item on the ledger — a `service_role` key and JWT secret in a working `.env` for an abandoned Supabase project. That credential has **no expiry, no rotation, and no owner**, so the only thing that ever retires it is someone deliberately deleting the project. A credential whose lifetime is "forever" converts every future mistake into a permanent one.

Note the trade the calendar MCP is silently making: Google's 6-month-inactivity rule and Microsoft's 90-day lifetime both mean an unattended `JARVIS-CalendarWatch` cron **goes dark on a timer**. `lib/accounts.mjs:110` already anticipates the failure mode in a comment — *"a revoked or corrupt token means a calendar Kenneth BELIEVES is being read isn't"* — but nothing surfaces the expiry date. The `obtained` timestamp is stored; nothing computes `obtained + 90d`.

### 6. Revocation mechanics

RFC 7009 §5: *"Implementations MUST support the revocation of refresh tokens and SHOULD support the revocation of access tokens"* [3]. The asymmetry that matters, §2.1: if the submitted token is a refresh token and the AS supports access-token revocation, it *"SHOULD also invalidate all access tokens based on the same authorization grant"*; but if the token is an access token, the server only **MAY** revoke the refresh token [3]. **Revoke the refresh token, not the access token.** Google implements this at `https://oauth2.googleapis.com/revoke`, and its docs confirm the coupling runs the other way too: *"If the token is an access token and it has a corresponding refresh token, the refresh token will also be revoked"* [10].

RFC 7009 §5 also names the gap that makes short access-token lifetimes non-optional: *"If the authorization server does not support access token revocation, access tokens will not be immediately invalidated when the corresponding refresh token is revoked"* [3]. Revocation latency is bounded by access-token TTL, nothing else.

### 7. Downscoping mechanisms that exist on paper

RFC 8693 token exchange lets a client trade a token for one *"narrowly scoped for the downstream service"* [6] — the standard way to hand a subsystem less than you hold. RFC 9068 defines the JWT access token profile with `aud` and `scope` claims so a resource server can enforce audience restriction [5], and RFC 9700 §2.3 says access tokens *"SHOULD be audience-restricted to a specific resource server"* [1]. **(unverified)** I did not find documented RFC 8693 token-exchange endpoints for either Google's consumer Calendar flow or Entra's delegated Graph flow, so I'm treating downscoping-by-exchange as unavailable here rather than as an option Kenneth is declining. Google's *incremental authorization* + `include_granted_scopes=true` [9] is the practical substitute: request the minimum now, widen later at the moment write is actually needed, in a fresh consent.

### 8. Two smaller source-read findings

- `get-token.mjs:71` uses `http://localhost:8912/callback`. RFC 8252 §8.3: *"the use of localhost is NOT RECOMMENDED. Specifying a redirect URI with the loopback IP literal rather than localhost avoids inadvertently listening on network interfaces other than the loopback interface"* [4]. Google's own native-app guide agrees that loopback IP is the recommended mechanism [10]. Use `http://127.0.0.1:8912/callback`. P3 — the risk is binding beyond loopback and firewall/resolution flakiness, not code interception (PKCE is correctly implemented at `:81-82` with S256).
- The MCP authorization spec is **no help here by design**: *"Implementations using an STDIO transport SHOULD NOT follow this specification, and instead retrieve credentials from the environment"* [13]. Every one of Kenneth's ten MCP servers is stdio. The spec's strong machinery — RFC 8707 resource indicators, mandatory audience validation, *"MCP servers MUST NOT accept or transit any other tokens"* — applies to HTTP-transport servers and explicitly punts stdio credential scoping to the operator. **For Kenneth's fleet, the credential's own scope is the entire authorization story. There is no spec-provided backstop.**

## How this applies to Kenneth's stack

### The pattern is bigger than the ledger records: five `*_ALLOW_*` flags, one class

Read live from `.mcp.json` (2026-09-12):

| Server | What the credential actually grants | The in-process flag in front of it | Is least privilege available? |
|---|---|---|---|
| `calendar` (google ×2) | `calendar.readonly` **+ `calendar.events`** (write) | `CALENDAR_ALLOW_WRITE` + `writable:false` | **Yes — `calendar.readonly` alone.** Unused. |
| `calendar` (microsoft) | `Calendars.ReadWrite` (incl. **delete**) | same | **Yes — `Calendars.Read`, no admin consent.** Unused. |
| `linkedin` | `w_member_social` (post) | `LINKEDIN_ALLOW_POST` | No read-only variant — flag is the only option |
| `instagram` | `instagram_business_content_publish` | `INSTAGRAM_ALLOW_POST` | Inherently a write scope — flag is the only option |
| `vercel` (self-hosted) | `VERCEL_TOKEN`, no expiry | `VERCEL_ALLOW_WRITE` + `VERCEL_PROJECT_ID` | Token scope/expiry exist as knobs **(unverified — see below)** |
| `supabase` | account-wide **classic** PAT, all projects | `--read-only` (+ no `--project-ref`) | **Yes — scoped PAT.** Unused. |
| `stripe` | `rk_` restricted key | none — and none needed | **Already correct.** The key IS the boundary. |

Three of these — LinkedIn, Instagram, and to a degree Vercel — are cases where the flag is the *only* lever the vendor offers, and the correct response is the Vercel-brief conclusion: session isolation and never-headless, not a better flag. **Three others — both calendar providers and Supabase — have a real credential-level boundary sitting unused.** That is the actionable set. Stripe is the reference implementation: `@stripe/mcp@0.3.3` has no `--tools` flag, which forced the scope decision onto the human at key-creation time, and that accident produced the strongest boundary in the fleet.

### Concrete, in priority order

**1. Calendar MCP — fix before the first consent (XS, and the window is open now).** Derive `SCOPE` from `account.writable` in `get-token.mjs`:

- Google, `writable:false` → `calendar.readonly` only.
- Google, `writable:true` → `calendar.readonly calendar.events`.
- Microsoft, `writable:false` → `offline_access Calendars.Read`.
- Microsoft, `writable:true` → `offline_access Calendars.ReadWrite`.

This is the one change that converts a description into a boundary: flipping `writable:true` in a JSON file now does nothing until a human re-runs `get-token.mjs` and re-consents in a browser. That closes finding #2 (the double-gate that degrades to a single gate) as a side effect — an agent that flips the JSON gets a config that disagrees with the credential, and the credential wins. Also record `json.scope` rather than the requested string, and assert the granted scope matches the `writable` bit at server start (the pattern from [[2026-08-27-schema-code-drift-startup-assertions]]).

**2. Supabase MCP — replace the classic PAT with a scoped one (S).** Supabase's docs are explicit: classic tokens *"carry your account's full access... every permission, on every organization and every project you belong to today, and on every one you create or join in the future"*; scoped tokens *"carry only the organizations, projects, and permissions you choose"*, with separate Read and Read-write levels per permission, and *"We recommend scoped tokens for everything, especially AI agents, automation scripts, and CI environments. If a token leaks, the blast radius stays small"* [15]. This is the fix the 2026-06-27 P2 was reaching for. `--project-ref` is not it — per the `0.8.2` dist source, it is a `parseArgs` flag passed as `projectId` into the server factory, so it shapes which tools get exposed and nothing about what the PAT can reach. `--read-only` is genuinely stronger than a boolean for the SQL path (*"Execute all queries as a read-only Postgres user"* [14] — a Postgres role, server-side), but it still rides an account-wide credential and still only binds the tools this process exposes.

This also directly reduces the 2026-08-17 Alt. Ego P1-4 blast radius: that finding's last line is that the account-wide PAT *still reaches live Alt. Ego PII in the abandoned project*. A scoped PAT that names only PropSignal/LeadSignal severs that link today, without waiting on the project deletion.

**3. Alt. Ego P1-4 — this is a lifetime problem, and deleting the project is the revoke.** Ultron's fix order is right and worth restating in this frame: the `service_role` key has no expiry and no rotation, so the only revocation primitive available is destroying the grant's issuer. Rotating is pointless when nothing uses it; deleting the Supabase project invalidates both keys at once. Until then, that key is the exact shape RFC 9700 §4.14.2 warns about — a credential carrying the full scope of a grant, with no expiration and no inactivity timeout. **Kill condition worth writing: if it still exists on 2026-10-01, it's not "pending cleanup," it's a standing credential nobody owns.**

**4. Vercel self-hosted MCP — name the lifetime trade.** Moving off the remote MCP fixed the `scope=openid` re-auth problem from the 2026-07-08 P1 and killed a hosted OAuth dependency. It also swapped a token that expired constantly for one that never expires. That is a real trade, not a pure win. **(unverified)** — I could not read Vercel's token-creation docs this session (`/docs/rest-api/tokens` 404s; the REST API reference index doesn't cover token scoping or expiry options), so I can't state what expiration granularity Vercel offers. Worth ten minutes in the dashboard: if a 90-day expiry exists, take it, and put the renewal on the same weekly cron as `pin-check.ps1` — the `modellab` lesson generalizes exactly here. **A pin is perishable; so is a grant. Both need a scheduled liveness check, not a belief.**

**5. Alt. Ego `android:autoVerify=false` (2026-07-14 P1) — the lifetime angle.** PKCE correctly blocks the code-for-token step, so this stays auth-DoS rather than takeover, as the ledger says. But note the interaction with lifetime: an intercepting app can burn authorization attempts indefinitely, and if a user re-tries enough times against Google, the **100-live-refresh-tokens-per-account-per-client-ID** limit [8] starts silently invalidating the oldest grants. A DoS on the callback can become a quiet revocation of working sessions elsewhere. That is a second reason to fix it beyond the annoyance framing.

**6. The `setx CALENDAR_ALLOW_WRITE 1` line in `SETUP.md:318` should go.** `setx` writes to the persistent user environment, so it arms *every* future scheduled and headless dispatch at once, permanently, from a one-line copy-paste. The `writeGate` design intends "only when you mean it" — the SETUP line's own comment says so. Replace with a per-invocation `$env:CALENDAR_ALLOW_WRITE=1` in the single session that means it. This is the [[2026-09-08-fail-closed-configuration-design]] lesson again: a persistent machine-wide variable is not an opt-in, it's a default with extra steps.

### The rule to carry forward

**Before adding any credential to `.mcp.json`, answer one question in writing: what can this credential do if the process holding it is hostile?** If the answer is broader than the tool needs, the fix is at the credential — a narrower OAuth scope, a restricted key, a scoped PAT — and a flag is only acceptable when the vendor offers nothing else, in which case the containment is session isolation, never headless, per [[2026-07-11-lethal-trifecta-account-scoped-mcp-isolation]]. That belongs in `docs/production-stack-checklist.md` as a gate, because the cheapest moment to set scope is before the first consent, and there is exactly one of those per grant.

## How this connects to the wiki

- **Strengthens:** [[2026-08-19-structural-vs-procedural-invariants-client-boundary]] — this is the same distinction at the credential layer. `writable:false` is procedural (a check someone must run); the refresh token's scope is structural (a capability that doesn't exist).
- **Strengthens:** [[2026-07-11-lethal-trifecta-account-scoped-mcp-isolation]] — that brief concluded that for a full-account tool with no read-only knob, containment falls entirely on identity scope and session isolation. This brief supplies the general rule and finds three servers where the knob *does* exist and isn't used, which is a strictly better position than the Vercel case.
- **Strengthens:** [[2026-09-08-fail-closed-configuration-design]] — `CALENDAR_ALLOW_WRITE` unset means dry-run, which is a correct fail-closed default. The finding here is that fail-closed at the *wrong layer* still hands an attacker the open state for free.
- **Strengthens:** [[2026-06-01-secrets-hygiene-end-to-end]] — adds the lifetime axis: a secret with no expiry and no owner (Alt. Ego's `service_role`) is a different failure mode from a leaked secret, and needs a different control (scheduled expiry, not scanning).
- **Strengthens:** [[2026-08-08-entitlement-vs-authorization-two-tier-gates]] — same shape, different pair. There, plan tier couldn't live in the token because it flips mid-token-life. Here, write capability *does* live in the token and therefore cannot be revoked mid-life by code. The unifying question is always: which tier holds the source of truth, and what is its lifetime?
- **Contradicts (partially):** the security-ledger entry for `2026-06-27 | jarvis (mcp/supabase)` — its proposed fix, `--project-ref=<ref>`, is an in-process flag per the `0.8.2` source and does not constrain the PAT. The credential-level fix (scoped PAT) now exists and should supersede it. Ledger entry should be appended, not edited.
- **New page worth writing:** `[[oauth-scope-as-trust-boundary]]` — the three-layer table (grant scope / credential scope / in-process flag), the RFC 6749 §6 proof that runtime code can't lower the floor, and the per-provider rotation/lifetime matrix. This is the reusable concept; the calendar fix is just its first application.
- **New page worth writing:** `[[credential-lifetime-ownership]]` — every credential in the stack with its expiry, rotation mechanism, and named owner. Kenneth currently has at least two with "never / none / nobody" (Alt. Ego `service_role`, `VERCEL_TOKEN`), and the only reason he knows about the first one is that Ultron happened to audit that repo.

## Where we're uncertain

- **Vercel token scoping and expiry options are unverified.** `/docs/rest-api/tokens` returns 404 and the REST API reference index doesn't cover it. Recommendation #4 is conditional on what the dashboard actually offers.
- **Whether Microsoft's 90-day refresh-token lifetime resets on rotation for non-SPA clients is not stated in the docs.** The SPA note says additional tokens "carry over that expiration time"; nothing says the reverse for the 90-day case. **(inference)** the 90 days most likely runs from original issuance for the stored token the calendar MCP keeps replaying, which would put a hard expiry on the Seton Hall grant. Worth confirming empirically rather than assuming.
- **RFC 8693 availability on Google/Entra for these flows is unverified** — I found no documented token-exchange endpoint for the consumer Calendar or delegated Graph flow. Not load-bearing; downscoping-at-consent is the recommendation regardless.
- **RFC 9700 is dated January 2025**, not 2026. It updates 6749/6750/6819 and is BCP 240. It is current, but "2026 best practice" framing overstates its recency.
- **The MCP authorization spec revision read is `2025-06-18`.** A newer revision may exist; the stdio carve-out has been stable across revisions but I did not diff against a later one.
- **`writeGate()` was not exercised at runtime** — I read it and its self-tests (`selftest.mjs:184-201` covers both gates independently and jointly, which is good test design). The in-process logic is correct. The claim is that correct in-process logic is the wrong layer, not that it's buggy.
- **`.claude/settings.json` deny rules and `guard.ps1`'s protected set** — I confirmed 6 deny rules, all mail-send. I did not fully enumerate `bin/loops/guard.ps1`'s protected paths to confirm `config/` is absent; the ledger asserts it and I'm carrying that forward **(unverified)**.

## If Kenneth wants to push further

1. **Ship the calendar scope derivation now, before any consent, and time it.** It's maybe 20 lines. Then write down what the same fix would have cost after consent (revoke at `myaccount.google.com/permissions` + Azure, re-consent both, re-run get-token ×3, verify `authStatus` scopes). That delta — free vs. ~30 minutes and a browser round-trip per account — is the argument for putting a scope question in `docs/production-stack-checklist.md`, and it's more persuasive as a measured number than as a principle.
2. **Build `bin/creds/inventory.ps1` — deterministic, Class C, no LLM.** One row per credential in `.mcp.json` and every `.env`: provider, scope/permission set, issued date, expiry, rotation mechanism, owner. Bucket as EXPIRED / EXPIRING / NO-EXPIRY / UNKNOWN, same shape as `board/ledger.ps1`. Two things would have surfaced on their own: Alt. Ego's ownerless `service_role` and the never-expiring `VERCEL_TOKEN`. Both were found by an audit that happened to look; neither had a mechanism that would have raised its hand. Wire it into `/weekly` next to the kill-check scan.

## Sources

Accessed 2026-09-12. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **RFC 9700 — Best Current Practice for OAuth 2.0 Security (BCP 240, January 2025).** https://www.rfc-editor.org/rfc/rfc9700.txt — §2.3 access token privilege restriction; §2.2.2 and §4.14 refresh token protection, rotation, reuse detection, the MUST on replay detection for public clients. The load-bearing source for the whole brief. Tier: **primary**.
2. **RFC 6749 — The OAuth 2.0 Authorization Framework (October 2012).** https://www.rfc-editor.org/rfc/rfc6749.txt — §3.3 scope and the `scope` response parameter; §6 the refresh-scope identity rule that proves runtime downscoping can't lower the floor; §10.3/§10.4. Tier: **primary**.
3. **RFC 7009 — OAuth 2.0 Token Revocation (August 2013).** https://www.rfc-editor.org/rfc/rfc7009.txt — §2.1 the revoke-refresh-kills-access asymmetry; §5 the MUST/SHOULD split and the revocation-latency gap. Tier: **primary**.
4. **RFC 8252 — OAuth 2.0 for Native Apps (October 2017).** https://www.rfc-editor.org/rfc/rfc8252.txt — §7.3 loopback redirect construction; §8.3 `localhost` is NOT RECOMMENDED. Grounds the `get-token.mjs:71` P3. Tier: **primary**.
5. **RFC 9068 — JWT Profile for OAuth 2.0 Access Tokens (October 2021).** https://www.rfc-editor.org/rfc/rfc9068.txt — `aud` / `scope` claims and resource-server validation duty; the audience-restriction mechanism RFC 9700 §2.3 points at. Tier: **primary**.
6. **RFC 8693 — OAuth 2.0 Token Exchange (January 2020).** https://www.rfc-editor.org/rfc/rfc8693.txt — the standard downscoping mechanism; cited for what's specified, flagged as unverified for what these two providers implement. Tier: **primary**.
7. **Google — OAuth 2.0 Scopes for Google APIs.** https://developers.google.com/identity/protocols/oauth2/scopes — verbatim Calendar v3 scope strings; establishes that `calendar.events.readonly` and `calendar.readonly` exist, so the read-only path is available. Tier: **primary**.
8. **Google — Using OAuth 2.0 to Access Google APIs (last updated 2026-05-26 UTC).** https://developers.google.com/identity/protocols/oauth2 — the verbatim refresh-token expiration list: 6-month inactivity, 7-day Testing-mode, 100-tokens-per-account-per-client-ID, Gmail-scope password coupling. Tier: **primary**.
9. **Google — Using OAuth 2.0 for Web Server Applications.** https://developers.google.com/identity/protocols/oauth2/web-server — incremental authorization and `include_granted_scopes`; `access_type=offline` / `prompt=consent`; the `scope` field in the token response that `get-token.mjs` currently ignores. Tier: **primary**.
10. **Google — OAuth 2.0 for Mobile & Desktop Apps.** https://developers.google.com/identity/protocols/oauth2/native-app — the `https://oauth2.googleapis.com/revoke` endpoint and the access-token-revoke-kills-refresh-token coupling; loopback-IP-over-localhost recommendation. Tier: **primary**.
11. **Microsoft — Microsoft Graph permissions reference.** https://learn.microsoft.com/en-us/graph/permissions-reference — verbatim `Calendars.Read` / `Calendars.ReadBasic` / `Calendars.ReadWrite` descriptions and AdminConsentRequired: No. Establishes the read-only path needs no Seton Hall admin. Tier: **primary**.
12. **Microsoft — Refresh tokens in the Microsoft identity platform (updated 2026-06-15).** https://learn.microsoft.com/en-us/entra/identity-platform/refresh-tokens — 90-day/24-hour lifetimes; *"doesn't revoke old refresh tokens when used to fetch new access tokens"* (rotation without reuse detection); refresh tokens not tied to resource or tenant; the revocation matrix. Tier: **primary**.
13. **Model Context Protocol — Authorization (spec revision 2025-06-18).** https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization — the stdio carve-out (*"SHOULD NOT follow this specification, and instead retrieve credentials from the environment"*); RFC 8707 resource-indicator MUSTs; token-passthrough prohibition; access token privilege restriction. Tier: **primary**.
14. **Supabase — MCP Server docs.** https://supabase.com/docs/guides/ai-tools/mcp — `--read-only` as *"Execute all queries as a read-only Postgres user"*, `--project-ref` as *"Scope to a specific project (disables account tools)"*, `--features`, and the prompt-injection security-risks section. Tier: **primary**.
15. **Supabase — Personal Access Tokens.** https://supabase.com/docs/guides/platform/personal-access-tokens — Classic vs Scoped tokens verbatim; the per-permission Read / Read-write granularity; *"We recommend scoped tokens for everything, especially AI agents."* The credential-level fix for the 2026-06-27 P2. Tier: **primary**.
16. **Live source — `C:\Users\lionelke\Downloads\JARVIS\jarvis-mcp-calendar\`.** `get-token.mjs:71,73-76,151,174,223`; `lib/accounts.mjs:93-160`; `lib/google.mjs:1-46`; `lib/microsoft.mjs:25-52`; `selftest.mjs:184-201`; `SETUP.md:313-318`. Read this session. Tier: **primary**.
17. **Live config — `C:\Users\lionelke\Downloads\JARVIS\.mcp.json` and `C:\Users\lionelke\Downloads\JARVIS\config\calendar-accounts.json`.** The ten-server fleet with its five `*_ALLOW_*` flags; three `writable:false` OAuth accounts; the `"delete": "FORBIDDEN"` rule. Read this session. Tier: **primary**.
18. **Installed package source — `@supabase/mcp-server-supabase@0.8.2` (`dist/transports/stdio.js`) and `@stripe/mcp@0.3.3`.** Confirms `--read-only` / `--project-ref` / `--features` are `parseArgs` flags passed into the server factory, i.e. in-process. Tier: **primary**.
19. **Security ledger — `C:\Users\lionelke\Downloads\JARVIS\areas\learning\security-ledger.md`.** The five prior instances of this class plus the two adjacent Alt. Ego findings. Tier: **primary** (own prior audit record).

### Triangulation notes

- **"An in-process flag cannot bound an OAuth grant"**: triangulated across [1] §4.14.1 (refresh tokens *represent the full scope of access*, not further constrained), [2] §6 (new refresh token scope MUST be identical — the floor doesn't move), and [16] (the flag is evaluated inside the process that holds the credential). All three converge; the RFC 6749 §6 clause is the mechanical proof and the RFC 9700 line is the threat-model statement of the same fact.
- **"Rotation without reuse detection is not the RFC 9700 control"**: [1] §4.14.2 requires the *invalidation* — that's what produces the breach signal — while [12] states Microsoft *"doesn't revoke old refresh tokens when used."* These disagree on substance, not wording: Microsoft implements the token-replacement half and omits the detection half, so it satisfies neither of RFC 9700's two named MUST options for public clients. I could not find a Microsoft statement addressing this gap; flagging it as a genuine divergence between a BCP MUST and a major AS, not as my misreading.
- **"`--project-ref` is not a credential boundary"**: triangulated across [14] (docs describe it as *"disables account tools"*, a tool-exposure statement, not a credential statement), [18] (source: parsed by `parseArgs`, passed as `projectId` into the factory), and [15] (Supabase's own answer to account-wide reach is a *scoped token*, not a CLI flag — if the flag were the boundary, scoped tokens wouldn't be the recommendation for automation). Three independent reads converge against the ledger's proposed fix.
- **"The calendar defect is latent"**: single-method verification — filesystem check that `%LOCALAPPDATA%\jarvis\calendar-mcp\` and its three `token.json` files do not exist. Corroborated indirectly by `config/calendar-accounts.json`'s notes (`google-business` described as *"still blocked on OAuth"*, `school-outlook` `address` still `null` pending the device-code sign-in). Two signals agreeing, but both from the same box — if Kenneth ran `get-token.mjs` under a different `CALENDAR_CREDS` path or a different user profile, this conclusion breaks. Worth one direct confirmation from him before treating the free-fix window as real.

---

Save to: JARVIS/wiki/raw/agents/vision/2026-09-12-oauth-scope-token-lifetime-trust-boundary.md — ready to /ingest after save.
