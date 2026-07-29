---
title: Ultron audit — /studio outbound surface
agent: ultron
date: 2026-07-29
output_type: audit
surface: jarvis-ui /studio (lib/studio/safeFetch.ts, ingest.ts, app/api/studio/*)
data_freshness: 2026-07-29
---

# Ultron audit — /studio outbound surface

Scope: everything on the studio path that touches the network or accepts untrusted
input — `lib/studio/safeFetch.ts`, `lib/studio/ingest.ts`, and the four API routes
under `app/api/studio/`. Requested by `goals/studio-content-engine.md`.

**Threat model.** Single-user cockpit bound to localhost, no auth boundary, URLs
supplied by Kenneth pasting a reference he chose. The realistic adversary is the
*remote host being fetched*, not another user. Severities below are rated against
that model and re-rated for the "if this ever goes multi-user / shared-host" case,
because that assumption is the whole basis for accepting P2 below.

## Findings

### P1 — `maxBytes` was advisory, not enforced. FIXED.
`safeFetch` accepted a `maxBytes` option and callers passed real values (64 KB for
oEmbed, 512 KB for captions) — but it only compared the **`content-length` header**,
then returned the raw `Response`. `ingest.ts` immediately called `.text()` / `.json()`
with no limit. Any server omitting `content-length` (chunked transfer-encoding is
enough) could stream unbounded data into memory. The named parameter made the code
*look* protected.

Not theoretical here: this box was OOM-killing compilers at <1 GB free during this
same session, and `VirtualAlloc failed` was reached. An unbounded fetch is a real
availability risk on it.

**Fix:** added `readCapped()` — streams the body, aborts and cancels the reader past
`maxBytes`, and re-wraps the bounded bytes in a `Response` so callers keep the normal
`.text()` / `.json()` API. The header check is kept as a cheap pre-reject.

### P1 — DNS check only validated ONE address. FIXED.
`resolveAndCheck` used `dns.lookup(hostname)`, which returns a single address. A
round-robin hostname publishing one public and one private A record could pass
validation on the public one and then be connected to on the private one.

**Fix:** `dns.lookup(hostname, { all: true })`, every address checked, plus an
explicit reject when DNS returns an empty set.

### P2 — DNS rebinding (TOCTOU). ACCEPTED, DOCUMENTED, NOT FIXED.
`resolveAndCheck` validates the addresses it resolves; `fetch()` then resolves the
hostname **again**, independently. A hostile authoritative server answering with a
short TTL can return a public IP to the check and a private one to the connection.

Closing it properly requires pinning the validated IP into the connection (a custom
undici `Agent` with a `lookup` hook). That is a larger change than this surface
warrants today, and the accepting rationale is written into the source header rather
than left implicit: URLs are Kenneth's own, the cockpit is localhost-only and
single-user, and the fetched bytes are stored as text rather than acted on.

**This acceptance expires** the moment the surface accepts URLs from anyone but
Kenneth, or moves off localhost. Re-rate to P1 then.

### P3 — misleading User-Agent. FIXED.
Outbound requests identified as `WOW-Brand-Studio/1.0` after the port — wrong
attribution on every third-party server's logs. Now `JARVIS-Studio/1.0`.

## Verified-good (no change needed)

- **Scheme allow-list** — http/https only; `checkUrl` runs on every redirect hop, so
  a redirect to `file:`/`gopher:` is rejected, not just the initial URL.
- **Private-range coverage** is genuinely thorough: 127/8, 10/8, 172.16/12,
  192.168/16, **169.254/16 (AWS/GCP metadata)**, 0/8, 100.64/10 CGNAT, 198.18/15,
  240/4, plus IPv6 `::1`, IPv4-mapped `::ffff:`, `fe80::/10`, `fc00::/7`. Reserved
  hostnames include `metadata.google.internal`, `.local`, `.internal`.
- **Redirects** are manual with per-hop revalidation and a 5-hop cap — this is the
  control most SSRF guards get wrong, and it is right here.
- **Timeout** via `AbortController`, 10 s default, cleared in `finally`.
- **Path traversal** on the store: `brandDir()` resolves and confines under
  `areas/studio/`; `readVaultMarkdown` rejects `..` and non-`.md`. The reel-queue
  writer builds its id from a `slugify()`d label plus random hex, so an episode
  label cannot escape the queue directory.
- **Input bounds** on the routes: content 200 KB, transcript 500 KB, label 200,
  URL 2 000, tags 20. Present and enforced before storage.
- **No secrets on this path.** The studio holds no credentials by design; nothing
  to leak in a fetch error.
- **No auto-send / auto-post.** Queueing writes `status:"queued"`, never
  `"rendered"`, so it cannot false-green `content-drop.ps1`.

## Residual risk Kenneth should know

1. **The 500 KB transcript paste is stored and re-served verbatim.** It is rendered
   through the same `renderMarkdownSafe` whitelist path as the rest of the vault, so
   stored-XSS is mitigated — but the transcript field is the largest untrusted-input
   sink on the surface and is worth re-checking if the render path ever changes.
2. **No rate limit on the ingest routes.** Irrelevant while localhost-only; would be
   a P2 the moment the cockpit is exposed on the network (e.g. via Tailscale).
3. **P2 above is an accepted risk, not an absent one.** It is recorded here and in
   the source so it cannot be forgotten silently.

## Verdict

**PASS for the stated threat model** (localhost, single-user, self-supplied URLs)
after the three fixes above. Two P1s were real and are closed. The one open item is
consciously accepted with its expiry condition written down.

Full-project `tsc --noEmit` clean (exit 0 verified) after the changes.
