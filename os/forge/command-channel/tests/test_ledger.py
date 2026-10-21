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

    def test_exact_text_kept_byte_for_byte(self):
        t = "exact ‮ text\r\nwith CRLF"
        ledger.append(rec(text=t))
        r = list(ledger.records())[0]
        self.assertEqual(r["text"], t)
        self.assertEqual(r["text_sha256"], c.sha256_hex(t.encode("utf-8")))


if __name__ == "__main__":
    unittest.main()
