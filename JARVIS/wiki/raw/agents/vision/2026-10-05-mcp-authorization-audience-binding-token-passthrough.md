---
agent: vision
query: MCP authorization spec in depth. Covers OAuth 2.1 for MCP servers, RFC 8707 resource indicators and audience binding, and why token passthrough turns an MCP server into a confused deputy (JARVIS MCP fleet)
date: 2026-10-05
mode: dossier
domain: llm-security
top_finding: MCP's authorization model rests on one rule. A token is valid only at the resource it was minted for. The client names that resource (RFC 8707 `resource`), the server rejects any token whose audience is not itself, and the server never forwards the client's token upstream. JARVIS runs no OAuth-protected MCP server of its own, so passthrough is structurally absent. The fleet does break the same rule in its downstream shape, though. Two stdio servers (calendly, instagram) attach their bearer to any absolute URL handed to the REST helper, and four credentials (Supabase PAT, Vercel, Neon OAuth, Stripe) are account-wide, so no audience binding exists for them to enforce.
applies_to: [jarvis, alt-ego, auctus]
connects_to: [mcp-tool-poisoning, mcp-agent-evaluation, jarvis, supabase, supabase-auth-model, alt-ego, auctus-systems-and-ops]
---

# MCP authorization: audience binding, resource indicators, and token passthrough

## Mode
**Dossier.** This is one concrete spec, read at its current revision. The protocol's current version is **2026-07-28** [3]. The authorization text is read there and diffed against 2025-11-25 [1][4]. I also read the source of the JARVIS MCP fleet (`.mcp.json`, `jarvis-mcp/index.ts`, `jarvis-mcp-calendly/index.mjs`, `jarvis-mcp-instagram/index.mjs`, `jarvis-mcp-linkedin/index.mjs`, `jarvis-mcp-vercel/index.mjs`) so the application section rests on file:line, not theory.

