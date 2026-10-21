"""A1: hash-bound approvals. Every refusal path in decide() and claim()."""
from __future__ import annotations

import base64
import datetime as dt
import json
import unittest

from _util import (APPROVER, SHU_TENANT, STRANGER, TENANT, StateTest, c, email_payload,
                   linkedin_payload)
from command_channel import approvals as ap
from command_channel import lanes, ledger

H = dt.timedelta(hours=1)


class Base(StateTest):
    def stage_email(self, **kw):
        return ap.stage("autoreply-email", "email.reply", email_payload(**kw), "hermes-mail", self.now + 2 * H)

    def decide(self, it, decision="approve", sha=None, approver=APPROVER, tenant=TENANT, surface="teams", **kw):
        return ap.decide(it["id"], sha or it["sha256"], decision, approver, tenant, surface, **kw)

    def refusals(self):
        p = self.state() / "approvals" / "decisions.jsonl"
        if not p.exists():
            return []
        return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()
                and json.loads(x)["result"] == "REFUSED"]

    def assertRefusedAndRecorded(self, fn, fragment):
        before = len(self.refusals())
        with self.assertRaises(ap.Refused) as cm:
            fn()
        self.assertIn(fragment, str(cm.exception))
        after = self.refusals()
        self.assertEqual(len(after), before + 1, "refusal was not recorded")
        self.assertIn(fragment, after[-1]["reason"])


