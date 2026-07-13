# Vision run log

> One line per completed daily run, appended by the autonomous run.
> Format: `- YYYY-MM-DD — <topic> → <wiki-path> (mode: <mode>)`

<!-- runs appended below -->
- 2026-05-26 — JWT vs server-side sessions for Next.js + Supabase auth → wiki/raw/agents/vision/2026-05-26-jwt-vs-sessions-supabase-nextjs.md (mode: concept)
- 2026-05-27 — Prompt injection and tool-use authorization in LLM agent systems → wiki/raw/agents/vision/2026-05-27-prompt-injection-tool-use-authorization.md (mode: concept)
- 2026-05-31 — Next.js server vs client component data-leak boundary → wiki/raw/agents/vision/2026-05-31-nextjs-server-client-data-leak-boundary.md (mode: concept)
- 2026-06-01 — Secrets hygiene end to end (.env, history scrubbing, rotation, detection) → wiki/raw/agents/vision/2026-06-01-secrets-hygiene-end-to-end.md (mode: concept)
- 2026-06-05 — OWASP Top 10 (2021) — each category with a concrete Next.js/Supabase exploit + fix → wiki/raw/agents/vision/2026-06-05-owasp-top-10-2021-nextjs-supabase.md (mode: concept)
- 2026-06-06 — Input validation vs output encoding (the distinction, where each belongs, XSS/injection failure modes) → wiki/raw/agents/vision/2026-06-06-input-validation-vs-output-encoding.md (mode: concept)
- 2026-06-08 — CSRF in 2026: SameSite cookies, double-submit, and when you still need a token → wiki/raw/agents/vision/2026-06-08-csrf-samesite-double-submit-tokens.md (mode: concept)
- 2026-06-09 — Rate limiting that works: per-user vs per-IP, token bucket vs sliding window, protecting AI endpoints from cost-abuse → wiki/raw/agents/vision/2026-06-09-rate-limiting-per-user-per-ip-ai-cost-abuse.md (mode: concept)
- 2026-06-10 — Idempotency keys and safe retries for payment/state-changing API routes → wiki/raw/agents/vision/2026-06-10-idempotency-keys-safe-retries.md (mode: concept)
- 2026-06-11 — PostgreSQL indexing: B-tree vs GIN vs partial indexes, and reading an EXPLAIN ANALYZE plan → wiki/raw/agents/vision/2026-06-11-postgres-indexing-btree-gin-partial-explain.md (mode: concept)
- 2026-06-12 — The TypeScript type system as a correctness tool — narrowing, discriminated unions, and modeling impossible states out → wiki/raw/agents/vision/2026-06-12-typescript-types-as-correctness-tool.md (mode: concept)
- 2026-06-13 — HTTP caching + CDN semantics: Cache-Control, ETags, stale-while-revalidate, and how they bite a Next.js deploy → wiki/raw/agents/vision/2026-06-13-http-caching-cdn-nextjs.md (mode: concept)
- 2026-06-14 — Database transaction isolation levels and the anomalies each one permits (with a concrete race-condition example) → wiki/raw/agents/vision/2026-06-14-transaction-isolation-levels-postgres-write-skew.md (mode: concept)
- 2026-06-15 — Hashing for passwords: bcrypt vs argon2id, work factors, and why fast hashes are the vuln → wiki/raw/agents/vision/2026-06-15-password-hashing-bcrypt-argon2id-work-factors.md (mode: concept)
- 2026-06-16 — Public-key crypto applied: signatures vs encryption, what TLS actually negotiates in a handshake → wiki/raw/agents/vision/2026-06-16-public-key-crypto-signatures-vs-encryption-tls-handshake.md (mode: concept)
- 2026-06-17 — Concurrency models compared: threads vs async/event-loop (Node, Python asyncio) — when each wins and the bugs each invites → wiki/raw/agents/vision/2026-06-17-concurrency-models-threads-vs-event-loop.md (mode: concept)
- 2026-06-22 — SSRF and the confused-deputy problem in LLM-driven browser/tool agents (localhost/link-local/file:// surfaces, layered defenses) → wiki/raw/agents/vision/2026-06-22-ssrf-confused-deputy-llm-browser-agents.md (mode: concept)
- 2026-06-24 — MCP/npx supply-chain integrity: why a version pin without a hash-pinned lockfile still trusts the transitive tree at fetch time, and how lockfiles + pre-install close the runtime-fetch window → wiki/raw/agents/vision/2026-06-24-mcp-npx-supply-chain-integrity.md (mode: concept)
- 2026-06-26 — How to verify open-source repo provenance under naming-confusion / typosquat pressure — pinned-tag clones, commit verification, distinguishing canonical from copycat forks → wiki/raw/agents/vision/2026-06-26-repo-provenance-vs-typosquat-identity.md (mode: concept)
- 2026-06-27 — npm/Electron supply-chain attack surface at install time — install hooks (pre/post/prepare), git-submodule trust inheritance, lockfile pinning (npm ci vs npm install) → wiki/raw/agents/vision/2026-06-27-npm-electron-install-time-supply-chain.md (mode: concept)
- 2026-06-30 — Channel-aware authorization in multi-entrypoint systems — per-capability gates as a function of channel trust level, not a single global confirm flag → wiki/raw/agents/vision/2026-06-30-channel-aware-authorization-multi-entrypoint.md (mode: concept)
- 2026-07-01 — CSRF/SSRF on credential-less same-origin proxy routes (Origin-check + forced-preflight custom-header pattern) → wiki/raw/agents/vision/2026-07-01-csrf-credentialless-proxy-forced-preflight.md (mode: concept)
- 2026-07-02 — Service-role client vs RLS-enforced (anon-key + caller-JWT) client in Supabase + Next.js — serverClient/serviceClient split → wiki/raw/agents/vision/2026-07-02-supabase-service-role-vs-rls-client-split.md (mode: concept)
- 2026-07-03 — PostgREST `.or()` filter injection — unescaped search needle breaks the filter grammar, why %/_ escaping is insufficient, and safe parameterization → wiki/raw/agents/vision/2026-07-03-postgrest-or-filter-injection.md (mode: dossier)
- 2026-07-04 — Why RLS policies require the querying role to hold EXECUTE on referenced functions — revoking EXECUTE on a policy-referenced SECURITY-DEFINER helper fails every query closed (42501); when the `anon_security_definer_function_executable` linter WARN is a false alarm → wiki/raw/agents/vision/2026-07-04-rls-execute-security-definer-linter.md (mode: concept)
- 2026-07-06 — Data-egress boundaries of "static" code-analysis / knowledge-graph dev tools — which invoke a cloud LLM pass by default, how to force AST/offline mode, and a pre-flight checklist for a repo with a security inventory or PII → wiki/raw/agents/vision/2026-07-06-code-tool-data-egress-boundaries.md (mode: litreview)
- 2026-07-08 — IPv6 transition-mechanism address formats as SSRF deny-list bypass vectors → wiki/raw/agents/vision/2026-07-08-ipv6-transition-ssrf-blocklist.md (mode: dossier)