## Answer
In MCP over HTTP, the **MCP server is an OAuth 2.1 resource server**, the **client is an OAuth client**, and the **authorization server (AS) may be separate** [1]. The spec makes three rules non-negotiable:
- The client **MUST** send the RFC 8707 `resource` parameter (the server's canonical URI) in both the authorization and token requests, "regardless of whether authorization servers support it".
- The server **MUST** validate that the token "was issued specifically for them as the intended audience".
- The server **MUST NOT accept or transit any other tokens** [1].

If an MCP server forwards the client's token to a downstream API, called **token passthrough**, it becomes a confused deputy. The downstream API trusts a token whose audience, rate limits and audit identity belong to someone else, and anyone holding a stolen token can use the server as an exfiltration proxy [2]. The correct shape is two tokens. The server validates an inbound token minted for itself, then uses a **separate** token issued by the upstream AS to the server [1]. **stdio servers are outside all of this.** The spec says stdio implementations "SHOULD NOT follow this specification, and instead retrieve credentials from the environment" [1]. That describes 9 of the 11 servers in Kenneth's `.mcp.json`. Their security therefore depends entirely on how narrow the env credential is and where the server is willing to send it. The fleet is weakest exactly there.

## How it works

**1. Discovery chain (how a client finds out who to ask).**
- An unauthenticated request gets `401` with `WWW-Authenticate: Bearer resource_metadata="…", scope="…"`. MCP servers **MUST** implement RFC 9728 Protected Resource Metadata, and the document **MUST** list ≥1 `authorization_servers` [1][6].
- If the header is missing, the client **MUST** fall back to `/.well-known/oauth-protected-resource/<path>` and then the root [1]. The 2025-11-25 revision made the header optional (SEP-985) [4].
- The client then tries AS metadata in a fixed order: RFC 8414 path-insertion, then OIDC path-insertion, then OIDC path-append [1][7].
- **Every one of those URLs is attacker-supplied when the server is hostile.** The Security Best Practices page has a whole SSRF section for this. A malicious server can point `resource_metadata` at `http://169.254.169.254/`, so clients **SHOULD** require HTTPS, block private/link-local ranges, re-validate every redirect hop, and watch for DNS-rebinding TOCTOU [2]. The worst real-world instance went past SSRF to RCE. In **CVE-2025-6514** (mcp-remote 0.0.5–0.1.15, CVSS 9.6, CWE-78), a crafted `authorization_endpoint` URL from an untrusted server reached an OS command [9]. The spec now requires that clients **MUST** reject non-http(s) schemes and **MUST NOT** open authorization URLs through a shell [2].

**2. Client registration.** In order of preference [1][4]:
- **pre-registered** client
- **Client ID Metadata Documents** (`client_id` is an HTTPS URL to a JSON doc; the AS **MUST** check the doc's `client_id` equals the URL and **MUST** validate `redirect_uris` against it)
- **Dynamic Client Registration** (RFC 7591), which is **deprecated as of 2026-07-28** (PR #2858) and kept only for older AS [4]

CIMD has a stated hole: it "cannot prevent `localhost` URL impersonation." An attacker can present a legitimate client's metadata URL with their own localhost port as `redirect_uri`, and the user sees the real client name. The AS **MUST** display the redirect hostname [1].

**3. The authorization request itself (OAuth 2.1 plus MCP tightening).**
- **PKCE with S256 is mandatory.** The client **MUST** confirm `code_challenge_methods_supported` is in AS metadata and **MUST refuse to proceed** if it is absent, so it fails closed on discovery [1].
- **`resource` is in both requests.** It must be an absolute URI with no fragment, SHOULD NOT include a query, and should be the *most specific* URI (e.g. `https://mcp.example.com/server/mcp`) [1][5].
- **New in 2026-07-28, mix-up defense (RFC 9207).** The client records the expected `issuer` alongside the PKCE verifier. If the response carries `iss`, the client compares it by exact string match with no case-folding or slash normalization, and on mismatch it **MUST NOT** redeem the code or even display the error text [3][4][10]. Client credentials are also now **keyed by issuer** and **MUST NOT** be reused with a different AS (SEP-2352) [4].

**4. What RFC 8707 actually buys.** The AS "audience-restricts" the token to the named resource, e.g. via `aud`. Such a token "cannot then be taken by that resource and presented elsewhere for illegitimate access" [5]. Two points are easy to get wrong:
- The protection is **only real if the AS honours `resource` and the RS checks `aud`.** The spec admits the binding works "**when the Authorization Server supports the capability**." It requires the client to send the parameter anyway so adoption can grow [1].
- RFC 8707 lets the AS **downscope** an access token to one resource while the refresh token keeps the full grant [5]. A broad refresh token behind narrow access tokens is still a broad credential. This matches the 2026-09-12 brief's point that the refresh token's scope is the real boundary.

**5. Token passthrough and the confused deputy, two different attacks under one name.**
- *Passthrough (resource-server side).* The server accepts a token not minted for it and forwards it. The spec lists four harms [2]:
  - downstream rate limits and validation keyed on audience are bypassed
  - the MCP server cannot tell clients apart, and downstream logs show the wrong identity
  - one compromised service can replay the token at every service that accepts it
  - the server can never later add its own controls
  The mitigation is one sentence: "MCP servers **MUST NOT** accept any tokens that were not explicitly issued for the MCP server" [2].
- *Consent-cookie confused deputy (proxy-AS side).* An MCP proxy uses **one static client_id** at a third-party AS but lets MCP clients **dynamically register** their own. The third-party AS has set a **consent cookie** for that static id. An attacker registers a client with `redirect_uri=attacker.com` and sends the user a link. The AS sees the cookie and skips consent, and the proxy's own code is delivered to the attacker [2]. Mitigation is **per-client consent at the proxy, before** redirecting upstream. That consent needs:
  - a `__Host-`, signed cookie bound to the `client_id`
  - exact-match `redirect_uri`
  - a single-use `state` with a ~10-minute lifetime, set **only after** consent
  - `frame-ancestors`/XFO against clickjacking [2]

**6. Scope design.** Servers **SHOULD** put the exact scopes needed for the call in the 401/403 `scope=` challenge and step up incrementally. As of 2026-07-28 the client computes the union of prior and challenged scopes [3]. The spec's list of "Common Mistakes" names publishing every scope in `scopes_supported`, wildcard or omnibus scopes, and "treating claimed scopes in token as sufficient without server-side authorization logic" [2].

**7. Transport-level controls the auth spec assumes.** Streamable HTTP servers:
- **MUST** validate `Origin` and return 403 on a bad one
- **SHOULD** bind to 127.0.0.1 locally
- **SHOULD** authenticate every connection, because "attackers could use DNS rebinding to interact with local MCP servers from remote websites" [8]

Sessions **MUST NOT** be used for authentication [2]. The 2026-07-28 revision removed protocol sessions (`Mcp-Session-Id`) entirely, so every request stands on its own token [4].

## How this applies to Kenneth's stack

The fleet's authorization profile (`.mcp.json`, read 2026-10-05):

| Server | Transport | Credential | Spec regime |
|---|---|---|---|
| playwright, stripe, calendly, supabase, calendar, linkedin, instagram, vercel | stdio | env var | §1 says use env creds; OAuth spec N/A |
| `jarvis` | HTTP `127.0.0.1:3333` | static bearer header | Streamable-HTTP security warning applies |
| `neon` | HTTP `https://mcp.neon.tech/mcp` | OAuth (Claude Code is the client) | Full OAuth spec applies |

**JARVIS: passthrough is structurally absent. The downstream analog is not.** No Kenneth-authored server is an OAuth resource server that receives a client token and could forward it, so the spec's MUST NOT has nothing to bite on. The underlying rule is "a credential goes only to the audience it was minted for," and the downstream-API equivalent is "only attach the bearer to the API host it belongs to." That rule is broken in two places and kept in two:

- **calendly, still open (ledger 2026-06-27 P3, confirmed unchanged today).** `jarvis-mcp-calendly/index.mjs:61` reads `let url = pathOrUrl.startsWith("http") ? pathOrUrl : BASE + pathOrUrl;` and `:77` attaches `Authorization: Bearer ${TOKEN}` to whatever `url` became. All six current call sites pass hardcoded relative paths (`:113,148,176,200,221,240`), so nothing reaches it today. The day someone adds Calendly's `pagination.next_page` follow, or any tool argument that is a URI, the token goes to whatever host that string names. That is the same failure as passthrough: a credential presented to the wrong audience. Fix, one line before `fetch`: `if (new URL(url).origin !== BASE) throw new Error("refusing to send Calendly token off-host");`.
- **instagram, new and the same shape (P3).** `jarvis-mcp-instagram/index.mjs:81` reads `new URL(path.startsWith("http") ? path : \`${API}/${VERSION}${path}\`)`, and `:91` attaches the bearer. Current callers (`:136–291`) all pass `/`-prefixed paths, so no absolute URL reaches it. The model-supplied `media_id` (`:284`, unvalidated `z.string().min(1)`) is interpolated after a leading `/`, so it cannot change the host. *(inference)* it can still walk paths on graph.instagram.com, e.g. `../me/…`, with the token's full scope. Same fix: pin the origin, and add `/^\d+$/` on `media_id`.
- **linkedin does it right.** `jarvis-mcp-linkedin/index.mjs:206–217` takes an upload URL that came *from the API response*, parses its host, and refuses unless it is `linkedin.com` or `*.linkedin.com`, with the comment "Never send the posting credential to a host we were merely told to use." That is the pattern to copy into calendly and instagram. **vercel is also clean.** `jarvis-mcp-vercel/index.mjs:80,121` builds every URL from `BASE + path` with no absolute-URL branch.

**Account-wide credentials have no audience to bind.** RFC 8707 audience binding only helps when the token *can* be narrowed. Four entries in the ledger are cases where it cannot be, or is not:
- **supabase (ledger 2026-06-27 P2, open).** `--read-only` is set, but `SUPABASE_ACCESS_TOKEN` is an account PAT that reads every project, including Alt. Ego and PropSignal PII. In OAuth terms the audience is "the whole account." `--project-ref=<ref>` is the nearest thing to a `resource` indicator available here. Without it, the read-only flag limits *what you can do* while the audience of the token stays unbounded.
- **neon (ledger 2026-07-12 P1, activation gate, open).** This is the only server where the full spec runs, with Claude Code as the client. Whether its token is audience-bound depends on Neon's AS honouring `resource`. **Not verified.** I could not observe whether Neon's AS issues an `aud`-restricted token (opaque from here). Treat it as account-wide, as the ledger does. Control-plane verbs (project DELETE, cross-project read) sit in the same tool surface as agents that ingest untrusted web text. This is the lethal-trifecta brief's case, and audience binding would not fix it anyway, because the token is correctly bound to the Neon MCP and the Neon MCP can do everything.
- **vercel (ledger 2026-07-08 P1).** This was resolved by moving away from the remote OAuth MCP (no refresh token) to self-hosted `jarvis-mcp-vercel` with `VERCEL_TOKEN` + `VERCEL_PROJECT_ID` + `VERCEL_ALLOW_WRITE`. The project-ID pin narrows *what the code asks for*. It does not narrow *what the token can do*, unless the token itself was created team- or project-scoped in the Vercel dashboard. *(Not verified which.)*
- **stripe (ledger 2026-06-27 P1).** The restricted key (`rk_`) is the whole boundary. That is the stdio-world equivalent of a downscoped access token, and it is the right control.

**The one HTTP server Kenneth wrote: `jarvis-mcp` on :3333.** It is not an OAuth server, so the auth spec's MUSTs do not apply, but the Streamable-HTTP security warning [8] does:
- **Bind:** `jarvis-mcp/index.ts:250` calls `httpServer.listen(PORT, …)` with **no host argument**. Node's documented behavior binds the unspecified address (`::`/`0.0.0.0`, all interfaces), so the log line `http://localhost:${PORT}` (`:251`) describes the client's URL, not the bind. With Tailscale up (`project_tailscale_remote_access`), *(inference)* :3333 is reachable from the tailnet. The spec says SHOULD bind 127.0.0.1. Fix: `httpServer.listen(PORT, "127.0.0.1", …)`.
- **Origin:** the request handler (`:207–249`) has no `Origin` check. The spec makes this a **MUST** (403 on an invalid Origin). In practice the bearer check at `:211–212` is what stops a DNS-rebinding page, because the attacker's page becomes same-origin but still does not know the token. So this is defense in depth, not an open door. Fix: reject any request whose `Origin` header is present and not in an allowlist.
- **Compare:** `:212` uses `auth.slice(7) !== TOKEN`, a non-constant-time compare. This was already flagged in the 2026-10-04 timing brief. Same fix: hash both sides and `timingSafeEqual`.
- **Token class:** a static shared secret with no expiry or audience is effectively a long-lived API key. That is acceptable for a loopback tool server, and it is exactly why loopback binding matters.

**Alt. Ego and Auctus: when this becomes load-bearing.** Neither ships an MCP server today. The moment either exposes one, for example an "Alt. Ego for Claude" connector or an Auctus client-ops MCP for a customer's agent, the full spec applies:
- serve RFC 9728 metadata
- validate `aud` equals your canonical URI on every request (sessions are gone in 2026-07-28, so there is nothing else to lean on)
- if the server calls Neon, Stripe or a client's CRM, use **your own** upstream credential and never the inbound token
- if you front a third-party AS with one static client_id, build the per-client consent page **before** the redirect, with the `__Host-` cookie, exact `redirect_uri` and post-consent `state` from §5

Alt. Ego already has the matching failure on record. The 2026-09-30 ledger P1 is an open redirect in Google OAuth `returnTo`, with the token delivered in the fragment. An MCP consent flow on that codebase would inherit it.

## How this connects to the wiki
- Strengthens: `[[mcp-tool-poisoning]]`. Tool poisoning attacks *what the model is told*, and this brief covers *what the server is allowed to hold and present*. Together they make up the MCP threat model.
- Strengthens: `[[mcp-agent-evaluation]]`. Any MCP added to the fleet should be scored on transport (stdio vs HTTP), credential breadth and host pinning, not just usefulness.
- Strengthens: `[[supabase-auth-model]]` / `[[supabase]]`. The PAT-vs-project-ref gap is the account-level version of the service-role-vs-anon split.
- Strengthens: `[[jarvis]]`. This adds the fleet credential table above.
- Builds on prior Vision briefs: 2026-09-12 OAuth scope/token lifetime (refresh token = real boundary), 2026-07-11 lethal-trifecta account-scoped MCP isolation, 2026-06-24 MCP/npx supply chain, 2026-06-22 SSRF/confused deputy, 2026-07-08 IPv6 SSRF blocklist (applies to client-side discovery-URL fetching), 2026-10-02 cookie prefixes (the consent cookie's `__Host-` requirement).
- New page worth writing: `[[audience-binding]]`. The single concept shared by RFC 8707 `aud`, Supabase project-ref, Stripe restricted keys and the host-pin in a REST helper is "a credential is only valid at the place it was minted for."
- New page worth writing: `[[mcp-authorization]]`. A concept page for the spec itself, pinned to revision 2026-07-28.

## Where we're uncertain
- **Revision drift.** The current revision is 2026-07-28, which split authorization into subpages (`authorization-server-discovery`, `client-registration`, `security-considerations`). I read the main 2026-07-28 page and the changelog in full. The 2026-07-28 Security Considerations subpage I read only via its summary, and its normative text was taken from the 2025-11-25 equivalent, which the changelog does not report as changed apart from mix-up/RFC 9207. The Streamable-HTTP Origin MUST is cited from 2025-11-25 [8]. I did not re-read the 2026-07-28 streamable-http page, so treat it as likely-unchanged rather than verified.
- **Whether Claude Code sends `resource` and validates `iss`** as the client for the `neon` entry. The spec requires it, but I did not observe the client's traffic. Unverified.
- **Whether Neon's AS audience-restricts its tokens.** The token is opaque from here. Unverified.
- **Vercel token scoping**, i.e. whether `VERCEL_TOKEN` was minted team/project-scoped. Not checkable from the repo.
- **The Tailscale reachability of :3333** is an inference from Node's default bind plus the Tailscale memory, not a probe.
- RFC 9207 `iss` is SHOULD for the AS today. The spec signals a future upgrade to MUST [3].
- The OAuth 2.1 draft is still a draft (`-13`/`-14` cited by the spec). Section numbers may shift.

## If Kenneth wants to push further
- A 20-minute Ultron pass to apply the three concrete fixes and prove them: origin-pinning in calendly/instagram (with a test passing `https://evil.example/x` that must throw), and `127.0.0.1` + Origin allowlist + `timingSafeEqual` on `jarvis-mcp`.
- Before any Alt. Ego/Auctus MCP ships, a concept pass on **OAuth 2.0 Token Exchange (RFC 8693)** and the MCP `ext-auth` extensions. Token exchange is the sanctioned way for a server to get a downstream token *derived from* the user's grant, without passing the original through.

## Sources
Accessed 2026-10-05. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade**, **scraped**.

1. **MCP Specification, Authorization, revision 2025-11-25.** https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization. Roles, RFC 9728 discovery, client registration priority, `resource` MUSTs, audience validation, "MUST NOT accept or transit any other tokens," PKCE S256 + refuse-if-absent, CIMD localhost impersonation, access-token privilege restriction. Tier: primary.
2. **MCP Specification, Security Best Practices, 2025-11-25.** https://modelcontextprotocol.io/specification/2025-11-25/basic/security_best_practices. Covers the consent-cookie confused deputy flow and its MUST mitigations, the token passthrough risks + MUST NOT, SSRF in discovery, session hijacking, local server compromise, authorization-URL validation, and scope minimization. Tier: primary.
3. **MCP Specification, Authorization, revision 2026-07-28 (current)** and **Versioning.** https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization ; https://modelcontextprotocol.io/specification/versioning. The current version is 2026-07-28. The revision adds the RFC 9207 `iss` validation table, refresh-token guidance and scope-union step-up. The RFC 8707 and audience MUSTs are unchanged. Tier: primary.
4. **MCP Changelogs, 2025-11-25 and 2026-07-28.** https://modelcontextprotocol.io/specification/2025-11-25/changelog ; https://modelcontextprotocol.io/specification/2026-07-28/changelog. Covers SEP-985 (WWW-Authenticate optional), SEP-991 (CIMD), SEP-835 (scope challenges), SEP-2468 (iss), SEP-2352 (issuer-keyed creds), PR #2858 (DCR deprecated), SEP-2567/2575 (sessions removed). Tier: primary.
5. **RFC 8707, Resource Indicators for OAuth 2.0** (Feb 2020). https://www.rfc-editor.org/rfc/rfc8707.html. Covers the `resource` syntax, audience restriction, `invalid_target`, downscoping and the replay-elsewhere security rationale. Tier: primary.
6. **RFC 9728, OAuth 2.0 Protected Resource Metadata.** https://datatracker.ietf.org/doc/html/rfc9728. Covers the `resource_metadata`, well-known paths and §7.7 SSRF guidance. Read via the MCP spec's normative references, not separately. Tier: primary.
7. **RFC 8414, OAuth 2.0 Authorization Server Metadata.** https://datatracker.ietf.org/doc/html/rfc8414. Discovery ordering, cited via MCP spec. Tier: primary.
8. **MCP Specification, Transports (Streamable HTTP), 2025-11-25.** https://modelcontextprotocol.io/specification/2025-11-25/basic/transports. Origin MUST + 403, bind to localhost SHOULD, auth SHOULD, and DNS rebinding. Tier: primary.
9. **NVD, CVE-2025-6514** (via NVD 2.0 API). https://nvd.nist.gov/vuln/detail/CVE-2025-6514. mcp-remote 0.0.5–0.1.15, OS command injection via crafted `authorization_endpoint`, CVSS 3.1 9.6, CWE-78, published 2025-07-09. Tier: primary.
10. **RFC 9207, OAuth 2.0 Authorization Server Issuer Identification.** https://datatracker.ietf.org/doc/html/rfc9207. The `iss` response parameter and mix-up defense. Read via the MCP 2026-07-28 text, not separately. Tier: primary.
11. **Source read, JARVIS @ working tree 2026-10-05:** `.mcp.json` (11 servers), `jarvis-mcp/index.ts:36,207–251`, `jarvis-mcp-calendly/index.mjs:41,58–80,113–240`, `jarvis-mcp-instagram/index.mjs:78–91,136–291`, `jarvis-mcp-linkedin/index.mjs:40–46,200–225`, `jarvis-mcp-vercel/index.mjs:80,115–135`; `areas/learning/security-ledger.md` entries 2026-06-27 (supabase, calendly, stripe), 2026-07-08 (vercel), 2026-07-12 (neon), 2026-09-30 (alt-ego returnTo). Tier: primary.

### Triangulation notes
- **Audience validation + no passthrough are MUSTs**: these are stated independently in the Authorization page [1][3], Security Best Practices [2] and RFC 8707's rationale [5], and all three converge. They are unchanged between 2025-11-25 and 2026-07-28.
- **Audience binding depends on AS support**: the MCP spec admits it explicitly [1], and RFC 8707 makes AS-side restriction a SHOULD [5]. Both agree it is only as strong as the weakest party.
- **Discovery URLs are an attack surface**: SSRF guidance [2], RFC 9728 §7.7 (via [2]) and a real CVSS 9.6 RCE [9] agree.
- **Fleet findings**: established by reading source, not by running exploits. Calendly/instagram reachability is "latent, no current caller," per the call-site enumeration in [11].

Save to: JARVIS/wiki/raw/agents/vision/2026-10-05-mcp-authorization-audience-binding-token-passthrough.md (ready to /ingest after save).
