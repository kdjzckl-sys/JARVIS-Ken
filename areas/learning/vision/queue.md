# Vision learning queue

> One topic per line. Top uncommented line is picked next by the daily 05:30 run.
> Consumed entries get `# `-commented automatically. Add new topics anywhere below.
> Keep it in lane: coding craft, security, CS fundamentals. Stack-relevant first.
> Auto-refill: when fewer than 3 uncommented topics remain, the daily run appends
> fresh in-lane topics under a `## Auto-refilled <date>` header — no repeats of
> anything already covered (existing briefs) or queued. You can still add your own.
> Lifetime cap: refill stops once the queue has held 50 topics total (active +
> consumed). At the cap, the run notifies inbox instead of refilling. Raise the
> cap in `bin/agents/prompts/vision-daily.md` (step 2) if you want it to keep going.

## From Ultron audits (priority — grounded in real findings)
# - Seeding new tenants from a shared reference dataset: separating operator-owned data from public reference data by provenance, and testing the boundary in the direction it leaks (primary → new tenant), not only tenant → tenant  [ultron wall-street-os 2026-10-15 P1]  [done 2026-10-16]
# - Revocation under rolling JWT sessions: re-deriving authorization from current state on every request (seat provenance, role, env-granted privilege) instead of relying on state written at sign-in  [ultron wall-street-os 2026-10-15 P1]  [done 2026-10-18]
# - Denial of service in hand-rolled file parsers: overlapping-entry zip bombs, archive-wide versus per-part budgets, and quadratic lazy-regex scanning on unclosed elements  [ultron wall-street-os 2026-10-15 P1]  [done 2026-10-19]
# - Multi-tenant invitation design: consent-to-join, collisions between invites from different tenants, forced tenant switching, and tenant-name impersonation  [ultron wall-street-os 2026-10-15 P1]  [done 2026-10-20]
# - Ambient authority versus capability scoping in an agent fleet: why an env-var "allow write" flag is not a security boundary when the credential sits in the same user environment as a Bash-capable agent, and what per-process credential scoping looks like on a single-user Windows box  [ultron jarvis 2026-10-19 P1]  [done 2026-10-21]
# - Overwrite-as-delete in secret stores: why upsert against a write-only (`sensitive`) secret is a destructive, irreversible operation, and how create-only / compare-and-set semantics and rotation runbooks make "we exposed no delete tool" actually hold  [ultron jarvis 2026-10-19 P1]  [done 2026-10-22]
# - Fail-open vs fail-closed in guard hooks and policy checks: why a gate that "denies on bad input" still allows on crash, missing interpreter or timeout, and how `onFailure: "block"`, exec-form interpreters and server-side `requiresUserInteraction` move enforcement to a layer that can't silently disappear (escape-guard.py shares the same launcher shape)  [ultron jarvis 2026-10-19 P1]  [done 2026-10-26]
# - Configuration as an execution surface: how env vars like `NODE_OPTIONS` (`--import`/`--require`), `npm_config_*`/`.npmrc` and app "enabled-when-present" flags turn "create a new env var" into code execution or auth bypass, and why create-only semantics don't make a key safe  [ultron jarvis 2026-10-19 P1]  [done 2026-10-29]

