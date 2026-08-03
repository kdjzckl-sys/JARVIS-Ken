---
title: Wysa
type: entity
created: 2026-07-30
last_updated: 2026-07-30
sources: [2026-07-30-retrieval-augmented-generation-in-llms-for-mental-health-qua]
tags: [mental-health, dmhi, ai-chatbot, safety-critical]
status: stub
---

# Wysa

Commercially deployed digital mental health intervention (DMHI) chatbot. Production stack combines multiple independent safety layers: rule-based filters, symbolic escalation protocols, and neural classification. In the wiki as the test environment for a 2026-07-30 RAG evaluation study (arXiv:2607.24817).

## Sources

- [[2026-07-30-retrieval-augmented-generation-in-llms-for-mental-health-qua]] — RAG vs. no-RAG comparison across 6 LLMs within Wysa; controlled comparison on clinician-annotated real + synthetic exchanges; key finding: RAG raises false alarms but improves recall in a way consistent with safety-critical design (sensitivity prioritized, flagged cases routed to human review). See [[rag-safety-critical-design]].

## Related

- [[rag-safety-critical-design]] — the design principle extracted from the Wysa study; sensitivity over specificity + human-review routing
- [[ai-chatbot-regulation]] — regulatory context for DMHIs (CA SB 243, NY suicide-protocol law)
