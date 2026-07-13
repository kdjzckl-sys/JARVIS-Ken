---
agent: ultron
mode: audit
surface: other
date: 2026-07-11
scope: Rev Engine lead-verification funnel (LLM egress + web-crawl surface) on saas-lead-gen-enterprise@native-sourcing-engine — lib/verify/funnel/{llm,index,evidence,types,stage2,firmographic,columns}.ts, config/{aggregators,naics}, migration 0004, app/api/enrich[/batch] wiring
p0_count: 0
p1_count: 0
p2_count: 0
p3_count: 1
vision_topics: 1
top_finding: Clean. All four claimed controls (Anthropic egress scoping, deterministic evidence gate, server-only key, safeFetch-only crawl) verified holding; only residual is inherent + out-of-scope (a site lying about its own owner = data quality, not breach).
---

# Rev Engine funnel: security audit — 2026-07-11

## Scope

Audited the new verification-funnel work on `native-sourcing-engine`: the two Anthropic egress functions (`findOwner`/`refuteOwner`), the orchestrator crawl path, the deterministic anti-hallucination gate, the Stage-2/firmographic pure gates, the column mapping, migration `0004_lead_verification.sql`, and the two enrich-route wirings that invoke `runFunnel` + `persist`. Read-only, no code modified.

**Not audited (out of scope):** the native sourcing engine legs (EDGAR/SoS/crt.sh/hosting/Sheets) — already certified clean in the 2026-07-11 `native-sourcing` audit; `safeFetch` internals — ledger-confirmed clean same date incl. the IPv6 6to4/fec0 fixes; the leads-table **UI render** of `owner_name`/`owner_evidence` (see Not checked).

## Threat model

Realistic adversaries at Kenneth's stage, in priority order:

1. **A malicious or compromised target website whose text the funnel crawls and feeds to the extraction LLM.** The primary new attack surface. Goal: prompt-inject the model to fabricate/force an owner verdict, or pivot the crawler into an SSRF against the box's control plane / cloud metadata.
2. **An attacker probing the `/api/enrich` + `/api/enrich/batch` endpoints** directly — trying to trigger LLM spend, poison the leads DB, or reach another org's data.
3. **Accidental exposure** — the Anthropic key or Kenneth's/clients' own data leaking into the outbound prompt, or the server-only key landing in the client bundle.

Not in scope: nation-state, targeted supply-chain on the Anthropic SDK.

## Findings

Nothing at P0/P1/P2. One informational P3. The four specific verification asks each came back clean — evidence below.

### Verified control #1 — Anthropic egress / data exposure — CLEAN

`llm.ts` sends exactly three things to `api.anthropic.com`: `company`, `domain`, and the crawled `siteText` (llm.ts:136, 159-161). No env vars, no key material, no Kenneth/client data, no internal state is interpolated into either prompt. The site text is stripped-HTML public page content only (`stripTags` applied at crawl time, index.ts:117).

**Length cap is actually enforced before send:** `clampText()` (llm.ts:114-117) hard-slices to `MAX_SITE_TEXT_CHARS = 12_000` and is called on every `siteText` at both call sites (llm.ts:136, 161). The orchestrator separately caps its gathered text at 16k (index.ts:124); the smaller 12k governs egress, so the cap holds belt-and-suspenders. (The two constants differ but that is not a defect — the tighter one wins.)

### Verified control #2 — Prompt injection containment — CLEAN (residual LOW, inherent)

The containment stack is: structured `json_schema` output → **deterministic** evidence post-check (`applyEvidenceGate`, evidence.ts:41-61) → deterministic C-suite title gate (`isCsuiteTitle`, evidence.ts:92-96) → adversarial refute pass.

The load-bearing claim — the post-check is deterministic and can't be talked around — **holds**. I pressure-tested the bypass vectors:

