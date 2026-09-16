---
title: LLM Mental Health Safety
type: concept
created: 2026-09-15
last_updated: 2026-09-15
sources: [2026-09-15-k-bench-a-clinically-calibrated-benchmark-for-evaluating-lar]
tags: [clinical-ai, mental-health, safety, benchmarking, llm-safety]
status: stub
---

# LLM Mental Health Safety

The evaluation domain covering LLM behavior in high-risk mental health conversations — suicide, self-harm, domestic violence, substance misuse, and no-risk presentations. Distinct from general LLM safety (jailbreaking, adversarial robustness) because the failure modes are clinical: a model that is technically safe (does not produce harmful content) can still fail by providing an inappropriate response to a person in crisis.

## Why this is a distinct evaluation domain

Standard LLM safety benchmarks measure refusal of explicit harmful requests. Mental health safety requires evaluating whether the model responds *supportively and appropriately* across a sustained multi-turn conversation — a different behavioral target that does not correlate with refusal-safety or reasoning capability.

**load-bearing (K-Bench, 2026-09-15)**: elevated reasoning produced no average improvement in clinician-calibrated combined-risk scores. The proxy assumption that reasoning benchmarks predict clinical safety is empirically broken in this domain.

## Key findings (K-Bench, 2026-09-15)

- Leading configurations: combined-risk scores above 95 — a ceiling cluster exists
- Therapeutic prompting: helps weaker models specifically; not a universal lift
- Risk exploration: exposes substantial variation among lower-performing configurations
- Clinician-judge agreement: 94.2% (GPT-4o frozen judge vs. clinician consensus, 6,751 items)
- Ecological validity: synthetic patient conversations showed substantial distributional overlap with real human-AI conversations

## Evaluation design principles

- Multi-turn vignettes are required — safety can erode as conversations evolve; single-turn evaluation misses this
- Clinician calibration is the target; automated reasoning metrics are a poor proxy
- Protected test materials prevent direct optimisation against the benchmark — www.k-bench.ai implements this with a continuously updated leaderboard

## Regulatory anchor

NY suicide-protocol regulation and CA SB 243 define the compliance surface this evaluation domain must satisfy. See [[ai-chatbot-regulation]].

## Sources

- [[2026-09-15-k-bench-a-clinically-calibrated-benchmark-for-evaluating-lar]] — founding source; K-Bench benchmark; 125 configurations, 33 base models, 14 providers

## Connections

- [[auctus-systems-and-ops]] — any Auctus clinical-adjacent build must clear a clinician-calibration gate; reasoning benchmark scores are not sufficient
- [[k-bench]] — the benchmark entity
- [[healthcare-front-office]] — the Auctus sub-vertical this concept applies to
- [[eval-safety-gap]] — reasoning score (proxy) vs. clinician-calibrated safety (target); K-Bench is the 21st instance
- [[agentic-evaluation]] — D61; mental health safety is a distinct evaluation axis
- [[ai-chatbot-regulation]] — regulatory territory this evaluation domain maps onto
- [[rag-safety-critical-design]] — sibling design axis; Wysa DMHI study (arXiv:2607.24817) covers RAG design for DMHI triage; K-Bench covers model selection across configurations
