#!/usr/bin/env python3
"""Tests for build_outbox.py — the stage the manifest named and nobody wrote.

Class C. Stdlib only, no network, no send path.

Everything here runs against temp fixtures. Nothing touches the real warm list,
the real config, or the real outbox — the point of the lane is that the real
inputs are other people's data and stay on the box.

  python bin/outbound/test_build_outbox.py
"""
from __future__ import annotations

import hashlib
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import build_outbox  # noqa: E402
import send_gate  # noqa: E402

ADDRESS = "PO Box 1234, Newark, NJ 07102"

TEMPLATE = """---
compliance_approval: PFS-2026-0906-114
approved_on: 2026-09-06
audience: Warm network, contacts bucket only.
channel: email
touch: 1
subject: quick 15 minutes?
---

Hi {{first_name}},

Quick one, and it isn't a pitch. Free for a short call this week?

- Kenneth

---
Reply stop and you're off this list.

{{physical_address}}
"""


def body_of(text: str) -> str:
    import re
    return re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", text, re.S).group(2)


class Harness(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self._saved = {
            "cfg": send_gate.CONFIG_PATH,
            "sup": send_gate.SUPPRESSION,
            "warm": send_gate.WARM_LIST,
            "outbox": build_outbox.OUTBOX_DIR,
            "replies": build_outbox.REPLIES,
        }

        self.cfg_path = self.tmp / "gate.config.json"
        self.write_config(ADDRESS)
        send_gate.CONFIG_PATH = self.cfg_path

        self.sup_path = self.tmp / "suppression.txt"
        self.sup_path.write_text("", encoding="utf-8")
        send_gate.SUPPRESSION = self.sup_path

        self.warm_path = self.tmp / "warm-list.json"
        self.write_warm([
            ("Sam Friend", "sam.friend@warmfixture.test"),
            ("Dana Cousin", "dana.cousin@warmfixture.test"),
            ("Ray Neighbor", "ray.neighbor@warmfixture.test"),
        ])
        send_gate.WARM_LIST = self.warm_path

        build_outbox.OUTBOX_DIR = self.tmp / "outbox"
        build_outbox.REPLIES = self.tmp / "replies.jsonl"

        self.template = self.tmp / "first-touch.md"
        self.template.write_text(TEMPLATE, encoding="utf-8")
        self.clear_template()

    def tearDown(self):
        send_gate.CONFIG_PATH = self._saved["cfg"]
        send_gate.SUPPRESSION = self._saved["sup"]
        send_gate.WARM_LIST = self._saved["warm"]
        build_outbox.OUTBOX_DIR = self._saved["outbox"]
        build_outbox.REPLIES = self._saved["replies"]

    # -- fixtures ---------------------------------------------------------

    def write_config(self, address):
        self.cfg_path.write_text(json.dumps({
            "sender_identity": "kenneth.lionel73@gmail.com",
            "physical_address": address,
            "daily_cap": 25,
            "channel": "email",
            "gate_version": 1,
        }), encoding="utf-8")

    def write_warm(self, people):
        self.warm_path.write_text(json.dumps({
            "contacts": [{"name": n, "email": e, "channel": "email"} for n, e in people],
            "linkedin_only": [], "review": [], "prior_contact": [],
        }), encoding="utf-8")

    def clear_template(self):
        text = self.template.read_text(encoding="utf-8")
        sha = hashlib.sha256(body_of(text).encode("utf-8")).hexdigest()
        Path(str(self.template) + ".cleared.json").write_text(json.dumps({
            "template": str(self.template),
            "cleared_at": "2026-09-06T00:00:00+00:00",
            "body_sha256": sha,
            "compliance_approval": "PFS-2026-0906-114",
        }), encoding="utf-8")

    def run_build(self, *extra):
        argv = ["--template", str(self.template), *extra]
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = build_outbox.main(argv)
        return code, buf.getvalue()

    def batch(self):
        files = [f for f in build_outbox.OUTBOX_DIR.glob("*.json")
                 if not f.name.endswith((".sent.json", ".authorized.json"))]
        self.assertEqual(len(files), 1, "expected exactly one batch file")
        return json.loads(files[0].read_text(encoding="utf-8"))


class HappyPath(Harness):
    def test_builds_a_batch(self):
        code, _ = self.run_build()
        self.assertEqual(code, 0)
        batch = self.batch()
        self.assertEqual(len(batch["messages"]), 3)
        self.assertEqual(batch["lane"], "primerica")
        self.assertEqual(batch["touch"], "1")

    def test_personalizes_the_first_name(self):
        self.run_build()
        bodies = {m["to"]: m["body"] for m in self.batch()["messages"]}
        self.assertIn("Hi Sam,", bodies["sam.friend@warmfixture.test"])
        self.assertIn("Hi Dana,", bodies["dana.cousin@warmfixture.test"])

    def test_substitutes_the_physical_address(self):
        """CAN-SPAM, and the send gate denies a body without this exact string."""
        self.run_build()
        for msg in self.batch()["messages"]:
            self.assertIn(ADDRESS, msg["body"])

    def test_leaves_no_unsubstituted_tokens(self):
        self.run_build()
        for msg in self.batch()["messages"]:
            self.assertNotIn("{{", msg["body"])

    def test_every_message_carries_an_opt_out(self):
        self.run_build()
        for msg in self.batch()["messages"]:
            self.assertTrue(any(sig in msg["body"].lower()
                                for sig in send_gate.UNSUB_SIGNALS))

    def test_output_would_pass_the_send_gate(self):
        """The builder's whole job is producing something the gate accepts."""
        self.run_build()
        cfg = send_gate.load_config()
        verified = send_gate.load_verified_recipients("primerica")
        for idx, msg in enumerate(self.batch()["messages"]):
            ok, reasons, _ = send_gate.check_message(msg, idx, cfg, set(), verified)
            self.assertTrue(ok, f"gate would deny {msg['to']}: {reasons}")

    def test_dry_run_writes_nothing(self):
        code, out = self.run_build("--dry-run")
        self.assertEqual(code, 0)
        self.assertIn("nothing written", out)
        self.assertFalse(build_outbox.OUTBOX_DIR.exists())


class Refusals(Harness):
    def test_missing_receipt_refuses(self):
        Path(str(self.template) + ".cleared.json").unlink()
        code, _ = self.run_build()
        self.assertEqual(code, 1)

    def test_edited_after_clearance_refuses(self):
        """The hash is the whole reason the receipt is worth anything."""
        self.template.write_text(
            TEMPLATE.replace("isn't a pitch", "is a great opportunity"), encoding="utf-8")
        code, _ = self.run_build()
        self.assertEqual(code, 1)
        self.assertFalse(build_outbox.OUTBOX_DIR.exists())

    def test_null_physical_address_refuses(self):
        self.cfg_path.write_text(json.dumps({
            "sender_identity": "kenneth.lionel73@gmail.com",
            "physical_address": None, "daily_cap": 25,
            "channel": "email", "gate_version": 1,
        }), encoding="utf-8")
        code, _ = self.run_build()
        self.assertEqual(code, 1)

    def test_missing_subject_refuses(self):
        self.template.write_text(TEMPLATE.replace("subject: quick 15 minutes?\n", ""),
                                 encoding="utf-8")
        self.clear_template()
        code, _ = self.run_build()
        self.assertEqual(code, 1)

    def test_missing_warm_list_refuses(self):
        self.warm_path.unlink()
        code, _ = self.run_build()
        self.assertEqual(code, 1)

    def test_unreadable_send_receipt_refuses_rather_than_resending(self):
        build_outbox.OUTBOX_DIR.mkdir(parents=True, exist_ok=True)
        (build_outbox.OUTBOX_DIR / "old.sent.json").write_text("{ broken", encoding="utf-8")
        code, _ = self.run_build()
        self.assertEqual(code, 1)


class Exclusions(Harness):
    def test_suppressed_address_is_skipped(self):
        self.sup_path.write_text("dana.cousin@warmfixture.test  # 2026-09-06 opt-out\n",
                                 encoding="utf-8")
        self.run_build()
        self.assertNotIn("dana.cousin@warmfixture.test",
                         {m["to"] for m in self.batch()["messages"]})

    def test_a_reply_ends_the_sequence(self):
        build_outbox.REPLIES.write_text(
            json.dumps({"from": "sam.friend@warmfixture.test", "class": "question"}) + "\n",
            encoding="utf-8")
        self.run_build()
        self.assertNotIn("sam.friend@warmfixture.test",
                         {m["to"] for m in self.batch()["messages"]})

    def test_already_sent_this_touch_is_skipped(self):
        build_outbox.OUTBOX_DIR.mkdir(parents=True, exist_ok=True)
        (build_outbox.OUTBOX_DIR / "prev.sent.json").write_text(json.dumps({
            "touch": "1", "sent": [{"to": "ray.neighbor@warmfixture.test"}]}), encoding="utf-8")
        self.run_build()
        addrs = {m["to"] for m in self.batch()["messages"]}
        self.assertNotIn("ray.neighbor@warmfixture.test", addrs)
        self.assertIn("sam.friend@warmfixture.test", addrs)

    def test_a_different_touch_does_not_suppress_this_one(self):
        build_outbox.OUTBOX_DIR.mkdir(parents=True, exist_ok=True)
        (build_outbox.OUTBOX_DIR / "prev.sent.json").write_text(json.dumps({
            "touch": "2", "sent": [{"to": "ray.neighbor@warmfixture.test"}]}), encoding="utf-8")
        self.run_build()
        self.assertIn("ray.neighbor@warmfixture.test",
                      {m["to"] for m in self.batch()["messages"]})

    def test_unusable_first_name_is_skipped_not_guessed(self):
        self.write_warm([("Sam Friend", "sam.friend@warmfixture.test"),
                         ("", "anon@warmfixture.test"),
                         ("K.", "initial@warmfixture.test")])
        self.run_build()
        addrs = {m["to"] for m in self.batch()["messages"]}
        self.assertEqual(addrs, {"sam.friend@warmfixture.test"})

    def test_an_address_the_gate_would_deny_is_skipped_at_build_time(self):
        """The builder's contract: everything it queues, the send gate accepts.

        `first.last@` trips the enrichment-PATTERN heuristic. On the Auctus lane
        that heuristic is right — the deal store really does hold guessed
        addresses. On a LinkedIn export it can be a false positive, and the place
        to see that is here, not on a live batch.
        """
        self.write_warm([("Sam Friend", "sam.friend@warmfixture.test"),
                         ("Pat Pattern", "first.last@warmfixture.test")])
        _, out = self.run_build()
        addrs = {m["to"] for m in self.batch()["messages"]}
        self.assertEqual(addrs, {"sam.friend@warmfixture.test"})
        self.assertIn("the send gate would deny this", out)

    def test_limit_caps_the_batch(self):
        self.run_build("--limit", "2")
        self.assertEqual(len(self.batch()["messages"]), 2)

    def test_default_limit_is_the_daily_cap(self):
        self.write_config(ADDRESS)
        cfg = json.loads(self.cfg_path.read_text(encoding="utf-8"))
        cfg["daily_cap"] = 1
        self.cfg_path.write_text(json.dumps(cfg), encoding="utf-8")
        self.run_build()
        self.assertEqual(len(self.batch()["messages"]), 1)


class FirstName(unittest.TestCase):
    def test_extracts_a_given_name(self):
        self.assertEqual(build_outbox.first_name("Sam Friend"), "Sam")

    def test_strips_credentials_and_noise(self):
        self.assertEqual(build_outbox.first_name("Dana Cousin, CFA"), "Dana")

    def test_rejects_a_bare_initial(self):
        self.assertEqual(build_outbox.first_name("K. Lionel"), "")

    def test_rejects_empty(self):
        self.assertEqual(build_outbox.first_name(""), "")
        self.assertEqual(build_outbox.first_name("   "), "")


if __name__ == "__main__":
    unittest.main(verbosity=2)
