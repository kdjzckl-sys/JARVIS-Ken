"""RAM floor on agent fan-out. Class C, no model.

Hook mode (default): a PreToolUse hook on Agent|Task|Workflow. It reads the hook JSON on stdin. If
free physical RAM is below the floor in bin/agents/ram-floor.json, it polls for up to `wait_s` seconds,
and if the floor still isn't met it exits 2 with a reason. Claude Code then refuses that ONE launch
and shows the reason to the model. Running agents are never touched.

    py -3 -I bin/agents/ram-floor.py --check     # print free MB vs floor; exit 0 ok / 1 below
    py -3 -I bin/agents/ram-floor.py --report    # summarize runtime/ram-floor.log

Why: on 2026-10-27 a 223-agent /goals workflow launched at ~1 GB free, and the low-memory reaper
killed every interactive seat and tab (os/forge/proposals/2026-10-27-fanout-ram-guard.md).

Fail-open on its OWN faults (bad config, unreadable stdin, a crash): this is a resource guard, not a
security control, and a broken guard must never block every agent launch. Each fault is logged.
Every invocation is logged with session/agent ids, which answers the open question of whether agents
launched inside a running workflow pass through PreToolUse at all.
"""
import ctypes
import datetime as dt
import json
import os
import sys
import time
from ctypes import wintypes
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
# Overrides exist for the end-to-end test only, so it never touches the live floor or writes fake
# REFUSE rows into the log the kill condition is counted from.
CONFIG = Path(os.environ.get("RAM_FLOOR_CONFIG") or HERE / "ram-floor.json")
LOG = Path(os.environ.get("RAM_FLOOR_LOG") or REPO / "runtime" / "ram-floor.log")
TOOLS = {"Agent", "Task", "Workflow"}
DEFAULTS = {"floor_mb": 1500, "wait_s": 45, "poll_s": 5}


class MEMSTAT(ctypes.Structure):
    _fields_ = [("dwLength", wintypes.DWORD), ("dwMemoryLoad", wintypes.DWORD),
                ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]


def free_mb() -> int:
    m = MEMSTAT()
    m.dwLength = ctypes.sizeof(MEMSTAT)
    if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)):
        raise OSError("GlobalMemoryStatusEx failed")
    return int(m.ullAvailPhys // (1024 * 1024))


def config() -> dict:
    c = dict(DEFAULTS)
    try:
        raw = json.loads(CONFIG.read_text(encoding="utf-8"))
        for k in DEFAULTS:
            if isinstance(raw.get(k), int) and raw[k] >= 0:
                c[k] = raw[k]
    except (OSError, ValueError) as e:
        log("FAULT config unreadable, using defaults: %r" % e)
    return c


def log(line: str) -> None:
    try:
        LOG.parent.mkdir(exist_ok=True)
        with LOG.open("a", encoding="utf-8") as f:
            f.write("%s %s\n" % (dt.datetime.now().isoformat(timespec="seconds"), line))
    except OSError:
        pass


def decide(tool: str, cfg: dict, read=None, sleep=None) -> tuple[bool, int, int]:
    """(allowed, free_mb_at_decision, seconds_waited). Pure apart from the injected reader/sleeper.
    Defaults resolve at call time, not definition time, so a patched free_mb is the one used."""
    if tool not in TOOLS:
        return True, -1, 0
    read = read or free_mb
    sleep = sleep or time.sleep
    waited = 0
    fm = read()
    while fm < cfg["floor_mb"] and waited < cfg["wait_s"]:
        step = max(1, min(cfg["poll_s"], cfg["wait_s"] - waited))
        sleep(step)
        waited += step
        fm = read()
    return fm >= cfg["floor_mb"], fm, waited


def refusal(tool: str, fm: int, cfg: dict, waited: int) -> str:
    return ("ram-floor: refused this %s launch. Free RAM is %d MB, below the %d MB floor (waited %ds). "
            "A new agent here risks Claude Code's low-memory reaper killing every open seat and tab "
            "(2026-10-27). Do NOT retry in a loop. Finish with the agents already running, do the work "
            "inline, or tell Kenneth how much is free so he can close an app. Floor: bin/agents/ram-floor.json."
            % (tool, fm, cfg["floor_mb"], waited))


def hook() -> int:
    try:
        data = json.loads(sys.stdin.read() or "{}")
    except ValueError as e:
        log("FAULT bad hook stdin, allowed: %r" % e)
        return 0
    tool = str(data.get("tool_name") or "")
    if tool not in TOOLS:
        return 0
    cfg = config()
    ok, fm, waited = decide(tool, cfg)
    ids = "session=%s agent=%s type=%s" % (str(data.get("session_id") or "-")[:8],
                                          data.get("agent_id") or "-", data.get("agent_type") or "-")
    log("%s tool=%s free=%d floor=%d waited=%d %s" % ("ALLOW" if ok else "REFUSE", tool, fm,
                                                      cfg["floor_mb"], waited, ids))
    if ok:
        return 0
    sys.stderr.write(refusal(tool, fm, cfg, waited))
    return 2


def check() -> int:
    cfg = config()
    fm = free_mb()
    print("free %d MB, floor %d MB: %s" % (fm, cfg["floor_mb"], "ok" if fm >= cfg["floor_mb"] else "BELOW"))
    return 0 if fm >= cfg["floor_mb"] else 1


USAGE_LOG = REPO / "runtime" / "agent-usage.log"


def runner_deferrals(path: Path = USAGE_LOG) -> dict[str, int]:
    """Headless runs _runner.ps1 deferred on the floor, per agent."""
    out: dict[str, int] = {}
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return out
    for ln in lines:
        if "status=deferred" in ln and "reason=ram_floor" in ln:
            a = next((p[6:] for p in ln.split() if p.startswith("agent=")), "?")
            out[a] = out.get(a, 0) + 1
    return out


def report() -> int:
    d = runner_deferrals()
    print("headless runs deferred by _runner.ps1: %d%s" % (
        sum(d.values()), (" (" + ", ".join("%s %d" % kv for kv in sorted(d.items())) + ")") if d else ""))
    if not LOG.exists():
        print("no hook log yet (%s): the settings.json hook is not pasted, or nothing has launched" % LOG)
        return 0
    counts: dict[str, int] = {}
    agents = 0
    for ln in LOG.read_text(encoding="utf-8", errors="replace").splitlines():
        parts = ln.split()
        if len(parts) < 2:
            continue
        counts[parts[1]] = counts.get(parts[1], 0) + 1
        if parts[1] in ("ALLOW", "REFUSE") and "agent=-" not in ln:
            agents += 1
    print(", ".join("%s %d" % kv for kv in sorted(counts.items())) or "empty")
    print("launches made from inside a subagent/workflow agent (agent_id set): %d" % agents)
    return 0


def main() -> int:
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    try:
        if arg == "--check":
            return check()
        if arg == "--report":
            return report()
        return hook()
    except Exception as e:  # noqa: BLE001 -- fail open on our own fault, never block every launch
        log("FAULT %s crashed, allowed: %r" % (arg or "hook", e))
        return 0


if __name__ == "__main__":
    sys.exit(main())
