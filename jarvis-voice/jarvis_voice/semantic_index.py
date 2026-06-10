"""Semantic index — meaning-based retrieval over the inner JARVIS vault.

The sibling to `obsidian_client.ObsidianClient`. Where that one does dumb-but-fast
ripgrep keyword matching, this one embeds every markdown chunk with a local
sentence model and ranks by cosine similarity — so a query like "how should I
price my consulting work" finds a note that says "charge clients a monthly
retainer" even though they share no keywords. The two are fused in
`hybrid_retriever.HybridRetriever`; neither replaces the other.

Why this design:
  - Local ONNX (fastembed), not torch. ~110 MB model, CPU-only, no native-dep
    hang risk on this box (onnxruntime imports clean; torch has a WMI history).
  - Model is BAAI/bge-base-en-v1.5: in a smoke test it went 4/4 on zero-keyword
    paraphrase queries where bge-small missed the pricing case (the documented
    real-world miss). The size delta is irrelevant for ~157 files.
  - No vector DB. The vault is tiny (~1.5–2.5k chunks). A float32 numpy matrix
    + brute-force dot product is sub-millisecond and has zero moving parts.
  - Vectors are L2-normalized at store time, so a query search is one matmul.
  - Incremental: each file is content-hashed; a rebuild only re-embeds changed
    files and drops deleted ones. Full cold build is ~seconds.

Soft-fail philosophy (mirrors ObsidianClient): if fastembed isn't installed or
the index hasn't been built, `search()` returns an empty list rather than
raising — the caller still works, just without semantic grounding.
"""
from __future__ import annotations

import hashlib
import json
import logging
import os
import re
from pathlib import Path
from typing import Optional

import numpy as np

from .obsidian_client import VaultSnippet

log = logging.getLogger("jarvis_voice.semantic_index")

# Model + retrieval constants. bge-* retrieval models expect this instruction
# prefix on the *query* only (not the documents) — it's part of how they were
# trained and measurably improves ranking.
_MODEL_NAME = "BAAI/bge-base-en-v1.5"
_EMBED_DIM = 768  # bge-base output dimensionality
_QUERY_PREFIX = "Represent this sentence for searching relevant passages: "

# Chunking. Split markdown on headings; cap a section's character length so one
# long note can't produce a single 3k-char chunk that dilutes the embedding.
_MAX_CHARS = 1200
_MIN_CHARS = 40  # drop trivially short chunks (lone headings, dividers)

# Embedding batch size. fastembed defaults to 256, which on bge-base allocates
# a multi-GB attention tensor (batch × heads × seq² × 4B) and OOMs onnxruntime
# on this box. 16 keeps peak memory bounded; the vault is small so the extra
# passes cost nothing perceptible.
_EMBED_BATCH = 16

# Index file names, stored together under the index directory.
_VECTORS_FILE = "vectors.npy"
_META_FILE = "meta.json"


