---
agent: vision
query: Overwrite-as-delete in secret stores - why upsert against a write-only (sensitive) secret is a destructive, irreversible operation, and how create-only / compare-and-set semantics and rotation runbooks make "we exposed no delete tool" actually hold
date: 2026-10-22
mode: concept
domain: secure-coding
top_finding: On a store that is both write-only and unversioned (Vercel Secret, GitHub Actions secrets), every update verb is a delete verb; jarvis-mcp-vercel's set_env is now create-only and correct, but the ambient HKCU VERCEL_TOKEN (team scope, no expiry, read 2026-10-22) still reaches auctus-portal's 11/11 sensitive vars, so one curl with ?upsert=true from any bypass-mode Bash agent irreversibly overwrites a live client-portal secret today.
applies_to: [jarvis, auctus]
connects_to: [llm-agent-isolation-taxonomy, agent-config-governance, ambient-authority-vs-capability-scoping, aead-envelope-encryption-secrets-at-rest, revocation-rolling-jwt-sessions-request-time-authz]
---

# Overwrite-as-delete in secret stores

VERIFY: (1) Vercel's default POST /v10/projects/{id}/env (no upsert) refuses an existing key with 403 - documented, not exercised live here; (2) `mcp__neon__reset_postgres_role_password` is reachable from headless fleet runs (inference from enabledMcpjsonServers + no fleet-deny entry; not dispatched); (3) any copy of PORTAL_SECRET / PORTAL_ADMIN_KEY exists outside Vercel (unchecked).

## Mode
concept - this is a design principle (verb semantics on write-only stores) that Kenneth needs to carry into every secret-handling surface, grounded in one real P1 (Ultron 2026-10-19, jarvis-mcp-vercel P1-2).

