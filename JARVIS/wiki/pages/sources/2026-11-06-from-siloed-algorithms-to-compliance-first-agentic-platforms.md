---
title: "From Siloed Algorithms to Compliance-First Agentic Platforms: A Multi-Layered Architecture for Hospital AI Systems"
type: source
created: 2026-11-06
last_updated: 2026-11-06
source_id: 2026-11-06-from-siloed-algorithms-to-compliance-first-agentic-platforms
raw: raw/web/2026-11-06-from-siloed-algorithms-to-compliance-first-agentic-platforms.md
author: unknown
published: unknown
url: https://arxiv.org/abs/2608.06112
sources: []
tags: [healthcare-ai, hospital-ai, agentic-platform, compliance, governance, multi-agent, federated-learning]
status: stub
---

# From Siloed Algorithms to Compliance-First Agentic Platforms: A Multi-Layered Architecture for Hospital AI Systems

arXiv:2608.06112v2 (cs.AI). Auto-clipped 2026-11-06. Abstract only — no full text available. D125 in [[agentic-evaluation]]. Auctus delivery surface #138. Paper #213 in JARVIS cluster.

## Summary

Proposes a hospital-specific, compliance-first agentic AI architecture to replace isolated point solutions locked inside departmental silos with an integrated multi-layered platform. Three extension layers beyond existing hospital AI platform models: (1) an **Agent Orchestration Layer** for multi-agent workflows across clinical, operational, and financial domains; (2) a **Compliance and Policy Layer** centralizing policy-as-code for HIPAA, GDPR, the EU AI Act, DISHA Act (India), DPDP Act (India), and ISO/IEC security and safety standards; and (3) a **Privacy-Preserving Data Fabric** plugging federated learning, differential privacy, and secure enclaves into real-world Hospital Information Management System (HIMS) flows.

Demonstrated via a synthetic but structurally realistic hospital dataset with an open, ready-to-deploy prototype implementation. End-to-end orchestration of triage risk prediction, workflow optimization, and compliance logging. Reports substantial simulated reductions in task turnaround times and manual documentation effort while maintaining policy-guarded data access. Architecture supports on-premise, hybrid, and cloud-native deployment.

## Key claims

- **load-bearing** "70-80% of healthcare AI pilots fail to scale, largely due to governance gaps, fragmented data, and missing integration blueprints" (uncited in source) — the motivation framing for a compliance-first architecture over ad hoc tools.
- Three-layer extension to existing hospital AI platform models: Agent Orchestration, Compliance/Policy, Privacy-Preserving Data Fabric — interoperable across departmental silos.
- Policy-as-code centralizes HIPAA, GDPR, EU AI Act, DISHA Act, DPDP Act, ISO/IEC compliance into a single enforcement layer rather than distributing compliance across individual AI deployments.
- Results are simulated, not from live production deployment; no specific numerical outcomes in abstract.

## Quotes

> "Despite explosive growth of AI in healthcare market and accelerating investment, an estimated 70-80% of healthcare AI pilots fail to scale, largely due to governance gaps, fragmented data, and missing integration blueprints."

> "The resulting architecture offers hospital leaders a pragmatic blueprint to move from ad hoc tools to a governed, globally compliant, ROI-focused AI platform that can be tailored to on-premise, hybrid and cloud-native deployments."

## Connections

- [[auctus-systems-and-ops]] — entity; Auctus delivery surface #138; healthcare is a live Auctus vertical; the three-layer compliance-first pattern (Orchestration, Policy, Data Fabric) is a blueprint reference for enterprise hospital AI builds.
- [[hospital-ai-governance-architecture]] — founding source for this concept stub.
- [[healthcare-front-office]] — concept; this paper extends the healthcare domain into enterprise hospital systems, beyond the existing wiki focus on independent physician practices and FQHCs; the 70-80% pilot failure rate is relevant context for Auctus's wedge-by-vertical strategy.
- [[agentic-evaluation]] — D125; simulated performance metrics in clinical workflows (task turnaround, documentation effort) are the evaluation surface; abstract-only, no numerical results available.
- [[multi-agent-llm-privacy]] — the Privacy-Preserving Data Fabric (federated learning, differential privacy, secure enclaves) addresses the HIPAA-sensitive data class that the multi-agent privacy surfaces also expose; complements the existing three-surface model at the data-access layer.
- [[dual-helix-governance]] — governance-layer parallel; dual-helix addresses runtime behavioral enforcement; this paper adds policy-as-code compliance enforcement as a distinct layer above it — complementary, not competing.
