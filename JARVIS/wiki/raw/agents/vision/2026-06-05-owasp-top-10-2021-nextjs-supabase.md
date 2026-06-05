---
agent: vision
query: OWASP Top 10 (2021) — each category with a concrete Next.js/Supabase exploit + fix
date: 2026-06-05
mode: concept
domain: secure-coding
top_finding: Broken Access Control (A01) is the #1 risk and maps almost 1:1 onto the failure mode Kenneth's whole stack is built around — RLS not enabled / wrong-tenant filter / service_role on the client. Get A01 right and ~half the list collapses.
applies_to: [alt-ego, auctus, jarvis, general]
connects_to: [propsignal]
---

# OWASP Top 10 (2021) — mapped to Next.js + Supabase

## Mode
**concept** — this is foundational reference Kenneth is learning, not a single question (pulse) or a survey of disagreement (litreview). It's shaped for retention: each category gets the mechanism, a concrete exploit on his actual stack, and the fix. This becomes a wiki page Ultron cites in future audits. There is no prior Vision brief and `pages/concepts/` doesn't exist yet, so I'm writing this as the anchor page for the security-craft graph.

## Answer
The OWASP Top 10:2021 is a consensus ranking of the most critical web-app security risks, derived from data across ~500k applications plus a practitioner survey [1][2]. The current canonical list is still **2021** — a 2025 edition exists but as of Dec 2025 it is a **Release Candidate, not final** [9], so 2021 is what you build on now (caveats below).

The load-bearing insight for *your* stack: **A01 Broken Access Control is #1 (it hit 94% of tested apps)** [3], and on a Next.js + Supabase architecture, A01 *is* the central failure mode — RLS not enabled, a wrong/widened tenant filter, or a `service_role` key on the wrong side of the trust boundary. Ultron's PropSignal audit already found exactly this shape (P0-2: service_role behind one shared password, tenant isolation by a hardcoded constant instead of the database) [11]. Nail access control and a large fraction of the list stops being reachable.

The ten, in order: **A01** Broken Access Control · **A02** Cryptographic Failures · **A03** Injection · **A04** Insecure Design · **A05** Security Misconfiguration · **A06** Vulnerable & Outdated Components · **A07** Identification & Authentication Failures · **A08** Software & Data Integrity Failures · **A09** Security Logging & Monitoring Failures · **A10** Server-Side Request Forgery (SSRF) [1][2].

## How it works — each category, exploit on your stack, fix

### A01 — Broken Access Control
**Mechanism:** the app fails to enforce *who can do what to which record*. Covers IDOR, missing function-level checks, parameter/JWT tampering, CORS misconfig, forced browsing [3]. Maps CWE-862 (missing authz), CWE-863 (incorrect authz), CWE-639 (IDOR) [3].

**Alt. Ego exploit:** a Postgres table (say `personas`) is exposed through PostgREST/Supabase but **RLS was never enabled**. Supabase's own docs warn: tables in an exposed schema with no RLS are reachable by the API [10]. If the front end ever ships the `anon` key *and the table has a permissive policy or RLS off*, any user can `GET /rest/v1/personas?select=*` and read every user's data. Worse variant (the PropSignal one): the server holds `service_role`, which **bypasses RLS entirely** [10], and tenant scoping is just `org_id=eq.<constant>` appended in app code — one wrong filter and you've widened to all tenants [11].

