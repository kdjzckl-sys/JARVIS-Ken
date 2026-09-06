"""Regression tests for the exemption discriminators.

Each of the three discriminators in exempt_propose.py has a MEASURED failure
mode. The failures are the reason the tool refuses to recommend on a split
vote, so they are pinned here: if a future edit makes one of them pass, the
justification for the unanimity rule has quietly evaporated and somebody
should notice.

Class C. No LLM, no keys, no network. Offline.
"""
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "bin", "slop"))

import exempt_propose as ep  # noqa: E402


def canon(exclude):
    return ep.read(ep.CANON, exclude=exclude)


class Unanimity(unittest.TestCase):
    def test_all_exempt(self):
        self.assertEqual(ep.unanimity(["exempt"] * 3), "exempt")

    def test_all_keep(self):
        self.assertEqual(ep.unanimity(["keep"] * 3), "keep")

    def test_presence_gate_short_circuits_to_keep(self):
        # Below --min-canon the other two are never computed; one live vote.
        self.assertEqual(ep.unanimity(["keep", None, None]), "keep")

    def test_split_is_undecidable_not_majority(self):
        self.assertEqual(ep.unanimity(["exempt", "keep", "exempt"]), "undecidable")
        self.assertEqual(ep.unanimity(["keep", "exempt", "keep"]), "undecidable")

    def test_empty_is_undecidable(self):
        self.assertEqual(ep.unanimity([None, None, None]), "undecidable")


class SelfReferentialCanon(unittest.TestCase):
    """docs/slop-layer.md NAMES the tells. A citation reads as usage."""

    def setUp(self):
        self.rx = re.compile(r"\bdelve\w*\b", re.I)
        self.rx2 = re.compile(r"\butilize\w*\b", re.I)

    def test_the_doc_about_tells_is_the_only_canon_source_of_delve(self):
        with_doc = "\n".join(t for _f, t in canon(()))
        self.assertTrue(self.rx.search(with_doc),
                        "expected docs/slop-layer.md to put `delve` in the canon")
        self.assertTrue(self.rx2.search(with_doc))

    def test_excluding_it_removes_delve_and_utilize_entirely(self):
        without = "\n".join(t for _f, t in canon(ep.CANON_EXCLUDE))
        self.assertIsNone(self.rx.search(without),
                          "`delve` survived the exclusion -- a second doc now cites it, "
                          "so CANON_EXCLUDE needs that file too")
        self.assertIsNone(self.rx2.search(without))

    def test_exclusion_list_is_not_silently_empty(self):
        self.assertIn("docs/slop-layer.md", ep.CANON_EXCLUDE)


class PresenceIsNotADiscriminator(unittest.TestCase):
    """Failure mode #1: presence exempts anything Kenneth wrote, incl. English."""

    def test_genuinely_clears_the_presence_test(self):
        text = "\n".join(t for _f, t in canon(ep.CANON_EXCLUDE))
        n = len(re.findall(r"\bgenuine\w*\b", text, re.I))
        self.assertGreaterEqual(
            n, 3,
            "`genuinely` no longer clears presence; the docstring's example is stale")


class ClarityIsNotEvidence(unittest.TestCase):
    """docs/slop-layer.md 4: SLOP and WORDINESS never merge."""

    def test_lexicon_still_separates_the_two_categories(self):
        import json
        with open(os.path.join(ROOT, "bin", "slop", "lexicon.json"),
                  encoding="utf-8") as fh:
            lex = json.load(fh)
        cats = {f.get("category") for f in lex["families"].values()}
        self.assertIn("clarity", cats)
        self.assertIn("ai_tell", cats)

    def test_the_loudest_rule_in_the_repo_is_clarity_not_evidence(self):
        # `signal` fires ~417 times, a third of all firing volume, and moves
        # the SLOP score by zero. Any "% of firing volume" claim that does not
        # split on category is inflated by exactly this rule.
        import json
        with open(os.path.join(ROOT, "bin", "slop", "lexicon.json"),
                  encoding="utf-8") as fh:
            lex = json.load(fh)
        fam = next(f for f, d in lex["families"].items()
                   if any(r["id"] == "signal" for r in d["rules"]))
        self.assertEqual(lex["families"][fam]["category"], "clarity")


class StagingContract(unittest.TestCase):
    """Same contract as routing/apply.ps1: the layer stages, Kenneth ratifies."""

    def test_proposal_on_disk_is_not_ratified(self):
        import json
        p = os.path.join(HERE, "exemptions.proposed.json")
        if not os.path.exists(p):
            self.skipTest("no proposal staged yet")
        with open(p, encoding="utf-8") as fh:
            doc = json.load(fh)
        self.assertFalse(doc["ratified_by_kenneth"])
        self.assertIn("undecidable", doc,
                      "v1-shaped proposal on disk -- regenerate with exempt_propose.py")

    def test_signal_is_never_in_proposals(self):
        import json
        p = os.path.join(HERE, "exemptions.proposed.json")
        if not os.path.exists(p):
            self.skipTest("no proposal staged yet")
        with open(p, encoding="utf-8") as fh:
            doc = json.load(fh)
        ids = {r["rule"] for r in doc["proposals"]}
        self.assertNotIn(
            "signal", ids,
            "`signal` is back in proposals -- v1 staged exactly this and it would "
            "silence the loudest rule in the corpus on a topic confound")


if __name__ == "__main__":
    unittest.main(verbosity=2)
