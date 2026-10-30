"""keeper tests. Run: py -3 -I os/forge/keeper/test_keeper.py   (Class C, no processes touched)

Regression for 2026-10-27: `status` printed `alive` for 8/8 tracked PIDs that Win32_Process no
longer listed, because it fell back to the state file's last-tick `state` when the live check failed.

Regression for 2026-10-28: handoff.py relays and keeper.tick() both reopened a crashed thread with
`claude --resume`, so one crash gave two tabs on one transcript. Handoff wins (HandoffOwnsReopen).
"""
import contextlib
import datetime as dt
import io
import json
import os
import sys
import tempfile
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


# --- handoff vs keeper: one reopen per thread ---------------------------------------------------

SID = "fa220b4c-8a1a-429a-ad8a-f9773b55fd25"     # the kernel thread with a crash relay armed on 10-28
TICK = dt.datetime(2026, 10, 28, 21, 0, 0)
BOOT = dt.datetime(2026, 10, 26, 23, 4, 58)
RELAY_PID, RELAY_START = 26544, dt.datetime(2026, 10, 28, 20, 0, 55)
SHELL_PID, SHELL_START = 33768, "2026-10-28T19:23:40"


def filetime(local_naive: dt.datetime) -> int:
    """Inverse of keeper.filetime_local: what handoff.proc_start records."""
    u = local_naive.astimezone(dt.timezone.utc)
    return int((u - dt.datetime(1601, 1, 1, tzinfo=dt.timezone.utc)).total_seconds() * 10_000_000)


def dead_tab() -> dict:
    """A crashed tab: claude gone, its powershell still up (the case the keeper revives)."""
    return {"type": "tab", "sessionId": SID, "pid": 31416, "start": "2026-10-28T19:23:49",
            "shellPid": SHELL_PID, "shellStart": SHELL_START, "cwd": "C:\\x", "name": "jarvis-47",
            "state": "alive", "lastSeen": "2026-10-28T20:58:00"}


def base_procs(relay: bool = True, relay_start: dt.datetime = RELAY_START) -> dict:
    p = {SHELL_PID: {"pid": SHELL_PID, "name": "powershell.exe", "start": SHELL_START, "cmd": "powershell"},
         900: {"pid": 900, "name": "WindowsTerminal.exe", "start": "2026-10-27T08:00:00", "cmd": "wt"}}
    if relay:
        p[RELAY_PID] = {"pid": RELAY_PID, "name": "pythonw.exe", "start": relay_start.isoformat(timespec="seconds"),
                        "cmd": "pythonw handoff.py _relay " + SID}
    return p


