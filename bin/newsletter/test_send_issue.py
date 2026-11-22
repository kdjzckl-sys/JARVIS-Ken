"""Tests for send_issue.py, the cases from the ultron Resend gate (2026-11-22): L1 hold, L2 footer, L3/L4/L5 ledger,
L6 --date. No network: urlopen is faked. Run: python -m pytest bin/newsletter/test_send_issue.py -q"""
import datetime as dt
import io
import json
import sys
import urllib.error
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import send_issue as S  # noqa: E402

TODAY = dt.date.today().isoformat()


def issue(n=13, slug="the-59-percent", date=TODAY, **kw):
    return {"n": n, "slug": slug, "date": date, "title": "The 59%", "h1": "59% saw a fake seller.", "standfirst": "s", **kw}


class Resp:
    def __init__(self, body):
        self.body = body

    def read(self):
        return self.body.encode("utf-8")

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


@pytest.fixture
def env(tmp_path, monkeypatch):
    monkeypatch.setattr(S, "SENT", tmp_path / "sent.jsonl")
    monkeypatch.setattr(S, "postal", lambda: "1 Test St, Hoboken, NJ 07030")
    monkeypatch.setattr(S, "email_html", lambda iss: "<p>body</p><a href='" + S.UNSUB + "'>Unsubscribe</a>")
    for k, v in (("RESEND_API_KEY", "re_test"), ("RESEND_SEGMENT_ID", "seg"), ("NEWSLETTER_FROM", "K <k@example.com>")):
        monkeypatch.setenv(k, v)
    calls = []

    def set_issues(lst):
        monkeypatch.setattr(S, "issues", lambda: lst)

    def set_net(fn):
        def fake(req, timeout=None):
            calls.append(json.loads(req.data.decode("utf-8")))
            return fn(req)
        monkeypatch.setattr(S.urllib.request, "urlopen", fake)

    return type("E", (), {"set_issues": staticmethod(set_issues), "set_net": staticmethod(set_net), "calls": calls,
                          "rows": staticmethod(lambda: [json.loads(x) for x in S.SENT.read_text().splitlines()] if S.SENT.exists() else [])})


def ok(_req):
    return Resp('{"id": "bc_123"}')


# L1 / P1-1: a held issue is never mailed, with or without --slug
def test_held_issue_in_window_is_nothing_due(env):
    env.set_issues([issue(hold="failed source audit")])
    env.set_net(ok)
    assert S.main([]) == 0
    assert S.main(["--slug", "the-59-percent"]) == 0
    assert env.calls == []


def test_unheld_issue_sends_once(env):
    env.set_issues([issue()])
    env.set_net(ok)
    assert S.main([]) == 0
    assert len(env.calls) == 1
    assert [r["state"] for r in env.rows()] == ["pending", "sent"]
    assert env.rows()[-1]["broadcast_id"] == "bc_123"
    assert S.main([]) == 0  # rerun: blocked by the ledger
    assert len(env.calls) == 1


def test_pending_row_is_written_before_the_post(env):
    env.set_issues([issue()])
    seen = {}

    def check(req):
        seen["rows"] = [json.loads(x)["state"] for x in S.SENT.read_text().splitlines()]
        return Resp('{"id": "bc_1"}')
    env.set_net(check)
    assert S.main([]) == 0
    assert seen["rows"] == ["pending"]


# L2 / P2-1: the CAN-SPAM footer fails closed, in the dry run too
def test_missing_postal_refuses(env, monkeypatch):
    env.set_issues([issue()])
    env.set_net(ok)
    monkeypatch.setattr(S, "postal", lambda: "  ")
    assert S.main([]) == 5
    assert S.main(["--dry-run"]) == 5
    assert env.calls == [] and env.rows() == []


def test_missing_unsubscribe_refuses(env, monkeypatch):
    env.set_issues([issue()])
    env.set_net(ok)
    monkeypatch.setattr(S, "email_html", lambda iss: "<p>no unsubscribe here</p>")
    assert S.main([]) == 5
    assert env.calls == []


