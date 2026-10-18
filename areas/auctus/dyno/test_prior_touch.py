#!/usr/bin/env python3
"""Tests for prior_touch: the same PERSON under a different lead id must read as touched."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import prior_touch as pt  # noqa: E402

DRAFT = """---
lead_id: {lid}
contact: {name}
title: Managing Partner, {firm}
linkedin: {li}
---

## Connection request
hi
"""


class PriorTouch(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        t = Path(self.tmp.name)
        (t / "drafts").mkdir()
        (t / "drafts" / "acme-old.md").write_text(DRAFT.format(
            lid="acme-old", name="Dana Reyes", firm="Acme Advisors LLC",
            li="https://www.linkedin.com/in/danareyes/"), encoding="utf-8")
        (t / "cruise" / "w42").mkdir(parents=True)
        (t / "cruise" / "w42" / "outbox.json").write_text(json.dumps(
            {"messages": [{"to": "Sam@Bolt.com", "lead_id": "bolt-old"}]}), encoding="utf-8")
        self.idx = pt.PriorIndex.build(apex_dirs=(t / "drafts",), cruise_root=t / "cruise")

    def tearDown(self):
        self.tmp.cleanup()

    def test_same_linkedin_different_lead_id(self):
        self.assertEqual(self.idx.touched(linkedin="http://linkedin.com/in/DanaReyes?trk=x"), "acme-old")

    def test_same_email(self):
        self.assertEqual(self.idx.touched(email="sam@bolt.com"), "bolt-old")

    def test_name_plus_firm_fallback(self):
        self.assertEqual(self.idx.touched(name="Dana Reyes", firm="Acme Advisors, Inc."), "acme-old")

    def test_different_person_is_fresh(self):
        self.assertEqual(self.idx.touched(linkedin="https://linkedin.com/in/someoneelse",
                                          name="Pat Lee", firm="Other Co"), "")

    def test_same_name_different_firm_is_fresh(self):
        self.assertEqual(self.idx.touched(name="Dana Reyes", firm="Zenith Group"), "")


if __name__ == "__main__":
    unittest.main(verbosity=1)
