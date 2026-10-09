"""Offline gate for the slop layer. No network, no keys, no model.

Run:  python bin/slop/test_slop.py

Every case here exists because the corresponding failure was REAL during the
build, not hypothetical. The comment on each says which one.
"""
from __future__ import annotations

import json
import os
import re
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import _lib  # noqa: E402
import score as S  # noqa: E402


LEX = _lib.load_lexicon()
RULES = S.RuleSet(LEX)


def sc(text):
    return S.score_text(text, RULES)


class TestProseExtraction(unittest.TestCase):

    def test_code_fence_is_not_prose(self):
        """A lexicon word inside a code fence is a variable name, not writing.
        Without this, `robust = 1` in a snippet scores as elevated register."""
        md = "Real text here.\n\n```python\nrobust = 1\ncomprehensive = 2\n```\n"
        self.assertNotIn("robust", _lib.extract_prose(md))

    def test_table_rows_stripped(self):
        md = "Words here.\n\n| delve | tapestry |\n|---|---|\n| a | b |\n"
        self.assertNotIn("tapestry", _lib.extract_prose(md))

    def test_link_text_kept_target_dropped(self):
        md = "See [the robust guide](https://example.com/delve-into-it)."
        out = _lib.extract_prose(md)
        self.assertIn("robust guide", out)
        self.assertNotIn("delve-into-it", out)

    def test_front_matter_dropped(self):
        md = "---\ntitle: delve\n---\n\nPlain sentence.\n"
        self.assertNotIn("title", _lib.extract_prose(md))


class TestSentenceSplit(unittest.TestCase):
    """Sentence-length CV is a scored feature, so a bad split manufactures
    short sentences that were never written and moves the score."""

    def test_decimal_does_not_split(self):
        s = _lib.sentences("He has a 3.9 GPA. That is the number.")
        self.assertEqual(len(s), 2)

    def test_abbreviation_does_not_split(self):
        s = _lib.sentences("Use it, e.g. here. Then stop.")
        self.assertEqual(len(s), 2)

    def test_normal_split(self):
        self.assertEqual(len(_lib.sentences("One. Two. Three.")), 3)


