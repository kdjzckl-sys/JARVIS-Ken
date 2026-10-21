"""Test scaffolding. Every test gets its own temp state dir and a frozen clock.
CC_SRC (set by tests/mutants.py) points the suite at a mutated copy of src/."""
from __future__ import annotations

import datetime as dt
import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = Path(os.environ.get("CC_SRC") or (HERE.parent / "src")).resolve()
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from command_channel import common as c  # noqa: E402
from command_channel import ping  # noqa: E402

UTC = dt.timezone.utc
# Fake identities only. Never a real tenant, person or address.
TENANT = "11111111-1111-4111-8111-111111111111"
APPROVER = "22222222-2222-4222-8222-222222222222"
STRANGER = "33333333-3333-4333-8333-333333333333"
SHU_TENANT = "51f07c22-53b7-44df-b97c-a13261d71075"   # the built-in refused tenant (already public in the repo)
# 2026-10-21 14:00 ET (EDT, UTC-4)
T0 = dt.datetime(2026, 10, 21, 18, 0, tzinfo=UTC)


def email_payload(**kw):
    p = {"channel": "email", "to": "pat@example.com", "as_identity": "me@example.com",
         "subject": "Re: Thursday", "body": "Thursday at 3 works. See you then."}
    p.update(kw)
    return p


def linkedin_payload(**kw):
    p = {"channel": "linkedin", "action": "message", "target_url": "https://www.linkedin.com/in/example-person",
         "as_identity": "kenneth-test", "text": "Thanks for the note. Happy to talk next week."}
    p.update(kw)
    return p


class StateTest(unittest.TestCase):
    """Temp state dir, frozen clock, fake config."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="cc-test-"))
        self._env = {k: os.environ.get(k) for k in ("JARVIS_CC_STATE", "JARVIS_CC_POLICY")}
        os.environ["JARVIS_CC_STATE"] = str(self.tmp / "state")
        os.environ["JARVIS_CC_POLICY"] = str(HERE.parent / "config" / "ping_policy.json")
        self.now = T0
        self._orig_now = c.now_utc
        self._orig_ping_now = ping._now
        c.now_utc = lambda: self.now
        ping._now = lambda: self.now
        self.write_config()

    def tearDown(self):
        c.now_utc = self._orig_now
        ping._now = self._orig_ping_now
        for k, v in self._env.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        shutil.rmtree(self.tmp, ignore_errors=True)

    def state(self) -> Path:
        return c.state_dir()

    def write_config(self, **over):
        cfg = {"tenant_id": TENANT, "refused_tenant_ids": [],
               "approvers": {lane: [APPROVER] for lane in c.LANES}}
        cfg.update(over)
        (self.state() / "config.json").write_text(json.dumps(cfg), encoding="utf-8")

    def write_lane_config(self, cfg):
        d = self.state() / "lanes"
        d.mkdir(parents=True, exist_ok=True)
        (d / "config.json").write_text(json.dumps(cfg), encoding="utf-8")

    def enable_lane(self, lane):
        from command_channel import lanes
        d = self.tmp / "audits"
        d.mkdir(exist_ok=True)
        f = d / f"2026-10-21-{lane}.md"
        f.write_text("# ultron audit (test fixture)\n", encoding="utf-8")
        orig = lanes.AUDIT_DIRS
        lanes.AUDIT_DIRS = (d,)
        try:
            lanes.enable(lane, str(f))
        finally:
            lanes.AUDIT_DIRS = orig
