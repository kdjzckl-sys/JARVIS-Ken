"""Voice-side create / assign / remove / run / list for the repo-root goals/ layer.

This is the Python twin of the cockpit's `jarvis-ui/apps/web/lib/goalsWrite.ts`.
Both write the SAME plain-text goal-file shape that the authoritative PowerShell
harness (`bin/loops/lib/goals-lib.ps1`, shared by the nightly goal-runner and the
reaper) reads. Frontmatter is line-oriented `key: value` (NOT fenced YAML), so we
edit it line-by-line to match `goals-lib.ps1`'s regexes — a divergent writer would
make the runner disagree with the board about "done". Kept deliberately decoupled
from the cockpit (no HTTP round-trip) so voice goal control works even when the
Next.js app is down.

Writes are atomic (temp file + os.replace on the same volume), matching the
contract in `bin/loops/gates/_atomic_json.py`: UTF-8, LF newlines, no BOM.
"""
from __future__ import annotations

import os
import re
import subprocess
import time
from datetime import date
from pathlib import Path
from typing import Optional

_VALID_STATUS = {"active", "paused", "blocked", "done"}
_RUN_LOCK_TTL_S = 30 * 60  # per-slug spawn debounce (see run_goal) [Ultron 2026-07-11 P2-2]


def _one_line(s: str) -> str:
    """Collapse CR/LF + whitespace runs to one space. Goal files are line-oriented
    frontmatter, so a newline in an interpolated value would inject a frontmatter
    line (e.g. a shadow `owner:` that defeats the fleet allowlist). Every
    single-line value written into the file passes through this. [Ultron P2-1]"""
    return re.sub(r"\s+", " ", s or "").strip()


class GoalError(Exception):
    """A user-facing goal operation failure (spoken back verbatim)."""


# ── paths ────────────────────────────────────────────────────────────────────

def _goals_dir(repo: Path) -> Path:
    return repo / "goals"


def _goal_path(repo: Path, slug: str) -> Path:
    return _goals_dir(repo) / f"{slug}.md"


# ── slug / validation ────────────────────────────────────────────────────────

def slugify(title: str) -> str:
    s = title.lower()
    s = re.sub(r"[^a-z0-9\s-]", "", s)
    s = re.sub(r"\s+", "-", s)
    s = re.sub(r"-+", "-", s).strip("-")
    return s[:60]


def is_valid_slug(slug: str) -> bool:
    return bool(re.fullmatch(r"[a-z0-9][a-z0-9-]*", slug or "")) and ".." not in slug and len(slug) <= 60


def fleet_codenames(repo: Path) -> set[str]:
    """Every dispatchable agent — the `.claude/agents/*.md` stems (stark included).
    Mirrors `lib/fleet.ts`; this is the owner-validation set."""
    d = repo / ".claude" / "agents"
    out: set[str] = set()
    try:
        for f in d.iterdir():
            if f.suffix == ".md" and f.stem.lower() not in ("readme", "template"):
                out.add(f.stem.lower())
    except OSError:
        pass
    return out


# ── atomic write + frontmatter editing ───────────────────────────────────────

def _atomic_write(path: Path, body: str) -> None:
    tmp = f"{path}.tmp-{os.getpid()}"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(body)
    os.replace(tmp, path)  # atomic on the same filesystem


def _read_goal(repo: Path, slug: str) -> str:
    if not is_valid_slug(slug):
        raise GoalError("that goal name isn't valid.")
    p = _goal_path(repo, slug)
    try:
        text = p.read_text(encoding="utf-8")
    except OSError:
        raise GoalError(f"I couldn't find a goal called {slug}.")
    return text[1:] if text and text[0] == "﻿" else text