**Fix:** (1) `ALTER TABLE personas ENABLE ROW LEVEL SECURITY` on *every* table in `public`, with policies like `USING (auth.uid() = user_id)` [10]. (2) Treat `service_role` as a god key — server-only, never in a `NEXT_PUBLIC_*` var, never behind a single shared password. (3) Make the **database** the access boundary (RLS under the caller's own JWT), not application code holding a privileged key — the model Ultron flagged the FastAPI tier doing correctly [11]. (4) Default deny.

### A02 — Cryptographic Failures
**Mechanism:** sensitive data unprotected in transit or at rest — no TLS, weak/reversible hashing, hardcoded keys, secrets in source [2]. (Renamed from 2017's "Sensitive Data Exposure" — the rename moves focus from the symptom to the root cause.)

**Your-stack exploit:** the recurring one across your repos is **secrets in tracked files** — the live `GROQ_API_KEY` in PropSignal's `secrets.toml` that was committed and scrubbed-but-not-rotated [11], and per JARVIS memory still active. A scrub rewrites refs you control; it does not invalidate the credential. For Alt. Ego: storing a password or recoverable token instead of an Argon2/bcrypt hash, or putting the Supabase service key client-side.

**Fix:** Supabase enforces TLS by default — don't undo it. Never store reversible secrets; password auth goes through Supabase Auth (which uses bcrypt server-side). Rotate any committed key in the *provider console* — that's the only thing that actually closes it. Keep keys in env/secret stores, gitignored, and verify history (`git log -S`).

### A03 — Injection
**Mechanism:** untrusted input is interpreted as code/query. SQL injection, NoSQL, OS command, and **XSS** all live here in 2021 (XSS merged into Injection) [2].

**Alt. Ego exploit (two flavors):**
- *SQL:* a Supabase `rpc()` Postgres function or Edge Function that builds SQL by string-concatenating a user param (`EXECUTE 'SELECT ... WHERE name = ''' || input || ''''`) → classic SQLi.
- *XSS:* React escapes by default, but `dangerouslySetInnerHTML` with a user-supplied persona bio renders attacker `<script>`. This is the exact pattern Ultron flagged in PropSignal's Streamlit `unsafe_allow_html=True` f-strings — same vuln class, different framework [11].

**Fix:** PostgREST/Supabase client queries are parameterized — use them. In SQL functions use parameters or `format(..., %L)`/quote_literal, never string concat. In React, never feed user data into `dangerouslySetInnerHTML` without sanitizing (DOMPurify). Server Actions in Next.js receive untrusted input — validate every arg (Zod) even though it "came from your own form."

### A04 — Insecure Design
**Mechanism:** the flaw is in the *architecture*, not a bug in code — a missing control that no amount of clean implementation fixes. New category in 2021 [2].

**Alt. Ego exploit:** designing the gamification/XP system with no server-side authority — the client computes XP and POSTs the result, so a user replays `{xp: 999999}`. Or a password-reset flow with no rate limit *by design*. No line of code is "wrong"; the design trusts the client.

**Fix:** threat-model before building (who attacks this, what do they want — Ultron's PropSignal brief models exactly this: screenshare leak, over-privileged deploy, scrape bot [11]). Establish trust boundaries: anything the client sends is hostile. Server is the source of truth for state that has value.

### A05 — Security Misconfiguration
**Mechanism:** insecure defaults, verbose errors, unnecessary features enabled, missing headers [2].

**Next.js exploit (real and recent):** **CVE-2025-29927** — a critical (CVSS 9.1) authorization bypass where an attacker sends the internal `x-middleware-subrequest` header to make Next.js *skip middleware entirely*, bypassing any auth/authz you put in `middleware.ts`. Affected 11.1.4→15.2.2; patched in 12.3.5 / 13.5.9 / 14.2.25 / 15.2.3 [4]. If Alt. Ego gates routes in middleware and runs an unpatched version, auth is bypassable with one header.

**Fix:** **pin Next.js ≥ 15.2.3** (or your branch's patched release) and check now. Architecturally: don't make middleware your *only* authz layer — defense in depth means the data layer (RLS) still refuses even if middleware is bypassed. Disable verbose error pages in prod, set security headers (CSP, HSTS), and review Supabase's `get_advisors` for misconfig.

### A06 — Vulnerable & Outdated Components
**Mechanism:** you ship known-vulnerable dependencies [2]. CVE-2025-29927 is *also* this category — an outdated `next` version.

**Your-stack exploit:** Alt. Ego's `node_modules` is hundreds of transitive deps; one with a known RCE/prototype-pollution CVE and you inherit it. PropSignal's unpinned `requirements.txt` (Ultron P3-1) is the Python mirror [11].

**Fix:** enable Dependabot / `npm audit` in CI, pin versions, subscribe to the Next.js and Supabase security advisories. This is the cheapest high-leverage control you're probably under-investing in.

### A07 — Identification & Authentication Failures
**Mechanism:** weak credentials, broken session/token handling, credential stuffing, no rate limit on login [2].

**Your-stack exploit:** PropSignal's session-state-scoped lockout (drop the cookie, counter resets) over a shared password named after the product — Ultron P1-3 + P2-1 [11]. For Alt. Ego: relying on a long-lived JWT with no revocation, so a stolen token is valid until expiry; or not verifying the JWT signature server-side and trusting client claims.

**Fix:** use Supabase Auth (it gives server-side rate limiting, secure session rotation, refresh-token rotation). Verify JWTs locally with the JWKS and **reject HS256** to block anon-key-confusion forging — the FastAPI tier in PropSignal does this correctly and is the pattern to copy [11]. Short-lived access tokens + a revocation check for sensitive actions.

### A08 — Software & Data Integrity Failures
**Mechanism:** trusting code/data without verifying integrity — unsigned updates, insecure deserialization, **compromised CI/CD pipelines** [2]. New in 2021; absorbs insecure deserialization.

**Your-stack exploit:** the JARVIS auto-commit Stop hook + agent cron jobs are a CI-shaped surface — a malicious dependency or a poisoned config could execute in that automated context. For Alt. Ego: pulling a build script or GitHub Action from an unpinned third-party `@main` ref that gets compromised (the tj-actions style supply-chain attack).

**Fix:** pin GitHub Actions to commit SHAs, not tags. Don't deserialize untrusted data into objects. Verify integrity (lockfiles, SRI for CDN scripts). For JARVIS: treat the hook/cron execution context as privileged and review what it can reach.

### A09 — Security Logging & Monitoring Failures
**Mechanism:** you can't detect or respond to an attack because nothing's logged or alerted [2].

**Your-stack exploit:** the `skip_mls_check` bypass in PropSignal happens and nobody knows, because it isn't logged to an audit trail — Ultron P1-1's fix was literally "log the bypass to `audit_events` with the actor" [11]. For Alt. Ego: a credential-stuffing run against login produces no alert because failed auths aren't logged.

**Fix:** log security-relevant events (auth failures, authz denials, privileged actions) with actor + timestamp to an append-only audit table. Supabase gives you `get_logs`. Alert on anomalies. Don't log secrets/PII into the logs themselves (PropSignal's logging correctly truncates — keep that).

### A10 — Server-Side Request Forgery (SSRF)
**Mechanism:** the app fetches a user-supplied URL server-side, letting an attacker reach internal services (cloud metadata endpoints, internal APIs) [2]. New to the Top 10 in 2021 via community survey.

**Your-stack exploit:** an Alt. Ego or Auctus feature that fetches a user-provided URL server-side (avatar-from-URL, webhook, an LLM tool that browses) — attacker passes `http://169.254.169.254/...` (cloud metadata) or `http://localhost:54321` (Supabase internal) and exfiltrates credentials/internal data. This is *acutely* relevant to JARVIS and any agentic feature: an LLM tool that fetches URLs is an SSRF primitive, and prompt injection can drive it.

**Fix:** allowlist destination hosts/schemes, block private/link-local IP ranges and redirects to them, never reflect raw fetch responses back to the user. For agent tools (JARVIS, Alt. Ego AI features): constrain what the fetch tool can reach — this is where A10 meets LLM-security.

## How this applies to Kenneth's stack
- **Alt. Ego is an A01 machine.** Every table needs RLS on, every policy needs `auth.uid()` ownership, `service_role` stays server-only. If you internalize one thing: *the database is your access-control boundary, not your application code.* That single principle defuses A01 and a chunk of A03/A07.
- **Patch Next.js now.** CVE-2025-29927 (9.1) is a one-header auth bypass through middleware [4]. Check Alt. Ego's `next` version today; if it gates routes in `middleware.ts` on an unpatched version, that gate is theater.
- **PropSignal is your worked example.** Ultron's audit [11] already instantiated A01 (P0-2), A02 (P0-1 key), A03 (P1-2 HTML), A07 (P1-3/P2-1 auth), A09 (P1-1 missing audit log) on a surface you own. Re-read it through the Top 10 lens — it's the same ten categories in the wild.
- **JARVIS owns A08 + A10.** The auto-commit hook and agent crons are a CI/CD integrity surface (A08); any agent tool that fetches URLs is an SSRF primitive (A10) that prompt injection can weaponize. These are the two categories most specific to your agentic setup.

## How this connects to the wiki
- **Strengthens:** `[[propsignal]]` (Ultron's audit) — this brief is the taxonomy that audit's findings slot into; A01/A02/A03/A07/A09 each have a concrete PropSignal instance. Future Ultron audits can cite "A01 per the OWASP Top 10 page" instead of re-explaining.
- **New page worth writing:** `[[owasp-top-10-2021]]` — promote this brief to a stable concept page; it's the anchor the whole security-craft graph hangs off.
- **New page worth writing:** `[[supabase-rls]]` — RLS deserves its own deep page (enabling, policy patterns, `auth.uid()`, anon vs service_role, the "RLS off = exposed" trap); A01 leans on it heavily and Alt. Ego lives or dies on it.
- **New page worth writing:** `[[cve-2025-29927-nextjs-middleware-bypass]]` — dossier-grade; it's the single most relevant CVE to Alt. Ego's exact framework.
- **New page worth writing:** `[[ssrf]]` and `[[prompt-injection]]` — A10 + LLM-security intersect on JARVIS's agent tools; worth their own pages.

## Where we're uncertain
- **2021 vs 2025 versioning.** A 2025 edition exists but is a **Release Candidate as of Dec 2025, not final** [9]. When it finalizes: SSRF (A10:2021) folds into Broken Access Control; a new **Software Supply Chain Failures** category expands A06; **Security Misconfiguration** rises to #2; a new "Mishandling of Exceptional Conditions" appears [9]. None of this invalidates the 2021 mappings above — the *risks* persist, the *labels* shift. Treat 2021 as canonical until OWASP marks 2025 stable; revisit then.
- **CVE-2025-29927 patched-version specifics** [4] are from NVD/GitHub advisory; confirm against your exact `next` version with `npm ls next` before assuming you're safe.
- I did **not** read Alt. Ego's actual code this pass — the Alt. Ego exploits are *representative patterns*, not confirmed findings (inference). A real audit (dispatch Ultron at the `web/` tier) is the way to convert these into confirmed/refuted.
- The Supabase RLS summary [10] is from official docs but condensed by a fetch model; the "RLS off → no access via publishable key until policies exist" nuance is worth reading in full before relying on it as a guarantee.

## If Kenneth wants to push further
1. **Dispatch Ultron at Alt. Ego's `web/` tier** with this Top 10 as the rubric — convert the representative exploits above into confirmed/refuted findings against real code. Ultron's own PropSignal "Next pass" already named the `web/` tier as the priority audit.
2. **Let me write the `[[supabase-rls]]` dossier** — RLS is the single highest-leverage control in your stack and deserves the deep treatment (policy patterns, performance cost of policies at scale, `auth.uid()` in joins, the service_role escape hatch and when it's legitimate).

## Sources

Accessed 2026-06-05. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **OWASP Top 10:2021 — project home.** https://owasp.org/Top10/2021/ — authoritative list of the ten categories with codes. Tier: primary.
2. **OWASP Top Ten project.** https://owasp.org/www-project-top-ten/ — category names, what's new in 2021 (Insecure Design, SSRF, Integrity Failures), merges (XSS→Injection). Tier: primary.
3. **A01:2021 Broken Access Control.** https://owasp.org/Top10/2021/A01_2021-Broken_Access_Control/ — 94% prevalence, IDOR/JWT/CORS sub-types, CWE-862/863/639 mapping, prevention. Tier: primary.
4. **CVE-2025-29927 (NVD).** https://nvd.nist.gov/vuln/detail/CVE-2025-29927 — Next.js middleware bypass via `x-middleware-subrequest`, CVSS 9.1, affected/patched versions. Tier: primary.
9. **OWASP Top 10 2025 vs 2021 (Equixly).** https://equixly.com/blog/2025/12/01/owasp-top-10-2025-vs-2021/ — confirms 2025 is Release-Candidate status and the structural changes coming. Tier: trade (used only for version-status caveat, not a load-bearing security claim).
10. **Supabase — Row Level Security docs.** https://supabase.com/docs/guides/database/postgres/row-level-security — enabling RLS, `auth.uid()` policies, anon vs service_role, RLS-off exposure. Tier: primary.
11. **Ultron — PropSignal security audit (2026-05-31).** `wiki/raw/agents/ultron/2026-05-31-propsignal.md` — in-stack instances of A01/A02/A03/A07/A09; the worked example this taxonomy slots into. Tier: primary (internal).

### Triangulation notes
- **The canonical 2021 category list**: triangulated across the OWASP project home [1], the WebSearch result citing owasp.org [search], and the A01 sub-page [3] — all agree on codes A01–A10 and ordering. No disagreement.
- **CVE-2025-29927 mechanism and patched versions**: NVD [4] cross-checked against the GitHub advisory data surfaced in the same fetch (CVSS vector, version ranges) — consistent. Confirm against `npm ls next` locally before relying.