class SemanticIndex:
    """Embeds the vault and answers nearest-neighbour queries.

    Lazy: the embedding model is only loaded on first embed (build or search),
    so constructing the object — and importing the module — stays cheap and
    never blocks daemon startup.
    """

    def __init__(
        self,
        vault_path: Path,
        *,
        index_dir: Optional[Path] = None,
    ) -> None:
        self.vault_path = Path(vault_path)
        # Default beside the daemon runtime (repo_root/runtime), gitignored.
        self.index_dir = Path(index_dir) if index_dir else self.vault_path.parent / "runtime" / "semantic_index"
        self._model = None  # lazy TextEmbedding
        self._vectors: Optional[np.ndarray] = None  # (N, dim) float32, L2-normalized
        self._chunks: list[dict] = []  # parallel to _vectors rows
        self._loaded = False

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def search(self, query: str, *, top_k: int = 5) -> list[VaultSnippet]:
        """Return the top_k chunks most semantically similar to `query`.

        Empty list when the model is unavailable or the index is empty/missing.
        """
        if not self._ensure_loaded():
            return []
        if self._vectors is None or len(self._chunks) == 0:
            return []
        model = self._get_model()
        if model is None:
            return []
        q = next(iter(model.embed([_QUERY_PREFIX + query])))
        q = np.asarray(q, dtype=np.float32)
        norm = np.linalg.norm(q)
        if norm == 0:
            return []
        q /= norm
        sims = self._vectors @ q  # (N,) cosine, vectors pre-normalized
        # Partial top-k, then sort just those — cheaper than a full argsort.
        k = min(top_k, sims.shape[0])
        top_idx = np.argpartition(-sims, k - 1)[:k]
        top_idx = top_idx[np.argsort(-sims[top_idx])]
        out: list[VaultSnippet] = []
        for i in top_idx:
            c = self._chunks[int(i)]
            out.append(VaultSnippet(path=c["path"], line=int(c["line"]), text=c["text"]))
        return out

    def search_scored(self, query: str, *, top_k: int = 5) -> list[tuple[VaultSnippet, float]]:
        """Like `search`, but pairs each snippet with its cosine score.

        Used by the hybrid retriever, which needs ranks/scores to fuse.
        """
        if not self._ensure_loaded() or self._vectors is None or not self._chunks:
            return []
        model = self._get_model()
        if model is None:
            return []
        q = np.asarray(next(iter(model.embed([_QUERY_PREFIX + query]))), dtype=np.float32)
        norm = np.linalg.norm(q)
        if norm == 0:
            return []
        q /= norm
        sims = self._vectors @ q
        k = min(top_k, sims.shape[0])
        top_idx = np.argpartition(-sims, k - 1)[:k]
        top_idx = top_idx[np.argsort(-sims[top_idx])]
        out: list[tuple[VaultSnippet, float]] = []
        for i in top_idx:
            c = self._chunks[int(i)]
            out.append((VaultSnippet(path=c["path"], line=int(c["line"]), text=c["text"]), float(sims[int(i)])))
        return out

    def build(self, *, force: bool = False) -> dict:
        """(Re)build the index incrementally. Returns a small stats dict.

        Only files whose content hash changed are re-embedded; deleted files
        are dropped. `force=True` re-embeds everything.
        """
        model = self._get_model()
        if model is None:
            log.warning("fastembed unavailable; semantic index not built.")
            return {"ok": False, "reason": "fastembed-missing"}
        if not self.vault_path.is_dir():
            log.warning("Vault path missing: %s; index not built.", self.vault_path)
            return {"ok": False, "reason": "vault-missing"}

        prev_chunks, prev_vectors, prev_hashes = self._read_existing()
        if force:
            prev_chunks, prev_vectors, prev_hashes = [], None, {}

        # Map prev chunks by path so we can reuse vectors for unchanged files.
        prev_by_path: dict[str, list[int]] = {}
        for idx, c in enumerate(prev_chunks):
            prev_by_path.setdefault(c["path"], []).append(idx)

        new_chunks: list[dict] = []
        new_rows: list[np.ndarray] = []
        cur_hashes: dict[str, str] = {}
        reused = changed = added = 0

        md_files = sorted(self.vault_path.rglob("*.md"))
        seen_paths: set[str] = set()
        to_embed: list[dict] = []  # chunks needing fresh embedding

        for fp in md_files:
            rel = str(fp.relative_to(self.vault_path)).replace("\\", "/")
            seen_paths.add(rel)
            try:
                raw = fp.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            h = hashlib.sha256(raw.encode("utf-8", "replace")).hexdigest()
            cur_hashes[rel] = h
            if not force and prev_hashes.get(rel) == h and rel in prev_by_path:
                # Unchanged — reuse existing vectors/chunks verbatim.
                for idx in prev_by_path[rel]:
                    new_chunks.append(prev_chunks[idx])
                    new_rows.append(prev_vectors[idx])
                reused += len(prev_by_path[rel])
                continue
            # Changed or new — re-chunk and queue for embedding.
            if rel in prev_hashes:
                changed += 1
            else:
                added += 1
            for ch in _chunk_markdown(raw, rel):
                to_embed.append(ch)

        # Batch-embed all queued chunks in one pass.
        if to_embed:
            texts = [c["text"] for c in to_embed]
            embs = list(model.embed(texts, batch_size=_EMBED_BATCH))
            for c, e in zip(to_embed, embs):
                v = np.asarray(e, dtype=np.float32)
                n = np.linalg.norm(v)
                if n > 0:
                    v = v / n
                new_chunks.append(c)
                new_rows.append(v)

        matrix = np.vstack(new_rows).astype(np.float32) if new_rows else np.zeros((0, _EMBED_DIM), dtype=np.float32)
        self._vectors = matrix
        self._chunks = new_chunks
        self._loaded = True
        self._write(matrix, new_chunks, cur_hashes)

        dropped = len(set(prev_hashes) - seen_paths)
        stats = {
            "ok": True,
            "chunks": len(new_chunks),
            "files": len(cur_hashes),
            "reused_chunks": reused,
            "changed_files": changed,
            "added_files": added,
            "dropped_files": dropped,
        }
        log.info("Semantic index built: %s", stats)
        return stats

    # ------------------------------------------------------------------
    # Internals
    # ------------------------------------------------------------------

    def _get_model(self):
        if self._model is not None:
            return self._model
        try:
            from fastembed import TextEmbedding
        except Exception:  # noqa: BLE001 — any import failure → soft-fail
            log.warning("fastembed not importable; semantic retrieval disabled.")
            return None
        # Pin onnxruntime to all cores. Without this it runs single-threaded and
        # embedding is ~10x slower (0.9s/chunk vs ~0.15s) — the difference
        # between a 6-minute cold build and a 40-minute one, and between 136ms
        # and ~1s of query latency on every recall.
        try:
            self._model = TextEmbedding(_MODEL_NAME, threads=os.cpu_count() or 4)
        except Exception:
            log.exception("Failed to load embedding model %s.", _MODEL_NAME)
            return None
        return self._model

    def _ensure_loaded(self) -> bool:
        """Lazy-load the persisted index from disk on first query."""
        if self._loaded:
            return True
        chunks, vectors, _ = self._read_existing()
        if vectors is None:
            return False
        self._chunks = chunks
        self._vectors = vectors
        self._loaded = True
        return True

    def _read_existing(self) -> tuple[list[dict], Optional[np.ndarray], dict[str, str]]:
        vec_path = self.index_dir / _VECTORS_FILE
        meta_path = self.index_dir / _META_FILE
        if not vec_path.exists() or not meta_path.exists():
            return [], None, {}
        try:
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            log.warning("Semantic index meta unreadable; treating as empty.")
            return [], None, {}
        # A model/dim mismatch means the index is stale for this code — discard.
        if meta.get("model") != _MODEL_NAME or meta.get("dim") != _EMBED_DIM:
            log.info("Semantic index built with a different model; will rebuild.")
            return [], None, {}
        try:
            vectors = np.load(vec_path).astype(np.float32)
        except (OSError, ValueError):
            log.warning("Semantic index vectors unreadable; treating as empty.")
            return [], None, {}
        chunks = meta.get("chunks", [])
        if vectors.shape[0] != len(chunks):
            log.warning("Index vector/chunk count mismatch; treating as empty.")
            return [], None, {}
        return chunks, vectors, meta.get("files", {})

    def _write(self, matrix: np.ndarray, chunks: list[dict], hashes: dict[str, str]) -> None:
        self.index_dir.mkdir(parents=True, exist_ok=True)
        np.save(self.index_dir / _VECTORS_FILE, matrix)
        meta = {
            "model": _MODEL_NAME,
            "dim": _EMBED_DIM,
            "files": hashes,
            "chunks": chunks,
        }
        (self.index_dir / _META_FILE).write_text(
            json.dumps(meta, ensure_ascii=False), encoding="utf-8"
        )


