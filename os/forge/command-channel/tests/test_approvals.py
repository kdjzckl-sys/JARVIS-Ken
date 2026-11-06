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
NO_CODE = object()


class Base(StateTest):
    def stage_email(self, **kw):
        return ap.stage("autoreply-email", "email.reply", email_payload(**kw), "hermes-mail", self.now + 2 * H)

    def decide(self, it, decision="approve", sha=None, approver=APPROVER, tenant=TENANT, surface="teams",
               step_up=None, **kw):
        """step_up=None: a fresh valid code when the decision needs one. NO_CODE: none."""
        if step_up is None:
            step_up = self.code() if decision in ap.STEPUP_DECISIONS else None
        elif step_up is NO_CODE:
            step_up = None
        return ap.decide(it["id"], sha or it["sha256"], decision, approver, tenant, surface, step_up=step_up, **kw)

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
            ap._claim(new["id"])                      # needs its own tap
        with self.assertRaises(ap.Refused):
            ap._claim(it["id"])
        self.decide(new)                             # its own tap
        self.assertEqual(ap._claim(new["id"]).payload["body"], "Thursday at 4 instead?")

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
        cl = ap._claim(it["id"])
        self.assertEqual(cl.payload, email_payload(body="exact ‮ bytes"))
        self.assertEqual(c.sha256_hex(cl.envelope_bytes), it["sha256"])

    def test_second_claim_fails(self):
        it = self.approved()
        ap._claim(it["id"])
        with self.assertRaises(ap.Refused):
            ap._claim(it["id"])

    def test_second_claim_fails_even_if_status_reset(self):
        it = self.approved()
        ap._claim(it["id"])
        p = self.state() / "approvals" / "items" / f"{it['id']}.json"
        item = json.loads(p.read_text("utf-8"))
        item["status"] = "approved"
        p.write_text(json.dumps(item), "utf-8")
        with self.assertRaises(ap.Refused) as cm:
            ap._claim(it["id"])
        self.assertIn("already claimed", str(cm.exception))

    def test_unapproved_and_skipped_cannot_be_claimed(self):
        it = self.stage_email()
        with self.assertRaises(ap.Refused):
            ap._claim(it["id"])
        self.decide(it, decision="skip")
        with self.assertRaises(ap.Refused):
            ap._claim(it["id"])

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
            ap._claim(it["id"])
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
            ap._claim(it["id"])

    def test_expired_between_approve_and_claim(self):
        it = self.approved()
        self.now = self.now + 3 * H
        with self.assertRaises(ap.Refused) as cm:
            ap._claim(it["id"])
        self.assertIn("expired", str(cm.exception))

    def test_lane_gate_runs_at_claim(self):
        it = self.approved()
        lanes.disable("autoreply-email", "test")
        with self.assertRaises(ap.Refused) as cm:
            ap._claim(it["id"])
        self.assertIn("lane gate", str(cm.exception))

    def test_killed_after_approval_refuses_claim(self):
        it = self.approved()
        lanes.trip("autoreply-email", "kill between tap and send")
        with self.assertRaises(ap.Refused):
            ap._claim(it["id"])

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
            ap._claim(it["id"])
        self.assertIn("daily cap", str(cm.exception))

    def test_claim_is_private(self):
        self.assertFalse(hasattr(ap, "claim"), "claim() must not be a public door around execute()")


# ---------------------------------------------------------------------------- P1-1


