---
agent: ultron
mode: audit
surface: other
date: 2026-07-03
scope: Rev Engine native sourcing engine (branch native-sourcing-engine @84934cf) — SSRF client, provider crawl path, /api/enrich persist RLS, auth, secrets, politeness
p0_count: 0
p1_count: 0
p2_count: 1
p3_count: 3
vision_topics: 1
top_finding: SSRF core is strong; only gap is IPv6 6to4 (2002::/16) transition-address range not decoded/blocked in the private-IP deny — low practical exploitability, trivial fix
---

# Rev Engine native sourcing engine: security audit — 2026-07-03

## Scope

Audited the new self-owned native sourcing engine added in commit `84934cf` on branch `native-sourcing-engine` (tree clean, not pushed). In scope:

- `lib/net/safeFetch.ts` — the SSRF-guarded HTTP client (433 lines, the #1 surface)
- `lib/net/politeness.ts` — robots.txt + host rate limiting
- `lib/providers/native.ts`, `discovery.ts`, `extract.ts` — the crawl path that fetches untrusted URLs
- `lib/verify/email.ts`, `verify/phone.ts` — the second outbound surface (MX/SMTP)
- `app/api/enrich/route.ts` `persist()` — the new `leads` / `lead_events` / `enrichment_jobs` writes
- `lib/supabase/server.ts`, `lib/auth/session.ts`, `middleware.ts`, `supabase/migrations/*.sql` — auth + RLS
- `.env.example`, git-tracked files, single-branch history — secrets

Access used: local filesystem read + git history (`-S service_role`, tracked-file scan). No live Supabase project queried this pass (RLS live-cert was already run 2026-07-01 on project `ixjjtdpfktrqjckmyptw` — see ledger; the new writes reuse that proven spine, so I verified the code adheres to it rather than re-running the live cert).

Not covered: the paid Apollo/NeverBounce/Twilio seams (unwired, key-gated, out of scope for this branch); the `/api/leads` + `/export` read/export authz (proven 2026-07-01, unchanged here); dependency CVE re-sweep (unchanged from 2026-07-01 cert).

## Threat model

Realistic adversaries for a keyless engine that fetches attacker-influenced URLs server-side:

1. **A hostile / compromised crawl target.** The engine fetches company sites, search-engine SERPs, and OSM-referenced `website` tags — all of which an attacker can populate (register a domain, seed a Mojeek/OSM result, or compromise a legit site). The prize: pivot the server's outbound fetch to `169.254.169.254` (cloud metadata → credential theft) or a localhost control-plane. This is the entire reason `safeFetch` exists and where I spent most of the audit.
2. **A cross-tenant tenant.** A paying org that wants to read or write another org's leads via the new persist path — the same class as the RLS boundary this product was pitched on.
3. **An opportunistic scanner** hitting `/api/enrich` unauthenticated to burn the crawl budget / exfil data on the cloud path.

Not in the model at this stage: nation-state, DNS-infrastructure compromise, sub-second BGP hijack timing attacks.

## Findings

Bottom line up front: **the SSRF defense is genuinely well-built and holds against every primary vector I tested.** No unguarded bypass path exists — every server-side outbound fetch routes through `safeFetch` or the equally-guarded SMTP probe. RLS on the new writes is textbook. Secrets are clean. One net-new P2 (an esoteric IPv6 range gap) and three low items; none block ship.

### P0 — fix before next deploy

None.

### P1 — fix this week

None.

### P2 — fix this month

#### [P2-1] IPv6 6to4 (`2002::/16`) transition range is not decoded or blocked in the private-IP deny
- **Where:** `lib/net/safeFetch.ts` `isPrivateIpv6()` (lines 134–160)
- **What:** The IPv6 classifier exhaustively covers loopback, IPv4-mapped/-compatible (`::ffff:`/`::`), NAT64 (`64:ff9b::/96`), ULA (`fc00::/7`), link-local (`fe80::/10`), multicast (`ff00::/8`), and doc (`2001:db8::/32`) — a strong list. But it does **not** handle **6to4** (`2002::/16`), which embeds an IPv4 address in bytes 2–5. An address like `2002:7f00:0001::` encodes `127.0.0.1`; `2002:a9fe:a9fe::` encodes `169.254.169.254` (metadata). `isPrivateIpv6` returns `false` for these (falls through all rules), so `pinningLookup` treats them as public and allows the connect. The deprecated site-local `fec0::/10` is likewise not blocked (minor).
- **Why it matters:** A hostname whose AAAA record (or a redirect Location) resolves to a 6to4 address embedding a private IPv4 slips the deny-list. **Practical exploitability is low:** reaching the embedded IPv4 requires a functioning 6to4 relay/tunnel on the host, and 6to4 is deprecated and unroutable on modern Linux/cloud hosts (the connect typically fails with no-route rather than reaching the private target). But this is a completeness gap in the crown-jewel SSRF file — which explicitly claims exhaustive coverage — and it is exactly the "IPv4-mapped IPv6 trick" class the gate is meant to close. Cheap to fix, so fix it.
- **Fix:** Decode the embedded v4 for `2002::/16` and validate it, mirroring the existing NAT64 branch. Add after the NAT64 block (line 152):
  ```ts
  // 2002::/16 6to4 — embedded v4 in bytes 2..5.
  if (b[0] === 0x20 && b[1] === 0x02) {
    const v4 = `${b[2]}.${b[3]}.${b[4]}.${b[5]}`;
    return isPrivateIpv4(v4);
  }
  ```
  Optionally also block `fec0::/10` site-local: `if (b0 === 0xfe && (b[1]! & 0xc0) === 0xc0) return true;`. Add a unit test asserting `isPrivateIp("2002:7f00:0001::") === true` and `isPrivateIp("2002:a9fe:a9fe::") === true`.
- **Effort:** XS

### P3 — backlog

#### [P3-1] `safeFetch` allows any destination port on a public IP
- **Where:** `lib/net/safeFetch.ts` `once()` (line 357) — `port: u.port || (isHttps ? 443 : 80)`
- **What:** No port allowlist. The engine only ever needs 80/443, but a redirect or crawl URL can point at any port on a *public* IP (e.g. `http://public-host:6379`). IP-based SSRF is already blocked; this is the residual "public host, unexpected port" surface (probing internet-exposed internal services, non-HTTP protocol confusion).
- **Fix:** Restrict to `[80, 443, 8080, 8443]` (or just 80/443) in `assertSafeUrl`; throw `SsrfBlockedError` otherwise. Re-validated per hop for free since `assertSafeUrl` already runs every redirect.
- **Effort:** XS

#### [P3-2] SMTP probe bypasses the shared `FetchBudget`
- **Where:** `lib/verify/email.ts` `smtpProbe()` (line 155)
- **What:** The probe is correctly SSRF-guarded (resolves all MX IPs, rejects if *any* is private, pins the connect to the validated IP) and off by default (`EMAIL_SMTP_PROBE=0`). But it opens a raw `net.connect` that does **not** decrement `FetchBudget`, so on the opt-in path a run's total outbound work isn't fully bounded by the one budget object. It is individually timeboxed (7s socket timeout, 9s `withTimeout`), so the blast radius is small.
- **Fix:** When you wire `EMAIL_SMTP_PROBE=1` for real, thread the run's `FetchBudget` into `verifyEmail`/`smtpProbe` and `spend()` before connecting, or add an independent per-run SMTP-probe counter. Not urgent while the probe is off by default.
- **Effort:** S

#### [P3-3] Mojeek fetch sends a spoofed desktop-browser User-Agent
- **Where:** `lib/providers/discovery.ts` `SEARCH_UA` (line 23), used in `searchSerp`
- **What:** Company-site and OSM fetches honestly identify as `RevEngineBot/1.0` with a contact URL; the Mojeek SERP fetch spoofs a Chrome UA to dodge bot-blocking. Not a security vuln — a politeness/ToS-honesty inconsistency that could get the source IP blocked and is at odds with the "honest bot" posture everywhere else.
- **Fix:** Use the honest `BOT_UA` for Mojeek too, or accept the SERP-block risk. Product/ops call, not a security gate item. Flagging for consistency only.
- **Effort:** XS

## What held (verified, not assumed)

The core defenses are real. Specifically verified:

- **No bypass path.** Grepped `lib/` + `app/` for `fetch`/`axios`/`undici`/`http(s).get`/`.request`. Every server-side untrusted-URL fetch goes through `safeFetch` (native.ts, discovery.ts, politeness.ts robots.txt) or the guarded SMTP probe. The only raw `fetch` on the server is `apollo.ts` to a **fixed, constant** Apollo endpoint (not attacker-controlled, key-gated, off by default). The two client-side `fetch`es hit the app's own API routes. **A single bypass would have defeated the whole defense — there is none.**
- **Scheme + credentials.** http/https only; `user:pass@host` rejected (`assertSafeUrl` lines 184–189).
- **IP-literal encodings.** The WHATWG `URL` parser canonicalizes decimal/hex/octal/short-form IPv4 (`http://2130706433`, `http://0x7f000001`, `http://127.1`) to dotted-decimal before `net.isIP` sees it, so `isPrivateIpv4` catches them. `0.0.0.0` is blocked (`0.0.0.0/8`). Trailing-dot hosts normalize or route to the pinning lookup.
- **IPv4 deny-list is complete** for loopback, RFC1918, CGNAT (`100.64/10`), link-local incl. `169.254.169.254` metadata, TEST-NETs, benchmarking, multicast, reserved — with fail-closed on unparseable.
- **IPv4-mapped IPv6** (`::ffff:127.0.0.1`) is decoded and validated against the v4 deny-list. NAT64 too. (6to4 is the one gap — P2-1.)
- **DNS-rebinding / TOCTOU is closed.** `pinningLookup` resolves once, rejects if **any** A/AAAA record is private (defeats mixed public+private answers), and returns the validated IP that the socket actually dials — no second resolution, so the check-to-connect window is closed. The SMTP probe uses the same pin-to-validated-IP pattern.
- **Redirects re-validated every hop.** `safeFetch` calls `assertSafeUrl` and re-runs the pinning lookup on each of ≤3 hops; a 302 to `http://169.254.169.254` or to a private hostname is rejected on the next iteration. POST→GET body drop on redirect is correct.
- **Budget enforced.** `FetchBudget.spend()` fires on every `safeFetch` hop (shared across geocode/overpass/SERP/robots/crawl); wall-clock deadline, request cap, and per-response byte cap (streaming, aborts mid-body at the cap) all actually enforced.
- **RLS on the new writes.** `persist()` uses `serverClient()` (anon key + caller session via `@supabase/ssr`), **not** `serviceClient()`. `org_id` is `auth.orgId` (session-derived from `profiles` by `auth.uid()`), never from the request body. All three tables have `for insert with check (org_id = current_org_id())` (migration `0001_init.sql` lines 126, 138, 144); `current_org_id()` is `SECURITY DEFINER` with `set search_path = public`. The `sb as unknown as SupabaseClient` cast is a pure TypeScript escape hatch (the SSR client lacks a `Database` generic, so writes infer as `never`) — a runtime cast cannot change which key/session the client holds, so RLS enforcement is untouched. Row `id`s are server-generated `randomUUID`, not client-supplied (no IDOR). Even if a caller forged `org_id` in a row, the WITH CHECK rejects it. Belt-and-suspenders confirmed.
- **Auth fails closed on the cloud path.** `requireApiAuth` returns 401 (no session) / 403 (no org) when `LEADS_BACKEND=supabase`; middleware redirects pages and 401s API routes; route handler re-checks (defense in depth). `persist()` only runs when `isSupabaseConfigured()` (which *requires* `LEADS_BACKEND=supabase`, i.e. auth enforced) **and** `auth.orgId` is non-null — no path persists with a null/forged org.
- **Secrets clean.** Only `.env.example` is tracked (empty placeholders). `NEXT_PUBLIC_*` holds only the Supabase URL + anon key (both client-safe by design); service-role key is server-only, seed-only. No secret logging (`console.*` grep clean). `.gitignore` covers `.env`, `.env.local`, `.env*.local`. History `-S service_role` scan: no key material.
- **Politeness is real.** `throttleHost` enforces ≥1s/host (fail-safe); robots.txt parsed and honored (fail-open on unreadable, which is the correct politeness bar). Not decorative.

## Verdict

**GO.**

Zero P0, zero P1. Every primary SSRF vector the gate exists to stop — cloud-metadata via IP literal, DNS rebinding, decimal/hex/octal encodings, IPv4-mapped IPv6, redirect-to-private, RFC1918/CGNAT/link-local — is solidly closed, with no unguarded bypass anywhere in the new modules. The new persist path correctly rides the RLS session-client spine that was already live-certed 2026-07-01. Secrets and auth are clean.

The single P2 (6to4 `2002::/16`) is a completeness gap in an otherwise exhaustive deny-list with **low real-world exploitability** (needs 6to4 routing enabled on the host, which is off on modern cloud). It is **not a ship blocker** — treat it as a fast-follow this week with the XS patch above, plus the port-allowlist P3. If you want the SSRF core to be defensibly exhaustive before this ever touches a cloud host with real customer data, land P2-1 + P3-1 together; it's ~15 minutes and a unit test.

## Not checked

- Live Supabase RLS re-cert on the new tables' write path (relied on the 2026-07-01 live cert of the same `serverClient` + WITH CHECK spine; the code adheres, but a fresh impersonated-role insert test on `enrichment_jobs`/`lead_events` would fully close it).
- Dependency CVE re-sweep (unchanged deps since the 2026-07-01 cert; `supabase-js@2.58.0` / `auth-js>2.72.0` already confirmed patched there).
- Runtime behavior of the WHATWG parser edge cases was reasoned from spec, not executed — the recommended unit tests (6to4 + encoded-IP assertions) would convert that reasoning to proof.

## For Vision (knowledge-gap topics)

The 6to4 miss isn't a mental-model gap in Stark's SSRF understanding — the deny-list is otherwise exhaustive and expert-level; this is one esoteric transition range. But IPv6 transition mechanisms as an SSRF-bypass class is a genuinely learnable, stack-relevant area grounded in a real finding, and it recurs (Teredo/ISATAP have the same shape). Worth one topic.

- IPv6 transition-mechanism address formats (6to4 2002::/16, Teredo 2001::/32, ISATAP, NAT64) and how each embeds an IPv4 address — as SSRF deny-list bypass vectors, and the canonical complete private-IPv6 blocklist for a server-side URL fetcher  [ultron other 2026-07-03 P2]

## Next pass

- After P2-1 + P3-1 land, run the unit tests as the verification (assert the 6to4/encoded-IP cases block).
- Before any cloud deploy with real customer data: a live impersonated-role insert test against `enrichment_jobs`/`lead_events` to close the one "not checked" item, and confirm `EMAIL_SMTP_PROBE` stays `0` unless outbound :25 is deliberately opened (if turned on, wire the P3-2 budget thread first).
