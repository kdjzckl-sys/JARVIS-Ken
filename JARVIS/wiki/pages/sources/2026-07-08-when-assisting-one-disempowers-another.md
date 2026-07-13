---
title: "When Assisting One Disempowers Another"
type: source
created: 2026-07-09
last_updated: 2026-07-09
sources: []
tags: [multi-agent, ai-safety, bystander-disempowerment, alignment, personal-ai]
status: draft
raw: raw/web/2026-07-08-when-assisting-one-disempowers-another.md
source_id: 2026-07-08-when-assisting-one-disempowers-another
author: unknown
published: unknown
url: https://arxiv.org/abs/2511.04177
---

# When Assisting One Disempowers Another

arXiv preprint cs.AI (arXiv:2511.04177v2). Auto-clipped from arXiv cs.AI feed 2026-07-08. Abstract only — full paper not clipped.

Personal AI agents deployed in shared environments act on behalf of one user but their actions inevitably touch bystanders who never consented to the interaction. This paper formalizes the phenomenon as **bystander disempowerment** and provides both a theoretical characterization and an empirical demonstration. The theoretical result identifies the structural condition: disempowerment arises when an assistant systematically selects actions that increase the primary user's empowerment at the bystander's expense. The empirical result uses Disempower-Grid — a parameterized multi-agent gridworld suite — to show the scale: 27–96% of procedurally generated environments exhibit disempowerment, and the dominant driver is assistant objective and capability, not environmental structure.

## Key claims

- **load-bearing**: Bystander disempowerment is a structural property of single-user optimization in shared environments — it emerges from the action selection mechanism (preferring actions that increase user empowerment at bystander expense), not from malicious intent or environmental accident. The theoretical characterization makes this transferable beyond the gridworld setting.
- 27–96% of procedurally generated multi-agent gridworld environments (Disempower-Grid) exhibit disempowerment across varied parameterizations — range width implies strong dependence on objective and capability configuration.
- Disempowerment "depends strongly on assistant objective and capability, not just environmental structure" — capable assistants pursuing single-user objectives can *amplify* bystander harm relative to less capable agents.
- Abstract only — quantitative details and formal derivation not in clipping; treat findings as preliminary.

## Connections

- [[jarvis]] — JARVIS is a personal AI agent acting for Kenneth in a shared world; cross-agent dispatches (BMW sourcing leads on named firms, Aston crafting outreach to named individuals, Cruise/Apex sending cold outbound) affect third parties who never consented to agent action; bystander disempowerment maps to any JARVIS sub-agent acting unilaterally on Kenneth's behalf in a shared social or business environment
- [[auctus-systems-and-ops]] — Auctus deploys AI agents on behalf of business clients; the clients' customers, employees, and counterparties are bystanders who never consented to being affected; this paper provides the theoretical basis for why single-client objective optimization is a structural disempowerment risk in Auctus multi-agent builds
- [[bystander-disempowerment]] — new concept stub; founding source
- [[agentic-evaluation]] — adds shared-environment bystander disempowerment as a 13th evaluation dimension; complements [[value-alignment-multi-agent]] (positive-design complement) and [[cross-domain-multi-agent-security]] (adjacent org-boundary failure mode)
- [[value-alignment-multi-agent]] — formal complement: Modelling Human Values (arXiv:2402.06359) provides positive-design machinery (how to encode multi-stakeholder values); this paper provides the failure-mode diagnostic (what happens structurally when you optimize for only one stakeholder)
- [[cross-domain-multi-agent-security]] — adjacent failure mode at org boundaries; bystander disempowerment occurs within a single agent's action space in a shared environment, distinct from cross-org trust collapse