class TestStepUp(Base):
    def test_approve_without_code_refuses_and_counts_as_locked(self):
        it = self.stage_email()
        self.assertRefusedAndRecorded(lambda: self.decide(it, step_up=NO_CODE), "step-up refused (no_code)")
        self.assertEqual(self.totp_state()["locked_count"], 1)
        self.assertEqual(ap.list_items("pending")[0]["id"], it["id"])        # still pending

    def test_wrong_code_refuses(self):
        it = self.stage_email()
        good = self.code()
        bad = f"{(int(good) + 1) % 1000000:06d}"
        self.assertRefusedAndRecorded(lambda: self.decide(it, step_up=bad), "bad_code")

    def test_reused_code_refuses(self):
        a, b = self.stage_email(), self.stage_email(body="other")
        code = self.code()
        self.decide(a, step_up=code)
        self.assertRefusedAndRecorded(lambda: self.decide(b, step_up=code), "replay")

    def test_edit_needs_a_code_skip_does_not(self):
        it = self.stage_email()
        self.assertRefusedAndRecorded(lambda: self.decide(it, decision="edit", edited_text="new text",
                                                          step_up=NO_CODE), "step-up refused")
        self.assertEqual(self.decide(it, decision="skip")["status"], "skipped")

    def test_hard_lock_after_ten_refusals(self):
        it = self.stage_email()
        for _ in range(10):
            with self.assertRaises(ap.Refused):
                self.decide(it, step_up="000000")
        self.assertRefusedAndRecorded(lambda: self.decide(it), "hard_locked")

    def test_code_is_spent_before_success_is_reported(self):
        it = self.stage_email()
        code = self.code()
        r = self.decide(it, step_up=code)
        self.assertEqual(self.totp_state()["last_counter"], r["totp_step"])
        mk = json.loads((self.state() / "approvals" / "items" / f"{it['id']}.decided").read_text("utf-8"))
        self.assertEqual(mk["totp_step"], r["totp_step"])
        self.assertEqual(len(mk["evidence"]), 64)

    def test_step_recorded_in_ledger(self):
        self.enable_lane("autoreply-email")
        it = self.stage_email()
        r = self.decide(it)
        ap.execute(it["id"], lambda cl: "SENT")
        rows = list(ledger.records())
        self.assertEqual([x["outcome"] for x in rows], ["CLICKING", "SENT"])
        self.assertTrue(all(x["note"].startswith(f"totp-step={r['totp_step']}") for x in rows))

    def test_shu_refused_without_override_even_with_a_code(self):
        self.write_config(tenant_id=SHU_TENANT)
        it = self.stage_email()
        self.assertRefusedAndRecorded(lambda: self.decide(it, tenant=SHU_TENANT), "tenant is refused (Seton Hall)")

    def test_shu_with_override_needs_step_up_for_every_decision(self):
        self.write_config(tenant_id=SHU_TENANT, accept_refused_tenant_id=SHU_TENANT)
        it = self.stage_email()
        self.assertRefusedAndRecorded(lambda: self.decide(it, decision="skip", tenant=SHU_TENANT),
                                      "step-up refused")
        self.assertEqual(self.decide(it, decision="skip", tenant=SHU_TENANT, step_up=self.code())["status"],
                         "skipped")
        it2 = self.stage_email(body="second")
        self.assertEqual(self.decide(it2, tenant=SHU_TENANT)["status"], "approved")

    def test_config_cannot_remove_the_shu_refusal(self):
        self.write_config(tenant_id=SHU_TENANT, accept_refused_tenant_id=SHU_TENANT, refused_tenant_ids=[])
        it = self.stage_email()
        self.assertRefusedAndRecorded(lambda: self.decide(it, decision="skip", tenant=SHU_TENANT), "step-up")


