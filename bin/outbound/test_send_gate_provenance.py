#!/usr/bin/env python3
"""Auctus provenance must be POSITIVE verification, not "email-shaped string in a deal".

ANVIL finding 2026-10-17: _emails_in() walked every string in a deal (notes too)
and a guessed first.last@ passed the final gate. Pin the replacement rule:
dyno-routed-to-cruise + the lead's own channels.email, or bosch sidecar "verified".
Run: python bin/outbound/test_send_gate_provenance.py
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import send_gate as g  # noqa: E402


class Provenance(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        t = Path(self.tmp.name)
        self.saved = (g.LEAD_STORE, g.ROUTING, g.SIDECAR)
        g.LEAD_STORE, g.ROUTING, g.SIDECAR = t / "deals.json", t / "outbound.json", t / "channels.json"
        g.LEAD_STORE.write_text(json.dumps({"deals": [
            {"id": "routed-ok", "channels": {"email": "Dana@RoutedFirm.com"},
             "notes": "also try boss@routedfirm.com"},
            {"id": "routed-template", "channels": {"email": "first.last@templatefirm.com"}},
            {"id": "routed-runtogether", "channels": {"email": "firstinitiallastname@runfirm.com"}},
            {"id": "routed-firstname", "channels": {"email": "firstname@namefirm.com"}},
            {"id": "routed-underscore", "channels": {"email": "first_last@underfirm.com"}},
            {"id": "routed-real-first", "channels": {"email": "firstclass@realfirm.com"}},
            {"id": "not-routed", "channels": {"email": "owner@unrouted.com"}},
            {"id": "notes-only", "channels": {}, "notes": "guessed jane.doe@notes.com"},
            {"id": "email-failed", "channels": {"email": "sam@failed.com"}},
        ]}), encoding="utf-8")
        g.ROUTING.write_text(json.dumps({"per_lead": [
            {"lead_id": "routed-ok", "verified": True, "channels": ["cruise"], "checks": {"email": "pass"}},
            {"lead_id": "routed-template", "verified": True, "channels": ["cruise"], "checks": {"email": "pass"}},
            {"lead_id": "routed-runtogether", "verified": True, "channels": ["cruise"], "checks": {"email": "pass"}},
            {"lead_id": "routed-firstname", "verified": True, "channels": ["cruise"], "checks": {"email": "pass"}},
            {"lead_id": "routed-underscore", "verified": True, "channels": ["cruise"], "checks": {"email": "pass"}},
            {"lead_id": "routed-real-first", "verified": True, "channels": ["cruise"], "checks": {"email": "pass"}},
            {"lead_id": "email-failed", "verified": True, "channels": ["apex"], "checks": {"email": "fail"}},
        ]}), encoding="utf-8")
        g.SIDECAR.write_text(json.dumps({"leads": {
            "bosch-ok": {"channels": {"email": {"value": "pat@verifiedfirm.com", "confidence": "verified"}}},
            "bosch-guess": {"channels": {"email": {"value": "bud@guessfirm.com", "confidence": "guessed"}}},
        }}), encoding="utf-8")

    def tearDown(self):
        g.LEAD_STORE, g.ROUTING, g.SIDECAR = self.saved
        self.tmp.cleanup()

    def test_rule(self):
        got = g.load_verified_recipients("auctus")
        self.assertIn("dana@routedfirm.com", got, "dyno-routed lead's own email field passes")
        self.assertIn("pat@verifiedfirm.com", got, "bosch 'verified' passes")
        self.assertIn("firstclass@realfirm.com", got, "a real local-part that starts with 'first' still passes")
        self.assertNotIn("firstinitiallastname@runfirm.com", got, "run-together placeholder is never provenance")
        self.assertNotIn("firstname@namefirm.com", got, "'firstname' placeholder is never provenance")
        self.assertNotIn("first_last@underfirm.com", got, "underscore placeholder is never provenance")
        for bad, why in [
            ("boss@routedfirm.com", "an address in notes is never provenance"),
            ("first.last@templatefirm.com", "a template local-part is never provenance"),
            ("owner@unrouted.com", "a lead dyno didn't route to cruise is not sendable"),
            ("jane.doe@notes.com", "notes-only guesses are not sendable"),
            ("sam@failed.com", "email check failed -> not sendable"),
            ("bud@guessfirm.com", "bosch 'guessed' is not verified"),
        ]:
            self.assertNotIn(bad, got, why)


if __name__ == "__main__":
    unittest.main(verbosity=1)
