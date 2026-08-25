---
agent: vision
query: Deriving a trustworthy client IP behind a reverse proxy or CDN — leftmost X-Forwarded-For is attacker-controlled, the trusted-hop counting rule, and what it means for IP-keyed abuse controls
date: 2026-08-20
mode: concept
domain: secure-coding
top_finding: Alt. Ego has the identical, still-live P2-1 bug auctus-portal already fixed — `server/routes/auth.js:50-52` reads `fwd.split(',')[0].trim()`, the leftmost X-Forwarded-For entry, and that read bypasses the correct `app.set('trust proxy', TRUST_PROXY_HOPS)` (default 0) that `server/server.js:74-75` goes to the trouble of configuring. It keys the magic-link per-IP limit, the /magic/verify limit, and the `auth_magic_links.request_ip` audit column — so on Alt. Ego the same class is currently unfixed on the auth path, on the bigger bet.
applies_to: [alt-ego, auctus, jarvis, general]
connects_to: [rate-limiting-per-user-per-ip-ai-cost-abuse, distributed-rate-limiting-instance-multiplication, shape-validation-at-trust-boundaries, app-level-multi-tenancy-fail-closed-tenant-resolution, nextjs-app-router-authorization-boundaries, entitlement-vs-authorization-two-tier-gates, ipv6-transition-ssrf-blocklist, owasp-top-10-2021, alt-ego, auctus-systems-and-ops, jarvis]
---

# Deriving a Trustworthy Client IP Behind a Proxy or CDN

`VERIFY: (1) Alt. Ego server/routes/auth.js:50-52 still returns the leftmost X-Forwarded-For entry and thereby defeats the trust-proxy hop count set in server/server.js:74-75 — same class as auctus-portal P2-1, currently unfixed, on the magic-link auth path. (2) Next.js 15.5.23 NextRequest exposes no .ip and no .geo (verified against the installed request.d.ts) — client-IP derivation is entirely app code on both auctus-portal and Alt. Ego's Next surfaces, with no framework default to fall back on. (3) Express trust proxy: true resolves req.ip to the LEFTMOST XFF entry — verified from installed source, not docs: express@4.22.2 lib/utils.js:223-226 compiles a number to (a,i)=>i<val, true to ()=>true, and forwarded@0.2.0 builds [socket, ...XFF reversed], so "trust everything" returns the last element = the client-typed one.`

## Mode

