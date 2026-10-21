#!/usr/bin/env python3
"""os/recall.py -- deterministic per-OS recall for the seats.

Class C: no model, no network, no key. Read-only -- it never writes a file.

Usage:
    python os/recall.py <os-id> "<query>" [--k 8] [--days N]

Corpus for an OS (from os/<id>/os.json):
    os/<id>/**/*.md                      the OS's own folder (incl. MEMORY.md)
    <each area>/**/*.md                  its areas
    JARVIS/wiki/raw/agents/<agent>/*.md  briefs from every roster agent

Two rankers fused by Reciprocal Rank Fusion (k=60, the canonical constant --
same scheme as jarvis_voice/hybrid_retriever.py, which this tool deliberately
mirrors so a semantic ranker can slot in later without changing the interface):
    A: chunk-level term scoring, idf-weighted, with a whole-phrase bonus
    B: file-level aggregate with a recency boost (newer floats; MEMORY.md boosted)

Exit codes: 0 ok (even with zero hits), 2 unknown OS / bad manifest.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WIKI_AGENTS = ROOT / "JARVIS" / "wiki" / "raw" / "agents"

MAX_FILE_BYTES = 1_500_000
MAX_FILES = 5000
MAX_CHUNKS_PER_FILE = 400
RRF_K = 60
SNIPPET_CHARS = 280

_STOP = {
    "the", "a", "an", "and", "or", "of", "to", "in", "on", "for", "is", "it",
    "at", "by", "be", "as", "are", "was", "with", "this", "that", "from",
}

_token_re = re.compile(r"[a-z0-9]+")


def _tokens(text: str) -> list[str]:
    out = []
    for t in _token_re.findall(text.lower()):
        if len(t) < 2 or t in _STOP:
            continue
        if len(t) > 3 and t.endswith("s"):
            t = t[:-1]
        out.append(t)
    return out


def _load_manifest(os_id: str) -> dict:
    p = ROOT / "os" / os_id / "os.json"
    if not p.is_file():
        sys.exit(2)
    try:
        return json.loads(p.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as e:
        print(f"bad manifest {p}: {e}", file=sys.stderr)
        sys.exit(2)


def _corpus_roots(os_id: str, manifest: dict) -> list[Path]:
    roots = [ROOT / "os" / os_id]
    for area in manifest.get("areas", []):
        path = area["path"] if isinstance(area, dict) else area
        roots.append(ROOT / path)
    for agent in manifest.get("agents", []):
        aid = agent["id"] if isinstance(agent, dict) else agent
        roots.append(WIKI_AGENTS / aid)
    return [r for r in roots if r.is_dir()]


def _collect(roots: list[Path]) -> list[Path]:
    files: list[Path] = []
    seen: set[Path] = set()
    for root in roots:
        for p in sorted(root.rglob("*.md")):
            if p in seen:
                continue
            seen.add(p)
            try:
                if p.stat().st_size > MAX_FILE_BYTES:
                    continue
            except OSError:
                continue
            files.append(p)
            if len(files) >= MAX_FILES:
                return files
    return files


def _chunks(path: Path):
    """Yield (start_line, text) per blank-line-separated block."""
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return
    line = 1
    count = 0
    for block in re.split(r"\n\s*\n", text):
        n_lines = block.count("\n") + 1
        stripped = block.strip()
        if len(stripped) >= 25:
            yield line, stripped
            count += 1
            if count >= MAX_CHUNKS_PER_FILE:
                return
        line += n_lines + 1


def main() -> int:
    ap = argparse.ArgumentParser(description="Per-OS recall (Class C, read-only)")
    ap.add_argument("os_id", help="auctus | altego | career | forge | self")
    ap.add_argument("query")
    ap.add_argument("--k", type=int, default=8)
    ap.add_argument("--days", type=int, default=0, help="only files touched in the last N days")
    args = ap.parse_args()

    try:  # PS 5.1 consoles default to cp1252; never die on a snippet glyph
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass

    manifest = _load_manifest(args.os_id)
    roots = _corpus_roots(args.os_id, manifest)
    files = _collect(roots)
    now = time.time()
    if args.days > 0:
        cutoff = now - args.days * 86400
        files = [f for f in files if f.stat().st_mtime >= cutoff]

    qtokens = _tokens(args.query)
    qphrase = " ".join(args.query.lower().split())
    if not qtokens:
        print("query has no searchable terms")
        return 0

    # Pass 1: chunks + document frequency
    chunks: list[tuple[Path, int, str, dict]] = []  # path, line, text, tf
    df: dict[str, int] = {}
    for f in files:
        for line, text in _chunks(f):
            tf: dict[str, int] = {}
            for t in _tokens(text):
                tf[t] = tf.get(t, 0) + 1
            chunks.append((f, line, text, tf))
            for t in set(tf) & set(qtokens):
                df[t] = df.get(t, 0) + 1
    n = max(len(chunks), 1)
    idf = {t: math.log(1 + n / df[t]) for t in df}

    # Ranker A: chunk-level
    a_scores: list[tuple[int, float]] = []
    for i, (_f, _line, text, tf) in enumerate(chunks):
        s = sum(idf[t] * min(tf.get(t, 0), 3) for t in qtokens if t in idf)
        if s > 0 and qphrase in " ".join(text.lower().split()):
            s += 2 * sum(idf.get(t, 0) for t in qtokens)
        if s > 0:
            a_scores.append((i, s))
    a_rank = [i for i, _ in sorted(a_scores, key=lambda x: -x[1])[:60]]

    # Ranker B: file-level aggregate x recency, represented by its best chunk
    f_best: dict[Path, tuple[float, int]] = {}  # path -> (file score, best chunk idx)
    f_sum: dict[Path, float] = {}
    for i, s in a_scores:
        f = chunks[i][0]
        f_sum[f] = f_sum.get(f, 0.0) + s
        if f not in f_best or s > f_best[f][0]:
            f_best[f] = (s, i)
    b_scored = []
    for f, total in f_sum.items():
        age_days = max((now - f.stat().st_mtime) / 86400, 0)
        boost = 1.3 if f.name == "MEMORY.md" else 1.0
        b_scored.append((f_best[f][1], total * boost / (1 + age_days / 45)))
    b_rank = [i for i, _ in sorted(b_scored, key=lambda x: -x[1])[:60]]

    # RRF fusion
    fused: dict[int, float] = {}
    for rank_list in (a_rank, b_rank):
        for pos, i in enumerate(rank_list):
            fused[i] = fused.get(i, 0.0) + 1 / (RRF_K + pos + 1)
    top = sorted(fused, key=lambda i: -fused[i])[: args.k]

    print(f"recall [{args.os_id}] \"{args.query}\" -- {len(files)} files, {len(chunks)} chunks, {len(roots)} roots")
    if not top:
        print("no hits")
        return 0
    for i in top:
        f, line, text, _tf = chunks[i]
        try:
            rel = f.relative_to(ROOT)
        except ValueError:
            rel = f
        stamp = time.strftime("%Y-%m-%d", time.localtime(f.stat().st_mtime))
        snippet = " ".join(text.split())
        if len(snippet) > SNIPPET_CHARS:
            snippet = snippet[: SNIPPET_CHARS - 1] + "…"
        print(f"\n{rel}:{line}  ({stamp})\n  {snippet}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