def _upsert_field(text: str, name: str, value: str) -> str:
    lines = text.split("\n")
    key_re = re.compile(rf"^{re.escape(name)}:\s*", re.IGNORECASE)
    for i, ln in enumerate(lines):
        if key_re.match(ln):
            lines[i] = f"{name}: {value}"
            return "\n".join(lines)
    # Insert at the end of the frontmatter block (title + following key: lines).
    title_idx = next((i for i, ln in enumerate(lines) if re.match(r"^#\s*Goal:", ln, re.I)), -1)
    insert_at = 0 if title_idx < 0 else title_idx + 1
    while (
        insert_at < len(lines)
        and re.match(r"^[A-Za-z][\w-]*:\s*", lines[insert_at])
        and not re.match(r"^\s*-\s*\[", lines[insert_at])
    ):
        insert_at += 1
    lines.insert(insert_at, f"{name}: {value}")
    return "\n".join(lines)


# ── read / find ──────────────────────────────────────────────────────────────

def list_goals(repo: Path) -> list[dict]:
    """Active goals as {slug, title, owner, status, done, total}."""
    out: list[dict] = []
    try:
        files = sorted(_goals_dir(repo).glob("*.md"))
    except OSError:
        return out
    for p in files:
        if p.name == "README.md":
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except OSError:
            continue
        title_m = re.search(r"^#\s*Goal:\s*(.+?)\s*$", text, re.M)
        owner_m = re.search(r"^owner:\s*(.+?)\s*$", text, re.M)
        status_m = re.search(r"^status:\s*(.+?)\s*$", text, re.M)
        done = len(re.findall(r"(?im)^\s*-\s*\[x\]", text))
        total = done + len(re.findall(r"(?m)^\s*-\s*\[ \]", text))
        out.append({
            "slug": p.stem,
            "title": title_m.group(1) if title_m else p.stem,
            "owner": owner_m.group(1).strip() if owner_m else None,
            "status": status_m.group(1).strip() if status_m else "unknown",
            "done": done,
            "total": total,
        })
    return out


def find_goal(repo: Path, ref: str) -> tuple[Optional[str], list[str]]:
    """Resolve a spoken goal reference to a slug. Returns (slug|None, candidates).

    Match order: exact slug → slug substring → title substring → token overlap.
    `candidates` is populated when the match is ambiguous so the caller can ask.
    """
    ref = (ref or "").strip().lower()
    if not ref:
        return None, []
    goals = list_goals(repo)
    by_slug = {g["slug"].lower(): g["slug"] for g in goals}
    if ref in by_slug:
        return by_slug[ref], []

    ref_slug = slugify(ref)
    subs = [g["slug"] for g in goals if ref_slug and ref_slug in g["slug"].lower()]
    if len(subs) == 1:
        return subs[0], []
    if len(subs) > 1:
        return None, subs

    title_hits = [g["slug"] for g in goals if ref in (g["title"] or "").lower()]
    if len(title_hits) == 1:
        return title_hits[0], []
    if len(title_hits) > 1:
        return None, title_hits

    ref_tokens = {t for t in re.split(r"[^a-z0-9]+", ref) if len(t) > 2}
    scored: list[tuple[int, str]] = []
    for g in goals:
        hay = f"{g['slug']} {g['title']}".lower()
        score = sum(1 for t in ref_tokens if t in hay)
        if score:
            scored.append((score, g["slug"]))
    scored.sort(reverse=True)
    if len(scored) == 1 or (len(scored) > 1 and scored[0][0] > scored[1][0]):
        return scored[0][1], []
    if scored:
        return None, [s for _, s in scored]
    return None, []


# ── mutations ────────────────────────────────────────────────────────────────

