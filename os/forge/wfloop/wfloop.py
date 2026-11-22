"""wfloop: self-healing supervisor for scheduled Workflow scripts. Class C (no model in this file).

One loop = one Workflow script plus a *.wfloop.json config in its owning OS folder (os/<id>/loops/).
The scheduled task fires every hour inside a window on its cadence days; each fire is one TICK:

  1. skip    already succeeded inside min_interval_days, HELD, not approved, or interactive-only
  2. guard   RAM floor (bin/agents/ram-floor.json) and a RAM-sized max_parallel, power, lock, daily attempt
             cap, weekly dollar budget. A guard miss is a WAIT: exit 75, no attempt counted, the next fire retries
  3. dry run every agent stubbed with schema-shaped fake data (mockrun.mjs, $0). A crash, an `undefined` or
             `[object Object]` prompt, or interpolation in meta HOLDS the loop before a cent is spent
  4. run     headless `claude -p` calls the Workflow tool, with a bounded background wait sized to the loop
             (never 0: that trades the 600 s kill for an unbounded hang) and a hard process-tree watchdog
  5. verify  the driver's result file says completed, and every declared output was written today, non-empty,
             with no stub smells. packets-finish also checks each targeted role file got reviewed: <today>
  6. heal    stall / timeout / budget stop with a known run id -> next fire RESUMES that run in the same session
             (finished agents come back from cache); bad output -> one fresh retry; attempts used up -> fail day;
             a script bug or N fail days running -> HOLD plus one inbox.md line. `release <id>` clears a hold.

Ledger: runtime/wfloop/ledger.jsonl, plus one `lane=wfloop` row per paid run in runtime/agent-usage.log
(lane rows sit outside the $30/day shared pool by design, see bin/agents/_runner.ps1).

  py -3 -I os/forge/wfloop/wfloop.py tick <config> --today YYYY-MM-DD [--guard-args FILE] [--dry-run]
  py -3 -I os/forge/wfloop/wfloop.py status
  py -3 -I os/forge/wfloop/wfloop.py release <id>
  py -3 -I os/forge/wfloop/wfloop.py targets --today YYYY-MM-DD
  py -3 -I os/forge/wfloop/wfloop.py smoke --today YYYY-MM-DD --guard-args FILE
  py -3 -I os/forge/wfloop/wfloop.py approve <id|all> [--weekly-usd N] [--run-usd ID=N ...]   (Kenneth's word only)
"""
import ctypes
import datetime as dt
import glob
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
RUNTIME = REPO / "runtime" / "wfloop"
LEDGER = RUNTIME / "ledger.jsonl"
USAGE_LOG = REPO / "runtime" / "agent-usage.log"
INBOX = REPO / "inbox.md"
GLOBAL = HERE / "wfloop.json"
MOCK = HERE / "mockrun.mjs"
SMOKE_JS = HERE / "smoke.js"
EXIT_WAIT = 75  # EX_TEMPFAIL: the next hourly fire tries again; no attempt counted


# ---------- small helpers ----------
def now():
    return dt.datetime.now()


def stamp():
    return now().strftime("%Y-%m-%d %H:%M")


def load_json(p, default=None):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8-sig"))
    except Exception:
        return default


def save_json(p, obj):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, indent=2), encoding="utf-8")
    os.replace(tmp, p)


def append_line(p, line):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "a", encoding="utf-8") as f:
        f.write(line.rstrip("\n") + "\n")


def day(s):
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", str(s or ""))
    return dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else None


def fill(obj, today):
    """Render {today} and {today+N} in strings, recursively."""
    t = day(today)

    def one(s):
        def rep(m):
            n = int(m.group(1) or 0)
            return (t + dt.timedelta(days=n)).isoformat()
        return re.sub(r"\{today(?:\+(\d+))?\}", rep, s)

    if isinstance(obj, str):
        return one(obj)
    if isinstance(obj, list):
        return [fill(x, today) for x in obj]
    if isinstance(obj, dict):
        return {k: fill(v, today) for k, v in obj.items()}
    return obj


# ---------- machine state (ctypes, no psutil) ----------
class MEMSTAT(ctypes.Structure):
    _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]


