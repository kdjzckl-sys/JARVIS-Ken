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

1. Confirm: what the service does for the surface, which keys/scopes it needs, where the calls originate (server only, for anything secret), and the failure modes you must handle.
2. Put the credential server-side — env var, never a `NEXT_PUBLIC_*`, never a tracked file. If it's an MCP server, **pin the exact version** — never float `@latest` in anything scheduled.
3. Write a thin typed client/wrapper: one place that knows the base URL, auth header, and error shape. Validate responses at the boundary; don't trust the third party's payload shape blindly.
4. Handle the real failure paths — timeout, 429, auth expiry, malformed response. Rate-limit AI/LLM calls per user. Never let a third-party error leak a stack trace to the client.
5. Run a live call against a sandbox/test key and show the actual response. For an MCP server, confirm it loads and the tools enumerate.
6. Hand it to Ultron — supply-chain review for any new MCP/SDK, auth/secret review for any keyed API — before it backs a production surface.

## Rules

- Secrets server-side, period. A key in the client bundle or a tracked `.env` is a breach in waiting — stop and fix it before anything else.
- Pin versions for MCP servers and SDKs; prefer official/curated sources. No floating `@latest` in scheduled dispatches.
- Ultron is mandatory, not optional, for any new MCP server or any integration touching auth/payments/secrets. This skill builds the seam; Ultron clears it to land.
- Don't reach for the browser/Computer Use when a connector or API exists — follow CLAUDE.md §6, most precise path first.
- No fabrication — show the real sandbox call, not a hypothetical one. No `git push` or deploy without go-ahead.
