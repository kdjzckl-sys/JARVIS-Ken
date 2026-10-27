"""ram-floor tests. Run: py -3 -I bin/tests/test_ram_floor.py   (Class C; no agents launched)"""
import importlib.util
import io
import json
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "bin" / "agents" / "ram-floor.py"
spec = importlib.util.spec_from_file_location("ram_floor", SCRIPT)
rf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rf)

CFG = {"floor_mb": 1500, "wait_s": 45, "poll_s": 5}


def reader(*values):
    it = iter(values)
    last = [values[-1]]

    def read():
        try:
            last[0] = next(it)
        except StopIteration:
            pass
        return last[0]
    return read


class Decide(unittest.TestCase):
    def setUp(self):
        self.slept = []

    def sleep(self, s):
        self.slept.append(s)

    def test_above_floor_allows_without_waiting(self):
        self.assertEqual(rf.decide("Agent", CFG, reader(4000), self.sleep), (True, 4000, 0))
        self.assertEqual(self.slept, [])

    def test_exactly_at_floor_allows(self):
        self.assertTrue(rf.decide("Agent", CFG, reader(1500), self.sleep)[0])

    def test_below_floor_whole_window_refuses(self):
        ok, fm, waited = rf.decide("Workflow", CFG, reader(1000), self.sleep)
        self.assertEqual((ok, fm, waited), (False, 1000, 45))
        self.assertEqual(sum(self.slept), 45)

    def test_recovers_mid_wait_allows(self):
        ok, fm, waited = rf.decide("Task", CFG, reader(900, 1200, 1600), self.sleep)
        self.assertEqual((ok, fm, waited), (True, 1600, 10))

    def test_other_tools_never_checked(self):
        boom = mock.Mock(side_effect=AssertionError("read called"))
        self.assertEqual(rf.decide("Bash", CFG, boom, self.sleep), (True, -1, 0))

    def test_zero_wait_refuses_immediately(self):
        cfg = dict(CFG, wait_s=0)
        self.assertEqual(rf.decide("Agent", cfg, reader(100), self.sleep), (False, 100, 0))


class Hook(unittest.TestCase):
    def run_hook(self, stdin, free, cfg=CFG):
        err = io.StringIO()
        with mock.patch.object(rf, "free_mb", return_value=free), \
                mock.patch.object(rf, "config", return_value=cfg), \
                mock.patch.object(rf.time, "sleep"), \
                mock.patch.object(rf, "log") as lg, \
                mock.patch.object(sys, "stdin", io.StringIO(stdin)), \
                mock.patch.object(sys, "stderr", err), \
                mock.patch.object(sys, "argv", ["ram-floor.py"]):
            code = rf.main()
        return code, err.getvalue(), lg

    def test_refuse_exits_2_with_reason(self):
        code, err, lg = self.run_hook(json.dumps({"tool_name": "Agent", "session_id": "abcdef123"}), 900)
        self.assertEqual(code, 2)
        self.assertIn("900 MB", err)
        self.assertIn("Do NOT retry", err)
        self.assertTrue(lg.call_args[0][0].startswith("REFUSE tool=Agent free=900"))

    def test_allow_exits_0_and_logs_ids(self):
        code, err, lg = self.run_hook(json.dumps({"tool_name": "Workflow", "agent_id": "a1", "agent_type": "stark"}), 3000)
        self.assertEqual((code, err), (0, ""))
        self.assertIn("agent=a1 type=stark", lg.call_args[0][0])

    def test_bad_stdin_fails_open(self):
        code, _, lg = self.run_hook("{not json", 100)
        self.assertEqual(code, 0)
        self.assertIn("FAULT", lg.call_args[0][0])

    def test_crash_fails_open(self):
        with mock.patch.object(rf, "decide", side_effect=RuntimeError("x")):
            code, _, lg = self.run_hook(json.dumps({"tool_name": "Agent"}), 100)
        self.assertEqual(code, 0)
        self.assertIn("FAULT", lg.call_args[0][0])

    def test_non_agent_tool_passes(self):
        code, _, _ = self.run_hook(json.dumps({"tool_name": "Bash"}), 10)
        self.assertEqual(code, 0)


class Config(unittest.TestCase):
    def test_shipped_config_parses(self):
        c = json.loads((ROOT / "bin" / "agents" / "ram-floor.json").read_text(encoding="utf-8"))
        self.assertEqual(c["floor_mb"], 1500)

    def test_bad_values_fall_back(self):
        with mock.patch.object(rf, "CONFIG") as p, mock.patch.object(rf, "log"):
            p.read_text.return_value = json.dumps({"floor_mb": "lots", "wait_s": -3})
            self.assertEqual(rf.config(), rf.DEFAULTS)