def memory():
    m = MEMSTAT()
    m.dwLength = ctypes.sizeof(MEMSTAT)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    free_mb = m.ullAvailPhys // (1024 * 1024)
    commit = 100.0 * (1 - m.ullAvailPageFile / m.ullTotalPageFile) if m.ullTotalPageFile else 0.0
    return int(free_mb), round(commit, 1)


class POWER(ctypes.Structure):
    _fields_ = [("ACLineStatus", ctypes.c_ubyte), ("BatteryFlag", ctypes.c_ubyte),
                ("BatteryLifePercent", ctypes.c_ubyte), ("SystemStatusFlag", ctypes.c_ubyte),
                ("BatteryLifeTime", ctypes.c_ulong), ("BatteryFullLifeTime", ctypes.c_ulong)]


def power():
    p = POWER()
    ctypes.windll.kernel32.GetSystemPowerStatus(ctypes.byref(p))
    pct = None if p.BatteryLifePercent == 255 else int(p.BatteryLifePercent)
    return p.ACLineStatus == 1, pct


def pid_alive(pid):
    try:
        h = ctypes.windll.kernel32.OpenProcess(0x1000, False, int(pid))  # PROCESS_QUERY_LIMITED_INFORMATION
        if not h:
            return False
        code = ctypes.c_ulong()
        ctypes.windll.kernel32.GetExitCodeProcess(h, ctypes.byref(code))
        ctypes.windll.kernel32.CloseHandle(h)
        return code.value == 259  # STILL_ACTIVE
    except Exception:
        return False


def keep_awake(on):
    # ES_CONTINUOUS | ES_SYSTEM_REQUIRED while a run is live: on battery the box sleeps at 180 s idle (keeper 10-27)
    try:
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000000 | (0x00000001 if on else 0))
    except Exception:
        pass


# ---------- config, state, ledger ----------
def gconf():
    g = load_json(GLOBAL, {}) or {}
    floor = (load_json(REPO / "bin" / "agents" / "ram-floor.json", {}) or {}).get("floor_mb", 1500)
    g.setdefault("ram_floor_mb", floor)
    g.setdefault("ram_tiers", [[2500, 1], [4000, 2], [999999, 3]])
    g.setdefault("battery_min_pct", 40)
    g.setdefault("max_attempts_per_day", 2)
    g.setdefault("hold_after_fail_days", 3)
    g.setdefault("driver_model", "claude-sonnet-5")
    g.setdefault("driver_max_turns", 14)
    return g


def state_path(lid):
    return RUNTIME / lid / "state.json"


def load_state(lid):
    s = load_json(state_path(lid), {}) or {}
    s.setdefault("held", False)
    s.setdefault("fail_days", [])
    s.setdefault("attempts", {})
    return s


def ledger(lid, event, **kw):
    append_line(LEDGER, json.dumps({"ts": now().isoformat(timespec="seconds"), "id": lid, "event": event, **kw}))


def week_spend():
    cut = now() - dt.timedelta(days=7)
    total = 0.0
    if LEDGER.exists():
        for line in LEDGER.read_text(encoding="utf-8").splitlines():
            try:
                r = json.loads(line)
            except Exception:
                continue
            if r.get("cost_usd") and dt.datetime.fromisoformat(r["ts"]) >= cut:
                total += float(r["cost_usd"])
    return round(total, 2)


def hold(lid, st, reason):
    st["held"] = True
    st["held_reason"] = reason
    st["held_at"] = stamp()
    save_json(state_path(lid), st)
    ledger(lid, "held", reason=reason)
    append_line(INBOX, f"[{stamp()}] wfloop {lid} HELD: {reason}. Fix it, then: py -3 -I os/forge/wfloop/wfloop.py release {lid}")


# ---------- the packets-finish target list (read from role-file frontmatter) ----------
def frontmatter(path):
    try:
        txt = Path(path).read_text(encoding="utf-8", errors="replace")
    except Exception:
        return {}
    if not txt.startswith("---"):
        return {}
    end = txt.find("\n---", 3)
    fm = {}
    cur = None
    for line in txt[3:end].splitlines():
        m = re.match(r"^([a-z_]+):\s*(.*)$", line)
        if m:
            cur = m.group(1)
            fm[cur] = m.group(2).split(" #")[0].strip().strip('"').strip("'")
            continue
        li = re.match(r"^\s+-\s+(.*)$", line)  # YAML list item (source_urls etc.) -> fm["<key>[]"]
        if li and cur:
            fm.setdefault(cur + "[]", []).append(li.group(1).strip().strip('"').strip("'"))
    return fm


