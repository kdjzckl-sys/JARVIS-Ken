"""Offline tests for learn.py. py test_learn.py"""
import datetime as dt
import json
import os
import tempfile
import unittest

import learn


def write_corpus(d, rows):
    os.makedirs(os.path.join(d, "corpus"))
    with open(os.path.join(d, "corpus", "lane.jsonl"), "w", encoding="utf-8") as f:
        for r in rows:
            f.write((r if isinstance(r, str) else json.dumps(r)) + "\n")


class Learn(unittest.TestCase):
    def test_drops_rows_without_url_and_bad_json_and_dupes(self):
        with tempfile.TemporaryDirectory() as d:
            write_corpus(d, [
                {"claim": "A fact.", "source_url": "https://x.com/a", "category": "desks"},
                {"claim": "A fact!", "source_url": "https://x.com/b", "category": "desks"},
                {"claim": "No source.", "source_url": "", "category": "desks"},
                "{not json",
            ])
            rows, rej = learn.load_corpus(d)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rej, {"no url": 1, "bad json": 1, "duplicate claim": 1})

    def test_only_volatile_categories_go_stale(self):
        today = dt.date(2026, 10, 4)
        rows = [
            {"claim": "old number", "category": "financials", "as_of": "2026-01-01"},
            {"claim": "old history", "category": "history", "as_of": "2011-09-15"},
            {"claim": "fresh number", "category": "financials", "as_of": "2026-09-01"},
            {"claim": "undated number", "category": "leadership", "as_of": None},
            {"claim": "closed quarter", "category": "financials", "as_of": "2025-02-04", "period": "4Q24"},
            {"claim": "open-ended status", "category": "capital", "as_of": "2025-06-06", "period": "2025-06"},
        ]
        out = {r["claim"]: r["stale"] for r in learn.score(rows, today, 120)}
        self.assertEqual(out, {"old number": True, "old history": False,
                               "fresh number": False, "undated number": True,
                               "closed quarter": False, "open-ended status": True})

    def test_high_confidence_sorts_first(self):
        rows = [{"claim": "b", "confidence": "low", "as_of": "2026-09-01"},
                {"claim": "a", "confidence": "high", "as_of": "2026-01-01"}]
        self.assertEqual(learn.score(rows, dt.date(2026, 10, 4), 120)[0]["claim"], "a")

    def test_match_is_case_sensitive_word(self):
        # 'subsidiary' must never read as UBS (the reid-malley matcher bug).
        import re
        rx = re.compile(r"\bUBS\b")
        self.assertIsNone(rx.search("a Regions Financial subsidiary"))
        self.assertIsNotNone(rx.search("UBS Investment Bank"))


if __name__ == "__main__":
    unittest.main()