def create_goal(
    repo: Path,
    *,
    title: str,
    owner: str,
    gate_command: Optional[str] = None,
    review: str = "once",
    checklist: Optional[list[str]] = None,
) -> str:
    title = _one_line(title or "")
    if not title:
        raise GoalError("what should the goal be, sir?")
    owner = (owner or "").lower().strip()
    if owner not in fleet_codenames(repo):
        raise GoalError(f"{owner or 'that'} isn't an agent on the fleet.")
    review = "weekly" if review == "weekly" else "once"
    if gate_command:
        gate_command = _one_line(gate_command)
        if "`" in gate_command:
            raise GoalError("the gate command can't contain a backtick, sir.")

    items = [_one_line(s) for s in (checklist or []) if s.strip()]
    if not gate_command and not items:
        items = [title]  # a checklist goal needs at least one open box

    base = slugify(title) or "goal"
    slug = base
    n = 2
    while _goal_path(repo, slug).exists() or (_goals_dir(repo) / "done" / f"{slug}.md").exists():
        slug = f"{base}-{n}"
        n += 1

    gate_line = f"cmd `{gate_command.strip()}` exits 0" if gate_command else "checklist"
    fm = [f"# Goal: {title}", f"owner: {owner}", f"gate: {gate_line}", "status: active", f"review: {review}"]
    boxes = "\n".join(f"- [ ] {i}" for i in items)
    body = "\n".join(fm) + "\n\nCreated via voice.\n\n" + boxes + "\n"

    _goals_dir(repo).mkdir(parents=True, exist_ok=True)
    _atomic_write(_goal_path(repo, slug), body)
    return slug


def assign_goal(repo: Path, slug: str, owner: str) -> None:
    owner = (owner or "").lower().strip()
    if owner not in fleet_codenames(repo):
        raise GoalError(f"{owner or 'that'} isn't an agent on the fleet.")
    text = _read_goal(repo, slug)
    _atomic_write(_goal_path(repo, slug), _upsert_field(text, "owner", owner))


def set_status(repo: Path, slug: str, status: str) -> None:
    status = (status or "").lower().strip()
    if status not in _VALID_STATUS or status == "done":
        raise GoalError("status must be active, paused, or blocked.")
    text = _read_goal(repo, slug)
    _atomic_write(_goal_path(repo, slug), _upsert_field(text, "status", status))


def remove_goal(repo: Path, slug: str) -> None:
    """Archive to goals/done/ (reversible), mirroring goal-reap's retire."""
    text = _read_goal(repo, slug)
    text = _upsert_field(text, "status", "done")
    text = _upsert_field(text, "completed", date.today().isoformat())
    done_dir = _goals_dir(repo) / "done"
    done_dir.mkdir(parents=True, exist_ok=True)
    _atomic_write(done_dir / f"{slug}.md", text)
    try:
        _goal_path(repo, slug).unlink()
    except OSError:
        pass


def run_goal(repo: Path, slug: str) -> None:
    """Fire `goal-runner.ps1 -Live -Only <slug>` detached. `slug` is validated and
    passed as an argv entry (not a shell string), so injection is impossible."""
    if not is_valid_slug(slug) or not _goal_path(repo, slug).exists():
        raise GoalError(f"I couldn't find a goal called {slug}.")
    # Per-slug spawn debounce — one paid runner per goal per window, so repeated
    # utterances don't fan out N concurrent loops. [Ultron 2026-07-11 P2-2]
    lock_dir = repo / "runtime" / "goal-locks"
    lock = lock_dir / f"{slug}.lock"
    try:
        if time.time() - lock.stat().st_mtime < _RUN_LOCK_TTL_S:
            raise GoalError(f"the {slug} loop is already running, sir.")
    except FileNotFoundError:
        pass
    try:
        lock_dir.mkdir(parents=True, exist_ok=True)
        lock.write_text(str(time.time()), encoding="utf-8")
    except OSError:
        pass  # lock is best-effort; never block a run on a failed lock write
    runner = repo / "bin" / "loops" / "goal-runner.ps1"
    flags = 0
    if os.name == "nt":
        flags = getattr(subprocess, "DETACHED_PROCESS", 0) | getattr(subprocess, "CREATE_NO_WINDOW", 0)
    subprocess.Popen(
        ["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(runner),
         "-Live", "-Only", slug],
        cwd=str(repo),
        stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        creationflags=flags,
        close_fds=True,
    )