# - Shared-state rate limiters: why a prune or sweep must use a fixed horizon rather than the calling request's window, and how a single short-window caller becomes a reset switch for every other control sharing the table  [ultron auctus-portal 2026-08-22 P1]  [done 2026-08-23]
# - Postgres data-modifying CTEs: what `with pruned as (delete ...)` actually sees and affects inside one statement, snapshot visibility between branches, and why `on conflict do update ... where` is atomic where read-then-write is not  [ultron auctus-portal 2026-08-22 P1]  [done 2026-08-24]
# - Writing a regression test that is capable of failing: how to prove a new test discriminates by running it against the unfixed code first, and the recurring false-green shapes (a suite green because a secret is unset, a probe reading a record the exploit never touched, a marker absent from the response body it is meant to detect)  [ultron auctus-portal 2026-08-22 P2]  [done 2026-08-25]
# - Making an app fail loudly when its database schema is behind its deployed code — startup assertions, migration version tables, why "the migration ran somewhere" is not a deploy gate, and the trap of a health monitor that shares a dependency with the failure it is built to report  [ultron auctus-portal 2026-08-23 P0]  [done 2026-08-27]
# - Sizing layered rate limits against a hard external quota — when individually-correct per-kind buckets sum above the provider ceiling they were meant to protect, and why exemption from an internal budget is not exemption from the vendor's  [ultron auctus-portal 2026-08-23 P2]  [done 2026-08-31]

> Ultron's audit-mode briefs feed knowledge-gap topics here (Wire 1). The daily
> run picks the top uncommented line, so these are studied before the syllabus
> below. Tagged `[ultron <surface> <date> P<n>]` for provenance; EXEMPT from the
> 50-topic lifetime cap (the cap bounds the auto-generated syllabus, not real
> findings). Consumed entries get `# `-commented like any other.

# How authorization boundaries actually work in the Next.js App Router — why a layout is not an auth gate, how RSC flight payloads can carry a segment's rendered output into a response the layout appears to have blocked, and why the check belongs in the page/data-access layer  [ultron auctus-portal 2026-08-17 P0]  [done 2026-08-17]
# Deriving a trustworthy client IP behind a reverse proxy or CDN — why the leftmost `X-Forwarded-For` entry is attacker-controlled, the trusted-hop counting rule, and what this means for any rate limit or abuse control keyed on IP  [ultron auctus-portal 2026-08-17 P2]  [done 2026-08-20]
# Safe redirect-target validation after authentication — why `startsWith('/')` is not a relative-URL check, how browsers resolve protocol-relative (`//host`) and backslash (`/\host`) forms, the correct allowlist algorithm for a post-auth `returnTo`, and why signing a redirect target into an OAuth state parameter makes the CSRF defense vouch for the payload  [ultron alt-ego 2026-08-17 P1]  [done 2026-09-01]
# Fail-closed configuration design — why gating security on `NODE_ENV === 'production'` inverts the safe default, and the pattern of requiring an explicit opt-in token (`ALLOW_DEV_AUTH=1`) for every degraded mode; trace the four times this class has appeared in Kenneth stack (dev-identity header, empty-bearer-token accepted, null-tenant resolving to a shared default, and a destructive seed script gated on NODE_ENV while its destination came from PORTAL_DB_URL) — the general rule being that a script must be gated on where it WRITES, not on what the shell claims the environment is  [ultron alt-ego 2026-08-17 P1] [4th occurrence: ultron auctus-portal 2026-08-23 P1]  [done 2026-09-08]
# What a signature actually attests to — an HMAC proves the server said it, not that it is true. Designing a verifiable credential: which claims must be server-derived from authoritative state, which may be self-reported and must be labelled as such, and why an idempotency key must never contain a client-controlled field  [ultron alt-ego 2026-08-17 P1]  [done 2026-09-10]

# Supabase authorization layering — GRANT vs column-GRANT vs RLS policy composition, and why a server-side-only tool should be service-key-only (anon revoked) rather than lean on a `USING(true)` policy backed only by a column grant.  [ultron wow-brand-supabase-cockpit 2026-07-08 P2]  [done 2026-07-10]
# Shape validation vs. syntactic validation at a trust boundary — why `JSON.parse` succeeding is not evidence the data is what you expect, and how a schema check (zod/valibot) at the read boundary makes the silent-empty-read → overwrite failure structurally unrepresentable  [ultron jarvis 2026-07-29 P1]  [done 2026-07-30]
# Designing fail-closed authorization gates over LLM-written data — why a control keyed on one optional, loosely-typed field written by a non-deterministic producer is not a control, and what redundant / positive-assertion gating looks like instead  [ultron jarvis 2026-07-29 P1]  [done 2026-07-31]
# The trust contract for a human-in-the-loop approval queue — what a queue entry must and must not carry when its content originates in untrusted web text and its consumer holds live session credentials (lethal-trifecta avoidance by data design, not by prompt)  [ultron jarvis 2026-07-29 P2]  [done 2026-08-02]
# Unicode security in human-review controls — bidi overrides, zero-width and homoglyph attacks (Trojan Source, CVE-2021-42574), where to normalize, and why "the human reads it before approving" stops being a control without it  [ultron jarvis 2026-07-29 P2]  [done 2026-08-04]

