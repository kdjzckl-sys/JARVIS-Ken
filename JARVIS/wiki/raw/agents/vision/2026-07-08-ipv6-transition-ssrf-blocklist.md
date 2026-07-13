---
agent: vision
query: IPv6 transition-mechanism address formats (6to4, Teredo, ISATAP, NAT64) as SSRF deny-list bypass vectors, and the canonical complete private-IPv6 blocklist for a server-side URL fetcher
date: 2026-07-08
mode: dossier
domain: secure-coding
top_finding: A server-side fetcher must DECODE the embedded IPv4 out of every transition-mechanism IPv6 format (6to4 bytes 2-5, Teredo last 32 bits XOR-inverted, ISATAP interface-ID 5efe pattern, NAT64 last 32 bits) and re-run it through the IPv4 private check — string/prefix matching alone is bypassable; and the cleanest stance is to block the whole transition prefix outright since a legitimate lead site is never served over one.
applies_to: [auctus, jarvis, general]
connects_to: [2026-06-22-ssrf-confused-deputy-llm-browser-agents, jarvis, propsignal-ai, auctus-systems-and-ops]
---

# IPv6 Transition-Mechanism Address Formats as SSRF Deny-List Bypass Vectors

## Mode
**dossier** — deep file on a concrete artifact: the exact IPv6 address formats that embed an IPv4 target, read from the RFCs and the IANA registry, resolved into a complete blocklist for one specific fetcher (`revengine/lib/net/safeFetch.ts`) that Ultron flagged (P2, 2026-07-03). Not a survey — a spec-grounded checklist against real code I read live this session.

## Answer
An SSRF deny-list that only string- or prefix-matches IPv6 is incomplete, because four IPv6 *transition mechanisms* each wrap an IPv4 address inside an IPv6 address in a different encoding. A naive validator sees a "normal-looking" global IPv6 literal; the host's network stack, if it has the mechanism enabled, can route it to the embedded IPv4 — including `127.0.0.1` and `169.254.169.254` (cloud metadata). The correct defense is two-layered: **(1)** block the entire transition prefix outright (you never legitimately fetch a business website over a 6to4/Teredo/NAT64 literal), and **(2)** as defense-in-depth, *decode* the embedded IPv4 and re-run it through your IPv4 private-range check — never trust the fact that the outer address "looks public." I read `safeFetch.ts` live: the two formats Ultron's P2 named (6to4 `2002::/16` and deprecated site-local `fec0::/10`) are **now present** in `isPrivateIpv6` (lines 158-168) — that half of the P2 has landed since commit `84934cf`. The genuine remaining holes are **Teredo `2001::/32`, ISATAP, `100::/64` discard, and the NAT64 local-use prefix `64:ff9b:1::/48`.** The canonical complete list is below.

## How it works

Every IPv6 address is 16 bytes. Each transition mechanism reserves a prefix and encodes a 32-bit IPv4 somewhere in the remaining bytes. The validator's job is to recognize the prefix, extract the four IPv4 bytes from the right position (and, for Teredo, un-obfuscate them), and feed them back to `isPrivateIpv4`.

**6to4 — `2002::/16` (RFC 3056 §2).** Format `2002:WWXX:YYZZ::/48`; the embedded IPv4 is `W.X.Y.Z` = **bytes 2,3,4,5**. So `2002:7f00:0001::` decodes to `127.0.0.1` and `2002:a9fe:a9fe::` decodes to `169.254.169.254`. A host with 6to4 enabled tunnels these via the `192.88.99.0/24` anycast relay [1]. `safeFetch.ts:160-163` already does exactly this decode. (6to4 anycast was formally deprecated by RFC 7526, 2015 — another reason to block the whole `/16`.)

**Teredo — `2001:0000::/32` (RFC 4380 §4).** The 128 bits are laid out: `[32-bit prefix 2001:0000][32-bit Teredo server IPv4][16-bit flags][16-bit obfuscated UDP port][32-bit obfuscated client IPv4]`. Two embedded IPv4s:
- **Server IPv4 = bytes 4-7, stored in the clear.**
- **Client IPv4 = bytes 12-15, XOR-inverted** (each byte XORed with `0xff`) [2]. So a client `10.0.0.1` is stored as `f5.ff.ff.fe`. The obfuscation is *why* naive matching misses it — the bytes on the wire look nothing like the private address. To decode: `b[12]^0xff . b[13]^0xff . b[14]^0xff . b[15]^0xff`, then re-check. `safeFetch.ts` does **not** handle Teredo at all today.

