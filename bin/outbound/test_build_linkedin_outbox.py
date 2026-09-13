#!/usr/bin/env python3
"""Pins on the LinkedIn outbox builder, and on its contract with the renderer.

The contract test is the one that matters. On 2026-09-12 the builder wrote a
top-level `channel: "linkedin"` and a `to_name` field, while render_linkedin.py
filters on a PER-MESSAGE `channel` and reads `name`. The result was
"no messages with channel='linkedin' in this outbox" printed over a file
containing fifteen of them -- a silent, total failure between two modules that
each worked. Nothing in either file was wrong on its own.
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import build_linkedin_outbox as blo  # noqa: E402
import render_linkedin as rl  # noqa: E402

TEMPLATE = (blo.REPO / "areas" / "primerica" / "templates"
            / "first-touch-linkedin.md")


class Caps(unittest.TestCase):
    def test_a_connection_note_is_capped_at_linkedin_s_limit(self):
        self.assertEqual(blo.cap_for("connect"), 300)

    def test_a_dm_gets_the_practical_cap(self):
        self.assertEqual(blo.cap_for("dm"), 1900)

    def test_the_caps_match_the_renderer(self):
        """Two files enforcing the same limit is two places for it to drift."""
        self.assertEqual(blo.CONNECT_LIMIT, rl.LIMITS["connect"])
        self.assertEqual(blo.DM_LIMIT, rl.LIMITS["dm"])


class RendererContract(unittest.TestCase):
    """Every message the builder emits must survive the renderer's own filter."""

    @classmethod
    def setUpClass(cls):
        if not TEMPLATE.exists() or not blo.LIST.exists():
            raise unittest.SkipTest("live template or warm list not present")
        _, cls.messages, _, cls.form = blo.build(TEMPLATE, 5)

    def test_the_builder_produced_something(self):
        self.assertTrue(self.messages, "nothing built — the rest proves nothing")

    def test_every_message_passes_the_renderers_channel_filter(self):
        kept = [m for m in self.messages
                if str(m.get("channel", "")).lower() == "linkedin"]
        self.assertEqual(len(kept), len(self.messages),
                         "the renderer would silently drop these")

    def test_every_message_carries_the_name_key_the_renderer_reads(self):
        for m in self.messages:
            self.assertTrue(m.get("name") or m.get("lead_slug"),
                            "renders as '(unknown)' — reads as a mail merge")

    def test_the_renderer_emits_no_warnings_on_a_built_batch(self):
        for i, m in enumerate(self.messages):
            _, warn = rl.render(m, i)
            self.assertEqual(warn, [], f"{m.get('name')}: {warn}")

    def test_every_body_is_personalized_and_has_no_leftover_tokens(self):
        for m in self.messages:
            self.assertNotIn("{{", m["body"], "an unfilled token reached the queue")
            self.assertIn(m["name"].split()[0], m["body"])

    def test_every_message_has_somewhere_to_paste_it(self):
        for m in self.messages:
            self.assertTrue(m["profile_url"].startswith("http"))


class Refusals(unittest.TestCase):
    def test_an_email_template_is_refused_on_the_linkedin_path(self):
        email_tpl = (blo.REPO / "areas" / "primerica" / "templates"
                     / "first-touch.md")
        if not email_tpl.exists():
            self.skipTest("email template not present")
        with self.assertRaises(blo.Refused) as ctx:
            blo.build(email_tpl, 5)
        self.assertIn("linkedin", str(ctx.exception).lower())

    def test_a_missing_template_raises_rather_than_building_nothing(self):
        with self.assertRaises(Exception):
            blo.build(blo.REPO / "areas" / "primerica" / "templates" / "nope.md", 1)