def recent_verified(today, days, near_days=14):
    """Role files first-party verified within `days` that do not close within `near_days`: the sweeps carry these
    from their role files instead of re-verifying them on Opus (Kenneth 2026-11-21: "yes")."""
    t = day(today)
    out = []
    for f in sorted(glob.glob(str(REPO / "areas" / "career" / "roles" / "*.md"))):
        fm = frontmatter(f)
        if fm.get("status") not in ("open", "watch"):
            continue
        lv = day(fm.get("last_verified"))
        if not lv or lv > t or (t - lv).days > days:
            continue
        closes = day(fm.get("closes"))
        if closes and (closes - t).days <= near_days:
            continue
        urls = [u for u in [fm.get("apply_url", "")] + fm.get("source_urls[]", []) if u.startswith("http")]
        out.append({"slug": Path(f).stem, "employer": fm.get("employer", ""), "program": fm.get("program") or fm.get("role", ""),
                    "urls": urls, "last_verified": lv.isoformat()})
    return out


def packet_targets(today, cfg):
    t = day(today)
    horizon = t + dt.timedelta(days=int(cfg.get("horizon_days", 60)))
    excl = [re.compile(x) for x in cfg.get("exclude", [])]
    min_score = int(cfg.get("min_score_build", 75))
    review, build = [], []
    for f in sorted(glob.glob(str(REPO / "areas" / "career" / "roles" / "*.md"))):
        slug = Path(f).stem
        if any(x.search(slug) for x in excl):
            continue
        fm = frontmatter(f)
        if fm.get("status") != "open" or fm.get("gate") in ("ask", "kill"):
            continue
        closes = day(fm.get("closes"))
        if closes and (closes < t or closes > horizon):
            continue
        key = (closes or horizon + dt.timedelta(days=1)).isoformat()
        if fm.get("packet") == "drafted" and not fm.get("reviewed"):
            review.append((key, slug))
        elif fm.get("packet") == "none":
            sc = re.search(r"\d+", fm.get("score", ""))
            if sc and int(sc.group()) >= min_score:
                build.append((key, -int(sc.group()), slug))
    review = [s for _, s in sorted(review)][: int(cfg.get("max_review", 9))]
    build = [s for _, _, s in sorted(build)][: int(cfg.get("max_build", 4))]
    return review, build


# ---------- dry run, driver, verify ----------
def script_sha(path):
    import hashlib
    try:
        return hashlib.sha1(Path(path).read_bytes()).hexdigest()[:12]
    except Exception:
        return None


def node():
    return shutil.which("node") or "node"


def claude_bin():
    return shutil.which("claude") or str(Path.home() / ".local" / "bin" / "claude.exe")


def mock(script, args):
    try:
        p = subprocess.run([node(), str(MOCK), str(script), json.dumps(args)], cwd=REPO, capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=120)
    except Exception as e:
        return False, f"dry run could not start: {e}"
    out = (p.stdout or "") + (p.stderr or "")
    bad = [ln.strip() for ln in out.splitlines() if re.match(r"\s*(RUNTIME ERROR|PROMPT SMELL|NON-STRING PROMPT|WARN: interpolation)", ln)]
    if bad or "agents:" not in out:
        return False, "; ".join(bad)[:400] or out.strip()[-400:]
    return True, re.search(r"agents: (\d+)", out).group(0)


