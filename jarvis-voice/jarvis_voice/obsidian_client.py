"""Obsidian client — searches the inner JARVIS vault for context.

The inner vault at <repo_root>/JARVIS/ contains two cloned AI-agent skill
repos (obsidian-mind, obsidian-second-brain) plus Kenneth's own notes.
This module retrieves top snippets matching a query, which get prepended
as context to Hermes dispatches.

Why ripgrep vs. embeddings:
  - Zero install footprint (Hermes installer already brought it down via winget).
  - Fast on thousands of markdown files (~10–30 ms on this vault).
  - Returns line+file anchors so the agent can cite back to source.
  - Trade-off: keyword-only — synonyms and paraphrases miss. Acceptable v1.

When ripgrep is missing or the vault is empty, the client soft-fails to an
empty context (the dispatch still goes through, just without grounding).
"""
from __future__ import annotations

import logging
import os
import re
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

log = logging.getLogger("jarvis_voice.obsidian_client")


@dataclass(frozen=True)
class VaultSnippet:
    path: str        # relative to vault root, forward-slashed
    line: int
    text: str


class ObsidianClient:
    """Read-only ripgrep wrapper over the inner Obsidian vault."""

    def __init__(self, vault_path: Path, *, rg_exe: Optional[str] = None) -> None:
        self.vault_path = Path(vault_path)
        self._rg = rg_exe or self._discover_rg()
        if self._rg is None:
            log.warning(
                "ripgrep not found; Obsidian context retrieval will be a no-op. "
                "Install via `winget install BurntSushi.ripgrep.MSVC`."
            )
        elif not self.vault_path.is_dir():
            log.warning(
                "Obsidian vault path does not exist: %s. Context retrieval is a no-op.",
                self.vault_path,
            )

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def search(
        self,
        query: str,
        *,
        top_k: int = 5,
    ) -> list[VaultSnippet]:
        """Return top_k unique-line snippets ranked by keyword overlap.

        Returns an empty list when ripgrep isn't installed, the vault is
        missing, or the query has no significant keywords.
        """
        if self._rg is None or not self.vault_path.is_dir():
            return []
        keywords = _extract_keywords(query)
        if not keywords:
            return []
        pattern = "|".join(re.escape(w) for w in keywords)
        cmd = [
            self._rg,
            "--type", "md",
            "-i",                  # case-insensitive
            "-n",                  # line numbers
            "--no-heading",
            "--max-count=4",       # cap per file so one chatty note can't dominate
            pattern,
            str(self.vault_path),
        ]
        try:
            proc = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=15,
                encoding="utf-8",
                errors="replace",
            )
        except (subprocess.TimeoutExpired, OSError):
            log.exception("ripgrep failed; returning empty context.")
            return []
        # rg exits 1 on "no matches" — that's expected, not an error.
        if proc.returncode not in (0, 1):
            log.warning("ripgrep exit %d: %s", proc.returncode, (proc.stderr or "")[:200])
            return []
        snippets = self._parse(proc.stdout)
        # Re-rank: most distinct keyword hits first; then prefer Kenneth's own
        # knowledge over the cloned skill-repo reference material; then shorter
        # (denser) lines. Path rank keeps obsidian-mind / obsidian-second-brain
        # boilerplate from crowding out his actual notes on a keyword collision.
        scored = sorted(
            snippets,
            key=lambda s: (
                -sum(1 for w in keywords if w.lower() in s.text.lower()),
                _path_rank(s.path),
                len(s.text),
            ),
        )
        return scored[:top_k]

    def context_block(self, query: str, *, top_k: int = 5) -> str:
        """Format snippets for direct injection into an LLM prompt.

        Empty string when there's no useful context — the caller can then
        append it unconditionally without polluting prompts on irrelevant
        tasks.
        """
        snippets = self.search(query, top_k=top_k)
        if not snippets:
            return ""
        # Snippet paths are vault-root-relative (see _parse). The dispatch
        # subprocess runs from a neutral cwd (%TEMP%, so CLAUDE.md never
        # auto-injects), so a relative path would NOT resolve there — that was
        # ferrari's "unable to access wiki/..." on 2026-06-20. Hand the agent
        # the absolute path to READ, and keep the clean vault-relative path for
        # the inline CITATION. No cwd dependency, security posture unchanged.
        vault_root = self.vault_path.resolve()
        lines = [
            "[Relevant context from JARVIS vault — open the absolute (read:) path; "
            "cite the vault-relative path inline when used]"
        ]
        for s in snippets:
            preview = s.text.strip()[:300]
            sp = Path(s.path)
            abs_path = (sp if sp.is_absolute() else vault_root / sp).resolve()
            lines.append(
                f"- {s.path}:{s.line} (read: {abs_path.as_posix()}) | {preview}"
            )
        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Internals
    # ------------------------------------------------------------------

    def _discover_rg(self) -> Optional[str]:
        on_path = shutil.which("rg")
        if on_path:
            return on_path
        # winget drops it here; the installer didn't add it to PATH.
        winget = Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "WinGet" / "Packages"
        if winget.exists():
            for rg in winget.rglob("rg.exe"):
                return str(rg)
        return None

    def _parse(self, raw: str) -> list[VaultSnippet]:
        out: list[VaultSnippet] = []
        # rg --no-heading lines look like:
        #   <path>:<line>:<text>
        # On Windows, path contains a drive letter (C:\), so we can't just
        # split on the first colon — split from the right after grabbing
        # the line+text suffix.
        line_re = re.compile(r"^(?P<path>.+?):(?P<line>\d+):(?P<text>.*)$")
        for raw_line in raw.splitlines():
            m = line_re.match(raw_line)
            if not m:
                continue
            path = m.group("path")
            try:
                # On Windows the drive-letter colon would normally trip
                # the split above, but the regex is greedy enough to handle it.
                rel = Path(path).resolve().relative_to(self.vault_path.resolve())
                rel_str = str(rel).replace("\\", "/")
            except (ValueError, OSError):
                rel_str = path
            out.append(VaultSnippet(
                path=rel_str,
                line=int(m.group("line")),
                text=m.group("text").strip(),
            ))
        return out


# ─────────────────────────────────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────────────────────────────────


_STOPWORDS = frozenset({
    "the","a","an","and","or","but","if","then","is","are","was","were",
    "be","been","being","have","has","had","do","does","did","will","would",
    "should","could","may","might","must","can","shall","of","in","on","to",
    "for","with","as","by","at","from","into","onto","off","out","up","down",
    "this","that","these","those","it","its","i","me","my","you","your",
    "we","our","they","their","them","what","which","who","when","where",
    "why","how","find","research","draft","tell","ask","get","let","please",
    "about","over","under","than","so","not","no","yes","also","just",
})


def _extract_keywords(query: str) -> list[str]:
    """Significant query words (≥3 chars, not stopwords)."""
    raw = re.findall(r"[a-zA-Z][a-zA-Z0-9_-]{2,}", query.lower())
    return [w for w in raw if w not in _STOPWORDS]


# Cloned AI-agent skill repos living inside the vault — reference material, not
# Kenneth's knowledge. Sink them below his own notes on a keyword tie.
_REFERENCE_DIRS = ("obsidian-mind", "obsidian-second-brain")


def _path_rank(path: str) -> int:
    """0 = Kenneth's own knowledge (wiki/areas/journal/decisions); 2 = skill-repo
    reference clones. Lower sorts first."""
    p = path.lower()
    return 2 if any(d in p for d in _REFERENCE_DIRS) else 0