**ISATAP — interface-ID `::0:5efe:w.x.y.z` / `::200:5efe:w.x.y.z` (RFC 5214 §6.1).** ISATAP is the sneaky one: it does **not** own a network prefix. It encodes the IPv4 in the *interface identifier* (the low 64 bits), so it can ride under **any** /64 prefix — link-local `fe80::5efe:w.x.y.z`, or a global-unicast prefix. Detection is on the interface-ID pattern, not the network prefix: **bytes 8-11 = `00:00:5e:fe`** (locally-administered / private v4) **or `02:00:5e:fe`** (globally-unique v4), and **bytes 12-15 = the embedded IPv4** [3]. When bytes 8-11 match that `5efe` pattern, decode bytes 12-15 and re-check. `safeFetch.ts` does not handle this.

**NAT64 — `64:ff9b::/96` and `64:ff9b:1::/48` (RFC 6052 §2 + RFC 6146 + RFC 8215).** For the **well-known `/96`** the embedded IPv4 is simply the **last 32 bits (bytes 12-15)** — clean and contiguous. `safeFetch.ts:154-157` handles this. But two caveats a "complete" list must cover:
- The **local-use NAT64 well-known prefix `64:ff9b:1::/48`** (RFC 8215) is a *separate* allocation the code does not block.
- For any NAT64 prefix shorter than /96 (a network-specific prefix at /32, /40, /48, /56, /64), the IPv4 is **not** contiguous — RFC 6052 §2.2 mandates the "u-byte" at **bits 64-71 be zero**, and the 32 IPv4 bits straddle it. You cannot decode an NSP without knowing the configured prefix length. The honest limitation: block the two well-known prefixes by prefix + decode the /96 form; you cannot generically detect an arbitrary operator-configured NSP without configuration [4].

**The pure-IPv6 ranges that must be blocked regardless of any embedding** (IANA IPv6 Special-Purpose Address Registry + RFC 4291) [5][6]:

| Range | RFC | What it is | Byte detection |
|---|---|---|---|
| `::1/128` | 4291 | loopback | bytes 0-14 zero, byte 15 == 1 |
| `::/128` | 4291 | unspecified | all 16 zero |
| `::ffff:0:0/96` | 4291 | IPv4-mapped | bytes 0-9 zero, b[10]==b[11]==0xff → decode b[12-15] |
| `::/96` | 4291 §2.5.5.1 | IPv4-compatible (deprecated) | bytes 0-11 zero → decode b[12-15] (better: block outright) |
| `100::/64` | 6666 | discard-only | b[0]==0x01, bytes 1-7 zero |
| `64:ff9b::/96` | 6052 | NAT64 well-known | b[0..3]==`00 64 ff 9b` → decode b[12-15] |
| `64:ff9b:1::/48` | 8215 | NAT64 local-use | b[0..5]==`00 64 ff 9b 00 01` |
| `2001::/23` | IANA | IETF protocol assignments (contains Teredo, benchmarking, ORCHIDv2) | b[0]==0x20, b[1]==0x01, (b[2]&0xfe)==0 |
| `2001:db8::/32` | 3849 | documentation | b[0..3]==`20 01 0d b8` |
| `2002::/16` | 3056 | 6to4 | b[0]==0x20, b[1]==0x02 → decode b[2-5] |
| `3fff::/20` | 9637 | documentation (new, 2024) | b[0]==0x3f, b[1]==0xff, (b[2]&0xf0)==0xf0 |
| `5f00::/16` | 9602 | SRv6 SIDs (new, 2024) | b[0]==0x5f, b[1]==0x00 |
| `fc00::/7` | 4193 | unique-local (ULA) | (b[0]&0xfe)==0xfc |
| `fe80::/10` | 4291 | link-local | b[0]==0xfe, (b[1]&0xc0)==0x80 |
| `fec0::/10` | 3879 | site-local (deprecated) | b[0]==0xfe, (b[1]&0xc0)==0xc0 |
| `ff00::/8` | 4291 | multicast | b[0]==0xff |

Note on **`2001::/23`**: blocking this whole /23 subsumes Teredo (`2001:0000::/32`), benchmarking (`2001:2::/48`), and ORCHIDv2 (`2001:20::/28`) in one rule, and it does *not* catch `2001:db8` (documentation, which is `0x0d 0xb8` → `(b[2]&0xfe)!=0`) — that stays a separate rule. This is the clean canonical move: one prefix rule kills Teredo by containment, and you decode the Teredo v4 only as belt-and-suspenders.

