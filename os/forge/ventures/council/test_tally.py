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
        {"id": "idea-x", "stage": "idea", "owner": "forge", "council": None},
        {"id": "live-y", "stage": "live", "owner": "forge", "council": None}]}), encoding="utf-8")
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


def test_apply_never_moves_another_os_venture(tmp_path, monkeypatch):
    # Positive control (forge-owned prototype parks) beside the guarded cases, so the
    # owner check is what keeps the other two in place, not the stage check.
    reg = tmp_path / "registry.json"
    reg.write_text(json.dumps({"ventures": [
        {"id": "forge-p", "stage": "prototype", "owner": "forge", "council": None},
        {"id": "torque-p", "stage": "prototype", "owner": "auctus", "council": None},
        {"id": "orphan-p", "stage": "idea", "council": None},
        {"id": "ratified-r", "stage": "research", "owner": "forge", "council": None,
         "kill_check": {"date": "2026-12-15", "source": "decisions/2026-10-04-x.md"}},
        {"id": "decided-p", "stage": "prototype", "owner": "forge", "council": None, "kill_check": None,
         "status": {"source": "decisions/2026-10-13-y.md; os/forge/z.md"}}]}), encoding="utf-8")
    monkeypatch.setattr(tally, "REGISTRY", reg)
    monkeypatch.setattr(tally, "REPO", tmp_path)
    for vid, n_invest in (("forge-p", 0), ("torque-p", 0), ("orphan-p", 6), ("ratified-r", 0), ("decided-p", 6)):
        d = tmp_path / "ventures" / vid / "council" / "2026-11-04"
        d.mkdir(parents=True)
        for s, text in votes(n_invest).items():
            (d / f"r1-{s}.md").write_text(text, encoding="utf-8")
        tally.apply(tally.count(d, COUNCIL), vid, d)
    out = {v["id"]: v for v in json.loads(reg.read_text(encoding="utf-8"))["ventures"]}
    assert out["forge-p"]["stage"] == "parked"
    assert out["torque-p"]["stage"] == "prototype" and "parked_reason" not in out["torque-p"]
    assert out["torque-p"]["council"]["verdict"] == "KILL"
    assert out["orphan-p"]["stage"] == "idea" and out["orphan-p"]["council"]["verdict"] == "GREENLIGHT"
    assert out["ratified-r"]["stage"] == "research" and out["ratified-r"]["council"]["verdict"] == "KILL"
    assert out["decided-p"]["stage"] == "prototype" and out["decided-p"]["council"]["verdict"] == "GREENLIGHT"


# -- scheme councils (PRISM's Alt. Ego VC Council: BACK / CHANGE / KILL) --------

VC = {"name": "ALT. EGO VC COUNCIL", "quorum": 4,
      "seats": [{"id": s} for s in ("thiel", "andreessen", "graham", "hoffman", "chen", "gurley")],
      "scheme": {"votes": ["BACK", "CHANGE", "KILL"], "majority_wins": ["BACK", "KILL"],
                 "fallback": "CHANGE",
                 "required": ["restatement", "evidence", "falsifier", "one_change", "kill_condition"]}}
VC_SEATS = [s["id"] for s in VC["seats"]]


def vc_vote(seat, v, **kw):
    return vote(seat, v, one_change="post 3 reels/day", **kw)


def vc_run(tmp_path, pattern, r2=None):
    return run_dir(tmp_path, {s: vc_vote(s, v) for s, v in zip(VC_SEATS, pattern)}, r2)


def test_scheme_majority_back_and_kill(tmp_path):
    t = tally.count(vc_run(tmp_path, ["BACK"] * 4 + ["KILL", "CHANGE"]), VC)
    assert (t["verdict"], t["counts"]["BACK"]) == ("BACK", 4)
    t = tally.count(vc_run(tmp_path / "k", ["KILL"] * 5 + ["BACK"]), VC)
    assert t["verdict"] == "KILL"


def test_scheme_no_majority_falls_back_to_change(tmp_path):
    t = tally.count(vc_run(tmp_path, ["BACK", "BACK", "CHANGE", "CHANGE", "KILL", "KILL"]), VC)
    assert t["verdict"] == "CHANGE"
    t = tally.count(vc_run(tmp_path / "c", ["CHANGE"] * 6), VC)
    assert t["verdict"] == "CHANGE"


def test_scheme_one_short_requires_round2_unless_quick(tmp_path):
    d = vc_run(tmp_path, ["BACK"] * 3 + ["CHANGE"] * 3)
    assert tally.count(d, VC)["verdict"] == "PENDING_ROUND2"
    assert tally.count(d, VC, quick=True)["verdict"] == "CHANGE"


def test_scheme_requires_its_own_fields_and_values(tmp_path):
    r1 = {s: vc_vote(s, "BACK") for s in VC_SEATS}
    r1["thiel"] = vote("thiel", "BACK")                       # no one_change
    r1["graham"] = vc_vote("graham", "INVEST")                 # wrong value
    t = tally.count(run_dir(tmp_path, r1), VC)
    voids = {r["seat"]: r["note"] for r in t["seats"] if r["vote"] == "VOID"}
    assert set(voids) == {"thiel", "graham"}
    assert "one_change" in voids["thiel"] and "BACK or CHANGE or KILL" in voids["graham"]
    assert t["verdict"] == "BACK"                               # 4 valid BACK of 6 = majority


def test_scheme_voids_below_quorum(tmp_path):
    r1 = {s: vc_vote(s, "BACK") for s in VC_SEATS[:3]}
    assert tally.count(run_dir(tmp_path, r1), VC)["verdict"] == "VOID"


def test_scheme_flip_needs_new_evidence(tmp_path):
    d = vc_run(tmp_path, ["BACK"] * 3 + ["CHANGE"] * 3,
               r2={"chen": vc_vote("chen", "BACK", changed=True, new_evidence=""),
                   "gurley": vc_vote("gurley", "BACK", changed=True, new_evidence="scoreboard row 4")})
    t = tally.count(d, VC)
    assert t["counts"]["BACK"] == 4 and t["verdict"] == "BACK"