**concept** — Kenneth hit this three times in one week inside one repo (P2-1, P2-2's dependency on it, and P2-3, a regression *introduced by the P2-1 fix*). Ultron already wrote the dossier on the specific findings. Vision's job here is the model that makes the fourth occurrence not happen, and the audit of where else it's already live. It is the sequel to [[rate-limiting-per-user-per-ip-ai-cost-abuse]] (2026-06-09, which settled *what to key on* and flagged this in one sentence) and [[distributed-rate-limiting-instance-multiplication]] (2026-08-12, which fixed *where the counter lives*). Those two assumed the key was honest. This one removes that assumption — and it is the more dangerous of the three, because a spoofable key defeats a *perfectly* implemented distributed limiter.

## Answer

`X-Forwarded-For` is **append-only and unauthenticated**. Each proxy appends the address of the peer it heard from, to the right. So the list reads `client, proxy1, proxy2, …` and the **leftmost entry is the only one no component you control ever wrote** — it is whatever the caller typed. Reading index 0 is not "getting the client IP"; it is "letting the caller name themselves." Every value in the header is attacker-controllable *except* the rightmost N, where N is the number of proxies between the internet and your process — and N is a **deployment fact you must know, not a value you can infer from the request** [1][2][7].

The correct rule is exactly one line: **count in from the right by N trusted hops.** With `parts` = the comma-split list and N trusted proxies, the client is `parts[parts.length - N]`. N=0 means *no forwarding header is evidence at all* — fall back to the socket peer, or, if you can't see it, one shared bucket. That is the only safe default, and it is stricter, not weaker.

The deeper rule, which is what actually generalizes: **a forwarding header is evidence about the caller only if something you control wrote it.** That single sentence subsumes all three of Kenneth's findings. P2-1 violated it by reading a position nothing wrote. P2-3 violated it by trusting `x-vercel-forwarded-for` without checking Vercel was in front. P2-2 was the reason it mattered — the same function keys an authentication lockout, not just a spam limiter.

Two consequences people miss. First, a spoofable bucket key isn't only an *evasion* — it's a **storage-amplification DoS**, because an unbounded key space means every request mints a new row/entry in whatever backs the limiter. Second, when the limiter *is* the auth control, the fail-open/fail-closed default flips, and that decision has to be made per call site, not per library.

## How it works

### 1. The append-only invariant, and why leftmost is the forged one

RFC 7239 states the ordering explicitly for its own `Forwarded` field: "The first element in this list holds information added by the first proxy that implements and uses this header field, and each subsequent element holds information added by each subsequent proxy" [1]. MDN states the same for `X-Forwarded-For`: "The rightmost IP address is the IP address of the most recent proxy and the leftmost IP address is the address of the originating client (**assuming well-behaved client and proxies**)" [2]. That parenthetical is the entire security story.

AWS documents the mechanism in a table that doubles as a proof of the attack [5]:

| Client sends | Target receives (ALB `append`, default) |
|---|---|
| *(no XFF)* | `X-Forwarded-For: 127.0.0.1` |
| `X-Forwarded-For: 127.0.0.4` | `X-Forwarded-For: 127.0.0.4, 127.0.0.1` |
| `X-Forwarded-For: 127.0.0.4, 127.0.0.8` | `X-Forwarded-For: 127.0.0.4, 127.0.0.8, 127.0.0.1` |

`127.0.0.1` is the ALB's socket peer — the only true value. Rows 2 and 3 show the client seeding arbitrary prefix entries that the load balancer faithfully preserves. AWS's own warning on that page: "The `X-Forwarded-For` header should be used with caution due to the potential for security risks. The entries can only be considered trustworthy if added by systems that are properly secured within the network" [5].

### 2. The counting rule, stated precisely

Let `parts` be the comma-split list (see §3 on parsing — this is subtler than it looks), and let **N = the number of proxies that append to XFF between the public internet and your process**.

- Each of the N proxies appends the address it heard from.
- The outermost trusted proxy appends the *actual client*.
- Therefore the client's address sits at 0-based index `parts.length - N`, i.e. the **Nth entry from the right**.
- Everything to the left of that index was written by the client or by an untrusted intermediary. It is input, not evidence.
- **N = 0 ⇒ do not read the header at all.** Use the socket peer (`req.socket.remoteAddress`). If you can't see the socket peer (serverless), use one constant bucket.

Two failure modes on either side of N:

**N too high** — you read past the trusted region into client-supplied territory and hand out per-request buckets. This is the P2-1 shape, generalized.

**N too low** — you read an internal proxy's own address, so every request collapses to one bucket. Availability-degrading, not security-degrading. This is the **safe direction to be wrong**, and it's why 0 is the right default.

**The short-chain edge is the one people forget.** Express documents it as a security warning on the numeric setting: "it is important to ensure there are not multiple, different-length paths to the Express application such that the client can be less than the configured number of hops away, otherwise **it may be possible for the client to provide any value**" [7]. Concretely: you set N=2 for `CDN → nginx → app`, and an attacker discovers the origin's raw IP and hits nginx directly. Now the real chain is 1 hop, the header has one entry, and `length - N = -1`.

**This edge is live in auctus-portal's current code.** `lib/deliver.ts:229` reads:

```ts
if (parts.length) return normalizeIp(parts[Math.max(0, parts.length - TRUSTED_PROXY_HOPS)]);
```

`Math.max(0, …)` clamps a short chain to index **0 — the leftmost, attacker-controlled entry**. It is unreachable today because `TRUSTED_PROXY_HOPS` is 1 off Vercel and the branch is skipped entirely at 0; it becomes reachable the moment Kenneth sets `PORTAL_TRUSTED_PROXY_HOPS=2` for a CDN-in-front deployment. **The correct behavior is to fail closed**: if `parts.length < TRUSTED_PROXY_HOPS`, the chain is not what you configured — return a constant bucket, don't clamp toward the attacker. (Source-read finding, current committed code, 2026-08-20; not probed live.)

**The trusted-list variant.** Instead of a count, configure the *addresses* of your proxies and walk from the right skipping known ones; the first unknown address is the client. MDN presents both [2]. uvicorn 0.52.0 implements this, and the source comments are the cleanest statement of the rule in any codebase on Kenneth's box (`jarvis-voice/.venv/…/uvicorn/middleware/proxy_headers.py`) [9]:

```python
# Note: each proxy appends to the header list so check it in reverse order
for host_port in reversed(x_forwarded_for_hosts):
    host, port = _parse_host_port(host_port)
    if host not in self:
        return host, port
```

Two design details worth stealing. First, the whole middleware is gated on `if client_host in self.trusted_hosts` — **the socket peer must itself be trusted before any header is read**, default `127.0.0.1`. That's a two-level gate: who connected, *then* what they claim. Second, `--forwarded-allow-ips="*"` short-circuits to `_parse_host_port(x_forwarded_for_hosts[0])` — the **leftmost**. So uvicorn's `*` and Express's `trust proxy: true` are the same footgun in two languages, and both resolve to the attacker's value.

### 3. Parsing is where correct implementations still lose

- **Multiple `X-Forwarded-For` headers.** HTTP permits repeated fields. MDN: treat them as one list by joining all values with commas — "**It is insufficient to use only one of multiple `X-Forwarded-For` headers**" [2]. uvicorn does this (`b", ".join(x_forwarded_for_values)`) [9]. Node's `req.headers['x-forwarded-for']` joins duplicates with `", "`; the Fetch `Headers.get()` used in Next.js route handlers also returns a comma-joined value — so both of Kenneth's surfaces are incidentally correct here, but by platform behavior, not by intent.
- **Ports.** ALB with `routing.http.xff_client_port.enabled` emits `12.34.56.78:8080` for IPv4 and `[2001:db8:…]:8080` for IPv6 — "for IPv6, note that when the load balancer appends the `client-ip-address` to the existing header, it encloses the address in square brackets" [5]. CloudFront's `CloudFront-Viewer-Address` is *always* `IP:port` — "a header value of `198.51.100.10:46532` means the viewer's IP address is 198.51.100.10 and the request source port is 46532" [6]. A naive `split(":")` destroys every IPv6 address; a naive equality comparison treats `1.2.3.4:1000` and `1.2.3.4:1001` as different buckets, which silently restores the per-request-bucket bug through the back door.
- **IPv6 has many spellings.** `2001:db8::1`, `2001:0db8:0000:…:0001`, and `2001:DB8::1` are one address and three distinct map keys. uvicorn's comment names exactly this: "there are many ways to write an IPv6 Address so we need to compare by object" [9]. Lowercasing (what auctus-portal's `normalizeIp` does) is necessary and nowhere near sufficient — you need real parsing and canonical form.

### 4. RFC 7239 `Forwarded` — the standards-track answer that hasn't won

RFC 7239 (Proposed Standard, June 2014) exists precisely because the `X-Forwarded-*` family is ad hoc: "There are many benefits to using a standardized approach to commonly desired protocol function: not least is interoperability between implementations" [1]. Its real advantage is **correlation** — one field carries `for`, `by`, `proto`, and `host` per hop, so you know which proto belongs to which address. With three separate `X-Forwarded-*` headers of possibly different lengths, you can't [1].

Syntax you'd have to handle:

```
node     = nodename [ ":" node-port ]
nodename = IPv4address / "[" IPv6address "]" / "unknown" / obfnode
obfnode  = "_" 1*( ALPHA / DIGIT / "." / "_" / "-" )
node-port = port / obfport
```

Three consequences: **(a)** `for=unknown` is legal and carries no address — your code must have a branch for it; **(b)** `for=_hidden` (obfuscated node) is legal and is what the RFC's *privacy* guidance actively encourages — "default configurations… SHOULD contain obfuscated identifiers… randomly generated per request" [1]. A per-request random identifier is, from a rate limiter's perspective, indistinguishable from a rotating attacker. **(c)** "An IPv6 address and any nodename with node-port specified **MUST** be quoted, since ':' is not an allowed character in 'token'" [1] — e.g. `for="[2001:db8:cafe::17]:47011"`. Quoted strings can contain commas, so **splitting a `Forwarded` header on `,` is a parsing bug**, not a shortcut.

The RFC is equally blunt about trust: the header "cannot be relied upon to be correct, as it may be modified, whether mistakenly or for malicious reasons, by every node on the way to the server, **including the client making the request**," and names two distinct weaknesses — the pre-proxy chain can't be trusted, and unless proxy↔endpoint traffic is secured, an attacker on the network can modify it [1].