**The cloud-metadata-over-IPv6 case the P2 hints at.** The ledger note "`fe80::a9fe...` metadata reachability" — `0xa9fe` is `169.254`, so a link-local literal echoing the metadata address is already caught by the `fe80::/10` rule. Worth knowing concretely: **AWS's IPv6 IMDS endpoint is `fd00:ec2::254`**, which sits inside `fc00::/7` (ULA) and is therefore already blocked by the ULA rule — but only if you have the ULA rule, which many hand-rolled blocklists omit [5].

**The canonicalization / ordering gotchas.**
- **Check after WHATWG URL parsing, and check the resolved IP, not the string.** `new URL(raw)` (WHATWG) already normalizes IPv4 decimal/octal/hex to dotted-quad, lowercases, expands/compresses IPv6 zero-runs, and validates bracket syntax — so classifying `net.isIP(u.hostname)` post-parse is correct for literal hosts, and the pinning DNS lookup covers hostname targets. `safeFetch.ts` does both (`assertSafeUrl` for literals + `pinningLookup` for names). This is why "block before AND after normalization" matters: a raw substring check on the pre-parse string is defeated by encoding; the load-bearing check must run on the canonical/resolved address.
- **Zone IDs (`fe80::1%eth0`).** The WHATWG URL host grammar forbids a `%zone` in an IPv6 literal, and `net.isIP` rejects zoned addresses — but `safeFetch.ts:99-101` strips `%zone` defensively in `ipv6ToBytes` anyway. Correct instinct: never let a zone suffix cause a parse-fail-open.
- **Bracket parsing.** Node's `URL.hostname` returns an IPv6 literal *with* its `[...]` brackets; `safeFetch.ts:205` strips them before `net.isIP`. A naive validator that forgets this classifies `[::1]` as "not an IP" and, if it fails *open*, dials loopback. `safeFetch.ts` fails **closed** (`isPrivateIp` returns `true` for non-IPs) — the right default.
- **Zero-compression variants (`::`).** `2002:7f00:1::`, `2002:7f00:0001:0:0:0:0:0`, and `2002:7f00:1:0::` are the same address; only byte-level expansion (not string matching) is safe. `ipv6ToBytes` expands `::` correctly.

## How this applies to Kenneth's stack

**The surface is `revengine` (native-sourcing-engine, part of `saas-lead-gen-enterprise`) — `lib/net/safeFetch.ts` — and this is concrete, not hypothetical: Kenneth hit the P2 for real.** This engine fetches *discovered* URLs from web-search results and page contents it does not control, so every fetch is untrusted input; the file's own header calls it "the #1 surface Ultron gates." I read the current code this session. Precise status:

**Already fixed since the 2026-07-03 ledger entry (commit `84934cf`):** the two formats the P2 named are now in `isPrivateIpv6` — 6to4 `2002::/16` decodes bytes 2-5 (lines 160-163) and deprecated site-local `fec0::/10` is blocked (line 168). The core also already holds the strong baseline Ultron verified: single choke-point (`safeFetch`), pinning DNS lookup that rejects mixed public+private and closes the TOCTOU/rebind window, per-hop redirect re-validation, port allowlist, credential-in-URL block, IPv4-mapped + NAT64-/96 decode, fail-closed on unparseable. That is a genuinely strong deny-list.

**The remaining holes in the current `isPrivateIpv6` — the exact XS fix to close the P2 completely:**
1. **Teredo `2001::/32`** — not handled. Add the `2001::/23` prefix block (subsumes it) and, as defense-in-depth, decode bytes 12-15 XOR `0xff` + bytes 4-7 and re-check both. This is the highest-value add: Teredo obfuscation is the one a reviewer's eye slides past.
2. **ISATAP** — not handled. Add: when `b[8]∈{0x00,0x02} && b[9]==0 && b[10]==0x5e && b[11]==0xfe`, decode bytes 12-15 and re-check. This one is *prefix-independent*, so it's the easiest to miss entirely.
3. **`100::/64` discard** (RFC 6666) — add `b[0]==0x01 && bytes 1-7 zero`.
4. **NAT64 local-use `64:ff9b:1::/48`** (RFC 8215) — add the prefix block alongside the existing `64:ff9b::/96` branch.
5. **Optional/modern:** `3fff::/20` (new documentation, RFC 9637) and `5f00::/16` (SRv6, RFC 9602). Low SSRF value but zero cost and makes the list genuinely canonical.