# ─────────────────────────────────────────────────────────────────────────
# Chunking
# ─────────────────────────────────────────────────────────────────────────

# A markdown ATX heading line: leading #'s then text. Captures the line so we
# can anchor a chunk to its source line (parity with ripgrep's line anchors).
_HEADING_RE = re.compile(r"^#{1,6}\s+\S")


def _chunk_markdown(raw: str, rel_path: str) -> list[dict]:
    """Split a markdown doc into heading-anchored chunks.

    Each chunk: {path, line, text}. A section longer than _MAX_CHARS is split
    into windows on paragraph boundaries. The heading text is folded into the
    chunk body so the section title is part of what gets embedded.
    """
    lines = raw.splitlines()
    sections: list[tuple[int, list[str]]] = []  # (start_line_1indexed, lines)
    cur_start = 1
    cur: list[str] = []
    for i, line in enumerate(lines, start=1):
        if _HEADING_RE.match(line) and cur:
            sections.append((cur_start, cur))
            cur_start = i
            cur = [line]
        else:
            if not cur:
                cur_start = i
            cur.append(line)
    if cur:
        sections.append((cur_start, cur))

    out: list[dict] = []
    for start, sec_lines in sections:
        text = "\n".join(sec_lines).strip()
        if len(text) < _MIN_CHARS:
            continue
        if len(text) <= _MAX_CHARS:
            out.append({"path": rel_path, "line": start, "text": _clean(text)})
            continue
        # Too long — window it on blank-line (paragraph) boundaries.
        for w_line, w_text in _window(sec_lines, start):
            if len(w_text) >= _MIN_CHARS:
                out.append({"path": rel_path, "line": w_line, "text": _clean(w_text)})
    return out