# L3: a 200 with a non-JSON body is ambiguous and blocks the rerun
def test_non_json_200_is_ambiguous_and_blocks(env):
    env.set_issues([issue()])
    env.set_net(lambda req: Resp("<html>gateway</html>"))
    assert S.main([]) == 1
    assert env.rows()[-1]["state"] == "ambiguous"
    assert S.main([]) == 0
    assert len(env.calls) == 1


# L4: a timeout after acceptance is ambiguous and blocks the rerun
def test_timeout_is_ambiguous_and_blocks(env):
    env.set_issues([issue()])

    def boom(req):
        raise TimeoutError("timed out")
    env.set_net(boom)
    assert S.main([]) == 1
    assert S.main([]) == 0
    assert len(env.calls) == 1


def test_5xx_is_ambiguous(env):
    env.set_issues([issue()])

    def err(req):
        raise urllib.error.HTTPError("u", 502, "bad gateway", {}, io.BytesIO(b"upstream"))
    env.set_net(err)
    assert S.main([]) == 1
    assert env.rows()[-1]["state"] == "ambiguous"


def test_definite_4xx_rejection_frees_the_slug(env):
    env.set_issues([issue()])
    state = {"n": 0}

    def flaky(req):
        state["n"] += 1
        if state["n"] == 1:
            raise urllib.error.HTTPError("u", 422, "invalid", {}, io.BytesIO(b"bad from"))
        return Resp('{"id": "bc_2"}')
    env.set_net(flaky)
    assert S.main([]) == 1
    assert env.rows()[-1]["state"] == "failed"
    assert S.main([]) == 0
    assert len(env.calls) == 2
    assert env.rows()[-1]["state"] == "sent"


def test_force_resend_needs_slug_and_works_by_hand(env):
    env.set_issues([issue()])
    env.set_net(lambda req: Resp("not json"))
    assert S.main([]) == 1
    assert S.main(["--force-resend"]) == 2
    env.set_net(ok)
    assert S.main(["--slug", "the-59-percent", "--force-resend"]) == 0
    assert env.rows()[-1]["state"] == "sent"


# L5: a held lock refuses a concurrent send
def test_existing_lock_refuses(env):
    env.set_issues([issue()])
    env.set_net(ok)
    S.SENT.parent.mkdir(parents=True, exist_ok=True)
    S.lock_path().write_text("123 other run")
    assert S.main([]) == 3
    assert env.calls == []
    S.lock_path().unlink()
    assert S.main([]) == 0
    assert not S.lock_path().exists()


# L6 / P2-3: --date is for --dry-run only
def test_date_refused_on_live_send(env):
    future = (dt.date.today() + dt.timedelta(days=7)).isoformat()
    env.set_issues([issue(date=future)])
    env.set_net(ok)
    assert S.main(["--date", future]) == 2
    assert env.calls == []
    assert S.main(["--date", future, "--dry-run"]) == 0
    assert env.calls == []


def test_future_issue_not_due(env):
    env.set_issues([issue(date=(dt.date.today() + dt.timedelta(days=2)).isoformat())])
    env.set_net(ok)
    assert S.main([]) == 0
    assert env.calls == []


def test_back_catalog_not_mailed(env):
    env.set_issues([issue(date=(dt.date.today() - dt.timedelta(days=10)).isoformat())])
    env.set_net(ok)
    assert S.main([]) == 0
    assert env.calls == []


def test_legacy_rows_without_state_count_as_sent(env):
    env.set_issues([issue()])
    env.set_net(ok)
    S.SENT.parent.mkdir(parents=True, exist_ok=True)
    S.SENT.write_text(json.dumps({"slug": "the-59-percent", "n": 13}) + "\n")
    assert S.main([]) == 0
    assert env.calls == []


def test_real_issue_list_imports_and_dry_run_is_networkless(monkeypatch, tmp_path):
    """The real build.ISSUES loads, and a dry run opens no socket."""
    monkeypatch.setattr(S, "SENT", tmp_path / "sent.jsonl")

    def no_net(*a, **k):
        raise AssertionError("network call in a dry run")
    monkeypatch.setattr(S.urllib.request, "urlopen", no_net)
    lst = S.issues()
    assert any(i["slug"] == "the-59-percent" for i in lst)
    assert S.main(["--dry-run", "--date", "2026-11-24"]) in (0, 5)
