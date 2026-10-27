"""Tests for auctus_mail_triage: the pure classification and ledger logic.
Synthetic threads only. No real lead, person or address appears here."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import auctus_mail_triage as mt  # noqa: E402

ME = "sender@auctus.example"
BOOK = {"owner@acme-realty.example": "acme-realty", "info@solo.example": "solo-co",
        "pat@gmail.com": "pat-brokerage"}
DOMS = mt.domain_book(BOOK)


def msg(frm, body, to=None, date="2026-10-27", name="X"):
    return {"from": frm, "name": name, "date": date, "to": to or [], "body": body, "full": body}


def thread(subject, *msgs, th="t1"):
    return {"th": th, "subject": subject, "msgs": list(msgs)}


SENT = msg(ME, "Hi,\n\nquestion about your files.\n\nIf you'd rather not hear from me, reply stop and I won't write again.",
           to=["owner@acme-realty.example"], date="2026-10-20")


class Classify(unittest.TestCase):
    def c(self, t):
        return mt.classify(t, ME, BOOK, DOMS)

    def test_human_reply_from_lead(self):
        it = self.c(thread("Re: files", SENT, msg("owner@acme-realty.example", "Sure, happy to chat. What works?")))
        self.assertEqual(it["bucket"], "lead_reply")
        self.assertEqual(it["lead"], "acme-realty")
        self.assertEqual(it["match"], "address")

    def test_colleague_at_lead_domain_counts(self):
        it = self.c(thread("Re: files", SENT, msg("assistant@acme-realty.example", "Forwarding to the owner.")))
        self.assertEqual((it["bucket"], it["lead"], it["match"]), ("lead_reply", "acme-realty", "domain"))

    def test_freemail_domain_never_matches_by_domain(self):
        it = self.c(thread("hello", msg("stranger@gmail.com", "Saw your post, can we talk?")))
        self.assertEqual(it["bucket"], "unknown_human")
        self.assertEqual(it["lead"], "")

    def test_out_of_office_is_not_a_reply(self):
        it = self.c(thread("Automatic reply: files", SENT,
                           msg("owner@acme-realty.example", "I am out of the office until Monday.")))
        self.assertEqual(it["bucket"], "auto_reply")

    def test_opt_out(self):
        it = self.c(thread("Re: files", SENT, msg("owner@acme-realty.example", "Please remove us from your list.")))
        self.assertEqual(it["bucket"], "opt_out")

    def test_quoted_own_footer_is_not_an_opt_out(self):
        body = ("Yes, call me Friday.\n\nIf you'd rather not hear from me, reply stop and I won't write again.")
        it = self.c(thread("Re: files", SENT, msg("owner@acme-realty.example", body)))
        self.assertEqual(it["bucket"], "lead_reply")

    def test_meeting_link(self):
        it = self.c(thread("Re: files", SENT, msg("owner@acme-realty.example",
                                                  "Grab time here: https://calendly.com/someone/30min")))
        self.assertEqual(it["bucket"], "lead_meeting")

    def test_bounce_recovers_dead_address_from_dsn(self):
        dsn = "Address not found\nFinal-Recipient: rfc822; info@solo.example\nStatus: 5.1.1"
        it = self.c(thread("Delivery Status Notification (Failure)",
                           msg(ME, "hi", to=["info@solo.example"]),
                           msg("mailer-daemon@googlemail.com", dsn, name="Mail Delivery Subsystem")))
        self.assertEqual((it["bucket"], it["address"], it["lead"]), ("bounce", "info@solo.example", "solo-co"))

    def test_bounce_without_dsn_uses_last_sent_recipient(self):
        it = self.c(thread("Undeliverable: files", msg(ME, "hi", to=["info@solo.example"]),
                           msg("postmaster@solo.example", "could not be delivered")))
        self.assertEqual((it["bucket"], it["address"]), ("bounce", "info@solo.example"))

    def test_calendly_new_event_is_booking(self):
        body = "A new event has been scheduled.\nInvitee Email:\npat@gmail.com\nEvent Date/Time: ..."
        it = self.c(thread("New Event: Pat - 10:00am Fri, Oct 30, 2026 - Free 20-minute call",
                           msg("notifications@calendly.com", body)))
        self.assertEqual((it["bucket"], it["address"], it["lead"]), ("booking", "pat@gmail.com", "pat-brokerage"))

    def test_calendly_cancel_is_not_a_booking(self):
        it = self.c(thread("Canceled: Pat - Free 20-minute call", msg("notifications@calendly.com", "Invitee Email: pat@gmail.com")))
        self.assertEqual(it["bucket"], "system")

    def test_vendor_noise_is_system(self):
        it = self.c(thread("Your invoice", msg("no-reply@vendor.example", "Thanks for your payment")))
        self.assertEqual(it["bucket"], "system")

    def test_thread_with_only_our_mail_is_skipped(self):
        self.assertIsNone(self.c(thread("files", SENT)))

    def test_judged_on_latest_inbound(self):
        it = self.c(thread("Re: files", SENT,
                           msg("owner@acme-realty.example", "I am out of the office until Monday.", date="2026-10-21"),
                           msg("owner@acme-realty.example", "Back now. Friday at 10 works.", date="2026-10-26")))
        self.assertEqual((it["bucket"], it["date"]), ("lead_reply", "2026-10-26"))


class Ledger(unittest.TestCase):
    TITLES = {"acme-realty": "Acme Realty", "solo-co": "Solo Co"}

    def item(self, bucket, **kw):
        base = {"th": "t9", "date": "2026-10-27", "from": "owner@acme-realty.example", "name": "",
                "subject": "Re: files", "snippet": "", "lead": "acme-realty", "match": "address",
                "address": "owner@acme-realty.example", "bucket": bucket}
        base.update(kw)
        return base

    def run_rows(self, items, sends=(), notes="", replied=None, logged=None, supp=None):
        return mt.ledger_rows(list(items), list(sends), self.TITLES, notes, replied or set(),
                              logged or set(), supp or set())

    def test_reply_moves_stage_once(self):
        rows, supp = self.run_rows([self.item("lead_reply"), self.item("lead_reply", th="t10")])
        self.assertEqual([r[2] for r in rows], ["stage-change", "note"])
        self.assertEqual(rows[0][4], "replied")
        self.assertEqual(supp, [])

    def test_idempotent_on_thread_id(self):
        rows, _ = self.run_rows([self.item("lead_reply")], notes="earlier row; th=t9")
        self.assertEqual(rows, [])

    def test_auto_reply_never_changes_stage(self):
        rows, _ = self.run_rows([self.item("auto_reply")])
        self.assertEqual([r[2] for r in rows], ["note"])

    def test_opt_out_suppresses(self):
        rows, supp = self.run_rows([self.item("opt_out")])
        self.assertEqual(rows[0][4], "replied")
        self.assertTrue(supp and supp[0].startswith("owner@acme-realty.example"))

    def test_bounce_suppresses_without_stage(self):
        rows, supp = self.run_rows([self.item("bounce", lead="solo-co", address="info@solo.example")])
        self.assertEqual([r[2] for r in rows], ["note"])
        self.assertIn("info@solo.example", supp[0])

    def test_already_suppressed_not_repeated(self):
        _, supp = self.run_rows([self.item("bounce", address="info@solo.example")], supp={"info@solo.example"})
        self.assertEqual(supp, [])

    def test_unknown_and_system_write_nothing(self):
        rows, supp = self.run_rows([self.item("unknown_human", lead=""), self.item("system", lead="")])
        self.assertEqual((rows, supp), ([], []))

    def test_hand_send_logged_once_per_company_day(self):
        s = {"th": "s1", "date": "2026-10-27", "to": "owner@acme-realty.example", "lead": "acme-realty", "subject": "Re: files"}
        rows, _ = self.run_rows([], sends=[s, dict(s, th="s2")])
        self.assertEqual([r[2] for r in rows], ["email-sent"])
        rows, _ = self.run_rows([], sends=[s], logged={("acme realty", "2026-10-27")})
        self.assertEqual(rows, [])


if __name__ == "__main__":
    unittest.main()
