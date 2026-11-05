---
title: Baba in Wonderland (benchmark + Alice system)
type: entity
created: 2026-11-05
last_updated: 2026-11-05
sources: [2026-11-05-baba-in-wonderland-online-self-supervised-dynamics-discovery]
tags: [world-models, benchmark, game-ai, executable-world-models, prior-misalignment, neurips-2026]
status: stub
---

# Baba in Wonderland (benchmark + Alice system)

Prior-misaligned variant of **Baba Is You** (the tile-based puzzle game) designed to test executable world-model learning without semantic cues. The simulator dynamics are preserved; the rule-property labels are replaced with unrelated words — severing any lexical prior an agent might exploit.

**Alice** is the closed-loop agent system introduced alongside the benchmark. Alice treats failed candidate updates (preservation conflicts) as structural signals for hypothesis class refinement and conflict-guided frontier exploration.

Founding source: arXiv:2605.16725 (NeurIPS 2026). Abstract only; project page at https://ssw03270.github.io/BABAinWonderland_NeurIPS-26_Page/

## TODO: source needed

Full paper for detailed ablation numbers and project-page content.

## Related

- [[world-models]] — fourth axis in the JARVIS cluster (executable/program-based, online, prior-misalignment)
- [[prior-misaligned-world-modeling]] — founding source for the concept
- [[code-based-world-models]] — adjacent representation axis (program-as-model)
- [[jarvis]] — JARVIS relevance: preservation-conflict-driven learning applies to agents in environments with absent or unreliable documentation
- [[auctus-systems-and-ops]] — Auctus delivery surface #130
