---
title: Post-Fulfillment Activation Gap
type: concept
created: 2026-09-21
last_updated: 2026-09-21
sources: [2026-09-21-runtime-authorization-for-resources-acquired-by-ai-agents]
tags: [ai-safety, agentic-frameworks, authorization, mcp, oauth, runtime-security, provenance]
status: stub
---

# Post-Fulfillment Activation Gap

The **post-fulfillment activation gap** is a named failure mode in agentic AI systems. Founding source: arXiv:2609.14744v2 (paper #147 in JARVIS multi-agent cluster).

## The gap

When an AI agent acquires a resource — compute instance, OAuth credential, third-party account, external service, subordinate agent — the acquisition typically passes through authorization checks that validate the *transaction*: payment succeeds, OAuth grant is issued, mandate scope is confirmed, fulfillment completes. These checks answer "was the acquisition legitimate?" They do not answer "what capabilities does the returned resource carry, and are those capabilities within the agent's mandate?"

The gap is between the transaction boundary (the resource was legitimately acquired) and the activation boundary (the resource actually executes within the agent's authority scope).

A resource can pass every acquisition-level check and still carry capabilities above what the original task mandate permits. This is the activation gap.

## Why existing checks miss it

Standard authorization models treat fulfillment as the final gate. After OAuth issues a token, after payment succeeds, after a sub-agent is provisioned — the resource is "authorized." No existing check in standard OAuth, payment, mandate, or fulfillment workflows inspects:
- what capabilities the returned resource carries (resolved from provider-authenticated evidence)
- whether those capabilities fit within a downward-closed relational envelope over the agent's current mandate
- whether the resource's provenance is authenticated end-to-end or susceptible to interstitial substitution

## The architecture that closes it

Provenance-bounded runtime authorization (arXiv:2609.14744) closes the gap with a four-stage pipeline:

1. **Quarantine** — acquired outputs are held in a quarantine zone, not activated in the agent's execution context
2. **Resolve** — capabilities are resolved from authenticated provider evidence through a versioned resolver (not inferred from the acquisition transaction itself)
3. **Activation transaction check** — checks the resolved manifest, provenance, epochs, and a downward-closed relational envelope over a typed resource-capability hypergraph; the envelope preserves correlated identity, effect, data, delegation, and graph-wide limits
4. **Activation with single-use permits** — effect permits are revalidated and consumed at effect linearization; non-amplification is a structural property of the graph, not a policy check

Eight safety properties proved: quarantine, backing, non-amplification, split non-evasion, crash/retry, refunds, epochs, effect confinement.

## Distinction from adjacent concepts

**[[stateful-authorization-effects]] (AID-Guard)**: AID-Guard addresses the *delivery* lifecycle — when an approved action's response is lost mid-flight and the agent retries, one approval must not produce two effects. The post-fulfillment activation gap addresses the *acquisition* lifecycle — when a resource is acquired, it must not activate with capabilities above mandate. The two failure modes are orthogonal and both can occur simultaneously. An agent can have perfect delivery idempotency (AID-Guard) while having no activation-gap protection (this concept), and vice versa.

**[[agentic-transaction-processing]] (ATP/Mnemosyne)**: ATP gates LLM-generated proposals against an executable constraint set before the framework boundary. It operates on proposals before acquisition. The activation gap occurs after acquisition — after the proposal has already succeeded and a resource has been returned. ATP and activation-gap authorization are complementary sequential layers.

**[[containment-verification]]**: Containment verification proves, for a fixed specification, that the framework boundary enforces safety for all model action values. The activation gap is a failure mode that occurs at the acquisition-return step, outside the typed action boundary that containment verification proves. Both layers are needed — containment verification cannot catch a legitimately acquired resource carrying excessive capabilities if that resource type is within the typed action space.

## Position in the safety stack

Tenth layer in the safety stack documented in [[containment-verification]]. The nine prior layers all quantify over agent *behavior* — what the agent does with resources it already has. The post-fulfillment activation gap is the first layer that quantifies over resource *acquisition* — what capabilities resources carry when they enter the agent's authority scope.

## Application pattern for JARVIS and Auctus

**JARVIS MCP**: Every MCP server response that returns a resource handle (browser session, OAuth token, calendar event ID, draft message ID) is subject to the activation gap. The current JARVIS architecture performs no activation-transaction check on MCP returns.

**JARVIS inter-agent delegation**: Sub-agents returned from chairman dispatch are themselves acquired resources. Their return values should be bounded by the delegation mandate's downward-closed envelope.

**Auctus deliverables**: Any Auctus client workflow that acquires OAuth tokens, provisions compute, or delegates to external services during fulfillment has an activation-gap surface. The activation-transaction pattern is the design template for closing it.

## Connections

- [[jarvis]] — JARVIS MCP dispatch layer; inter-agent delegation; playwright MCP execution-environment surface
- [[auctus-systems-and-ops]] — OAuth credential acquisition in Auctus agent workflows; delivery checklist surface #73
- [[containment-verification]] — 10th source; the safety stack hub; activation gap is the new layer above the nine prior layers
- [[stateful-authorization-effects]] — adjacent but orthogonal (delivery-lifecycle idempotency vs. acquisition-lifecycle authorization)
- [[agentic-transaction-processing]] — preceding layer (proposal gating before acquisition); activation gap is the layer after acquisition succeeds
- [[mcp-agent-evaluation]] — MCP execution surface where the gap is most visible in JARVIS context
