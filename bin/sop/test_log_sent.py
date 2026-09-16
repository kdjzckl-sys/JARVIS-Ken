#!/usr/bin/env python3
"""Pins on the sent log -- the instrument the manifest said did not exist.

The August run is unscoreable because nothing recorded WHEN a first touch went
out. These tests pin the four things that would make this ledger just as useless:

  1. Logging a name that was never queued. Then the ledger drifts from the
     outbox and "sent" stops meaning "the drafted message went to that person."
  2. Logging someone twice without saying so. On LinkedIn that is a second DM to
     someone who already got one, not a spreadsheet nit.
  3. Losing which body went out. The template is editable; the receipt is not.
  4. Acquiring a send path. This file records sends. If it can ever perform one,
     CLAUDE.md section 6 is dead and the ban risk is back.
"""
from __future__ import annotations

import json
import re
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

import log_sent as ls


BATCH = "linkedin-test-batch"

OUTBOX = {
    "lane": "primerica",
    "batch": BATCH,
    "channel": "linkedin",
    "touch": "1",
    "template": "areas/primerica/templates/first-touch-linkedin.md",
    "messages": [
        {"channel": "linkedin", "name": "Jane Doe", "linkedin_kind": "dm",
         "profile_url": "https://www.linkedin.com/in/jane", "body": "hey jane"},
        {"channel": "linkedin", "name": "John Roe", "linkedin_kind": "dm",
         "profile_url": "https://www.linkedin.com/in/john", "body": "hey john"},
        {"channel": "email", "name": "Not Linkedin", "body": "ignored"},
    ],
}


class Args:
    """argparse stand-in."""
    def __init__(self, **kw):
        self.person = None
        self.note = None
        self.again = False
        self.pace_cap = ls.DEFAULT_PACE_CAP
        self.__dict__.update(kw)


class LedgerCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self._real_sent = ls.SENT
        ls.SENT = root / "sent.jsonl"
        self.outbox = root / "outbox.json"
        self.outbox.write_text(json.dumps(OUTBOX), encoding="utf-8")

    def tearDown(self):
        ls.SENT = self._real_sent
        self.tmp.cleanup()

    def load(self):
        return ls.load_batch(self.outbox)


class Roster(LedgerCase):
    def test_only_linkedin_messages_are_in_the_batch(self):
        batch, msgs, _ = self.load()
        self.assertEqual(batch, BATCH)
        self.assertEqual([m["name"] for m in msgs], ["Jane Doe", "John Roe"])

    def test_a_name_that_was_never_queued_is_refused(self):
        batch, msgs, data = self.load()
        rc = ls.cmd_one(batch, msgs, data, Args(person="Somebody Else"))
        self.assertEqual(rc, 2, "an unqueued name must stop the run, not append")
        self.assertEqual(ls.read_sent(), [])

    def test_a_queued_name_is_logged(self):
        batch, msgs, data = self.load()
        self.assertEqual(ls.cmd_one(batch, msgs, data, Args(person="Jane Doe")), 0)
        rows = ls.read_sent()
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["person"], "Jane Doe")
        self.assertEqual(rows[0]["batch"], BATCH)
        self.assertEqual(rows[0]["touch"], "1")

    def test_matching_ignores_spacing_and_case(self):
        batch, msgs, data = self.load()
        self.assertEqual(ls.cmd_one(batch, msgs, data, Args(person="jane  DOE")), 0)
        self.assertEqual(len(ls.read_sent()), 1)


class NoDoubleSend(LedgerCase):
    def test_a_second_row_for_the_same_batch_is_refused(self):
        batch, msgs, data = self.load()
        ls.cmd_one(batch, msgs, data, Args(person="Jane Doe"))
        rc = ls.cmd_one(batch, msgs, data, Args(person="Jane Doe"))
        self.assertEqual(rc, 2)
        self.assertEqual(len(ls.read_sent()), 1, "a duplicate DM was silently recorded")

    def test_again_allows_a_real_double_send_to_be_recorded(self):
        batch, msgs, data = self.load()
        ls.cmd_one(batch, msgs, data, Args(person="Jane Doe"))
        rc = ls.cmd_one(batch, msgs, data, Args(person="Jane Doe", again=True))
        self.assertEqual(rc, 0)
        self.assertEqual(len(ls.read_sent()), 2,
                         "append-only: a correction is a new row, never an edit")

    def test_the_same_person_in_a_different_batch_is_a_new_touch(self):
        batch, msgs, data = self.load()
        ls.cmd_one(batch, msgs, data, Args(person="Jane Doe"))
        ls.cmd_one("linkedin-touch-2", msgs, data, Args(person="Jane Doe"))
        self.assertEqual(len(ls.read_sent()), 2,
                         "a follow-up batch is not a duplicate of the first touch")