class TestStage(Base):
    def test_canonical_hash_is_sha256_of_sorted_compact_utf8(self):
        it = self.stage_email(body="café ‮")
        env = {"v": 1, "lane": "autoreply-email", "action_type": "email.reply",
               "payload": email_payload(body="café ‮")}
        raw = json.dumps(env, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        import hashlib
        self.assertEqual(it["sha256"], hashlib.sha256(raw).hexdigest())
        self.assertIn("café".encode("utf-8"), raw)          # not \\u-escaped

    def test_no_unicode_normalization(self):
        a = self.stage_email(body="é")          # decomposed
        b = self.stage_email(body="é")           # precomposed
        self.assertNotEqual(a["sha256"], b["sha256"])

    def test_stage_persists_atomically_and_bytes_roundtrip(self):
        it = self.stage_email()
        item = json.loads((self.state() / "approvals" / "items" / f"{it['id']}.json").read_text("utf-8"))
        raw = base64.b64decode(item["envelope_b64"])
        self.assertEqual(c.sha256_hex(raw), it["sha256"])
        self.assertEqual(list((self.state() / "approvals" / "items").glob("*.tmp")), [])

    def test_rejects_unknown_field(self):
        p = email_payload()
        p["cc"] = "other@example.com"
        with self.assertRaises(ap.InvalidPayload):
            ap.stage("autoreply-email", "email.reply", p, "hermes-mail", self.now + H)

    def test_rejects_recipient_list_and_header_injection(self):
        for bad in ("a@example.com,b@example.com", "a@example.com b@example.com", "<a@example.com>",
                    "a@example.com\r\nBcc: x@example.com", "a‮@example.com"):
            with self.assertRaises(ap.InvalidPayload, msg=bad):
                self.stage_email(to=bad)
        with self.assertRaises(ap.InvalidPayload):
            self.stage_email(subject="hi\r\nBcc: x@example.com")

    def test_rejects_lane_action_mismatch(self):
        with self.assertRaises(ap.InvalidPayload):
            ap.stage("linkedin-exec", "email.reply", email_payload(), "x", self.now + H)
        with self.assertRaises(ap.InvalidPayload):
            ap.stage("linkedin-exec", "linkedin.connect", linkedin_payload(action="message"), "x", self.now + H)

    def test_linkedin_url_must_be_plain_linkedin(self):
        for bad in ("http://www.linkedin.com/in/x", "https://evil.example/in/x",
                    "https://www.linkedin.com.evil.example/in/x", "https://user@www.linkedin.com/in/x",
                    "https://www.linkedin.com:444/in/x", "https://www.linkedin.com/in/x?redirect=y",
                    "https://www.linkedin.com/in/x#f", "https://www.linkedin.com/redir/redirect",
                    "https://www.linkedin.com/in/x‮"):
            with self.assertRaises(ap.InvalidPayload, msg=bad):
                ap.stage("linkedin-exec", "linkedin.message", linkedin_payload(target_url=bad), "apex",
                         self.now + H)

    def test_teams_reply_schema(self):
        good = {"channel": "teams", "conversation_id": "a:1fakeConversationId", "as_identity":
                "aad:22222222-2222-4222-8222-222222222222", "body": "On it."}
        self.assertTrue(ap.stage("autoreply-teams", "teams.reply", good, "jarvis", self.now + H)["sha256"])
        for bad in ("a:1 x", "a:1‮", ""):
            with self.assertRaises(ap.InvalidPayload, msg=bad):
                ap.stage("autoreply-teams", "teams.reply", dict(good, conversation_id=bad), "jarvis", self.now + H)

    def test_expiry_bounds(self):
        with self.assertRaises(ap.InvalidPayload):
            ap.stage("autoreply-email", "email.reply", email_payload(), "x", self.now - H)
        with self.assertRaises(ap.InvalidPayload):
            ap.stage("autoreply-email", "email.reply", email_payload(), "x", self.now + dt.timedelta(days=8))

    def test_lone_surrogate_refused(self):
        with self.assertRaises(ap.InvalidPayload):
            self.stage_email(body="bad \ud800 surrogate")


class TestRender(Base):
    def test_every_field_verbatim_in_card_and_text(self):
        body = "Line one.\nLine two with **stars** and [a](https://x.example)."
        it = self.stage_email(body=body)
        r = ap.render_card(it["id"])
        dump = json.dumps(r["card"], ensure_ascii=False)
        for v in email_payload(body=body).values():
            for line in v.split("\n"):
                self.assertIn(line, r["text"])
        runs = [i["text"] for b in r["card"]["body"] if b["type"] == "RichTextBlock" for i in b["inlines"]]
        self.assertIn(body, runs)
        self.assertIn("pat@example.com", dump)
        self.assertTrue(r["approvable"])
        # payload text never sits in a markdown TextBlock
        tb = [b["text"] for b in r["card"]["body"] if b["type"] == "TextBlock"]
        self.assertFalse(any("stars" in t for t in tb))

    def test_card_action_data_carries_id_sha_decision(self):
        it = self.stage_email()
        card = ap.render_card(it["id"])["card"]
        datas = [a["data"] for a in card["actions"] if a["type"] == "Action.Submit"]
        self.assertIn({"id": it["id"], "sha256": it["sha256"], "decision": "approve"}, datas)
        self.assertIn({"id": it["id"], "sha256": it["sha256"], "decision": "skip"}, datas)
        edit = [a for a in card["actions"] if a["title"] == "Edit"][0]
        self.assertEqual(edit["card"]["actions"][0]["data"]["decision"], "edit")
        self.assertEqual(card["version"], "1.5")

    def test_bidi_and_invisibles_shown_escaped_not_dropped(self):
        evil = "pay ‮evil‬ ⁦x⁩ ‎‏؜ \U000E0041 z​w   ﻿ ͏ ️"
        it = self.stage_email(body=evil)
        r = ap.render_card(it["id"])
        for cp in ("202E", "202C", "2066", "2069", "200E", "200F", "061C", "E0041", "200B", "00A0", "FEFF",
                   "034F", "FE0F"):
            self.assertIn(f"<U+{cp}>", r["text"], cp)
        runs = "".join(i["text"] for b in r["card"]["body"] if b["type"] == "RichTextBlock" for i in b["inlines"])
        for ch in evil:
            if c.is_hidden(ch):
                self.assertNotIn(ch, runs, f"U+{ord(ch):04X} reached the card raw")
                self.assertNotIn(ch, r["text"])
        self.assertTrue(any("hidden or special" in b.get("text", "") for b in r["card"]["body"]))
        whole = json.dumps(r["card"], ensure_ascii=False)       # incl. the Edit box prefill
        self.assertFalse([ch for ch in whole if c.is_hidden(ch) and ch not in "\n\t"],
                         "a hidden character reached the card JSON raw")

    def test_escape_is_injective(self):
        a, _ = c.escape_hidden("x‮y")
        b, _ = c.escape_hidden("x<U+202E>y")
        self.assertNotEqual(a, b)

    def test_plaintext_value_cannot_forge_a_field_header(self):
        it = self.stage_email(body="ok\n[to]\nattacker@example.com")
        lines = ap.render_card(it["id"])["text"].split("\n")
        self.assertEqual(lines.count("[to]"), 1)
        self.assertIn("| [to]", lines)

    def test_too_long_field_disables_approve_and_says_why(self):
        it = self.stage_email(body="x" * (ap.MAX_RENDER_FIELD_CHARS + 1))
        self.assertFalse(it["renderable"])
        r = ap.render_card(it["id"])
        self.assertFalse(r["approvable"])
        approve = r["card"]["actions"][0]
        self.assertIs(approve["isEnabled"], False)
        self.assertNotIn("sha256", approve["data"])
        self.assertIn("cannot be shown in full", r["text"])
        self.assertRefusedAndRecorded(lambda: self.decide(it), "cannot be shown in full")

    def test_escaping_expansion_counts_toward_render_limit(self):
        n = ap.MAX_RENDER_FIELD_CHARS // 4
        it = self.stage_email(body="​" * n)          # n chars raw, 8n rendered
        self.assertFalse(it["renderable"])


class TestDecide(Base):
    def test_happy_approve(self):
        it = self.stage_email()
        r = self.decide(it)
        self.assertEqual(r["status"], "approved")

    def test_approver_not_on_allowlist(self):
        it = self.stage_email()
        self.assertRefusedAndRecorded(lambda: self.decide(it, approver=STRANGER), "allowlist")

    def test_empty_allowlist_fails_closed(self):
        self.write_config(approvers={})
        it = self.stage_email()
        self.assertRefusedAndRecorded(lambda: self.decide(it), "allowlist for autoreply-email is empty")
        self.write_config(approvers={"autoreply-email": ["", "  "]})        # blanks don't count
        self.assertRefusedAndRecorded(lambda: self.decide(it, approver=""), "is empty")

    def test_allowlist_is_per_lane(self):
        self.write_config(approvers={"linkedin-exec": [APPROVER]})
        it = self.stage_email()
        self.assertRefusedAndRecorded(lambda: self.decide(it), "allowlist")

    def test_refused_tenant_builtin(self):
        self.write_config(tenant_id=SHU_TENANT)          # even if misconfigured as THE tenant
        it = self.stage_email()
        self.assertRefusedAndRecorded(lambda: self.decide(it, tenant=SHU_TENANT.upper()), "tenant is refused")
        self.assertRefusedAndRecorded(lambda: self.decide(it, tenant="{" + SHU_TENANT + "}"), "tenant is refused")

    def test_refused_tenant_configured(self):
        self.write_config(refused_tenant_ids=[TENANT])
        it = self.stage_email()
        self.assertRefusedAndRecorded(lambda: self.decide(it), "tenant is refused")

    def test_wrong_tenant(self):
        it = self.stage_email()
        self.assertRefusedAndRecorded(lambda: self.decide(it, tenant=STRANGER), "does not match")

    def test_no_tenant_configured(self):
        self.write_config(tenant_id="")
        it = self.stage_email()
        self.assertRefusedAndRecorded(lambda: self.decide(it), "no tenant_id")

    def test_submitted_hash_mismatch(self):
        it = self.stage_email()
        self.assertRefusedAndRecorded(lambda: self.decide(it, sha="0" * 64), "hash mismatch")

    def test_bytes_swapped_after_render(self):
        it = self.stage_email()
        p = self.state() / "approvals" / "items" / f"{it['id']}.json"
        item = json.loads(p.read_text("utf-8"))
        env = json.loads(base64.b64decode(item["envelope_b64"]))
        env["payload"]["to"] = "attacker@example.com"
        raw = c.canonical_bytes(env)
        item["envelope_b64"] = base64.b64encode(raw).decode()
        item["sha256"] = c.sha256_hex(raw)          # attacker keeps the file self-consistent
        p.write_text(json.dumps(item), "utf-8")
        self.assertRefusedAndRecorded(lambda: self.decide(it), "hash mismatch")   # card hash != file

    def test_stored_hash_tamper(self):
        it = self.stage_email()
        p = self.state() / "approvals" / "items" / f"{it['id']}.json"
        item = json.loads(p.read_text("utf-8"))
        item["sha256"] = "f" * 64
        p.write_text(json.dumps(item), "utf-8")
        self.assertRefusedAndRecorded(lambda: self.decide(it), "hash mismatch")

    def test_expired(self):
        it = self.stage_email()
        self.now = self.now + 3 * H
        self.assertRefusedAndRecorded(lambda: self.decide(it), "expired")

    def test_single_use(self):
        it = self.stage_email()
        self.decide(it)
        self.assertRefusedAndRecorded(lambda: self.decide(it), "already decided")
        self.assertRefusedAndRecorded(lambda: self.decide(it, decision="skip"), "already decided")

    def test_single_use_marker_holds_even_if_status_reset(self):
        it = self.stage_email()
        self.decide(it, decision="skip")
        p = self.state() / "approvals" / "items" / f"{it['id']}.json"
        item = json.loads(p.read_text("utf-8"))
        item["status"] = "pending"
        p.write_text(json.dumps(item), "utf-8")
        self.assertRefusedAndRecorded(lambda: self.decide(it), "single-use")

    def test_killed_lane(self):
        it = self.stage_email()
        lanes.trip("autoreply-email", "test trip")
        self.assertRefusedAndRecorded(lambda: self.decide(it), "killed")

    def test_bad_decision_and_surface(self):
        it = self.stage_email()
        self.assertRefusedAndRecorded(lambda: self.decide(it, decision="send"), "decision must be")
        self.assertRefusedAndRecorded(lambda: self.decide(it, surface="email"), "surface must be")

    def test_unknown_and_malformed_id(self):
        self.assertRefusedAndRecorded(
            lambda: ap.decide("ap-20261021180000-000000000000", "0" * 64, "approve", APPROVER, TENANT, "teams"),
            "no such approval")
        self.assertRefusedAndRecorded(
            lambda: ap.decide("../../config", "0" * 64, "approve", APPROVER, TENANT, "teams"), "malformed")

    def test_edit_never_approves_and_makes_new_item(self):
        self.enable_lane("autoreply-email")
        it = self.stage_email()
        r = self.decide(it, decision="edit", edited_text="Thursday at 4 instead?")
        self.assertEqual(r["status"], "edited")
        new = r["new_item"]
        self.assertNotEqual(new["sha256"], it["sha256"])
        items = {x["id"]: x for x in ap.list_items()}
        self.assertEqual(items[new["id"]]["status"], "pending")
        self.assertEqual(items[it["id"]]["status"], "edited")
        with self.assertRaises(ap.Refused):
            ap.claim(new["id"])                      # needs its own tap
        with self.assertRaises(ap.Refused):
            ap.claim(it["id"])
        self.decide(new)                             # its own tap
        self.assertEqual(ap.claim(new["id"]).payload["body"], "Thursday at 4 instead?")

    def test_edit_requires_text(self):
        it = self.stage_email()
        self.assertRefusedAndRecorded(lambda: self.decide(it, decision="edit", edited_text="  "), "edited text")


class TestClaim(Base):
    def setUp(self):
        super().setUp()
        self.enable_lane("autoreply-email")

    def approved(self, **kw):
        it = self.stage_email(**kw)
        self.decide(it)
        return it

    def test_claim_returns_exact_payload(self):
        it = self.approved(body="exact ‮ bytes")
        cl = ap.claim(it["id"])
        self.assertEqual(cl.payload, email_payload(body="exact ‮ bytes"))
        self.assertEqual(c.sha256_hex(cl.envelope_bytes), it["sha256"])

    def test_second_claim_fails(self):
        it = self.approved()
        ap.claim(it["id"])
        with self.assertRaises(ap.Refused):
            ap.claim(it["id"])

    def test_second_claim_fails_even_if_status_reset(self):
        it = self.approved()
        ap.claim(it["id"])
        p = self.state() / "approvals" / "items" / f"{it['id']}.json"
        item = json.loads(p.read_text("utf-8"))
        item["status"] = "approved"
        p.write_text(json.dumps(item), "utf-8")
        with self.assertRaises(ap.Refused) as cm:
            ap.claim(it["id"])
        self.assertIn("already claimed", str(cm.exception))

    def test_unapproved_and_skipped_cannot_be_claimed(self):
        it = self.stage_email()
        with self.assertRaises(ap.Refused):
            ap.claim(it["id"])
        self.decide(it, decision="skip")
        with self.assertRaises(ap.Refused):
            ap.claim(it["id"])

    def test_bytes_swapped_after_approval(self):
        it = self.approved()
        p = self.state() / "approvals" / "items" / f"{it['id']}.json"
        item = json.loads(p.read_text("utf-8"))
        env = json.loads(base64.b64decode(item["envelope_b64"]))
        env["payload"]["to"] = "attacker@example.com"
        raw = c.canonical_bytes(env)
        item["envelope_b64"] = base64.b64encode(raw).decode()
        item["sha256"] = c.sha256_hex(raw)
        item["decision"]["sha256"] = c.sha256_hex(raw)     # even the decision copy
        p.write_text(json.dumps(item), "utf-8")
        with self.assertRaises(ap.Refused) as cm:
            ap.claim(it["id"])
        self.assertIn("hash mismatch", str(cm.exception))
        refused = [r for r in ledger.records() if r["outcome"] == "REFUSED"]
        self.assertEqual(len(refused), 1)

    def test_non_canonical_bytes_refused(self):
        it = self.approved()
        p = self.state() / "approvals" / "items" / f"{it['id']}.json"
        item = json.loads(p.read_text("utf-8"))
        raw = base64.b64decode(item["envelope_b64"])
        item["envelope_b64"] = base64.b64encode(raw.replace(b'{"action_type"', b'{"lane":"x","action_type"', 1)).decode()
        p.write_text(json.dumps(item), "utf-8")
        with self.assertRaises(ap.Refused):
            ap.claim(it["id"])

    def test_expired_between_approve_and_claim(self):
        it = self.approved()
        self.now = self.now + 3 * H
        with self.assertRaises(ap.Refused) as cm:
            ap.claim(it["id"])
        self.assertIn("expired", str(cm.exception))

    def test_lane_gate_runs_at_claim(self):
        it = self.approved()
        lanes.disable("autoreply-email", "test")
        with self.assertRaises(ap.Refused) as cm:
            ap.claim(it["id"])
        self.assertIn("lane gate", str(cm.exception))

    def test_killed_after_approval_refuses_claim(self):
        it = self.approved()
        lanes.trip("autoreply-email", "kill between tap and send")
        with self.assertRaises(ap.Refused):
            ap.claim(it["id"])

    def test_executing_is_durable_before_side_effect(self):
        it = self.approved()
        seen = {}

        def side_effect(cl):
            item = json.loads((self.state() / "approvals" / "items" / f"{cl.id}.json").read_text("utf-8"))
            seen["status"] = item["status"]
            seen["claimed_marker"] = (self.state() / "approvals" / "items" / f"{cl.id}.claimed").exists()
            seen["last_outcome"] = list(ledger.records())[-1]["outcome"]
            return "SENT"

        r = ap.execute(it["id"], side_effect)
        self.assertEqual(r["outcome"], "SENT")
        self.assertEqual(seen, {"status": "executing", "claimed_marker": True, "last_outcome": "CLICKING"})
        outs = [x["outcome"] for x in ledger.records()]
        self.assertEqual(outs, ["CLICKING", "SENT"])
        rec = list(ledger.records())[-1]
        self.assertEqual(rec["approved_by"], f"aad:{APPROVER}")
        self.assertEqual(rec["recipient"], "pat@example.com")
        self.assertEqual(rec["text"], email_payload()["body"])

    def test_crash_in_side_effect_is_unconfirmed_never_retried(self):
        it = self.approved()

        def boom(cl):
            raise RuntimeError("chrome died after click")

        r = ap.execute(it["id"], boom)
        self.assertEqual(r["outcome"], "UNCONFIRMED")
        with self.assertRaises(ap.Refused):
            ap.execute(it["id"], lambda cl: "SENT")

    def test_execute_counts_against_cap(self):
        self.write_lane_config({"autoreply": {"daily_cap": 2}})
        for _ in range(2):
            ap.execute(self.approved()["id"], lambda cl: "SENT")
        it = self.approved()
        with self.assertRaises(ap.Refused) as cm:
            ap.claim(it["id"])
        self.assertIn("daily cap", str(cm.exception))


if __name__ == "__main__":
    unittest.main()
