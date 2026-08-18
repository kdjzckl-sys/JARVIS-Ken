"""Guard against agent-roster drift across the three registries.

Written 2026-08-17 after a ~19-day silent P0. The bus kept logging
`'Unknown agent: bmw'` (also midas, pagani) and the escalations blamed missing
Hermes profiles. The profiles were fine. The real cause: `config.yaml`'s
`agents:` block still listed only the original five (mercedes/aston/bugatti/
ferrari/lambo), so `SubagentClient.dispatch()` raised `KeyError` before Hermes
was ever reached. Auctus sourcing and the whole Alt. Ego content chain were
dead the entire time, and nothing failed loudly enough to notice.

Three registries have to agree, and none of them can see the other two:

  1. `.claude/agents/<code>.md`        — the agent exists at all
  2. `%LOCALAPPDATA%\\hermes\\profiles\\`— it can run on the *hermes* engine
  3. `config.yaml: agents:`            — allowlist gating hermes dispatch
     + `_CLAUDE_ONLY_AGENTS` (python)  — routes profile-less agents to *claude*
     + `$_ClaudeOnlyAgents` (_message.ps1) — same set, PowerShell side

The invariant, in one line: **every agent def must route to an engine that can
actually reach it.** A profiled agent needs an allowlist entry; a profile-less
one needs to be on both claude-only lists. Anything else is a dispatch that
dies on arrival, silently, in a background cron nobody reads.

`_message.ps1` already carried a "MUST stay in sync" comment. It had drifted
anyway — comments do not fail builds. This test does.

Run: rtk pytest jarvis-voice/tests/test_agent_roster_consistency.py
"""
from __future__ import annotations

import os
import re
from pathlib import Path

import pytest

from jarvis_voice.config import load_config
from jarvis_voice.subagent_client import _CLAUDE_ONLY_AGENTS, default_engine

REPO_ROOT = Path(__file__).resolve().parents[2]
AGENT_DEFS_DIR = REPO_ROOT / ".claude" / "agents"
MESSAGE_PS1 = REPO_ROOT / "bin" / "agents" / "_message.ps1"


def _agent_defs() -> set[str]:
    return {p.stem for p in AGENT_DEFS_DIR.glob("*.md")}


def _hermes_profiles() -> set[str]:
    """Profiles live under %LOCALAPPDATA%\\hermes, NOT ~/.hermes.

    Several in-repo comments still say ~/.hermes; that path is stale on this
    box. Skip rather than fail when the dir is absent so the suite still runs
    on a machine that has never installed Hermes.
    """
    local = os.environ.get("LOCALAPPDATA")
    if not local:
        pytest.skip("LOCALAPPDATA unset — not a Windows box with Hermes installed")
    root = Path(local) / "hermes" / "profiles"
    if not root.is_dir():
        pytest.skip(f"no Hermes profile dir at {root}")
    return {p.name for p in root.iterdir() if p.is_dir()}


def _allowlist() -> set[str]:
    return set(load_config(REPO_ROOT / "jarvis-voice" / "config.yaml").agents)


def _powershell_claude_only() -> set[str]:
    txt = MESSAGE_PS1.read_text(encoding="utf-8")
    m = re.search(r"_ClaudeOnlyAgents = @\((.*?)\n\)", txt, re.S)
    assert m, f"could not find $_ClaudeOnlyAgents literal in {MESSAGE_PS1}"
    return set(re.findall(r'"([a-z-]+)"', m.group(1)))


def test_profiled_agents_are_allowlisted() -> None:
    """A Hermes profile is useless if config.yaml gates the dispatch.

    This is the exact bmw/midas/pagani failure.
    """
    missing = sorted((_agent_defs() & _hermes_profiles()) - _allowlist())
    assert not missing, (
        f"{missing} have Hermes profiles but are absent from config.yaml's "
        "`agents:` block, so dispatch raises KeyError: Unknown agent. "
        "Add them to that block (it is an allowlist — provider/model there are "
        "documentation only; Hermes owns the real config)."
    )


def test_profileless_agents_route_to_claude() -> None:
    """No Hermes profile means the hermes engine can never serve them."""
    missing = sorted((_agent_defs() - _hermes_profiles()) - _CLAUDE_ONLY_AGENTS)
    assert not missing, (
        f"{missing} have no Hermes profile but are not in _CLAUDE_ONLY_AGENTS, "
        "so default_engine() sends them to hermes — dead on arrival."
    )


def test_claude_only_lists_agree_across_languages() -> None:
    """The python and PowerShell copies must be the same set.

    They are two hand-maintained literals in two languages with no shared
    source. Drift here is silent until a dispatch dies.
    """
    drift = sorted(_powershell_claude_only() ^ _CLAUDE_ONLY_AGENTS)
    assert not drift, (
        f"claude-only list drift between _message.ps1 and subagent_client.py: "
        f"{drift}"
    )


def test_allowlist_entries_all_have_profiles() -> None:
    """The inverse leak: allowlisted, routed to hermes, no profile to run."""
    orphans = sorted(_allowlist() - _hermes_profiles())
    assert not orphans, (
        f"{orphans} are allowlisted in config.yaml but have no Hermes profile; "
        "dispatch clears the gate and then fails downstream."
    )


def test_every_agent_def_reaches_a_live_engine() -> None:
    """End-to-end statement of the invariant, per agent."""
    profiles = _hermes_profiles()
    allowlist = _allowlist()
    broken: list[str] = []
    for agent in sorted(_agent_defs()):
        engine = default_engine(agent)
        if engine == "hermes" and (agent not in profiles or agent not in allowlist):
            broken.append(f"{agent} -> hermes (profile={agent in profiles}, "
                          f"allowlisted={agent in allowlist})")
    assert not broken, "agents routed to an engine that cannot serve them: " + "; ".join(broken)
