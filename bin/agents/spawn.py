"""Spawn an agent as its own headless Claude session, so IT can fan out too.

    python bin/agents/spawn.py <agent> <task-file> [--from <parent>] [--timeout 1800] [--dry-run]

Why this exists: Claude Code subagents cannot spawn subagents. An agent running as the
main thread can launch as many subagents as it likes (Agent tool), but those children are
leaves. When a child genuinely needs its own fan-out (depth 2+), it has to be a main-thread
session of its own, and a session costs ~1.4 GB of RAM at start on this box. This is that
door, with the guards route.py already uses:

  - RAM guard     refuses below bin/agents/ram-floor.json (exit 4), never --force
  - slot cap      tiers.json fanout.out_of_process.max_processes live spawns at once (exit 5)
  - depth cap     JARVIS_SPAWN_DEPTH > 2 refuses (exit 6): no recursive spawn storms
  - model         the agent's tier from bin/agents/tiers.json (--model + --effort)
  - tools         the same allowlist + fleet deny the bus claude engine uses; dontAsk
  - guard         bin/loops/guard.ps1 as a PreToolUse hook via --settings, as agent-loop.ps1
                  wires it for loops (ultron RG4-P1-1); no guard.ps1 = no spawn (exit 2)
  - prompt        piped via STDIN (an argv prompt is truncated at 8191 chars on Windows)
  - ledger        one line per run in runtime/spawn/spawn.log.jsonl (agent, parent, model,
                  seconds, cost, result)

Runs in the foreground and prints the child's final answer. It never sends, posts or
deploys anything: the child's own tool walls apply. Class C wrapper, no model of its own.
"""
from __future__ import annotations

import argparse
import ctypes
import datetime as dt
import json
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(HERE))
import fleet  # noqa: E402  (RAM helpers shared with route.py)

SPAWN_DIR = REPO / "runtime" / "spawn"
SLOTS = SPAWN_DIR / "slots"
LEDGER = SPAWN_DIR / "spawn.log.jsonl"
MAX_DEPTH = 2


def _alive(pid: int) -> bool:
    """True if pid is a running process. Never os.kill(pid, 0) on Windows: it terminates."""
    if os.name != "nt":
        try:
            os.kill(pid, 0)
            return True
        except OSError:
            return False
    k32 = ctypes.windll.kernel32
    h = k32.OpenProcess(0x1000, False, pid)  # PROCESS_QUERY_LIMITED_INFORMATION
    if not h:
        return False
    code = ctypes.c_ulong()
    ok = k32.GetExitCodeProcess(h, ctypes.byref(code))
    k32.CloseHandle(h)
    return bool(ok) and code.value == 259  # STILL_ACTIVE


def live_slots() -> list[Path]:
    SLOTS.mkdir(parents=True, exist_ok=True)
    live = []
    for f in SLOTS.glob("*.json"):
        try:
            pid = int(json.loads(f.read_text(encoding="utf-8"))["pid"])
        except Exception:  # noqa: BLE001
            pid = -1
        if pid > 0 and _alive(pid):
            live.append(f)
        else:
            f.unlink(missing_ok=True)
    return live


def tools_for(agent: str) -> tuple[str, list[str]]:
    sys.path.insert(0, str(REPO / "jarvis-voice"))
    try:
        from jarvis_voice.subagent_client import claude_tools_for, fleet_denied_tools
        return claude_tools_for(agent), list(fleet_denied_tools(REPO))
    except Exception:  # noqa: BLE001 - fail closed to read-only + the deny floor
        floor = ["mcp__claude_ai_Higgsfield", "mcp__claude_ai_Base44", "mcp__base44",
                 "mcp__vercel__vercel_promote", "mcp__vercel__vercel_rollback",
                 "mcp__vercel__vercel_redeploy", "mcp__vercel__vercel_set_env"]
        return "Read Grep Glob Bash", floor


GUARD = REPO / "bin" / "loops" / "guard.ps1"
GUARD_MATCHER = "Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell"


def guard_settings_json(denied: list[str]) -> str:
    """ultron RG4-P1-1 (2026-11-18): the PreToolUse guard agent-loop.ps1 wires into every loop
    run, for this seat too (same matcher, same bin/loops/guard.ps1, plus the fleet deny list).
    Passed INLINE to `claude --settings`, so no settings file sits on disk between building it
    and the child reading it. Built here, not imported, so a broken jarvis_voice import still
    gets the guard; jarvis_voice.subagent_client.guard_settings_json builds the identical string
    for the bus claude engine (a test checks they match). Raises if guard.ps1 is missing."""
    if not GUARD.is_file():
        raise FileNotFoundError(f"guard.ps1 not found at {GUARD}")
    gp = GUARD.resolve().as_posix()
    gp = f'"{gp}"' if " " in gp else gp
    return json.dumps({
        "permissions": {"deny": list(denied)},
        "hooks": {"PreToolUse": [{
            "matcher": GUARD_MATCHER,
            "hooks": [{"type": "command",
                       "command": f"powershell -NoProfile -ExecutionPolicy Bypass -File {gp}"}],
        }]},
    }, separators=(",", ":"))