## Answer
A secret store that will not give a value back (Vercel "Secret"/legacy `sensitive`, GitHub Actions secrets, user-created Stripe live keys) has no undo unless it also keeps versions. On such a store an upsert does two things: it destroys the old value and creates a new one. "We exposed no delete tool" is false as long as any update verb exists - upsert, PUT create-or-update, password reset, rotate-in-place. The fix has three parts. Make create and update separate verbs, and enforce create-only on the server (Vault `cas=0`, Vercel's default POST, HTTP `If-None-Match: *`). Make every update name the version it replaces (compare-and-set). Rotate by adding a new credential, accepting both, cutting over, and only then revoking - never in place. For Kenneth, the MCP fix landed correctly. The open hole is that the same credential sits ambient in the user environment, so the protection belongs to one client, not to the store.

## How it works

**1. Why an overwrite is a delete.** A store is defined by two independent properties: is the value readable after saving, and does the store keep prior versions?

| Store | Readable back? | Versions kept? | Default write on existing key | Overwrite = delete? |
|---|---|---|---|---|
| Vercel Secret / `sensitive` env var | No - "write-only after saving" [1] | None documented [1][3] | POST refuses with 403 "already exists"; `upsert=true` replaces the value [2] | **Yes** (with upsert) |
| GitHub Actions secret | No - GET returns name + timestamps only [6] | None | PUT "Creates or updates"; 201 vs 204, no precondition header documented [6] | **Yes, and there is no create-only primitive at all** |
| Supabase Edge Function secret (claude.ai connector) | Docs silent [9] | Docs silent | Connector tool "Creates or updates"; the human types the value in the dashboard [10] | Yes, but a human must supply the value |
| Neon role password | Shown once on reset | No | Reset "takes effect immediately"; old password "stops working on the next connection"; no grace window documented [8] | **Yes, at the source** - every consumer copy goes stale |
| Stripe secret / restricted key | User-created live keys: no, "can't reveal it later" [7] | No | Rotate revokes and replaces, with an optional expiry: "both the old and new keys work for up to 7 days" [7] | No, if the grace window is used |
| AWS Secrets Manager | Yes (with permission) | Yes - last 100, plus all from the last 24h; AWSPREVIOUS label moves automatically [5] | PutSecretValue always creates a new version; "you can't modify an existing version" [5] | **No** |
| HashiCorp Vault KV v2 | Yes (with policy) | Yes - `max_versions`, default 10 [4] | `cas=0`: write allowed only "if the key doesn't exist"; `cas=N` must match current version; `cas_required` forces it on every write [4] | **No** - delete is soft, `undelete` exists, `destroy` is a separate verb [4] |

The bottom two rows are the target design. The top rows are what Kenneth actually runs.

**2. Create-only must be enforced on the server.** A client that checks "does the key exist?" and then writes has a time-of-check/time-of-use gap. Another writer can create the key between the GET and the POST. A client-side check is only safe when the write itself is conditional on the server: Vault `cas=0` [4], Vercel's POST without `upsert` (403 on exists) [2], or HTTP `If-None-Match: *` / `If-Match: <etag>` (RFC 9110 sections 13.1.1-13.1.2 [11]). GitHub's secrets PUT has no such condition [6], so on GitHub a create-only tool can only narrow the race, never close it.

**3. Updates must name what they replace (compare-and-set).** `cas=N` in Vault, `If-Match` in HTTP, a `version`/`updated_at` predicate in SQL. Without it, two well-meant writers lose each other's update. This is the same lost-update class as a read-modify-write of a JSON file (Wire 2 rule 5). It is also why AWS's `ClientRequestToken` makes retries idempotent: same token and same data is a no-op, while same token and different data fails [5].

**4. Delete and destroy are different privileges.** Vault separates soft delete (data "will not be removed", undelete restores it) from destroy ("Permanently removes") [4]. A tool surface that offers "update" on an unversioned store has merged them, because update now includes destroy.

**5. Rotation is add-then-revoke, never replace.** The safe sequence: mint new -> deploy new alongside old (both accepted) -> verify traffic on new -> revoke old. Stripe builds the overlap into the product (up to 7 days) [7]. Neon's role reset does not offer one [8]. The dual-credential pattern there is a second role, a cut-over, then dropping the first. Vercel adds a wrinkle: env changes "only apply to new deployments" [3]. So after an overwrite, production keeps running the old value until the next deploy, but no API will hand that old value back. (inference) An Instant Rollback to an earlier deployment should restore the old value *at runtime*, because the value was fixed at that deployment's build. That restores availability, not the secret itself. Not verified against Vercel docs this run.

## How this applies to Kenneth's stack

**A. jarvis-mcp-vercel `vercel_set_env` - the original P1-2 is CLOSED for the MCP path.** Evidence, read 2026-10-22 at commit 2030ffee (index.mjs last touched 2026-10-19 11:31):
- `index.mjs:576-579` - `target` is required with `.min(1)` and no default (it used to default to all three environments).
- `index.mjs:580-583` - type is `sensitive|encrypted` only; `plain` is gone.
- `index.mjs:588-592` - `controlKeyReason` refuses NODE_*/npm/VERCEL_*/ADMIN/DEBUG keys, and production is refused unless the key is in `VERCEL_PROD_ENV_KEYS` (empty in HKCU today, so no production creates).
- `index.mjs:600-602` - a paginated listing is refused, because a clash check over a partial list proves nothing. This is the right instinct.
- `index.mjs:603-608` + `lib/shape.mjs:239-244` - `envClash` refuses any existing key on an overlapping target.
- `index.mjs:621-623` - the POST carries **no `upsert` parameter**, so Vercel's server-side 403 [2] closes the GET-then-POST race. This is the server-enforced create-only that section 2 requires.
- Fleet deny: `bin/lib/fleet-deny.json:12-15` lists all four write tools; `.claude/settings.json:106` puts a hook on them for interactive sessions.

What I actually executed vs only read (per les-00028): **ran** `node selftest.mjs` -> 52 passed, 0 failed (the ledger's 10-19 note says 50/50, so two checks were added since). **Ran** the exported `envClash` directly with five shapes (results below). **Read only, not executed:** the `vercel_set_env` handler end to end, the hook `vercel-write-gate.py`, and Vercel's 403-on-exists behaviour (documented [2], never exercised, since that would be a live write).

**B. The hole that is still open: the credential, not the tool. P1, live today.** Read-only checks on 2026-10-22: HKCU `VERCEL_TOKEN` is present (60 chars), `tokens/current` shows scope `team` with **no `expiresAt`**, and the token sees **11 projects** (one more than on 10-19: `trading-floor`), **auctus-portal included**. auctus-portal holds **11 env vars, 11/11 `sensitive`**. `%LOCALAPPDATA%\jarvis\vercel.token` does not exist, so P1-3 fix 3 has not happened. auctus-portal is still in the alt-ego team, so P1-3 fix 1 has not happened either.

So any bypass-mode agent with Bash (32 scheduled tasks per the 10-19 audit) can run `POST /v10/projects/auctus-portal/env?upsert=true` with `$VERCEL_TOKEN`, skipping the MCP entirely. On STRIPE_SECRET_KEY, PORTAL_SECRET or PORTAL_DB_URL, that is the overwrite-as-delete this topic is about, on Kenneth's only live, paying-client surface. The fleet-deny entries bind the MCP tool names. They do not bind `curl`. The create-only guarantee belongs to one client of the store, not to the store. This is exactly the gap yesterday's ambient-authority brief named, and the cheapest fix is still the one Ultron ranked first: **move auctus-portal to its own Vercel team** and keep no token for that team on this box. The next fix is to set an expiry on the next `Jarvis` token mint.

**C. Sibling update verbs that are not in fleet-deny.** All three appear in this session's tool list:
- `mcp__neon__reset_postgres_role_password` and `mcp__neon__rotate_credential` ("Replaces the secret material ... in place"). Neon's reset is immediate with no overlap [8]. Resetting the role behind auctus-portal's `PORTAL_DB_URL` loses no data, but it takes the portal down. Recovery then needs a human to paste a new connection string into a write-only Vercel var and redeploy. The Neon server's "never invoke destructiveHint tools autonomously" instruction is prompt text, not a gate. Whether these two tools carry `destructiveHint` is (unverified). Whether headless runs load the `neon` http server with a live OAuth grant is (inference) from `.claude/settings.local.json:15` and memory's "claude -p keeps MCP". Not dispatched.
- `mcp__claude_ai_Supabase__create_edge_function_secret` ("Creates or updates"). This is the best-designed of the three: the value is typed by the human in the Supabase dashboard and "never passes through the AI client", so an agent can trigger an overwrite prompt but cannot plant a known value. That design is worth copying for any future JARVIS secret-write tool. The local `supabase` MCP runs `--read-only` (`.mcp.json:28`).
- Fix (S): add `mcp__neon__reset_postgres_role_password`, `mcp__neon__rotate_credential`, `mcp__neon__revoke_credential` and `mcp__claude_ai_Supabase__create_edge_function_secret` to `fleet-deny.json` and the built-in floor. That makes "no headless credential-destroying verb" true across all three stores.

**D. A rotation runbook for auctus-portal's 11 secrets (the part that makes "no delete" survivable).** The rule: for every write-only secret, write down where the copy of record lives *outside* the write-only store, before you need it.
- `STRIPE_SECRET_KEY`: rotate in Stripe with an expiry (not "Now") -> edit in Vercel -> redeploy -> watch request logs on the old key -> let it expire [7]. Better still, per Stripe's own guidance, replace it with a restricted key (`rk_live_`) scoped to what checkout needs [7].
- `STRIPE_WEBHOOK_SECRET`: the 08-22 ledger entry verified the verifier accepts multiple `v1` signatures during a signing-secret rotation, so the overlap is already handled in code.
- `PORTAL_DB_URL`: do not use Neon's role reset (no overlap [8]). Create a second role, set the new URL, redeploy, verify, then drop the first role.
- `PORTAL_ADMIN_KEY`: rotating it revokes outstanding admin sessions through the `kf` claim (08-17 fix, ledger). That is the desired behaviour.
- `PORTAL_SECRET` (session/link HMAC key): rotating in place invalidates every outstanding signed session and link. A key ring with a `kid` (accept old + new, sign with new) is the add-then-revoke version. (inference) - not checked whether the portal supports more than one key.
- Self-generated secrets (PORTAL_SECRET, PORTAL_ADMIN_KEY) have **no upstream issuer** to re-fetch from. If Vercel is the only copy, an overwrite is a true loss, not just an outage. Escrow them in a password manager. Whether a copy exists today is (unchecked); I did not open any `.env.local`.

**E. Small code item in `envClash` (P3).** Probe against the real exported function, `lib/shape.mjs` @ 2030ffee:

| Existing var shape | Requested target | Result |
|---|---|---|
| `target: ["production"]` | production | CLASH (correct) |
| `target: "production"` (a string) | production | **throws TypeError** (`.some is not a function`) |
| `customEnvironmentIds` only | preview | null (allowed - no overlap, correct) |
| `target: ["preview"], gitBranch: "feat"` | preview | CLASH (over-strict, safe) |
| key `k` (lower case) | preview, key `K` | null (distinct key, server decides) |

The response schema types `target` as `{}` (any shape) [2]. A string target makes the handler throw before the POST, so it fails closed. But it surfaces as an unhandled error instead of a refusal. Fix: `[].concat(e?.target ?? [])` inside `envClash`. All 11 auctus-portal vars return arrays today (`Object[]`, checked), so this is latent.

**F. Carry-forward rule for anything Kenneth builds.** Any store Kenneth writes (Alt. Ego settings, JARVIS runtime JSON, a future secret broker) gets three properties: create and update are separate verbs, updates carry the version they replace, and the previous value survives at least one write. One grep pass for scripts that rewrite `.env` files or `setx` a key/token found no live writer (only a proposal doc). That grep was one regex, not exhaustive.

## How this connects to the wiki
- Strengthens: `[[llm-agent-isolation-taxonomy]]` - a tool-name deny is isolation at the tool layer only. Section B is a live case where the credential sits outside that layer.
- Strengthens: `[[agent-config-governance]]` - fleet-deny should be organized by *verb class* (destroy/overwrite credential), not by vendor, or each new MCP reopens the gap (section C).
- Builds on: Vision 2026-10-21 `ambient-authority-vs-capability-scoping` (same token, same unfinished fix) and 2026-10-14 `aead-envelope-encryption-secrets-at-rest` (key rings with `kid` are the same mechanism section D needs for PORTAL_SECRET).
- Builds on: Ultron 2026-10-19 `jarvis-mcp-vercel` audit, P1-2 (closed) and P1-3 (open).
- New page worth writing: `[[write-only-store-verb-semantics]]` - the readable x versioned table as a reusable lens for judging any secret store or tool surface.
- New page worth writing: `[[dual-credential-rotation]]` - add, accept both, cut over, revoke, with each vendor's overlap window.

## Where we're uncertain
- Vercel's 403-on-exists [2] is documented but was not exercised. It is the load-bearing reason the GET-then-POST race is closed. If Vercel ever changed the default to upsert, the MCP's guarantee would fall back to a racy client check.
- Vercel documents no env var version history [1][3]. The Activity Log records events, not values. I found no versioning, which is not the same as proving none exists.
- Supabase's Management API and CLI docs are silent on whether `secrets set` / bulk-create overwrites [9]. The connector's own description says "Creates or updates" [10], which settles it for the connector only.
- Neon: the docs don't say whether already-open sessions survive a reset [8]. Pooled serverless connections may mask the outage for a while.
- The RFC 9110 conditional-request sections [11] are cited from the spec's known structure and were not re-fetched this run.
- The project count moved from 10 to 11 since 10-19. Every new project in the alt-ego team inherits the same token reach.

## If Kenneth wants to push further
- Have Ultron confirm section C end to end: one headless dry dispatch that lists whether `mcp__neon__reset_postgres_role_password` is callable, then the deny entries, then the same dispatch again showing it denied.
- A second pass on key rings (`kid`, accept-N/sign-1) for PORTAL_SECRET and Alt. Ego's session key. That turns "rotation invalidates everyone" into a planned window.

## Sources

Accessed 2026-10-22. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade**, **scraped**.

1. **Vercel - Config and Secret environment variables** (last_updated 2026-08-28). https://vercel.com/docs/environment-variables/sensitive-environment-variables - Secret values "write-only after saving"; "Provide a new value to rotate the secret"; legacy Sensitive = Secret. Tier: primary.
2. **Vercel REST API - Create one or more environment variables** (last_updated 2026-10-22). https://vercel.com/docs/rest-api/reference/endpoints/projects/create-one-or-more-environment-variables - `upsert` "Allow override of environment variable if it already exists"; 403 "cannot be created because it already exists"; response `target` typed `{}`. Tier: primary.
3. **Vercel - Environment variables** (last_updated 2026-09-17). https://vercel.com/docs/environment-variables - "Any change you make to environment variables are not applied to previous deployments, they only apply to new deployments." Tier: primary.
4. **HashiCorp Vault - KV secrets engine v2 API.** https://developer.hashicorp.com/vault/api-docs/secret/kv/kv-v2 - `cas=0` create-only, `cas_required`, `max_versions` (default 10), delete/undelete/destroy. Tier: primary.
5. **AWS Secrets Manager - PutSecretValue.** https://docs.aws.amazon.com/secretsmanager/latest/apireference/API_PutSecretValue.html - immutable versions, AWSCURRENT/AWSPREVIOUS, ClientRequestToken idempotency. Tier: primary.
6. **GitHub REST - Actions secrets.** https://docs.github.com/en/rest/actions/secrets?apiVersion=2022-11-28 - PUT "Creates or updates", 201/204, no precondition headers, values never returned. Tier: primary.
7. **Stripe - API keys.** https://docs.stripe.com/keys - rotate with expiry, "both the old and new keys work for up to 7 days"; user-created live keys can't be revealed later; restricted keys recommended. Tier: primary.
8. **Neon - Manage roles.** https://neon.com/docs/manage/roles - reset "takes effect immediately"; "The old password stops working on the next connection"; branch-scoped. Tier: primary.
9. **Supabase - Edge Function secrets guide and CLI `secrets` reference.** https://supabase.com/docs/guides/functions/secrets ; https://supabase.com/docs/reference/cli/supabase-secrets-list ; https://supabase.com/docs/reference/api/v1-bulk-create-secrets - silent on overwrite and on what list returns. Tier: primary (silent).
10. **claude.ai Supabase connector tool description** for `create_edge_function_secret`, read from this session's tool schema 2026-10-22 - "Creates or updates ... The user enters the value in the Supabase dashboard; it never passes through the AI client." Tier: primary (tool contract).
11. **RFC 9110 HTTP Semantics, sections 13.1.1 If-Match and 13.1.2 If-None-Match.** https://www.rfc-editor.org/rfc/rfc9110 - conditional create/update. Not re-fetched this run. Tier: primary.
12. **Ultron - jarvis-mcp-vercel audit, 2026-10-19.** JARVIS/wiki/raw/agents/ultron/2026-10-19-jarvis-mcp-vercel.md - P1-2 (origin of this topic), P1-3 (token reach). Tier: primary (internal audit).
13. **Local source @ 2030ffee.** `jarvis-mcp-vercel/index.mjs:565-633`, `lib/shape.mjs:239-264`, `bin/lib/fleet-deny.json:4-21`, `.mcp.json:26-30,71-74`; selftest run 52/0; `envClash` probe; read-only Vercel API calls (`/v10/projects`, `/v5/user/tokens/current`, `/v10/projects/auctus-portal/env?decrypt=false`, key types only, no values). Tier: primary (measured).

Save to: JARVIS/wiki/raw/agents/vision/2026-10-22-overwrite-as-delete-secret-stores.md - ready to /ingest after save.
