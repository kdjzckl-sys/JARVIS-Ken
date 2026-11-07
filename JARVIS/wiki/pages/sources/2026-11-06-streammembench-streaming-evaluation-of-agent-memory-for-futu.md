---
title: "StreamMemBench: Streaming Evaluation of Agent Memory for Future-Oriented Assistance"
type: source
created: 2026-11-06
last_updated: 2026-11-06
raw: raw/web/2026-11-06-streammembench-streaming-evaluation-of-agent-memory-for-futu.md
source_id: 2026-11-06-streammembench-streaming-evaluation-of-agent-memory-for-futu
author: unknown
published: unknown
url: https://arxiv.org/abs/2606.14571
sources: []
tags: [agent-memory, benchmark, streaming, egocentric, evaluation]
status: stub
---

# StreamMemBench: Streaming Evaluation of Agent Memory for Future-Oriented Assistance

arXiv:2606.14571v3, cs.AI. Code: https://github.com/landian60/StreamMemBench.

## Summary

StreamMemBench introduces a streaming benchmark for personal-agent memory that constructs two-step task sequences around evidence anchors drawn from EgoLife egocentric video streams. The initial task tests evidence use; the follow-up task tests whether feedback and interaction experience are reused in subsequent similar tasks. Four metrics: evidence recall, initial evidence use, feedback incorporation, and follow-up reuse. Evaluated across eight memory systems on two backbone LLMs. The central finding: current systems fail the trajectory from streaming observation to future assistance even when evidence is stored or feedback is locally incorporated.

## Key claims

- **load-bearing**: "current systems often fail to use observed evidence or turn feedback into reliable follow-up behavior, even when evidence is stored or feedback is incorporated locally" — the gap is not storage fidelity but the evidence-to-assistance trajectory across task boundaries.
- Existing benchmarks test dialogue recall or task improvement in isolation; the streaming observation→initial task→feedback→follow-up reuse trajectory is "largely untested."
- Four metrics cover the full trajectory: (1) evidence recall, (2) initial evidence use, (3) feedback incorporation, (4) follow-up reuse.
- Uses EgoLife egocentric streams as the evidence source; each evidence anchor spawns a two-step sequence.
- Eight memory systems evaluated across two backbones.

## Quotes worth preserving

> "A central role of personal-agent memory is to turn stored information and prior interactions into future-oriented assistance."

> "Existing memory benchmarks usually test dialogue recall or task improvement in isolation, leaving the trajectory from streaming observations to later assistance largely untested."

## Connections

- [[streammembench]] — entity page for this benchmark
- [[jarvis]] — JARVIS's subagent memory evaluation operates in the same regime; the follow-up reuse failure is relevant to overnight loop continuity and subagent session persistence
- [[conversational-memory]] — 22nd axis: streaming evidence-to-future-assistance gap; establishes that all prior 21 axes are not measured against the streaming trajectory
