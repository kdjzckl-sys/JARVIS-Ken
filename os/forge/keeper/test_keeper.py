"""keeper tests. Run: py -3 -I os/forge/keeper/test_keeper.py   (Class C, no processes touched)

Regression for 2026-10-27: `status` printed `alive` for 8/8 tracked PIDs that Win32_Process no
longer listed, because it fell back to the state file's last-tick `state` when the live check failed.
"""
import contextlib
import datetime as dt
import io
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import keeper  # noqa: E402

T = dt.datetime(2026, 10, 27, 12, 30, 0)
PIDS = [37788, 29880, 35016, 29672, 16220, 24052, 17440, 36704]


def entry(pid, state="alive", typ="seat", start="2026-10-27T00:05:00"):
    return {"type": typ, "pid": pid, "start": start, "state": state, "lastSeen": "2026-10-27T00:10:00"}


class ShownState(unittest.TestCase):
    def test_live_process_is_alive(self):
        self.assertEqual(keeper.shown_state(entry(1), True), "alive")

    def test_dead_process_last_seen_alive_is_dead(self):
        self.assertEqual(keeper.shown_state(entry(1, "alive"), False), "DEAD")

    def test_other_states_pass_through_when_not_running(self):
        for s in ("reviving", "held", "exited"):
            self.assertEqual(keeper.shown_state(entry(1, s), False), s)

    def test_missing_state(self):
        self.assertEqual(keeper.shown_state({"type": "seat", "pid": 1}, False), "?")


class Alive(unittest.TestCase):
    def test_pid_gone(self):
        self.assertFalse(keeper.alive(entry(37788), {}, "X"))

    def test_pid_reused_by_another_process(self):
        procs = {37788: {"pid": 37788, "start": "2026-10-27T11:00:00"}}
        self.assertFalse(keeper.alive(entry(37788), procs, "X"))

    def test_same_pid_same_start(self):
        procs = {37788: {"pid": 37788, "start": "2026-10-27T00:05:00"}}
        self.assertTrue(keeper.alive(entry(37788), procs, "X"))


class TickWarning(unittest.TestCase):
    def test_never_ticked(self):
        self.assertIn("never recorded", keeper.tick_warning({}, T))

    def test_stale(self):
        w = keeper.tick_warning({"lastTick": "2026-10-27T00:10:00"}, T)
        self.assertIn("740 min ago", w)

    def test_fresh(self):
        self.assertIsNone(keeper.tick_warning({"lastTick": "2026-10-27T12:28:00"}, T))


class StatusReplay(unittest.TestCase):
    """The exact 10-27 picture: 8 entries saved as alive by the 00:10 tick, none of them running."""

    def run_status(self, procs, state):
        out = io.StringIO()
        with mock.patch.object(keeper, "load_state", return_value=state), \
                mock.patch.object(keeper, "processes", return_value=procs), \
                mock.patch.object(keeper, "free_mb", return_value=1155), \
                mock.patch.object(keeper, "power_ok", return_value=True), \
                mock.patch.object(keeper, "single_instance", return_value=object()), \
                mock.patch.object(keeper, "now", return_value=T), \
                contextlib.redirect_stdout(out):
            self.assertEqual(keeper.status(), 0)
        return out.getvalue()

    def state(self):
        return {"kept": {"S%d" % p: entry(p) for p in PIDS}, "history": {}, "released": [],
                "lastTick": "2026-10-27T00:10:00"}

    def test_all_dead_prints_dead_not_alive(self):
        text = self.run_status({}, self.state())
        rows = [ln for ln in text.splitlines() if ln.startswith("  seat")]
        self.assertEqual(len(rows), 8)
        for ln in rows:
            self.assertIn("DEAD", ln)
            self.assertNotIn(" alive ", ln)
        self.assertIn("WARNING: last tick", text)

    def test_one_live_one_dead(self):
        st = self.state()
        procs = {PIDS[0]: {"pid": PIDS[0], "start": "2026-10-27T00:05:00"}}
        text = self.run_status(procs, st)
        live = [ln for ln in text.splitlines() if "pid=%d" % PIDS[0] in ln][0]
        dead = [ln for ln in text.splitlines() if "pid=%d" % PIDS[1] in ln][0]
        self.assertIn(" alive ", live)
        self.assertIn("DEAD", dead)


if __name__ == "__main__":
    unittest.main(verbosity=1)
