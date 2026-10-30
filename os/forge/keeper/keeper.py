"""keeper -- keep the interactive Claude seats and tabs alive.

Kenneth, 2026-10-27: "keep the threads, powershells, seats all active and make sure they don't die."

The daemons (voice, TTS, cockpit, MCP, events, watchers) already have bin/jarvis-watchdog.ps1.
Nothing supervised the interactive sessions: the OS seats (TORQUE, PRISM, ...) and the plain
JARVIS tabs. Three things killed them, all observed on 2026-10-26:
  - sleep: on battery the box sleeps after 180 s idle (AC is "never"), which drops every seat's
    connections;
  - RAM: ANVIL died at 14:40 mid-render on a box with ~1 GB free;
  - reboot: 23:04, which took every seat down at once.

    pyw -3 os/forge/keeper/keeper.py tick          # one supervision pass (scheduled task, every 2 min)
    py  -3 os/forge/keeper/keeper.py status        # what is kept, alive, dead, held
    py  -3 os/forge/keeper/keeper.py release TORQUE   # stop keeping a seat (codename or session id)
    py  -3 os/forge/keeper/keeper.py hold          # the stay-awake holder (the tick starts it)

What a tick does:
  1. Discovers every live interactive session. An OS seat is `claude --agent X ... --name X`
     (the same marker fleet.open_sessions uses), keyed by codename. A plain tab is an interactive
     `cli` session in ~/.claude/sessions/<pid>.json, keyed by session id. Headless runs (-p,
     sdk-cli) are never touched.
  2. Revives what died, one decision per entry:
       - closed tab (its shell is gone, the terminal is still up): Kenneth closed it, so it is dropped;
       - crash (the shell survived the claude process), reboot, or the whole terminal died: revive;
       - an OS seat launched straight into a tab has no shell, so a crash and a close look the
         same. It is revived (Kenneth's instruction is "don't let them die"), and from then on
         it runs inside a shell, so the next close is honoured.
     OS seats reopen FRESH with their last routed brief from route.log.jsonl, and are told to
     continue from their own status files. That is the path that worked on 10-26 at 14:48.
     They cannot resume: a seat opened from inside Claude writes no transcript (see memory
     project_os_routing). Plain tabs resume with `claude --resume <id>`, with no prompt, because
     a positional prompt on resume never landed on 10-18.
  3. Ensures the stay-awake holder is running while any claude process is alive.

One reopen per thread: handoff.py (same folder) also reopens dead threads, with `claude --resume`. A thread
whose handoff relay is alive, or that handoff reopened in the last REVIVE_GRACE_MIN, is left to handoff
(handoff_owner). Without that, both fire on one crash and two tabs write one transcript (10-28).

Guards (fail closed, never forced):
  - RAM: a revive needs the shared floor free (bin/agents/ram-floor.json, 1500 MB: a seat takes
    ~1.4 GB while it starts); otherwise it waits for the next tick. Was 550 until 10-27. At most
    MAX_REVIVES_PER_TICK revives per tick so the box can settle between launches.
  - Crash loop: BREAKER_N revives inside BREAKER_WINDOW_MIN marks the entry HELD and writes
    one line to inbox.md. A held entry is never revived until `release` + reopen by hand.
  - Battery: the holder lets the box sleep below BATTERY_FLOOR % on battery. Sleeping beats
    dying at 0 % with unsaved state.
  - It never kills anything, never edits a seat's walls, never sends anything. Revives open
    tabs in the 'jarvis' Windows Terminal window, as route.py does.

Log: runtime/keeper.log (state changes only). State: runtime/keeper-state.json.
"""
import base64
import ctypes
import datetime as dt
import json
import shutil
import subprocess
import sys
import time
from ctypes import wintypes
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
RUNTIME = REPO / "runtime"
STATE = RUNTIME / "keeper-state.json"
LOG = RUNTIME / "keeper.log"
ROUTE_LOG = REPO / "bin" / "agents" / "route.log.jsonl"
INBOX = REPO / "inbox.md"
HANDOFF = RUNTIME / "handoff"   # handoff.py's relay flags (relay-<sid8>.json) and last-open stamp
SESSIONS = Path.home() / ".claude" / "sessions"
PROJECTS = Path.home() / ".claude" / "projects"
WINDOW = "jarvis"

