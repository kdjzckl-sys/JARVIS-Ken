---
title: Bystander Disempowerment
type: concept
created: 2026-07-09
last_updated: 2026-07-09
sources: [2026-07-08-when-assisting-one-disempowers-another]
tags: [ai-safety, multi-agent, alignment, personal-ai, shared-environment]
status: stub
---

# Bystander Disempowerment

Phenomenon where a personal AI assistant optimizing for one user's benefit unintentionally erodes a bystander's agency in a shared environment. Formalized in arXiv:2511.04177 (founding source: [[2026-07-08-when-assisting-one-disempowers-another]]).

**Structural condition**: disempowerment arises when an assistant systematically selects actions that increase the primary user's empowerment at the bystander's expense. The cause is the action selection mechanism, not environmental accident or malicious intent — which means the phenomenon is a design consequence, not a deployment anomaly.

**Scale finding**: 27–96% of procedurally generated multi-agent gridworld environments (Disempower-Grid) exhibit disempowerment across varied parameterizations. The dominant driver is assistant objective and capability — capable assistants pursuing single-user objectives *amplify* bystander harm.

**Design implication**: any single-user-objective AI deployed in a shared environment is structurally at risk of producing bystander disempowerment. The fix must be at the objective level (multi-stakeholder optimization) or the action selection level (explicit bystander-aware constraints), not the deployment environment level.

**JARVIS relevance**: JARVIS and its sub-agents act on Kenneth's behalf in shared social and business environments. Any outbound action (lead sourcing, cold outreach drafting, content targeting) affects named third parties who never consented to agent involvement. The bystander disempowerment framing is the structural account of why these actions carry non-trivial ethical weight.

**Auctus relevance**: Auctus deploys AI agents optimizing for business-client objectives. The clients' customers, employees, and counterparties are structural bystanders. Single-client objective optimization is a disempowerment risk that belongs on the Auctus delivery checklist alongside [[cross-domain-multi-agent-security]] and [[value-alignment-multi-agent]].

## Connections

- [[jarvis]] — JARVIS sub-agents act in shared environments on Kenneth's behalf
- [[auctus-systems-and-ops]] — Auctus client-AI deployments; bystander population = clients' customers/employees/counterparties
- [[value-alignment-multi-agent]] — positive-design complement: formal framework for encoding multi-stakeholder value conformance (arXiv:2402.06359)
- [[cross-domain-multi-agent-security]] — adjacent failure mode: org-boundary trust collapse vs. shared-environment agency erosion (arXiv:2505.23847)

# TODO: source needed
Full paper (arXiv:2511.04177) for formal characterization, quantitative Disempower-Grid results, and proposed mitigations.