Also worth a hardening note (not a bug): the `::/96` IPv4-compatible branch (line 149) currently *decodes and allows if the embedded v4 is public*. IPv4-compatible addresses are deprecated (RFC 4291 §2.5.5.1) and never legitimate; blocking the whole `::/96` outright is stricter than decode-and-maybe-allow. Same logic argues for blocking `2002::/16` and `2001::/23` wholesale rather than decode-and-allow-if-public — you will never fetch a real lead's website over a transition-mechanism literal, so the permissive decode path only adds attack surface. **Recommendation: block-the-whole-prefix is the primary control; decode-and-recheck is the secondary.** Then add a **unit test** table (`2002:7f00:1::`→blocked, `2002:a9fe:a9fe::`→blocked, Teredo-wrapped `127.0.0.1`, ISATAP `fe80::5efe:169.254.169.254`, `64:ff9b::7f00:1`) — the ledger's XS-fix + unit-test call is exactly right. Land it with the port-allowlist P3 (already present in code, lines 39/202) before any cloud deploy, because on a cloud host the `169.254.169.254` / `fd00:ec2::254` metadata path is the crown-jewel target.

**JARVIS — the same decode discipline belongs in the playwright-MCP blocklist.** The 2026-06-22 SSRF brief flagged that `--blocked-origins` is origin-string matching (no IP decode, no CIDR), doing the weak-layer work. This dossier is the missing IPv6 half of that finding: an origin blocklist cannot decode a Teredo/6to4 literal at all. The durable lesson is identical across both surfaces — **string/origin matching is not IP classification; you must resolve/decode to the actual address.** For JARVIS the load-bearing fix remains network isolation (the browser can't route to these), with the blocklist as the weak second layer; for revengine (a server-side Node fetcher on cloud infra) the post-resolution IP classifier *is* the primary control, which is why getting `isPrivateIpv6` byte-complete matters more here.

**Auctus / PropSignal:** `propsignal-ai` is the sibling lead-gen product (Supabase + Streamlit). If it ever grows a server-side URL-fetch feature (enrichment, "summarize this listing link"), lift `safeFetch.ts` wholesale — it's the reference implementation. Bank the complete blocklist as the shared artifact both lead-gen products use.

## How this connects to the wiki

- **Strengthens:** `[[2026-06-22-ssrf-confused-deputy-llm-browser-agents]]` — that brief covered the IPv4 side and the origin-allowlist-is-weak thesis; this is the IPv6 transition-mechanism half. Together they're the complete SSRF address-classification picture.
- **Strengthens:** `[[jarvis]]` — documents that the playwright-MCP `--blocked-origins` cannot decode transition-mechanism literals, sharpening the "isolation > blocklist" hierarchy already in the graph.
- **Strengthens:** `[[propsignal-ai]]` and `[[auctus-systems-and-ops]]` — names `safeFetch.ts` as the reference SSRF fetcher for the lead-gen product line.
- **New page worth writing:** `[[ssrf-confused-deputy]]` (already proposed in the 2026-06-22 brief) — this dossier supplies its "IPv6 address classification" section: the transition-mechanism table + the decode-vs-prefix-block rule.
- **New page worth writing:** `[[revengine-native-sourcing-engine]]` — no entity page exists for the `saas-lead-gen-enterprise` product yet; it's accumulating security findings (this P2, the port-allowlist P3, the VERIFIED-CLEAN baseline) and deserves a hub so they don't orphan.

## Where we're uncertain
- **Current commit vs ledger.** I read `safeFetch.ts` from the working tree, not commit `84934cf`; the 6to4/`fec0` code is present *now*, so the P2 partially landed after the ledger snapshot. If the working tree has uncommitted edits, confirm the fix is committed before treating the P2 as half-closed.
- **NAT64 network-specific prefixes.** Generic detection of an operator-configured NSP (non-/96) is impossible without knowing the prefix length (RFC 6052 §2.2 straddles the reserved u-byte). The complete list blocks the two *well-known* NAT64 prefixes; an arbitrary NSP is a documented residual limitation, not a closable gap at the library layer.
- **Whether blocking `2001::/23` / `2002::/16` wholesale is too strict for any real use case.** For a lead-sourcing engine fetching business websites, no — those hosts are never served over transition literals. For a general-purpose fetcher with an exotic dual-stack requirement, the decode-and-allow-if-public path is the more permissive alternative. Flag before applying wholesale blocks to a different consumer.
- **`net.isIP` / WHATWG behavior is Node-version-specific.** The bracket-stripping and zone-rejection behavior described holds for current Node LTS; re-verify on a major Node bump. Security truth here is version-specific.

## If Kenneth wants to push further
1. **Have Ultron apply the XS fix + unit-test table in one pass** (Teredo, ISATAP, `100::/64`, `64:ff9b:1::/48`, plus the prefix-block-vs-decode hardening) and re-grade the P2 to closed — converts this brief into a shipped ledger line before the cloud deploy.
2. **A dossier on the DNS-rebinding / `pinningLookup` design itself** — the current code pins to the first validated record and rejects mixed answers; worth a deep read on whether Happy-Eyeballs dual-stack connection racing or connection-reuse across a keep-alive pool could ever reintroduce a TOCTOU the pin doesn't cover.

## Sources

Accessed 2026-07-08. Tiers: **primary** (spec / RFC / source / official docs / registry), **trade** (recognized practitioner writing), **scraped** (blog / SO / Wikipedia).

1. **RFC 3056 — Connection of IPv6 Domains via IPv4 Clouds (6to4).** https://www.rfc-editor.org/rfc/rfc3056 — `2002::/16` prefix, `2002:V4ADDR::/48` embedding (bytes 2-5 = the IPv4), `192.88.99.0/24` anycast relay. Tier: **primary**.
2. **RFC 4380 — Teredo: Tunneling IPv6 over UDP through NATs.** https://www.rfc-editor.org/rfc/rfc4380 §4 — `2001:0000::/32` prefix, address layout (server v4 in the clear at bytes 4-7, obfuscated client v4 = last 32 bits XOR `0xffffffff`, obfuscated UDP port XOR `0xffff`). Tier: **primary**.
3. **RFC 5214 — Intra-Site Automatic Tunnel Addressing Protocol (ISATAP).** https://www.rfc-editor.org/rfc/rfc5214 §6.1 — interface identifier `[00-00-5E-FE | 02-00-5E-FE] + IPv4`, prefix-independent (rides under any /64). Tier: **primary**.
4. **RFC 6052 — IPv6 Addressing of IPv4/IPv6 Translators; RFC 6146 — Stateful NAT64; RFC 8215 — Local-Use IPv4/IPv6 Translation Prefix.** https://www.rfc-editor.org/rfc/rfc6052 / rfc6146 / rfc8215 — well-known `64:ff9b::/96` (last 32 bits = v4), §2.2 embedding formats for /32–/96 (reserved u-byte at bits 64-71), local-use `64:ff9b:1::/48`. Tier: **primary**.
5. **IANA IPv6 Special-Purpose Address Registry.** https://www.iana.org/assignments/iana-ipv6-special-registry/ — authoritative list: `::1/128`, `::/128`, `::ffff:0:0/96`, `64:ff9b::/96`, `64:ff9b:1::/48`, `100::/64`, `2001::/23`, `2001:db8::/32`, `2002::/16`, `3fff::/20`, `5f00::/16`, `fc00::/7`, `fe80::/10`. Tier: **primary**.
6. **RFC 4291 — IP Version 6 Addressing Architecture; RFC 4193 — ULA; RFC 3879 — Deprecating Site-Local Addresses; RFC 6666 — Discard-Only Prefix; RFC 9637/9602 — new documentation & SRv6 ranges.** https://www.rfc-editor.org/rfc/rfc4291 (loopback/unspecified/link-local/multicast/mapped/compatible) — the pure-IPv6 blocks. Tier: **primary**.
7. **OWASP Server-Side Request Forgery Prevention Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html — "do not accept complete URLs," validate resolved IPs, denylist minimums, allowlist > denylist. Tier: **primary**.
8. **`saas-lead-gen-enterprise/lib/net/safeFetch.ts`** (working tree, read 2026-07-08) — the live implementation; `isPrivateIpv6` lines 139-172, current coverage and the four remaining gaps. Tier: **primary** (source).

### Triangulation notes
- **"Decode the embedded IPv4, don't string-match"**: converges across RFC 3056/4380/5214/6052 (each defines a *different* byte position and, for Teredo, an XOR obfuscation — so no single substring pattern can catch all four) [1][2][3][4] and OWASP's "validate the resolved address, not the URL" [7]. The RFCs establish the mechanism; OWASP establishes the control; `safeFetch.ts` [8] shows the decode pattern already applied to 6to4/NAT64/IPv4-mapped and missing for Teredo/ISATAP.
- **"Block the whole transition prefix"**: RFC 7526 (6to4 anycast deprecation) + RFC 3879 (site-local deprecation) + the IANA registry classifying all of `2001::/23` and `2002::/16` as non-global-unicast special-purpose [5] jointly support blocking outright over decode-and-allow — the permissive decode path exists in the code but guards nothing a legitimate fetch needs.
