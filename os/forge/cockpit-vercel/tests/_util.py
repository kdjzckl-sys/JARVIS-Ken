"""Shared test helpers. Run the suite with:

    python -I -B -m unittest discover -s os/forge/cockpit-vercel/tests -t os/forge/cockpit-vercel
"""
from __future__ import annotations

import datetime as dt
import json
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PKG = HERE.parent
if str(PKG) not in sys.path:
    sys.path.insert(0, str(PKG))
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import fake_sources  # noqa: E402
from exporter import export_snapshot as X  # noqa: E402
from exporter import sources as S  # noqa: E402

UTC = dt.timezone.utc


def fixed_now() -> dt.datetime:
    # Mid-afternoon ET on a weekday, so "today" windows are unambiguous.
    return dt.datetime(2026, 10, 22, 18, 30, 0, tzinfo=UTC)


def clean_guard(payload: bytes, repo: Path):
    """Stands in for the node guard where a test is not about the guard."""
    return "clean", []


def assert_no_canary(blob: bytes) -> None:
    """Raises AssertionError naming the canary KEY (never its value) on a leak."""
    text = blob.decode("utf-8", errors="replace").lower()
    hits = [k for k, v in fake_sources.CANARIES.items() if v.lower() in text]
    # Fragments too: a leak of half a name is still a leak.
    for frag in ("zyntrax", "marrowby", "quintavious", "larkspur", "quillmere", "canary"):
        if frag in text:
            hits.append(f"fragment:{frag}")
    if hits:
        raise AssertionError(f"canary leak: {sorted(set(hits))}")


class Tree:
    """A fake source tree plus an exporter state dir and sink, in a temp dir."""

    def __init__(self, now: dt.datetime | None = None, **kw):
        self.tmp = Path(tempfile.mkdtemp(prefix="cockpit-test-"))
        self.now = now or fixed_now()
        self.paths = fake_sources.build(self.tmp / "src", self.now, **kw)
        self.state = self.tmp / "state"
        self.sink = self.tmp / "sink"
        self.bus = self.tmp / "bus.jsonl"

    def args(self, *extra: str) -> list[str]:
        p = self.paths
        return ["--repo", str(p["repo"]), "--cc-state", str(p["cc_state"]), "--calendar-dir", str(p["calendar_dir"]),
                "--fomc", str(p["fomc"]), "--now", S.iso(self.now), *extra]

    def run(self, mode: str = "snapshot") -> int:
        return X.main(["run", "--mode", mode, *self.args(), "--sink", f"file:{self.sink}",
                       "--state-dir", str(self.state), "--escalate-to", str(self.bus)])

    def ctx(self) -> S.Ctx:
        p = self.paths
        return S.Ctx(root=p["repo"], now=self.now, cc_state=p["cc_state"], calendar_dir=p["calendar_dir"],
                     fomc_snapshot=p["fomc"])

    def snapshot(self) -> dict:
        return json.loads((self.sink / "snapshot.json").read_text(encoding="utf-8"))

    def heartbeat(self) -> dict:
        return json.loads((self.sink / "heartbeat.json").read_text(encoding="utf-8"))

    def cleanup(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)
