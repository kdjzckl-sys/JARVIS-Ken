"""Tests for wfloop's guard / verify / heal logic. No model call: drive() is faked. All state goes to a temp dir.
   py -3 -I os/forge/wfloop/test_wfloop.py"""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import wfloop as W  # noqa: E402

W.power = lambda: (True, 100)  # tests must not depend on the real battery (11-21: they failed on battery at 34%)
TMP = Path(tempfile.mkdtemp(prefix="wfloop-test-"))
W.RUNTIME = TMP / "runtime"
W.LEDGER = W.RUNTIME / "ledger.jsonl"
W.USAGE_LOG = TMP / "agent-usage.log"
W.INBOX = TMP / "inbox.md"
W.GLOBAL = TMP / "wfloop.json"
W.GLOBAL.write_text(json.dumps({"approved_by_kenneth": True, "weekly_budget_usd": 100, "ram_floor_mb": 1}), encoding="utf-8")
GUARD = TMP / "guard.json"
GUARD.write_text(json.dumps(["--disallowedTools", "x", "--settings", "{}"]), encoding="utf-8")
OUT = TMP / "board-{today}.md"
TODAY = "2026-11-21"
fails = []


def cfg(**kw):
    c = {"id": "t-loop", "workflow": "os/forge/wfloop/smoke.js", "args": {"today": "{today}"}, "approved_by_kenneth": True,
         "max_budget_usd": 5, "wall_clock_min": 5, "min_interval_days": 1,
         "outputs": [{"path": str(OUT).replace("\\", "/"), "min_bytes": 10, "must_contain": "Board"}]}
    c.update(kw)
    p = TMP / f"{c['id']}.json"
    p.write_text(json.dumps(c), encoding="utf-8")
    return str(p)


def fake(status="completed", error="", write_out=True, run_id="wf_test-1", session="sess-1", body="# Board ok here"):
    def drive(lid, c, g, args, today, guard, result_path, resume=None):
        fake.calls.append({"resume": resume, "args": args})
        if status is not None:
            Path(result_path).parent.mkdir(parents=True, exist_ok=True)
            Path(result_path).write_text(json.dumps({"run_id": run_id, "status": status, "error": error, "summary": "s"}), encoding="utf-8")
        if write_out:
            Path(str(OUT).replace("{today}", today)).write_text(body, encoding="utf-8")
        return {"timed_out": status is None, "rc": 0, "session_id": session, "cost_usd": 0.5, "is_error": False, "subtype": "success", "stderr": ""}
    return drive


fake.calls = []


def reset(lid="t-loop"):
    for p in (W.RUNTIME / lid).glob("*"):
        p.unlink()
    out = Path(str(OUT).replace("{today}", TODAY))
    if out.exists():
        out.unlink()
    fake.calls.clear()


def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)


# 1. success sets last_ok, a second fire the same day is a $0 skip
reset(); W.drive = fake()
rc = W.tick(cfg(), TODAY, str(GUARD))
st = W.load_state("t-loop")
check("success -> rc 0 and last_ok", rc == 0 and st.get("last_ok") == TODAY)
rc2 = W.tick(cfg(), TODAY, str(GUARD))
check("fresh -> skip without a call", rc2 == 0 and len(fake.calls) == 1)
check("usage row is lane=wfloop", "lane=wfloop" in W.USAGE_LOG.read_text(encoding="utf-8"))

# 2. not approved -> nothing runs
reset(); W.drive = fake()
check("unapproved loop never calls the model", W.tick(cfg(id="t-loop", approved_by_kenneth=False), TODAY, str(GUARD)) == 0 and not fake.calls)

# 3. unguarded -> refused
reset(); bad = TMP / "noguard.json"; bad.write_text("[]", encoding="utf-8")
check("no --settings -> refused rc 2", W.tick(cfg(), TODAY, str(bad)) == 2 and not fake.calls)

# 4. stall (no result file) -> pending_resume, then the next fire resumes with the same session + run id.
#    With no result file the run id comes from the session's transcript folder; fake that lookup.
check("unknown session -> no run id", W.find_run_id("no-such-session-xyz") is None)
real_find = W.find_run_id
W.find_run_id = lambda s: "wf_test-1" if s == "sess-1" else None
reset(); W.drive = fake(status=None, write_out=False)
rc = W.tick(cfg(), TODAY, str(GUARD))
st = W.load_state("t-loop")
check("stall -> rc 1 and pending_resume", rc == 1 and (st.get("pending_resume") or {}).get("session_id") == "sess-1")
W.drive = fake(run_id="wf_test-1")
W.tick(cfg(), TODAY, str(GUARD))
check("next fire resumes the same run", fake.calls[-1]["resume"] and fake.calls[-1]["resume"]["run_id"] == "wf_test-1")
check("resume success clears pending_resume", W.load_state("t-loop").get("pending_resume") is None)
W.find_run_id = real_find

