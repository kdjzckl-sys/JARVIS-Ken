---
title: "AID-Guard: Stateful Authorization for Delegated Agent Effects"
type: source
created: 2026-08-24
last_updated: 2026-08-24
sources: []
raw: raw/web/2026-08-24-aid-guard-stateful-authorization-for-delegated-agent-effects.md
source_id: 2026-08-24-aid-guard-stateful-authorization-for-delegated-agent-effects
author: unknown
published: 2026-08-24
url: https://arxiv.org/abs/2608.21159
tags: [ai-safety, agentic-frameworks, authorization, tool-use, stripe, mcp, idempotency]
status: stub
---

# AID-Guard: Stateful Authorization for Delegated Agent Effects

arXiv:2608.21159v1 (cs.AI). Abstract only. Auto-clipped 2026-08-24. URL: https://arxiv.org/abs/2608.21159.

## Summary

Tool-using AI agents turn delegated tasks into real-world provider effects (charges, emails, calendar mutations, API state changes). The authorization problem is that approval typically ends at **admission** — when the request is first accepted — but the full effect lifecycle continues through commit, retry, response loss, and crash recovery. A single approved action can create two or more real-world effects if a response is lost and the agent retries.

AID-Guard introduces a **stateful authorization-to-effect closure protocol** that tracks authorization across the full lifecycle from approval to terminal result:

1. **Revalidates** the approved request and provider state at commit (not just at admission) — provider state may have changed between approval and commit
2. **Retains one reservation** under ambiguity (response loss, network fault) — does not cancel-and-resubmit, which would risk two effects
3. **Permits release or one successor only** after a terminal result or a certified "no effect" with a delivery fence

The result: for supported provider contracts, **one approval yields at most one real-world effect** across retry and recovery.

Implemented as a Python/SQLite prototype operating in a declared loopback MCP domain.

## Key claims

- **load-bearing**: "For supported provider contracts, one reservation yields at most one effect across retry and recovery." The protocol achieves authorization-to-effect binding across the full delivery lifecycle — not just at admission.
- 13 live mutations caused no unauthorized provider effects; three concurrent histories were linearizable; evidence bundles supported public verification and replay.
- 210 Stripe provider-contract trials matched predeclared outcomes.
- Across Stripe and Resend: 40 terminalize-successor schedules + 30 overlapping races + 10 crash-recovery schedules completed without duplicate effects.
- Under complete proposer compromise: 44/44 attacks blocked and 44/44 matched legitimate proposals admitted.
- Strict exact-manifest profile reduced benign utility by 35.4–43.8 percentage points; a typed frontier recovered 9–10 completions without observed unsafe effects. (The safety/utility tradeoff is quantified and real.)
- Composition study: blocked 20/20 post-admission lifecycle attacks; preserved 8/8 valid or exact-retry executions.
- Authors claim: "the first evaluated agent-authorization protocol to unify these controls in one lifecycle." (one source only — abstract)

## Relevance to JARVIS and Auctus

**Auctus client portal (immediate)**: Memory notes "Stripe Checkout (redirect NEVER marks paid)" and that Ultron has not audited payments/signing. AID-Guard's 210-trial Stripe evaluation directly addresses this surface: retry after a redirect loss is exactly the scenario where one approved checkout creates two Stripe charges. The AID-Guard protocol design (one reservation retained under ambiguity + delivery fence before successor) is directly applicable to the portal's checkout and signing flows. This is Auctus delivery checklist surface #23.

**JARVIS MCP dispatch**: JARVIS dispatches agents that make MCP tool calls to external services with retry logic. Any tool call with a real-world side effect (calendar creates, email sends, Stripe charges, Resend notifications) is subject to the effect-lifecycle problem. AID-Guard provides the lifecycle framework for bounding duplicate-effect risk without requiring provider-level idempotency keys.

## Connections

- [[jarvis]] — JARVIS MCP dispatch layer; tool calls to external services with retry logic are subject to the effect-lifecycle authorization problem
- [[auctus-systems-and-ops]] — Auctus client portal's Stripe integration is a live instance of the authorization-to-effect binding problem; Auctus delivery checklist surface #23 (effect-lifecycle authorization / retry-duplicate blocking)
- [[containment-verification]] — 4th source; AID-Guard extends the wiki's safety-stack thread to cover the effect-lifecycle layer (admission → commit → retry → recovery); prior three sources address action-boundary formal proof, NL rule compilation, and dynamic runtime shielding — none address the delivery/retry layer
- [[stateful-authorization-effects]] — founding source for this concept
