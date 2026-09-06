#!/usr/bin/env python3
"""Tests for per-lane provenance in send_gate.py.

Class C. Stdlib only, no model, no keys, no network, no send path touched.

WHY THIS FILE EXISTS
--------------------
The gate proves provenance by requiring a recipient to already exist in a store.
Until 2026-09-06 there was exactly one store -- the Auctus deal store -- and the
Primerica lane read it too. That made the Primerica lane unsendable by
construction, because `import_warm_list.py` firewalls OUT every address in the
deal store on purpose. The two rules were in direct contradiction and nothing had
queued yet, so nothing had hit it.

The fix splits provenance per lane. These tests pin the half that matters: the
Primerica lane returns the `contacts` bucket and NOTHING ELSE. Three of the four
buckets the importer writes are deliberately not sendable, and a bug that quietly
promoted one of them would reach people Kenneth knows.

  python bin/outbound/test_send_gate_lanes.py
"""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import send_gate  # noqa: E402


def warm_list_fixture() -> dict:
    """A warm list shaped exactly like import_warm_list.py writes one."""
    return {
        "built": "2026-09-06",
        "counts": {"contacts": 3, "linkedin_only": 1, "review": 2, "prior_contact": 1},
        "contacts": [
            {"name": "Sam Friend", "email": "sam.friend@example.com", "channel": "email"},
            {"name": "Dana Cousin", "email": "dana.cousin@example.com", "channel": "email"},
            # Copied out of `review` rather than moved -- the half-done hand edit.
            {"name": "Ari Banker", "email": "ari.banker@example.com", "channel": "email"},
            # Malformed; the importer should not write this, but the gate is the
            # thing that must not send it.
            {"name": "Broken", "email": "not-an-address", "channel": "email"},
            # Right bucket, wrong channel.
            {"name": "Pat Paste", "email": "pat.paste@example.com", "channel": "linkedin"},
        ],
        "linkedin_only": [
            {"name": "Jo Nomail", "email": "", "channel": "linkedin"},
            {"name": "Kim Paste", "email": "kim.paste@example.com", "channel": "linkedin"},
        ],
        "review": [
            {"name": "Ari Banker", "email": "ari.banker@example.com",
             "career_flags": ["bank"]},
            {"name": "Lee Trader", "email": "lee.trader@example.com",
             "career_flags": ["trading"]},
        ],
        "prior_contact": [
            {"name": "Max Already", "email": "max.already@example.com",
             "status": "prior_contact"},
        ],
    }


