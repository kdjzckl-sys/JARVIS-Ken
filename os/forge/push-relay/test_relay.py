"""Tests for push-relay. py -3 -I os/forge/push-relay/test_relay.py  (RELAY_PY=<mutant copy> for mutation runs)"""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
RELAY_PY = Path(os.environ.get("RELAY_PY") or HERE / "relay.py")
spec = importlib.util.spec_from_file_location("relay", RELAY_PY)
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="push-relay-test-"))
        os.environ["PUSH_RELAY_STATE"] = str(self.tmp)
        self.outbox = self.tmp / "outbox.jsonl"

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


class TestNotify(Base):
    def test_clean_and_cap_length(self):
        self.assertEqual(R.clean_message("  a\n\nb\tc  "), "a b c")
        long = R.clean_message("x" * 500)
        self.assertEqual(len(long), 200)
        self.assertTrue(long.endswith("..."))

    def test_bad_source_and_empty(self):
        self.assertFalse(R.notify("Bad Source!", "hi")[0])
        self.assertFalse(R.notify("ok", "   ")[0])

    def test_dedupe(self):
        self.assertTrue(R.notify("keeper", "seat OUTCRY held")[0])
        q, why = R.notify("keeper", "seat OUTCRY held")
        self.assertFalse(q)
        self.assertIn("duplicate", why)
        self.assertTrue(R.notify("chairman", "seat OUTCRY held")[0])  # other source is not a dupe

    def test_source_cap(self):
        for i in range(R.PER_SOURCE_HOUR):
            self.assertTrue(R.notify("loopx", f"m{i}")[0])
        q, why = R.notify("loopx", "one more")
        self.assertFalse(q)
        self.assertIn("source cap", why)

    def test_daily_cap(self):
        for i in range(R.GLOBAL_DAY):
            self.assertTrue(R.notify(f"s{i}", "m")[0])
        q, why = R.notify("fresh", "m")
        self.assertFalse(q)
        self.assertIn("daily cap", why)

    def test_cli_exit_codes(self):
        env = dict(os.environ, PUSH_RELAY_STATE=str(self.tmp))
        run = lambda *a: subprocess.run([sys.executable, "-I", str(RELAY_PY), *a], env=env, capture_output=True, text=True)
        self.assertEqual(run("notify", "--from", "t", "hello").returncode, 0)
        self.assertEqual(run("notify", "--from", "t", "hello").returncode, 0)  # dupe never breaks the caller
        self.assertEqual(run("notify", "--from", "BAD!", "x").returncode, 2)


class TestWait(Base):
    def test_first_arm_does_not_replay(self):
        R.notify("old", "before the watcher existed")
        entries, _ = R.take_new(self.outbox)
        self.assertEqual(entries, [])

    def test_new_lines_delivered_once(self):
        R.take_new(self.outbox)  # arm: cursor at end
        R.notify("a", "first")
        R.notify("b", "second")
        entries, pos = R.take_new(self.outbox)
        self.assertEqual([e["msg"] for e in entries], ["first", "second"])
        R._write_cursor(pos)
        self.assertEqual(R.take_new(self.outbox)[0], [])

    def test_partial_line_waits(self):
        R.take_new(self.outbox)
        with open(self.outbox, "a", encoding="utf-8") as fh:
            fh.write('{"t": 1, "src": "x", "msg": "half')
        self.assertEqual(R.take_new(self.outbox)[0], [])

    def test_batch_summary(self):
        lines = R.format_batch([{"src": "s", "msg": str(i)} for i in range(9)])
        self.assertEqual(len(lines), R.MAX_BATCH)
        self.assertIn("5 more queued", lines[-1])  # 9 entries = 4 shown + 5 more
        self.assertEqual(len(R.format_batch([{"src": "s", "msg": "1"}] * 3)), 3)

    def test_wait_exits_on_new_entry(self):
        R.take_new(self.outbox)
        out = {}

        def run():
            import io, contextlib
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                out["rc"] = R.wait(poll_s=0.05, max_wait_s=10)
            out["text"] = buf.getvalue()

        t = threading.Thread(target=run)
        t.start()
        time.sleep(0.3)
        R.notify("keeper", "seat PRISM held after 3 revives")
        t.join(timeout=10)
        self.assertEqual(out.get("rc"), 0)
        self.assertIn("PUSH keeper: seat PRISM held after 3 revives", out["text"])
        self.assertEqual(R.take_new(self.outbox)[0], [])  # cursor advanced

    def test_second_watcher_refused(self):
        (self.tmp / "watcher.lock").write_text(f"{os.getppid() or 1} x", encoding="utf-8")
        if not R._pid_alive(os.getppid()):
            self.skipTest("parent pid not visible")
        self.assertEqual(R.wait(poll_s=0.01, max_wait_s=0.05), 4)

    def test_stale_lock_taken_over(self):
        (self.tmp / "watcher.lock").write_text("999999 x", encoding="utf-8")
        self.assertFalse(R._pid_alive(999999))
        self.assertEqual(R.wait(poll_s=0.01, max_wait_s=0.05), 0)

    def test_pid_check_does_not_kill(self):
        child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"])
        try:
            self.assertTrue(R._pid_alive(child.pid))
            time.sleep(0.2)
            self.assertIsNone(child.poll(), "the liveness check terminated the process")
        finally:
            child.kill()
            child.wait()
        self.assertFalse(R._pid_alive(child.pid))


if __name__ == "__main__":
    unittest.main(verbosity=1)