# Lethal-trifecta isolation for account-scoped remote MCPs — when a tool grants full-account access with no read-only knob (e.g. Vercel MCP reading all project env vars), how to contain it: scoped URLs, limited-member OAuth identity vs owner, and never co-locating it with untrusted-content ingestion in the same agent session.  [ultron vercel-mcp-gate 2026-07-08 P1]  [done 2026-07-11]

# Safe post-auth redirect validation — why `new URL(userInput, origin)` is NOT an origin constraint (protocol-relative `//evil.com` and absolute URLs escape it), and the correct allowlist: accept only a single-leading-slash relative path, plus how a wildcard in the Supabase Auth redirect list widens it.  [ultron wow-cockpit-vercel-app 2026-07-08 P2]  [done 2026-07-14]

# Entitlement vs authorization as distinct server-side gates in a two-service (Next BFF + Python engine) architecture — why the paywall must be re-enforced at the privileged engine and not only the BFF, and how CORS is not an authz boundary for non-browser callers.  [ultron other 2026-06-29 P2]  [done 2026-08-08]
# Defense-in-depth for capability tokens: when a hashed-at-rest secret is also the value passed to the verifier and is readable by the holder via RLS — when does hashing actually buy you anything, and the raw-token-in / hash-stored / never-select-the-hash pattern.  [ultron other 2026-06-29 P3]

# Why Next.js middleware is not a security boundary: the App Router's middleware execution model, Edge Runtime constraints, historical bypass CVEs (CVE-2025-29927 x-middleware-subrequest header injection), and why defense-in-depth requires route-level auth() checks even when middleware appears to be a complete gate.  [ultron wall-street-os 2026-08-06 P1]

