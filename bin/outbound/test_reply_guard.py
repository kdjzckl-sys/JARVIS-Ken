"""Offline tests for the reply guard in send_cdp.py (Ultron 2026-10-21 P1-2,
os/forge/audits/2026-10-21-send-cdp.md). No browser, no network, no live data:
deals.json and log.csv are fixtures in a temp dir.

Run: python -m pytest bin/outbound/test_reply_guard.py -q
"""

import asyncio
import csv
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import send_cdp as tx  # noqa: E402

TODAY = "2026-10-21"


def write_fixture(tmp: Path) -> tuple[Path, Path]:
    deals = {"deals": [
        {"id": "ev-hoboken", "title": "Engel & Volkers Hoboken / Jersey City", "stage": "contacted",
         "channels": {"email": "lisa@evre.com"}},
        {"id": "quiet-firm", "title": "Quiet Firm LLC", "stage": "contacted",
         "channels": {"email": "owner@quietfirm.com"}},
        {"id": "met-firm", "title": "Met Firm", "stage": "meeting", "channels": {"email": "a@met.com"}},
        {"id": "fresh-firm", "title": "Fresh Firm", "stage": "sourced", "channels": {"email": "b@fresh.com"}},
        {"id": "today-firm", "title": "Today Firm", "stage": "contacted", "channels": {"email": "c@today.com"}},
        {"id": "undated-firm", "title": "Undated Firm", "stage": "contacted", "channels": {"email": "d@undated.com"}},
    ]}
    dp = tmp / "deals.json"
    dp.write_text(json.dumps(deals), encoding="utf-8")
    lp = tmp / "log.csv"
    with lp.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["date", "company", "event", "from_stage", "to_stage", "acv", "source", "notes"])
        # The 10-20 regression: the log spells the title without the slash.
        w.writerow(["2026-10-19", "Engel & Volkers Hoboken Jersey City", "stage-change", "sourced", "contacted", "", "", ""])
        w.writerow(["2026-10-20", "Engel & Volkers Hoboken Jersey City", "stage-change", "contacted", "replied", "", "", ""])
        w.writerow(["2026-10-20", "Engel & Volkers Hoboken Jersey City", "stage-change", "replied", "contacted", "", "", ""])
        w.writerow(["2026-10-19", "Quiet Firm LLC", "stage-change", "sourced", "contacted", "", "", ""])
        w.writerow(["2026-10-21", "today-firm", "stage-change", "sourced", "contacted", "", "", ""])
    return dp, lp


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self._saved = {k: getattr(tx, k) for k in ("DEALS", "LAMBO_LOG")}
        tx.DEALS, tx.LAMBO_LOG = write_fixture(self.tmp)
        self.book = tx.lead_book()
        self.hist = tx.lead_history(self.book)

    def tearDown(self):
        for k, v in self._saved.items():
            setattr(tx, k, v)

    def problem(self, **m):
        return tx.reply_state_problem(m, self.book, self.hist, today=TODAY)


class TestLedgerLayer(Base):
    def test_reply_found_despite_title_mismatch(self):
        p = self.problem(to="lisa@evre.com", lead_slug="ev-hoboken", touch="followup")
        self.assertIsNotNone(p)
        self.assertIn("replied", p)

    def test_reply_found_by_address_without_slug(self):
        self.assertIsNotNone(self.problem(to="lisa@evre.com"))

    def test_quiet_contacted_lead_followup_passes(self):
        self.assertIsNone(self.problem(to="owner@quietfirm.com", lead_slug="quiet-firm", touch="followup"))

    def test_meeting_stage_is_lambos(self):
        self.assertIn("lambo owns", self.problem(to="a@met.com", lead_slug="met-firm"))

    def test_followup_to_never_contacted_lead(self):
        self.assertIn("never recorded as contacted",
                      self.problem(to="b@fresh.com", lead_slug="fresh-firm", touch="followup"))

    def test_first_touch_to_sourced_lead_still_allowed(self):
        self.assertIsNone(self.problem(to="b@fresh.com", lead_slug="fresh-firm", touch="first"))

    def test_same_day_followup_refused(self):
        self.assertIn("same day", self.problem(to="c@today.com", lead_slug="today-firm", touch="followup"))

    def test_undated_followup_refused(self):
        self.assertIn("no dated first touch",
                      self.problem(to="d@undated.com", lead_slug="undated-firm", touch="followup"))

    def test_unknown_lead_refused(self):
        self.assertIn("no lead record", self.problem(to="x@nowhere.com", lead_slug="nope"))

    def test_unreadable_deals_refuses(self):
        tx.DEALS.write_text("{not json", encoding="utf-8")
        with self.assertRaises(tx.sg.Refused):
            tx.lead_book()