def drive(lid, cfg, g, args, today, guard, result_path, resume=None):
    script = (REPO / cfg["workflow"]).resolve()
    call = {"scriptPath": str(script).replace("\\", "/"), "args": args}
    if resume:
        call["resumeFromRunId"] = resume["run_id"]
    prompt = (
        f"This is a scheduled JARVIS automation, loop {lid}, approved by Kenneth ({cfg.get('approval_ref', 'os/forge/wfloop/APPROVAL.md')}). "
        "Your only job is to run one workflow and report its outcome.\n"
        f"1. Call the Workflow tool once with exactly: {json.dumps(call)}\n"
        "2. It runs in the background. Do not end your turn until its completion notification arrives. Call no other tool while "
        "you wait and never do the workflow's work yourself.\n"
        f"3. When the notification arrives, write one JSON object to {str(result_path).replace(chr(92), '/')} with keys run_id, "
        "status (completed | failed | refused), error (empty string if none) and summary (the first 600 characters of the "
        "workflow result). Then stop.\n"
        "If the Workflow call is refused (the RAM guard, for example), write the file with status refused and the refusal text "
        "as error, and stop. Never retry, never edit the script, never send, post, submit or register anything."
    )
    cmd = [claude_bin(), "-p", "--output-format", "json", "--model", cfg.get("driver_model", g["driver_model"]),
           "--max-turns", str(g["driver_max_turns"]), "--dangerously-skip-permissions"]
    if cfg.get("max_budget_usd"):
        cmd += ["--max-budget-usd", str(cfg["max_budget_usd"])]
    cmd += guard
    if resume:
        cmd += ["--resume", resume["session_id"]]
    env = dict(os.environ)
    env.pop("CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", None)  # a Workflow IS background work
    wall = int(cfg.get("wall_clock_min", 60))
    env["CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS"] = str(wall * 60 * 1000)  # bounded, never 0
    keep_awake(True)
    try:
        proc = subprocess.Popen(cmd, cwd=REPO, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                text=True, encoding="utf-8", errors="replace", env=env)
        try:
            out, err = proc.communicate(prompt, timeout=(wall + 10) * 60)
            timed_out = False
        except subprocess.TimeoutExpired:
            subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True)
            out, err = proc.communicate()
            timed_out = True
    finally:
        keep_awake(False)
    meta = {}
    try:
        meta = json.loads((out or "").strip().splitlines()[-1])
    except Exception:
        pass
    return {"timed_out": timed_out, "rc": proc.returncode, "session_id": meta.get("session_id"),
            "cost_usd": meta.get("total_cost_usd"), "is_error": meta.get("is_error"),
            "subtype": meta.get("subtype"), "stderr": (err or "")[-400:]}


def find_run_id(session_id):
    if not session_id:
        return None
    dirs = glob.glob(str(Path.home() / ".claude" / "projects" / "*" / session_id / "subagents" / "workflows" / "wf_*"))
    return Path(max(dirs, key=os.path.getmtime)).name if dirs else None


def verify(cfg, today, result_path, targets=None):
    res = load_json(result_path)
    if not res:
        return False, "no_result", "driver wrote no result file"
    if res.get("status") == "refused":
        return False, "refused", res.get("error", "")[:300]
    if res.get("status") != "completed" or res.get("error"):
        return False, "failed", (res.get("error") or res.get("status") or "")[:300]
    t = day(today)
    for o in fill(cfg.get("outputs", []), today):
        p = REPO / o["path"]
        if not p.exists():
            return False, "bad_output", f"missing {o['path']}"
        if dt.date.fromtimestamp(p.stat().st_mtime) != t:
            return False, "bad_output", f"{o['path']} not written today"
        txt = p.read_text(encoding="utf-8", errors="replace")
        if len(txt.encode("utf-8")) < int(o.get("min_bytes", 400)):
            return False, "bad_output", f"{o['path']} under {o.get('min_bytes', 400)} bytes"
        if o.get("must_contain") and o["must_contain"] not in txt:
            return False, "bad_output", f"{o['path']} lacks {o['must_contain']!r}"
        if re.search(r"\[object Object\]|\$\{[a-zA-Z]", txt):
            return False, "bad_output", f"{o['path']} carries a stub smell"
    if targets:
        miss = [s for s in targets if frontmatter(REPO / "areas" / "career" / "roles" / f"{s}.md").get("reviewed") != today
                and s not in (res.get("summary") or "")]
        if len(miss) > len(targets) // 2:
            return False, "bad_output", f"{len(miss)} of {len(targets)} role files not reviewed today"
    return True, "ok", res.get("summary", "")[:200]