# SSRF and the confused-deputy problem in LLM-driven browser/tool agents: how injected URLs reach localhost/link-local/file:// surfaces, and the layered defenses (origin allowlists vs OS-level egress control vs network isolation)  [ultron jarvis 2026-06-18 P1]  [done 2026-06-22]
# MCP/npx supply-chain integrity: why a version pin without a hash-pinned lockfile still trusts the transitive tree at fetch time, and how lockfiles + pre-install close the runtime-fetch window  [ultron jarvis 2026-06-18 P2]  [done 2026-06-24]
# How to verify open-source repo provenance under naming-confusion / typosquat pressure — pinned-tag clones, commit verification, distinguishing canonical from copycat forks  [ultron other 2026-06-19 P1]  [done 2026-06-26]
# npm/Electron supply-chain attack surface at install time — install hooks (pre/post/prepare), git-submodule trust inheritance, and lockfile pinning (`npm ci` vs `npm install`)  [ultron other 2026-06-19 P1]  [done 2026-06-27]
# Fail-open vs fail-closed authentication on privileged local services — why a localhost bind is not an auth boundary against co-resident processes or a server-side proxy, and how to make optional auth fail closed when a surface is network-reachable  [ultron jarvis 2026-06-22 P0]  [done 2026-06-29]
# Channel-aware authorization in multi-entrypoint systems — when one handler (orchestrator) serves voice/text/SMS/email, how to make per-capability gates (shell, destructive ops) depend on the channel's trust level rather than a single global confirm flag that one entrypoint wires and others inherit  [ultron jarvis 2026-06-22 P1]  [done 2026-06-30]
# CSRF/SSRF on credential-less same-origin proxy routes — why a no-login proxy that holds a secret server-side is still drivable by a hostile page (side-effect-only attacks), and the Origin-check + forced-preflight custom-header pattern that closes it  [ultron jarvis 2026-06-22 P1]  [done 2026-07-01]
# Service-role client vs RLS-enforced (anon-key + caller-JWT) client in Supabase + Next.js — why routing app reads through the service-role client silently bypasses every RLS policy you wrote, and the serverClient/serviceClient split (user reads = anon+JWT, only seeds/jobs = service-role). Recurring (leadgen + PropSignal) — a model gap, not a slip.  [ultron leadgen-enterprise 2026-06-30 P0]  [done 2026-07-02]
# PostgREST `.or()` filter injection — how an unescaped search needle in a PostgREST `.or(...)` string lets a caller inject filter logic (comma/paren breakouts), why `%`/`_` escaping alone is insufficient, and the safe parameterization. Recurring (leadgen + PropSignal).  [ultron leadgen-enterprise 2026-06-30 P2]  [done 2026-07-03]
# Why RLS policies require the querying role to hold EXECUTE on functions they reference — so revoking EXECUTE on a SECURITY-DEFINER RLS-helper (e.g. `current_org_id()`) to "harden" it actually fails every query closed (permission denied for function), the opposite of the intent. When the Supabase `anon_security_definer_function_executable` linter WARN is a false alarm.  [ultron leadgen-enterprise 2026-07-01 P3]  [done 2026-07-04]
# Data-egress boundaries of "static code-analysis" / knowledge-graph dev tools: which local-first tools invoke a cloud LLM extraction pass by default, how to force AST/offline mode, and a pre-flight checklist for pointing any such tool at a repo that contains a security inventory or PII.  [ultron other 2026-07-01 P1]  [done 2026-07-06]
# IPv6 transition-mechanism address formats (6to4 `2002::/16`, Teredo `2001::/32`, ISATAP, NAT64 `64:ff9b::/96`) and how each embeds an IPv4 address — as SSRF deny-list bypass vectors, and the canonical complete private-IPv6 blocklist for a server-side URL fetcher.  [ultron other 2026-07-03 P2]  [done 2026-07-08]
# - Where a guardrail is enforced versus where an agent can run: a fence wired into one launcher (`agent-loop.ps1 --settings`) doesn't cover the others (`claude -p` via spawn.py, a bus engine, `_runner.ps1`, interactive sessions); how to inventory every process that can act as you and put the control at the layer they all share (OS principal, settings deny, file ACL)  [ultron jarvis 2026-11-18 P1]  [done 2026-11-20]
# - Why command-text denylists fail against a same-user agent: indirection (directory copy, archive extraction, patch, `git -C`, write-then-run a script) reaches a fenced file without naming it; what a real capability boundary looks like on Windows for an unattended fleet (separate user, file ACLs, AppContainer, a signed or out-of-tree hook)  [ultron jarvis 2026-11-20 P1]  [done 2026-11-21]

## Security — directly hits Kenneth's stack
# Supabase Row Level Security: how RLS is actually enforced, common policy bugs, and performance cost at scale  [done 2026-05-25]
# JWT vs server-side sessions for Next.js + Supabase auth — revocation, storage (httpOnly cookie vs localStorage), and the real tradeoffs  [done 2026-05-26]
# Prompt injection and tool-use authorization in LLM agent systems (directly relevant to JARVIS's own agents + MCP scopes)  [done 2026-05-27]
# Next.js server vs client component data-leak boundary — how secrets escape into the bundle and how to prevent it  [done 2026-05-31]
# Secrets hygiene end to end: .env handling, git history scrubbing, rotation, and detection (what GitHub secret scanning actually catches)  [done 2026-06-01]
# OWASP Top 10 (2021) — work through each category with a concrete Next.js/Supabase exploit + fix  [done 2026-06-05]

