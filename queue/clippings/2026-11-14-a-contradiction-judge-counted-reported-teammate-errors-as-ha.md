---
source_id: 2026-11-14-a-contradiction-judge-counted-reported-teammate-errors-as-ha
clipping_path: C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\web\2026-11-14-a-contradiction-judge-counted-reported-teammate-errors-as-ha.md
queued: 2026-11-14 19:11:46
status: ingested
---

# Brief: Hallucination Judges Count Teammate Error Reports as Hallucinations

- **Source.** "A Contradiction Judge Counted Reported Teammate Errors as Hallucinations" (arXiv:2606.21666v2); corrects prior preprint claiming broadcast contamination; re-scores 1,832 outputs with three vendor judges; main limitation: pending human validation on 120 outputs.

- **Strongest claim.** "LLM judges that score hallucination flag any statement that contradicts a reference fact. Agents in multi-agent LLM systems quote and dispute each other's claims, so such a judge can count a correct report of a teammate's error as a hallucination." The v1 claim of +34% contamination effect was an artifact of this measurement problem, not actual agent drift.

- **Touches.** `[[agentic-evaluation]]`; would create stubs for `[[hallucination-detection]]`, `[[llm-judges]]`, `[[multi-agent-evaluation-methodology]]`.

- **If right, what changes.** Weakens any prior claims about broadcast contamination based on hallucination-judge scores; reveals that contradiction-based hallucination detection is unsuitable for multi-agent systems where agents quote each other's outputs.

- **Recommendation.** INGEST. Direct methodological finding for `[[agentic-evaluation]]` with hard relevance to JARVIS multi-agent routing and Auctus agent networks. Pending human validation and single-harness scope are disclosed; the measurement-artifact finding is robust.

---

INGESTED – 2026-11-14-contradiction-judge-hallucinations (touched 2 pages, created 3 stubs)