class TestLexicalMeasures(unittest.TestCase):

    def test_mattr_is_length_stable(self):
        """The reason MATTR replaced raw TTR. Doubling a text leaves MATTR
        essentially unchanged; raw TTR would fall by ~half, meaning a plain
        types/tokens ratio measures document SIZE, not vocabulary."""
        base = ("alpha beta gamma delta epsilon zeta eta theta iota kappa "
                "lambda mu nu xi omicron pi rho sigma tau upsilon ") * 6
        toks = _lib.words(base)
        half = toks[: len(toks) // 2]
        m_full, m_half = S.mattr(toks), S.mattr(half)
        self.assertIsNotNone(m_full)
        self.assertLess(abs(m_full - m_half), 0.05)
        ttr_full = len(set(t.lower() for t in toks)) / len(toks)
        ttr_half = len(set(t.lower() for t in half)) / len(half)
        self.assertGreater(ttr_half - ttr_full, 0.1)   # raw TTR IS unstable

    def test_cv_needs_three_samples(self):
        """A CV over two sentences is not a measurement."""
        self.assertIsNone(S.cv([10, 20]))
        self.assertIsNotNone(S.cv([10, 20, 30]))

    def test_cv_zero_for_uniform(self):
        self.assertEqual(S.cv([10, 10, 10, 10]), 0.0)


class TestNormalisation(unittest.TestCase):

    def test_homoglyph_delve_is_caught(self):
        """A Cyrillic 'e' defeats a plain word list. Upstream folds these
        before matching and so do we."""
        cyr = "dеlve"                      # Cyrillic small letter IE
        self.assertNotEqual(cyr, "delve")
        self.assertEqual(_lib.defang(cyr), "delve")

    def test_em_dash_survives_defang_path(self):
        """Punctuation features are computed on RAW text. If defang ran first
        it would fold the em dash away before the feature counted it."""
        raw = "A sentence — with a dash. " * 20
        r = sc(raw)
        self.assertGreater(r["structural"]["em_dash_rate"]["value"], 0)


class TestExemptions(unittest.TestCase):
    """Kenneth writes M&A and markets prose. A scorer that cannot tell a
    finance noun from a consulting verb gets ignored, and an ignored gate is
    the same as no gate."""

    def _fired(self, text):
        hits, _ = RULES.scan(_lib.defang(text))
        return {rid for hl in hits.values() for rid, _g, _p in hl}

    def test_leverage_ratio_is_exempt(self):
        """Uses a phrasing the rule ACTUALLY matches. The first version of this
        test asserted on "leveraged buyout", where the rule is `\bleverage\b`
        and never fires on the inflected form -- so the test passed without
        exercising the exemption at all. A test that passes vacuously is worse
        than no test: it reports coverage it does not have."""
        self.assertNotIn("leverage", self._fired(
            "Net leverage ratio sits at 3.1x after the raise."))

    def test_leverage_ai_still_fires(self):
        """The exemption must not become a blanket pardon."""
        self.assertIn("leverage", self._fired(
            "We help clients leverage AI across the org."))

    def test_exempt_hits_are_counted_not_silent(self):
        """An exemption that fires invisibly is indistinguishable from a rule
        that never matched. The count is reported so an always-exempt rule is
        visible rather than quietly dead."""
        r = sc("Net leverage ratio held. " * 30)
        self.assertGreater(r["exempted"], 0)


class TestUpstreamDefects(unittest.TestCase):
    """Two real bugs caught by scoring actual documents."""

    def test_replacement_words_are_not_rules(self):
        """slop-cop's ELEVATED_REGISTER holds [flagged, replacement] pairs.
        Harvesting every string imported the REPLACEMENTS as tells, so the
        linter flagged 'use', 'help', 'show' -- the plain English it exists to
        steer toward. Seen as 'help', 'in', 'now' on the first real draft."""
        pats = {r["pattern"].lower()
                for r in LEX["families"].get("elevated_register", {}).get("rules", [])}
        for plain in ("use", "help", "show", "try", "start", "improve",
                      "explain", "find out"):
            self.assertNotIn(plain, pats, "replacement word leaked as a rule")
        self.assertIn("utilize", pats)          # the flagged side survived

    def test_sharpe_ratio_is_not_slop(self):
        """slopster ships `sharp\\w*`, which fires on the Sharpe ratio -- a
        named statistic Kenneth writes about weekly. Disabled locally with a
        reason recorded in lexicon.disabled_upstream_rules."""
        hits, _ = RULES.scan(_lib.defang("The Sharpe ratio was 1.8 this month."))
        flat = {rid for hl in hits.values() for rid, _g, _p in hl}
        self.assertNotIn("sharp-w", flat)
        self.assertTrue(any("sharp" in d["rule"]
                            for d in LEX.get("disabled_upstream_rules", [])))


class TestScoring(unittest.TestCase):

    def test_short_document_floors_the_rate(self):
        """One hit in a 31-word caption extrapolated to 32 per 1k and pinned
        the score at 100. Real: the first archived Instagram post scored."""
        r = sc("Feel free to reach out. We deliver value.")
        self.assertTrue(r["short_document"])
        self.assertLess(r["points_per_1k"], 300)

    def test_clarity_never_enters_the_slop_score(self):
        """Wordiness is not evidence a machine wrote something. Merging the
        two would let a clarity nit push a document toward an authorship
        claim."""
        text = ("In order to utilize the facility we shall endeavour to "
                "commence. ") * 12
        r = sc(text)
        self.assertGreater(r["clarity_hits"], 0)
        clarity_pts = sum(d["points"] for d in r["families"].values()
                          if d["category"] == "clarity")
        self.assertEqual(clarity_pts, 0.0)

    def test_family_cap_is_enforced(self):
        r = sc("We delve into the tapestry. " * 80)
        for name, d in r["families"].items():
            self.assertLessEqual(d["points"], LEX["families"][name]["cap"])

    def test_score_is_bounded(self):
        for text in ("", "Hello.", "delve tapestry realm " * 500):
            r = sc(text)
            self.assertGreaterEqual(r["score"], 0.0)
            self.assertLessEqual(r["score"], 100.0)

    def test_empty_input_does_not_raise(self):
        r = sc("")
        self.assertEqual(r["words"], 0)
        self.assertEqual(r["score"], 0.0)

    def test_sloppy_scores_above_plain(self):
        """Directional sanity: the tool must at least order these correctly."""
        sloppy = ("In today's fast-paced world, it's worth noting that we must "
                  "delve into the intricate tapestry of innovation. Let's dive "
                  "in! Feel free to reach out. In conclusion, this is a "
                  "game-changer that will unlock the full potential of your "
                  "business. Moreover, furthermore, additionally. ") * 3
        plain = ("We shipped the dialer on Tuesday. It called 641 numbers. "
                 "One picked up. The queue was wrong because a shared "
                 "switchboard is one call, not seven. I fixed the comparator "
                 "and the count dropped to 641 from 687. That is the whole "
                 "story. ") * 3
        self.assertGreater(sc(sloppy)["score"], sc(plain)["score"])


class TestLexiconIntegrity(unittest.TestCase):

    def test_every_regex_compiles(self):
        """A silently dropped rule is a declared input that never arrives --
        the exact failure docs/learning-layers-audit.md is about."""
        import re
        bad = []
        for fam, spec in LEX["families"].items():
            for r in spec["rules"]:
                if r["kind"] != "regex":
                    continue
                try:
                    re.compile(r["pattern"], re.I)
                except re.error as e:
                    bad.append((fam, r["id"], str(e)))
        self.assertEqual(bad, [], "uncompilable rules: %s" % bad[:5])

    def test_every_family_declares_category_and_weight(self):
        for fam, spec in LEX["families"].items():
            self.assertIn(spec.get("category"), ("ai_tell", "clarity"), fam)
            self.assertGreaterEqual(spec.get("weight", -1), 0, fam)
            self.assertGreater(spec.get("cap", 0), 0, fam)

    def test_licences_are_vendored_for_every_source(self):
        """MIT requires the notice to travel with the data."""
        licdir = os.path.join(HERE, "upstream", "licenses")
        have = {f.replace(".LICENSE", "") for f in os.listdir(licdir)}
        for src in LEX["attribution"]["sources"]:
            self.assertIn(src.replace("/", "_"), have, "missing licence: %s" % src)

    def test_unlicensed_sources_are_not_present(self):
        """An unlicensed public repo is all-rights-reserved, not public
        domain. These two stay out until their authors state a licence."""
        allsrc = {r["source"] for f in LEX["families"].values()
                  for r in f["rules"]}
        for banned in ("sam-paech/slop-score", "jalaalrd/anti-ai-slop-writing"):
            self.assertNotIn(banned, allsrc)

    def test_limits_notice_is_present(self):
        """The non-native-English bias finding must ship with the tool."""
        lim = LEX["limits"]
        self.assertIn("2304.02819", lim["non_native_bias"])
        self.assertIn("cannot tell you", lim["not_an_authorship_detector"])

    def test_structural_thresholds_declare_provenance(self):
        for name, spec in LEX["structural"].items():
            self.assertIn("provenance", spec, name)


class TestIO(unittest.TestCase):

    def test_atomic_write_has_no_bom(self):
        """A UTF-8 BOM has already emptied a store in this repo once."""
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "x.json")
            _lib.write_json_atomic(p, {"a": 1})
            with open(p, "rb") as f:
                self.assertFalse(f.read(3) == b"\xef\xbb\xbf")

    def test_append_jsonl_repairs_missing_newline(self):
        """A store appended without a trailing newline silently welds two rows
        into one unparseable line."""
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "s.jsonl")
            with open(p, "w", encoding="utf-8", newline="\n") as f:
                f.write('{"a":1}')            # no trailing newline
            _lib.append_jsonl(p, {"a": 2})
            self.assertEqual(len(_lib.read_jsonl(p)), 2)

    def test_read_jsonl_survives_torn_final_line(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "s.jsonl")
            with open(p, "w", encoding="utf-8", newline="\n") as f:
                f.write('{"a":1}\n{"a":2}\n{"a":')
            self.assertEqual(len(_lib.read_jsonl(p)), 2)