## Secure coding craft
# Input validation and output encoding done right — the difference, where each belongs, and the XSS/injection failure modes when you confuse them  [done 2026-06-06]
# CSRF in 2026: SameSite cookies, double-submit, and when you still need a token  [done 2026-06-08]
# Rate limiting that works: per-user vs per-IP, token bucket vs sliding window, and protecting AI endpoints from cost-abuse  [done 2026-06-09]
# Idempotency keys and safe retries for payment/state-changing API routes  [done 2026-06-10]

## Stack internals & system design
# PostgreSQL indexing: B-tree vs GIN vs partial indexes, and reading an EXPLAIN ANALYZE plan  [done 2026-06-11]
# The TypeScript type system as a correctness tool — narrowing, discriminated unions, and modeling impossible states out  [done 2026-06-12]
# HTTP caching + CDN semantics: Cache-Control, ETags, stale-while-revalidate, and how they bite a Next.js deploy  [done 2026-06-13]
# Database transaction isolation levels and the anomalies each one permits (with a concrete race-condition example)  [done 2026-06-14]

## CS fundamentals & crypto
# Hashing for passwords: bcrypt vs argon2id, work factors, and why fast hashes are the vuln  [done 2026-06-15]
# Public-key crypto applied: signatures vs encryption, what TLS actually negotiates in a handshake  [done 2026-06-16]
# Concurrency models compared: threads vs async/event-loop (Node, Python asyncio) — when each wins and the bugs each invites  [done 2026-06-17]

## DevSecOps
# Dependency supply-chain security: lockfile integrity, Dependabot, and the npm/pip attack surface  [done 2026-07-15]
# CI/CD secrets and the risks of running untrusted code in your pipeline (relevant to JARVIS's scheduled agents + hooks)  [done 2026-07-28]
# - 2026-07-11 | Rev Engine funnel | Deterministic source-grounding post-check as prompt-injection containment for untrusted web content fed to an LLM extraction step (model output only accepted if its claimed evidence is a literal substring of source). Reusable when Alt. Ego extracts persona data from user-supplied text.  [done 2026-08-05]
# - 2026-07-12 | Rev Engine Neon backend | App-level multi-tenancy on raw Postgres (no RLS): the null-tenant path MUST fail closed, not fall back to a shared DEFAULT_ORG_ID. resolveOrgId should throw on null when auth is required; the default belongs only behind an explicit single-tenant flag. Directly relevant when Alt. Ego / any Neon-backed surface adds per-request org auth.  [done 2026-08-06]

## Auto-refilled 2026-08-05

