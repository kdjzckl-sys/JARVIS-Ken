"""tally.py: the Pitch Council's count is code, so the code gets tests.

    py -3 -m pytest -q os/forge/ventures/council/test_tally.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tally  # noqa: E402

COUNCIL = tally.read_json(tally.COUNCIL)
SEATS = [s["id"] for s in COUNCIL["seats"]]


def vote(seat, v, rnd=1, **kw):
    body = {"seat": seat, "round": rnd, "restatement": "an app for X", "vote": v,
            "confidence": "MEDIUM", "evidence": ["FACTS.md: line 3"], "falsifier": "if Y",
            "kill_condition": "no Z by 2026-11-01", "test": "10 users, pass 3",
            "changed": False, "new_evidence": ""}
    body.update(kw)
    return "# lens\n\nprose\n\n```vote\n%s\n```\n" % json.dumps(body, indent=2)


def run_dir(tmp_path, r1, r2=None):
    d = tmp_path / "ventures" / "idea-x" / "council" / "2026-10-08"
    d.mkdir(parents=True)
    for seat, text in r1.items():
        (d / f"r1-{seat}.md").write_text(text, encoding="utf-8")
    for seat, text in (r2 or {}).items():
        (d / f"r2-{seat}.md").write_text(text, encoding="utf-8")
    return d


def votes(n_invest):
    return {s: vote(s, "INVEST" if i < n_invest else "PASS") for i, s in enumerate(SEATS)}


def test_roster_is_odd_and_majority_is_four():
    assert len(SEATS) == 7
    assert len(SEATS) // 2 + 1 == 4


def test_wide_greenlight_and_wide_kill_skip_round2(tmp_path):
    assert tally.count(run_dir(tmp_path / "a", votes(6)), COUNCIL)["verdict"] == "GREENLIGHT"
    assert tally.count(run_dir(tmp_path / "b", votes(1)), COUNCIL)["verdict"] == "KILL"


def test_close_split_requires_round2_unless_quick(tmp_path):
    d = run_dir(tmp_path, votes(4))
    assert tally.count(d, COUNCIL)["verdict"] == "PENDING_ROUND2"
    assert tally.count(d, COUNCIL, quick=True)["verdict"] == "GREENLIGHT"
    assert tally.count(run_dir(tmp_path / "c", votes(3)), COUNCIL, quick=True)["verdict"] == "KILL"


def test_vote_without_falsifier_or_evidence_is_void_and_counts_as_no(tmp_path):
    r1 = votes(5)
    r1[SEATS[0]] = vote(SEATS[0], "INVEST", falsifier="")
    r1[SEATS[1]] = vote(SEATS[1], "INVEST", evidence=[])
    t = tally.count(run_dir(tmp_path, r1), COUNCIL, quick=True)
    assert (t["invest"], t["void"], t["verdict"]) == (3, 2, "KILL")


def test_below_quorum_is_void_not_kill(tmp_path):
    r1 = {s: "no block here" for s in SEATS[:3]}
    r1.update({s: vote(s, "INVEST") for s in SEATS[3:]})
    t = tally.count(run_dir(tmp_path, r1), COUNCIL)
    assert (t["void"], t["verdict"]) == (3, "VOID")


def test_round2_flip_needs_new_evidence(tmp_path):
    r1 = votes(4)
    flipper, holdout = SEATS[0], SEATS[1]       # both INVEST in round 1
    r2 = {s: vote(s, "INVEST" if i < 4 else "PASS", rnd=2) for i, s in enumerate(SEATS)}
    r2[flipper] = vote(flipper, "PASS", rnd=2, changed=True, new_evidence="")       # capitulation
    r2[holdout] = vote(holdout, "PASS", rnd=2, changed=True,
                       new_evidence="FACTS.md: incumbent ships this free since 2026-09")
    t = tally.count(run_dir(tmp_path, r1, r2), COUNCIL)
    rows = {r["seat"]: r for r in t["seats"]}
    assert rows[flipper]["vote"] == "INVEST" and "void" in rows[flipper]["note"]
    assert rows[holdout]["vote"] == "PASS"
    assert (t["invest"], t["verdict"]) == (3, "KILL")


def test_apply_parks_idea_kill_but_never_touches_a_live_venture(tmp_path, monkeypatch):
    reg = tmp_path / "registry.json"
    reg.write_text(json.dumps({"ventures": [
        {"id": "idea-x", "stage": "idea", "council": None},
        {"id": "live-y", "stage": "live", "council": None}]}), encoding="utf-8")
    monkeypatch.setattr(tally, "REGISTRY", reg)
    monkeypatch.setattr(tally, "REPO", tmp_path)
    d = run_dir(tmp_path, votes(1))
    tally.apply(tally.count(d, COUNCIL), "idea-x", d)
    live = d.parent.parent.parent / "live-y" / "council" / "2026-10-08"
    live.mkdir(parents=True)
    for s, text in votes(0).items():
        (live / f"r1-{s}.md").write_text(text, encoding="utf-8")
    tally.apply(tally.count(live, COUNCIL), "live-y", live)
    out = {v["id"]: v for v in json.loads(reg.read_text(encoding="utf-8"))["ventures"]}
    assert out["idea-x"]["stage"] == "parked" and out["idea-x"]["council"]["verdict"] == "KILL"
    assert out["live-y"]["stage"] == "live" and out["live-y"]["council"]["verdict"] == "KILL"