**Verdict on adoption:** (inference, from absence across four primary docs) I read the current Vercel, Cloudflare, AWS ALB and CloudFront header references [3][4][5][6]; **none of them document emitting `Forwarded`.** Twelve years post-RFC, the standards-track header is not what the platforms Kenneth deploys on actually send. Parse it if present, but build your control on XFF and the platform-specific header — and don't let a "we should use the standard one" instinct cost time on a surface where no proxy will ever set it.

### 5. Three heuristics that are all wrong

**(a) Leftmost / "trust proxy: true".** Verified from installed source rather than docs, because this is the load-bearing claim. `express@4.22.2 lib/utils.js:215-235` compiles `true` to `function(){ return true }` and a number `n` to `function(a, i){ return i < n }`. `proxy-addr@2.0.7` truncates the address list at the first untrusted index and returns `addrs[addrs.length - 1]`. `forwarded@0.2.0` builds `[socketAddr].concat(proxyAddrs)` where `parse()` gathers "addresses, backwards" — XFF **reversed**. Therefore:

| `trust proxy` | `req.ip` resolves to |
|---|---|
| `false` / `0` | socket peer — unspoofable ✓ |
| `1` | rightmost XFF entry — written by your one proxy ✓ |
| `n` | nth-from-right ✓ |
| **`true`** | **leftmost XFF entry — whatever the caller typed** ✗ |

express-rate-limit ships a runtime check for exactly this, `ERR_ERL_PERMISSIVE_TRUST_PROXY`: "This error is logged when the trust proxy setting is set to `true`… causes Express to return the leftmost entry in the X-Forwarded-For header as the client's IP, which could be set by the proxy or a malicious client, **opening up avenues for bypassing the rate limiter**" [8]. That a rate-limiting library felt compelled to add a startup assertion about a *framework* setting tells you how common this is.

**(b) "Skip the private IPs."** The reasoning is "internal addresses are infrastructure, so the first public one must be the real client." It fails because the attacker chooses their forged entries and will simply send a public-looking one: `X-Forwarded-For: 203.0.113.9` produces a "first public IP" of `203.0.113.9`. The filter constrains the attacker's *choice of string* and nothing else. It also breaks legitimately in the other direction, since RFC 1918 space appears in real chains behind corporate NAT.

**(c) "Take the first public-looking one."** Same failure, and MDN scopes it precisely: select the leftmost valid, non-private address only "**for untrustworthy/non-security purposes**" [2]. For security purposes MDN gives only the two correct methods — trusted count from the right, or trusted list from the right. MDN's strongest sentence is the one to memorize: "**No part of the `X-Forwarded-For` IP list can be considered trustworthy** if the server can be directly connected to from the internet — even if behind a trusted reverse proxy" [2]. Reachability of the origin, not the presence of a proxy, is what determines whether the header means anything.

### 6. What the platforms actually guarantee — and what they don't

