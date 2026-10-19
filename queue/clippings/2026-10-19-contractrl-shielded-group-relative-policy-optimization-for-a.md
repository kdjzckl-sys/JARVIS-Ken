---
source_id: 2026-10-19-contractrl-shielded-group-relative-policy-optimization-for-a
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-10-19-contractrl-shielded-group-relative-policy-optimization-for-a.md
queued: 2026-10-19 07:10:32
status: ingested
---

# Brief: ContractRL—Localized JSON Repair for Tool Calls

- **Source.** arXiv:2610.00328 (October 2026). Proposes ContractRL, a verifier-guided RL protocol for repairing failed structured tool calls via bounded JSON patches instead of full object regeneration.
- **Strongest claim.** Localized repair achieves 93.62% semantic success in 34.4 tokens; full regeneration achieves 90.76% in 44.9 tokens. Paired evaluation shows +3.96% semantic success over Patch-SFT (p=0.0039). Gains driven by contract-derived action masks and verifier feedback, not increased compute.
- **Touches.** [[agentic-evaluation]], new territory—would create stubs for [[tool-use]], [[json-repair]].
- **If right, what changes.** Establishes RL-guided localized repair as superior to full regeneration; contradicts the "regenerate the whole object on error" default most agentic systems take, directly informing token-efficiency strategy for tool-call error paths in JARVIS and multi-agent stacks.
- **Recommendation.** INGEST—concrete, quantified advancement in agentic reliability; directly applicable to JARVIS tool-call repair and token optimization.

INGESTED—2026-10-19-contractrl-json-repair (touched 3 pages: agentic-evaluation + new [[tool-use]] + new [[json-repair]]).