class RunnerDeferrals(unittest.TestCase):
    def test_counts_only_ram_floor_deferrals(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "usage.log"
            p.write_text("\n".join([
                "2026-10-28T02:00:00 agent=bmw status=deferred reason=ram_floor free=900 floor=1500",
                "2026-10-28T02:05:00 agent=bmw status=deferred reason=ram_floor free=800 floor=1500",
                "2026-10-28T02:10:00 agent=extro status=deferred reason=ram_floor free=700 floor=1500",
                "2026-10-28T02:15:00 agent=dyno status=deferred reason=commit_pressure commit=96",
                "2026-10-28T02:20:00 agent=bmw status=ok cost=1.20",
            ]), encoding="utf-8")
            self.assertEqual(rf.runner_deferrals(p), {"bmw": 2, "extro": 1})

    def test_missing_log(self):
        self.assertEqual(rf.runner_deferrals(Path("C:/nonexistent/usage.log")), {})


class SeatPaths(unittest.TestCase):
    """route.py / fleet.py / keeper all open seats; all three now read the same floor."""

    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(ROOT / "bin" / "agents"))
        sys.path.insert(0, str(ROOT / "os" / "forge" / "keeper"))
        import fleet
        import keeper
        cls.fleet, cls.keeper = fleet, keeper

    def test_seat_room(self):
        f = self.fleet
        self.assertEqual(f.seat_room(1499, 1500, None), 0)
        self.assertEqual(f.seat_room(1500, 1500, None), 1)
        self.assertEqual(f.seat_room(2899, 1500, None), 1)
        self.assertEqual(f.seat_room(2900, 1500, None), 2)
        self.assertEqual(f.seat_room(350, 1500, None), 0)  # the old route.py guard let this one open

    def test_commit_pressure_blocks_even_with_free_ram(self):
        f = self.fleet
        self.assertEqual(f.seat_room(4000, 1500, 98.7), 0)  # 10-27 15:35: commit 29.7/30.1 GB
        self.assertEqual(f.seat_room(4000, 1500, 95.0), 0)
        self.assertEqual(f.seat_room(4000, 1500, 94.9), 2)

    def test_commit_pct_reads(self):
        cp = self.fleet.commit_pct()
        self.assertTrue(cp is None or 0 < cp <= 100, cp)

    def test_floor_files_agree(self):
        self.assertEqual(self.fleet.ram_floor_mb(), 1500)
        self.assertEqual(self.keeper.revive_mb(), 1500)
        self.assertEqual(rf.config()["floor_mb"], 1500)
        self.assertEqual(self.fleet.RAM_FLOOR_FILE.resolve(), self.keeper.RAM_FLOOR_FILE.resolve())

    def test_route_refuses_under_floor(self):
        src = (ROOT / "bin" / "agents" / "route.py").read_text(encoding="utf-8")
        self.assertIn("fleet.seat_room(fm) < 1", src)
        self.assertNotIn("fm < fleet.MB_PER_SESSION", src)


class EndToEnd(unittest.TestCase):
    """The real script in a real subprocess, the way Claude Code calls it. Floor forced to a value the
    box can't meet, wait 0, so the refusal path runs against the live GlobalMemoryStatusEx read."""

    def test_live_refusal_and_allow(self):
        import os
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            cfg, logf = Path(d) / "floor.json", Path(d) / "floor.log"
            env = dict(os.environ, RAM_FLOOR_CONFIG=str(cfg), RAM_FLOOR_LOG=str(logf))
            for floor, want in ((10 ** 7, 2), (1, 0)):
                cfg.write_text(json.dumps({"floor_mb": floor, "wait_s": 0, "poll_s": 1}), encoding="utf-8")
                p = subprocess.run([sys.executable, "-I", str(SCRIPT)], input=json.dumps({"tool_name": "Agent"}),
                                   capture_output=True, text=True, timeout=30, env=env)
                self.assertEqual(p.returncode, want, p.stderr)
            rows = logf.read_text(encoding="utf-8").splitlines()
            self.assertEqual([r.split()[1] for r in rows], ["REFUSE", "ALLOW"])


if __name__ == "__main__":
    unittest.main(verbosity=1)
