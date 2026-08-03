---
source_id: 2026-07-31-ratchet-a-minimal-hygiene-recipe-for-self-evolving-llm-agent
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-07-31-ratchet-a-minimal-hygiene-recipe-for-self-evolving-llm-agent.md
queued: 2026-07-31 10:34:02
status: skipped
---

# Brief: Ratchet — Minimal Hygiene Recipe for Self-Evolving LLM Agent Skills

- **Source.** arXiv:2605.22148v2 (replace). Ratchet: a single-agent loop where frozen LLMs write, retrieve, curate, and retire their own skills. Tested on MBPP+ hard-100 with Claude Opus 4.7 and SWE-bench Verified.

- **Strongest claim.** "The bottleneck is not skill authoring but lifecycle management": LLM-authored skills deliver +0.0pp over baseline while human-curated deliver +16.2pp; Ratchet's four hygiene mechanisms (outcome-driven retirement, bounded active-cap, meta-skill authoring guidance, pattern canonicalisation) lift pass@1 from 0.258±0.047 to 0.584 rolling mean (+0.328 gain, 100 rounds, n=3 seeds); minimal working recipe requires only retirement + meta-skill authoring guidance (canonicalisation is subsumed).

- **Touches.** [[jarvis]], [[auctus-systems-and-ops]], [[llm-agent-skill-revision]]. **Caution:** Nearly identical to already-indexed arXiv:2605.19576 on library drift governance (same problem, same four solutions in same order, identical metrics: 0.258→0.584, +0.328 rolling gain, 100 rounds on MBPP+). Likely duplicate posting or variant version.

- **If right, what changes.** Reinforces [[llm-agent-skill-revision]] on skill-library lifecycle. The ablation detail (retirement + authoring prior are load-bearing; explicit deduplication subsumed) provides finer architectural guidance.

- **Recommendation.** SKIP — probable duplicate/variant of already-indexed arXiv:2605.19576. Recommend Kenneth confirm these are distinct papers before re-ingesting.

---

SKIPPED ? Duplicate or variant of already-indexed arXiv:2605.19576. Identical problem framing, identical four mechanisms, identical empirical results (0.258→0.584, +0.328 rolling gain, 100 rounds, MBPP+ hard-100). Recommend arxiv deduplication check.
