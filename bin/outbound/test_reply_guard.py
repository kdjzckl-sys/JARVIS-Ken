"""Offline tests for the reply guard in send_cdp.py (Ultron 2026-10-21 P1-2 and
its re-gate RG2-1..6, os/forge/audits/2026-10-21-send-cdp.md). No browser, no
network, no live data: deals.json, log.csv and the bosch sidecar are fixtures.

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

TODAY = "2026-10-21"   # a Wednesday
SENDER = "sender@auctus.test"


def write_fixture(tmp: Path) -> tuple[Path, Path, Path]:
    deals = {"deals": [
        {"id": "ev-hoboken", "title": "Engel & Volkers Hoboken / Jersey City", "stage": "contacted",
         "channels": {"email": "lisa@evre.com"}},
        {"id": "quiet-firm", "title": "Quiet Firm LLC", "stage": "contacted",
         "channels": {"email": "owner@quietfirm.com"}},
        {"id": "recent-firm", "title": "Recent Firm", "stage": "contacted", "channels": {"email": "r@recent.com"}},
        {"id": "friday-firm", "title": "Friday Firm", "stage": "contacted", "channels": {"email": "f@friday.com"}},
        {"id": "met-firm", "title": "Met Firm", "stage": "meeting", "channels": {"email": "a@met.com"}},
        {"id": "fresh-firm", "title": "Fresh Firm", "stage": "sourced", "channels": {"email": "b@fresh.com"}},
        {"id": "today-firm", "title": "Today Firm", "stage": "contacted", "channels": {"email": "c@today.com"}},
        {"id": "undated-firm", "title": "Undated Firm", "stage": "contacted", "channels": {"email": "d@undated.com"}},
        {"id": "shared-a", "title": "Shared A", "stage": "contacted", "channels": {"email": "x@shared.com"}},
        {"id": "shared-b", "title": "Shared B", "stage": "meeting", "channels": {"email": "y@sharedb.com"}},
        # Davis Realtors shape: the same firm twice, one record never worked.
        {"id": "dup-a", "title": "Dup Realty", "stage": "contacted", "channels": {"email": "info@dup.com"}},
        {"id": "dup-b", "title": "Dup Realty, Inc.", "stage": "sourced", "channels": {"email": "info@dup.com"}},
        {"id": "dup-c", "title": "Dupe Two", "stage": "contacted", "channels": {"email": "info@dupc.com"}},
        {"id": "dup-d", "title": "Dupe Two, Inc.", "stage": "sourced", "channels": {"email": "info@dupc.com"}},
        {"id": "note-firm", "title": "Note Firm", "stage": "contacted", "channels": {"email": "n@note.com"}},
        {"id": "call-firm", "title": "Call Firm", "stage": "contacted", "channels": {"email": "k@call.com"}},
        {"id": "draft-firm", "title": "Draft Firm", "stage": "contacted", "channels": {"email": "g@draft.com"}},
    ]}
    dp = tmp / "deals.json"
    dp.write_text(json.dumps(deals), encoding="utf-8")
    # bosch sidecar: a second contact on quiet-firm, and shared-b also claims x@shared.com.
    side = {"leads": {
        "quiet-firm": {"channels": {"email": {"value": "partner@quietfirm.com", "confidence": "verified"}}},
        "shared-b": {"channels": {"email": {"value": "x@shared.com", "confidence": "verified"}}},
    }}
    sp = tmp / "channels.json"
    sp.write_text(json.dumps(side), encoding="utf-8")
    lp = tmp / "log.csv"
    with lp.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["date", "company", "event", "from_stage", "to_stage", "acv", "source", "notes"])
        # The 10-20 regression: the log spells the title without the slash.
        w.writerow(["2026-10-19", "Engel & Volkers Hoboken Jersey City", "stage-change", "sourced", "contacted", "", "", ""])
        w.writerow(["2026-10-20", "Engel & Volkers Hoboken Jersey City", "stage-change", "contacted", "replied", "", "", ""])
        w.writerow(["2026-10-20", "Engel & Volkers Hoboken Jersey City", "stage-change", "replied", "contacted", "", "", ""])
        w.writerow(["2026-10-15", "Quiet Firm LLC", "stage-change", "sourced", "contacted", "", "", ""])
        w.writerow(["2026-10-19", "Recent Firm", "stage-change", "sourced", "contacted", "", "", ""])
        w.writerow(["2026-10-16", "Friday Firm", "stage-change", "sourced", "contacted", "", "", ""])
        w.writerow(["2026-10-21", "today-firm", "stage-change", "sourced", "contacted", "", "", ""])
        w.writerow(["2026-10-01", "Shared A", "stage-change", "sourced", "contacted", "", "", ""])
        w.writerow(["2026-10-15", "Dup Realty", "stage-change", "sourced", "contacted", "", "", ""])
        w.writerow(["2026-10-15", "Dupe Two", "stage-change", "sourced", "contacted", "", "", ""])
        w.writerow(["2026-10-20", "Dupe Two, Inc.", "email-sent", "", "contacted", "", "", ""])
        # RG3-1: Quiet Firm-shaped leads whose newest touch is a logged callback.
        w.writerow(["2026-10-15", "Note Firm", "stage-change", "sourced", "contacted", "", "", ""])
        w.writerow(["2026-10-20", "Note Firm", "note", "", "", "", "", "called back, asked for Thursday"])
        w.writerow(["2026-10-15", "Call Firm", "stage-change", "sourced", "contacted", "", "", ""])
        w.writerow(["2026-10-19", "Call Firm", "call", "", "", "", "", "connected"])
        w.writerow(["2026-10-15", "Draft Firm", "stage-change", "sourced", "contacted", "", "", ""])
        w.writerow(["2026-10-20", "Draft Firm", "drafted", "", "", "", "", "draft only"])
        w.writerow(["2026-10-20", "Draft Firm", "email-send-failed", "", "", "", "", "never delivered"])
    return dp, lp, sp


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self._saved = {k: getattr(tx, k) for k in ("DEALS", "LAMBO_LOG", "SIDECAR")}
        tx.DEALS, tx.LAMBO_LOG, tx.SIDECAR = write_fixture(self.tmp)
        self.book = tx.lead_book()
        self.hist = tx.lead_history(self.book)

    def tearDown(self):
        for k, v in self._saved.items():
            setattr(tx, k, v)

    def problem(self, today=TODAY, **m):
        return tx.reply_state_problem(m, self.book, self.hist, today=today, min_days=3)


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

    def test_undated_followup_refused(self):
        self.assertIn("no dated first touch",
                      self.problem(to="d@undated.com", lead_slug="undated-firm", touch="followup"))

    def test_unreadable_deals_refuses(self):
        tx.DEALS.write_text("{not json", encoding="utf-8")
        with self.assertRaises(tx.sg.Refused):
            tx.lead_book()

    def test_unreadable_sidecar_refuses(self):
        tx.SIDECAR.write_text("{not json", encoding="utf-8")
        with self.assertRaises(tx.sg.Refused):
            tx.lead_book()


class TestCallbackWindow(Base):
    """RG2-2 / RG2-6: N business days after the last logged touch, not 'before today'."""

    def test_same_day_refused(self):
        self.assertIn("0 business day", self.problem(to="c@today.com", lead_slug="today-firm", touch="followup"))

    def test_two_business_days_refused(self):
        self.assertIn("2 business day", self.problem(to="r@recent.com", lead_slug="recent-firm", touch="followup"))

    def test_weekend_does_not_count(self):
        # Fri 10-16 -> Tue 10-20 is Mon+Tue = 2; Wed 10-21 is the third.
        self.assertIsNotNone(self.problem(today="2026-10-20", to="f@friday.com", lead_slug="friday-firm",
                                          touch="followup"))
        self.assertIsNone(self.problem(to="f@friday.com", lead_slug="friday-firm", touch="followup"))

    def test_window_does_not_apply_to_first_touch(self):
        self.assertIsNone(self.problem(to="r@recent.com", lead_slug="recent-firm"))

    def test_callback_logged_as_note_starts_the_window(self):
        # RG3-1: 10-15 contact, 10-20 note -> 1 business day by Wed 10-21.
        self.assertIn("1 business day", self.problem(to="n@note.com", lead_slug="note-firm", touch="followup"))

    def test_call_row_starts_the_window(self):
        self.assertIn("2 business day", self.problem(to="k@call.com", lead_slug="call-firm", touch="followup"))

    def test_draft_and_failed_send_are_not_touches(self):
        # Only the 10-15 contact counts: 4 business days, so the follow-up passes.
        self.assertIsNone(self.problem(to="g@draft.com", lead_slug="draft-firm", touch="followup"))

    def test_business_day_count(self):
        self.assertEqual(tx.business_days_since("2026-10-16", "2026-10-19"), 1)
        self.assertEqual(tx.business_days_since("2026-10-21", "2026-10-21"), 0)


class TestAddressBinding(Base):
    """RG2-3: `to` must belong to `lead_slug`; second contacts from the sidecar still pass."""

    def test_replied_address_under_a_quiet_slug_is_refused(self):
        p = self.problem(to="lisa@evre.com", lead_slug="quiet-firm", touch="followup")
        self.assertIn("does not own", p)

    def test_sidecar_second_contact_passes(self):
        self.assertIsNone(self.problem(to="partner@quietfirm.com", lead_slug="quiet-firm", touch="followup"))

    def test_address_owned_by_no_lead_is_refused(self):
        self.assertIn("not any lead's own email", self.problem(to="x@nowhere.com", lead_slug="nope"))

    def test_every_owner_is_checked(self):
        # x@shared.com belongs to shared-a (quiet) AND shared-b (meeting): refuse.
        self.assertIn("shared-b", self.problem(to="x@shared.com", lead_slug="shared-a"))

    def test_unworked_duplicate_record_does_not_block_the_followup(self):
        self.assertIsNone(self.problem(to="info@dup.com", lead_slug="dup-a", touch="followup"))

    def test_followup_named_on_the_unworked_duplicate_is_refused(self):
        self.assertIn("never recorded as contacted",
                      self.problem(to="info@dup.com", lead_slug="dup-b", touch="followup"))

    def test_recent_touch_on_a_duplicate_starts_the_window(self):
        self.assertIn("1 business day", self.problem(to="info@dupc.com", lead_slug="dup-c", touch="followup"))


class TestInboxLayer(unittest.TestCase):
    def test_query_company_domain_covers_colleagues_and_is_quoted(self):
        self.assertEqual(tx.inbound_query("Lisa@EVRE.com"), 'in:anywhere from:("lisa@evre.com" OR @evre.com)')

    def test_query_freemail_is_address_only(self):
        self.assertEqual(tx.inbound_query("joe@gmail.com"), 'in:anywhere from:("joe@gmail.com")')

    def test_leading_dash_stays_inside_quotes(self):
        self.assertIn('"-x@acme.com"', tx.inbound_query("-x@acme.com"))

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


EMPTY = {"ready": True, "hash": "#search/q", "rows": [], "empty": True}
LOADING = {"ready": False, "hash": "#search/q"}
HIT = {"ready": True, "hash": "#search/q", "rows": [["a@b.com"]], "empty": False}


class TestStableNegative(unittest.TestCase):
    """RG2-5: one 'no match' paint is not enough; two consecutive reads are."""

    def setUp(self):
        self.saved = {k: getattr(tx, k) for k in ("open_tab", "close_tab", "websockets", "Page")}

        async def open_tab(url):
            return "t1", "ws://fake"

        class Conn:
            async def __aenter__(self):
                return self

            async def __aexit__(self, *a):
                return False

        tx.open_tab = open_tab
        tx.close_tab = lambda tid: None
        tx.websockets = SimpleNamespace(connect=lambda *a, **k: Conn())

    def tearDown(self):
        for k, v in self.saved.items():
            setattr(tx, k, v)

    def run_reads(self, reads):
        seq = iter(reads)

        class FakePage:
            def __init__(self, ws):
                pass

            async def ev(self, expr, ctxid=None):
                return next(seq, LOADING)

        tx.Page = FakePage
        return asyncio.run(tx.inbound_exists("a@b.com", tries=6, every=0))[0]

    def test_single_empty_then_hit_is_a_hit(self):
        self.assertIs(self.run_reads([EMPTY, HIT]), True)

    def test_empty_interrupted_by_loading_needs_two_in_a_row(self):
        self.assertIsNone(self.run_reads([EMPTY, LOADING, EMPTY, LOADING]))

    def test_two_consecutive_empties_are_clean(self):
        self.assertIs(self.run_reads([LOADING, EMPTY, EMPTY]), False)


class TestRunHolds(unittest.TestCase):
    """The effect point: a hit, an inconclusive search or a failed positive
    control never reaches send_one."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        cfgp = self.tmp / "gate.config.json"
        cfgp.write_text(json.dumps({"sender_identity": SENDER, "physical_address": "PO Box 1",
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
        self.control_ok = True
        self.searched = []

        async def who():
            return SENDER

        async def inbound(to, tries=15, every=2.0, address_only=None):
            self.searched.append((to, address_only))
            if to.startswith("zz-control-") or to == SENDER:
                return self.control_ok, "control"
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
        if not tx.sg.AUDIT_LOG.exists():
            return []
        return [json.loads(l) for l in tx.sg.AUDIT_LOG.read_text(encoding="utf-8").splitlines()]

    def run_batch(self):
        args = SimpleNamespace(authorized=str(self.tmp / "b1.authorized.json"), live=True, headed=False)
        return asyncio.run(tx.run(args))

    def sender(self, raise_after_click=False):
        async def send_one(m, address, before_click):
            before_click(m)
            if raise_after_click:
                raise ConnectionError("Gmail closed the compose tab")
            self.sent_to.append(m["to"])
            return {"status": "clicked"}
        return send_one

    def test_hit_and_inconclusive_are_held_quiet_one_sends(self):
        tx.send_one = self.sender()
        self.run_batch()
        self.assertEqual(self.sent_to, ["quiet@d.com"])
        holds = {r["to"] for r in self.audit_rows() if r["decision"] == "INBOUND_HOLD"}
        self.assertEqual(holds, {"replied@b.com", "flaky@c.com"})

    def test_positive_control_runs_both_probes_first(self):
        tx.send_one = self.sender()
        self.run_batch()
        self.assertTrue(self.searched[0][0].startswith("zz-control-") and self.searched[0][1] is False)
        self.assertEqual(self.searched[1], (SENDER, True))

    def test_failed_positive_control_sends_nothing(self):
        for bad in (False, None):
            self.control_ok = bad
            self.sent_to, self.searched = [], []
            tx.send_one = self.sender()
            with self.assertRaises(tx.sg.Refused):
                self.run_batch()
            self.assertEqual(self.sent_to, [])
            self.assertFalse(any(not s[0].startswith("zz-control-") and s[0] != SENDER for s in self.searched))

    def test_search_exception_holds(self):
        async def boom(to, tries=15, every=2.0, address_only=None):
            if to.startswith("zz-control-") or to == SENDER:
                return True, "control"
            raise RuntimeError("tab died")

        tx.inbound_exists, tx.send_one = boom, self.sender()
        self.run_batch()
        self.assertEqual(self.sent_to, [])

    def test_disconnect_after_click_is_not_a_send_failure(self):
        tx.send_one = self.sender(raise_after_click=True)
        self.run_batch()
        decisions = [(r["decision"], r.get("to")) for r in self.audit_rows()]
        self.assertIn(("CLICKED_DISCONNECTED", "quiet@d.com"), decisions)
        self.assertNotIn(("SEND_FAILED", "quiet@d.com"), decisions)
        self.assertIn(("SENT", "quiet@d.com"), decisions)


if __name__ == "__main__":
    unittest.main()
