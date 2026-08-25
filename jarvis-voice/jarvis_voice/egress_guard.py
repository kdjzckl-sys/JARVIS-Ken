"""Egress screening for the live Hermes lane.

Context (2026-08-23). `bin/revolver/lib/guard.mjs` was written as the fail-closed
gate for the revolver's open lane. It is a good guard. It was also wired into
exactly one caller -- the revolver itself, which is staged, unratified, holds no
keys and carries no traffic. The lane that actually moves bytes is

    jarvis-voice -> subagent_client.dispatch() -> Hermes -> NVIDIA / Gemini / Mistral

and that lane had no egress screening whatsoever. The guard existed on the lane
that was cold and not on the lane that was hot.

That matters more than it sounds, because `dispatch()` does not send the user's
task -- it sends the task PLUS an inlined block of vault context (past briefs,
decisions, area state, ICP docs). The payload is therefore routinely far more
sensitive than whatever was typed, and by COUNCIL.md section 2's own definition
most of it is Class A.

This module puts the same rules on the live lane. It shells out to
`bin/revolver/guard-payload.mjs` rather than reimplementing them: a second copy
of a security rule set is a second copy that drifts, and the drifted one is
always the one in production.

Failure policy
--------------
Fail-closed, but NOT fail-broken. If node is missing, the shim errors, or the
scan times out, `scan()` reports `ok=False` with `degraded=True`. The caller's
correct response is to route that dispatch to the Anthropic lane (the claude
engine), not to raise: the agent still runs, it just runs somewhere Class A is
allowed to go. A guard whose failure mode is "the fleet stops" gets switched
off within a day, and a guard that is off is worth nothing.

Kill switch: set JARVIS_EGRESS_GUARD=off. It is deliberately loud in the log,
because an egress guard that can be disabled quietly is decorative.
"""

from __future__ import annotations

import json
import logging
import os
import shutil
import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from typing import List

log = logging.getLogger(__name__)

# repo root: jarvis-voice/jarvis_voice/egress_guard.py -> ../../
_REPO_ROOT = Path(__file__).resolve().parents[2]
_SHIM = _REPO_ROOT / "bin" / "revolver" / "guard-payload.mjs"

# The revolver caps payloads at 60k chars because a free chamber's context
# window is the binding constraint there. On this lane size is not the
# sensitivity question -- an 80k vault dump is not more Class A than a 50k one,
# and letting the size rule dominate would reroute nearly every dispatch for the
# wrong reason. Content rules decide; size is left to the timeout and the model.
_MAX_CHARS = 2_000_000

_TIMEOUT_S = 30


@dataclass
class Verdict:
    """Result of screening one outbound payload."""

    ok: bool
    findings: List[dict] = field(default_factory=list)
    warnings: List[dict] = field(default_factory=list)
    chars: int = 0
    denylist_terms: int = 0
    denylist_problems: List[str] = field(default_factory=list)
    degraded: bool = False   # the guard could not run; treat as a block
    disabled: bool = False   # kill switch engaged

    @property
    def rules(self) -> List[str]:
        return [f.get("rule", "?") for f in self.findings]

    @property
    def warn_rules(self) -> List[str]:
        return [w.get("rule", "?") for w in self.warnings]


def _disabled() -> bool:
    return os.environ.get("JARVIS_EGRESS_GUARD", "").strip().lower() in {"off", "0", "false", "no"}


def scan(payload: str) -> Verdict:
    """Screen one outbound payload. Never raises."""
    if _disabled():
        log.warning(
            "EGRESS GUARD DISABLED via JARVIS_EGRESS_GUARD -- third-party "
            "dispatch is unscreened for this run",
        )
        return Verdict(ok=True, disabled=True)

    if not _SHIM.is_file():
        log.error("egress guard shim missing at %s -- treating as blocked", _SHIM)
        return Verdict(ok=False, degraded=True,
                       findings=[{"rule": "guard.missing", "why": f"shim not found: {_SHIM}"}])

    node = shutil.which("node")
    if not node:
        log.error("node not on PATH -- egress guard cannot run, treating as blocked")
        return Verdict(ok=False, degraded=True,
                       findings=[{"rule": "guard.nonode", "why": "node not on PATH"}])

    try:
        proc = subprocess.run(
            [node, str(_SHIM), "--max-chars", str(_MAX_CHARS)],
            input=payload,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=_TIMEOUT_S,
            cwd=str(_REPO_ROOT),
        )
    except subprocess.TimeoutExpired:
        log.error("egress guard timed out after %ss -- treating as blocked", _TIMEOUT_S)
        return Verdict(ok=False, degraded=True,
                       findings=[{"rule": "guard.timeout", "why": f"scan exceeded {_TIMEOUT_S}s"}])
    except OSError as e:
        log.error("egress guard failed to launch: %s -- treating as blocked", e)
        return Verdict(ok=False, degraded=True,
                       findings=[{"rule": "guard.launch", "why": str(e)}])

    try:
        d = json.loads(proc.stdout or "{}")
    except json.JSONDecodeError:
        log.error("egress guard returned unparseable output (exit %s) -- treating as blocked",
                  proc.returncode)
        return Verdict(ok=False, degraded=True,
                       findings=[{"rule": "guard.output", "why": "unparseable verdict"}])

    v = Verdict(
        ok=bool(d.get("ok")),
        findings=d.get("findings") or [],
        warnings=d.get("warnings") or [],
        chars=int(d.get("chars") or 0),
        denylist_terms=int(d.get("denylistTerms") or 0),
        denylist_problems=d.get("denylistProblems") or [],
    )
    # A denylist that failed to build is a thinner guard. Say so out loud --
    # this is the exact failure that would make everything look fine.
    for p in v.denylist_problems:
        log.warning("egress guard denylist problem: %s", p)
    return v
