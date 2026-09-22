---
title: "Runtime Authorization for Resources Acquired by AI Agents"
type: source
created: 2026-09-21
last_updated: 2026-09-21
source_id: 2026-09-21-runtime-authorization-for-resources-acquired-by-ai-agents
raw: raw/web/2026-09-21-runtime-authorization-for-resources-acquired-by-ai-agents.md
author: unknown
published: 2026-09
url: https://arxiv.org/abs/2609.14744
sources: []
tags: [ai-safety, agentic-frameworks, authorization, mcp, oauth, provenance, runtime-security]
status: stub
---

# Runtime Authorization for Resources Acquired by AI Agents

arXiv:2609.14744v2 (cs.AI). Paper #147 in the JARVIS multi-agent cluster. Abstract only.

## Summary

AI agents acquire resources during task execution — compute instances, OAuth credentials, third-party accounts, external services, and subordinate agents. Existing authorization checks (payment, budget, OAuth, mandate, fulfillment) validate the *transaction* that produces a resource. They do not decide whether the returned resource may become *usable authority* in the agent's execution context. This gap between transaction fulfillment and capability activation is the **post-fulfillment activation gap**.

The paper presents a provenance-bounded runtime authorization architecture that closes this gap across five resource classes and three acquisition modes (tool-mediated creation, inter-agent delegation, agentic commerce). The architecture quarantines acquired outputs, resolves their actual capabilities from authenticated provider evidence through a versioned resolver, and activates them only through a current **activation transaction** that checks a resolved manifest, provenance, epochs, and a downward-closed relational envelope over a typed resource-capability hypergraph.

## Key claims

- **`load-bearing`** "Payment, budget, OAuth, mandate, and fulfillment checks can validate transaction conditions without deciding whether a returned resource may become usable authority. This post-fulfillment activation gap spans tool-mediated creation, inter-agent delegation, and agentic commerce." — the core failure-mode identification; prior authorization literature addresses admission, not activation.
- Architecture: four-stage pipeline — (1) quarantine acquired outputs, (2) resolve capabilities from authenticated provider evidence via versioned resolver, (3) check activation transaction (manifest + provenance + epochs + downward-closed relational envelope), (4) activate with single-use effect permits that are revalidated and consumed at effect linearization.
- Typed resource-capability hypergraph with downward-closed relational envelope preserves correlated identity, effect, data, delegation, and graph-wide limits — non-amplification is a structural property of the graph, not a policy check.
- Proves eight safety properties: quarantine, backing, non-amplification, split non-evasion, crash/retry, refunds, epochs, effect confinement.

## Empirical results

- Reference semantics (five resource classes): 20/20 benign traces accepted, 40/40 registered unsafe traces rejected, over 810 events; independent checker agreed on 60 base + 40 refinement traces and rejected 89/89 tamper tests.
- Frozen Codex and Gemini MCP client components: 54/54 deterministic local stdio calls completed.
- 18-case staged MCP-to-Docker composition: both benign paths completed; 0/16 unsafe paths added an unauthorized Docker start request.
- 5-source audit: 1,248 field pairs across 32 units; no unit alone supplied a complete activation profile — provenance fragmentation is structural, not incidental.

## Position in the safety stack

This paper adds the tenth layer to the safety stack documented in [[containment-verification]]. The failure mode is distinct from all nine prior layers: a resource acquisition that is legitimate at the transaction level can still introduce capability above the agent's mandate at the activation level.

| Failure mode | Prior nine layers |
|---|---|
| Model acts outside typed action boundary | Containment verification (paper #18) |
| Safety rules not formalized | NL spec compilation (paper #57) |
| Safety spec goes stale at runtime | Dynamic shielding (paper #87) |
| Retry produces duplicate real-world effect | Effect-lifecycle binding / AID-Guard (paper #92) |
| Instructions leak across trust domains | Persona-execution separation (paper #108) |
| LLM proposal is stale/infeasible/conflicting | Admission gating / ATP (paper #119) |
| Cross-boundary isolation loss | Isolation taxonomy (paper #124) |
| Irreversible GUI action not screened | Pre-execution prevention / SeerGuard (paper #125) |
| Individually-correct agents produce joint oscillation | Resource arbitration / AURA (paper #145) |

The post-fulfillment activation gap (this paper, #147) is distinct from AID-Guard (paper #92): AID-Guard addresses the *delivery* lifecycle — preventing one approval from producing two effects via retry/crash. This paper addresses the *acquisition* lifecycle — preventing a legitimately acquired resource from becoming unauthorized authority. The two are orthogonal; both are needed. See [[stateful-authorization-effects]].

## JARVIS and Auctus relevance

**JARVIS MCP layer**: JARVIS dispatches 20+ MCP servers. Each server call that returns a resource — a Google Calendar event ID, a Gmail draft ID, an OAuth refresh token, a playwright browser handle — is subject to the activation gap. The current architecture performs no activation-transaction check; it trusts the tool response directly.

**JARVIS inter-agent delegation**: When chairman dispatches to a sub-agent (Mercedes, Aston, stark, etc.), the sub-agent itself is a "resource" acquired via inter-agent delegation. The paper's activation model applies: the sub-agent's return value carries capabilities that should be bounded by the original task mandate, not the sub-agent's full capability envelope.

**Auctus multi-agent deliverables**: Any Auctus client build that provisions compute, API keys, OAuth tokens, or sub-services during a task is subject to the acquisition gap. The activation-transaction pattern (quarantine → resolve → check envelope → activate) is the architectural template for closing it. Auctus delivery surface #73.

**MCP-to-Docker test**: The 16/16 unsafe-path block in the MCP-to-Docker composition test is directly relevant to JARVIS's playwright MCP — any tool call that can spin up or configure an execution environment (playwright browser, headless instance) has a MCP-to-container surface in scope.

## Connections

- [[jarvis]] — MCP tool calls returning resources; inter-agent delegation surface; playwright MCP execution-environment surface
- [[auctus-systems-and-ops]] — OAuth credential acquisition during Auctus agent fulfillment; agentic commerce surfaces; delivery checklist surface #73
- [[post-fulfillment-activation-gap]] — founding source for this concept
- [[containment-verification]] — 10th source; adds resource-acquisition authorization layer to the safety stack
- [[stateful-authorization-effects]] — adjacent but orthogonal: AID-Guard covers delivery-lifecycle idempotency; this paper covers acquisition-lifecycle authorization
- [[mcp-agent-evaluation]] — MCP execution surface; MCP-to-Docker composition test is a direct evaluation of the architecture
