"""Walls hold the line: every OS seat's deny list is absolute, denies the kernel,
and never denies the seat its own folder. Deterministic, Class C, no model.

Why absolute: "./x" is relative to the session's CURRENT dir (a Bash `cd` silently
voids every wall), and a single-segment "./memory.md" matches at any depth, which
denied all five os/<id>/MEMORY.md. Live proof: 10/10 on a claude -p matrix,
2026-10-02, from the repo root and from a subfolder.

Run: py -m pytest -q bin/tests/test_walls.py
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "bin" / "agents"))
import fleet  # noqa: E402

ANCHOR = fleet.repo_anchor()


def _deny(oid: str) -> list[str]:
    return json.loads((REPO / "os" / oid / "walls.settings.json").read_text(encoding="utf-8"))["permissions"]["deny"]


def _covers(rules: list[str], rel: str) -> bool:
    target = "%s/%s" % (ANCHOR, rel)
    for r in rules:
        body = r[len("Edit("):-1]
        if body == target or (body.endswith("/**") and target.startswith(body[:-2])):
            return True
    return False


def test_generated_matches_disk():
    for oid in fleet.OS_IDS:
        assert _deny(oid) == fleet.walls(oid)["permissions"]["deny"], "%s walls stale: run fleet.py --sync-os-ai" % oid


def test_every_rule_is_absolute():
    for oid in fleet.OS_IDS:
        for r in _deny(oid):
            if r == "Edit(%s)" % fleet.AUTO_MEMORY:
                continue
            assert r.startswith("Edit(%s/" % ANCHOR), "%s: unanchored rule %s" % (oid, r)


def test_kernel_denied_everywhere():
    for oid in fleet.OS_IDS:
        rules = _deny(oid)
        for rel in ("compass.md", "memory.md", "decisions/x.md", "routing/policy.json", "os/%s/os.json" % oid):
            assert _covers(rules, rel), "%s can write %s" % (oid, rel)


def test_own_memory_open_and_other_os_closed():
    for oid in fleet.OS_IDS:
        rules = _deny(oid)
        assert not _covers(rules, "os/%s/MEMORY.md" % oid), "%s is walled out of its own memory" % oid
        for other in fleet.OS_IDS:
            if other != oid:
                assert _covers(rules, "os/%s/MEMORY.md" % other), "%s can write %s's memory" % (oid, other)