# ---------- the tick ----------
def tick(cfg_path, today, guard_file=None, dry=False):
    cfg = load_json(cfg_path)
    if not cfg:
        print(f"wfloop: cannot read {cfg_path}")
        return 2
    g = gconf()
    lid = cfg["id"]
    st = load_state(lid)
    t = day(today)
    say = lambda m: print(f"wfloop {lid}: {m}")

    if cfg.get("interactive_only"):
        say("interactive only (no headless LinkedIn); never scheduled")
        return 0
    if not dry and not (cfg.get("approved_by_kenneth") and g.get("approved_by_kenneth")):
        say("not approved by Kenneth; nothing runs (see os/forge/wfloop/APPROVAL.md)")
        return 0
    if st["held"]:
        say(f"HELD since {st.get('held_at')}: {st.get('held_reason')}")
        return 0
    last = day(st.get("last_ok"))
    if last and (t - last).days < int(cfg.get("min_interval_days", 1)):
        say(f"fresh: last success {last}, interval {cfg.get('min_interval_days', 1)} day(s)")
        return 0
    used = int(st["attempts"].get(today, 0))
    if used >= g["max_attempts_per_day"] and not dry:
        say(f"attempts used today ({used}); next cadence day retries")
        return 0

    free, commit = memory()
    if free < g["ram_floor_mb"]:
        ledger(lid, "wait", reason="ram", free_mb=free, commit=commit)
        say(f"wait: {free} MB free < floor {g['ram_floor_mb']}")
        return EXIT_WAIT
    maxp = next(p for lim, p in g["ram_tiers"] if free < lim)
    ac, pct = power()
    if not ac and pct is not None and pct < g["battery_min_pct"]:
        ledger(lid, "wait", reason="battery", pct=pct)
        say(f"wait: on battery at {pct}%")
        return EXIT_WAIT
    lock = RUNTIME / lid / "lock.json"
    lk = load_json(lock)
    if lk and pid_alive(lk.get("pid", 0)):
        say(f"busy: pid {lk['pid']} since {lk.get('at')}")
        return EXIT_WAIT
    if g.get("weekly_budget_usd") and not dry:
        spent = week_spend()
        if spent + float(cfg.get("max_budget_usd") or 0) > float(g["weekly_budget_usd"]):
            ledger(lid, "wait", reason="weekly_budget", spent=spent)
            say(f"weekly budget: ${spent} spent of ${g['weekly_budget_usd']}")
            return 0

    args = fill(cfg.get("args", {}), today)
    args["max_parallel"] = min(int(args.get("max_parallel", 3)), maxp)
    targets = None
    if cfg.get("recent_days"):
        args["recent_days"] = int(cfg["recent_days"])
        args["recent"] = recent_verified(today, args["recent_days"])
    if cfg.get("args_from") == "packets_targets":
        review, build = packet_targets(today, cfg)
        notes = cfg.get("build_notes", {})
        args["review"] = review
        args["build"] = [{"slug": s, "note": notes.get(s, "")} for s in build]
        targets = review + build
        if not targets:
            ledger(lid, "skip", reason="nothing owed")
            st["last_ok"] = today
            save_json(state_path(lid), st)
            say("nothing owed: no drafted-unreviewed or owed packets in the window")
            return 0

    ok, why = mock(REPO / cfg["workflow"], args)
    if not ok:
        if dry:
            say(f"DRY RUN FAILED: {why}")
            return 1
        hold(lid, st, f"dry run failed before any spend: {why}")
        return 1
    if dry:
        say(f"dry run ok ({why}); free {free} MB, commit {commit}%, max_parallel {args['max_parallel']}; args {json.dumps(args)[:300]}")
        return 0

    guard = load_json(guard_file, []) if guard_file else []
    if "--settings" not in guard:
        say("refusing an unguarded run (no --settings from run-wfloop.ps1)")
        return 2
    resume = st.get("pending_resume") if (st.get("pending_resume") or {}).get("date") == today else None
    sha = script_sha(REPO / cfg["workflow"])
    if resume and resume.get("script_sha") != sha:
        # the cache replays only up to the first changed call; after a script edit a "resume" is a fresh run
        # dragging the old session's context, so start clean (11-21: jobs after the haiku revert)
        ledger(lid, "resume_dropped", reason="script changed since the failed run")
        say("script changed since the failed run; starting fresh instead of resuming")
        resume = None
    result_path = RUNTIME / lid / f"{today}-result.json"
    if result_path.exists():
        result_path.unlink()
    save_json(lock, {"pid": os.getpid(), "at": stamp()})
    st["attempts"][today] = used + 1
    save_json(state_path(lid), st)
    ledger(lid, "start", resume=bool(resume), max_parallel=args["max_parallel"], free_mb=free)
    try:
        d = drive(lid, cfg, g, args, today, guard, result_path, resume)
    finally:
        try:
            lock.unlink()
        except Exception:
            pass
    good, cls, detail = verify(cfg, today, result_path, targets)
    session_cost = d.get("cost_usd")
    cost = session_cost
    if resume and session_cost is not None:
        # a resumed session reports its CUMULATIVE cost (11-21: torque logged $8.48 = $4.47 + $4.01); ledger only the delta
        prev = 0.0
        if LEDGER.exists():
            for line in LEDGER.read_text(encoding="utf-8").splitlines():
                try:
                    r = json.loads(line)
                except Exception:
                    continue
                if r.get("event") == "end" and r.get("session_id") == resume["session_id"]:
                    prev = float(r.get("cost_session") or r.get("cost_usd") or 0)
        cost = max(0.0, float(session_cost) - prev)
    cap = float(cfg.get("max_budget_usd") or 0)
    if not good and cap and cost and float(cost) >= 0.95 * cap:
        # 11-21: torque-funding-apply died at $4.47 against a $4 cap and logged only "no result file"
        cls, detail = "budget_stop", f"hit the ${cap:g} per-run cap at ${float(cost):.2f}; raise max_budget_usd in {cfg_path} and the next fire resumes from cache"
        append_line(INBOX, f"[{stamp()}] wfloop {lid}: per-run cap ${cap:g} hit at ${float(cost):.2f} (run stopped mid-way). Raise max_budget_usd in {cfg_path}; finished agents resume from cache the same day.")
    append_line(USAGE_LOG, f"{now().strftime('%Y-%m-%dT%H:%M:%S')} agent=wfloop-{lid} lane=wfloop status={'ok' if good else 'error'} "
                           f"reason={cls} cost_usd={float(cost or 0):.4f}")
    ledger(lid, "end", ok=good, cls=cls, detail=detail, cost_usd=cost, cost_session=session_cost, session_id=d.get("session_id"),
           timed_out=d["timed_out"], subtype=d.get("subtype"))
    st = load_state(lid)
    if good:
        st.update(last_ok=today, fail_days=[], pending_resume=None)
        save_json(state_path(lid), st)
        say(f"ok: {detail}")
        return 0
    if cls == "refused":  # the RAM guard inside the session: a wait, not a failure
        st["attempts"][today] = used
        save_json(state_path(lid), st)
        say(f"wait: refused inside the run ({detail})")
        return EXIT_WAIT
    run_id = (load_json(result_path) or {}).get("run_id") or find_run_id(d.get("session_id"))
    if cls in ("no_result", "failed", "budget_stop") and run_id and d.get("session_id"):
        st["pending_resume"] = {"session_id": d["session_id"], "run_id": run_id, "date": today, "script_sha": sha}
        say(f"failed ({cls}: {detail}); next fire resumes {run_id} from its cache")
    else:
        st["pending_resume"] = None  # a completed run with bad output replays the same output on resume
        say(f"failed ({cls}: {detail}); next fire starts fresh")
    if st["attempts"].get(today, 0) >= g["max_attempts_per_day"]:
        if today not in st["fail_days"]:
            st["fail_days"].append(today)
        st["fail_days"] = st["fail_days"][-10:]
        if len(st["fail_days"]) >= g["hold_after_fail_days"]:
            save_json(state_path(lid), st)
            hold(lid, st, f"{len(st['fail_days'])} failed days running; last: {cls}: {detail}")
            return 1
    save_json(state_path(lid), st)
    return 1


