#!/usr/bin/env python3
"""Tests for the outcome-capture layer: capture_replies.py + log_conversation.py.

Class C. Stdlib only, no network, no send path. Every fixture is synthetic —
nothing here reads the real export or the real ledger.

  python bin/sop/test_outcome_capture.py
"""
from __future__ import annotations

import csv
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import capture_replies as cap  # noqa: E402
import log_conversation as ledger  # noqa: E402

ME = "Kenneth Lionel"
COLS = ["CONVERSATION ID", "CONVERSATION TITLE", "FROM", "SENDER PROFILE URL", "TO",
        "RECIPIENT PROFILE URLS", "DATE", "SUBJECT", "CONTENT", "FOLDER", "ATTACHMENTS"]


def msg(cid, frm, to, date, content):
    return {"CONVERSATION ID": cid, "CONVERSATION TITLE": "", "FROM": frm,
            "SENDER PROFILE URL": "", "TO": to, "RECIPIENT PROFILE URLS": "",
            "DATE": date, "SUBJECT": "", "CONTENT": content,
            "FOLDER": "INBOX", "ATTACHMENTS": ""}


class Classifier(unittest.TestCase):
    def test_opt_out_wins_over_everything(self):
        """A message can sound positive and still be a request to stop."""
        b, c = cap.classify("Yeah sure, but please stop messaging me about this")
        self.assertEqual(b, "opt_out")
        self.assertGreater(c, 0.9)

    def test_opt_out_variants(self):
        for text in ["stop", "Please remove me from this",
                     "take me off your list", "do not contact me again",
                     "unsubscribe", "opting out"]:
            self.assertEqual(cap.classify(text)[0], "opt_out", text)

    def test_not_interested(self):
        for text in ["No thanks", "not interested", "I'll pass", "not for me"]:
            self.assertEqual(cap.classify(text)[0], "not_interested", text)

    def test_interested(self):
        for text in ["Sure, when works for you?", "sounds good",
                     "happy to chat", "tell me more"]:
            self.assertEqual(cap.classify(text)[0], "interested", text)

    def test_question(self):
        b, _ = cap.classify("What is this about exactly")
        self.assertEqual(b, "question")

    def test_ambiguous_is_unclassified_not_guessed(self):
        """The failure to avoid is a confident wrong label on someone he knows."""
        for text in ["hey", "long time no see", "ok", "hmm"]:
            b, c = cap.classify(text)
            self.assertEqual(b, "unclassified", text)
            self.assertEqual(c, 0.0)

    def test_empty_is_unclassified(self):
        self.assertEqual(cap.classify("")[0], "unclassified")
        self.assertEqual(cap.classify("   ")[0], "unclassified")