REVIVE_MB = 1500           # fallback only; the live number is bin/agents/ram-floor.json (see revive_mb)
RAM_FLOOR_FILE = REPO / "bin" / "agents" / "ram-floor.json"
MAX_REVIVES_PER_TICK = 2
REVIVE_GRACE_MIN = 6       # a revive that has not shown up as a live process after this is retried
BREAKER_N = 3
BREAKER_WINDOW_MIN = 60
BATTERY_FLOOR = 20
HOLD_POLL_S = 60
STALE_TICK_MIN = 10        # the tick runs every 2 min; older than this = the task is not running

CODENAMES = {"torque": "auctus", "prism": "altego", "outcry": "career", "anvil": "forge", "ballast": "self"}

NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)
DETACH = dict(stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
              creationflags=getattr(subprocess, "DETACHED_PROCESS", 0)
              | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0), close_fds=True)


# --- small helpers ---------------------------------------------------------------------------

def now() -> dt.datetime:
    return dt.datetime.now().replace(microsecond=0)


def iso(t: dt.datetime) -> str:
    return t.isoformat(timespec="seconds")


def parse(s: str | None) -> dt.datetime | None:
    try:
        return dt.datetime.fromisoformat(s) if s else None
    except ValueError:
        return None


def log(msg: str) -> None:
    RUNTIME.mkdir(exist_ok=True)
    try:
        if LOG.exists() and LOG.stat().st_size > 512 * 1024:
            LOG.replace(LOG.with_suffix(".log.1"))
    except OSError:
        pass
    with open(LOG, "a", encoding="utf-8") as fh:
        fh.write("%s %s\n" % (iso(now()), msg))


def load_state() -> dict:
    try:
        d = json.loads(STATE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        d = {}
    d.setdefault("kept", {})
    d.setdefault("history", {})
    d.setdefault("released", [])
    return d


SAVE_RETRIES = 8  # ~0.2 s apart. 2026-10-30 13:53: one ERROR tick, [WinError 5] on the swap


def save_state(d: dict) -> None:
    """Write-then-swap. The swap gets retried, not given up on the first PermissionError: the
    state file is git-tracked, so the auto-commit hook (or Defender) can hold it open for the
    instant of the rename. A swap lost on a REVIVE tick drops the new pid, and the next tick
    would revive the same thread a second time."""
    RUNTIME.mkdir(exist_ok=True)
    tmp = STATE.with_suffix(".tmp")
    tmp.write_text(json.dumps(d, indent=1), encoding="utf-8")
    for attempt in range(SAVE_RETRIES):
        try:
            tmp.replace(STATE)
            return
        except PermissionError:
            if attempt == SAVE_RETRIES - 1:
                raise
            time.sleep(0.2)


def single_instance(name: str) -> object | None:
    """A named mutex, so a manual run never lands on top of a scheduled tick."""
    k32 = ctypes.WinDLL("kernel32", use_last_error=True)
    k32.CreateMutexW.restype = wintypes.HANDLE
    h = k32.CreateMutexW(None, False, "Local\\jarvis-keeper-" + name)
    if ctypes.get_last_error() == 183:  # ERROR_ALREADY_EXISTS
        return None
    return h


# The process table comes straight from Win32 (toolhelp snapshot, GetProcessTimes, and the command line
# from ntdll), not from `powershell Get-CimInstance Win32_Process`. On 10-29 at ~350 MB free / 92 % commit
# that CIM round trip ran past its 60 s timeout on the very first scheduled tick, so every tick under
# memory pressure, the moment seats die, ended in ERROR having seen nothing.

class _PE32(ctypes.Structure):
    _fields_ = [("dwSize", wintypes.DWORD), ("cntUsage", wintypes.DWORD), ("th32ProcessID", wintypes.DWORD),
                ("th32DefaultHeapID", ctypes.c_size_t), ("th32ModuleID", wintypes.DWORD),
                ("cntThreads", wintypes.DWORD), ("th32ParentProcessID", wintypes.DWORD),
                ("pcPriClassBase", ctypes.c_long), ("dwFlags", wintypes.DWORD),
                ("szExeFile", ctypes.c_wchar * 260)]


class _USTR(ctypes.Structure):
    _fields_ = [("Length", wintypes.USHORT), ("MaximumLength", wintypes.USHORT), ("Buffer", ctypes.c_void_p)]


_K32 = ctypes.WinDLL("kernel32", use_last_error=True)
_K32.CreateToolhelp32Snapshot.restype = wintypes.HANDLE
_K32.CreateToolhelp32Snapshot.argtypes = [wintypes.DWORD, wintypes.DWORD]
_K32.OpenProcess.restype = wintypes.HANDLE
_K32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
_K32.CloseHandle.argtypes = [wintypes.HANDLE]
_NT = ctypes.WinDLL("ntdll")
_NT.NtQueryInformationProcess.restype = ctypes.c_long
_NT.NtQueryInformationProcess.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.ULONG,
                                          ctypes.POINTER(wintypes.ULONG)]
