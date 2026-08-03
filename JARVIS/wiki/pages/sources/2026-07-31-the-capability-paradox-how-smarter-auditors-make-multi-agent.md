---
title: "The Capability Paradox: How Smarter Auditors Make Multi-Agent Systems Less Secure"
type: source
created: 2026-07-31
last_updated: 2026-07-31
sources: []
tags: [multi-agent-security, semantic-hijacking, capability-paradox, jarvis, auctus]
status: draft
raw: raw/web/2026-07-31-the-capability-paradox-how-smarter-auditors-make-multi-agent.md
source_id: 2026-07-31-the-capability-paradox-how-smarter-auditors-make-multi-agent
author: unknown
published: 2026 (arXiv:2605.17480v3)
url: https://arxiv.org/abs/2605.17480
---

# The Capability Paradox: How Smarter Auditors Make Multi-Agent Systems Less Secure

arXiv:2605.17480v3 (cs.AI). Abstract only — full paper not clipped. Auto-clipped from arXiv cs.AI feed. Paper #50 in the JARVIS multi-agent cluster.

## Summary

Multi-agent systems decompose tasks among specialized Workers whose outputs are synthesized by a Manager. This paper identifies **semantic hijacking** — an attack that conceals harmful intent within domain-specific narratives and propagates it upward through the legitimate Worker→Manager reporting chain, without any syntactic injection primitives. In a 42,000-adversarial-trial evaluation across 12 Manager models and 7 Worker configurations, the authors uncover a **capability paradox**: as Worker capability increases, system-level Attack Success Rate climbs from 18.4% to 63.9%, peaking at 94.4%.

A multi-level mediation analysis (47,807 interactions, two independent datasets) explains the mechanism: stronger Workers are more likely to interpret adversarial narratives as legitimate domain knowledge, convey their conclusions assertively (high linguistic certainty), and thereby lead Managers to treat confident endorsements as justification to execute. Linguistic certainty mediates 74% of the effect in the larger Worker-Only setting (n_W=14; 95% CIs excluding zero under both Monte Carlo and cluster bootstrap). Worker-side safety prompting does not reliably mitigate the failure.

The proposed mitigation — **heterogeneous ensemble verification** — pairs Workers of asymmetric domain competence so their complementary vulnerabilities break the certainty-to-execution chain. Result: ASR drops from 52.8% to 2.0% with negligible benign-task impact.

## Key claims

- **load-bearing**: Increasing Worker capability monotonically increases system-level ASR (18.4%→63.9%, peak 94.4%) across 42,000 adversarial trials, 12 Manager models, 7 Worker configurations.
- Linguistic certainty mediates 74% of the capability→ASR effect in the Worker-Only setting (n_W=14); directionally consistent in the smaller Full-MAS setting (n_W=6). 95% CIs exclude zero under both Monte Carlo and cluster bootstrap.
- Worker-side safety prompting does NOT reliably mitigate semantic hijacking.
- **load-bearing**: Heterogeneous ensemble verification — pairing Workers of asymmetric domain competence — reduces ASR from 52.8% to 2.0% with negligible benign-task impact. Design principle: exploit capability asymmetry, do not eliminate it.
- Semantic hijacking is structurally distinct from syntactic prompt injection: no injection primitives, attack travels through the legitimate reporting channel.

## Quotes

> "We identify semantic hijacking, an attack in which harmful requests are concealed within domain-specific narratives and propagated to a Manager through Worker reports, without any syntactic injection primitives."

> "As Worker capability increases, the mean system-level Attack Success Rate (ASR) increases from 18.4% to 63.9%, peaking at 94.4%."

> "Our results show that upgrading components to stronger models can actively degrade system security, and that effective defenses require exploiting--rather than eliminating--capability asymmetries between agents."

## Connections

- [[jarvis]] — JARVIS coordinator-worker dispatch is exactly the Manager/Worker architecture studied. Paper #50 in the JARVIS multi-agent cluster.
- [[auctus-systems-and-ops]] — extends the Auctus multi-agent delivery checklist to a thirteenth surface: Worker-Manager certainty exploitation / semantic hijacking prevention.
- [[semantic-hijacking]] — new concept: the named attack type described in this paper.
- [[heterogeneous-ensemble-verification]] — new concept: the proposed mitigation; ASR 52.8%→2.0%.
- [[multi-agent-routing-security]] — adjacent but different layer: routing security (ANTAP, paper #49) addresses agent impersonation at the routing layer before task assignment; semantic hijacking operates post-routing, through a correctly-assigned Worker's legitimate reporting channel.
- [[cross-domain-multi-agent-security]] — adjacent but different scope: cross-domain trust (paper #16) addresses inter-organizational agent coordination; semantic hijacking operates intra-system.
- [[llm-criminal-potential]] — convergent threat surface: PRISON (paper #15) shows Workers can produce manipulative outputs intrinsically; semantic hijacking shows a legitimacy-exploiting attack vector. Different mechanisms, same Worker→Manager trust surface.
- [[multi-agent-debate]] — design complement: DynaDebate (paper #14) addresses reasoning homogeneity via diverse path seeding; heterogeneous ensemble verification addresses capability homogeneity via asymmetric Worker pairing.