class ReplyDetection(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.msgs = self.tmp / "messages.csv"
        self.out = self.tmp / "replies.jsonl"

    def write(self, rows):
        with self.msgs.open("w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=COLS)
            w.writeheader()
            for r in rows:
                w.writerow(r)

    def run_capture(self, *extra):
        argv = ["--messages", str(self.msgs), "--me", ME, "--out", str(self.out), *extra]
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = cap.main(argv)
        return code, buf.getvalue()

    def captured(self):
        return [json.loads(l) for l in self.out.read_text(encoding="utf-8").splitlines() if l.strip()]

    def test_message_after_mine_is_a_reply(self):
        self.write([
            msg("t1", ME, "Sam Friend", "2026-08-09 10:00:00 UTC", "Hi Sam, quick one"),
            msg("t1", "Sam Friend", ME, "2026-08-09 12:00:00 UTC", "Sure, when works?"),
        ])
        self.run_capture()
        rows = self.captured()
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["from"], "Sam Friend")
        self.assertEqual(rows[0]["classification"], "interested")
        self.assertEqual(rows[0]["hours_to_reply"], 2.0)

    def test_thread_they_opened_is_not_a_reply(self):
        """An inbound thread he never started is not a reply to his outreach."""
        self.write([
            msg("t2", "Dana Cousin", ME, "2026-08-01 09:00:00 UTC", "hey are you around"),
        ])
        _, out = self.run_capture()
        self.assertIn("inbound-only : 1", out)
        self.assertFalse(self.out.exists() and self.captured())

    def test_their_message_before_mine_is_not_a_reply(self):
        """Ordering matters. A message that predates the first touch answers nothing."""
        self.write([
            msg("t3", "Ray Neighbor", ME, "2026-07-01 09:00:00 UTC", "sure sounds good"),
            msg("t3", ME, "Ray Neighbor", "2026-08-09 10:00:00 UTC", "Hi Ray, quick one"),
        ])
        _, out = self.run_capture()
        self.assertIn("no reply     : 1", out)

    def test_no_reply_thread_is_counted_not_captured(self):
        self.write([
            msg("t4", ME, "Pat Quiet", "2026-08-09 10:00:00 UTC", "Hi Pat, quick one"),
        ])
        _, out = self.run_capture()
        self.assertIn("no reply     : 1", out)
        self.assertIn("REPLIES      : 0", out)

    def test_first_substantive_reply_is_the_one_classified(self):
        """An empty or attachment-only reply is an event, not something to read."""
        self.write([
            msg("t5", ME, "Sam Friend", "2026-08-09 10:00:00 UTC", "Hi Sam"),
            msg("t5", "Sam Friend", ME, "2026-08-09 11:00:00 UTC", ""),
            msg("t5", "Sam Friend", ME, "2026-08-09 11:05:00 UTC", "not interested"),
        ])
        self.run_capture()
        self.assertEqual(self.captured()[0]["classification"], "not_interested")

    def test_reply_count_counts_all_of_them(self):
        self.write([
            msg("t6", ME, "Sam Friend", "2026-08-09 10:00:00 UTC", "Hi Sam"),
            msg("t6", "Sam Friend", ME, "2026-08-09 11:00:00 UTC", "sure"),
            msg("t6", "Sam Friend", ME, "2026-08-09 11:30:00 UTC", "actually what is it"),
        ])
        self.run_capture()
        self.assertEqual(self.captured()[0]["reply_count"], 2)

    def test_rerun_appends_nothing_twice(self):
        self.write([
            msg("t7", ME, "Sam Friend", "2026-08-09 10:00:00 UTC", "Hi Sam"),
            msg("t7", "Sam Friend", ME, "2026-08-09 12:00:00 UTC", "sure"),
        ])
        self.run_capture()
        self.run_capture()
        self.assertEqual(len(self.captured()), 1)

    def test_dry_run_writes_nothing(self):
        self.write([
            msg("t8", ME, "Sam Friend", "2026-08-09 10:00:00 UTC", "Hi Sam"),
            msg("t8", "Sam Friend", ME, "2026-08-09 12:00:00 UTC", "sure"),
        ])
        _, out = self.run_capture("--dry-run")
        self.assertIn("nothing written", out)
        self.assertFalse(self.out.exists())

    def test_opt_out_is_shouted(self):
        self.write([
            msg("t9", ME, "Lee Stop", "2026-08-09 10:00:00 UTC", "Hi Lee"),
            msg("t9", "Lee Stop", ME, "2026-08-09 12:00:00 UTC", "please stop"),
        ])
        _, out = self.run_capture()
        self.assertIn("OPT-OUT", out)
        self.assertIn("Lee Stop", out)

    def test_scope_excludes_people_outside_the_cohort(self):
        scope = self.tmp / "cohort.csv"
        with scope.open("w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["Name", "URL"])
            w.writerow(["Sam Friend", ""])
        self.write([
            msg("ta", ME, "Sam Friend", "2026-08-09 10:00:00 UTC", "Hi Sam"),
            msg("ta", "Sam Friend", ME, "2026-08-09 12:00:00 UTC", "sure"),
            msg("tb", ME, "Outsider Person", "2026-08-09 10:00:00 UTC", "Hi"),
            msg("tb", "Outsider Person", ME, "2026-08-09 12:00:00 UTC", "sure"),
        ])
        self.run_capture("--scope", str(scope))
        self.assertEqual([r["from"] for r in self.captured()], ["Sam Friend"])

    def test_unparseable_dates_do_not_crash(self):
        self.write([
            msg("tc", ME, "Sam Friend", "not a date", "Hi Sam"),
            msg("tc", "Sam Friend", ME, "2026-08-09 12:00:00 UTC", "sure"),
        ])
        code, _ = self.run_capture()
        self.assertEqual(code, 0)


class Ledger(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self._saved = (ledger.LEDGER, ledger.REPLIES)
        ledger.LEDGER = self.tmp / "conversations.jsonl"
        ledger.REPLIES = self.tmp / "replies.jsonl"
        ledger.REPLIES.write_text(
            json.dumps({"kind": "reply", "from": "Sam Friend",
                        "classification": "interested"}) + "\n", encoding="utf-8")

    def tearDown(self):
        ledger.LEDGER, ledger.REPLIES = self._saved

    def log(self, person, outcome, note=None):
        argv = ["--person", person, "--outcome", outcome]
        if note:
            argv += ["--note", note]
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = ledger.main(argv)
        return code, buf.getvalue()

    def rows(self):
        return [json.loads(l) for l in ledger.LEDGER.read_text(encoding="utf-8").splitlines() if l.strip()]

    def funnel(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            ledger.main(["--funnel"])
        return buf.getvalue()

    def test_logs_an_outcome(self):
        code, _ = self.log("Sam Friend", "held")
        self.assertEqual(code, 0)
        self.assertEqual(self.rows()[0]["outcome"], "held")

    def test_rejects_an_unknown_outcome(self):
        with self.assertRaises(SystemExit):
            ledger.main(["--person", "Sam Friend", "--outcome", "maybe"])

    def test_append_only_keeps_the_history(self):
        """booked -> no_show -> held is three rows. Collapsing loses the show rate."""
        self.log("Sam Friend", "booked")
        self.log("Sam Friend", "no_show")
        self.log("Sam Friend", "held")
        rows = self.rows()
        self.assertEqual([r["outcome"] for r in rows], ["booked", "no_show", "held"])
        self.assertIsNone(rows[0]["supersedes"])
        self.assertEqual(rows[1]["supersedes"], rows[0]["ts"])

    def test_funnel_counts_latest_state_per_person(self):
        self.log("Sam Friend", "booked")
        self.log("Sam Friend", "held")
        out = self.funnel()
        self.assertIn("1 people, 2 rows", out)
        self.assertRegex(out, r"held\s+1")
        self.assertRegex(out, r"booked\s+0")

    def test_funnel_flags_replies_with_no_outcome(self):
        out = self.funnel()
        self.assertIn("replied and have NO logged outcome", out)

    def test_funnel_flags_held_with_no_handoff(self):
        self.log("Sam Friend", "held")
        out = self.funnel()
        self.assertIn("zero handed to a licensed upline", out)

    def test_handoff_is_called_terminal(self):
        _, out = self.log("Sam Friend", "handed_to_licensed")
        self.assertIn("finished with this thread", out)

    def test_unknown_person_warns_but_still_logs(self):
        """An in-person conversation is real. A typo is the likelier cause, so say so."""
        _, out = self.log("Nobody Here", "held")
        self.assertIn("no captured reply", out)
        self.assertEqual(len(self.rows()), 1)

    def test_empty_ledger_says_so_honestly(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            ledger.main(["--list"])
        self.assertIn("not the same as nothing having happened", buf.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)
