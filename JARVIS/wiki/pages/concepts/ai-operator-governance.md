---
title: AI Operator Governance
type: concept
created: 2026-10-08
last_updated: 2026-10-08
sources: [2026-10-08-a-case-study-in-assuring-ai-written-software]
tags: [ai-safety, governance, operators, production-systems, human-control]
status: stub
---

# AI Operator Governance

The challenge of governing AI-built production systems when the operator lacks formal software-engineering training. Founding source: arXiv:2610.08651 (abstract only — production healthcare case study; paper #157 in JARVIS cluster).

## Core finding

Exhaustive code review fails as a sole control when AI agents produce more code than humans can meaningfully inspect. As the system grows into a meta-agent architecture (agents writing code supervised by reviewing agents), the supervising layer itself becomes a source of failure — not just the agent being supervised.

**Objective-coherence requirement**: human control depends on keeping the intended outcome, the evidence used to judge it, the agents' permissions, and the final human decision all tied to the **same underlying objective**. When any of these four elements is misaligned with the others, human control degrades even when all individual agents appear functional.

## Production failure modes documented (arXiv:2610.08651)

1. **Proxy monitoring failure** — monitors track a proxy metric (agent running, no errors) rather than whether the system achieves the intended outcome
2. **Silent audit failure** — audits fail to catch problems without signaling failure; missing checks disappear from reported results, making audit results appear clean when they are incomplete
3. **Automated repair disruption** — repair agents resolve the monitored metric but not the underlying objective, causing operational disruption rather than preventing it

## Implications for JARVIS and Auctus

For [[jarvis]]: JARVIS is exactly this pattern — Kenneth is the non-SE-trained operator; stark writes code; ultron reviews it; CLAUDE.md carries project rules as lessons. The objective-coherence test applies directly: Kenneth's oversight depends on whether the routing policy, agent permissions, and monitoring surfaces all point at the same outcome, not at local proxies.

For [[auctus-systems-and-ops]]: any Auctus deliverable that deploys a code-writing agent to a non-technical client-operator is subject to these governance failure modes. The objective-coherence check should be an explicit gate in the predeploy checklist for any such build.

## Connections

- [[containment-verification]] — the safety stack addresses many of the proximate failure modes; objective coherence is the meta-principle that makes the stack work as a system rather than isolated layers
- [[eval-safety-gap]] — proxy monitoring is a direct instance of proxy-target divergence; the monitoring layer's proxy-target split is the same structural failure the EvalSafetyGap framework formalizes
- [[auctus-systems-and-ops]] — entity hub; predeploy checklist gate for non-technical-operator builds
- [[jarvis]] — entity hub; direct architectural relevance (Kenneth is the non-SE-trained operator of a meta-agent system)
- [[healthcare-front-office]] — domain context of the founding case study