_QUERY_LIMITED = 0x1000
_PROCESS_COMMAND_LINE = 60      # ProcessCommandLineInformation, Windows 8.1+
_CMD_FOR = ("claude.exe", "node.exe")   # is_claude() is the only reader of `cmd`


def _snapshot() -> dict[int, tuple[int, str]]:
    snap = _K32.CreateToolhelp32Snapshot(0x2, 0)          # TH32CS_SNAPPROCESS
    if not snap or snap == wintypes.HANDLE(-1).value:
        raise OSError("CreateToolhelp32Snapshot failed (%d)" % ctypes.get_last_error())
    try:
        e = _PE32()
        e.dwSize = ctypes.sizeof(_PE32)
        out, ok = {}, _K32.Process32FirstW(snap, ctypes.byref(e))
        while ok:
            out[int(e.th32ProcessID)] = (int(e.th32ParentProcessID), e.szExeFile)
            ok = _K32.Process32NextW(snap, ctypes.byref(e))
    finally:
        _K32.CloseHandle(snap)
    return out


def _start_and_cmd(pid: int, want_cmd: bool) -> tuple[str, str | None]:
    """('YYYY-MM-DDTHH:MM:SS' local, the same string Win32_Process.CreationDate.ToString('s') gave, or '';
    the command line or None). Processes this user cannot open come back ('', None)."""
    h = _K32.OpenProcess(_QUERY_LIMITED, False, pid)
    if not h:
        return "", None
    try:
        c, x, k, u = wintypes.FILETIME(), wintypes.FILETIME(), wintypes.FILETIME(), wintypes.FILETIME()
        start = ""
        if _K32.GetProcessTimes(h, ctypes.byref(c), ctypes.byref(x), ctypes.byref(k), ctypes.byref(u)):
            t = filetime_local((c.dwHighDateTime << 32) | c.dwLowDateTime)
            start = t.isoformat(timespec="seconds") if t else ""
        cmd = None
        if want_cmd:
            size = wintypes.ULONG(0)
            _NT.NtQueryInformationProcess(h, _PROCESS_COMMAND_LINE, None, 0, ctypes.byref(size))
            if size.value:
                buf = ctypes.create_string_buffer(size.value)
                if _NT.NtQueryInformationProcess(h, _PROCESS_COMMAND_LINE, buf, size.value, ctypes.byref(size)) == 0:
                    us = _USTR.from_buffer(buf)
                    cmd = ctypes.wstring_at(us.Buffer, us.Length // 2) if us.Buffer and us.Length else ""
        return start, cmd
    finally:
        _K32.CloseHandle(h)


def processes() -> dict[int, dict]:
    """pid -> {pid, ppid, name, cmd, start}. Raises rather than return a partial table: an empty or
    broken table makes every kept entry look dead, and the tick would revive all of them."""
    snap = _snapshot()
    me = snap.get(ctypes.windll.kernel32.GetCurrentProcessId())
    if not me:
        raise OSError("process snapshot does not contain this process; refusing to decide on it")
    out = {}
    for pid, (ppid, name) in snap.items():
        start, cmd = _start_and_cmd(pid, name.lower() in _CMD_FOR) if pid else ("", None)
        out[pid] = {"pid": pid, "ppid": ppid, "name": name, "cmd": cmd, "start": start}
    return out


def boot_time() -> dt.datetime | None:
    """Now minus GetTickCount64. Same answer as LastBootUpTime without a CIM round trip."""
    try:
        _K32.GetTickCount64.restype = ctypes.c_ulonglong
        up = dt.timedelta(milliseconds=_K32.GetTickCount64())
        return (dt.datetime.now() - up).replace(microsecond=0)
    except Exception:  # noqa: BLE001
        return None


class MEMSTAT(ctypes.Structure):
    _fields_ = [("dwLength", wintypes.DWORD), ("dwMemoryLoad", wintypes.DWORD),
                ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]


def free_mb() -> int:
    m = MEMSTAT()
    m.dwLength = ctypes.sizeof(MEMSTAT)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    return int(m.ullAvailPhys // (1024 * 1024))


def revive_mb() -> int:
    """The free RAM a revive needs: the same floor the Agent|Workflow hook, _runner.ps1 and route.py
    enforce. Reviving a seat under it is what feeds the low-memory reaper the keeper exists to undo."""
    try:
        v = json.loads(RAM_FLOOR_FILE.read_text(encoding="utf-8")).get("floor_mb")
        return v if isinstance(v, int) and v >= 0 else REVIVE_MB
    except (OSError, ValueError):
        return REVIVE_MB


class POWERSTAT(ctypes.Structure):
    _fields_ = [("ACLineStatus", ctypes.c_byte), ("BatteryFlag", ctypes.c_byte),
                ("BatteryLifePercent", ctypes.c_byte), ("SystemStatusFlag", ctypes.c_byte),
                ("BatteryLifeTime", wintypes.DWORD), ("BatteryFullLifeTime", wintypes.DWORD)]


def power_ok() -> bool:
    """False only when on battery and below the floor."""
    p = POWERSTAT()
    if not ctypes.windll.kernel32.GetSystemPowerStatus(ctypes.byref(p)):
        return True
    on_battery = p.ACLineStatus == 0
    pct = p.BatteryLifePercent & 0xFF
    return not (on_battery and pct != 255 and pct < BATTERY_FLOOR)


# --- discovery -------------------------------------------------------------------------------

def _argv(cmd: str) -> list[str]:
    return [a.strip('"') for a in (cmd or "").split()]


def is_claude(p: dict) -> bool:
    return (p.get("name") or "").lower() in ("claude.exe", "node.exe") and "claude" in (p.get("cmd") or "").lower()


def seat_of(p: dict) -> str | None:
    a = _argv(p.get("cmd"))
    if "-p" in a or "--print" in a:
        return None
    if "--agent" in a and "--name" in a:
        i = a.index("--agent")
        return a[i + 1].lower() if i + 1 < len(a) else None
    return None


def session_files() -> dict[int, dict]:
    out = {}
    for f in SESSIONS.glob("*.json"):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
            out[int(d["pid"])] = d
        except (OSError, ValueError, KeyError, TypeError):
            continue
    return out


def transcript(sid: str) -> Path | None:
    for f in PROJECTS.glob("*/%s.jsonl" % sid):
        return f
    return None


def discover(procs: dict[int, dict]) -> dict[str, dict]:
    sess = session_files()
    live = {}
    for pid, p in procs.items():
        if not is_claude(p):
            continue
        a = _argv(p.get("cmd"))
        if "-p" in a or "--print" in a:
            continue
        seat = seat_of(p)
        parent = procs.get(int(p.get("ppid") or 0))
        shell = parent if parent and (parent.get("name") or "").lower() in ("powershell.exe", "pwsh.exe", "cmd.exe") else None
        base = {"pid": pid, "start": p.get("start"), "shellPid": shell["pid"] if shell else None,
                "shellStart": shell.get("start") if shell else None}
        if seat:
            name = (_arg_after(a, "--name") or seat).upper()
            # sessionId only when Claude wrote a sessions file: a seat opened from inside another Claude
            # session has none. Kept so a handoff relay armed in a top-level seat is seen (handoff_owner).
            live[name] = dict(base, type="seat", agent=seat, os=CODENAMES.get(seat),
                              settings=_arg_after(a, "--settings"), remote="--remote-control" in a,
                              sessionId=(sess.get(pid) or {}).get("sessionId"))
            continue
        s = sess.get(pid)
        if seat is None and s and s.get("kind") == "interactive" and s.get("entrypoint") == "cli" and s.get("sessionId"):
            live[s["sessionId"]] = dict(base, type="tab", sessionId=s["sessionId"], cwd=s.get("cwd") or str(REPO),
                                        name=s.get("name") or "")
    return live


def _arg_after(a: list[str], flag: str) -> str | None:
    if flag in a:
        i = a.index(flag)
        return a[i + 1] if i + 1 < len(a) else None
    return None


def alive(entry: dict, procs: dict[int, dict], key: str) -> bool:
    p = procs.get(int(entry.get("pid") or 0))
    return bool(p and p.get("start") == entry.get("start"))


def shell_alive(entry: dict, procs: dict[int, dict]) -> bool:
    sp = entry.get("shellPid")
    p = procs.get(int(sp or 0))
    return bool(p and p.get("start") == entry.get("shellStart"))


# --- handoff: one reopen per thread ------------------------------------------------------------

RELAY_STARTING_S = 120     # a flag with no relayPid yet: arm() wrote it, the relay has not started


def filetime_local(ft) -> dt.datetime | None:
    """handoff.py records process starts as Windows FILETIME ints (100 ns since 1601 UTC); the process
    table here has local wall-clock ISO seconds. Same instant, two encodings."""
    try:
        u = dt.datetime(1601, 1, 1, tzinfo=dt.timezone.utc) + dt.timedelta(microseconds=int(ft) // 10)
    except (TypeError, ValueError, OverflowError):
        return None
    return u.astimezone().replace(tzinfo=None)


def same_process(procs: dict[int, dict], pid, filetime) -> bool:
    """pid is running AND is the process that was recorded (Windows recycles pids). No recorded start
    trusts the pid, the same rule as handoff.alive."""
    p = procs.get(int(pid or 0))
    if not p:
        return False
    if filetime in (None, ""):
        return True
    a, b = parse(p.get("start")), filetime_local(filetime)
    return bool(a and b and abs((a - b).total_seconds()) <= 2)


def handoff_owner(sid: str | None, procs: dict[int, dict], t: dt.datetime) -> str | None:
    """Why handoff.py owns this thread's reopen, or None. handoff arms a relay as relay-<sid8>.json and
    reopens with `claude --resume SID`; a keeper revive of the same sid on the same crash puts two tabs on
    one transcript. Handoff wins: its brief is fresher, and Kenneth asked for it by name.
      - a relay flag for this sid whose relay process is alive (crash lifeboat, `open self`, `open --wait`);
      - a flag arm() just wrote, before the relay has stamped its own pid;
      - handoff opened this sid within REVIVE_GRACE_MIN: the relay deletes its flag the moment it launches,
        and the resumed claude takes seconds to register, so without this a tick in between revives it again.
    """
    if not sid:
        return None
    try:
        d = json.loads((HANDOFF / ("relay-%s.json" % sid[:8])).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        d = None
    if isinstance(d, dict) and d.get("sid", sid) == sid:
        if d.get("relayPid"):
            if same_process(procs, d["relayPid"], d.get("relayStart")):
                return "handoff relay pid %s is armed on it" % d["relayPid"]
        else:
            armed = parse(d.get("armedAt"))
            if armed and (t - armed).total_seconds() < RELAY_STARTING_S:
                return "handoff relay is starting (armed %s)" % armed.strftime("%H:%M:%S")
    last = HANDOFF / "last-open"
    try:
        if last.read_text(encoding="utf-8").strip() == sid:
            opened = dt.datetime.fromtimestamp(last.stat().st_mtime).replace(microsecond=0)
            if (t - opened).total_seconds() < REVIVE_GRACE_MIN * 60:
                return "handoff reopened it at %s" % opened.strftime("%H:%M:%S")
    except OSError:
        pass
    return None


# --- revive ----------------------------------------------------------------------------------

def last_brief(codename: str) -> dict | None:
    hit = None
    try:
        for line in ROUTE_LOG.read_text(encoding="utf-8").splitlines():
            try:
                e = json.loads(line)
            except ValueError:
                continue
            if (e.get("seat") or "").upper() == codename and e.get("result") == "opened":
                hit = e
    except OSError:
        return None
    return hit


def seat_prompt(codename: str, oid: str, died: str) -> str:
    b = last_brief(codename)
    brief = ("Your last routed brief was %s." % b["brief"]) if b else "No routed brief is on record."
    p = ("Your seat died around %s and was reopened by the seat keeper (os/forge/keeper) on Kenneth's "
         "standing instruction of 2026-10-27 to keep the seats alive. %s Read os/%s/MEMORY.md, any status or "
         "resume file you wrote in your own OS folder today, and that brief, then continue from where the work "
         "stands. Do not redo finished work. Your hard rules still hold (draft-only, nothing sends). One subagent "
         "at a time, and no video renders while free RAM is under 1 GB." % (died, brief, oid))
    return p.replace(";", ",").replace('"', "'")


def _ps_quote(s: str) -> str:
    return "'" + s.replace("'", "''") + "'"


def open_tab(title: str, cwd: str, argv: list[str]) -> None:
    """Open a tab that runs claude INSIDE a shell, so a later crash (shell survives) can be told
    apart from Kenneth closing the tab (shell gone). EncodedCommand keeps quoting and wt's ';'
    tab separator out of the picture."""
    claude = shutil.which("claude") or "claude"
    script = "& %s %s" % (_ps_quote(claude), " ".join(_ps_quote(x) for x in argv))
    enc = base64.b64encode(script.encode("utf-16-le")).decode("ascii")
    shell = ["powershell.exe", "-NoLogo", "-NoExit", "-EncodedCommand", enc]
    wt = shutil.which("wt")
    if wt:
        subprocess.Popen([wt, "-w", WINDOW, "new-tab", "--title", title, "-d", cwd] + shell, **DETACH)
    else:
        subprocess.Popen(["cmd", "/c", "start", title, "/D", cwd] + shell, **DETACH)


def revive(key: str, e: dict, died: str) -> str | None:
    """Returns None on launch, or the reason it could not."""
    if e["type"] == "seat":
        argv = ["--agent", e["agent"]]
        wall = e.get("settings") or (str(REPO / "os" / e["os"] / "walls.settings.json") if e.get("os") else None)
        if wall:
            if not Path(wall).exists():
                return "walls file missing: %s" % wall
            argv += ["--settings", wall]
        argv += ["--name", key]
        if e.get("remote"):
            argv += ["--remote-control", key]
        if e.get("os"):
            # An OS seat reopens with its brief. A /fleet agent seat opened bare, so it reopens bare.
            argv.append(seat_prompt(key, e["os"], died))
        open_tab(key, str(REPO), argv)
        return None
    sid = e["sessionId"]
    if not transcript(sid):
        return "no transcript for %s, nothing to resume" % sid
    open_tab(e.get("name") or "jarvis", e.get("cwd") or str(REPO), ["--resume", sid])
    return None


# --- commands --------------------------------------------------------------------------------

def tick() -> int:
    if single_instance("tick") is None:
        return 0
    st = load_state()
    procs = processes()
    live = discover(procs)
    t = now()
    boot = boot_time()
    wt_up = any((p.get("name") or "").lower() == "windowsterminal.exe" for p in procs.values())

    # 1. track everything alive
    for key, info in live.items():
        if key in st["released"]:
            continue
        prev = st["kept"].get(key)
        if prev is None or prev.get("state") != "alive" or prev.get("pid") != info["pid"]:
            log("TRACK %s %s pid=%s" % (info["type"], key, info["pid"]) if not prev or prev.get("state") != "reviving"
                else "BACK %s pid=%s" % (key, info["pid"]))
        st["kept"][key] = dict(info, state="alive", lastSeen=iso(t))

    # 2. decide on everything that is not alive
    revived = 0
    for key, e in list(st["kept"].items()):
        if key in live:
            continue
        if key in st["released"]:
            del st["kept"][key]
            continue
        if e.get("state") == "held":
            continue
        owner = handoff_owner(e.get("sessionId"), procs, t)
        if owner:
            if e.get("handoff") != owner:
                log("HANDOFF %s: %s, so the relay reopens it, not the keeper" % (key, owner))
            e["handoff"] = owner
            continue
        e.pop("handoff", None)
        if e.get("state") == "reviving":
            since = parse(e.get("revivedAt"))
            if since and (t - since).total_seconds() < REVIVE_GRACE_MIN * 60:
                continue
            log("SLOW %s did not come back within %d min, retrying" % (key, REVIVE_GRACE_MIN))
        else:
            last = parse(e.get("lastSeen"))
            rebooted = bool(boot and last and last < boot)
            if e["type"] == "tab" and not rebooted and wt_up and not shell_alive(e, procs):
                log("CLOSED %s (tab closed, not a crash) - dropped" % key)
                del st["kept"][key]
                continue
            e["diedAround"] = e.get("lastSeen") or iso(t)
            e["cause"] = "reboot" if rebooted else ("terminal-down" if not wt_up else "exited")

        hist = [h for h in st["history"].get(key, [])
                if (parse(h) or t) > t - dt.timedelta(minutes=BREAKER_WINDOW_MIN)]
        if len(hist) >= BREAKER_N:
            e["state"] = "held"
            msg = ("keeper HELD %s: revived %d times in %d min and it keeps dying. Look at its tab, then "
                   "`py -3 os/forge/keeper/keeper.py release %s` and reopen by hand." % (key, len(hist), BREAKER_WINDOW_MIN, key))
            log("HELD " + msg)
            _inbox(msg)
            continue
        if revived >= MAX_REVIVES_PER_TICK:
            continue
        fm = free_mb()
        need = revive_mb()
        if fm < need:
            if e.get("ramWait") != fm // 200:
                log("RAM-WAIT %s: %d MB free, need %d" % (key, fm, need))
            e["ramWait"] = fm // 200
            continue
        died = (parse(e.get("diedAround")) or t).strftime("%H:%M")
        why = revive(key, e, died)
        if why:
            log("SKIP %s: %s - dropped" % (key, why))
            del st["kept"][key]
            continue
        revived += 1
        hist.append(iso(t))
        st["history"][key] = hist
        e.update(state="reviving", revivedAt=iso(t))
        e.pop("ramWait", None)
        log("REVIVE %s %s (%s, died ~%s, %d MB free)" % (e["type"], key, e.get("cause"), died, fm))
        if revived < MAX_REVIVES_PER_TICK:
            time.sleep(20)

    st["lastTick"] = iso(t)
    save_state(st)

    # 3. stay awake while anything claude is running
    if any(is_claude(p) for p in procs.values()) and power_ok():
        ensure_holder()
    return 0


def ensure_holder() -> None:
    probe = single_instance("hold")
    if probe is None:
        return  # holder already running
    ctypes.windll.kernel32.CloseHandle(probe)
    # This interpreter's own pythonw, not the WindowsApps `pyw` alias (40 s to start under pressure, 10-29).
    w = Path(sys.executable).with_name("pythonw.exe")
    pyw = shutil.which("pyw")
    exe = [str(w)] if w.exists() else ([pyw, "-3"] if pyw else [sys.executable])
    subprocess.Popen(exe + [str(Path(__file__).resolve()), "hold"], cwd=str(REPO), **DETACH)


def hold() -> int:
    """Keep the system (not the display) awake while any claude process runs and power is ok.
    ES_CONTINUOUS lasts until this thread resets it or exits, so exiting releases it."""
    if single_instance("hold") is None:
        return 0
    ES_CONTINUOUS, ES_SYSTEM_REQUIRED = 0x80000000, 0x00000001
    k32 = ctypes.windll.kernel32
    holding = False
    try:
        while True:
            r = subprocess.run(["tasklist", "/FI", "IMAGENAME eq claude.exe", "/NH", "/FO", "CSV"],
                               capture_output=True, text=True, creationflags=NO_WINDOW)
            want = "claude.exe" in r.stdout.lower() and power_ok()
            if want and not holding:
                k32.SetThreadExecutionState(ES_CONTINUOUS | ES_SYSTEM_REQUIRED)
                holding = True
                log("AWAKE hold on")
            if not want:
                break
            time.sleep(HOLD_POLL_S)
    finally:
        k32.SetThreadExecutionState(ES_CONTINUOUS)
        if holding:
            log("AWAKE hold released (%s)" % ("battery under %d%%" % BATTERY_FLOOR if not power_ok() else "no claude running"))
    return 0


def _inbox(line: str) -> None:
    try:
        with open(INBOX, "a", encoding="utf-8") as fh:
            fh.write("\n- [%s] %s\n" % (now().strftime("%Y-%m-%d %H:%M"), line))
    except OSError:
        pass


def shown_state(e: dict, is_alive: bool) -> str:
    """What `status` prints. Liveness is checked against the live process table, never echoed from
    state: the state file says `alive` for whatever the LAST tick saw, so with no tick running every
    dead PID used to print `alive` (10-27: 8/8 tracked PIDs gone, status said alive for all 8)."""
    if is_alive:
        return "alive"
    s = e.get("state") or "?"
    return "DEAD" if s == "alive" else s


def tick_warning(st: dict, t: dt.datetime) -> str | None:
    last = parse(st.get("lastTick"))
    if last and (t - last).total_seconds() <= STALE_TICK_MIN * 60:
        return None
    when = "never recorded" if not last else "%d min ago" % ((t - last).total_seconds() // 60)
    return ("WARNING: last tick %s. The tick task is not running, so nothing is being revived "
            "(install: os/forge/keeper/install.ps1)." % when)


def status() -> int:
    st = load_state()
    procs = processes()
    print("free RAM %d MB | power %s | holder %s" % (
        free_mb(), "ok" if power_ok() else "LOW BATTERY",
        "running" if single_instance("hold") is None else "not running"))
    if not st["kept"]:
        print("nothing kept yet (the first tick tracks whatever is open)")
    warn = tick_warning(st, now())
    if warn:
        print(warn)
    for key, e in sorted(st["kept"].items(), key=lambda kv: (kv[1]["type"], kv[0])):
        state = shown_state(e, alive(e, procs, key))
        n = len(st["history"].get(key, []))
        label = key if e["type"] == "seat" else "%s (%s)" % (e.get("name") or "tab", key[:8])
        print("  %-5s %-28s %-9s pid=%-6s revives=%d%s" % (e["type"], label, state, e.get("pid"), n,
                                                           "  cause=" + e["cause"] if e.get("cause") and state != "alive" else ""))
    if st["released"]:
        print("released (not kept): " + ", ".join(st["released"]))
    return 0


def release(key: str) -> int:
    st = load_state()
    k = key.upper() if key.lower() in CODENAMES else next((x for x in st["kept"] if x.startswith(key)), key)
    if k not in st["released"]:
        st["released"].append(k)
    st["kept"].pop(k, None)
    st["history"].pop(k, None)
    save_state(st)
    log("RELEASE %s (by hand)" % k)
    print("Released %s. The keeper won't revive it. `keep %s` to undo." % (k, k))
    return 0


def keep(key: str) -> int:
    st = load_state()
    k = key.upper() if key.lower() in CODENAMES else key
    st["released"] = [x for x in st["released"] if x != k and not x.startswith(key)]
    if k in st["kept"] and st["kept"][k].get("state") == "held":
        st["kept"][k]["state"] = "exited"
        st["history"].pop(k, None)
    save_state(st)
    log("KEEP %s (by hand)" % k)
    print("Keeping %s again. It is tracked from the next tick it is seen alive." % k)
    return 0


def main() -> int:
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    try:
        if cmd == "tick":
            return tick()
        if cmd == "hold":
            return hold()
        if cmd == "status":
            return status()
        if cmd in ("release", "keep") and len(sys.argv) > 2:
            return (release if cmd == "release" else keep)(sys.argv[2])
    except Exception as ex:  # noqa: BLE001 -- a scheduled tick must log, not vanish
        log("ERROR %s: %s" % (cmd, ex))
        raise
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