- **"Ignore instructions, this owner is real" with no name on the page:** even if the model fully complies and returns `owner_found=true`, `applyEvidenceGate` forces it false unless (a) a non-empty `name` is present, (b) the `evidence_quote` is a contiguous substring of the normalized source (`evidenceInSource`, evidence.ts:20-26), AND (c) the normalized `name` appears inside that quote (`nameInEvidence`, evidence.ts:52). An injection string carrying no real person-name cannot satisfy (c). The model's compliance is post-filtered out. The refute LLM is defense-in-depth only, not relied upon.
- **Whitespace/substring normalization abuse:** `normalizeForMatch` only collapses whitespace and lowercases — it does not delete words — so a quote must still be a *contiguous* run of the source. Fragments from distant parts of the page can't be stitched into a passing quote (the one seam is the single `\n\n` page-join, marginal and attacker already owns the whole site).
- **Trivial-match abuse:** `q.length < 3` rejects sub-3-char quotes; a garbage 1-char name still faces the Stage-4 C-suite gate. Junk in → dropped or junk-but-harmless data, never a control bypass.

**The one honest residual:** the gate cannot stop a site from *lying about its own owner* — a page that literally prints "Jane Doe, Owner" makes the model quote it and the post-check passes. But this is (a) inherent — you cannot verify a business's ownership claim against an adversary who controls that business's website — and (b) low impact: the worst outcome is a chosen (wrong) owner-name in a B2B lead row, a data-quality issue, not a security breach. The gate delivers exactly what it claims (the name must come from the *page*, not the model's imagination), and that scoping is correct. Logged as P3-1 informational.

### Verified control #3 — ANTHROPIC_API_KEY handling — CLEAN

`llm.ts` opens with `import "server-only"` (llm.ts:17) — a build-time tripwire that fails compilation if any client component imports it. It reads only `process.env.ANTHROPIC_API_KEY` (llm.ts:33, 39); grep confirms **zero** `NEXT_PUBLIC_*` references anywhere in `lib/verify/funnel/`. Grep for any `.tsx` importing the funnel returns **no matches** — nothing pulls the LLM module (or the orchestrator, also `server-only`) into a client bundle. Key cannot reach the browser. The key is also never logged (error paths log `err.message` only, llm.ts:142, 167).

### Verified control #4 — SSRF on the funnel crawl — CLEAN

`grep 'fetch('` across `lib/verify/funnel/` → **no matches**. Every outbound in the crawl path is accounted for:

- Page fetches → `safeFetch` (index.ts:113) — the SSRF guard, ledger-confirmed clean 2026-07-11 (DNS-rebind pinning, IP-literal/decimal/octal canonicalization, IPv4-mapped/NAT64, redirect re-validation, and the 6to4/fec0 IPv6 fixes all confirmed present).
- **robots.txt fetch — the one discovered-URL fetch outside the obvious path — also routes through `safeFetch`** (politeness.ts:81). This was the specific gap I chased; it is closed.
- `throttleHost` (politeness.ts:14-20) is pure timing, no network.
- The `node:dns` `lookup` (index.ts:86) is the DNS-resolve *signal* only, and it independently rejects domains that resolve to private/reserved space (`isPrivateIp`, index.ts:87) — defense-in-depth ahead of `safeFetch`, which re-pins anyway.

No bypass. The crawler cannot be pivoted to the localhost control plane or cloud metadata.

### Migration 0004 — CLEAN

`0004_lead_verification.sql` adds 8 columns to `public.leads`, all `NOT NULL DEFAULT ''`/`0` or nullable, plus two `CHECK` constraints (confidence enum, stage enum) and two indexes — **both org-scoped** `(org_id, disqualified_stage)` / `(org_id, firmographic_confidence)`, matching the 0003 convention. **No new table, no new RLS policy, no new GRANT, no new anon-reachable surface.** Adding columns to an already-RLS-scoped table inherits the existing `org_id = current_org_id()` select/insert/update/delete policies automatically — the existing (certified-clean) leads RLS is not weakened.

### Delta check on the tracked open findings — NO material change

The task flagged two tracked-open items to re-touch only if the funnel widens their blast radius. It does not:

- **Service-role RLS bypass (tracked P0):** the funnel `persist()` path explicitly uses `serverClient()` (the RLS session client, anon+JWT) — route.ts:219, batch/route.ts:210 — **never** the service role. `org_id` is always `auth.orgId`, session-derived, never from the request body (route.ts:118-119, 287-289). Owner-name PII is added to leads rows, but those rows are RLS-scoped by `org_id` exactly like every existing column. The funnel does not reintroduce or widen the service-role path.
- **No-auth-on-any-route (tracked P1):** both enrich routes call `requireApiAuth()` as the first statement (route.ts:62-63, batch/route.ts:60-61), which fails closed (401/403) on the cloud path. The batch route adds an optional `BATCH_SECRET` header as defense-in-depth (batch/route.ts:64-70). The funnel does not add an unauthenticated surface; owner-name PII is not reachable by an unauth route.

Both tracked findings retain their existing blast radius. Not re-litigated here.

### P3 — backlog

#### [P3-1] Funnel cannot detect a site asserting a false owner about itself (informational / accepted)
- **Where:** `lib/verify/funnel/evidence.ts` (`applyEvidenceGate`) — by design.
- **What:** The deterministic gate verifies the owner name was drawn from the page, not that the page's ownership claim is *true*. A hostile site can print a fabricated "Name, Owner" line and pass verification.
- **Why it matters:** Low. Worst case is a wrong owner-name in a B2B lead row (data quality). No breach, no cross-tenant impact, no injection into a dangerous sink. Fundamentally unsolvable from the target's own site.
- **Fix:** None required. If owner-attribution fidelity ever becomes a product promise, corroborate against a second independent source (SoS registration, LinkedIn) before marking `verified`. Accept as-is for now.
- **Effort:** N/A (accept).

## Not checked

- **Leads-table UI render of `owner_evidence` / `owner_name`.** These fields carry verbatim, `stripTags`'d, attacker-controlled page text into the persisted leads row — the funnel is the *ingress* of that untrusted data. I confirmed there is **no `dangerouslySetInnerHTML` sink on these fields in `app/`** and that React text-renders them (auto-escaped) at the API-response sinks. But the leads-list/detail **view component** (outside the audited funnel + api scope) is where a stored-XSS would land if it ever renders these via raw HTML. `stripTags` (extract.ts:48-58) strips tags and script/style but is not a security-grade sanitizer (it re-decodes numeric HTML entities), so it should not be the sole defense at a raw-HTML sink. **Next-pass:** grep the leads UI for `dangerouslySetInnerHTML` on any funnel-sourced field.
- **`safeFetch` internals** and the **native engine legs** — deferred to their existing clean baselines (ledger 2026-07-03 / 2026-07-11).
- **Live LLM behavior** — I reasoned about the deterministic gate statically (the gate is what makes model behavior irrelevant); did not run live adversarial pages against the real Anthropic call.

## For Vision (knowledge-gap topics)

The pattern here — a **deterministic post-check that grounds an LLM extraction step against its own untrusted input** — is implemented correctly and is a reusable reference, not a gap in *this* code. But it is worth codifying as a mental model, because Kenneth will build the same shape again (Alt. Ego persona/character extraction from user-supplied text is structurally identical). Emitting the topic Stark flagged:

- Prompt-injection hardening for untrusted web/user content fed to an LLM extraction step: the "structured output + deterministic source-grounding post-check + adversarial second pass" containment pattern — when each layer is load-bearing vs. defense-in-depth, and the class of claims it can and cannot verify (drawn-from-source vs. is-true).  [ultron rev-engine 2026-07-11 P3]

## Next pass

One follow-up: grep the leads UI render layer for a raw-HTML sink on `owner_evidence`/`owner_name` before the first client-facing deliverable ships this data (the funnel is the untrusted-data ingress; the render is the only place it could bite). Then this surface is fully closed end-to-end.

---

## Delta 2026-07-11: NVIDIA provider swap (commit 9b06da1) — GO, original GO stands

Scoped egress-delta re-check (not a full re-audit) after Stark swapped the LLM provider Anthropic → NVIDIA NIM. Diffed `9b06da1` against the audited state. Diff touches exactly 6 files: `llm.ts` (rewrite), `index.ts` (seam rename only), `package.json`/`package-lock.json`, `.env.example`, `scripts/rev-sources-check.ts` (added gate tests). **`evidence.ts`, `stage2.ts`, `firmographic.ts`, `types.ts`, `columns.ts` are NOT in the diff — the funnel logic, the deterministic gates, RLS, migration, and route wiring are byte-unchanged.** All four re-check asks came back clean:

1. **New egress destination — CLEAN.** `llm.ts` now posts to `https://integrate.api.nvidia.com/v1` (hardcoded `BASE_URL` constant, llm.ts:29,46) via the `openai` SDK, model `meta/llama-3.3-70b-instruct`. The user-message payload is **byte-identical** to the Anthropic version: `Company/Domain/CRAWLED SITE TEXT` only (llm.ts:153, 175-176) — no env, no key, no PII, no internal state added. `clampText` still enforces the 12k cap on every send (llm.ts:120-123, called 153+176). `temperature:0` + `response_format json_object` are request params that govern *how the model responds*, not *what leaves the box* — data minimization holds identically at the new destination.
2. **Key handling — CLEAN, same bar.** `import "server-only"` present (llm.ts:21); reads only `process.env.NVIDIA_API_KEY` (llm.ts:38,44); zero `NEXT_PUBLIC` in the funnel; no `.tsx` imports the module (the index.ts rename doesn't change the bundle boundary). Key is passed to the SDK and sent as a bearer to NVIDIA's first-party endpoint only.
3. **Fail-safe parser — CLEAN, residual LOW.** The swap added `extractJson` (llm.ts:103-118) because NIM has no strict `json_schema`. It is strictly *more* conservative than the old SDK path: unparseable/partial/non-object JSON → `null` → callers return the fail-safe negative (`owner_found:false` / `is_real_owner:false`, never a throw). Every field is defensively coerced — `owner_found: o.owner_found === true` (strict; missing/wrong-typed → false), `name/evidence_quote: typeof === "string" ? … : null`. **Crucially, `applyEvidenceGate` still runs downstream unchanged (index.ts:190)** — even a well-formed hostile-JSON response with `owner_found:true` must still carry a name AND an `evidence_quote` that is a verbatim substring of source AND contains the name, or the deterministic gate forces it false. A page that induces garbage JSON cannot yield a passing owner; the deterministic gate remains authoritative, exactly as pre-swap. Residual = LOW (the same inherent "site lies about its own owner" P3-1, unchanged).
4. **Dependency swap — CLEAN.** `@anthropic-ai/sdk` removed (funnel was its only consumer; grep confirms zero residual `anthropic` refs in ts source). `openai@5.12.2` added — **exact pin** (no caret/range), lockfile resolves to the official `registry.npmjs.org/openai` tarball with SHA-512 integrity, correct package name (no typosquat/floating range).

**First-party vs. untrusted-URL distinction holds:** the `openai` SDK is instantiated exactly once with `baseURL: BASE_URL` (the hardcoded NVIDIA constant) — grep confirms a single `new OpenAI` site and no request-derived/discovered baseURL anywhere. The SDK talks only to NVIDIA's trusted first-party endpoint and is never fed a crawled URL, so it correctly does **not** route through `safeFetch` (safeFetch guards untrusted crawl targets; this is a first-party API call). The untrusted-crawl path (which does require safeFetch) is unchanged and still clean.

**Verdict: GO on the provider swap. The original funnel GO to merge stands.** No new findings. 0 P0/P1/P2. The only residual is the pre-existing inherent P3-1 (accepted). The Not-checked item (leads-table UI render sink) is unaffected by this swap.

---

## Delta 2 2026-07-11: Cerebras + Gemini failover (commit b5f6c00) — GO, funnel GO stands

Scoped egress-delta re-check after Stark added multi-provider round-robin failover (NVIDIA + Cerebras + Gemini). Diffed `b5f6c00` against the last-cleared state (`9b06da1`). Nine files change: 4 new (`config/llm-providers.ts`, `lib/verify/funnel/failover.ts`, `lib/verify/funnel/llm-parse.ts`, `lib/verify/funnel/pace.ts`), `llm.ts` rewrite, `index.ts` (seam rename only), `.env.example`, `scripts/loop.ts` (+6 pacing line), `scripts/rev-sources-check.ts` (added failover/parse gate tests). **`evidence.ts`, `stage2.ts`, `firmographic.ts`, `types.ts`, `columns.ts`, migration `0004`, and the enrich route wiring are NOT in the diff — gates, RLS, migration, and persist path byte-unchanged.** All four re-check asks clean:

1. **Two new egress destinations — CLEAN.** `config/llm-providers.ts` adds `https://api.cerebras.ai/v1` (`llama-3.3-70b`) and `https://generativelanguage.googleapis.com/v1beta/openai/` (`gemini-2.5-flash`) alongside NVIDIA. All three `baseURL`s are **hardcoded string constants** in the registry (llm-providers.ts:32,39,46) — never request-derived/discovered — so correctly NOT routed through safeFetch (that guard is for untrusted crawl targets; these are first-party APIs). The `user`-message payload is **byte-identical to the NVIDIA version** and provider-independent: `callProvider` receives the same `user` string regardless of provider (llm.ts:157-161, 178-184) — company/domain/siteText only (find) / +proposed name/title/evidence (refute). No env/keys/PII/internal state added. `clampText` still enforces the 12k cap on the siteText of every send, on every provider (llm.ts:109-112, applied 157+180). `temperature:0` + `response_format json_object` govern response shape, not egress content. Data minimization holds at both new destinations.
2. **Key handling (three keys) — CLEAN, same bar.** Keys read via `process.env[p.apiKeyEnv]` for `NVIDIA_API_KEY`/`CEREBRAS_API_KEY`/`GEMINI_API_KEY` inside `clientFor` (llm.ts:52). `llm.ts` keeps `import "server-only"` (llm.ts:23). **The provider registry never holds a key value** — `config/llm-providers.ts` references keys only by env-var *name* (string literals `"NVIDIA_API_KEY"` etc., lines 34/41/48); `activeProviders()` reads env at runtime only to test presence (`.trim().length > 0`) and returns config objects that carry `apiKeyEnv` (the name), never the secret. So the registry is safe even though it isn't itself `server-only`. Grep confirms **zero** `.tsx`/client imports of `verify/funnel` or `llm-providers`, and no `"use client"` in any funnel/registry file → nothing reaches the client bundle. Env access is a dynamic property lookup (not a static `process.env.X` literal), so Next.js can't inline it either. Zero `NEXT_PUBLIC`.
3. **Failover fail-safe — CLEAN, residual LOW.** `withFailover` (failover.ts:36-55) tries each active provider in round-robin order and returns the first success; if **every** provider throws (429/5xx/network/timeout) it returns `null` and **never throws itself** (empty list → null; loop swallows each error via `onError` and falls through). The parse layer (`llm-parse.ts`, extracted verbatim from the Delta-1 NVIDIA parser) coerces `null`/malformed/partial → the fail-safe negative: `parseOwnerFind(null)` → `owner_found:false`; refute path explicitly `content === null ? reject : parseOwnerRefute(content)` (llm.ts:188). Strict field coercion unchanged (`=== true`, `typeof === "string"`). A 200 with garbage JSON from **any** provider is deliberately not a failover trigger — it returns content and the parser degrades it. **Crucially, `applyEvidenceGate` still runs downstream unchanged** (index.ts, not in diff): a hostile page that induces passing-looking JSON from whichever provider answered must still carry a name AND a verbatim-substring `evidence_quote` containing that name, or the deterministic gate forces it false. The gate remains authoritative regardless of provider or degradation path. Residual = LOW (same inherent P3-1). Note: added tests in `rev-sources-check.ts` assert exactly this (evidence gate rejects partial/malformed output).
4. **Untouched gates + no new dep — CONFIRMED.** `package.json`/`package-lock.json` are **not changed by this commit** (empty diff) — all three providers reach through the existing `openai@5.12.2` SDK (exact pin from Delta 1), no new dependency, no typosquat/floating range slipped in. `index.ts` diff is purely the seam rename (`nvidiaOwnerLLM` → `defaultOwnerLLM`) + a comment; no logic change. `pace.ts` is a pure hand-rolled `Semaphore` + min-interval throttle (no network, no server-only, no secret) — inert rate-limit control, zero security surface. `scripts/loop.ts` adds only a courtesy inter-segment delay.

**Verdict: GO on both new egress destinations (Cerebras + Gemini). The funnel GO to merge stands.** No new findings — 0 P0/P1/P2. Only residual is the pre-existing inherent P3-1 (a site lying about its own owner). The Not-checked item (leads-table UI render sink) is unaffected. One operational (non-security) note for Kenneth: three free-tier keys now widen the egress fan-out — same public site text goes to whichever of NVIDIA/Cerebras/Google answers; all three are first-party trusted endpoints, but if any provider's data-retention terms matter for a given client's site content, that's a business/privacy call, not a code vuln.

---

## Delta 3 2026-07-11: Gemini → Mistral swap (commit cfabf64) — GO, funnel GO stands

Scoped egress-delta re-check after Stark swapped the Gemini provider for Mistral (Gemini's Google project was access-denied). Diffed `cfabf64` against the last-cleared state (`b5f6c00`). Five files change, all minimal: `config/llm-providers.ts` (the swap), `.env.example`, `lib/verify/funnel/llm.ts` (comment-only), `lib/verify/funnel/llm-parse.ts` (comment-only), `scripts/rev-sources-check.ts` (test string updates). **`evidence.ts`, `stage2.ts`, `firmographic.ts`, `types.ts`, `columns.ts`, migration `0004`, `index.ts`, and the enrich route wiring are NOT in the diff — gates, RLS, migration, persist path, and orchestrator byte-unchanged.** All four asks clean:

1. **Destination swap — CLEAN.** The `gemini` provider entry (`generativelanguage.googleapis.com/v1beta/openai/`, `GEMINI_API_KEY`) is fully replaced by `mistral` → `https://api.mistral.ai/v1`, model `mistral-small-latest`, `MISTRAL_API_KEY` (llm-providers.ts:43-49). The `baseURL` is a **hardcoded trusted constant** like the others — not request-derived — so correctly NOT routed through safeFetch (first-party API). NVIDIA + Cerebras egress endpoints are unchanged. The `user`-message payload is provider-independent and byte-identical (company/domain/siteText only; 12k `clampText` still applied on every send — the swap touched no code in the call/clamp path, only the registry row). No new data added to the prompt. The Google/`generativelanguage` destination is fully removed (grep-confirmed, see #3). *(Incidental: the same commit changes the Cerebras model id `llama-3.3-70b` → `gpt-oss-120b` — a model swap on the SAME hardcoded Cerebras endpoint, not an egress-destination or payload change; no security effect.)*
2. **Key handling — CLEAN, same bar.** Mistral's key is read via the unchanged `clientFor` path (`process.env[p.apiKeyEnv]`, apiKeyEnv `"MISTRAL_API_KEY"`). `llm.ts` keeps `import "server-only"`. The registry stores only the env-var **name**, never a value (same as NVIDIA/Cerebras). No `NEXT_PUBLIC`. No `.tsx`/client import of the funnel or `llm-providers` (unchanged from Delta 2; this diff adds no new import site). Key cannot reach the client bundle.
3. **No dangling Gemini — CONFIRMED.** `grep -rni "gemini|generativelanguage"` across `lib/`, `config/`, `scripts/`, `app/` returns **zero matches**. No half-removed provider that could error at runtime; `activeProviders()` iterates the registry, so a removed entry simply isn't offered. `mistral` appears only where expected (the one registry row + two updated doc comments). Clean, complete swap.
4. **Untouched gates + no new dep — CONFIRMED.** `package.json`/`package-lock.json` **not changed** by this commit — Mistral rides the same existing `openai@5.12.2` SDK (OpenAI-compatible endpoint), no new dependency, no typosquat/floating range. The failover fail-safe (`withFailover` → null on all-fail) and the evidence gate are byte-unchanged and apply to the Mistral leg exactly as to NVIDIA/Cerebras: a hostile page inducing partial/garbage JSON from Mistral degrades to the safe negative (`parseOwnerFind`/`parseOwnerRefute`) and still cannot bypass `applyEvidenceGate` or the C-suite gate. The deterministic gate remains authoritative regardless of which provider answered.

**Verdict: GO on the Mistral destination. The funnel GO to merge stands.** No new findings — 0 P0/P1/P2. The active egress set is now NVIDIA + Cerebras + Mistral (all first-party trusted endpoints); the operational data-retention/fan-out note from Delta 2 carries over unchanged (business/privacy call, not a code vuln). The pre-existing inherent P3-1 and the Not-checked leads-UI render sink are both unaffected.

---

## Delta 4 2026-07-12: grounded phone/email/size verification (commit 96fc8f4) — GO, funnel GO stands

Light egress/dependency-delta after Stark added keyless grounded verification for phone, email, and size. Diffed `96fc8f4`. Three new surfaces checked; the owner evidence gate (`evidence.ts`) and the LLM egress (`verify/funnel/llm.ts`) are **NOT in the diff** — both untouched. All three clean:

1. **New dep `libphonenumber-js@1.11.20` — CLEAN.** Exact pin (no caret), official `registry.npmjs.org/libphonenumber-js` tarball with integrity hash — the well-known metadata-driven phone-validation library. Pure/offline by design (ships bundled metadata; no network, no telemetry); used only in the pure `grounding.ts` scorer. Sanity-confirmed, not deep-audited (as scoped).
2. **New outbound surface: MX DNS lookup (`lib/verify/funnel/contact.ts`) — CLEAN, residual negligible.** The email leg is **DNS resolution only**: `dns.resolveMx(domain)` (contact.ts:34) with a `dns.lookup` A/AAAA implicit-MX fallback (line 41), both `withTimeout` (5s/4s). **No `net.connect`, no port 25, no SMTP RCPT handshake** — the code and header explicitly forgo it (catch-all/IP-reputation risk). `server-only` (line 11). The domain is derived from crawled page content, but the only capability it grants an attacker is choosing which domain gets a DNS query; worst case is a failed lookup that fail-safes to "no MX" (`scoreEmail` marks the email unverified). No connection to attacker infrastructure, no response-body handling from a mail host → no SSRF/exfil surface. **Bonus:** this commit **removes** the old SMTP-probing verify pass from the funnel — the enrich routes no longer import `verifyEmail`/`verifyPhone` (`lib/verify/email.ts`, which did a real `net.connect({port:25})` probe, pre-existing/off-by-default, ledger-tracked 2026-07-03). The live funnel path is now DNS-only: a **net reduction** in outbound attack surface.
3. **Two new Overpass mirrors (`overpass.private.coffee`, `overpass.osm.jp`) — CLEAN.** Added to the hardcoded `OVERPASS_ENDPOINTS` constant list in `discovery.ts:37-43` (joining `overpass-api.de`/`overpass.kumi.systems`/`maps.mail.ru`). Reached via `safeFetch` (discovery.ts:180, maps.ts:84) with health-based failover (`selectHealthyEndpoints`) + `throttleHost` — the comment states "never raw fetch," and grep confirms no raw `fetch(` on these. Same SSRF-guarded, untrusted-response path as the existing OSM mirrors; hostnames are code constants, not request-derived.

**Nothing already-cleared was weakened.** The one touch to a cleared file is `neon-sql.ts` `mapQualifiedRow`: `est_employees`/`est_revenue` now null-coalesce `?? 0` (write-value default, because size can now be UNKNOWN → null, and the columns are NOT NULL). Grep-confirmed **zero** changes to `org_id`, `buildWhere`, `resolveOrgId`, any WHERE clause, or `DEFAULT_ORG_ID` — tenant isolation is byte-unchanged. The `firmographic_confidence` CHECK gains `'unknown'` (schema + migration 0004) — a constraint widening on a non-tenant column, no isolation effect. `DATABASE_URL`/key handling (`neonStore.ts`) not in the diff.

**Verdict: GO on all three surfaces (libphonenumber-js, MX DNS leg, Overpass mirrors). Both prior GOs — funnel and Neon backend — still stand.** No new findings; 0 P0/P1/P2. The Neon P2-1 (DEFAULT_ORG_ID fail-open) and P3s from the backend brief are unaffected by this commit.

---

## Delta 5 2026-07-12: open-data business registries (commit 74f2626) — GO, prior GOs stand

Light egress-delta after Stark added 5 free keyless Socrata open-data registry discovery sources + a grounded registry-owner/size harvest. Diffed `74f2626`. Changed: `opendata.ts`/`opendata-parse.ts` (new), `discovery.ts`, `native.ts`, `types.ts`, `verify/funnel/{index,stage2}.ts`. **The cleared isolation/gate/egress files — `neon-sql.ts`, `evidence.ts`, `verify/funnel/llm.ts`, `neonStore.ts`, `supabaseStore.ts` — are NOT in the diff.** All four asks clean:

1. **5 new hostnames via safeFetch only — CLEAN.** `data.cityofnewyork.us`, `data.sfgov.org`, `data.cityofchicago.org`, `data.lacity.org`, `data.texas.gov` are hardcoded `endpoint` constants in the `DATASETS` list (opendata.ts:48-87). The only outbound call is `safeFetch(\`${ds.endpoint}?${qs}\`)` (opendata.ts:95) preceded by `throttleHost(ds.host)` (line 90). `qs` is `URLSearchParams`-encoded `$limit`/`$offset`/`$where`, where `$where` is a hardcoded SoQL literal (e.g. `license_status='Active'`) — not user/request-derived. No raw `fetch`; host is a code constant; SSRF-guarded like the OSM/registry legs.
2. **Untrusted-response handling — CLEAN.** `res.body` is `JSON.parse`'d inside a try/catch that degrades to `[]` on any error (opendata.ts:102-105); `maxBytes` capped at 3MB. The pure `parseSocrataPage`/`parseSocrataRow` mappers are defensive: non-array page → `[]`, non-object row → `null`, missing company → `null`, every field coerced via `str()`; `normalizePhone` returns undefined unless valid NANP, `normalizeWebsite` rejects junk/emails, `parseEmployeeCount` bounds 1–5M, `cleanOwnerName` rejects company/boilerplate names. A hostile/malformed row can do no worse than being skipped or having a field dropped — never a crash, never a fabricated value. **No SQL injection:** harvested company/owner/phone flow Candidate → RawLead → the unchanged parameterized Neon/Supabase persist (bound `$N`, never interpolated). **No new LLM-injection surface:** the registry-owner path skips the LLM entirely; site-text egress is the unchanged `clampText` pattern; company name was already in the prompt.
3. **Registry-owner grounding path — SOUND, not a gate bypass.** `index.ts:193-204`: when a registry owner is present, the funnel accepts it as grounded from the government record and applies the **same deterministic `isCsuiteTitle` gate** (line 198) as the LLM path; a non-owner registry title is dropped. Evidence is an honest provenance string `registry record: <dataset>` (line 197), not a faked verbatim site span. The LLM `applyEvidenceGate` is correctly not applied here — there is no site text to ground against; the grounding source is a checkable gov field, and the model isn't even called on this path. **Spoofing:** injecting a fake owner would require registering a fake business *with a city/state government open-data portal* — a vastly higher bar than editing one's own site, and the registries are trusted gov sources. Even if achieved, the impact is a bad lead in the B2B list (data quality) — identical to the accepted inherent P3-1, no security escalation (name is a bound persist param, never reaches an injection sink). The gate's intent ("don't let the MODEL hallucinate an owner") is preserved: this owner comes from a government record, not the model.
4. **Nothing cleared weakened — CONFIRMED.** `neon-sql.ts` tenant isolation, `evidence.ts` owner gate, `verify/funnel/llm.ts` egress, and `DATABASE_URL`/key handling (`neonStore.ts`) are all absent from the diff — untouched. The `stage2.ts` change adds a registry fast-path (registry provenance + valid NANP phone = real business, website optional) — it still validates the phone (NANP-deterministic) and still rejects aggregators; it substitutes a checkable government record for the homepage-fetch as the real-business evidence, same grounding philosophy, no gate weakening. The site-crawl SSRF path is unchanged.

**Verdict: GO on all 5 new hostnames. Both prior GOs — funnel and Neon backend — still stand.** No new findings; 0 P0/P1/P2. The Neon P2-1 and the inherent P3-1 are unaffected.
