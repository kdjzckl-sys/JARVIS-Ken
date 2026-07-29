// Node.js-only module (not Edge-compatible). Route handlers use Node.js
// runtime (force-dynamic, no 'runtime: edge' export), so dns/net are safe.
import net from 'net';
import dns from 'dns/promises';

const MAX_REDIRECTS = 5;
const TIMEOUT_MS = 10_000;
const MAX_BYTES = 2 * 1024 * 1024; // 2 MB

const RESERVED_HOSTNAMES = new Set([
  'localhost',
  'metadata.google.internal',
]);

/** Returns true if `ip` falls in a private / reserved range. Exported for unit tests. */
export function isPrivateIp(ip: string): boolean {
  if (!net.isIP(ip)) return false;
  if (net.isIPv4(ip)) {
    const [a, b] = ip.split('.').map(Number);
    if (a === 127) return true;                          // 127/8 loopback
    if (a === 10) return true;                           // 10/8
    if (a === 172 && b >= 16 && b <= 31) return true;   // 172.16/12
    if (a === 192 && b === 168) return true;             // 192.168/16
    if (a === 169 && b === 254) return true;             // 169.254/16 link-local + AWS metadata
    if (a === 0) return true;                            // 0/8
    if (a === 100 && b >= 64 && b <= 127) return true;  // 100.64/10 CGNAT
    if (a === 198 && (b === 18 || b === 19)) return true;// 198.18/15 benchmark
    if (a === 240) return true;                          // 240/4 reserved
    return false;
  }
  // IPv6
  const lower = ip.toLowerCase();
  if (lower === '::1') return true;                      // loopback
  if (lower.startsWith('::ffff:')) return isPrivateIp(lower.slice(7)); // IPv4-mapped
  if (/^fe[89ab][0-9a-f]:/i.test(ip)) return true;     // fe80::/10 link-local
  if (/^f[cd]/i.test(ip)) return true;                  // fc00::/7 ULA
  return false;
}

/**
 * Validate URL scheme and reject IP-literal private addresses synchronously.
 * Does NOT do DNS resolution — call before DNS-checked resolveAndCheck when testing offline.
 * Exported for unit tests in studio-check.ts.
 */
export function checkUrl(url: string): void {
  let parsed: URL;
  try {
    parsed = new URL(url);
  } catch {
    throw new Error(`SSRF: invalid URL: ${url}`);
  }
  if (parsed.protocol !== 'http:' && parsed.protocol !== 'https:') {
    throw new Error(`SSRF: only http/https allowed, got: ${parsed.protocol}`);
  }
  const host = parsed.hostname.toLowerCase();
  if (
    RESERVED_HOSTNAMES.has(host) ||
    host.endsWith('.local') ||
    host.endsWith('.internal')
  ) {
    throw new Error(`SSRF: blocked reserved hostname: ${host}`);
  }
  if (net.isIP(host) && isPrivateIp(host)) {
    throw new Error(`SSRF: blocked private IP literal: ${host}`);
  }
}

async function resolveAndCheck(hostname: string): Promise<void> {
  if (net.isIP(hostname)) {
    if (isPrivateIp(hostname)) throw new Error(`SSRF: blocked private IP literal: ${hostname}`);
    return;
  }
  const host = hostname.toLowerCase();
  if (
    RESERVED_HOSTNAMES.has(host) ||
    host.endsWith('.local') ||
    host.endsWith('.internal')
  ) {
    throw new Error(`SSRF: blocked reserved hostname: ${host}`);
  }
  // Check EVERY resolved address, not just the first. `dns.lookup(host)` returns
  // a single address; a round-robin hostname with one public and one private A
  // record would pass the check on the public one and then be fetched on the
  // private one. `all: true` closes that gap.
  let addresses: { address: string }[];
  try {
    addresses = await dns.lookup(hostname, { all: true });
  } catch {
    throw new Error(`SSRF: DNS resolution failed for: ${hostname}`);
  }
  if (addresses.length === 0) {
    throw new Error(`SSRF: DNS returned no addresses for: ${hostname}`);
  }
  for (const { address } of addresses) {
    if (isPrivateIp(address)) {
      throw new Error(`SSRF: DNS resolved to private IP: ${hostname} -> ${address}`);
    }
  }
}

