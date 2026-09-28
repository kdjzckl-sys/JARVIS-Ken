---
description: Wire a third-party API, SDK, or MCP server into the stack — keys server-side, version pinned, Ultron-gated before it lands.
---

# /integrate [service]

Wire an external service into the codebase — a REST/SDK integration (Stripe, an LLM provider, RentCast, a data API) or a new MCP server in `.mcp.json`. The job is a clean, authed, server-side seam with the failure paths handled and the secret never reaching the browser. Every new integration is attack surface and a supply-chain risk, so it goes through Ultron before it lands — same gate as a deploy.

## Read

- The service's auth model and docs — how it authenticates, rate limits, error shapes, webhook signing if any. Don't integrate from memory; read the current API surface.
- Existing integrations in the repo — match the client/wrapper pattern, error handling, and where keys are read from.
- `.mcp.json` and CLAUDE.md §6 (capability routing) if this is an MCP server — the supply-chain rules live there.

## Steps

0. Inventory before writing code — "program the integration" often means provision and verify. Grep the repo for the provider (it may already be built), inventory env vars in every environment including the deployed one, read-only probe the provider for account mode and registered endpoints, and confirm the datastore objects it writes exist in the deployed DB. Report the gap list first.

1. Confirm: what the service does for the surface, which keys/scopes it needs, where the calls originate (server only, for anything secret), and the failure modes you must handle.
2. Put the credential server-side — env var, never a `NEXT_PUBLIC_*`, never a tracked file. If it's an MCP server, **pin the exact version** — never float `@latest` in anything scheduled.
3. Write a thin typed client/wrapper: one place that knows the base URL, auth header, and error shape. Validate responses at the boundary; don't trust the third party's payload shape blindly.
4. Handle the real failure paths — timeout, 429, auth expiry, malformed response. Rate-limit AI/LLM calls per user. Never let a third-party error leak a stack trace to the client.
   - In fetch-and-degrade paths, catch only remote-failure exceptions. Re-raise the caller's own defects (NameError, AttributeError, TypeError, ImportError) so a bug can't read as "no results".
5. Run a live call against a sandbox/test key and show the actual response. For an MCP server, confirm it loads and the tools enumerate.
   - For a data connector, probing the URL isn't enough. The probe checks four things: the endpoint answers, every mapped field exists in the live schema, those fields are populated, and a representative query returns rows. Ship it as a runnable contract test.
6. Hand it to Ultron — supply-chain review for any new MCP/SDK, auth/secret review for any keyed API — before it backs a production surface.
   - When adding the Nth connector in a family, diff its security controls against its siblings and report sibling gaps as findings, even when they're out of scope.

## Rules

- Secrets server-side, period. A key in the client bundle or a tracked `.env` is a breach in waiting — stop and fix it before anything else.
- Pin versions for MCP servers and SDKs; prefer official/curated sources. No floating `@latest` in scheduled dispatches.
- Ultron is mandatory, not optional, for any new MCP server or any integration touching auth/payments/secrets. This skill builds the seam; Ultron clears it to land.
- Safety gates (dry-run, publish flags) sit first in control flow — before auth, network I/O or any side effect — and get asserted in a test run with credentials blanked. A fail-safe behind an auth call can't be tested.
- Vendored third-party **data** (word lists, rule sets, weights) gets a licence gate too: read the actual LICENSE file (no licence means all rights reserved), vendor the notice with the data, and assert excluded sources never reappear. `/slop` already works this way.
- Don't reach for the browser/Computer Use when a connector or API exists — follow CLAUDE.md §6, most precise path first.
- No fabrication — show the real sandbox call, not a hypothetical one. No `git push` or deploy without go-ahead.
