"""A2: hash-chained, append-only actions ledger."""
from __future__ import annotations

import json
import unittest

from _util import StateTest, c
from command_channel import ledger


def rec(**kw):
    r = {"lane": "autoreply-email", "channel": "email", "actor": "test", "as_identity": "me@example.com",
         "recipient": "pat@example.com", "text": "hello", "trigger": "test", "approved_by": "policy:autoreply-email",
         "approval_id": None, "outcome": "SENT"}
    r.update(kw)
    return r


class TestLedger(StateTest):
    def test_chain_links_and_verifies(self):
        a = ledger.append(rec())
        b = ledger.append(rec(text="second"))
        self.assertEqual(a["prev_sha256"], ledger.GENESIS)
        self.assertEqual(b["prev_sha256"], a["sha256"])
        self.assertEqual(b["text_sha256"], c.sha256_hex(b"second"))
        self.assertIn("ts_et", b)
        self.assertTrue(b["ts_et"].endswith("-04:00"))
        v = ledger.verify()
        self.assertTrue(v.ok)
        self.assertEqual(v.lines, 2)

    def test_edit_detected_at_first_break(self):
        for i in range(4):
            ledger.append(rec(text=f"m{i}"))
        p = ledger.path()
        lines = p.read_text("utf-8").splitlines()
        r = json.loads(lines[1])
        r["recipient"] = "attacker@example.com"
        lines[1] = json.dumps(r)
        p.write_text("\n".join(lines) + "\n", "utf-8")
        v = ledger.verify()
        self.assertFalse(v.ok)
        self.assertEqual(v.first_break, 2)
        self.assertIn("hash", v.reason)

    def test_rehashed_edit_breaks_the_link(self):
        for i in range(3):
            ledger.append(rec(text=f"m{i}"))
        p = ledger.path()
        lines = p.read_text("utf-8").splitlines()
        r = json.loads(lines[0])
        r["text"] = "forged"
        r["text_sha256"] = c.sha256_hex(b"forged")
        r["sha256"] = ledger.line_sha(r)              # attacker re-hashes the line
        lines[0] = json.dumps(r)
        p.write_text("\n".join(lines) + "\n", "utf-8")
        v = ledger.verify()
        self.assertFalse(v.ok)
        self.assertEqual(v.first_break, 2)
        self.assertIn("prev_sha256", v.reason)

    def test_deleted_line_detected(self):
        for i in range(3):
            ledger.append(rec(text=f"m{i}"))
        p = ledger.path()
        lines = p.read_text("utf-8").splitlines()
        del lines[1]
        p.write_text("\n".join(lines) + "\n", "utf-8")
        self.assertEqual(ledger.verify().first_break, 2)

    def test_partial_last_line_detected_and_append_refuses(self):
        ledger.append(rec())
        with open(ledger.path(), "ab") as f:
            f.write(b'{"lane":"x"')
        v = ledger.verify()
        self.assertFalse(v.ok)
        self.assertIn("partial", v.reason)
        with self.assertRaises(ledger.LedgerError):
            ledger.append(rec())

    def test_append_refuses_on_tampered_tail(self):
        ledger.append(rec())
        p = ledger.path()
        r = json.loads(p.read_text("utf-8"))
        r["outcome"] = "FAILED"
        p.write_text(json.dumps(r) + "\n", "utf-8")
        with self.assertRaises(ledger.LedgerError):
            ledger.append(rec())

    def test_field_validation(self):
        with self.assertRaises(ledger.LedgerError):
            ledger.append(rec(outcome="DONE"))
        with self.assertRaises(ledger.LedgerError):
            ledger.append(rec(approved_by="kenneth"))
        with self.assertRaises(ledger.LedgerError):
            ledger.append(rec(bogus=1))
        with self.assertRaises(ledger.LedgerError):
            ledger.append(rec(text="a", text_sha256="0" * 64))
        for ok in ("aad:22222222-2222-4222-8222-222222222222", "policy:linkedin-exec",
                   "ratified-lane:decisions/2026-09-28-auctus-email-auto-send.md"):
            ledger.append(rec(approved_by=ok))
        self.assertTrue(ledger.verify().ok)

    def test_caller_cannot_backdate_a_row(self):
        # ultron P3-3: a CLICKING dated yesterday would drop out of today's cap.
        import datetime as dt
        with self.assertRaises(ledger.LedgerError):
            ledger.append(rec(outcome="CLICKING", ts_utc=c.iso(self.now - dt.timedelta(hours=20))))
        with self.assertRaises(ledger.LedgerError):
            ledger.append(rec(ts_utc=c.iso(self.now + dt.timedelta(minutes=6))))
        with self.assertRaises(ledger.LedgerError):
            ledger.append(rec(ts_utc="yesterday"))
        ledger.append(rec(ts_utc=c.iso(self.now - dt.timedelta(minutes=4))))       # within skew: fine
        old = c.iso(self.now - dt.timedelta(days=30))
        ledger.append(rec(ts_utc=old, source={"importer": "outbound-audit", "record_id": "r1"}))
        self.assertEqual(list(ledger.records())[-1]["ts_utc"], old)
        self.assertTrue(ledger.verify().ok)

    def test_clear_and_raise_rows_need_evidence_shaped_notes(self):
        with self.assertRaises(ledger.LedgerError):
            ledger.append(rec(outcome="KILL_CLEAR", approved_by="stepup:kenneth", note="cleared by hand"))
        with self.assertRaises(ledger.LedgerError):
            ledger.append(rec(lane="linkedin-exec", outcome="CAP_RAISE",
                              approved_by="board:decisions/2026-11-20-linkedin-raise.md", note="cap=9"))

    def test_locked_appends_are_whole_lines(self):
        # ultron P3-2: decisions.jsonl / history.jsonl go through append_line_locked.
        import threading
        import time
        from unittest import mock
        p = self.state() / "approvals" / "decisions.jsonl"
        p.parent.mkdir(parents=True, exist_ok=True)

        def torn_append(path, line):                 # a writer that would tear without the lock
            data = line.encode("utf-8") + b"\n"
            with open(path, "ab") as f:
                f.write(data[:40])
                f.flush()
                time.sleep(0.002)
                f.write(data[40:])
        patcher = mock.patch.object(c, "append_line_fsync", torn_append)
        patcher.start()
        self.addCleanup(patcher.stop)

        def worker(k):
            for i in range(25):
                c.append_line_locked(p, json.dumps({"k": k, "i": i, "pad": "y" * 300}))
        ts = [threading.Thread(target=worker, args=(k,)) for k in range(4)]
        for t in ts:
            t.start()
        for t in ts:
            t.join()
        lines = p.read_text("utf-8").splitlines()
        self.assertEqual(len(lines), 100)
        self.assertTrue(all(json.loads(ln)["pad"] == "y" * 300 for ln in lines))

    def test_exact_text_kept_byte_for_byte(self):
        t = "exact ‮ text\r\nwith CRLF"
        ledger.append(rec(text=t))
        r = list(ledger.records())[0]
        self.assertEqual(r["text"], t)
        self.assertEqual(r["text_sha256"], c.sha256_hex(t.encode("utf-8")))


if __name__ == "__main__":
    unittest.main()