class TestFleetPercentile(unittest.TestCase):

    def test_none_without_baseline(self):
        self.assertIsNone(S.fleet_percentile(50.0, None))
        self.assertIsNone(S.fleet_percentile(50.0, {}))

    def test_monotonic_with_baseline(self):
        base = {"corpora": {"agents": {"score": {
            "p5": 10.0, "p25": 30.0, "p50": 50.0, "p75": 70.0, "p95": 90.0}}}}
        vals = [S.fleet_percentile(v, base) for v in (5, 30, 50, 70, 95)]
        self.assertEqual(vals, sorted(vals))
        self.assertEqual(S.fleet_percentile(50.0, base), 50)


class TestNoCollapsedEscapes(unittest.TestCase):
    """A shell-patched regex silently loses its escapes.

    Editing a pattern through a shell turns the two characters backslash-b
    into ONE control character (0x08, backspace). The rule then compiles
    fine, matches nothing, and reports clean -- a green gate scoring zero
    rules. This has bitten the repo twice, so it is asserted rather than
    remembered. Patch patterns with Edit, and verify with repr().
    """

    def test_no_control_characters_in_any_pattern(self):
        bad = []
        for fam, f in LEX["families"].items():
            for r in f["rules"]:
                for ch in r["pattern"]:
                    if ord(ch) < 32:
                        bad.append((fam, r["id"], hex(ord(ch))))
                        break
        self.assertEqual(bad, [], "collapsed escape(s) in lexicon.json: %r" % bad)

    def test_word_boundary_rules_still_have_their_backslash(self):
        # If \b collapsed, this count silently drops to zero.
        n = sum(1 for f in LEX["families"].values() for r in f["rules"]
                if r["kind"] == "regex" and chr(92) + "b" in r["pattern"])
        self.assertGreater(n, 20, "word-boundary escapes have gone missing")

    def test_every_regex_rule_compiles(self):
        for fam, f in LEX["families"].items():
            for r in f["rules"]:
                if r["kind"] == "regex":
                    try:
                        re.compile(r["pattern"], re.I)
                    except re.error as e:
                        self.fail("%s::%s does not compile: %s" % (fam, r["id"], e))


class TestLocalOverrides(unittest.TestCase):
    """Rules disabled for a measured reason must stay disabled."""

    def test_overbroad_rules_are_gone(self):
        ids = {r["id"] for f in LEX["families"].values() for r in f["rules"]}
        # bare `deep` fired 73 times on deep-map / deep link / the /deep
        # command and caught no tells; `deep dive` and `deeply` cover the
        # real tell. bare `north star` was 14/15 North Star Title Agency LLC.
        self.assertNotIn("deep", ids)
        self.assertNotIn("north-star", ids)

    def test_the_replacement_keeps_the_crutch(self):
        r = next((r for f in LEX["families"].values() for r in f["rules"]
                  if r["id"] == "north-star-metric"), None)
        self.assertIsNotNone(r, "narrowed north-star rule went missing")
        rx = re.compile(r["pattern"], re.I)
        self.assertTrue(rx.search("the north-star is reach/week"))
        self.assertTrue(rx.search("North-star metric: content reach / week"))
        self.assertIsNone(rx.search("the North Star Title + Mega Title"))
        self.assertIsNone(rx.search("North Star Title Agency LLC"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
