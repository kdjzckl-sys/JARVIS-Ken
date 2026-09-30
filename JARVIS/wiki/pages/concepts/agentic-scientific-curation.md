---
title: Agentic Scientific Curation
type: concept
created: 2026-09-29
last_updated: 2026-09-29
sources: [2026-09-29-flyaoc-evaluating-agentic-ontology-curation-of-drosophila-sc]
tags: [agentic-evaluation, scientific-curation, ontology, knowledge-base]
status: stub
---

# Agentic Scientific Curation

End-to-end scientific knowledge curation as a distinct agentic capability axis. The full expert-curator workflow: search a paper corpus for evidence, reconcile findings across documents, produce ontology-grounded structured annotations. Distinct from retrieval-augmented QA (which answers a question from retrieved text), scientific replication (which reproduces an experiment), and research forecasting (which predicts future findings).

## Why this is a distinct capability

Existing AI benchmarks for scientific text evaluate isolated subtasks: named entity recognition, relation extraction, relation classification. These do not capture the end-to-end workflow. An agent that excels at each subtask in isolation may fail the full system-level task because:
- Harness design (how the workflow decomposes and which agent-type handles each subtask) is a first-class performance variable
- Tool-use reliability compounds across the pipeline
- Model family matters differently at the system level than at the subtask level

## Relationship to adjacent concepts

- **vs. ReplicatorBench (D3)**: ReplicatorBench evaluates 3-stage scientific replication (data retrieval → experiment execution → result interpretation). Scientific curation is extraction and annotation production, not replication verification.
- **vs. PreScience (D9)**: PreScience evaluates generative forecasting of future research. Scientific curation is retrospective extraction from existing literature.
- **vs. FirstResearch (D16)**: FirstResearch evaluates whether a research question is auditable before execution. Scientific curation is downstream — the question is given (the gene), and the agent curates evidence.

## Key empirical finding (FlyAOC)

FlyAOC (arXiv:2602.09163) is the founding empirical source: harness design, model family, and tool-use reliability all affect end-to-end curation performance in ways isolated subtask evaluations cannot surface. See [[flyaoc]] for the benchmark entity.

# TODO: source needed
Full paper (arXiv:2602.09163) when available. Quantitative harness-vs.-harness breakdowns.

## Connections

- [[auctus-systems-and-ops]] — any Auctus domain-knowledge curation agent build must treat harness configuration as a co-equal evaluation variable
- [[agentic-evaluation]] — D71 in the evaluation hierarchy; founding source FlyAOC (arXiv:2602.09163)
- [[flyaoc]] — founding benchmark entity for this concept
- [[jarvis]] — JARVIS research agent fleet operates as scientific curation agents at varying scope
