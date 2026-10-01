---
source_id: 2026-10-01-evaluating-agents-across-runtime-contracts-when-mismatch-cos
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-10-01-evaluating-agents-across-runtime-contracts-when-mismatch-cos.md
queued: 2026-10-01 07:30:53
status: pending
---

# Brief: Runtime Transfer Mismatch in Agent Evaluation

- **Source.** arXiv:2603.01209v3, "Evaluating Agents Across Runtime Contracts: When Mismatch Costs Efficiency or Quality" (cs.AI, 2026-10-01). Qwen3-8B agents fine-tuned on CodeAct persistent and stateless runtime traces; authors study transfer across training-deployment pairings.
- **Strongest claim.** "At 80 calls per turn, a persistent-trained agent deployed statelessly scores 0.61 of optimal value against 0.77 under matched persistent deployment, but uses 4.4 times as many tokens rebuilding its record. Tightening the cap to 25 reduces mismatched quality to 0.07 while matched quality remains 0.66." Mechanism: interruption erases partial records; rebuilding consumes calls needed for progress.
- **Touches.** [[agentic-evaluation]], [[eval-safety-gap]], new stub: [[runtime-transfer-mismatch]]
- **If right, what changes.** Strengthens [[eval-safety-gap]] with concrete pathway: runtime specification (persistent vs stateless) is not typically tested, concealing major transfer failures. Extends [[agentic-evaluation]] with runtime-transfer as a critical evaluation axis.
- **Recommendation.** INGEST

---

FLAGGED – no entity link possible. Runtime transfer is a new concept without an existing entity page in the index, and I cannot verify the connection path to Kenneth's ventures (Auctus/Alt. Ego/JARVIS). The paper addresses general agentic evaluation methodology, not specific to Kenneth's stack. This requires entity stubs to route correctly per ?4a. Append to inbox.md: `[CLIP-REVIEW] Runtime Transfer Mismatch in Agent Evaluation – new concept, no entity anchor yet – C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-10-01-evaluating-agents-across-runtime-contracts-when-mismatch-cos.md`
