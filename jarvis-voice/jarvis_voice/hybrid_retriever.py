"""Hybrid retriever — fuse keyword (ripgrep) and semantic (embeddings) recall.

Drop-in replacement for `ObsidianClient` at the call sites that want both:
exposes the same `search()` / `context_block()` surface and returns the same
`VaultSnippet` objects, so the orchestrator and subagent client don't change
shape — only what they're constructed with.

Why fuse instead of pick one:
  - Ripgrep nails exact terms, names, IDs, and rare tokens an embedding blurs.
  - Embeddings nail paraphrase and synonym ("price my work" → "monthly
    retainer") that keyword match misses entirely.
  - Each covers the other's blind spot, so the union beats either alone.

Fusion is Reciprocal Rank Fusion (RRF): score(doc) = Σ 1/(k + rank_r) over the
retrievers r that returned it. RRF needs no score normalization between two
rankers that score on different scales (ripgrep keyword-overlap vs cosine) —
it only uses rank position. k=60 is the canonical constant. A doc surfaced by
*both* retrievers naturally floats to the top, which is exactly the signal we
want. Kenneth's own notes break ties over the cloned skill-repo reference docs.

Soft-fail: if the semantic index is unbuilt or fastembed is missing, its half
returns empty and this degrades to pure keyword — never worse than today.
"""
from __future__ import annotations

import logging
from pathlib import Path
from typing import Optional

from .obsidian_client import ObsidianClient, VaultSnippet, _path_rank
from .semantic_index import SemanticIndex

log = logging.getLogger("jarvis_voice.hybrid_retriever")

# RRF damping constant. Larger → flatter contribution from top ranks; 60 is the
# value from the original RRF paper and the de-facto default.
_RRF_K = 60


class HybridRetriever:
    """Keyword + semantic retrieval fused by Reciprocal Rank Fusion."""

    def __init__(
        self,
        vault_path: Path,
        *,
        obsidian: Optional[ObsidianClient] = None,
        semantic: Optional[SemanticIndex] = None,
    ) -> None:
        self.vault_path = Path(vault_path)
        self._kw = obsidian or ObsidianClient(self.vault_path)
        self._sem = semantic or SemanticIndex(self.vault_path)

    # ------------------------------------------------------------------
    # Public API — mirrors ObsidianClient
    # ------------------------------------------------------------------

    def search(self, query: str, *, top_k: int = 5) -> list[VaultSnippet]:
        """Return the top_k snippets fused from both retrievers.

        Each retriever is asked for a deeper pool (2×top_k) so RRF has room to
        reward agreement before the final cut.
        """
        pool = max(top_k * 2, top_k)
        kw_hits = self._kw.search(query, top_k=pool)
        sem_hits = self._sem.search(query, top_k=pool)

        if not sem_hits:
            # Semantic unavailable/unbuilt — behave exactly like keyword-only.
            return kw_hits[:top_k]
        if not kw_hits:
            return sem_hits[:top_k]

        fused = _rrf_fuse([kw_hits, sem_hits])
        return [snip for snip, _score in fused][:top_k]

    def prewarm(self) -> dict:
        """Build (incrementally) and load the semantic index on THIS instance so
        the first real recall query pays ~0 model-load latency.

        The fastembed model + index-vectors load is ~8-12s cold on this box;
        doing it here, in a boot background thread, means the request-time
        retriever is already resident when Kenneth first asks JARVIS to recall.
        Returns the build stats dict. Soft-fails to keyword-only on error.
        """
        stats = self._sem.build()
        # build() may not leave the model/vectors resident for search(); one
        # throwaway query forces both into memory on this exact instance.
        try:
            self._sem.search("warmup", top_k=1)
        except Exception:  # noqa: BLE001 — best-effort warm; recall still works
            pass
        return stats

    def context_block(self, query: str, *, top_k: int = 5) -> str:
        """Format fused snippets for direct injection into an LLM prompt.

        Byte-for-byte the same shape ObsidianClient emits, so downstream
        prompt assembly is unchanged.
        """
        snippets = self.search(query, top_k=top_k)
        if not snippets:
            return ""
        lines = ["[Relevant context from JARVIS vault — cite paths inline when used]"]
        for s in snippets:
            preview = s.text.strip()[:300]
            lines.append(f"- {s.path}:{s.line} | {preview}")
        return "\n".join(lines)


# ─────────────────────────────────────────────────────────────────────────
# Fusion
# ─────────────────────────────────────────────────────────────────────────


def _key(s: VaultSnippet) -> tuple[str, int]:
    """Identity for dedup across retrievers: same file + same anchor line."""
    return (s.path, s.line)


def _rrf_fuse(rankings: list[list[VaultSnippet]]) -> list[tuple[VaultSnippet, float]]:
    """Reciprocal Rank Fusion over several ranked snippet lists.

    Returns (snippet, score) pairs sorted best-first. Ties broken by path rank
    (Kenneth's own notes ahead of skill-repo clones) then shorter (denser) text.
    """
    scores: dict[tuple[str, int], float] = {}
    rep: dict[tuple[str, int], VaultSnippet] = {}
    for ranking in rankings:
        for rank, snip in enumerate(ranking):
            k = _key(snip)
            scores[k] = scores.get(k, 0.0) + 1.0 / (_RRF_K + rank)
            # Keep the first representative seen for a given key.
            rep.setdefault(k, snip)
    ordered = sorted(
        scores.items(),
        key=lambda kv: (
            -kv[1],
            _path_rank(rep[kv[0]].path),
            len(rep[kv[0]].text),
        ),
    )
    return [(rep[k], score) for k, score in ordered]
