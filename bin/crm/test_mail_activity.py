"""Offline gate for the mail activity linker. No network, no mailbox, no keys.

Run:  python bin/crm/test_mail_activity.py

Every case here exists because the corresponding failure is real, not
hypothetical — the status-string defect, the placeholder addresses, the freemail
prospects, and the missing-trailing-newline append are all live conditions in
areas/auctus/lambo/.
"""
from __future__ import annotations

import csv
import tempfile
import unittest
from pathlib import Path

import mail_activity as ma


class TestAddressShape(unittest.TestCase):
    def test_rejects_the_live_status_strings(self):
        # These are verbatim values found in deals.json channels.email.
        for bad in ("verified", "guessed", "pattern-matched", "", None, 42, {}):
            self.assertFalse(ma.valid_address(bad), f"{bad!r} must not pass")

    def test_accepts_real_addresses(self):
        for good in (
            "lisa.troyano@evrealestate.com",
            "ruizrealtynj@gmail.com",
            "VincentAlu@aol.com",
            "info@rosaagency.com",
        ):
            self.assertTrue(ma.valid_address(good), f"{good!r} must pass")

    def test_rejects_malformed(self):
        for bad in ("no-at-sign", "two@@at.com", "trailing@dot.", "spa ce@x.com", "a@b"):
            self.assertFalse(ma.valid_address(bad), f"{bad!r} must not pass")

    def test_placeholder_detection(self):
        self.assertTrue(ma.is_placeholder("firstinitiallastname@topvinemtg.com"))
        self.assertTrue(ma.is_placeholder("firstname@eliteabstract.com"))
        self.assertFalse(ma.is_placeholder("rick@remny.com"))


def _deal(did, title, email_value):
    return {"id": did, "title": title, "channels": {"email": email_value}}


class TestDealIndex(unittest.TestCase):
    def setUp(self):
        self.idx = ma.DealIndex([
            _deal("rosa", "Rosa Agency", "info@rosaagency.com"),
            _deal("remny", "RE/MAX NY", "rick@remny.com"),
            _deal("topvine", "Topvine Mortgage", "firstinitiallastname@topvinemtg.com"),
            _deal("ruiz", "Ruiz Realty NJ", "ruizrealtynj@gmail.com"),
            _deal("alu", "Alu Properties", "VincentAlu@aol.com"),
            _deal("broken", "Broken Title Agency", "verified"),
            _deal("shared_a", "Shared One", "a@sharedhost.com"),
            _deal("shared_b", "Shared Two", "b@sharedhost.com"),
        ])

    def test_exact_match(self):
        self.assertEqual(self.idx.lookup("info@rosaagency.com"), "Rosa Agency")
        self.assertEqual(self.idx.lookup("RICK@REMNY.COM"), "RE/MAX NY")

    def test_status_string_is_counted_not_matched(self):
        self.assertEqual(len(self.idx.bad_shape), 1)
        self.assertEqual(self.idx.bad_shape[0][0], "broken")

    def test_placeholder_excluded_from_exact_but_domain_kept(self):
        self.assertNotIn("firstinitiallastname@topvinemtg.com", self.idx.by_address)
        # The domain is real, so a genuine human at that firm still attributes.
        self.assertEqual(self.idx.lookup("joe@topvinemtg.com"), "Topvine Mortgage")

    def test_freemail_exact_match_still_works(self):
        # 20 live deals use freemail. Exact matching on them must not be broken
        # by the domain-fallback exclusion.
        self.assertEqual(self.idx.lookup("ruizrealtynj@gmail.com"), "Ruiz Realty NJ")
        self.assertEqual(self.idx.lookup("vincentalu@aol.com"), "Alu Properties")

    def test_freemail_domain_fallback_is_disabled(self):
        # A stranger on gmail must not attribute to whichever deal happens to
        # use gmail.
        self.assertIsNone(self.idx.lookup("someone.else@gmail.com"))

    def test_ambiguous_domain_matches_nothing(self):
        self.assertIsNone(self.idx.lookup("carol@sharedhost.com"))

    def test_unknown_matches_nothing(self):
        self.assertIsNone(self.idx.lookup("nobody@nowhere.example"))


class TestCounterparties(unittest.TestCase):
    def test_inbound_uses_sender(self):
        h = {"from": "Lisa <lisa.troyano@evrealestate.com>",
             "to": f"<{ma.ADDRESS}>", "cc": ""}
        self.assertEqual(ma.counterparties("in", h), ["lisa.troyano@evrealestate.com"])

    def test_outbound_uses_recipients_and_cc(self):
        h = {"from": f"<{ma.ADDRESS}>",
             "to": "A <a@firm.com>, B <b@firm.com>", "cc": "C <c@firm.com>"}
        self.assertEqual(ma.counterparties("out", h),
                         ["a@firm.com", "b@firm.com", "c@firm.com"])

    def test_self_addresses_are_stripped(self):
        h = {"from": f"Kenneth <{ma.ADDRESS}>", "to": f"<{ma.ADDRESS}>", "cc": ""}
        self.assertEqual(ma.counterparties("in", h), [])


