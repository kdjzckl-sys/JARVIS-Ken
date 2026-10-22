"""Test scaffolding. Every test gets its own temp state dir, a frozen clock, a
fake TOTP seed with its own counter file, a temp manifest, and temp decision /
board / baseline roots. Nothing touches %LOCALAPPDATA% or the repo.
CC_SRC (set by tests/mutants.py) points the suite at a mutated copy of src/."""
from __future__ import annotations

import base64
import datetime as dt
import hashlib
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
from command_channel import stepup  # noqa: E402

UTC = dt.timezone.utc
# Fake identities only. Never a real tenant, person or address.
TENANT = "11111111-1111-4111-8111-111111111111"
APPROVER = "22222222-2222-4222-8222-222222222222"
STRANGER = "33333333-3333-4333-8333-333333333333"
SHU_TENANT = "51f07c22-53b7-44df-b97c-a13261d71075"   # the built-in refused tenant (already public in the repo)
# A fake seed (base32 of 20 fixed test bytes). Never a real enrolment.
SEED = base64.b32encode(b"cc-test-seed-0000001").decode("ascii")
KEY = base64.b32decode(SEED)
OTHER_SEED = base64.b32encode(b"attacker-own-seed-01").decode("ascii")
# 2026-10-21 14:00 ET (EDT, UTC-4)
T0 = dt.datetime(2026, 10, 21, 18, 0, tzinfo=UTC)
STEP = dt.timedelta(seconds=stepup.STEP_S)
IDENTITIES = {"autoreply-email": ["me@example.com"],
              "autoreply-teams": ["aad:22222222-2222-4222-8222-222222222222"],
              "linkedin-exec": ["kenneth-test"]}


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


def code_at(t: dt.datetime, key: bytes = KEY) -> str:
    return stepup.totp_code(key, int(t.timestamp() // stepup.STEP_S))


class StateTest(unittest.TestCase):
    """Temp state dir, frozen clock, fake config, fake seed."""

    ENV = ("JARVIS_CC_STATE", "JARVIS_CC_POLICY", stepup.SEED_ENV, stepup.STATE_ENV)

    def setUp(self):
        from command_channel import lanes
        self.tmp = Path(tempfile.mkdtemp(prefix="cc-test-"))
        self._env = {k: os.environ.get(k) for k in self.ENV}
        os.environ["JARVIS_CC_STATE"] = str(self.tmp / "state")
        os.environ["JARVIS_CC_POLICY"] = str(HERE.parent / "config" / "ping_policy.json")
        os.environ[stepup.SEED_ENV] = SEED
        os.environ[stepup.STATE_ENV] = str(self.tmp / "teams" / "totp-state.json")
        stepup.forget_key()
        self.now = T0
        self._orig_now = c.now_utc
        self._orig_ping_now = ping._now
        c.now_utc = lambda: self.now
        ping._now = lambda: self.now
        self._lanes_attrs = {k: getattr(lanes, k) for k in
                             ("MANIFEST_PATH", "BOARD_RUNS", "BASELINE_ROOT", "DECISIONS", "AUDIT_DIRS")}
        mdir = self.tmp / "build"
        mdir.mkdir()
        (mdir / "code.py").write_text("print('the audited build')\n", encoding="utf-8")
        (mdir / "MANIFEST.sha256").write_bytes(
            f"{hashlib.sha256((mdir / 'code.py').read_bytes()).hexdigest()}  code.py\n".encode("ascii"))
        lanes.MANIFEST_PATH = mdir / "MANIFEST.sha256"
        lanes.BOARD_RUNS = self.tmp / "board" / "runs"
        lanes.DECISIONS = self.tmp / "decisions"          # never the repo's decisions/
        lanes.BASELINE_ROOT = self.tmp
        lanes.AUDIT_DIRS = (self.tmp / "audits",)
        self.write_config()

    def tearDown(self):
        from command_channel import lanes
        c.now_utc = self._orig_now
        ping._now = self._orig_ping_now
        for k, v in self._lanes_attrs.items():
            setattr(lanes, k, v)
        for k, v in self._env.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        stepup.forget_key()
        shutil.rmtree(self.tmp, ignore_errors=True)

    def state(self) -> Path:
        return c.state_dir()

    # ---------------------------------------------------------------- step-up

    def code(self) -> str:
        """A code for a step strictly later than any spent so far: advance the
        frozen clock one step, then read the code for 'now'."""
        self.now = self.now + STEP
        return code_at(self.now)

    def totp_state(self) -> dict:
        p = Path(os.environ[stepup.STATE_ENV])
        return json.loads(p.read_text("utf-8")) if p.exists() else {}

    # ---------------------------------------------------------------- config

    def write_config(self, **over):
        cfg = {"tenant_id": TENANT, "refused_tenant_ids": [],
               "approvers": {lane: [APPROVER] for lane in c.LANES}, "identities": IDENTITIES}
        cfg.update(over)
        (self.state() / "config.json").write_text(json.dumps(cfg), encoding="utf-8")

    def write_lane_config(self, cfg):
        d = self.state() / "lanes"
        d.mkdir(parents=True, exist_ok=True)
        (d / "config.json").write_text(json.dumps(cfg), encoding="utf-8")

    def write_baseline(self, per_day: int, days: int = 14, rel: str = "logs/linkedin-manual.jsonl",
                       end: dt.datetime = T0) -> str:
        """A measured log of manual LinkedIn actions: per_day rows on each of the
        `days` ET days before `end`."""
        p = self.tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        rows = []
        for k in range(1, days + 1):
            day = end - dt.timedelta(days=k)
            for j in range(per_day):
                rows.append(json.dumps({"channel": "linkedin",
                                        "sent_at": (day.replace(hour=15) + dt.timedelta(minutes=j)).isoformat()}))
        p.write_text("\n".join(rows) + "\n", encoding="utf-8")
        return rel

    def manifest_sha(self) -> str:
        from command_channel import lanes
        return hashlib.sha256(lanes.MANIFEST_PATH.read_bytes()).hexdigest()

    def audit_file(self, *lane_lines: str, name: str = "2026-10-21-test-audit.md") -> Path:
        d = self.tmp / "audits"
        d.mkdir(exist_ok=True)
        f = d / name
        f.write_text("# ultron audit (test fixture)\n" + "".join(f"{ln}\n" for ln in lane_lines), encoding="utf-8")
        return f

    def enable_lane(self, lane):
        from command_channel import lanes
        f = self.audit_file(f"cc-enable: {lane} manifest={self.manifest_sha()}", name=f"2026-10-21-{lane}.md")
        lanes.enable(lane, str(f))

    def board_decision(self, name="2026-10-22-linkedin-resume.md", body=None, run="2026-10-22-linkedin",
                       mtime: dt.datetime = None) -> Path:
        from command_channel import lanes
        (lanes.BOARD_RUNS / run).mkdir(parents=True, exist_ok=True)
        lanes.DECISIONS.mkdir(parents=True, exist_ok=True)
        f = lanes.DECISIONS / name
        f.write_text(body if body is not None else
                     f"# LinkedIn lane resume\n**Board:** board/runs/{run}\n**Ratified by:** Kenneth\n"
                     "The LinkedIn lane may resume.\n", encoding="utf-8")
        t = (mtime or (self.now + dt.timedelta(hours=1))).timestamp()
        os.utime(f, (t, t))
        return f
