---
title: "SeerGuard: A Safety Framework for Mobile GUI Agents via World Model Prediction"
type: source
created: 2026-09-03
last_updated: 2026-09-03
sources: []
raw: raw/web/2026-09-03-seerguard-a-safety-framework-for-mobile-gui-agents-via-world.md
source_id: 2026-09-03-seerguard-a-safety-framework-for-mobile-gui-agents-via-world
author: unknown
published: 2026-07
url: https://arxiv.org/abs/2607.15550
tags: [ai-safety, mobile-agents, gui-agents, world-model, pre-execution-safety]
status: stub
---

# SeerGuard: A Safety Framework for Mobile GUI Agents via World Model Prediction

arXiv:2607.15550v3 (cs.AI). Abstract only.

## Summary

SeerGuard is a consequence-aware safety framework for mobile GUI agents. It addresses the structural weakness of existing safety mechanisms — they are primarily reactive and assess risk only after an action is taken, which is too late for mobile GUI tasks where a single erroneous action can be irreversible (accidental purchases, sent messages, deleted data, completed form submissions).

SeerGuard operates at two levels:

1. **Instruction-level screening (pre-execution):** Flags high-risk user instructions before the agent begins action planning.
2. **Action-level risk assessment:** Analyzes each agent-proposed action within the current GUI state, anticipating likely outcomes to identify risk before execution.

The core mechanism is the **Safety-Augmented World Model (SAWM)**, trained via multi-task learning to jointly perform semantic next-state prediction and safety risk assessment. By predicting *what the GUI will look like after an action*, SeerGuard assesses risk in terms of anticipated consequences rather than rule-matching against the current state.

## Key claims

- **Existing safety is reactive.** Current mechanisms assess risk only at or after execution; SeerGuard is the first to combine instruction-level pre-screening with consequence-anticipating action-level assessment. (Load-bearing: this frames a structural gap in the safety stack, not an incremental improvement.)
- **Performance.** On Qwen3-VL-8B-Instruct: safety-utility score 0.191→0.596 (at ω=0.8); risk-cost score 0.347→0.135 (at α=0.8).
- **Generalization.** SAWM generalizes across diverse mobile GUI agents — not agent-specific.
- Instruction-level screening and action risk assessment are confirmed as independently effective by the ablation analyses.

## Position in the safety stack

SeerGuard occupies a layer no existing concept page addresses: **pre-execution prevention via world-model prediction**. The six layers in [[containment-verification]] all operate at or after the framework boundary (enforcing, admitting, or binding actions once they are emitted). SeerGuard predicts risk *before the model emits an action*, at the instruction and action-proposal stages. It is upstream of every existing enforcement layer.

This makes it complementary, not competing, to the existing stack:

| Layer | Mechanism | Timing |
|---|---|---|
| **SeerGuard (this source)** | World-model next-state prediction + risk scoring | **Pre-execution** |
| Containment verification (paper #18) | Framework boundary proof | At emission |
| NL spec compilation (paper #57) | NL → runtime monitors | At boundary |
| Dynamic shielding (paper #87) | Spec evolution adaptation | At boundary |
| Effect-lifecycle binding (paper #92) | Idempotent delivery | Post-emission |
| Trust-domain isolation (paper #108) | Persona-execution separation | At boundary |
| Admission gating (paper #119) | Proposal validation against constraint set | At emission |

## Connections

- [[auctus-systems-and-ops]] — Auctus delivery surface #51: any Auctus client build deploying mobile GUI agents (field sales tools, property visit assistants, mobile intake workflows) faces irreversibility risk; SeerGuard's pre-execution SAWM screening is the upstream prevention layer before framework-boundary enforcement; paper #125 in JARVIS cluster
- [[jarvis]] — JARVIS's playwright MCP agent (browser automation) is a GUI agent class; the SAWM pre-execution screening paradigm applies to any JARVIS task where the agent issues irreversible browser actions (form submissions, purchases, data deletions)
- [[containment-verification]] — SeerGuard is the pre-execution prevention axis upstream of the entire six-layer framework-enforcement stack; the two mechanisms are orthogonal and complementary
- [[on-device-mobile-agents]] — second source for this concept; SeerGuard adds the safety dimension that PalmClaw (paper #42) identified as a structural concern but did not address
- [[mobile-gui-agent-safety]] — founding source for this new concept stub
- [[gui-agent-domain-bias]] — adjacent mobile agent failure mode (domain bias from interface unfamiliarity vs. SeerGuard's irreversibility risk from action consequences)