class Exclusions(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not blo.LIST.exists():
            raise unittest.SkipTest("warm list not present")
        cls.data = json.loads(blo.LIST.read_text(encoding=blo.ENC))

    def test_a_gated_row_never_reaches_the_queue(self):
        """gate_queue moves these to review; this is the belt to that braces."""
        _, messages, _, _ = blo.build(TEMPLATE, 9999)
        built = {blo.name_key(m["name"]) for m in messages}
        gated = {blo.name_key(r.get("name")) for r in self.data.get("review") or []
                 if r.get("gate_reason")}
        self.assertEqual(built & gated, set(), "a gated contact was queued")

    def test_nobody_already_contacted_gets_a_duplicate_first_touch(self):
        _, messages, _, _ = blo.build(TEMPLATE, 9999)
        built = {blo.name_key(m["name"]) for m in messages}
        skip, _ = blo.excluded_names()
        self.assertEqual(built & skip, set(), "a warm contact was touched twice")

    def test_nobody_already_queued_is_queued_again(self):
        """Building twice must produce the NEXT people, not the same ones.

        A batch on disk marks nobody as touched, so without an already-queued check
        two runs emit identical queues and Kenneth pastes to the same 15 people twice.
        """
        queued = blo.already_queued()
        if not queued:
            self.skipTest("no batch on disk to conflict with")
        _, messages, _, _ = blo.build(TEMPLATE, 9999)
        built = {blo.name_key(m["name"]) for m in messages}
        self.assertEqual(built & set(queued), set(),
                         "a contact already sitting in an outbox was queued again")

    def test_an_unreadable_batch_refuses_the_build(self):
        """Fail closed: an unreadable batch is not proof nobody was queued."""
        import tempfile
        bad = blo.OUTBOX_DIR / "linkedin-UNREADABLE-test.json"
        blo.OUTBOX_DIR.mkdir(parents=True, exist_ok=True)
        bad.write_text("{not json", encoding="utf-8")
        try:
            with self.assertRaises(blo.Refused):
                blo.already_queued()
        finally:
            bad.unlink(missing_ok=True)

    def test_only_the_linkedin_only_bucket_is_reachable(self):
        _, messages, _, _ = blo.build(TEMPLATE, 9999)
        built = {blo.name_key(m["name"]) for m in messages}
        for bucket in ("contacts", "review", "prior_contact"):
            other = {blo.name_key(r.get("name"))
                     for r in self.data.get(bucket) or []}
            self.assertEqual(built & other, set(),
                             f"a `{bucket}` row leaked into the paste queue")



class Backpressure(unittest.TestCase):
    """A full queue must decline distinguishably, not fail.

    Three orchestrator runs queued 45 people in fifteen minutes with none pasted,
    because nothing checked the backlog. Then the first fix made the refusal look
    like a crash, which stopped the reply stages that had nothing to do with it.
    """

    def test_backpressure_is_a_refusal_subclass(self):
        self.assertTrue(issubclass(blo.Backpressure, blo.Refused))

    def test_the_backpressure_exit_code_is_distinct(self):
        self.assertNotIn(blo.EXIT_BACKPRESSURE, (0, 1, 2))

    def test_the_runner_agrees_on_the_code(self):
        sys.path.insert(0, str(blo.REPO / "bin" / "sop"))
        import run_funnel
        self.assertEqual(run_funnel.EXIT_BACKPRESSURE, blo.EXIT_BACKPRESSURE)

    def test_open_wip_counts_only_unworked_queued_people(self):
        queued = set(blo.already_queued())
        worked = {blo.name_key(r.get("person")) for r in blo.load_jsonl(blo.LEDGER)}
        worked |= {blo.name_key(r.get("from")) for r in blo.load_jsonl(blo.REPLIES)}
        self.assertEqual(blo.open_wip(), len(queued - worked))

    def test_a_full_queue_refuses_at_the_ceiling(self):
        if blo.open_wip() == 0:
            self.skipTest("no backlog to exert pressure")
        rc = blo.main(["--template", str(TEMPLATE), "--limit", "1", "--write"])
        self.assertEqual(rc, blo.EXIT_BACKPRESSURE)

if __name__ == "__main__":
    unittest.main()
