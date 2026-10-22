"""A2 importers (read-only, idempotent) and A5 brief (Class C, freshness labels)."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import socket
import unittest
from pathlib import Path
from unittest import mock

from _util import T0, StateTest, c, email_payload
from command_channel import approvals as ap
from command_channel import brief, importers, lanes, ledger

UTC = dt.timezone.utc


def write(root: Path, rel: str, text: str, age_h: float = 1.0, now: dt.datetime = T0) -> Path:
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    t = (now - dt.timedelta(hours=age_h)).timestamp()
    os.utime(p, (t, t))
    return p


AUDIT = [
    {"batch": "b1", "decision": "ALLOW", "to": "a@example.com", "ts": "2026-10-20T14:00:00+00:00"},
    {"batch": "b1", "decision": "CLICKING", "to": "a@example.com", "subject": "Hello", "transport": "cdp",
     "ts": "2026-10-21T14:00:00+00:00"},
    {"batch": "b1", "decision": "SENT", "to": "a@example.com", "transport": "cdp", "ts": "2026-10-21T14:05:00+00:00"},
    {"batch": "b1", "decision": "SEND_FAILED", "to": "b@example.com", "reasons": ["x"], "transport": "cdp",
     "ts": "2026-10-21T14:06:00+00:00"},
]


class TestImporters(StateTest):
    def setUp(self):
        super().setUp()
        self.root = self.tmp / "repo"
        self.src = write(self.root, "bin/outbound/audit.jsonl", "".join(json.dumps(r) + "\n" for r in AUDIT))

    def test_dry_run_writes_nothing(self):
        r = importers.run(write=False, root=self.root)[0]
        self.assertEqual((r["found"], r["candidates"], r["added"]), (True, 3, 3))
        self.assertFalse(ledger.path().exists())

    def test_import_is_read_only_and_idempotent(self):
        before = (self.src.read_bytes(), self.src.stat().st_mtime)
        r1 = importers.run(write=True, root=self.root)[0]
        r2 = importers.run(write=True, root=self.root)[0]
        self.assertEqual(r1["added"], 3)
        self.assertEqual((r2["added"], r2["already"]), (0, 3))
        self.assertEqual((self.src.read_bytes(), self.src.stat().st_mtime), before)
        recs = list(ledger.records())
        self.assertEqual([x["outcome"] for x in recs], ["CLICKING", "SENT", "FAILED"])
        self.assertTrue(all(x["approved_by"].startswith("ratified-lane:decisions/") for x in recs))
        self.assertEqual(recs[0]["ts_et"], "2026-10-21T10:00:00-04:00")
        self.assertTrue(ledger.verify().ok)

    def test_new_source_lines_import_incrementally(self):
        importers.run(write=True, root=self.root)
        with open(self.src, "a", encoding="utf-8") as f:
            f.write(json.dumps({"batch": "b2", "decision": "SENT", "to": "c@example.com",
                                "ts": "2026-10-21T15:00:00+00:00"}) + "\n")
        r = importers.run(write=True, root=self.root)[0]
        self.assertEqual((r["added"], r["already"]), (1, 3))

    def test_missing_source_reported_not_guessed(self):
        r = importers.run(write=True, root=self.tmp / "empty")[0]
        self.assertFalse(r["found"])
        self.assertEqual(r["added"], 0)

    def test_imported_legacy_lane_does_not_count_against_new_lanes(self):
        importers.run(write=True, root=self.root)
        self.assertEqual(lanes.count_today(lanes.AUTOREPLY), 0)


class TestBrief(StateTest):
    def setUp(self):
        super().setUp()
        env = mock.patch.dict(os.environ, {"LOCALAPPDATA": str(self.tmp / "lad")})   # no real calendar cache
        env.start()
        self.addCleanup(env.stop)
        self.root = self.tmp / "repo"
        r = self.root
        for os_id in brief.OS_IDS:
            write(r, f"os/{os_id}/os.json", json.dumps({"id": os_id, "north_star": f"{os_id} star",
                                                         "identity": {"codename": os_id.upper()}}), 500)
            write(r, f"os/{os_id}/MEMORY.md", f"# {os_id} memory\n- 2026-10-20: did a thing in {os_id}\n", 5)
        write(r, "JARVIS/wiki/raw/agents/chairman/2026-10-21-executive-brief.md",
              "---\ndate: 2026-10-21\n---\n## Auctus — gap & plan\n- auctus gap line\n## Career — acting CoS\n"
              "- career line\n## Flags for Kenneth\n1. sign the thing\n", 4)
        write(r, "JARVIS/wiki/raw/agents/rolls/2026-10-18-auctus-rollup.md", "## The one thing\nCall more.\n", 72)
        write(r, "JARVIS/wiki/raw/agents/maybach/2026-10-01-altego-rollup.md", "## The one thing\nShip.\n", 20 * 24)
        write(r, "areas/personal/kenny/state.md",
              "- 2026-10-21 15:30 | preclose read: SPX -0.4%, 10Y 4.10% | slug: markets-preclose\n", 50)
        write(r, "areas/personal/kenny/commentary.md", "# Markets read\n## Tape\n- SPX 5,000 (-0.4%)\n", 50)
        write(r, "JARVIS/wiki/raw/agents/hunter/2026-10-21-hunter-daily.md",
              "---\nsourced: 7\npackets: 2\nsubmitted: 0\n---\n", 3)
        write(r, "runtime/loop-health.json", json.dumps({"summary": {"total": 3, "ok": 2, "failed": 1},
                                                          "loops": [{"name": "x", "status": "failed"}]}), 2)
        write(r, "jarvis-voice/runtime/status.json", json.dumps(
            {"pending_escalations": [{"id": "e1", "severity": "P1", "from": "ultron", "headline": "look"}],
             "pending_questions": [{"id": "q1", "from": "maybach", "question": "which wedge?"},
                                   {"id": "q2", "from": "maybach", "question": "already answered"}]}), 1)
        write(r, "runtime/answered-flags.jsonl", json.dumps({"id": "q2"}) + "\n", 1)
        write(r, "areas/auctus/lambo/board.md", "## Funnel\n* **Sourced**: 10\n* **Contacted**: 4\n", 2)
        write(r, "bin/outbound/gate.config.json", json.dumps({"physical_address": "x", "daily_cap": 10}), 100)
        write(r, "bin/outbound/audit.jsonl", json.dumps({"decision": "SENT", "ts": "2026-10-21T15:00:00+00:00"})
              + "\n" + json.dumps({"decision": "CLICKING", "ts": "2026-10-21T14:59:00+00:00"}) + "\n", 1)

    def build(self):
        return brief.build(root=self.root, now=self.now)

    def md(self):
        return Path(self.build()["markdown"]).read_text("utf-8")

    def test_no_network_no_model(self):
        with mock.patch.object(socket, "socket", side_effect=AssertionError("network touched")), \
             mock.patch.object(socket, "create_connection", side_effect=AssertionError("network touched")):
            r = self.build()
        self.assertTrue(Path(r["markdown"]).exists())
        self.assertTrue(Path(r["card"]).exists())

    def test_outputs_go_to_state_dir(self):
        r = self.build()
        self.assertTrue(r["markdown"].startswith(str(self.state())))
        card = json.loads(Path(r["card"]).read_text("utf-8"))
        self.assertEqual(card["version"], "1.5")

    def test_stale_and_missing_labels_with_age(self):
        md = self.md()
        self.assertIn("## Markets [STALE 2.1d: state.md]", md)            # 50h > 26h
        self.assertIn("## OS recap: altego (ALTEGO) [STALE 20.0d: 2026-10-01-altego-rollup.md]", md)  # > 8d
        self.assertIn("## OS recap: auctus (AUCTUS)\n", md)                # 72h rollup within 8d, chairman 4h
        self.assertIn("## Calendar [MISSING]", md)
        self.assertIn("no source", md)

    def test_every_section_names_sources_with_mtime(self):
        md = self.md()
        blocks = md.split("\n## ")[1:]
        self.assertTrue(blocks)
        for b in blocks:
            self.assertIn("<sub>sources:", b, b.splitlines()[0])

    def test_needs_kenneth_lists_actions(self):
        ap.stage("autoreply-email", "email.reply", email_payload(), "hermes-mail", self.now + dt.timedelta(hours=3))
        md = self.md()
        needs = md.split("## NEEDS KENNETH")[1].split("\n## ")[0]
        self.assertIn("APPROVE? email.reply", needs)
        self.assertIn("cc.py card ap-", needs)
        self.assertIn("ESCALATION [P1] ultron", needs)
        self.assertIn("which wedge?", needs)
        self.assertNotIn("already answered", needs)
        self.assertIn("CHAIRMAN FLAG: sign the thing", needs)

    def test_lane_state_read_live_not_from_prose(self):
        md = self.md()
        lane = md.split("## Send lanes (live state)")[1].split("\n## ")[0]
        self.assertIn("killswitch up (not present)", lane)
        self.assertIn("1 transported today", lane)
        write(self.root, "bin/outbound/KILLSWITCH", "", 0)
        lanes.trip("linkedin-exec", "captcha")
        lane = self.md().split("## Send lanes (live state)")[1].split("\n## ")[0]
        self.assertIn("killswitch DOWN", lane)
        self.assertIn("linkedin-exec: MANUAL-ONLY", lane)
        self.assertIn("NOT BUILT", lane)

    def test_sent_as_you_from_ledger(self):
        ledger.append({"lane": "autoreply-email", "channel": "email", "actor": "x", "recipient": "pat@example.com",
                       "text": "Thursday works.", "trigger": "t", "approved_by": "policy:autoreply-email",
                       "outcome": "SENT"})
        sec = self.md().split("## SENT AS YOU")[1].split("\n## ")[0]
        self.assertIn("pat@example.com: Thursday works.", sec)

    def test_sent_as_you_flags_broken_chain(self):
        ledger.append({"lane": "autoreply-email", "channel": "email", "actor": "x", "text": "a",
                       "trigger": "t", "approved_by": "none", "outcome": "SENT"})
        with open(ledger.path(), "ab") as f:
            f.write(b"junk\n")
        self.assertIn("LEDGER CHAIN BROKEN", self.md())

    def test_budget_sections_capped(self):
        flags = "".join(f"- [P1] **item {i}** — x\n" for i in range(40))
        write(self.root, "inbox.md", "## For your task tool\n" + flags, 1)
        md = self.md()
        needs = md.split("## NEEDS KENNETH")[1].split("\n## ")[0]
        self.assertLessEqual(sum(1 for ln in needs.splitlines() if ln.startswith("- ")), brief.SECTION_MAX_LINES + 1)
        self.assertLess(len(md.splitlines()), 200)

    def test_brief_survives_a_broken_source(self):
        write(self.root, "runtime/loop-health.json", "{not json", 1)
        write(self.root, "areas/career/leads/sweep-log.csv", "\x00garbage", 1)
        self.assertTrue(Path(self.build()["markdown"]).exists())

    # ---------------------------------------------------------- ultron P1-3

    def sent_section(self, md=None):
        md = md if md is not None else self.md()
        return md.split("## SENT AS YOU")[1].split("\n## ")[0]

    def send(self, i, text=None, outcomes=("CLICKING", "SENT"), lane="autoreply-email"):
        for o in outcomes:
            ledger.append({"lane": lane, "channel": "email", "actor": "x", "recipient": f"p{i}@example.com",
                           "text": text or f"reply number {i}", "trigger": "approval", "approval_id": f"ap-{i}",
                           "approved_by": "policy:autoreply-email", "outcome": o})

    def test_sent_as_you_shows_every_action_uncapped_one_line_each(self):
        long = "Thursday works. " * 40                         # 640 chars: far past the 220-char clip
        for i in range(15):
            self.send(i, text=long if i == 0 else None)
        sec = self.sent_section()
        rows = [ln for ln in sec.splitlines() if " SENT autoreply-email/email -> " in ln]
        self.assertEqual(len(rows), 15)                        # 30 ledger rows, 15 actions, none cut
        self.assertEqual(sum(1 for ln in sec.splitlines() if " autoreply-email/email -> " in ln), 15)
        self.assertNotIn("UNCONFIRMED?", sec)                  # CLICKING folded into its SENT, not its own line
        for i in range(15):
            self.assertIn(f"p{i}@example.com", sec)
        self.assertIn(long.strip(), sec)                       # full text in the markdown

    def test_missed_brief_window_still_shows_the_sends(self):
        self.build()                                           # brief at T0 records assembled_at
        self.now = T0 + dt.timedelta(hours=1)
        for i in range(10):
            self.send(i)
        self.now = T0 + dt.timedelta(hours=31)                 # the 06:15 run was missed; 30h later
        sec = self.sent_section()
        self.assertEqual(sum(1 for ln in sec.splitlines() if " SENT autoreply-email/email -> " in ln), 10)
        self.assertIn("since the previous brief", sec.splitlines()[0])
        self.assertNotIn("nothing sent as you", sec)

    def test_window_never_shorter_than_24h(self):
        self.now = T0 - dt.timedelta(hours=5)
        self.send(1)
        self.now = T0
        self.build()
        self.now = T0 + dt.timedelta(minutes=1)                # ad-hoc rebuild a minute later
        self.assertIn("p1@example.com", self.sent_section())

    def test_no_previous_brief_reads_seven_days(self):
        self.now = T0 - dt.timedelta(days=6)
        self.send(1)
        self.now = T0
        sec = self.sent_section()
        self.assertIn("p1@example.com", sec)
        self.assertIn("last 7 days", sec.splitlines()[0])

    def test_clicking_without_outcome_is_flagged(self):
        self.send(7, outcomes=("CLICKING",))
        self.assertIn("UNCONFIRMED? (CLICKING, no outcome recorded)", self.sent_section())

    def test_stuck_executing_item_listed(self):
        d = self.state() / "approvals" / "items"
        d.mkdir(parents=True, exist_ok=True)
        claimed = c.iso(T0 - dt.timedelta(minutes=20))
        (d / "ap-20261021175000-0123456789ab.json").write_text(json.dumps(
            {"id": "ap-20261021175000-0123456789ab", "lane": "autoreply-email", "status": "executing",
             "claimed_at": claimed}), "utf-8")
        (d / "ap-20261021175900-0123456789ac.json").write_text(json.dumps(
            {"id": "ap-20261021175900-0123456789ac", "lane": "autoreply-email", "status": "executing",
             "claimed_at": c.iso(T0 - dt.timedelta(minutes=5))}), "utf-8")
        sec = self.sent_section()
        self.assertIn("STUCK executing", sec)
        self.assertIn("ap-20261021175000-0123456789ab", sec)
        self.assertNotIn("ap-20261021175900-0123456789ac", sec)

    def test_kill_trip_shown_and_ledger_head_printed(self):
        lanes.trip("autoreply-email", "injection_reply")
        sec = self.sent_section()
        self.assertIn("KILL_TRIP autoreply-email", sec)
        self.assertIn("KILL_TRIP autoreply-teams", sec)
        v = ledger.verify()
        self.assertIn(f"Ledger: {v.lines} lines, head {v.head[:8]}", sec)

    def test_brief_build_anchors_the_chain(self):
        self.send(1)
        r = self.build()
        v = ledger.verify()
        self.assertEqual((r["anchor"]["lines"], r["anchor"]["head_sha256"]), (v.lines, v.head))
        self.assertTrue(Path(r["anchor"]["path"]).is_file())

    # ---------------------------------------------------------- ultron P2-7

    def card(self):
        return json.loads(Path(self.build()["card"]).read_text("utf-8"))

    def test_restricted_tenant_gets_a_skeleton_card_only(self):
        self.send(1, text="Thursday works for the Acme call.")
        self.write_config(tenant_id="51f07c22-53b7-44df-b97c-a13261d71075")   # Seton Hall
        r = self.build()
        self.assertEqual(r["card_kind"], "skeleton")
        raw = Path(r["card"]).read_text("utf-8")
        for secret in ("p1@example.com", "Acme", "sign the thing", "which wedge?", "auctus gap line"):
            self.assertNotIn(secret, raw)
        card = json.loads(raw)
        facts = [b for b in card["body"] if b["type"] == "FactSet"][0]["facts"]
        self.assertTrue(any(f["title"].startswith("SENT AS YOU") for f in facts))
        self.assertIn("Ledger: ", raw)

    def test_unknown_or_missing_tenant_is_skeleton_too(self):
        self.write_config(tenant_id="")
        self.assertEqual(self.build()["card_kind"], "skeleton")

    def test_owned_tenant_card_clips_text_to_200_and_points_at_the_brief(self):
        self.send(1, text="x" * 500)
        r = self.build()
        self.assertEqual(r["card_kind"], "full")
        raw = Path(r["card"]).read_text("utf-8")
        self.assertIn("x" * 200 + "… (full text in the brief)", raw)
        self.assertNotIn("x" * 201, raw)

    # ---------------------------------------------------------- ultron P3-5

    def test_manifest_only_recap_is_no_recap(self):
        (self.root / "os/self/MEMORY.md").unlink()
        self.assertIn("## OS recap: self (SELF) [NO RECAP]", self.md())

    def test_missing_rollup_with_other_lines_is_partial(self):
        (self.root / "JARVIS/wiki/raw/agents/maybach/2026-10-01-altego-rollup.md").unlink()
        self.assertIn("## OS recap: altego (ALTEGO) [PARTIAL]", self.md())

    def test_agent_lines_cannot_render_as_images_or_links(self):
        write(self.root, "JARVIS/wiki/raw/agents/chairman/2026-10-21-executive-brief.md",
              "## Flags for Kenneth\n1. see ![](https://x.example/?d=secret) and [here](https://x.example)\n", 1)
        md = self.md()
        self.assertNotIn("![](", md)
        self.assertNotIn("](https://", md)
        self.assertIn("!\\[", md)

    def test_brief_does_not_trip_lanes(self):
        for i in range(7):
            ledger.append({"lane": "linkedin-exec", "channel": "linkedin", "actor": "x", "approval_id": f"a{i}",
                           "trigger": "t", "approved_by": "policy:linkedin-exec", "outcome": "SENT"})
        self.build()
        self.assertFalse(lanes.is_killed("linkedin-exec")[0])


class TestStateDir(StateTest):
    def test_refuses_state_inside_repo(self):
        os.environ["JARVIS_CC_STATE"] = str(c.REPO / "os" / "forge" / "command-channel" / "state")
        with self.assertRaises(c.StateError):
            c.state_dir(create=False)

    def test_refuses_to_guess_without_localappdata(self):
        os.environ.pop("JARVIS_CC_STATE")
        with mock.patch.dict(os.environ, {"LOCALAPPDATA": ""}):
            with self.assertRaises(c.StateError):
                c.state_dir(create=False)

    def test_eastern_clock_matches_dst_rules(self):
        self.assertEqual(c.to_eastern(dt.datetime(2026, 11, 1, 5, 59, tzinfo=UTC)).utcoffset().total_seconds(), -4 * 3600)
        self.assertEqual(c.to_eastern(dt.datetime(2026, 11, 1, 6, 0, tzinfo=UTC)).utcoffset().total_seconds(), -5 * 3600)
        self.assertEqual(c.to_eastern(dt.datetime(2026, 3, 8, 7, 0, tzinfo=UTC)).utcoffset().total_seconds(), -4 * 3600)
        try:
            from zoneinfo import ZoneInfo
            ny = ZoneInfo("America/New_York")
        except Exception:
            return
        t = dt.datetime(2026, 1, 1, tzinfo=UTC)
        for _ in range(0, 365 * 24, 7):
            self.assertEqual(c.to_eastern(t).utcoffset(), t.astimezone(ny).utcoffset(), t)
            t += dt.timedelta(hours=7)


if __name__ == "__main__":
    unittest.main()