class TestBuildRows(unittest.TestCase):
    def setUp(self):
        self.idx = ma.DealIndex([_deal("firm", "Big Firm", "a@bigfirm.com")])

    def test_three_recipients_one_firm_is_one_touch(self):
        msgs = [("out", "email-sent", {
            "from": ma.ADDRESS,
            "to": "a@bigfirm.com, b@bigfirm.com",
            "cc": "c@bigfirm.com",
            "date": "Mon, 17 Aug 2026 09:00:00 -0400",
            "message-id": "<m1@mail.example>",
        })]
        rows = ma.build_rows(msgs, self.idx, ma.Stats())
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0].company, "Big Firm")

    def test_never_emits_stage_change(self):
        msgs = [
            ("in", "reply", {"from": "a@bigfirm.com", "to": "", "cc": "",
                             "date": "Mon, 17 Aug 2026 09:00:00 -0400",
                             "message-id": "<m2@mail.example>"}),
            ("out", "email-sent", {"from": ma.ADDRESS, "to": "a@bigfirm.com", "cc": "",
                                   "date": "Mon, 17 Aug 2026 10:00:00 -0400",
                                   "message-id": "<m3@mail.example>"}),
        ]
        rows = ma.build_rows(msgs, self.idx, ma.Stats())
        self.assertEqual({r.event for r in rows}, {"reply", "email-sent"})
        for r in rows:
            self.assertNotEqual(r.event, "stage-change")

    def test_events_are_recognised_by_the_board(self):
        # Mirrors OUTREACH_EVENTS in jarvis-ui/apps/web/lib/deals.ts:269. If this
        # drifts, touchpoints silently stop counting.
        board_outreach_events = {
            "contacted", "contact", "email", "email-sent", "call", "dial",
            "cold-call", "voicemail", "vm", "reply", "replied", "linkedin",
        }
        for _folder, _direction, event in ma.FOLDERS:
            self.assertIn(event, board_outreach_events)

    def test_no_message_id_is_skipped(self):
        stats = ma.Stats()
        msgs = [("in", "reply", {"from": "a@bigfirm.com", "to": "", "cc": "",
                                 "date": "", "message-id": ""})]
        self.assertEqual(ma.build_rows(msgs, self.idx, stats), [])
        self.assertEqual(stats.no_counterparty, 1)

    def test_notes_carry_no_email_text(self):
        msgs = [("in", "reply", {
            "from": "Attacker <a@bigfirm.com>", "to": "", "cc": "",
            "date": "Mon, 17 Aug 2026 09:00:00 -0400",
            "message-id": "<m4@mail.example>",
        })]
        rows = ma.build_rows(msgs, self.idx, ma.Stats())
        self.assertEqual(rows[0].notes, "auto: mail-activity in")


class TestHeaderDate(unittest.TestCase):
    def test_parses_rfc2822(self):
        self.assertEqual(ma.header_date({"date": "Mon, 17 Aug 2026 09:00:00 -0400"}), "2026-08-17")

    def test_unparseable_falls_back_to_today_not_crash(self):
        self.assertRegex(ma.header_date({"date": "not a date"}), r"^\d{4}-\d{2}-\d{2}$")


class TestAppendAndIdempotency(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.log = Path(self.tmp.name) / "log.csv"
        self._orig = ma.PIPELINES["auctus"]["log"]
        ma.PIPELINES["auctus"]["log"] = self.log

    def tearDown(self):
        ma.PIPELINES["auctus"]["log"] = self._orig
        self.tmp.cleanup()

    def _read(self):
        with self.log.open(encoding="utf-8", newline="") as fh:
            return list(csv.reader(fh))

    def _row(self, mid="<m1@mail.example>", company="Rosa Agency"):
        return ma.Row(date="2026-08-17", company=company, event="reply",
                      source=f"gmail:{mid}", notes="auto: mail-activity in",
                      message_id=mid, deal_id=company)

    def test_appends_missing_trailing_newline(self):
        # A log whose last line has no newline: the naive append merges rows.
        self.log.write_text("date,company,event,from_stage,to_stage,acv,source,notes\n"
                            "2026-06-10,MNS Real Estate,stage-change,sourced,meeting,,bmw:master,x",
                            encoding="utf-8")
        ma.append_rows("auctus", [self._row()])
        rows = self._read()
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[1][1], "MNS Real Estate")
        self.assertEqual(rows[2][1], "Rosa Agency")

    def test_written_row_shape_is_the_log_contract(self):
        self.log.write_text(",".join(ma.LOG_HEADER) + "\n", encoding="utf-8")
        ma.append_rows("auctus", [self._row()])
        rows = self._read()
        self.assertEqual(len(rows[1]), 8)
        date, company, event, frm, to, acv, source, notes = rows[1]
        self.assertEqual((frm, to, acv), ("", "", ""))  # never a stage move
        self.assertEqual(source, "gmail:<m1@mail.example>")

    def test_logged_sources_round_trip(self):
        self.log.write_text(",".join(ma.LOG_HEADER) + "\n", encoding="utf-8")
        r = self._row()
        ma.append_rows("auctus", [r])
        logged = ma.load_logged_sources("auctus")
        self.assertIn((r.message_id, r.company), logged)

    def test_second_run_appends_nothing(self):
        self.log.write_text(",".join(ma.LOG_HEADER) + "\n", encoding="utf-8")
        r = self._row()
        ma.append_rows("auctus", [r])
        before = self.log.read_bytes()
        # The filter main() applies, exercised directly.
        logged = ma.load_logged_sources("auctus")
        fresh = [x for x in [r] if (x.message_id, x.company) not in logged]
        self.assertEqual(fresh, [])
        ma.append_rows("auctus", fresh)
        self.assertEqual(self.log.read_bytes(), before, "log must be byte-identical")

    def test_message_id_with_comma_is_quoted_not_split(self):
        self.log.write_text(",".join(ma.LOG_HEADER) + "\n", encoding="utf-8")
        ma.append_rows("auctus", [self._row(mid="<a,b@mail.example>")])
        rows = self._read()
        self.assertEqual(len(rows[1]), 8)
        self.assertEqual(rows[1][6], "gmail:<a,b@mail.example>")


if __name__ == "__main__":
    unittest.main(verbosity=2)