def configs():
    return sorted(glob.glob(str(REPO / "os" / "*" / "loops" / "*.wfloop.json")))


def main(argv):
    import argparse
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("tick"); a.add_argument("config"); a.add_argument("--today", required=True)
    a.add_argument("--guard-args"); a.add_argument("--dry-run", action="store_true")
    sub.add_parser("status")
    r = sub.add_parser("release"); r.add_argument("id")
    t = sub.add_parser("targets"); t.add_argument("--today", required=True)
    s = sub.add_parser("smoke"); s.add_argument("--today", required=True); s.add_argument("--guard-args", required=True)
    ap_ = sub.add_parser("approve"); ap_.add_argument("ids", nargs="+"); ap_.add_argument("--weekly-usd", type=float)
    ap_.add_argument("--run-usd", nargs="*", default=[])
    o = ap.parse_args(argv)

    if o.cmd == "tick":
        return tick(o.config, o.today, o.guard_args, o.dry_run)
    if o.cmd == "status":
        g = gconf()
        free, commit = memory()
        print(f"approved globally: {bool(g.get('approved_by_kenneth'))}; weekly budget: {g.get('weekly_budget_usd')}; "
              f"spent 7d: ${week_spend()}; free {free} MB, commit {commit}%")
        for c in configs():
            cfg = load_json(c) or {}
            st = load_state(cfg.get("id", "?"))
            flag = "HELD" if st["held"] else ("interactive" if cfg.get("interactive_only") else
                                              ("approved" if cfg.get("approved_by_kenneth") else "staged"))
            print(f"  {cfg.get('id', '?'):28} {flag:11} last_ok={st.get('last_ok')} fail_days={len(st['fail_days'])} "
                  f"cap=${cfg.get('max_budget_usd')} {st.get('held_reason', '')}")
        return 0
    if o.cmd == "release":
        st = load_state(o.id)
        st.update(held=False, held_reason=None, fail_days=[], pending_resume=None)
        save_json(state_path(o.id), st)
        ledger(o.id, "released")
        print(f"wfloop {o.id}: released")
        return 0
    if o.cmd == "targets":
        cfg = next((load_json(c) for c in configs() if (load_json(c) or {}).get("args_from") == "packets_targets"), {}) or {}
        review, build = packet_targets(o.today, cfg)
        print(json.dumps({"review": review, "build": build}, indent=2))
        return 0
    if o.cmd == "smoke":
        g = gconf()
        guard = load_json(o.guard_args, [])
        cfg = {"workflow": str(SMOKE_JS.relative_to(REPO)), "wall_clock_min": 8, "max_budget_usd": 1}
        rp = RUNTIME / "smoke" / f"{o.today}-result.json"
        if rp.exists():
            rp.unlink()
        d = drive("smoke", cfg, g, {"today": o.today}, o.today, guard, rp)
        res = load_json(rp) or {}
        ok = res.get("status") == "completed" and "smoke-ok" in (res.get("summary") or "")
        save_json(RUNTIME / "smoke.json", {"date": o.today, "ok": ok, "result": res, "driver": d})
        print(f"wfloop smoke: {'PASS' if ok else 'FAIL'} {json.dumps(res)[:300]} cost=${d.get('cost_usd')}")
        return 0 if ok else 1
    if o.cmd == "approve":
        g = load_json(GLOBAL, {})
        if o.weekly_usd:
            g["weekly_budget_usd"] = o.weekly_usd
        caps = dict(x.split("=", 1) for x in o.run_usd)
        hit = []
        for c in configs():
            cfg = load_json(c)
            if cfg.get("interactive_only"):
                continue
            if "all" in o.ids or cfg["id"] in o.ids:
                if cfg["id"] in caps:
                    cfg["max_budget_usd"] = float(caps[cfg["id"]])
                if not cfg.get("max_budget_usd"):
                    print(f"  {cfg['id']}: no per-run cap set; pass --run-usd {cfg['id']}=N")
                    continue
                cfg["approved_by_kenneth"] = True
                cfg["approved_at"] = stamp()
                save_json(c, cfg)
                hit.append(cfg["id"])
        if hit and g.get("weekly_budget_usd"):
            g["approved_by_kenneth"] = True
            g["approved_at"] = stamp()
        save_json(GLOBAL, g)
        print(f"approved: {', '.join(hit) or 'none'}; weekly budget ${g.get('weekly_budget_usd')}; global {g.get('approved_by_kenneth')}")
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
