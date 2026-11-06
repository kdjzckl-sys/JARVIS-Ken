# Muse bridge v3 — Phase 1 research (ANVIL, 2026-11-06)

Brief: `inbox/routed/2026-11-06-muse-bridge-v3.md` §Process. Decision: `decisions/2026-11-06-muse-mcp-ratified.md`.
Rule: every answer is from a primary source (official docs, RFC, spec, source code) or marked **UNKNOWN** with how to find out.
Secondary sources are labelled `(secondary)`. No code changes in this phase.

**State at the start of Phase 1.** Fixes 1 and 2 (search oracle; socket timeout + connection cap + capped pre-auth audit) had already
landed in `server.py` before Kenneth's research-first instruction reached ANVIL: 42/42 tests, 9/9 mutants caught on temp copies. They are
treated as Phase 2 drafts under review. Q5 and Q6 below check them, and anything the research contradicts is reverted. Fix 3 is untouched.

Status per question: PENDING / ANSWERED / PARTIAL (what is still UNKNOWN is listed).

## Summary — does the research change the design or contradict the decision?
PENDING (written last).

## Q1. Muse connectors: transport, auth header, redirects, timeouts, retries
PENDING

## Q2. Meta's terms (primary): training on / retention of connector-fetched data; the opt-out
PENDING

## Q3. Tailscale Funnel: ports, TLS, auth, limits, node-key expiry, one-path restriction
PENDING

## Q4. Approval bound to the item: dynamic linking, OCRA, WebAuthn; what works with Kenneth's authenticator
PENDING

## Q5. Search without an oracle
PENDING

## Q6. Python stdlib HTTP hardening
PENDING

## Q7. Relayed-text injection: fencing, spotlighting/datamarking, and mail_sanitizer
PENDING

## Q8. Draft landing: headless Gmail draft path; where a proposal document lands per OS
PENDING

## Q9. Handoff without opening seats: route.py exit codes, the queued-brief path
PENDING