class WarmListProvenance(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "warm-list.json"
        self.original = send_gate.WARM_LIST
        send_gate.WARM_LIST = self.path

    def tearDown(self):
        send_gate.WARM_LIST = self.original
        self.tmp.cleanup()

    def write(self, payload):
        self.path.write_text(json.dumps(payload), encoding="utf-8")

    def load(self):
        return send_gate.load_verified_recipients("primerica")

    # -- the sendable set -------------------------------------------------

    def test_contacts_bucket_is_sendable(self):
        self.write(warm_list_fixture())
        got = self.load()
        self.assertIn("sam.friend@example.com", got)
        self.assertIn("dana.cousin@example.com", got)
        self.assertEqual(got["sam.friend@example.com"], "Sam Friend")

    def test_review_bucket_never_sends(self):
        """The review bucket is Kenneth's call, row by row. Nothing crosses by default."""
        self.write(warm_list_fixture())
        self.assertNotIn("lee.trader@example.com", self.load())

    def test_linkedin_only_bucket_never_sends(self):
        """No email in the export, and CLAUDE.md section 6 forbids automating LinkedIn."""
        self.write(warm_list_fixture())
        self.assertNotIn("kim.paste@example.com", self.load())

    def test_prior_contact_never_sends(self):
        """Re-sending touch one to someone who already got it is the tell."""
        self.write(warm_list_fixture())
        self.assertNotIn("max.already@example.com", self.load())

    def test_copied_review_row_is_denied_not_promoted(self):
        """A row in BOTH contacts and review is a copy, not a move. Fail closed."""
        self.write(warm_list_fixture())
        self.assertNotIn("ari.banker@example.com", self.load())

    def test_non_email_channel_in_contacts_is_skipped(self):
        self.write(warm_list_fixture())
        self.assertNotIn("pat.paste@example.com", self.load())

    def test_malformed_address_is_skipped(self):
        self.write(warm_list_fixture())
        self.assertNotIn("not-an-address", self.load())

    def test_exact_sendable_set(self):
        """Pin the whole set -- a new permissive path shows up here as a diff."""
        self.write(warm_list_fixture())
        self.assertEqual(set(self.load()),
                         {"sam.friend@example.com", "dana.cousin@example.com"})

    # -- fail-closed ------------------------------------------------------

    def test_missing_store_denies(self):
        with self.assertRaises(send_gate.Denied):
            self.load()

    def test_unreadable_store_denies(self):
        self.path.write_text("{ not json", encoding="utf-8")
        with self.assertRaises(send_gate.Denied):
            self.load()

    def test_store_without_contacts_denies(self):
        self.write({"built": "2026-09-06", "review": []})
        with self.assertRaises(send_gate.Denied):
            self.load()

    def test_list_shaped_store_denies(self):
        """A bare list is the deal store's shape, not the warm list's."""
        self.write([{"email": "sam.friend@example.com"}])
        with self.assertRaises(send_gate.Denied):
            self.load()

    def test_empty_contacts_is_empty_not_an_error(self):
        self.write({"contacts": [], "review": [], "linkedin_only": [], "prior_contact": []})
        self.assertEqual(self.load(), {})


class LaneRouting(unittest.TestCase):
    def test_unknown_lane_denies(self):
        with self.assertRaises(send_gate.Denied):
            send_gate.load_verified_recipients("altego")

    def test_lanes_are_declared(self):
        self.assertEqual(set(send_gate.LANES), {"auctus", "primerica"})

    def test_default_lane_is_auctus(self):
        """Changing the default would silently re-point every existing caller."""
        import inspect
        sig = inspect.signature(send_gate.load_verified_recipients)
        self.assertEqual(sig.parameters["lane"].default, "auctus")

    def test_auctus_lane_still_reads_the_deal_store(self):
        """The Auctus lane is live. This split must not have moved it."""
        if not send_gate.LEAD_STORE.exists():
            self.skipTest("deal store not present on this box")
        got = send_gate.load_verified_recipients("auctus")
        self.assertGreater(len(got), 0)

    def test_the_two_stores_are_different_files(self):
        self.assertNotEqual(send_gate.LEAD_STORE, send_gate.WARM_LIST)


class Firewall(unittest.TestCase):
    """The property the lane split exists to preserve.

    `import_warm_list.py` excludes every Auctus deal-store address from the warm
    list. If the gate ever unioned the two stores to 'fix' provenance, a Primerica
    message could reach a live Auctus prospect mid-sequence. Pin that the
    Primerica lane reads one store, not two.
    """

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "warm-list.json"
        self.original = send_gate.WARM_LIST
        send_gate.WARM_LIST = self.path

    def tearDown(self):
        send_gate.WARM_LIST = self.original
        self.tmp.cleanup()

    def test_deal_store_addresses_are_not_reachable_on_the_primerica_lane(self):
        if not send_gate.LEAD_STORE.exists():
            self.skipTest("deal store not present on this box")
        self.path.write_text(json.dumps({"contacts": []}), encoding="utf-8")
        auctus = send_gate.load_verified_recipients("auctus")
        primerica = send_gate.load_verified_recipients("primerica")
        self.assertTrue(auctus)
        self.assertEqual(set(auctus) & set(primerica), set())


if __name__ == "__main__":
    unittest.main(verbosity=2)