class HandoffOwnsReopen(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.hand = Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)

    def flag(self, **kw):
        d = {"sid": SID, "pid": 31416, "mode": "crash", "armedAt": "2026-10-28T20:00:55",
             "relayPid": RELAY_PID, "relayStart": filetime(RELAY_START)}
        d.update(kw)
        d = {k: v for k, v in d.items() if v is not None}
        (self.hand / ("relay-%s.json" % SID[:8])).write_text(json.dumps(d), encoding="utf-8")

    def last_open(self, sid: str, at: dt.datetime):
        f = self.hand / "last-open"
        f.write_text(sid, encoding="utf-8")
        os.utime(f, (at.timestamp(), at.timestamp()))

    def tick(self, procs, entry=None, ticks=1):
        st = {"kept": {SID: entry or dead_tab()}, "history": {}, "released": []}
        logs, revive = [], mock.Mock(return_value=None)
        with mock.patch.object(keeper, "HANDOFF", self.hand), \
                mock.patch.object(keeper, "single_instance", return_value=object()), \
                mock.patch.object(keeper, "load_state", return_value=st), \
                mock.patch.object(keeper, "save_state"), \
                mock.patch.object(keeper, "processes", return_value=procs), \
                mock.patch.object(keeper, "boot_time", return_value=BOOT), \
                mock.patch.object(keeper, "now", return_value=TICK), \
                mock.patch.object(keeper, "free_mb", return_value=6000), \
                mock.patch.object(keeper, "revive_mb", return_value=1500), \
                mock.patch.object(keeper, "power_ok", return_value=False), \
                mock.patch.object(keeper, "revive", revive), \
                mock.patch.object(keeper, "log", side_effect=logs.append), \
                mock.patch.object(keeper.time, "sleep"):
            for _ in range(ticks):
                self.assertEqual(keeper.tick(), 0)
        return revive, logs, st

    # the control: the same crash with no handoff in play IS revived, so a skip below is the fix, not luck
    def test_control_crash_without_relay_is_revived(self):
        revive, logs, _ = self.tick(base_procs(relay=False))
        revive.assert_called_once()
        self.assertTrue(any(ln.startswith("REVIVE tab " + SID) for ln in logs))

    def test_live_relay_blocks_revive(self):
        self.flag()
        revive, logs, st = self.tick(base_procs())
        revive.assert_not_called()
        self.assertTrue(any(ln.startswith("HANDOFF " + SID) and str(RELAY_PID) in ln for ln in logs))
        self.assertIn(SID, st["kept"], "handoff owning the reopen must not drop the entry")

    def test_handoff_line_logged_once_across_ticks(self):
        self.flag()
        revive, logs, _ = self.tick(base_procs(), ticks=3)
        revive.assert_not_called()
        self.assertEqual(sum(ln.startswith("HANDOFF ") for ln in logs), 1)

    def test_dead_relay_process_does_not_block(self):
        self.flag()
        revive, _, _ = self.tick(base_procs(relay=False))
        revive.assert_called_once()

    def test_recycled_relay_pid_does_not_block(self):
        self.flag()
        revive, _, _ = self.tick(base_procs(relay_start=RELAY_START + dt.timedelta(hours=1)))
        revive.assert_called_once()

    def test_flag_for_another_sid_does_not_block(self):
        self.flag(sid="fa220b4c-0000-0000-0000-000000000000")
        revive, _, _ = self.tick(base_procs())
        revive.assert_called_once()

    def test_relay_starting_blocks_then_expires(self):
        self.flag(relayPid=None, relayStart=None, armedAt=(TICK - dt.timedelta(seconds=30)).isoformat())
        revive, _, _ = self.tick(base_procs(relay=False))
        revive.assert_not_called()
        self.flag(relayPid=None, relayStart=None, armedAt=(TICK - dt.timedelta(minutes=10)).isoformat())
        revive, _, _ = self.tick(base_procs(relay=False))
        revive.assert_called_once()

    def test_just_reopened_by_handoff_blocks(self):
        """The relay deletes its flag the moment it launches; the resumed claude registers seconds later."""
        self.last_open(SID, TICK - dt.timedelta(minutes=1))
        revive, logs, _ = self.tick(base_procs(relay=False))
        revive.assert_not_called()
        self.assertTrue(any("handoff reopened it" in ln for ln in logs))

    def test_old_handoff_open_does_not_block(self):
        self.last_open(SID, TICK - dt.timedelta(minutes=keeper.REVIVE_GRACE_MIN + 1))
        revive, _, _ = self.tick(base_procs(relay=False))
        revive.assert_called_once()

    def test_last_open_of_another_thread_does_not_block(self):
        self.last_open("0538e7c6-4652-4a9f-bf48-d978bc106598", TICK - dt.timedelta(minutes=1))
        revive, _, _ = self.tick(base_procs(relay=False))
        revive.assert_called_once()

    def test_seat_with_a_session_file_and_relay_is_left_to_handoff(self):
        self.flag()
        seat = {"type": "seat", "agent": "anvil", "os": "forge", "sessionId": SID, "pid": 10428,
                "start": "2026-10-28T23:34:50", "shellPid": None, "shellStart": None, "state": "alive",
                "lastSeen": "2026-10-28T20:58:00"}
        revive, _, _ = self.tick(base_procs(), entry=seat)
        revive.assert_not_called()


class DiscoverSeatSession(unittest.TestCase):
    SEAT_CMD = 'claude --agent anvil --settings C:\\w.json --name ANVIL "brief"'

    def live(self, sessions):
        procs = {10428: {"pid": 10428, "ppid": 6856, "name": "claude.exe", "start": "2026-10-28T23:34:50",
                         "cmd": self.SEAT_CMD}}
        with mock.patch.object(keeper, "session_files", return_value=sessions):
            return keeper.discover(procs)

    def test_seat_carries_its_session_id_when_claude_wrote_one(self):
        got = self.live({10428: {"pid": 10428, "sessionId": SID, "kind": "interactive"}})
        self.assertEqual(got["ANVIL"]["sessionId"], SID)
        self.assertEqual(got["ANVIL"]["type"], "seat")

    def test_seat_opened_from_inside_claude_has_none(self):
        self.assertIsNone(self.live({})["ANVIL"]["sessionId"])


