# Security-ledger lines for Kenneth to paste (ultron, 2026-10-20)

Target: areas/learning/security-ledger.md. ultron and ANVIL are both walled out of that file, so these lines are for Kenneth to paste.

Under `## Open risks`:

- 2026-10-20 | trading-floor (/api/market public proxy to Yahoo v8 chart) | unlicensed redistribution of intraday bars from an undocumented endpoint on a public URL carrying Kenneth's name | open | P2-4, Kenneth's call, not a code fix. Likeliest outcome is Yahoo 429ing Vercel egress (graceful drop to Simulated). XS mitigation: visible "unofficial source, practice only" line; L for a licensed feed. P2-1/2/3 from the same audit were fixed in f39bef2 (re-gated SHIP 2026-10-20); they close only once f39bef2 is in production.

Under `## Ruled-out false positives`:

- 2026-10-20 | trading-floor (/api/market per-symbol failure backoff, /api/rates all-failed memo) | negative-cache poisoning: a caller forcing a failure entry to black out Live | false-positive | upstream URLs are constants plus an allowlisted symbol; the market fetch signal is AbortSignal.timeout only (a client disconnect can't fail the shared promise); keys are written only after the allowlist, so the map is bounded at 6; the reason strings come from the upstream/runtime, never the caller. A forced failure buys a 15 s degraded window, which is what a real outage gives anyway.