def _window(sec_lines: list[str], start_line: int) -> list[tuple[int, str]]:
    """Pack consecutive paragraphs into <=_MAX_CHARS windows, tracking line no."""
    windows: list[tuple[int, str]] = []
    buf: list[str] = []
    buf_start = start_line
    buf_len = 0
    for offset, line in enumerate(sec_lines):
        ln = start_line + offset
        if buf and buf_len + len(line) > _MAX_CHARS:
            windows.append((buf_start, "\n".join(buf).strip()))
            buf = []
            buf_len = 0
            buf_start = ln
        if not buf:
            buf_start = ln
        buf.append(line)
        buf_len += len(line) + 1
    if buf:
        windows.append((buf_start, "\n".join(buf).strip()))
    return windows


def _clean(text: str) -> str:
    """Collapse runs of blank lines so the embedded text is dense."""
    return re.sub(r"\n{3,}", "\n\n", text).strip()


# ─────────────────────────────────────────────────────────────────────────
# CLI — `python -m jarvis_voice.semantic_index [--force] [--query "..."]`
# ─────────────────────────────────────────────────────────────────────────


def _main() -> None:
    import argparse
    import sys
    import time

    logging.basicConfig(level=logging.INFO, format="%(message)s")
    ap = argparse.ArgumentParser(description="Build/query the JARVIS semantic index.")
    ap.add_argument("--vault", default=None, help="Vault path (default: <repo>/JARVIS).")
    ap.add_argument("--force", action="store_true", help="Re-embed every file.")
    ap.add_argument("--query", default=None, help="Run a query instead of building.")
    ap.add_argument("--top-k", type=int, default=5)
    args = ap.parse_args()

    # Default vault: repo root is two parents up from this file
    # (jarvis-voice/jarvis_voice/semantic_index.py → repo/jarvis-voice → repo).
    vault = Path(args.vault) if args.vault else Path(__file__).resolve().parents[2] / "JARVIS"
    si = SemanticIndex(vault)

    if args.query:
        for snip in si.search(args.query, top_k=args.top_k):
            print(f"{snip.path}:{snip.line}  {snip.text[:90].strip()}")
        return

    t = time.time()
    stats = si.build(force=args.force)
    print(f"built in {time.time() - t:.0f}s -> {stats}")
    if not stats.get("ok"):
        sys.exit(1)


if __name__ == "__main__":
    _main()
