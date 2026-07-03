---
title: Omni-Modal Agents
type: concept
created: 2026-07-03
last_updated: 2026-07-03
sources: [2026-07-03-omnigaia-towards-native-omni-modal-ai-agents]
tags: [ai-agents, multi-modal, omni-modal, benchmarking, perception]
status: stub
---

# Omni-Modal Agents

AI agents that unify perception across video, audio, image, and language modalities — as opposed to current multi-modal LLMs which are predominantly bi-modal (vision-language). The distinction: bi-modal models process two data types in isolation; omni-modal agents integrate all four simultaneously in a single cognitive loop alongside reasoning and tool use.

## Founding source: OmniGAIA (arXiv:2602.22897)

OmniGAIA (2026-07-03-omnigaia-towards-native-omni-modal-ai-agents) establishes the vocabulary and the first benchmark for this space:

- **Capability gap**: current SOTA multi-modal LLMs are bi-modal by design, not by accident — training regimes, architectures, and evaluation benchmarks have all optimized for vision-language, leaving audio-video-image-language integration unmeasured.
- **OmniGAIA benchmark**: evaluates agents on complex, multi-hop tasks synthesized via an "omni-modal event graph" from real-world data; requires cross-modal reasoning and external tool integration across all four modalities simultaneously.
- **OmniAtlas agent**: native omni-modal foundation agent trained via hindsight-guided tree exploration + OmniDPO (fine-grained error correction); demonstrates that open-source model tool-use can be materially improved in the omni-modal setting via this training regime.

Abstract only — treat quantitative claims as preliminary until the full paper is clipped.

## Why this matters for the JARVIS / Auctus stack

JARVIS agents currently operate in text + tool-call modalities. Any extension to voice-with-video, multimedia research agents, or client workflows processing meeting recordings, image-rich documentation, or video walkthroughs requires crossing the bi-modal ceiling. OmniGAIA defines the benchmark horizon; OmniAtlas's training regime (hindsight-guided tree + DPO error correction on omni-modal trajectories) is the current state of the art for open-source omni-modal tool use.

For Auctus client deliverables involving video demos, audio meeting notes, or image-based process documentation — this benchmark establishes what "capable" means at the frontier.

# TODO: source needed
OmniGAIA full paper (arXiv:2602.22897) when available — benchmark numbers, event-graph construction details, OmniAtlas architecture specifics, comparison to bi-modal SOTA.

## Connections

- [[jarvis]] — entity; the system whose agent fleet would benefit from or be constrained by omni-modal capabilities
- [[auctus-systems-and-ops]] — entity; venture deploying multi-agent pipelines for clients where omni-modal input is a growing requirement
- [[agentic-evaluation]] — concept; OmniGAIA adds an omni-modal axis to the evaluation hierarchy
- [[gui-agent-domain-bias]] — concept; companion finding — visual domain bias in GUI agents is the 2D surface of the same multi-modal limitation OmniGAIA generalizes across all four modalities
- [[2026-07-03-omnigaia-towards-native-omni-modal-ai-agents]] — founding source
