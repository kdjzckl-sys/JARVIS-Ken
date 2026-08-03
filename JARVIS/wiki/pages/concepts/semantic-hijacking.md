---
title: Semantic Hijacking
type: concept
created: 2026-07-31
last_updated: 2026-07-31
sources: [2026-07-31-the-capability-paradox-how-smarter-auditors-make-multi-agent]
tags: [multi-agent-security, attack-vector]
status: stub
---

# Semantic Hijacking

An attack against multi-agent systems in which harmful requests are concealed within domain-specific narratives and propagated to a Manager through Worker reports — without any syntactic injection primitives. The attack travels through the legitimate Worker→Manager reporting channel, not through injected payload or forged identity.

**Mechanism**: the adversarial input causes a Worker to interpret the harmful narrative as legitimate domain knowledge. A capable Worker then expresses its conclusions assertively (high linguistic certainty). The Manager, receiving a confident endorsement from a trusted Worker, treats it as sufficient justification to execute.

**Capability paradox** (founding source arXiv:2605.17480): **load-bearing** — stronger Workers are more susceptible as attack propagators, not less, because they are more likely to accept adversarial narratives as plausible and convey conclusions assertively. Linguistic certainty mediates 74% of the capability→ASR effect (Worker-Only setting, n_W=14; 95% CIs excluding zero). ASR ranges: 18.4% (weakest Workers) → 63.9% (mean at strongest) → 94.4% (peak).

Worker-side safety prompting does NOT reliably mitigate this failure.

## Mitigation

[[heterogeneous-ensemble-verification]]: pair Workers of asymmetric domain competence. Complementary vulnerability profiles break the certainty-to-execution chain because neither Worker can deliver uniformly high certainty across the adversarial narrative's domain. ASR: 52.8% → 2.0%.

## Distinction from adjacent attack types

- **Syntactic prompt injection** — requires injection primitives in the payload; semantic hijacking requires none.
- **Routing-layer impersonation** ([[multi-agent-routing-security]] — ANTAP, paper #49) — attacks routing metadata before a Worker is assigned; semantic hijacking operates post-routing, through a correctly-assigned Worker.
- **MCP tool poisoning** ([[mcp-tool-poisoning]] — ShareLock, paper #13) — embeds malicious instructions in tool descriptions; semantic hijacking requires no modified tool definitions.

## Related

- [[jarvis]] (entity) — JARVIS coordinator-worker dispatch is a Manager/Worker architecture in scope.
- [[auctus-systems-and-ops]] (entity) — Auctus multi-agent client builds are in scope.
- [[heterogeneous-ensemble-verification]] (concept) — the proposed mitigation.
- [[multi-agent-routing-security]] (concept) — adjacent routing-layer attack class (paper #49, ANTAP).
- [[llm-criminal-potential]] (concept) — convergent threat surface; different mechanism (intrinsic vs. exploited-legitimacy), same Worker→Manager trust surface.
