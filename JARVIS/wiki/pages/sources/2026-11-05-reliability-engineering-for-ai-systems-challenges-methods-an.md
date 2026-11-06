---
title: "Reliability Engineering for AI Systems: Challenges, Methods, and Directions"
type: source
created: 2026-11-05
last_updated: 2026-11-05
sources: []
raw: raw/web/2026-11-05-reliability-engineering-for-ai-systems-challenges-methods-an.md
source_id: 2026-11-05-reliability-engineering-for-ai-systems-challenges-methods-an
author: unknown
published: unknown
url: https://arxiv.org/abs/2609.35316
tags: [ai-reliability, reliability-engineering, agentic-systems, fmea, evaluation]
status: draft
---

# Reliability Engineering for AI Systems: Challenges, Methods, and Directions

arXiv:2609.35316v3, cs.AI. Auto-clipped 2026-11-05. Abstract only.

Survey/framework paper adapting established reliability engineering methods to AI systems. AI reliability is defined as whether an AI system performs its intended function dependably over a stated period under stated operating conditions — broader than benchmark accuracy because it includes retrieval, memory, tool use, permissions, human oversight, and consistent reasoning in the output.

## Key claims

- **load-bearing** "Average benchmark accuracy only measures system capability; it does not quantify this broader reliability claim." Benchmark accuracy is a capability proxy; reliability requires a full-stack evidence program across retrieval, memory, tool use, permissions, oversight, and reasoning consistency.
- Adapts established reliability engineering methods (failure definitions, operational envelopes, FMEA, accelerated testing, field monitoring, reliability growth) to AI systems.
- Four-level diagnostic framework classifies failures as: (1) **component**, (2) **operational-loop**, (3) **agentic-conduct**, (4) **network and governance**.
- TEVV (Test, Evaluation, Verification, and Validation) + sequential monitoring + FRACAS (Failure Reporting, Analysis and Corrective Action System) create and refresh reliability evidence.
- SMART framework provides statistical guidance for measurement, analysis, assessment, and test planning.
- NIST AI RMF provides organizational guidance for governance, evaluation, monitoring, and mitigation.
- "Established reliability engineering principles can still provide a usable foundation, [but] new measurements and safety guardrails are urgently needed as these systems are self-evolving at a fast pace."

## Connections

[[jarvis]], [[auctus-systems-and-ops]], [[agentic-evaluation]], [[ai-reliability-engineering]]