# 5. completed but bad output -> fresh retry (no resume), two attempts -> fail day, three fail days -> HELD + inbox line
reset(); W.drive = fake(body="tiny")
W.tick(cfg(), TODAY, str(GUARD))
st = W.load_state("t-loop")
check("bad output -> no resume (would replay the same output)", st.get("pending_resume") is None and st["attempts"][TODAY] == 1)
W.tick(cfg(), TODAY, str(GUARD))
st = W.load_state("t-loop")
check("2 attempts -> fail day recorded", TODAY in st["fail_days"])
check("3rd fire same day -> no call", W.tick(cfg(), TODAY, str(GUARD)) == 0 and len(fake.calls) == 2)
for d in ("2026-11-22", "2026-11-23"):
    for _ in range(2):
        W.tick(cfg(), d, str(GUARD))
st = W.load_state("t-loop")
check("3 fail days -> HELD", st["held"] and "3 failed days" in st.get("held_reason", ""))
check("HELD writes one inbox line", W.INBOX.exists() and W.INBOX.read_text(encoding="utf-8").count("t-loop HELD") == 1)
n = len(fake.calls)
check("held loop never calls the model", W.tick(cfg(), "2026-11-24", str(GUARD)) == 0 and len(fake.calls) == n)
W.main(["release", "t-loop"])
check("release clears the hold", not W.load_state("t-loop")["held"])

# 6. refused inside the session (RAM guard) -> wait, attempt not counted
reset(); W.drive = fake(status="refused", error="ram-floor: refused", write_out=False)
rc = W.tick(cfg(), TODAY, str(GUARD))
check("refused -> exit 75, attempt refunded", rc == W.EXIT_WAIT and W.load_state("t-loop")["attempts"].get(TODAY) == 0)

# 7. RAM below floor -> wait, no call
reset(); W.GLOBAL.write_text(json.dumps({"approved_by_kenneth": True, "weekly_budget_usd": 100, "ram_floor_mb": 10 ** 9}), encoding="utf-8")
W.drive = fake()
check("RAM floor -> exit 75, no call", W.tick(cfg(), TODAY, str(GUARD)) == W.EXIT_WAIT and not fake.calls)
W.GLOBAL.write_text(json.dumps({"approved_by_kenneth": True, "weekly_budget_usd": 100, "ram_floor_mb": 1}), encoding="utf-8")

# 8. a script that crashes in the $0 dry run -> HELD before any spend
reset(); broken = TMP / "broken.js"
broken.write_text("export const meta = { name: 'b', description: 'b' }\nconst x = args.nope.deeper\nreturn {}\n", encoding="utf-8")
W.drive = fake()
rc = W.tick(cfg(workflow=str(broken).replace("\\", "/")), TODAY, str(GUARD))
check("dry-run crash -> HELD, no model call", rc == 1 and W.load_state("t-loop")["held"] and not fake.calls)
W.main(["release", "t-loop"])

# 9. weekly budget: spend near the cap -> skip
reset(); W.GLOBAL.write_text(json.dumps({"approved_by_kenneth": True, "weekly_budget_usd": 1, "ram_floor_mb": 1}), encoding="utf-8")
W.ledger("other", "end", cost_usd=0.9)
W.drive = fake()
check("weekly budget would be exceeded -> skip, no call", W.tick(cfg(), TODAY, str(GUARD)) == 0 and not fake.calls)

# 9b. a script edited after a failed run -> the next fire starts fresh instead of resuming a stale cache
reset(); W.GLOBAL.write_text(json.dumps({"approved_by_kenneth": True, "weekly_budget_usd": 1000, "ram_floor_mb": 1}), encoding="utf-8")
scr = TMP / "edit-me.js"
scr.write_text("export const meta = { name: 'e', description: 'e' }\nreturn { ok: 1 }\n", encoding="utf-8")
W.find_run_id = lambda s: "wf_test-2" if s == "sess-2" else None
W.drive = fake(status=None, write_out=False, session="sess-2")
W.tick(cfg(workflow=str(scr).replace("\\", "/")), TODAY, str(GUARD))
check("stall records a script fingerprint", bool((W.load_state("t-loop").get("pending_resume") or {}).get("script_sha")))
scr.write_text("export const meta = { name: 'e', description: 'e' }\nreturn { ok: 2 }\n", encoding="utf-8")
W.drive = fake()
W.tick(cfg(workflow=str(scr).replace("\\", "/")), TODAY, str(GUARD))
check("edited script -> fresh start, not a resume", fake.calls[-1]["resume"] is None)
W.find_run_id = real_find

# 10. {today+N} rendering
check("args render {today+56}", W.fill({"h": "{today+56}", "t": "{today}"}, "2026-11-21") == {"h": "2027-01-16", "t": "2026-11-21"})

print(f"\n{len(fails)} failed" if fails else "\nall passed")
sys.exit(1 if fails else 0)