class TestInboxLayer(unittest.TestCase):
    def test_query_company_domain_covers_colleagues(self):
        self.assertEqual(tx.inbound_query("Lisa@EVRE.com"), "in:anywhere from:(lisa@evre.com OR @evre.com)")

    def test_query_freemail_is_address_only(self):
        self.assertEqual(tx.inbound_query("joe@gmail.com"), "in:anywhere from:(joe@gmail.com)")

    def test_not_loaded_is_unknown(self):
        self.assertIsNone(tx.read_search(None, "a@b.com"))
        self.assertIsNone(tx.read_search({"ready": False, "hash": "#search/x"}, "a@b.com"))

    def test_wrong_view_is_unknown(self):
        v = {"ready": True, "hash": "#inbox", "rows": [], "empty": True}
        self.assertIsNone(tx.read_search(v, "a@b.com"))

    def test_hit_from_sender(self):
        v = {"ready": True, "hash": "#search/q", "rows": [["me@x.com", "a@b.com"]], "empty": False}
        self.assertTrue(tx.read_search(v, "a@b.com"))

    def test_hit_from_colleague_on_company_domain(self):
        v = {"ready": True, "hash": "#search/q", "rows": [["boss@b.com"]], "empty": False}
        self.assertTrue(tx.read_search(v, "a@b.com"))

    def test_other_gmail_user_is_not_a_hit_but_not_clean_either(self):
        v = {"ready": True, "hash": "#search/q", "rows": [["someone@gmail.com"]], "empty": False}
        self.assertIsNone(tx.read_search(v, "joe@gmail.com"))

    def test_clean_only_when_gmail_says_no_match(self):
        v = {"ready": True, "hash": "#search/q", "rows": [], "empty": True}
        self.assertIs(tx.read_search(v, "a@b.com"), False)
        v = {"ready": True, "hash": "#search/q", "rows": [], "empty": False}
        self.assertIsNone(tx.read_search(v, "a@b.com"))


class TestRunHolds(unittest.TestCase):
    """The effect point: a hit or an inconclusive search never reaches send_one."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        cfgp = self.tmp / "gate.config.json"
        cfgp.write_text(json.dumps({"sender_identity": "sender@auctus.test", "physical_address": "PO Box 1",
                                    "daily_cap": 10}), encoding="utf-8")
        names = ("launch_chrome", "stop_chrome", "signed_in_as", "inbound_exists", "send_one",
                 "sent_folder_subjects", "preflight", "reverify", "transported_today", "in_window", "GAP_SEC")
        self.saved_tx = {k: getattr(tx, k) for k in names}
        self.saved_sg = {k: getattr(tx.sg, k) for k in ("CONFIG_PATH", "AUDIT_LOG", "KILLSWITCH", "load_authorized")}
        tx.sg.CONFIG_PATH = cfgp
        tx.sg.AUDIT_LOG = self.tmp / "audit.jsonl"
        tx.sg.KILLSWITCH = self.tmp / "KILLSWITCH"
        self.msgs = [{"to": "replied@b.com", "subject": "s1", "body": "x", "lead_slug": "l1"},
                     {"to": "flaky@c.com", "subject": "s2", "body": "x", "lead_slug": "l2"},
                     {"to": "quiet@d.com", "subject": "s3", "body": "x", "lead_slug": "l3"}]
        tx.sg.load_authorized = lambda p: ("b1", list(self.msgs))
        tx.launch_chrome = lambda headed=False: None
        tx.stop_chrome = lambda proc: None
        tx.preflight = lambda live: (True, [])
        tx.reverify = lambda msgs, exclude: (msgs, [])
        tx.transported_today = lambda: 0
        tx.in_window = lambda now=None: True
        tx.GAP_SEC = (0, 0)

        async def who():
            return "sender@auctus.test"

        async def inbound(to, tries=15, every=2.0):
            return {"replied@b.com": True, "flaky@c.com": None}.get(to, False), "q"

        async def subjects():
            return ["s3"]

        tx.signed_in_as, tx.inbound_exists, tx.sent_folder_subjects = who, inbound, subjects
        self.sent_to = []

    def tearDown(self):
        for k, v in self.saved_tx.items():
            setattr(tx, k, v)
        for k, v in self.saved_sg.items():
            setattr(tx.sg, k, v)

    def audit_rows(self):
        return [json.loads(l) for l in tx.sg.AUDIT_LOG.read_text(encoding="utf-8").splitlines()]

    def run_batch(self):
        args = SimpleNamespace(authorized=str(self.tmp / "b1.authorized.json"), live=True, headed=False)
        return asyncio.run(tx.run(args))

    def test_hit_and_inconclusive_are_held_quiet_one_sends(self):
        async def send_one(m, address, before_click):
            before_click(m)
            self.sent_to.append(m["to"])
            return {"status": "clicked"}

        tx.send_one = send_one
        self.run_batch()
        self.assertEqual(self.sent_to, ["quiet@d.com"])
        holds = {r["to"] for r in self.audit_rows() if r["decision"] == "INBOUND_HOLD"}
        self.assertEqual(holds, {"replied@b.com", "flaky@c.com"})

    def test_search_exception_holds(self):
        async def boom(to, tries=15, every=2.0):
            raise RuntimeError("tab died")

        async def send_one(m, address, before_click):
            self.sent_to.append(m["to"])
            return {"status": "clicked"}

        tx.inbound_exists, tx.send_one = boom, send_one
        self.run_batch()
        self.assertEqual(self.sent_to, [])

    def test_disconnect_after_click_is_not_a_send_failure(self):
        async def send_one(m, address, before_click):
            before_click(m)
            raise ConnectionError("Gmail closed the compose tab")

        tx.send_one = send_one
        self.run_batch()
        decisions = [(r["decision"], r.get("to")) for r in self.audit_rows()]
        self.assertIn(("CLICKED_DISCONNECTED", "quiet@d.com"), decisions)
        self.assertNotIn(("SEND_FAILED", "quiet@d.com"), decisions)
        self.assertIn(("SENT", "quiet@d.com"), decisions)


if __name__ == "__main__":
    unittest.main()
