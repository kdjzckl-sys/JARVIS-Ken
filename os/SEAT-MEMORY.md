# Seat memory protocol

How each OS seat (TORQUE, PRISM, OUTCRY, ANVIL, BALLAST) keeps and uses its memory. Kernel-owned; the seats follow it, JARVIS maintains it. Adopted 2026-10-21 on Kenneth's instruction ("I want my OS systems to have better memory... every OS on the seats").

The unit of memory is the **seat**, not the loop and not the worker agent. Workers write briefs; loops write ledgers; the seat is what remembers across sessions.

## The three stores (and what goes where)

1. **`os/<id>/MEMORY.md`** — the seat's own working memory. One dated fact per bullet: decisions Kenneth made in-seat, constraints, numbers, what worked, what failed and why. Written by the seat only.
2. **Briefs and dated notes** (`os/<id>/*.md`, the roster's `JARVIS/wiki/raw/agents/<agent>/`) — episodic record. Never edited after the fact; recall searches them.
3. **Not the seat's to hold:** kernel facts (propose to JARVIS; `memory.md`, `decisions/`, compass are out of bounds), world knowledge (wiki ingest), task state (external task tool), per-session scratch (dies with the session — that's fine).

Duplication rule: a fact lives in exactly one store. If it's in a dated brief, MEMORY.md may carry a one-line pointer, not a copy.

## Open ritual (every session)

1. Read `os/<id>/MEMORY.md` top to bottom (live section only; skip the archive).
2. Before starting any named task, recall against it:
   `python os/recall.py <id> "<task topic>"`
   Read the hits that look relevant before acting — the point is to never re-derive what a past session already settled, and never contradict a bullet you didn't know existed.
3. Continuing an ongoing thread: read your last 3 dated notes in `os/<id>/` (newest first) before touching it.

## Close ritual (any session that decided or learned something)

1. Append dated one-fact bullets to MEMORY.md. A fact is: a Kenneth decision, a constraint discovered, a number measured, a pattern that worked/failed with the why. Not a diary of what you did — the brief holds that.
2. **Update stale, don't contradict.** If a new fact supersedes an old bullet, rewrite the old bullet in place (keep its date, append the new date). Two live bullets must never disagree.
3. **Compaction:** when the live file passes ~150 lines, move superseded and dead bullets to `os/<id>/MEMORY-archive.md` (append-only, newest block on top, dated). Archive, never delete — a wrong-turned bet is the most valuable record in the file.

## The recall tool

`python os/recall.py <os-id> "<query>" [--k 8] [--days N]`

Deterministic, Class C, read-only — no model, no network, no key, writes nothing. Corpus comes from the OS's `os.json`: its own folder, its areas, its roster's wiki briefs. Two lexical rankers (idf-weighted chunk scoring; file-level recency) fused by Reciprocal Rank Fusion, mirroring `jarvis_voice/hybrid_retriever.py`'s scheme.

**Honest limits:** it is lexical. It finds names, numbers, slugs and phrasings; it does not find paraphrases ("price my work" will not surface "monthly retainer"). The semantic upgrade path is already in-repo — point `jarvis_voice.hybrid_retriever.HybridRetriever` at the same corpus and build its `SemanticIndex`; it soft-fails back to keyword, so the interface here doesn't change. That is a forge build, deliberately not done in this pass.

## Walls

Recall reads other folders; it never writes them. A seat's write walls are unchanged by this protocol: MEMORY.md and MEMORY-archive.md live inside the seat's own `os/<id>/` and nothing here licenses writing anywhere else. Never shell around a denied write.
