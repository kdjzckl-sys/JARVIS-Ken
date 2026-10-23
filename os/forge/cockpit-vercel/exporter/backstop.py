"""Backstop scan of the literal snapshot bytes (ruling, Enforcement 3).

Two checks, both must pass:
  1. The revolver egress guard (bin/revolver/guard-payload.mjs): credential and
     PII rules plus the identity denylist built from areas/network and the
     pipeline store. Exit 0 clean, 2 blocked, anything else = blocked.
  2. Exact-substring markers built from live Class A stores: deals.json titles
     and channel values, the suppression list, contact names under
     areas/network/contacts, and today's calendar titles.

This is the BACKSTOP. The schema is the primary control: a hit here means the
schema has a hole, and the push is refused. Nothing in this module ever returns
or logs a marker's text: verdicts carry rule ids and per-source counts only.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import shutil
import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable

from . import sources as S

MIN_MARKER = 5
GUARD_TIMEOUT_S = 90


def _vocab() -> str:
    """Every token the closed schema can put on the wire, lowercased and joined.
    A marker that is a substring of this vocabulary cannot be told apart from
    structure, so it is skipped (and counted) rather than blocking every push."""
    words: set[str] = {"true", "false", "null"}

    def walk(node: Any) -> None:
        if isinstance(node, dict):
            for k, v in node.items():
                if k == "properties" and isinstance(v, dict):
                    words.update(x.lower() for x in v.keys())
                if k == "enum" and isinstance(v, list):
                    words.update(str(x).lower() for x in v)
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)

    walk(S.SCHEMA)
    walk(json.loads((S.HERE.parent / "schema" / "heartbeat.schema.json").read_text(encoding="utf-8")))
    return "\n".join(sorted(words))


VOCAB = _vocab()


@dataclass
class Markers:
    by_source: dict[str, set[str]] = field(default_factory=dict)
    skipped_vocab: int = 0
    problems: list[str] = field(default_factory=list)

    def add(self, source: str, raw: Any) -> None:
        if not isinstance(raw, str):
            return
        m = " ".join(raw.split()).strip().lower()
        if len(m) < MIN_MARKER or not re.search(r"[a-z0-9]{3}", m):
            return
        if m in VOCAB:
            self.skipped_vocab += 1
            return
        self.by_source.setdefault(source, set()).add(m)

    def count(self) -> int:
        return sum(len(v) for v in self.by_source.values())


def _leaves(node: Any, depth: int = 0) -> Iterable[str]:
    if depth > 6:
        return
    if isinstance(node, str):
        yield node
    elif isinstance(node, dict):
        for v in node.values():
            yield from _leaves(v, depth + 1)
    elif isinstance(node, list):
        for v in node:
            yield from _leaves(v, depth + 1)


def build_markers(cx: S.Ctx) -> Markers:
    mk = Markers()
    deals = cx.p("areas/auctus/lambo/deals.json")
    if deals.is_file():
        try:
            raw = S.read_json(deals)
            rows = raw.get("deals") if isinstance(raw, dict) else raw
            for r in rows or []:
                if not isinstance(r, dict):
                    continue
                mk.add("deals", r.get("title"))
                mk.add("deals", r.get("subtitle"))
                for leaf in _leaves(r.get("channels")):
                    mk.add("deals", leaf)
        except Exception as exc:
            mk.problems.append(f"deals: {type(exc).__name__}")
    else:
        mk.problems.append("deals: missing")
    sup = cx.p("areas/auctus/cruise/suppression.txt")
    if sup.is_file():
        for line in sup.read_text(encoding="utf-8-sig", errors="replace").splitlines():
            mk.add("suppression", line.split("#", 1)[0])
    else:
        mk.problems.append("suppression: missing")
    contacts = cx.p("areas/network/contacts")
    if contacts.is_dir():
        for f in contacts.glob("*.md"):
            stem = f.stem
            if re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)+", stem, re.I):
                mk.add("contacts", " ".join(stem.split("-")))
    else:
        mk.problems.append("contacts: missing")
    _, events = S.calendar_events(cx)
    today = S.et_date(cx.now)
    for e in events:
        try:
            if S.et_date(S.parse_any(e.get("start"))) == today:
                mk.add("calendar", e.get("title"))
        except Exception:
            continue
    return mk


@dataclass
class Verdict:
    ok: bool
    code: str                     # none | backstop_hit | guard_unavailable
    guard_rules: list[str] = field(default_factory=list)
    marker_hits: dict[str, int] = field(default_factory=dict)
    markers_built: int = 0
    skipped_vocab: int = 0
    problems: list[str] = field(default_factory=list)

    def summary(self) -> dict:
        """Safe to log: rule ids and counts, no marker text, no payload."""
        return {"ok": self.ok, "code": self.code, "guard_rules": sorted(set(self.guard_rules)),
                "marker_hits": self.marker_hits, "markers_built": self.markers_built,
                "skipped_vocab": self.skipped_vocab, "problems": self.problems}


def run_guard(payload: bytes, repo: Path) -> tuple[str, list[str]]:
    """-> ("clean" | "blocked" | "unavailable", rule ids)."""
    node = shutil.which("node")
    shim = repo / "bin" / "revolver" / "guard-payload.mjs"
    if node is None or not shim.is_file():
        return "unavailable", []
    try:
        r = subprocess.run([node, str(shim), "--max-chars", str(len(payload) + 1024)], input=payload,
                           capture_output=True, timeout=GUARD_TIMEOUT_S, cwd=str(repo))
    except (OSError, subprocess.TimeoutExpired):
        return "unavailable", []
    try:
        v = json.loads(r.stdout.decode("utf-8", errors="replace"))
    except Exception:
        return "unavailable", []
    rules = [str(f.get("rule")) for f in v.get("findings") or [] if isinstance(f, dict)]
    if r.returncode == 2:
        # a real block wins over everything, so it still escalates as backstop_hit (ultron 10-22 R-3)
        return "blocked", rules
    if v.get("denylistProblems"):
        # a denylist that failed to build is a thinner guard; never call it clean (ultron 10-22 P3-4)
        return "unavailable", rules
    if r.returncode == 0 and v.get("ok") is True:
        return "clean", rules
    return "unavailable", rules


def scan(payload: bytes, cx: S.Ctx, guard=run_guard, repo: Path = S.CODE_REPO) -> Verdict:
    text = payload.decode("utf-8").lower()
    mk = build_markers(cx)
    hits = {src: sum(1 for m in ms if m in text) for src, ms in mk.by_source.items()}
    hits = {k: v for k, v in hits.items() if v}
    state, rules = guard(payload, repo)
    v = Verdict(ok=False, code="none", guard_rules=rules, marker_hits=hits, markers_built=mk.count(),
                skipped_vocab=mk.skipped_vocab, problems=mk.problems)
    if hits or state == "blocked":
        v.code = "backstop_hit"
    elif state != "clean":
        v.code = "guard_unavailable"
    else:
        v.ok = True
    return v


def escalation_line(v: Verdict, now: dt.datetime) -> dict:
    """Bus `escalate` record. Counts and rule ids only: the hit itself is Class A."""
    parts = []
    if v.marker_hits:
        parts.append("markers " + ", ".join(f"{k}={n}" for k, n in sorted(v.marker_hits.items())))
    if v.guard_rules:
        parts.append("guard rules " + ", ".join(sorted(set(v.guard_rules))))
    return {
        "id": "escalate-cockpit-" + now.strftime("%Y%m%d%H%M%S"),
        "ts": S.iso(now),
        "type": "escalate",
        "from": "cockpit-exporter",
        "severity": "P1",
        "surface": "cockpit-vercel",
        "headline": ("cockpit exporter refused the push: backstop hit (" + "; ".join(parts or ["unspecified"]) +
                     "). The closed schema has a hole. Nothing left the box."),
        "brief": "os/forge/audits/2026-10-21-cockpit-offbox-state-classes.md",
    }