def log(entry: dict) -> None:
    SPAWN_DIR.mkdir(parents=True, exist_ok=True)
    with LEDGER.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry) + "\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("agent")
    ap.add_argument("task", help="repo-relative path to the task file (.md)")
    ap.add_argument("--from", dest="parent", default=os.environ.get("JARVIS_SPAWN_PARENT", "kenneth"))
    ap.add_argument("--timeout", type=int, default=1800)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    cfg = json.loads((HERE / "tiers.json").read_text(encoding="utf-8-sig"))
    if not (fleet.AGENTS_DIR / f"{a.agent}.md").exists() or a.agent not in cfg["agents"]:
        print(f"Unknown agent {a.agent!r} (needs .claude/agents/{a.agent}.md and a tiers.json entry).")
        return 2
    if a.agent in cfg.get("seats", []):
        print(f"{a.agent} is an OS seat. Seats open interactively: python bin/agents/route.py {a.agent} {a.task}")
        return 2
    task = (REPO / a.task).resolve()
    if REPO not in task.parents or not task.is_file():
        print(f"Task file {a.task} is missing or outside the repo.")
        return 2

    depth = int(os.environ.get("JARVIS_SPAWN_DEPTH", "0")) + 1
    if depth > MAX_DEPTH:
        print(f"Depth guard: this would be spawn depth {depth} (max {MAX_DEPTH}). "
              "Do the work here, or fan out in-process with the Agent tool.")
        return 6

    cap = int(cfg["fanout"]["out_of_process"]["max_processes"])
    live = live_slots()
    if len(live) >= cap:
        print(f"Slot cap: {len(live)} spawned sessions already running (max {cap}, tiers.json). "
              "Wait for one to finish, or fan out in-process with the Agent tool.")
        return 5

    fm = fleet.free_mb()
    if fm is not None and fleet.seat_room(fm) < 1:
        cp = fleet.commit_pct()
        print(f"RAM guard: {fm} MB free (needs {fleet.ram_floor_mb()}, bin/agents/ram-floor.json), "
              f"commit {'?' if cp is None else cp}%. Refusing rather than crash the box. "
              "Fan out in-process instead, or close something.")
        log({"ts": dt.datetime.now().isoformat(timespec="seconds"), "agent": a.agent,
             "parent": a.parent, "result": "ram-guard", "free_mb": fm})
        return 4

    tier = cfg["tiers"][cfg["agents"][a.agent]["tier"]]
    allowed, denied = tools_for(a.agent)
    rel = task.relative_to(REPO).as_posix()
    prompt = (f"Spawned by {a.parent} (depth {depth}) via bin/agents/spawn.py. Your task is in {rel}. "
              "Read it and do it. When done, answer with what you produced and where it is.\n\n"
              + task.read_text(encoding="utf-8-sig"))
    try:
        guard = guard_settings_json(denied)
    except FileNotFoundError as exc:
        print(f"refusing an unguarded spawn: {exc}")
        return 2
    cmd = ["claude", "-p", "--agent", a.agent, "--model", tier["model"], "--effort", tier["effort"],
           "--allowedTools", allowed, "--disallowedTools", ",".join(denied),
           "--permission-mode", "dontAsk", "--output-format", "json",
           "--settings", guard]
    if any("dangerously" in c.lower() or "skip-permission" in c.lower() for c in cmd):
        print("refusing to build a permission-skipping command")
        return 2
    if a.dry_run:
        print("would spawn:\n  " + " ".join(c if " " not in c else f'"{c}"' for c in cmd)
              + f"\n  stdin: {len(prompt)} chars from {rel}")
        return 0

    env = dict(os.environ, JARVIS_SPAWN_DEPTH=str(depth), JARVIS_SPAWN_PARENT=a.agent)
    env.pop("CLAUDECODE", None)
    t0 = time.time()
    proc = subprocess.Popen(cmd, cwd=str(REPO), env=env, stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            text=True, encoding="utf-8", errors="replace")
    slot = SLOTS / f"{proc.pid}.json"
    slot.write_text(json.dumps({"pid": proc.pid, "agent": a.agent, "parent": a.parent,
                                "task": rel, "ts": dt.datetime.now().isoformat(timespec="seconds")}),
                    encoding="utf-8")
    entry = {"ts": dt.datetime.now().isoformat(timespec="seconds"), "agent": a.agent, "parent": a.parent,
             "depth": depth, "model": tier["model"], "effort": tier["effort"], "task": rel}
    try:
        out, err = proc.communicate(prompt, timeout=a.timeout)
    except subprocess.TimeoutExpired:
        proc.kill()
        out, err = proc.communicate()
        entry.update(result="timeout", seconds=round(time.time() - t0, 1))
        log(entry)
        print(f"{a.agent} timed out after {a.timeout}s.")
        return 1
    finally:
        slot.unlink(missing_ok=True)

    entry["seconds"] = round(time.time() - t0, 1)
    try:
        res = json.loads(out)
        entry.update(result="error" if res.get("is_error") else "ok",
                     cost_usd=res.get("total_cost_usd"), turns=res.get("num_turns"))
        log(entry)
        print(res.get("result", ""))
        return 1 if res.get("is_error") else 0
    except Exception:  # noqa: BLE001
        entry.update(result="unparsed", exit=proc.returncode, stderr=(err or "")[-400:])
        log(entry)
        print(out or err)
        return proc.returncode or 1


if __name__ == "__main__":
    sys.exit(main())
