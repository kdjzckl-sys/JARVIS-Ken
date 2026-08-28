---
source_id: 2026-08-28-swe-prime-fewer-trajectories-better-performance
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-08-28-swe-prime-fewer-trajectories-better-performance.md
queued: 2026-08-28 08:29:40
status: ingested
---

# Brief: SWE-Prime trajectory filtering outperforms full-data SFT

- **Source.** arXiv:2608.27449v1 (cs.AI, 2026-08-28). Two-stage trajectory/segment filtering method for software engineering agent training; 10% quality-selected subset outperforms 100% raw successful trajectories by 12–24% on SWE-Bench.
- **Strongest claim.** "Training on the 10% trajectory subset selected by SWE-Prime outperforms training on the full resolved dataset, yielding relative performance gains of up to 12.2% and 24.2%." Core insight: success ≠ instructiveness; trajectories with redundant or risky steps degrade model generalization.
- **Touches.** [[agentic-evaluation]], [[jarvis]], new territory ? would create stubs for: [[trajectory-filtering]], [[sft-data-quality]].
- **If right, what changes.** Strengthens the case for quality-gating over volume in agent-learning layers. Kenneth's current curate.ps1 + landmark annotation uses outcome signals; automated trajectory quality scoring (process quality + segment-level risk filtering) could reduce annotation burden while maintaining or improving downstream model performance.
- **Recommendation.** INGEST—directly applicable to active agent-training infrastructure; supports scaling patterns Kenneth's learning layer already implements.

---

INGESTED ? 2608-27449 (touched 4 pages: index.md, log.md, 2 new concept stubs)
