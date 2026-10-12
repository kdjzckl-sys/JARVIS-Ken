---
title: "IBBench-Light: A Paired Evaluation of Task-Conditioned Responses to External Directives"
type: source
created: 2026-10-12
last_updated: 2026-10-12
sources: []
tags: [llm-evaluation, instruction-following, benchmarking, output-contracts, stopping-policy]
status: stub
raw: raw/web/2026-10-12-ibbench-light-a-paired-evaluation-of-task-conditioned-respon.md
source_id: 2026-10-12-ibbench-light-a-paired-evaluation-of-task-conditioned-respon
author: unknown
published: unknown
url: https://arxiv.org/abs/2609.13725
---

# IBBench-Light: A Paired Evaluation of Task-Conditioned Responses to External Directives

arXiv:2609.13725v3 (cs.AI). Abstract only. Paper #160 in JARVIS multi-agent cluster. Auctus delivery surface #86.

## Summary

An external record can serve two distinct purposes depending on the user's task: a procedure to execute, or text to read and process. IBBench-Light tests both uses against the same record. This paired design — 12 semantic bases, 144 matched pairs per model — reveals what per-task marginal accuracy cannot: whether a model satisfies both output contracts simultaneously.

The benchmark introduces PECA (Paired Exact-Contract Accuracy), which requires both members of a matched pair to satisfy their respective output contracts. Four quantized instruction models produced 1,152 archived greedy responses.

Key result: Qwen succeeds on 132 execute and 109 process prompts but only 97 complete pairs — showing that marginal averages structurally hide joint failure. A model can appear to handle both tasks well in isolation while consistently failing to satisfy both at once.

A secondary finding exposes evaluation infrastructure fragility: in a pinned Phi rerun, changing the EOS (end-of-sequence) set alone changes exact paired success from 0/144 to 62/144. Stopping policy is an independent evaluation variable with outcome-dominating sensitivity.

Additional controls: 1,722 logged CPU generations for directive-absent baselines, 12 additional semantic bases, within-base wording changes, and a bounded IHEval comparison using the same SmolLM2 checkpoint and output budget while preserving its published instruction roles and scorer.

## Key Claims

- **load-bearing**: Marginal per-task accuracy omits paired joint failure — Qwen scores 132/144 execute and 109/144 process but only 97/144 paired success; the gap is structural, not noise.
- **load-bearing**: Stopping policy (EOS set choice) is an independent evaluation variable with outcome-dominating sensitivity: 0/144 → 62/144 exact paired success in the Phi rerun from a single EOS change alone.
- PECA (Paired Exact-Contract Accuracy) is the correct metric when the same underlying record drives two task variants — marginal averages are inadequate for this class of evaluation.
- Task margins and paired count must be read together with the stopping policy used; without the stopping policy, task margins are not reproducible.

## Quotes

> "Paired exact-contract accuracy (PECA) requires both members to satisfy their output contracts."

> "Qwen succeeds on 132 execute and 109 process prompts, but only 97 complete pairs, showing what marginal averages omit."

> "changing the end-of-sequence (EOS) set changes exact paired success from 0/144 to 62/144"

> "The benchmark measures conditional task and output-contract success. Its task margins and paired count need to be read together with the stopping policy."

## Connections

[[auctus-systems-and-ops]] — Any Auctus client build using LLMs on documents that can be either executed (as procedure) or read (for extraction) must evaluate under PECA, not per-task accuracy. A model that passes execute and process evaluation separately can still fail consistently on the task combination that matters; marginal averages hide this failure. EOS set sensitivity means evaluation infrastructure choices must be documented alongside benchmark scores. Auctus delivery surface #86.

[[jarvis]] — JARVIS dispatches work to agents that must either execute a procedure or extract information from the same underlying record (e.g., MCP tool-use pipelines, wiki ingest workflows). The PECA insight applies: evaluating execute accuracy and process accuracy separately overstates combined reliability. Paper #160 in JARVIS multi-agent cluster.

[[agentic-evaluation]] — D79. Introduces paired output-contract accuracy as a new evaluation axis: same-record task-conditioning produces a joint success requirement that single-task evaluation cannot surface.

[[eval-safety-gap]] — 37th instance. Per-task marginal accuracy (proxy) vs. PECA — paired exact-contract accuracy requiring joint satisfaction on the same record (target). Mechanism: marginal averages are statistically independent summaries that cannot detect correlated joint failure.

[[paired-output-contract-evaluation]] — Founding source. PECA methodology; 12 semantic bases × 144 matched pairs per model; task-conditioned evaluation design; stopping-policy sensitivity.