class ProcessTable(unittest.TestCase):
    """The Win32 process table that replaced `powershell Get-CimInstance` (10-29: the first scheduled tick
    timed out at 60 s on CIM at ~350 MB free). Reads the real table; touches no process."""

    def test_real_table_has_this_process_with_start_and_parent(self):
        procs = keeper.processes()
        me = procs.get(os.getpid())
        self.assertIsNotNone(me)
        self.assertTrue(me["name"].lower().startswith("python"))
        self.assertRegex(me["start"], r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d$")
        self.assertIn(me["ppid"], procs)

    def test_command_line_read_for_claude_names_only(self):
        with mock.patch.object(keeper, "_CMD_FOR", ("python.exe", "pythonw.exe")):
            me = keeper.processes()[os.getpid()]
        self.assertIn("test_keeper", me["cmd"] or "")
        self.assertIsNone(keeper.processes()[os.getpid()]["cmd"])

    def test_snapshot_without_this_process_refuses(self):
        with mock.patch.object(keeper, "_snapshot", return_value={4: (0, "System")}):
            with self.assertRaises(OSError):
                keeper.processes()

    def test_tick_on_a_broken_table_decides_nothing(self):
        st = {"kept": {SID: dead_tab()}, "history": {}, "released": []}
        revive = mock.Mock(return_value=None)
        with mock.patch.object(keeper, "single_instance", return_value=object()), \
                mock.patch.object(keeper, "load_state", return_value=st), \
                mock.patch.object(keeper, "save_state") as save, \
                mock.patch.object(keeper, "_snapshot", side_effect=OSError("snapshot failed")), \
                mock.patch.object(keeper, "revive", revive):
            with self.assertRaises(OSError):
                keeper.tick()
        revive.assert_not_called()
        save.assert_not_called()

    def test_boot_time_is_in_the_past(self):
        b = keeper.boot_time()
        self.assertIsNotNone(b)
        self.assertLess(b, dt.datetime.now())


class FiletimeBridge(unittest.TestCase):
    def test_round_trip(self):
        t = dt.datetime(2026, 10, 28, 20, 0, 55)
        self.assertEqual(keeper.filetime_local(filetime(t)), t)

    def test_real_handoff_value(self):
        """relayStart from the live 10-28 flag; Get-Process said 8:00:55 PM local for pid 26544."""
        got = keeper.filetime_local(134377056558141893)
        self.assertEqual(got.replace(microsecond=0), dt.datetime(2026, 10, 28, 20, 0, 55))

    def test_garbage(self):
        self.assertIsNone(keeper.filetime_local("x"))
        self.assertIsNone(keeper.filetime_local(None))

    def test_same_process_rules(self):
        procs = {7: {"pid": 7, "start": "2026-10-28T20:00:55"}}
        self.assertTrue(keeper.same_process(procs, 7, filetime(dt.datetime(2026, 10, 28, 20, 0, 56))))
        self.assertFalse(keeper.same_process(procs, 7, filetime(dt.datetime(2026, 10, 28, 20, 0, 59))))
        self.assertFalse(keeper.same_process(procs, 8, None))
        self.assertTrue(keeper.same_process(procs, 7, None))


class SaveStateSwap(unittest.TestCase):
    """Regression for 2026-10-30 13:53: one tick died on [WinError 5] swapping keeper-state.tmp in."""

    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        rt = Path(self.dir.name)
        self.patches = [
            mock.patch.object(keeper, "RUNTIME", rt),
            mock.patch.object(keeper, "STATE", rt / "keeper-state.json"),
            mock.patch.object(keeper.time, "sleep", lambda s: None),
        ]
        for p in self.patches:
            p.start()
        (rt / "keeper-state.json").write_text('{"kept": {"OLD": {}}}', encoding="utf-8")
        self.real_replace = Path.replace

    def tearDown(self):
        for p in reversed(self.patches):
            p.stop()
        self.dir.cleanup()

    def flaky(self, fails):
        calls = {"n": 0}

        def replace(path_self, target):
            calls["n"] += 1
            if calls["n"] <= fails:
                raise PermissionError(5, "Access is denied")
            return self.real_replace(path_self, target)

        return replace, calls

    def test_a_held_target_is_retried_and_the_new_state_lands(self):
        replace, calls = self.flaky(2)
        with mock.patch.object(Path, "replace", replace):
            keeper.save_state({"kept": {"ANVIL": {"pid": 5}}})
        self.assertEqual(calls["n"], 3)
        self.assertEqual(json.loads(keeper.STATE.read_text(encoding="utf-8"))["kept"], {"ANVIL": {"pid": 5}})

    def test_a_target_held_past_every_retry_still_raises(self):
        replace, calls = self.flaky(10_000)
        with mock.patch.object(Path, "replace", replace), self.assertRaises(PermissionError):
            keeper.save_state({"kept": {}})
        self.assertEqual(calls["n"], keeper.SAVE_RETRIES)
        self.assertIn("OLD", keeper.STATE.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=1)