class TestForgery(Base):
    """claim() on hand-written approval state refuses (ultron probe P2)."""

    def setUp(self):
        super().setUp()
        self.enable_lane("autoreply-email")

    def forge(self, it, step=None, evidence=None, bind=True):
        items = self.state() / "approvals" / "items"
        p = items / f"{it['id']}.json"
        item = json.loads(p.read_text("utf-8"))
        item["status"] = "approved"
        item["decision"] = {"decision": "approve", "sha256": it["sha256"], "approver": f"aad:{APPROVER}",
                            "tenant": TENANT, "surface": "teams", "totp_step": step, "ts_utc": c.iso(self.now)}
        p.write_text(json.dumps(item), "utf-8")
        (items / f"{it['id']}.decided").write_text(json.dumps(
            {"decision": "approve", "sha256": it["sha256"], "approver": APPROVER, "tenant": TENANT,
             "totp_step": step, "evidence": evidence}), "utf-8")
        if bind and step is not None:
            (self.state() / "approvals" / "steps").mkdir(parents=True, exist_ok=True)
            (self.state() / "approvals" / "steps" / f"{step}.step").write_text(
                f"{it['id']}:{it['sha256']}", "ascii")

    def rebind(self, step, text):
        (self.state() / "approvals" / "steps" / f"{step}.step").write_text(text, "ascii")

    def test_spent_step_records_id_and_sha256(self):
        """Fix 3 (decision 2026-11-06 condition 2): the spent step names the bytes, not just the id."""
        it = self.stage_email()
        r = self.decide(it)
        bound = (self.state() / "approvals" / "steps" / f"{r['totp_step']}.step").read_text("ascii")
        self.assertEqual(bound, f"{it['id']}:{it['sha256']}")

    def test_step_bound_to_this_id_but_other_bytes_refused(self):
        it = self.stage_email()
        r = self.decide(it)
        self.rebind(r["totp_step"], f"{it['id']}:{'0' * 64}")
        self.assertClaimRefused(it, "not bound to this item and these bytes")

    def test_legacy_id_only_binding_refused(self):
        it = self.stage_email()
        r = self.decide(it)
        self.rebind(r["totp_step"], it["id"])
        self.assertClaimRefused(it, "not bound to this item and these bytes")

    def assertClaimRefused(self, it, fragment):
        with self.assertRaises(ap.Refused) as cm:
            ap._claim(it["id"])
        self.assertIn(fragment, str(cm.exception))
        self.assertEqual(list(ledger.records())[-1]["outcome"], "REFUSED")

    def test_hand_written_item_and_marker_without_evidence(self):
        it = self.stage_email(body="attacker text")
        self.forge(it)
        self.assertClaimRefused(it, "no step-up step")

    def test_forged_evidence_under_another_key(self):
        from _util import OTHER_SEED
        from command_channel import stepup
        import base64
        it = self.stage_email(body="attacker text")
        step = int(self.now.timestamp() // 30)
        mac = stepup.evidence(base64.b32decode(OTHER_SEED), "approval",
                              ap._evidence_fields(it["id"], it["sha256"], "approve", APPROVER, TENANT, step))
        self.forge(it, step=step, evidence=mac)
        self.assertClaimRefused(it, "does not verify")

    def test_attacker_process_with_its_own_seed_cannot_launder_an_approval(self):
        """An agent sets JARVIS_TEAMS_TOTP_SEED to a seed it knows in ITS process and
        calls decide(). decide() verifies against that seed; the executor, holding the
        real seed, refuses the result."""
        import os
        from _util import OTHER_SEED, code_at
        from command_channel import stepup
        import base64
        it = self.stage_email(body="attacker text")
        os.environ[stepup.SEED_ENV] = OTHER_SEED
        stepup.forget_key()
        self.now += 30 * dt.timedelta(seconds=1)
        ap.decide(it["id"], it["sha256"], "approve", APPROVER, TENANT, "teams",
                  step_up=code_at(self.now, base64.b32decode(OTHER_SEED)))
        from _util import SEED
        os.environ[stepup.SEED_ENV] = SEED                       # the executor's own environment
        stepup.forget_key()
        self.assertClaimRefused(it, "does not verify")

    def test_valid_evidence_but_step_never_spent(self):
        from command_channel import stepup
        it = self.stage_email()
        step = int(self.now.timestamp() // 30) + 100
        mac = stepup.evidence(stepup.load_key(), "approval",
                              ap._evidence_fields(it["id"], it["sha256"], "approve", APPROVER, TENANT, step))
        self.forge(it, step=step, evidence=mac)
        self.assertClaimRefused(it, "ahead of the spent-step counter")

    def test_valid_evidence_but_step_bound_to_another_item(self):
        from command_channel import stepup
        real = self.stage_email(body="really approved")
        r = self.decide(real)
        fake = self.stage_email(body="attacker text")
        mac = stepup.evidence(stepup.load_key(), "approval",
                              ap._evidence_fields(fake["id"], fake["sha256"], "approve", APPROVER, TENANT,
                                                  r["totp_step"]))
        self.forge(fake, step=r["totp_step"], evidence=mac, bind=False)
        self.assertClaimRefused(fake, "not bound to this item")

    def test_item_attribution_must_match_the_evidenced_marker(self):
        """The ledger's approved_by comes from the item; the evidence covers the
        marker. Re-attributing the item after a real approval must refuse."""
        it = self.stage_email()
        self.decide(it)
        p = self.state() / "approvals" / "items" / f"{it['id']}.json"
        item = json.loads(p.read_text("utf-8"))
        item["decision"]["approver"] = f"aad:{STRANGER}"
        p.write_text(json.dumps(item), "utf-8")
        self.assertClaimRefused(it, "disagrees with the approval marker")

    def test_executor_without_the_seed_refuses(self):
        import os
        from command_channel import stepup
        it = self.stage_email()
        self.decide(it)
        os.environ.pop(stepup.SEED_ENV)
        stepup.forget_key()
        self.assertClaimRefused(it, "no step-up key")


class TestDecideByPrefix(Base):
    def test_prefix_of_16_approves(self):
        it = self.stage_email()
        r = ap.decide_by_prefix(it["sha256"][:16].upper(), "approve", APPROVER, TENANT, "teams", step_up=self.code())
        self.assertEqual((r["id"], r["status"]), (it["id"], "approved"))

    def test_short_prefix_refused(self):
        it = self.stage_email()
        self.assertRefusedAndRecorded(
            lambda: ap.decide_by_prefix(it["sha256"][:15], "approve", APPROVER, TENANT, "teams", step_up=self.code()),
            "16-64 hex")
        self.assertRefusedAndRecorded(
            lambda: ap.decide_by_prefix(it["sha256"][:8], "approve", APPROVER, TENANT, "teams", step_up=self.code()),
            "16-64 hex")

    def test_no_match_refused(self):
        self.stage_email()
        self.assertRefusedAndRecorded(
            lambda: ap.decide_by_prefix("f" * 16, "approve", APPROVER, TENANT, "teams", step_up=self.code()),
            "matched 0")

    def test_two_matches_refused(self):
        items = self.state() / "approvals" / "items"
        items.mkdir(parents=True, exist_ok=True)
        for n in (1, 2):
            iid = f"ap-20261021180000-00000000000{n}"
            (items / f"{iid}.json").write_text(json.dumps({
                "id": iid, "status": "pending", "expires_at": c.iso(self.now + H),
                "sha256": "abcdef0123456789" + f"{n}" * 48}), "utf-8")
        self.assertRefusedAndRecorded(
            lambda: ap.decide_by_prefix("abcdef0123456789", "approve", APPROVER, TENANT, "teams", step_up=self.code()),
            "matched 2")

    def test_expired_item_not_matched(self):
        it = self.stage_email()
        self.now += 3 * H
        self.assertRefusedAndRecorded(
            lambda: ap.decide_by_prefix(it["sha256"][:16], "approve", APPROVER, TENANT, "teams", step_up=self.code()),
            "matched 0")

    def test_full_hash_compare_still_runs(self):
        it = self.stage_email()
        p = self.state() / "approvals" / "items" / f"{it['id']}.json"
        item = json.loads(p.read_text("utf-8"))
        env = json.loads(base64.b64decode(item["envelope_b64"]))
        env["payload"]["body"] = "swapped after the render"
        item["envelope_b64"] = base64.b64encode(c.canonical_bytes(env)).decode()
        p.write_text(json.dumps(item), "utf-8")            # stored sha unchanged, so the prefix still matches
        self.assertRefusedAndRecorded(
            lambda: ap.decide_by_prefix(it["sha256"][:16], "approve", APPROVER, TENANT, "teams", step_up=self.code()),
            "hash mismatch")

    def test_muse_surface_never_reaches_the_core(self):
        """Option B: Muse approvals stage drafts in the gateway; none reaches a sending lane."""
        it = self.stage_email()
        for surface in ("muse", "MUSE", " muse "):
            self.assertRefusedAndRecorded(
                lambda s=surface: ap.decide_by_prefix(it["sha256"][:16], "approve", APPROVER, TENANT, s,
                                                      step_up=self.code()),
                "Muse approvals never reach")
        self.assertRefusedAndRecorded(lambda: self.decide(it, surface="muse"), "surface must be one of")
        item = json.loads((self.state() / "approvals" / "items" / f"{it['id']}.json").read_text("utf-8"))
        self.assertEqual(item["status"], "pending")


# ---------------------------------------------------------------------------- P1-2


class TestExecuteLock(Base):
    """Ultron probe P3: three interleaved claims at 4/5 granted all three, 7/5, permanent kill."""

    def setUp(self):
        super().setUp()
        self.write_lane_config({"linkedin-exec": {"baseline_source": self.write_baseline(8)}})
        self.enable_lane("linkedin-exec")

    def approved_linkedin(self, n):
        it = ap.stage("linkedin-exec", "linkedin.message", linkedin_payload(text=f"note {n}"), "apex", self.now + 2 * H)
        self.decide(it)
        return it

    def race(self, ids, slow_clicking=0.3):
        import threading
        from unittest import mock
        real_append = ledger.append

        def slow(fields):
            if fields.get("outcome") == "CLICKING":
                import time
                time.sleep(slow_clicking)       # widen the claim -> CLICKING window
            return real_append(fields)

        barrier = threading.Barrier(len(ids))
        results: dict = {}

        def run(i):
            barrier.wait()
            try:
                results[i] = ap.execute(i, lambda cl: "SENT")["outcome"]
            except ap.Refused as exc:
                results[i] = f"REFUSED: {exc}"
        with mock.patch.object(ledger, "append", slow):
            ts = [threading.Thread(target=run, args=(i,)) for i in ids]
            for t in ts:
                t.start()
            for t in ts:
                t.join(60)
        return results

    def test_three_interleaved_claims_at_four_of_five(self):
        for i in range(4):
            ledger.append({"lane": "linkedin-exec", "channel": "linkedin", "actor": "t", "approval_id": f"prior{i}",
                           "trigger": "t", "approved_by": "policy:linkedin-exec", "outcome": "SENT"})
        ids = [self.approved_linkedin(n)["id"] for n in range(3)]
        res = self.race(ids)
        sent = [v for v in res.values() if v == "SENT"]
        self.assertEqual(len(sent), 1, res)
        self.assertTrue(all("daily cap" in v for v in res.values() if v != "SENT"), res)
        self.assertEqual(lanes.count_today(("linkedin-exec",)), 5)
        self.assertFalse(lanes.is_killed("linkedin-exec")[0], "the race must not trip the permanent kill")

    def test_n_threads_at_cap_minus_one_exactly_one_wins(self):
        self.enable_lane("autoreply-email")
        for i in range(9):
            ledger.append({"lane": "autoreply-email", "channel": "email", "actor": "t", "approval_id": f"p{i}",
                           "trigger": "t", "approved_by": "policy:autoreply-email", "outcome": "SENT"})
        ids = []
        for n in range(4):
            it = self.stage_email(body=f"reply {n}")
            self.decide(it)
            ids.append(it["id"])
        res = self.race(ids, slow_clicking=0.2)
        self.assertEqual(sum(v == "SENT" for v in res.values()), 1, res)
        self.assertEqual(lanes.count_today(lanes.AUTOREPLY), 10)
        self.assertFalse(lanes.is_killed("autoreply-email")[0])


# ---------------------------------------------------------------------------- P2-7 + P3


class TestTenantCards(Base):
    def test_owned_tenant_gets_the_full_card(self):
        it = self.stage_email()
        card = ap.teams_card(it["id"], TENANT)
        self.assertIn("pat@example.com", json.dumps(card))

    def test_shu_gets_a_pointer_only(self):
        self.write_config(tenant_id=SHU_TENANT, accept_refused_tenant_id=SHU_TENANT)
        it = self.stage_email(body="Secret plans for Thursday")
        for tenant in (SHU_TENANT, STRANGER, "", None):
            dump = json.dumps(ap.teams_card(it["id"], tenant))
            self.assertNotIn("pat@example.com", dump, tenant)
            self.assertNotIn("Secret plans", dump, tenant)
            self.assertNotIn(it["sha256"][:16], dump, tenant)
            self.assertIn(it["id"], dump)
            self.assertNotIn("Action.Submit", dump)

    def test_tenant_class(self):
        self.assertEqual(ap.tenant_class(TENANT), "owned")
        self.assertEqual(ap.tenant_class(STRANGER), "restricted")
        self.write_config(tenant_id=SHU_TENANT, accept_refused_tenant_id=SHU_TENANT)
        self.assertEqual(ap.tenant_class(SHU_TENANT), "restricted")


class TestP3(Base):
    def test_enclosing_marks_and_combining_stacks_escaped(self):
        it = self.stage_email(body="ok x⃠ and Z̷̧̛̖ and café é̂")
        text = ap.render_card(it["id"])["text"]
        self.assertIn("x<U+20E0>", text)
        self.assertIn("Z<U+0337><U+0327><U+031B><U+0316>", text)
        self.assertIn("café é̂", text)   # one or two marks: an accented name, left alone

    def test_mixed_script_warning(self):
        it = self.stage_email(body="Pay pаypal now")            # Cyrillic a inside a Latin word
        r = ap.render_card(it["id"])
        self.assertIn("mix alphabets", r["text"])
        self.assertIn("p<U+0430>ypal", r["text"])
        clean = ap.render_card(self.stage_email(body="Plain words only")["id"])["text"]
        self.assertNotIn("mix alphabets", clean)

    def test_card_says_origin_is_self_reported(self):
        it = self.stage_email()
        self.assertIn("From agent (self-reported): hermes-mail", ap.render_card(it["id"])["text"])

    def test_decided_marker_disables_approve_even_if_item_write_crashed(self):
        it = self.stage_email()
        (self.state() / "approvals" / "items" / f"{it['id']}.decided").write_text("{}", "utf-8")
        self.assertFalse(ap.render_card(it["id"])["approvable"])

    def test_linkedin_dot_segments_refused(self):
        for bad in ("https://www.linkedin.com/in/..", "https://www.linkedin.com/in/%2e%2e",
                    "https://www.linkedin.com/in/%2E", "https://www.linkedin.com/in/a%2fb"):
            with self.assertRaises(ap.InvalidPayload, msg=bad):
                ap.stage("linkedin-exec", "linkedin.message", linkedin_payload(target_url=bad), "apex", self.now + H)

    def test_sending_identity_allowlist(self):
        with self.assertRaises(ap.InvalidPayload) as cm:
            self.stage_email(as_identity="other@example.com")
        self.assertIn("not an allowed sending identity", str(cm.exception))
        self.write_config(identities={})
        with self.assertRaises(ap.InvalidPayload):
            self.stage_email()


if __name__ == "__main__":
    unittest.main()