# Atomic writes and lost-update/TOCTOU races on file-backed state stores — why read-modify-write of a whole JSON/Markdown file is a race even when the write itself is os.replace-atomic, and the lock/CAS/append-only designs that fix it (JARVIS runtime/*, deals.json, decisions.json)  [done 2026-08-07]
# Version-range resolution vs lockfile vs node_modules drift — how a caret range silently resolves to an EOL major, what `npm ci` actually guarantees over `npm install`, and how to audit "what's pinned" against "what actually runs"  [done 2026-08-09]
# Child-process execution safety in Node and PowerShell on Windows — argv-array + shell:false vs shell string, PowerShell quoting/BOM traps, and why command injection is structurally impossible in one form and trivial in the other  [done 2026-08-11]
# Distributed rate limiting — why in-memory counters silently multiply by instance count, and the atomic token-bucket/sliding-window designs (Redis/Upstash Lua) that survive horizontal scale  [done 2026-08-12]
# Structured logging with PII and secret redaction by construction — field allowlists vs regex scrubbing, error-response hygiene, and keeping credentials out of disk logs and stack traces  [done 2026-09-11]
# OAuth 2.0 scope design and token lifetime as the real trust boundary — least-privilege scope selection, why an in-process `writable:false` flag is not a boundary when the refresh token holds write scope, and revocation/rotation mechanics  [done 2026-09-12]
# Content Security Policy on the Next.js App Router — nonce-based strict-dynamic CSP, what it actually stops after output encoding, and the report-only rollout path  [done 2026-09-13]
# Postgres connection management under serverless/edge — PgBouncer transaction vs session pooling, prepared-statement incompatibility, and connection exhaustion in Next.js route handlers  [done 2026-09-14]
# Algorithmic-complexity denial of service in parsers — expansion bombs, quadratic paths, and why an input-size cap is not a complexity bound; per-document budgets and wall-clock assertions as the real fix  [done 2026-09-15]
# Scheduled-task and service-account least privilege on Windows — task ACLs, stored credential scope, script integrity on the cron surface, and what an attacker who can write one .ps1 actually gets  [done 2026-09-17]
# Allowlist vs denylist in security gates, and choosing the fail direction deliberately — why `if (x === 'DANGEROUS') deny; else allow` is a different control from `if (ALLOWED.has(x)) allow; else deny`, and how to spot the inverted-default pattern in review [ultron jarvis 2026-08-17 P0]  [done 2026-09-18]
# Unicode normalization as a mandatory pre-step for any content-inspection filter — NFKC, zero-width and bidi controls, homoglyph confusables, and why a regex filter that skips normalization is defeated by ordinary copy-paste rather than by an attacker [ultron jarvis 2026-08-17 P1]  [done 2026-09-19]
# Prompt-injection defense for LLM-as-judge and evaluator pipelines — nonce-delimited data fencing, role separation, instruction-hierarchy prompts, and what tool-disarming does and does not bound [ultron jarvis 2026-08-17 P2]  [done 2026-09-21]
# Least-privilege for secret loading inside a process — why "load the whole .env" widens blast radius, how a template-expansion feature turns an in-memory secret table into an exfiltration primitive, and the capability-confinement patterns that prevent it [ultron jarvis 2026-08-17 P1]  [done 2026-09-22]
# Exactly-once processing for at-least-once webhook delivery — why an insert-based "claim" is not idempotency, how a claim differs from a lease, and why the acknowledgement on a duplicate must depend on whether the original attempt completed [ultron auctus-portal 2026-08-22 P1]  [done 2026-09-24]
# Forward-migration defaults in jsonb document stores — separating shape defaults from capability defaults, and the rule that an absent permission field always resolves to deny [ultron auctus-portal 2026-08-22 P1]  [done 2026-09-28]
# What makes an e-signature survive a hostile challenge under ESIGN/UETA — which audit fields must be server-authoritative, and the signed-nonce pattern for a provable client-observed timestamp [ultron auctus-portal 2026-08-22 P2]  [done 2026-09-29]

## Auto-refilled 2026-09-28