class BodyReceipt(LedgerCase):
    def test_the_body_that_went_out_is_pinned(self):
        batch, msgs, data = self.load()
        ls.cmd_one(batch, msgs, data, Args(person="Jane Doe"))
        first = ls.read_sent()[0]["body_sha256"]

        edited = dict(msgs[0], body="hey jane -- rewritten")
        row = ls.make_row(batch, edited, data, None)
        self.assertNotEqual(row["body_sha256"], first,
                            "an edited template must be visible in the ledger")

    def test_hash_is_stable_for_the_same_text(self):
        self.assertEqual(ls.body_hash("abc"), ls.body_hash("abc"))


class Pacing(LedgerCase):
    def _row(self, minutes_ago):
        ts = (datetime.now(timezone.utc) - timedelta(minutes=minutes_ago))
        return {"ts": ts.isoformat(timespec="seconds"), "person": "x", "batch": BATCH}

    def test_only_the_last_hour_counts(self):
        rows = [self._row(5), self._row(30), self._row(90), self._row(600)]
        self.assertEqual(ls.recent_count(rows), 2)

    def test_an_unparseable_timestamp_does_not_crash_the_count(self):
        rows = [self._row(5), {"ts": "not-a-time"}, {}]
        self.assertEqual(ls.recent_count(rows), 1)

    def test_the_cap_defaults_conservative(self):
        """A burst is the failure mode. 10/hour is a pace, 60/hour is a flag."""
        self.assertLessEqual(ls.DEFAULT_PACE_CAP, 15)


class Status(LedgerCase):
    def test_remaining_shrinks_as_rows_land(self):
        batch, msgs, data = self.load()
        rows = ls.read_sent()
        self.assertEqual(
            len([m for m in msgs if not ls.already(rows, batch, m["name"])]), 2)
        ls.cmd_one(batch, msgs, data, Args(person="Jane Doe"))
        rows = ls.read_sent()
        self.assertEqual(
            len([m for m in msgs if not ls.already(rows, batch, m["name"])]), 1)

    def test_status_runs_on_an_empty_ledger(self):
        batch, msgs, _ = self.load()
        self.assertEqual(ls.cmd_status(batch, msgs), 0)

    def test_list_runs_on_an_empty_ledger(self):
        self.assertEqual(ls.cmd_list(), 0)


class NoSendPath(unittest.TestCase):
    """The rule that makes this file safe to run unattended, pinned."""

    SOURCE = Path(ls.__file__).read_text(encoding="utf-8")

    def test_no_transport_library_is_imported(self):
        for banned in ("smtplib", "requests", "urllib", "http.client",
                       "selenium", "playwright", "socket"):
            self.assertNotRegex(
                self.SOURCE, r"(?m)^\s*(import|from)\s+" + re.escape(banned),
                "{} reached log_sent.py -- this file records sends, it must never "
                "perform one (CLAUDE.md section 6)".format(banned))

    def test_no_subprocess_escape_hatch(self):
        self.assertNotRegex(self.SOURCE, r"(?m)^\s*(import|from)\s+subprocess")

    def test_name_key_matches_the_conversation_ledger(self):
        """Both ledgers key on a person. If they normalise differently they never join."""
        import log_conversation as lc
        for s in ("Jane Doe", "  jane   doe ", "Jane-Doe", "JANE DOE!"):
            self.assertEqual(ls.name_key(s), lc.name_key(s))


if __name__ == "__main__":
    unittest.main(verbosity=2)
