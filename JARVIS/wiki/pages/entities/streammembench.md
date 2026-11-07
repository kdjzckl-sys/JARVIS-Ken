---
title: StreamMemBench
type: entity
created: 2026-11-06
last_updated: 2026-11-06
sources: [2026-11-06-streammembench-streaming-evaluation-of-agent-memory-for-futu]
tags: [benchmark, agent-memory, streaming, evaluation]
status: stub
---

# StreamMemBench

Streaming evaluation benchmark for personal-agent memory. arXiv:2606.14571. Code: https://github.com/landian60/StreamMemBench.

Constructs two-step task sequences around evidence anchors from EgoLife egocentric video streams. Step 1 tests evidence use; Step 2 tests feedback and experience reuse. Four metrics: evidence recall, initial evidence use, feedback incorporation, follow-up reuse. Evaluated on eight memory systems across two backbones.

Founding source for the **streaming evidence-to-future-assistance gap** axis (22nd) in [[conversational-memory]].

# TODO: source needed

Full paper for numerical results breakdown per memory system and backbone.

## Connections

- [[conversational-memory]] — 22nd axis founding source (streaming evaluation paradigm)
- [[jarvis]] — JARVIS subagent memory evaluation operates in this regime; follow-up reuse failure applies to overnight loop continuity

## Sources

- [[2026-11-06-streammembench-streaming-evaluation-of-agent-memory-for-futu]] — founding source; abstract only