# Magic-link and passwordless auth threat model — token entropy and lifetime, single-use burn vs mail-scanner prefetch, binding the link to the requesting browser, and why the inbox becomes the root of trust (Alt. Ego auth.js, Auctus portal)  [done 2026-09-30]
# Next.js Server Actions as public POST endpoints — action-ID exposure, closure-captured values and their encryption, why every action needs its own authz + input validation, and the dead-code-elimination guarantees Next actually makes  [done 2026-10-01]
# Cookie security attributes in depth — __Host-/__Secure- prefixes, Domain scoping and subdomain takeover, Partitioned (CHIPS), and session fixation: rotating the session identifier on every privilege change  [done 2026-10-02]
# Timing and response-shape side channels in auth flows — user enumeration via latency and error text on login/magic-link endpoints, what timingSafeEqual does not cover (length, early return), and constant-work response design  [done 2026-10-04]
# Postgres row locking as a concurrency primitive — SELECT ... FOR UPDATE / NOWAIT / SKIP LOCKED, advisory locks vs row locks, and building a correct job queue on Postgres without a lost or double-run job  [done 2026-10-04]
# MCP authorization spec in depth — OAuth 2.1 for MCP servers, RFC 8707 resource indicators and audience binding, and why token passthrough turns an MCP server into a confused deputy (JARVIS MCP fleet)  [done 2026-10-05]
# Capacitor/WebView bridge security — which native plugins web content can call, allowNavigation and remote-content risk, deep-link/custom-scheme hijacking, and what the shipped bundle leaks to a device owner (Alt. Ego mobile)  [done 2026-10-06]
# Securing Python/Streamlit client deliverables — unauthenticated-by-default hosting, st.secrets and session-state leakage between users, unsafe deserialization (pickle/joblib), and a minimum hardening checklist for Auctus handoffs  [done 2026-10-08]
# Postgres backup, point-in-time recovery, and restore drills — RPO/RTO as numbers, Neon branching/PITR vs pg_dump, and why an untested restore is not a backup (ties to the repo-restore wipe)  [done 2026-10-09]
# Property-based testing and fuzzing for validators and parsers — fast-check / Hypothesis, stating invariants instead of examples, shrinking, and where it finds the bugs example-based regression tests structurally miss  [done 2026-10-10]

## Auto-refilled 2026-10-09

# Webhook signature verification done right — HMAC over the exact raw body, timestamp tolerance and replay windows, constant-time compare, Stripe-Signature's multi-secret rotation, and why parsing JSON before verifying silently breaks it in a Next.js route handler (follow-up to the claim-vs-lease brief)  [done 2026-10-13]
# Authenticated encryption and envelope key management for secrets at rest in Postgres — AES-GCM nonce-reuse catastrophe, AEAD associated data to bind a ciphertext to its row, KMS/DEK envelope design, and rotating keys without downtime (OAuth refresh tokens, client credentials)  [done 2026-10-14]
# Zero-downtime Postgres schema migrations — the lock level each ALTER TABLE takes, lock_timeout and the lock queue pile-up, expand/contract, NOT VALID constraints, CREATE INDEX CONCURRENTLY, and backfills that don't block writes  [done 2026-10-15]
# Prototype pollution and unsafe object merging in Node/Next.js — __proto__ and constructor.prototype in JSON bodies, deep-merge and query-string parsers, gadget chains to authz bypass or RCE, and Object.create(null)/Map as the structural fix  [done 2026-11-03]
# File upload security — content-type sniffing vs declared type, polyglot and SVG-XSS uploads, image-decoder attack surface (sharp/libvips), presigned-URL scope and expiry, and serving user content from a separate origin  [done 2026-11-04]
# Email sender authentication — SPF, DKIM, DMARC alignment and policy, ARC, and why a sending domain without p=reject is spoofable in Kenneth's name; what auto-send deliverability actually depends on  [done 2026-11-04]
# OS-level sandboxing for agent tool execution — Windows job objects, AppContainer and restricted tokens, WSL/containers, filesystem and network allowlists, and why a prompt-level tool restriction is not a sandbox  [done 2026-11-06]
# Threat modeling as a pre-build method — data-flow diagrams, trust boundaries, STRIDE per element, attack trees, and turning a past Ultron audit into a reusable threat model for the next feature  [done 2026-11-07]
# Passkeys/WebAuthn, TOTP (RFC 6238) and account recovery — origin binding and why passkeys are phishing-resistant, TOTP replay windows, recovery codes, and why the recovery flow is usually the weakest auth path  [done 2026-11-08]
# Agent-runtime data at rest: where headless LLM CLIs and SDKs persist conversation transcripts, full request bodies and caches outside the working directory; why cleaning the temp cwd does not make a run ephemeral; and how to run one ephemerally and prove it (no-persistence flags, a filesystem diff before and after a run)  [ultron jarvis 2026-10-15 P2]  [done 2026-11-11]