/**
 * Read a response body with a hard byte ceiling, streaming so an oversized
 * payload is abandoned rather than buffered.
 *
 * WHY: the caller-supplied `maxBytes` used to be enforced ONLY against the
 * `content-length` header. A server that omits it (chunked transfer-encoding is
 * enough) could stream unbounded data, and ingest.ts then called `.text()` /
 * `.json()` on it with no limit — so the cap was advisory and the parameter gave
 * false assurance. This enforces it on the actual bytes.
 */
async function readCapped(res: Response, maxBytes: number): Promise<Response> {
  if (!res.body) return res;
  const reader = res.body.getReader();
  const chunks: Uint8Array[] = [];
  let total = 0;
  try {
    for (;;) {
      const { done, value } = await reader.read();
      if (done) break;
      if (!value) continue;
      total += value.byteLength;
      if (total > maxBytes) {
        await reader.cancel().catch(() => {});
        throw new Error(`SSRF: response exceeded ${maxBytes} bytes`);
      }
      chunks.push(value);
    }
  } finally {
    reader.releaseLock?.();
  }
  const buf = new Uint8Array(total);
  let off = 0;
  for (const c of chunks) { buf.set(c, off); off += c.byteLength; }
  // Re-wrap so callers keep the normal Response API (.text()/.json()).
  return new Response(buf, {
    status: res.status,
    statusText: res.statusText,
    headers: res.headers,
  });
}

/**
 * Fetch a URL with SSRF protections:
 * - http/https only
 * - blocks private/loopback/link-local/metadata IPs (literal + DNS-resolved)
 * - manual redirect handling so each hop is re-validated (blocks redirect-to-private)
 * - timeout + response-size cap ENFORCED ON THE BYTES, not just content-length
 *
 * NEVER call global fetch() on a user-supplied or competitor URL — always use this.
 *
 * KNOWN LIMIT — DNS rebinding (accepted, documented, not fixed here).
 * `resolveAndCheck` validates the addresses it resolves, then `fetch()` resolves
 * the hostname AGAIN independently. A hostile authoritative server answering with
 * a short TTL can return a public IP to our check and a private one to the actual
 * connection (classic TOCTOU rebinding). Closing it properly means pinning the
 * validated IP into the connection — a custom undici Agent with a `lookup` hook —
 * which is a larger change than this surface warrants today.
 * Why it is acceptable HERE: the URLs are supplied by Kenneth pasting a reference
 * he chose, on a localhost-only single-user cockpit, and the fetch result is
 * stored as text rather than acted on. It would NOT be acceptable if this surface
 * ever accepts URLs from untrusted users or moves to a shared host — revisit then.
 */
export async function safeFetch(
  url: string,
  opts?: { maxBytes?: number; timeoutMs?: number }
): Promise<Response> {
  const maxBytes = opts?.maxBytes ?? MAX_BYTES;
  const timeoutMs = opts?.timeoutMs ?? TIMEOUT_MS;

  let currentUrl = url;
  let redirects = 0;

  for (;;) {
    checkUrl(currentUrl);
    await resolveAndCheck(new URL(currentUrl).hostname);

    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), timeoutMs);

    let res: Response;
    try {
      res = await fetch(currentUrl, {
        redirect: 'manual',
        signal: controller.signal,
        headers: { 'User-Agent': 'JARVIS-Studio/1.0' },
      });
    } finally {
      clearTimeout(timer);
    }

    if (res.status >= 300 && res.status < 400) {
      const location = res.headers.get('location');
      if (!location) throw new Error('SSRF: redirect with no location header');
      if (++redirects > MAX_REDIRECTS) throw new Error('SSRF: too many redirects');
      currentUrl = new URL(location, currentUrl).toString();
      continue;
    }

    // Cheap pre-check: reject an honestly-declared oversized body before reading.
    const cl = res.headers.get('content-length');
    if (cl && Number(cl) > maxBytes) {
      await res.body?.cancel().catch(() => {});
      throw new Error(`SSRF: response too large: ${cl} bytes`);
    }
    // Authoritative check: a missing or lying content-length cannot get past this.
    return readCapped(res, maxBytes);
  }
}
