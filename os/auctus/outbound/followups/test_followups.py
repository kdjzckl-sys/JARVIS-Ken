"""Offline tests for followups.py: every source is a fixture in tmp_path.

  py -3 -I -m pytest os/auctus/outbound/followups/test_followups.py -q
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import followups as F  # noqa: E402

HEAD = "date,company,event,from_stage,to_stage,acv,source,notes\n"


@pytest.fixture()
def world(tmp_path, monkeypatch):
    deals = {"deals": [
        {"id": "acme", "title": "Acme Plumbing LLC", "stage": "contacted"},
        {"id": "boro", "title": "Boro Drain Co", "stage": "contacted"},
        {"id": "cove", "title": "Cove Realty", "stage": "contacted"},
        {"id": "dune", "title": "Dune Title", "stage": "meeting"},
        {"id": "elm", "title": "Elm CPA", "stage": "contacted"},
        {"id": "fir", "title": "Fir Roofing", "stage": "contacted"},
    ]}
    (tmp_path / "deals.json").write_text(json.dumps(deals), encoding="utf-8")
    audit = [
        {"decision": "CLICKING", "to": "mike@acme.com", "lead": "acme", "subject": "Missed calls at Acme",
         "batch": "b1", "ts": "2026-11-10T15:00:00+00:00"},
        {"decision": "SENT", "to": "mike@acme.com", "lead": "acme", "subject": "Missed calls at Acme",
         "batch": "b1", "ts": "2026-11-10T15:01:00+00:00"},
        {"decision": "CLICKING", "to": "ana@boro.com", "lead": "boro", "subject": "Boro", "batch": "b1",
         "ts": "2026-11-10T15:05:00+00:00"},
        {"decision": "ALLOW", "to": "never@sent.com", "lead": "x", "ts": "2026-11-10T15:00:00+00:00"},
        {"decision": "INBOUND_HOLD", "to": "fir@fir.com", "lead": "fir", "ts": "2026-11-12T15:00:00+00:00"},
        {"decision": "CLICKING", "to": "fir@fir.com", "lead": "fir", "subject": "Fir", "batch": "b0",
         "ts": "2026-11-03T15:00:00+00:00"},
    ]
    (tmp_path / "audit.jsonl").write_text("\n".join(json.dumps(r) for r in audit), encoding="utf-8")
    log = HEAD + "\n".join([
        "2026-11-10,Acme Plumbing LLC,email-sent,,contacted,,cruise:autosend,auto-send cdp; to=mike@acme.com; template=diag-callback; batch=b1",
        "2026-11-10,Boro Drain Co,email-sent,,contacted,,cruise:autosend,auto-send cdp; to=ana@boro.com; template=A; batch=b1",
        "2026-11-12,Boro Drain Co,stage-change,contacted,replied,,triage,lead reply",
        "2026-11-13,Cove Realty,email-sent,,,,jarvis:email-them,call follow-up sent from SHU Outlook on Kenneth's OK; to=jo@cove.com; subject=After our call",
        "2026-11-13,Dune Title,email-sent,,,,jarvis:email-them,sent from SHU Outlook; to=dee@dune.com; subject=Hi",
        "2026-11-03,Elm CPA,email-sent,,,,kenneth:manual,to=eli@elm.com; subject=One",
        "2026-11-06,Elm CPA,email-sent,,,,kenneth:manual,to=eli@elm.com; subject=Two",
        "2026-11-13,Elm CPA,email-sent,,,,kenneth:manual,to=eli@elm.com; subject=Three",
        "2026-11-16,Acme Plumbing LLC,call,,,,kenneth,left voicemail",
        "2026-11-13,Ghost Co,email-sent,,,,kenneth:manual,no address recorded",
    ]) + "\n"
    (tmp_path / "log.csv").write_text(log, encoding="utf-8")
    (tmp_path / "suppression.txt").write_text("gone@x.com  # bounced 2026-11-01\n", encoding="utf-8")
    (tmp_path / "triage.jsonl").write_text(json.dumps({"at": "2026-11-17T17:45:00", "bucket": "system",
                                                       "address": "noreply@google.com"}) + "\n", encoding="utf-8")
    (tmp_path / "gate.config.json").write_text(json.dumps({"followup_min_business_days": 3}), encoding="utf-8")
    for name, f in [("DEALS", "deals.json"), ("AUDIT", "audit.jsonl"), ("LOG", "log.csv"), ("SUPPRESSION", "suppression.txt"),
                    ("TRIAGE", "triage.jsonl"), ("CONFIG", "gate.config.json"), ("SHU_CHECKS", "shu-inbox-checks.json"),
                    ("TOUCH2", "touch2-drafted.json")]:
        monkeypatch.setattr(F, name, tmp_path / f)
    return tmp_path


def rows(today: str) -> dict:
    return {r["to"]: r for r in F.collect(today)["rows"]}


def test_statuses(world):
    r = rows("2026-11-18")
    acme = r["mike@acme.com"]
    assert acme["n"] == 1 and acme["template"] == "diag-callback"            # audit + ledger row = one touch
    # touch 2 = 11-10 + 3 bd = 11-13, but the 11-16 (Mon) call restarts the 3-bd callback window -> 11-19
    assert acme["status"] == "WAITING" and acme["due"] == "2026-11-19"
    assert r["ana@boro.com"]["status"] == "STOPPED" and "replied" in r["ana@boro.com"]["why"]
    assert r["dee@dune.com"]["status"] == "STOPPED" and "meeting" in r["dee@dune.com"]["why"]
    assert r["eli@elm.com"]["status"] == "DONE" and r["eli@elm.com"]["n"] == 3
    assert r["fir@fir.com"]["status"] == "HOLD"
    assert "never@sent.com" not in r                                        # an ALLOW is not a send
    cove = r["jo@cove.com"]
    assert cove["status"] == "CHECK" and "SHU Outlook" in cove["why"] and cove["due"] == "2026-11-18"


def test_fresh_workspace_read_makes_it_due(world):
    r = rows("2026-11-19")["mike@acme.com"]                   # inbox read 11-17, after the 11-10 send, 2 days old
    assert r["status"] == "DUE" and "read 2026-11-17" in r["why"]
    assert "callback question" in r["hint"]
    assert rows("2026-11-25")["mike@acme.com"]["status"] == "CHECK"         # the read went stale


def test_board_and_untracked(world, tmp_path):
    out = tmp_path / "out"
    assert F.main(["--today", "2026-11-18", "--out-dir", str(out)]) == 0
    st = json.loads((out / "state.json").read_text(encoding="utf-8"))
    assert st["untracked_sends"] == 1
    md = (out / "board.md").read_text(encoding="utf-8")
    assert "## CHECK" in md and "## STOPPED" in md and "jo@cove.com" in md


def test_shu_checks(tmp_path):
    p = tmp_path / "c.json"
    p.write_text(json.dumps({"checks": [
        {"date": "2026-11-19", "domains": {"a.com": "no reply", "b.com": "auto-reply: not monitored"}},
        {"date": "2026-11-20", "domains": {"A.com": "no reply"}}]}), encoding="utf-8")
    clean = F.shu_checks(p)
    assert clean == {"a.com": "2026-11-20"}                          # latest clean date; anything else is not clean
    assert F.shu_checks(tmp_path / "missing.json") == {}
    ok, _ = F.reply_coverage("SHU Outlook", "2026-11-13", "", "2026-11-20", "2026-11-20")
    assert ok
    assert not F.reply_coverage("SHU Outlook", "2026-11-13", "", "2026-11-23", "2026-11-20")[0]   # stale check
    assert not F.reply_coverage("SHU Outlook", "2026-11-20", "", "2026-11-20", "2026-11-20")[0]   # not after the send
    assert not F.reply_coverage("SHU Outlook", "2026-11-13", "", "2026-11-20")[0]                 # never checked


def test_touch2_drafted_then_sent(world):
    p = world / "touch2-drafted.json"
    p.write_text(json.dumps({"jo@cove.com": {"status": "drafted", "subject": "RE: After our call",
                                             "at": "2026-11-18T16:00:00"}}), encoding="utf-8")
    cove = rows("2026-11-18")["jo@cove.com"]
    assert cove["status"] == "DRAFTED" and "Drafts 2026-11-18" in cove["why"]
    assert "check the inbox first" in cove["why"]                      # no SHU check on file: say so, still DRAFTED
    old = {"jo@cove.com": {"status": "drafted", "subject": "RE: x", "at": "2026-11-10T09:00:00"}}
    p.write_text(json.dumps(old), encoding="utf-8")                    # a draft older than the last send is not this touch
    assert rows("2026-11-18")["jo@cove.com"]["status"] == "CHECK"
    p.write_text(json.dumps({"jo@cove.com": {"status": "gone", "subject": "RE: x", "at": "2026-11-18T16:00:00"}}),
                 encoding="utf-8")
    gone = rows("2026-11-18")["jo@cove.com"]
    assert gone["status"] == "CHECK" and "deleted unsent" in gone["why"]
    p.write_text(json.dumps({"jo@cove.com": {"status": "sent", "subject": "RE: After our call", "at": "2026-11-18T16:00:00",
                                             "sent": "2026-11-19"}}), encoding="utf-8")
    cove = rows("2026-11-19")["jo@cove.com"]
    assert cove["n"] == 2 and cove["next_touch"] == "3" and cove["status"] == "WAITING" and cove["due"] == "2026-11-26"
    assert F.touch2_ledger(world / "missing.json") == {}


def test_helpers():
    assert F.add_bd("2026-11-13", 3) == "2026-11-18"          # Fri + 3 business days = Wed
    assert F.et_date("2026-11-19T03:30:00+00:00") == "2026-11-18"   # 22:30 EST the day before
    assert F.et_date("2026-07-01T03:30:00+00:00") == "2026-06-30"   # 23:30 EDT
