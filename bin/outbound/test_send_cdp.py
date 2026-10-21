"""Offline tests for send_cdp.py. Pins Ultron's 2026-09-28 P0/P1 fixes. No browser, no network."""

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
_tmp = Path(tempfile.mkdtemp())
_cfg = _tmp / "gate.config.json"
_cfg.write_text(json.dumps({"sender_identity": "kenneth.lionel73@gmail.com",
                            "physical_address": "PO Box 1, Newark NJ 07101",
                            "daily_cap": 25, "channel": "email"}), encoding="utf-8")
os.environ["AUCTUS_GATE_SELFTEST"] = "1"
os.environ["AUCTUS_GATE_CONFIG"] = str(_cfg)
os.environ["AUCTUS_GATE_AUDIT"] = str(_tmp / "audit.jsonl")
sys.path.insert(0, str(HERE))
import send_cdp as tx  # noqa: E402
import send_gate as gate  # noqa: E402

# Other suites may have imported send_gate first (binding the real, address-less
# config), so point the modules at the fixture explicitly rather than via env.
gate.CONFIG_PATH = _cfg
gate.AUDIT_LOG = _tmp / "audit.jsonl"
tx.sg.CONFIG_PATH = _cfg

ADDR = "PO Box 1, Newark NJ 07101"
FOOT = f"\n\nIf you'd rather not hear from me, reply stop and I won't write again.\n{ADDR}"


def verified_address() -> str:
    v = gate.load_verified_recipients("auctus")
    supp = gate.load_suppression()
    book = tx.lead_book()
    hist = tx.lead_history(book)
    for a in sorted(v):
        if (a not in supp and a.split("@")[0] not in gate.ROLE_LOCALPARTS
                and tx.reply_state_problem({"to": a}, book, hist) is None):
            return a
    raise unittest.SkipTest("no verified address in deals.json")


class TestReverify(unittest.TestCase):
    """P0-1: an '*.authorized.json' proves nothing; every message is re-checked."""

    def test_hand_made_stranger_is_denied(self):
        m = {"to": "stranger@nowhere-not-a-lead.com", "subject": "Tuesday at 2?",
             "body": "Frank,\n\nAre you around Tuesday at 2?\n\nKenneth" + FOOT}
        ok, bad = tx.reverify([m], _tmp / "x.authorized.json")
        self.assertEqual(ok, [])
        self.assertIn("provenance", " ".join(bad[0][1]))

    def test_ai_reading_body_to_real_lead_is_denied(self):
        m = {"to": verified_address(), "subject": "Quick question",
             "body": "Hi,\n\nAuctus builds AI infrastructure — we leverage seamless ops.\n\nKenneth" + FOOT}
        ok, bad = tx.reverify([m], _tmp / "x.authorized.json")
        self.assertEqual(ok, [])
        self.assertIn("reads like AI", " ".join(bad[0][1]))

    def test_missing_footer_is_denied(self):
        m = {"to": verified_address(), "subject": "Tuesday at 2?",
             "body": "Frank,\n\nAre you around Tuesday at 2?\n\nKenneth"}
        ok, _ = tx.reverify([m], _tmp / "x.authorized.json")
        self.assertEqual(ok, [])

    def test_clean_message_to_real_lead_passes(self):
        m = {"to": verified_address(), "subject": "Tuesday at 2?",
             "body": ("Frank,\n\nSaw your Hoboken office is hiring a transaction coordinator "
                      "again. Are you around Tuesday at 2 or Thursday at 11?\n\nKenneth" + FOOT)}
        ok, bad = tx.reverify([m], _tmp / "x.authorized.json")
        self.assertEqual(len(ok), 1, bad)


class TestCapAndReceipt(unittest.TestCase):
    def test_cap_counts_clicks_not_approvals(self):
        tx.sg.AUDIT_LOG = _tmp / "audit.jsonl"
        stamp = tx.sg.now().isoformat()
        rows = [{"decision": "ALLOW", "live": True, "ts": stamp},
                {"decision": "CLICKING", "ts": stamp},
                {"decision": "CLICKING", "ts": stamp}]
        tx.sg.AUDIT_LOG.write_text("\n".join(json.dumps(r) for r in rows), encoding="utf-8")
        self.assertEqual(tx.transported_today(), 2)

    def test_receipt_is_atomic_and_keeps_clicking(self):
        auth = _tmp / "b.authorized.json"
        rec = {"sent": [], "unconfirmed": [], "clicking": [{"to": "a@b.com", "subject": "s"}]}
        tx.write_receipt(auth, "b", rec)
        back = tx.load_receipt(auth)
        self.assertEqual(back["clicking"][0]["to"], "a@b.com")
        self.assertFalse(any(p.suffix == ".tmp" for p in _tmp.iterdir()))

    def test_unreadable_receipt_refuses(self):
        auth = _tmp / "c.authorized.json"
        tx.sg.receipt_path(auth).write_text("{not json", encoding="utf-8")
        with self.assertRaises(tx.sg.Refused):
            tx.load_receipt(auth)


class TestNoBypassFlags(unittest.TestCase):
    def test_no_ignore_window_flag(self):
        src = (HERE / "send_cdp.py").read_text(encoding="utf-8")
        self.assertNotIn("ignore-window", src)
        self.assertNotIn("remote-allow-origins", src.split('"""', 2)[2])
        self.assertNotIn("--remote-debugging-port=9222", src)
        self.assertNotIn('"http://127.0.0.1:9222"', src)


if __name__ == "__main__":
    unittest.main()