| Platform | Behavior on client-supplied copies | What that means for N | Documented limit |
|---|---|---|---|
| **Vercel** | "we currently **overwrite** the `X-Forwarded-For` header and **do not forward external IPs**. This restriction is in place to prevent IP spoofing" [3] | Value is a **single address, not a chain** — hop counting is moot; N=1 is right and `parts.length - 1` = the only entry | The guarantee is voided by design if you stack a proxy on top: `x-vercel-forwarded-for` "is identical to the `x-forwarded-for` header. However, `x-forwarded-for` could be **overwritten if you're using a proxy on top of Vercel**" [3]. Enterprise "trusted proxy" is a paid add-on to opt *back into* custom XFF [3] |
| **Cloudflare** | Cloudflare **generates** `CF-Connecting-IP` itself; a client-supplied copy does not survive [4]. It **appends** to `X-Forwarded-For` — "Cloudflare will append the IP address of the HTTP proxy connecting to Cloudflare to the header" [4] | For `CF-Connecting-IP`, no counting needed. For XFF, N ≥ 1 with client-forged entries to the left | Only holds for traffic that **transits Cloudflare**. Cloudflare's own `True-Client-IP` warning generalizes it: in a stacked CDN, "**If you do not add this header, its value can be spoofed to any value**" [4]. And `Pseudo IPv4: Overwrite Headers` **replaces** both `CF-Connecting-IP` and XFF with a synthetic IPv4 while the real IPv6 moves to `CF-Connecting-IPv6` [4] — a limiter keyed on `CF-Connecting-IP` silently starts aggregating unrelated IPv6 users into shared pseudo-buckets |
| **AWS ALB** | `append` (default), `preserve`, `remove` via `routing.http.xff_header_processing.mode` [5] | Default `append` ⇒ N=1 at the ALB, plus forged prefix entries. `preserve` ⇒ **N=0**, header is pure client input | AWS says it outright: entries "can only be considered trustworthy if added by systems that are properly secured within the network" [5]. `preserve` is a config a teammate can flip without touching app code, silently converting a correct N=1 read into reading a forged value |
| **AWS CloudFront** | `CloudFront-Viewer-Address` is CloudFront-generated, `IP:port` format, and is **only present if you attach an origin request policy** [6] | Absent by default — code must handle `null` and must not fall back to XFF on absence | **Whether CloudFront strips a viewer-supplied `CloudFront-*` header is not stated on that page — unverified.** Do not assume it does. Adjacent and useful: `CloudFront-Viewer-Header-Order` / `-Header-Count` let you detect anomalous client header structure [6] |
| **nginx / Caddy (self-host)** | Nothing is guaranteed; `proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for` **appends** (preserving the client's entries), `$remote_addr` **replaces** | You choose. Replacing at the outermost edge is strictly safer | This is the mode auctus-portal's README supports, and the mode P2-3 was worse than the original bug on |

Three things fall out. **First, P2-3's root cause named precisely:** `x-vercel-forwarded-for` is trustworthy *because Vercel strips the client's copy*, and that property is a fact about the runtime environment, not about the header. Gating the branch on `process.env.VERCEL` doesn't add a check to a trusted read — it makes the trust *conditional on the condition that produced it*. That's the correct shape.

**Second, no platform guarantee survives a directly-reachable origin.** Every row above is contingent on traffic actually transiting the platform. Cloudflare's guidance to accept traffic only from Cloudflare's IP ranges [4a] is not hardening advice — it is what *makes* `CF-Connecting-IP` mean anything. On Vercel this is free (there is no origin to reach). Self-hosted, it's a firewall rule that is part of the control, not adjacent to it.

**Third, on Next.js 15 there is no framework default to fall back on.** Verified against the installed `node_modules/next/dist/server/web/spec-extension/request.d.ts` in auctus-portal (**next@15.5.23**): `NextRequest` declares `cookies`, `nextUrl`, deprecated `page`/`ua`, and `url`. **No `ip`. No `geo`.** Derivation is 100% application code on every Next surface Kenneth runs — which is precisely why this bug class found him.

### 7. Why this is worse for rate limiting than for logging

**(a) Spoofable key = no limit.** Ultron's 3-arm probe on auctus-portal is the cleanest statement of the mechanism, so it's worth restating as the general test:

| Email | XFF | Result |
|---|---|---|
| fixed | rotating | per-**email** limit held at 5 ✓ |
| rotating | fixed | per-**IP** limit worked (XFF honest) ✓ |
| **rotating** | **rotating** | **24/24 allowed — per-IP limit fully evaded** ✗ |

Arms 1 and 2 both pass. Only the third arm finds the bug. **Any test that varies one key at a time will report a working limiter.** That is the reusable lesson: to test a multi-key limiter, you must rotate *every* key simultaneously.

The published record shows this is the modal rate-limiter vulnerability, not an exotic one:

| Advisory | Product | Mechanism | CVSS |
|---|---|---|---|
| **CVE-2025-59152** [10] | Litestar 2.17.0 | `cache_key_from_request()` uses XFF unvalidated; "each different spoofed IP creates a separate rate limit bucket" | 5.3 |
| **CVE-2026-29794** [12] | Vikunja ≥0.8, <2.2.0 | `c.RealIP()` reads XFF/X-Real-IP; attacker exhausts 10, changes header, "reset the counter back to 9 remaining attempts" | 5.3 |
| **GHSA-c2r5-cfqr-c553** [13] | Mastodon | "in some **incorrect configurations**" XFF spoofing bypasses most rate limiting | — |
| **CVE-2024-47070** [11] | authentik ≤2024.8.2 / ≤2024.6.4 | **unparsable** IP (`a`) in XFF → parse failure → **policy stage skipped**, incl. password stage | **9.0 Critical** |

Two things to take from that table. The rate-limit cases cluster at 5.3 — annoying. **The authentik case is 9.0**, because the same untrusted input reached an *authorization* decision instead of a counter. That is exactly the P2-1→P2-2 coupling: the moment `clientIpFrom` also keys the admin lockout, the severity of a bug in it is set by the auth control, not the spam control. And authentik's failure was a *malformed* value causing a parse exception that skipped the check — the strongest possible argument for auctus-portal's `normalizeIp` collapsing unparseable input to a constant rather than letting it propagate.

Note also both Litestar's and Vikunja's fixes converge on the same remediation: "Don't trust proxy headers unless explicitly configured" plus trusted-proxy configuration [10][12]. That is the design Kenneth landed on independently.

**(b) Unbounded key space = storage amplification.** Under-appreciated and the reason this isn't merely an evasion. If the bucket key is attacker-chosen, every request creates a *new* entry in whatever backs the limiter:

- **auctus-portal (Postgres driver):** `store-pg.ts:165-168` inserts `bucket` (the raw key) into `portal_rate_events`, `bucket text`, unbounded (`db/schema.sql:40`). Distinct rows at request rate on a Neon free tier. The SQL does prune (`delete … where at < now() - windowMs`), but under active rotation **every row is inside the window, so the prune reclaims nothing** — growth is bounded only by request-rate × window.
- **Alt. Ego (in-memory):** `server/routes/auth.js:58-68` — `hits` is a `Map`, swept only when `hits.size > 1000` and only for entries whose timestamps are *all* older than the window. Under rotation every entry is fresh, so **the sweep deletes nothing and the Map grows at request rate** in one long-lived Node process. Worse than auctus-portal here, because Alt. Ego has no `normalizeIp` equivalent at all: the key is the raw header value, so a single request can mint a key on the order of Node's max header size *(≈16 KB default — approximate, not verified for this deployment)*.

Two design rules follow. **Bound the key space at the boundary** — auctus-portal's `normalizeIp` (≤45 chars, `/^[0-9a-fA-F.:]+$/`, else the constant `"unknown"`) is the right instinct, but be honest about what it buys: it bounds the *shape*, not the *cardinality*. `[0-9a-f.:]{1,45}` is still astronomically large. It's defense-in-depth against the authentik-class parse failure; the actual cardinality bound comes from only reading a position a trusted proxy wrote. **And hash the key before storing it** — a fixed-width hash keeps the column bounded and stops attacker-controlled bytes from landing in a database.

**(c) Fail-open vs fail-closed is per call site.** auctus-portal's `rateLimit` (`lib/deliver.ts:122-138`) gets this right and the reasoning in the docstring is correct: default **fail-open**, because the client magic-link limiter "guards a client's inbox from spam, not authentication itself — the magic link is still single use and 20 minutes regardless," and a Postgres hiccup locking every client out of their own portal is the worse outcome. The `failClosed` option exists for admin brute-force, where "failing open on a transient database error silently removes the only thing standing between a guesser and every client's record." That's the general rule from [[distributed-rate-limiting-instance-multiplication]] applied correctly: **fail in the direction where the failure is recoverable.** A denied request is recoverable; a compromised admin session is not.

The rule this brief adds: **the fail-closed choice and the IP-derivation choice are coupled.** A fail-closed limiter keyed on a spoofable IP is not a fail-closed control — it's a control that can be handed a fresh bucket per request, which is failing *open* by a different route. P2-3 is the proof: the admin lockout was fail-closed the whole time and still re-opened, because the key changed.

*(Two smaller code-read observations on auctus-portal's `store-pg.ts:152-173`, for Ultron to confirm rather than for Kenneth to act on: the `pruned` CTE deletes **globally** using the **calling site's** `windowMs`, so a 10-minute call (`msg:`, `app/api/messages/route.ts:18`) prunes rows belonging to 15-minute buckets — the 15-minute limits may behave as ~10-minute ones whenever the two interleave. And `recent`-count-then-`ins` in one statement is a single snapshot but not a lock, so two concurrent statements under READ COMMITTED can both observe `n < max`; overshoot is bounded by concurrency.)*

### 8. How coarse an IP key really is — IPv6 and CGNAT

Even a *correctly derived* IP is a weak identifier, in both directions.

**Too coarse (CGNAT).** RFC 6269 is the primary source and it's unambiguous. §6: "Applications that assume the uniqueness of source addresses (e.g., IP address as identifier) will fail to operate correctly." §13.1, on exactly the penalty-box pattern: "one user who fails a number of login attempts may block out other users who have not made any previous attempts," concluding that "penalty box solutions to service abuse simply will not work" when addresses are shared. §13.3, on the reputation analogue: "blacklisting of their IP address will result in all other subscribers sharing that address having their ability to source SMTP packets restricted." §7 kills IP geolocation for the same reason: "a subscriber behind a CGN geo-locates to wherever the prefix of the CGN appears to be; very often that will be in a different city than the subscriber" [14]. Practical effect: a mobile carrier's CGNAT pool can put thousands of users behind one address. Set the per-IP limit low enough to stop a determined attacker and you lock out a carrier.

**Too fine (IPv6).** A single address is meaningless as an identity when the client holds a whole prefix. The earlier brief said "rate-limit on a /64," and RFC 6177 forces a correction: it explicitly retired the one-size-fits-all default — "a one-size-fits-all recommendation of /48 is not nuanced enough for the broad range of end sites and is no longer recommended" — while still holding that "it should be easy for an end site to obtain address space to number **multiple subnets** (i.e., a block larger than a single /64)" [15]. So a residential subscriber commonly holds a /56 or /48, which is **256 or 65,536 distinct /64s**. Aggregating at /64 is a device-level floor, not an abuse control against a determined actor; aggregating at /48 catches the actor but can cover an entire organization. **There is no universally correct prefix** — it's a deployment decision with an explicit false-positive cost, and RFC 6177 is the citation for why you can't infer it.

**The honest conclusion:** IP is a *floor*, never a *ceiling*. It's the only key available before authentication, so you can't skip it — but it should be tuned to stop unsophisticated floods without ever being the last line. Behind it: per-identity limits, per-email limits (Kenneth already has these, and they're what held in arm 1 of the probe), proof-of-work or a challenge on the anonymous path, and cost/spend assertions that catch what all of the above miss. That layering is the thesis of [[rate-limiting-per-user-per-ip-ai-cost-abuse]] and this brief doesn't move it — it just explains why the bottom layer is thinner than it looks even when correctly built.

### 9. Verifying against reality, not folklore

Worth doing explicitly, since it's a live example of the method. Search results repeatedly surface **CVE-2025-2825** as "CrushFTP authentication bypass — set `X-Forwarded-For: 127.0.0.1` and the server treats the request as local." The NVD record says otherwise: the CVE is **REJECTED** as a duplicate — "DO NOT USE THIS CVE RECORD… All CVE users should reference **CVE-2025-31161** instead" — and the pre-rejection description was about "a vulnerability in the **S3 authorization header** processing," CWE-287, not `X-Forwarded-For` at all [16]. The XFF-localhost framing is blog-tier accretion around a real but different bug.

Keep the *idea* — an "is this request from localhost?" check driven by a forwarding header is a genuine and severe pattern, and authentik's CVE-2024-47070 at 9.0 is the properly-sourced instance [11]. But don't cite CVE-2025-2825 for it.

One more gap worth naming: the **OWASP Denial of Service Cheat Sheet** discusses rate limiting only at the infrastructure level — "Rate limiting can be based on (offending) IPs, on IP block lists, on geolocation, etc." — and **does not discuss `X-Forwarded-For` trust or proxy considerations at all** [18]. The usable OWASP citation for this class is the testing guide, **WSTG-ATHZ-03**: "if the site uses the value of `X-forwarded-For` as client IP address, tester may change the IP value of the `X-forwarded-For` HTTP header to workaround the IP source identification" [17]. OWASP documents this as something to *test for*, not as something to design against. Kenneth's defensive guidance here has to come from the RFCs, the platform docs, and the advisory record — not from an OWASP cheat sheet.

## How this applies to Kenneth's stack

### Alt. Ego — the same bug is live right now, on the auth path (act on this)

This is the finding. `Alt.-Ego-/server/routes/auth.js:50-52`:

```js
function clientIp(req) {
  const fwd = req.get('x-forwarded-for');
  return fwd ? fwd.split(',')[0].trim() : (req.ip || 'local');
}
```

`fwd.split(',')[0].trim()` is **byte-for-byte the auctus-portal P2-1 defect**, still shipped, on the bigger bet.

What makes it worse than the auctus-portal instance is the irony: `server/server.js:68-75` **already gets this exactly right**, with a comment that could have been lifted from this brief —

```js
const TRUST_PROXY_HOPS = Number(process.env.TRUST_PROXY_HOPS || 0);
app.set('trust proxy', TRUST_PROXY_HOPS);
```

— defaulting to 0 ("trust nobody… an attacker cannot spoof it via X-Forwarded-For. NEVER set this to `true`"). That configuration is **correct and completely bypassed**, because `req.get()` is a raw header accessor that ignores `trust proxy` entirely. The `req.ip` fallback only fires when the header is *absent*, and an attacker will never omit it. Kenneth built the safe path and then routed around it in the one file where it matters most. `server/routes/_llm-guard.js:79-80` does it right (`req.ip || req.socket.remoteAddress`) with an accurate comment — so the same repo contains the correct pattern, the wrong pattern, and a correct configuration that the wrong pattern defeats.

Blast radius, by call site (all source-read against current committed code, not probed live):

| Line | Control | Effect of rotating XFF |
|---|---|---|
| `auth.js:119` | `rateLimit('i:'+clientIp(req), 20, 15m)` on magic-link request | Fresh bucket per request. Per-**email** limit (`e:${email}`, 5/15m, line 118) still holds, so mailbombing one inbox stays capped — but **rotating email + rotating XFF is uncapped**, and `sendMagicLink` fires on every request regardless of whether the user exists (deliberate, for enumeration resistance). That is an **outbound-mail amplifier** on Kenneth's sending domain: deliverability and reputation damage, not just DB growth. This is arm 3 of Ultron's probe, on a surface that sends email. |
| `auth.js:150` | `rateLimit('v:'+clientIp(req), 30, 15m)` on `/magic/verify` | The worse one. This is the **token-guessing** surface. 30/15min per IP → unbounded with rotation. Mitigated by token entropy, not by the limiter. |
| `auth.js:130` | `insert into auth_magic_links (…, request_ip)` | `request_ip text` (`server/migrations/neon/0001_init.sql:100`), unbounded, attacker-chosen. The **forensic record is a lie** — if Kenneth ever investigates an incident, the IP column contains whatever the attacker typed. |
| `auth.js:58-68` | `hits` Map + `size > 1000` sweep | Unbounded memory growth at request rate in one long-lived process (sweep can't reclaim in-window entries). No `normalizeIp` equivalent → key is the raw header value. |

**The fix is three lines**, and it's smaller than auctus-portal's because Express already implements the hop counting correctly and `server.js` already configures it:

```js
function clientIp(req) {
  return req.ip || (req.socket && req.socket.remoteAddress) || 'local';
}
```

That's it. Delete the header read. `req.ip` honors `TRUST_PROXY_HOPS`, which defaults to 0 (socket peer, unspoofable) and is set to the true hop count when Kenneth fronts it with nginx. It makes `auth.js` match `_llm-guard.js`, which already does exactly this. **Do not port auctus-portal's `clientIpFrom` here** — that function exists because Next.js gives you no socket peer and no framework hop counting; Express gives you both, and reimplementing it would be strictly worse.

Two follow-ons, both cheap: add a `normalizeIp`-equivalent before the value becomes a Map key or a DB value (bound the shape, then hash it for storage); and set `TRUST_PROXY_HOPS` explicitly in the deploy env rather than relying on the 0 default, so the value is a stated deployment fact instead of an accident.

Alt. Ego's **Next.js/Vercel routes** are the other half. Per §6, `NextRequest` has no `.ip` on Next 15 — so any Vercel-hosted Alt. Ego route that needs a caller identity must derive it, and the auctus-portal `clientIpFrom` (post-`401058f`, with the `process.env.VERCEL` gate) is the pattern to copy verbatim. And the [[distributed-rate-limiting-instance-multiplication]] finding compounds here: on Vercel an in-memory limiter multiplies by instance count *and* the key is derivable-wrong. Both have to be right; either one alone is theatre.

### Auctus portal — the file is now correct; here's what to hold

Post-`401058f`, `lib/deliver.ts:213-236` implements this brief correctly, and the docstring is genuinely good — it records the bug, the failed fix, and *why*. Three things to preserve:

1. **`ON_VERCEL` gates the branch, not the value.** `if (ON_VERCEL) { const vercel = h.get("x-vercel-forwarded-for"); … }` is right for the reason in §6 — trust in that header derives from a runtime fact, so the check must be on that fact. Note `.split(",").pop()` takes the rightmost, which is correct-and-defensive given Vercel emits a single address [3].
2. **`TRUSTED_PROXY_HOPS` defaults to 0 off Vercel, and 0 short-circuits the whole header path** (`if (TRUSTED_PROXY_HOPS < 1) return "local"`). Everyone shares one bucket. The docstring states the cost honestly — "one abusive caller can exhaust the shared bucket and slow sign-in for everyone." That honesty is the reason to keep it: a future Kenneth reading it under time pressure will set the hop count *deliberately* instead of "fixing" the shared bucket by loosening the read.
3. **`failClosed` on `adminLogin` only** (`app/admin/actions.ts:96`), fail-open elsewhere. Per §7(c) that's the correct split — and the coupling is the thing to remember: it's only fail-closed for as long as the *key* is unforgeable.

The one change worth making: **fail closed on a short chain** (§2). Replace `Math.max(0, parts.length - TRUSTED_PROXY_HOPS)` with a length check that returns a constant when `parts.length < TRUSTED_PROXY_HOPS`. Zero cost today, and it removes a trap that arms itself the moment anyone sets `PORTAL_TRUSTED_PROXY_HOPS=2`. If Kenneth ever self-hosts, pair it with a firewall rule restricting the origin to the proxy — per §6, that rule is *part of* the control.

### JARVIS — the notable result is a clean bill, and the reason matters

I grepped the whole JARVIS tree for `x-forwarded-for` / `x-real-ip` / `remoteAddress` / `req.ip`. **The only hit outside `node_modules` is uvicorn's `ProxyHeadersMiddleware` inside `jarvis-voice/.venv`** — vendored library code, not Kenneth's. No JARVIS surface derives a client IP from a header: not the cockpit, not `bin/loops`, not the flag-answer relay, not the SMS webhook.

That's the right posture, and it's right for a structural reason worth naming: **JARVIS's surfaces don't key on IP because they key on something stronger.** The SMS webhook uses a fail-closed signature check plus a number allowlist; remote access is Tailscale identity; the cockpit is loopback. Per §8, IP is the identifier you fall back to when you have *nothing better* — and JARVIS never has nothing better. Do not add IP-keyed controls to JARVIS. If a surface ever needs abuse control, the answer is a shared secret or a Tailscale identity, not a header.

One live caveat if that ever changes: uvicorn 0.52.0's `ProxyHeadersMiddleware` defaults `trusted_hosts` to `127.0.0.1`, which is safe. If anyone ever passes `--forwarded-allow-ips="*"` to make a voice service reachable through a proxy, that flag resolves to `_parse_host_port(hosts[0])` — **the leftmost entry** [9] — which is Express `trust proxy: true` in Python. Same bug, fourth occurrence, different language.

## How this connects to the wiki

- **Strengthens:** `[[rate-limiting-per-user-per-ip-ai-cost-abuse]]` — that brief's one-line warning ("you must read the IP your trusted proxy *appends*, not the leftmost client-supplied value") turned out to be the exact bug that shipped twice; this is the full mechanism, the counting rule, and the platform matrix behind it.
- **Strengthens:** `[[distributed-rate-limiting-instance-multiplication]]` — completes the limiter triad: *where the counter lives* (that brief) is independent of *whether the key is honest* (this one). Both must hold. It also inherits that brief's fail-open/fail-closed rule and adds the coupling: fail-closed over a forgeable key is not fail-closed.
- **Strengthens:** `[[shape-validation-at-trust-boundaries]]` — `normalizeIp` is that brief's pattern at the header boundary, and CVE-2024-47070 (9.0, unparsable IP → skipped auth stage) is the strongest available evidence for it.
- **Strengthens:** `[[app-level-multi-tenancy-fail-closed-tenant-resolution]]` — same shape one level up: when identity resolution fails or is ambiguous, collapse to the *restrictive* constant, never to a permissive shared default. `TRUSTED_PROXY_HOPS=0 → "local"` is the null-tenant rule applied to IP.
- **Strengthens:** `[[nextjs-app-router-authorization-boundaries]]` — both are "the framework does less than you assume": layouts aren't auth gates, and `NextRequest` has no `.ip`.
- **Strengthens:** `[[entitlement-vs-authorization-two-tier-gates]]` — P2-1→P2-2 is the same lesson: a control's severity is set by the most privileged thing that depends on it, not by its original purpose. A spam limiter becomes a critical control the day an auth lockout borrows its key function.
- **Corrects (partially):** `[[rate-limiting-per-user-per-ip-ai-cost-abuse]]` — that brief's "rate-limit on a /64 prefix" is too permissive as stated. RFC 6177 retired the one-size-fits-all prefix and expects end sites to hold *more than a single /64* [15], so a residential /56 yields 256 spoof-free /64s. The prefix is a deployment decision with an explicit false-positive cost, not a constant.
- **New page worth writing:** `[[trusted-hop-client-ip-derivation]]` — the counting rule, the platform matrix, and the "a header is evidence only if something you control wrote it" framing. This is the page Ultron should cite by name in every future audit that touches an IP-keyed control; it's now been needed four times.
- **New page worth writing:** `[[bucket-key-integrity-and-key-space-bounding]]` — the limiter-specific half: spoofable keys, unbounded key spaces as storage amplification, hash-before-store, and the rotate-every-key-at-once test methodology that arms 1 and 2 of the probe would have missed.
- **Entity links:** `[[alt-ego]]` (live unfixed finding), `[[auctus-systems-and-ops]]` (portal, fixed — the reference implementation), `[[jarvis]]` (clean, and structurally so).

## Where we're uncertain

- **The Alt. Ego finding is source-read, not probed.** I read the committed code and traced Express/`proxy-addr`/`forwarded` semantics from the installed source; I did not boot the server and fire rotating headers. Confidence is high — the code is textually identical to the auctus-portal defect Ultron *did* probe — but the honest label is "verified by reading, not by measurement." Worth an Ultron pass with the 3-arm probe before Kenneth calls it closed.
- **The outbound-mail amplification claim** (rotating email + rotating XFF → unbounded `sendMagicLink`) follows from reading lines 118-139 and is not measured. The email-send path may have its own upstream provider limit that would cap it; I did not inspect the mail transport.
- **CloudFront's handling of viewer-supplied `CloudFront-*` headers is unverified.** The header reference [6] doesn't state whether they're stripped. Do not assume they are.
- **`Forwarded` non-adoption is an argument from absence** across four platform docs [3][4][5][6], not a positive statement by any vendor that they don't emit it.
- **Node's default max header size (~16 KB)** is cited from general knowledge, not measured for these deployments — it scales the memory-growth estimate but nothing else.
- **Vercel's XFF behavior could change**, and the doc is dated `last_updated: 2025-12-13` [3]. The Enterprise "trusted proxy" add-on is precisely a paid opt-out of the guarantee the free tier relies on. If auctus-portal or Alt. Ego ever gets a proxy stacked in front of Vercel, re-read §6 first.
- **The `store-pg.ts` cross-window prune and the CTE TOCTOU** are code-read inferences about live behavior. Both are minor; neither should be acted on without Ultron confirming.
- **Not addressed:** HTTP request smuggling, which can let an attacker inject headers into *someone else's* request and thereby forge the trusted portion of the chain. That's a different mechanism that defeats correct hop counting, and it deserves its own brief.

## If Kenneth wants to push further

1. **Fix Alt. Ego's `clientIp` (three lines), then run Ultron's 3-arm probe against it as a regression test.** The probe is the durable artifact here — a test that rotates *every* key simultaneously is the only kind that would have caught P2-1, and it belongs in CI on both repos. Adding the fourth arm (rotate `x-vercel-forwarded-for` too) would have caught P2-3 the day it shipped.
2. **A one-page "caller identity derivation" standard across all four surfaces**, keyed on the framing sentence: for each surface, write down what component wrote the identity value, and what makes that true. Vercel: the platform, true because it overwrites. nginx: your config, true because the origin is firewalled. JARVIS: a signature or Tailscale, true because it's cryptographic. Where you can't complete that sentence, N=0. Kenneth's own recorded lesson already says this — "a forwarding header is evidence about the caller ONLY if something you control wrote it" — and the value of writing it per-surface is that it converts a maxim into a checklist Ultron can audit against.
3. **HTTP request smuggling as the follow-up brief.** It's the attack that defeats a correctly-implemented version of everything above, and it's the natural next brick.

## Sources

Accessed 2026-08-20. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **RFC 7239 — Forwarded HTTP Extension (Proposed Standard, June 2014).** https://www.rfc-editor.org/rfc/rfc7239.txt — ABNF for `node`/`obfnode`/`node-port`, the ordering statement, the IPv6-must-be-quoted rule, and §8 security/privacy considerations. Tier: **primary**.
2. **MDN — `X-Forwarded-For`.** https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Forwarded-For — leftmost/rightmost semantics, the "no part … can be considered trustworthy if the server can be directly connected to" rule, the two correct selection methods, and multi-header joining. Tier: **trade** (curated web-platform reference; XFF is non-standard so this documents convention, not a spec).
3. **Vercel — Request headers** (`last_updated: 2025-12-13`). https://vercel.com/docs/headers/request-headers — "we currently overwrite the X-Forwarded-For header and do not forward external IPs… to prevent IP spoofing"; `x-vercel-forwarded-for` and `x-real-ip` definitions; Enterprise trusted-proxy add-on. Tier: **primary**.
4. **Cloudflare — HTTP request headers.** https://developers.cloudflare.com/fundamentals/reference/http-request-headers/ — `CF-Connecting-IP` generated by Cloudflare; XFF appended; the `True-Client-IP` stacked-CDN spoofing warning; Pseudo IPv4 overwrite behavior. Tier: **primary**.
   - 4a. **Cloudflare — Restoring original visitor IPs.** https://developers.cloudflare.com/support/troubleshooting/restoring-visitor-ips/restoring-original-visitor-ips/ — advice to accept traffic only from Cloudflare's IP addresses to prevent header spoofing. Tier: **primary**.
5. **AWS — HTTP headers and Application Load Balancers.** https://docs.aws.amazon.com/elasticloadbalancing/latest/application/x-forwarded-headers.html — `routing.http.xff_header_processing.mode` (`append` default / `preserve` / `remove`), the three-row append table, client-port preservation and IPv6 bracket format, and the "used with caution" warning. Tier: **primary**.
6. **AWS — Add CloudFront request headers.** https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/adding-cloudfront-headers.html — `CloudFront-Viewer-Address` (`IP:port`), origin-request-policy-only availability, `CloudFront-Viewer-Header-Order`/`-Count`. Tier: **primary**.
7. **Express — Behind proxies (`trust proxy`).** https://expressjs.com/en/guide/behind-proxies.html — value semantics, right-to-left hop counting, and both security warnings (boolean `true`; unequal-length paths under a numeric setting). Tier: **primary**.
8. **express-rate-limit — Error Codes wiki.** https://github.com/express-rate-limit/express-rate-limit/wiki/Error-Codes — `ERR_ERL_PERMISSIVE_TRUST_PROXY` and `ERR_ERL_UNEXPECTED_X_FORWARDED_FOR`. Tier: **primary** (project documentation).
9. **uvicorn 0.52.0 — `middleware/proxy_headers.py`**, read locally at `JARVIS/jarvis-voice/.venv/Lib/site-packages/uvicorn/middleware/proxy_headers.py` — reference trusted-list implementation: socket-peer gate, reverse-order walk, bracketed-IPv6/port parsing, and the `*` → leftmost short-circuit. Tier: **primary** (source).
10. **GHSA-hm36-ffrh-c77c / CVE-2025-59152 — Litestar rate-limit bypass.** https://github.com/litestar-org/litestar/security/advisories/GHSA-hm36-ffrh-c77c — 2.17.0 affected, 2.18.0 patched, CVSS 5.3; "each different spoofed IP creates a separate rate limit bucket"; remediation = default to socket IP + trusted-proxy config. Tier: **primary**.
11. **GHSA-7jxf-mmg9-9hg7 / CVE-2024-47070 — authentik password-auth bypass via XFF.** https://github.com/goauthentik/authentik/security/advisories/GHSA-7jxf-mmg9-9hg7 — ≤2024.8.2 / ≤2024.6.4, **CVSS 9.0**; unparsable IP → parse failure → policy/password stage skipped. The severity anchor for this class. Tier: **primary**.
12. **GHSA-m547-hp4w-j6jx / CVE-2026-29794 — Vikunja rate-limit bypass.** https://github.com/advisories/GHSA-m547-hp4w-j6jx — ≥0.8 <2.2.0, CVSS 5.3; `c.RealIP()` over XFF/X-Real-IP; counter reset by header change; fixed with trusted-proxy validation. Tier: **primary**.
13. **GHSA-c2r5-cfqr-c553 — Mastodon rate-limit bypass via XFF.** https://github.com/mastodon/mastodon/security/advisories/GHSA-c2r5-cfqr-c553 — "in some incorrect configurations" XFF spoofing bypasses most rate limiting. Tier: **primary**.
14. **RFC 6269 — Issues with IP Address Sharing.** https://www.rfc-editor.org/rfc/rfc6269.txt — §6 uniqueness assumption; §7 geolocation under CGN; §13.1 penalty boxes; §13.3 blacklisting collateral. Tier: **primary**.
15. **RFC 6177 — IPv6 Address Assignment to End Sites.** https://www.rfc-editor.org/rfc/rfc6177.txt — retires the /48 default; end sites should get "a block larger than a single /64." Tier: **primary**.
16. **NVD — CVE-2025-2825 (REJECTED).** https://nvd.nist.gov/vuln/detail/CVE-2025-2825 — rejected duplicate of CVE-2025-31161; pre-rejection description names S3 authorization header processing, CWE-287, not XFF. Used as the folklore check. Tier: **primary**.
17. **OWASP WSTG — Testing for Privilege Escalation (WSTG-ATHZ-03).** https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/05-Authorization_Testing/03-Testing_for_Privilege_Escalation — the XFF manipulation technique for bypassing IP source identification. Tier: **primary**.
18. **OWASP — Denial of Service Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Denial_of_Service_Cheat_Sheet.html — cited for the documented *gap*: infrastructure-level IP rate limiting only, no XFF/proxy trust guidance. Tier: **primary**.
19. **Next.js 15.5.23 — `NextRequest` type declaration**, read locally at `auctus-portal/node_modules/next/dist/server/web/spec-extension/request.d.ts` — no `ip`, no `geo`. Tier: **primary** (source).
20. **express@4.22.2 `lib/utils.js:215-235`, proxy-addr@2.0.7 `index.js:55-75,222-234`, forwarded@0.2.0 `index.js:24-75`**, read locally under `Alt.-Ego-/server/node_modules/` — numeric-vs-`true` trust compilation, list truncation, and the reversed XFF parse that makes `true` resolve to the leftmost entry. Tier: **primary** (source).
21. **Kenneth's repositories**, read locally 2026-08-20: `auctus-portal/lib/deliver.ts` (95-243), `auctus-portal/lib/store-pg.ts` (150-173), `auctus-portal/db/schema.sql`, `auctus-portal/app/admin/actions.ts`, `Alt.-Ego-/server/routes/auth.js`, `Alt.-Ego-/server/server.js`, `Alt.-Ego-/server/routes/_llm-guard.js`, `Alt.-Ego-/server/migrations/neon/0001_init.sql`. Tier: **primary** (source).
22. **Ultron — auctus-portal auth files audit**, `JARVIS/wiki/raw/agents/ultron/2026-08-17-auctus-portal-auth-files.md` — P2-1/P2-2/P2-3 findings, the 3-arm probe, and the post-fix 24-POST verification (limit fired at request 21, 4×429). Tier: **primary** (measured in-house).

### Triangulation notes

- **"The leftmost XFF entry is client-controlled and must never key a security control"**: triangulated across [1] (RFC ordering + "may be modified… including the client"), [2] (MDN's explicit leftmost/rightmost + trust rule), [5] (AWS's append table demonstrating a preserved forged prefix), [7]+[20] (Express docs *and* installed source agreeing that `true` yields the leftmost), and [8] (a rate-limit library shipping a runtime assertion against it). Five independent sources, no disagreement.
- **"The correct rule is count-in-from-the-right by a known N"**: [2] gives both the count and trusted-list variants; [7] specifies Express's right-to-left numeric semantics; [9] is a working trusted-list implementation whose comment states the rule; [20] confirms the count semantics from source. The variants disagree only on *how you express trust* (count vs address list), never on the direction of the walk.
- **"Platform guarantees are conditional on traffic actually transiting the platform"**: [3] (Vercel's overwrite is void with a proxy stacked on top), [4] (True-Client-IP spoofable in a stacked CDN) and [4a] (accept only Cloudflare IPs), [5] (`preserve` mode disables the guarantee by config), [2] (directly-connectable server ⇒ no part trustworthy). Four vendors converge on the same conditional; **none** state it as prominently as its importance warrants — the caveat is always a footnote to the feature.
- **Severity split in the advisory record**: pure rate-limit bypasses cluster at CVSS 5.3 ([10] 5.3, [12] 5.3, [13] unscored), while the one case where the same untrusted input reached an authorization decision is 9.0 ([11]). The advisories don't discuss each other; the pattern is mine from reading all four, and it is exactly the P2-1→P2-2 coupling in Kenneth's own repo.
- **Conflict resolved against the folklore**: multiple search results describe CVE-2025-2825 as an XFF-localhost auth bypass; the NVD record [16] shows the CVE is REJECTED and its pre-rejection text names S3 authorization header processing. Primary record wins; the properly-sourced instance of that idea is [11].
