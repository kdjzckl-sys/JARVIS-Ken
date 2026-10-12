---
title: Paired Output-Contract Evaluation
type: concept
created: 2026-10-12
last_updated: 2026-10-12
sources: [2026-10-12-ibbench-light-a-paired-evaluation-of-task-conditioned-respon]
tags: [llm-evaluation, benchmarking, output-contracts, instruction-following, stopping-policy]
status: stub
---

# Paired Output-Contract Evaluation

Evaluation methodology that tests two related task variants against the same underlying record and requires both to satisfy their output contracts simultaneously. The key metric is PECA (Paired Exact-Contract Accuracy). Founding source: arXiv:2609.13725v3 (IBBench-Light, paper #160 in the JARVIS multi-agent cluster).

## Core idea

An external record can serve different purposes depending on task framing — a procedure to execute vs. text to read and process. Standard evaluation measures each task variant separately and reports marginal accuracy per variant. Paired evaluation measures whether both variants succeed on the same record. The two metrics can diverge substantially: a model can score high on both marginal averages while failing consistently on the joint requirement.

## Formal definition

- **Matched pair**: two task variants derived from the same underlying record (e.g., execute-the-procedure vs. extract-from-the-text)
- **Output contract**: the correctness criterion for each variant (may differ by task type)
- **PECA**: fraction of matched pairs where both variants satisfy their output contracts simultaneously

PECA ≤ min(execute accuracy, process accuracy); the gap between min(accuracies) and PECA measures the joint failure rate that marginal reporting cannot surface.

## Empirical result (IBBench-Light, Qwen)

132/144 execute success + 109/144 process success → only 97/144 paired success. Marginal averages suggest ~83% capability; PECA reveals ~67% joint success rate. The 16pp gap is the invisible joint failure mode.

## Stopping policy sensitivity

IBBench-Light found that EOS (end-of-sequence) set choice is an independent evaluation variable with outcome-dominating sensitivity: changing EOS alone moved Phi's exact paired success from 0/144 to 62/144 — a larger swing than any plausible model capability difference. Stopping policy must be reported alongside PECA scores as an explicit evaluation parameter for reproducibility.

## Why marginal averages fail here

Marginal averages are statistically independent summaries. They cannot detect correlated failure — where the same inputs that cause execute failure also cause process failure (or vice versa) more often than chance. PECA directly measures this correlation at the record level.

# TODO: source needed

Full text of IBBench-Light (arXiv:2609.13725) when available for richer empirical detail on all four quantized models and 12 semantic bases.

## Connections

- [[agentic-evaluation]] — D79 in the JARVIS evaluation taxonomy; task-conditioned paired evaluation axis
- [[eval-safety-gap]] — 37th instance of proxy-target divergence; per-task marginal accuracy (proxy) vs. PECA (target)
- [[auctus-systems-and-ops]] — evaluation design standard for Auctus multi-task document agents; Auctus delivery surface #86
- [[jarvis]] — applies to JARVIS agent pipelines that route the same record to different task handlers; paper #160 in JARVIS cluster
- [[2026-10-12-ibbench-light-a-paired-evaluation-of-task-conditioned-respon]] — founding source
