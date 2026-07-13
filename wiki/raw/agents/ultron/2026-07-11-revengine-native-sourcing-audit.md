# Rev Engine Native Sourcing — Ultron Security Audit

date: 2026-07-11
verdict: GO
branch: native-sourcing-engine
repo: saas-lead-gen-enterprise

---

## Verdict summary

All P0 and P1 surfaces are clean. The prior open P2 (IPv6 6to4 2002::/16 decode gap from 2026-07-03) is confirmed fixed in the current `safeFetch.ts`. Two P2 design notes and one P3 informational note below — none block production.

---

## Findings by surface

### safeFetch / SSRF layer — PASS

Every SSRF control is present and correctly implemented. Verified:

- **Scheme allowlist** (`ALLOWED_SCHEMES = Set["http:", "https:"]`): only http/https, no file/ftp/gopher/data. Clean.
- **Credentials block** (`u.username || u.password`): checked before any network call. Clean.
- **Port allowlist** (`ALLOWED_PORTS = Set["", "80", "443", "8080", "8443"]`): empty port (scheme default) + standard web ports only; everything else throws. Clean.
- **IPv4 private-range deny**: full coverage — 0.0.0.0/8 ("this"), 10.0.0.0/8 (RFC1918), 100.64.0.0/10 (CGNAT), 127.0.0.0/8 (loopback), 169.254.0.0/16 (cloud metadata including 169.254.169.254), 172.16.0.0/12 (RFC1918), 192.168.0.0/16 (RFC1918), plus TEST-NET-1/2/3, benchmarking, multicast 224.0.0.0/4, reserved 240.0.0.0/4, and 192.88.99.0/24 (6to4 relay anycast). Clean.
- **IPv6 private-range deny**: full coverage — loopback (::1) and unspecified (::0), IPv4-mapped (::ffff:/96) with embedded-v4 validated via isPrivateIpv4, IPv4-compatible (::/96), NAT64 (64:ff9b::/96), 6to4 (2002::/16) with embedded-v4 decoded and validated (this was the 2026-07-03 P2 — confirmed fixed at safeFetch.ts:158-163), fc00::/7 ULA, fe80::/10 link-local, fec0::/10 site-local (deprecated), ff00::/8 multicast, 2001:db8::/32 documentation. Clean.
- **DNS-rebinding defense (pinningLookup)**: all A/AAAA records fetched with `{ all: true, verbatim: true }`, ANY private record in the answer set blocks the entire request (mixed public+private answer rejected), and the connection is pinned to the first validated IP — the TOCTOU window is closed. Clean.
- **Redirect re-validation**: every hop calls `assertSafeUrl(currentUrl)` before proceeding; max 3 redirects; POST degrades to GET on redirect (standard semantics). An open redirect to a private URL (e.g., 302 → http://169.254.169.254) is caught and blocked. Clean.
- **FetchBudget enforcement**: `spend()` throws `SsrfBlockedError` when either the wall-clock deadline or the request cap is exceeded; both checks are synchronous and run before the socket is opened. Clean.
- **IP-literal handling**: `assertSafeUrl` strips IPv6 brackets before `net.isIP()` check; private IP-literals are caught before the pinningLookup path is reached. Clean.

### EDGAR leg — PASS

- Both URLs (`efts.sec.gov`, `data.sec.gov`) are static string constants with only `encodeURIComponent(keyword)` (derived from `industryKeyword(industry)`, an internal map) in the query string — no user-controlled path segment or hostname.
- CIK used in the submissions URL (`CIK${cik}.json`) is derived by `cikFromAccession()`, internal arithmetic on the accession number, not user-supplied.
- `EDGAR_UA` is honest and descriptive per SEC developer policy.
- All fetches route through `safeFetch`. Clean.

### SoS leg — PASS

- Endpoints are static string constants: `https://data.ny.gov/resource/p6xy-dq7p.json` and `https://data.colorado.gov/resource/4ykn-tg5h.json`.
- Query params built via `URLSearchParams(params)` where all param values are hardcoded strings in `queryParams()` (e.g., `"entity_status='ACTIVE'"`) — no user input interpolated into `$where`, `$select`, or any other Socrata filter.
- All fetches route through `safeFetch`. Clean.

### crt.sh / domainindex leg — PASS

- URL: `https://crt.sh/?q=%25${encodeURIComponent(keyword)}%25&output=json` — host is a static constant; `keyword` comes from `crtKeywords(industry)`, an internal map function.
- `%25` is the literal URL-encoded `%` wildcard (SQL LIKE syntax); `encodeURIComponent(keyword)` prevents injection into crt.sh's query parser.
- All fetches route through `safeFetch`. Clean.

### Hosting enricher — PASS

- **DNS leg** (`node:dns/promises lookup`): not an HTTP request — no secondary SSRF path. The resolved IP is passed to `classifyIp()` which returns a string label (`"AWS"`, `"GCP"`, etc.) or null. This string is stored as an informational firmographic field; it never becomes a URL for a subsequent HTTP fetch.
- **HTTP leg**: `toHostname(domain)` strips scheme and path before constructing `https://${hostname}/`. The resulting URL is passed to `safeFetch`, which calls `assertSafeUrl`. Private IP-literals (e.g., 192.168.x.x extracted from a URL like `https://192.168.1.1/`) are blocked by `assertSafeUrl` before any socket connection; private IPs returned by DNS are blocked by `pinningLookup`. Both paths fail closed.
- `toHostname` rejects bare strings without a `.` (blocks `::1`, `localhost`) and returns null for empty input, causing `enrichHosting` to return null immediately. Clean.

### Maps leg (disabled by default) — PASS with P2 design note

- Overpass endpoints are static constants; POST body is `data=${encodeURIComponent(ql)}` where `ql` is built from static OSM selectors and a fixed US bounding box.
- Google Maps URL uses `encodeURIComponent(mapsKeyword(industry))` where `mapsKeyword` is an internal map function.
- `isAllowedByRobots` check via `safeFetch` runs before the Maps fetch; on Disallow returns `[]`.
- All fetches route through `safeFetch`. Clean.
- `SOURCES.maps.enabled = false` — disabled by default. Clean for the active code path.

**[P2-1] BROWSER_UA deception in Maps fetch**
- Where: `lib/providers/sources/maps.ts:51`, `maps.ts:127-130`
- What: The Maps fetch sends `BROWSER_UA` (a Chrome 124 UA string) instead of `BOT_UA`. This impersonates a browser to avoid bot detection, which is ToS-gray deception under Google's ToS §4.
- Why it matters: If Google identifies the scraping pattern, the IP is at risk of being blocked (DoS to the engine) or the account flagged. Not a security risk to users — a ToS and reliability risk.
- Fix: Document the deception explicitly as a conscious trade-off choice in the file header (the comment is already there); add a note in `config/sources.ts` that BROWSER_UA is required for the Maps leg and why. No code change required — this is an accepted risk gate for Maps, which is off by default.
- Effort: XS (documentation only)

### Sheets egress — PASS with P3 design note

- `requireApiAuth()` runs first-statement. Optional `BATCH_SECRET` adds defence-in-depth via `x-batch-secret` header.
- `SHEETS_WEBHOOK_URL` is an admin-set env var, not user-controlled. The URL is passed to `safeFetch`, which validates scheme, port, and IP — even if the env var were misconfigured to a private URL, safeFetch blocks it.
- Dry-run path when URL is unset: returns `200 { mode:"dry-run", rows:N }` with no outbound call. Clean.
- `orgId` for the store query comes from `auth.orgId` (session-derived), not from the request body.

**[P3-1] webhookSecret embedded in POST body**
- Where: `app/api/leads/export/sheets/route.ts:85-89`
- What: `SHEETS_WEBHOOK_SECRET` is embedded as `{ secret: webhookSecret, ... }` in the JSON POST body sent to the Apps Script endpoint.
- Why it matters: If the Apps Script URL is ever changed to a non-Google endpoint, or if Apps Script logging captures request bodies, the secret travels in plaintext at the application layer (transport is HTTPS-encrypted). Not a current exploitable path — Apps Script `/exec` URLs are HTTPS-only, and safeFetch enforces this.
- Fix: No immediate action required. For defence-in-depth on any future non-Apps-Script webhook endpoint, move the secret to an `x-webhook-secret` header. Document the body-based pattern in `docs/APPS_SCRIPT.gs` so it's a conscious choice.
- Effort: XS if changed, zero if accepted

### Persist / dedupe + RLS — PASS

- **Unique index**: `leads_dedupe_key ON public.leads (org_id, lower(company), domain)` — `org_id` is column 0. Cross-org collisions are structurally impossible; a row in one org can never dedupe against a row in another org. Clean.
- **RLS client**: `serverClient()` uses `@supabase/ssr` with cookie-based auth — NOT service-role. Every query in `persist()` runs under the caller's session, so RLS policies (`org_id = current_org_id()`) apply. The `sb as unknown as SupabaseClient` cast is TypeScript-only — it does not affect the runtime client or bypass RLS. Clean.
- **org_id provenance**: `org_id: orgId` in every insert row, where `orgId` comes from `requireApiAuth()` → `lookupOrgId()` → Supabase `auth.getUser()` → profiles table lookup. Never from the request body. Clean.
- **No raw SQL**: all queries use the PostgREST builder (`.from().insert()`, `.select()`, `.eq()`, `.in()`). No string interpolation of user input into SQL. Clean.
- **0004 migration constraints**: `leads_firmographic_confidence_chk` and `leads_disqualified_stage_chk` are enumeration CHECK constraints that prevent garbage values at the DB level. Both are idempotent (`if not exists`). Clean.
- **Pre-insert dedupe check**: the `.eq("org_id", orgId).in("domain", domainSet)` lookup is org-scoped. The in-memory `usedKeys` set additionally guards intra-batch collisions. DB unique index is the authoritative fallback. Belt-and-suspenders. Clean.

**[P3-2] enrichment_jobs update not org-belt-checked**
- Where: `app/api/enrich/route.ts:252, 318, 387`
- What: The status updates to `enrichment_jobs` use `.eq("id", jobId)` only, not a belt `.eq("org_id", orgId)`. If enrichment_jobs has no RLS, a confused-deputy attack with a guessed `jobId` could write to another org's row.
- Why it's P3 here: `jobId = job_${randomUUID()}` — 128 bits of entropy, not guessable in practice. Also, `serverClient()` is session-scoped; if RLS exists on enrichment_jobs it's enforced automatically. The only exposure is in a non-RLS schema, where a brute-force UUID guess (infeasible) would be needed.
- Fix: Add `.eq("org_id", orgId)` to all three `enrichment_jobs` updates as a belt check. XS effort, eliminates the dependency on enrichment_jobs having RLS.
- Effort: XS

---

## Required remediations before prod (P0/P1 only)

None — all clear.

---

## Accepted risks / design notes (P2/P3)

1. **[P2-1] Maps leg BROWSER_UA deception** — intentional and already documented in the file header; mitigated by disabled-by-default, single-request cap, robots check, and silent degradation on block. Acceptable posture for a best-effort supplementary source. Re-evaluate if Maps is enabled by default.

2. **[P3-1] Sheets webhookSecret in POST body** — acceptable for the Google Apps Script pattern; transport is HTTPS-only (safeFetch enforces). Document consciously in APPS_SCRIPT.gs. No code change required.

3. **[P3-2] enrichment_jobs status updates lack org_id belt** — UUID entropy makes exploitation infeasible. Add `.eq("org_id", orgId)` as hygiene in any future Stark pass. Not a deploy blocker.

---

## Not checked

- **enrichment_jobs and lead_events RLS policies**: migrations 0001/0002 not read in this audit. The `serverClient()` is correct for enforcing RLS, but whether these two tables carry INSERT/UPDATE policies was not directly verified. The prior 2026-07-01 leadsignal audit certified the leads table; these ancillary tables should be reviewed when their DDL is touched.
- **edgar-parse.ts, sos-parse.ts, domainindex-parse.ts, maps-parse.ts, hosting-parse.ts**: pure parsing logic imported by the source legs. Reviewed indirectly through their callers — all outputs are treated as data, not URL inputs. Not read directly in this audit.
- **lib/providers/discovery.ts, config/sources.ts, config/segments.ts**: orchestration layer. The SSRF guard is per-leg (each routes through safeFetch), so the orchestrator's security posture is covered by the leg audit. Not read directly.
- **Anthropic LLM calls in the verification funnel** (owner verification stage): the funnel uses LLM calls but no URLs derived from LLM output are passed to safeFetch (LLM output is parsed as structured data). Not audited in this pass. 0004 migration's comment flags this as a follow-up surface.
- **GitHub Advanced Security alerts**: the repo has no gh remote configured from this audit context; Dependabot/code-scanning alerts were not pulled.

---

*Brief written by Ultron — audit mode — 2026-07-11*
