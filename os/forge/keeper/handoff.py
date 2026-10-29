"""handoff -- move a Claude thread to a new window before it dies, or bring back one that did.

Kenneth, 2026-10-28: "continue the two powershells that just died with the memory, context etc, add a
skill that allows the chat to continue in another window before the thread crashes on the current shell."

Four of his threads died on 10-28 (17:29 and 19:22). Both times bin/loops/agent-reaper.ps1 killed
interactive sessions older than 4h under commit pressure; the reaper now spares them. A thread can still
die (commit exhaustion, sleep on battery, reboot), and until now a dead one was rebuilt by hand from its
transcript. keeper.py revives crashed tabs too, but only once Kenneth installs its scheduled task.

    py -3 os/forge/keeper/handoff.py list                    # threads active in the last 12h, alive or dead
    py -3 os/forge/keeper/handoff.py brief SID|self [--next "..."]   # write runtime/handoff/<date>-<sid8>.md
    py -3 os/forge/keeper/handoff.py open SID [--fresh]      # a dead thread -> new tab, `claude --resume SID`
    py -3 os/forge/keeper/handoff.py open SID --wait 60      # under the RAM floor: it opens by itself once RAM frees
    py -3 os/forge/keeper/handoff.py open self [--next ...]  # this thread -> new tab the moment Kenneth /exits here
    py -3 os/forge/keeper/handoff.py open self --now         # fork into a new tab now; this window stops working
    py -3 os/forge/keeper/handoff.py arm [SID|self]          # lifeboat: reopen this thread if it crashes
    py -3 os/forge/keeper/handoff.py disarm [SID|self]
    python os/forge/keeper/handoff.py pulse                  # UserPromptSubmit hook: silent unless the box is under pressure

How a thread continues:
  - resume (default): `claude --resume SID`, the whole conversation under the same session id. The tab
    opens idle: a positional prompt on --resume never landed (keeper, 10-18), so Kenneth types "continue".
  - fresh (--fresh): a new session whose first instruction is to read the brief. For a thread so long that
    a resume would land straight in a compaction, or when resume fails.
  - fork (--now, self only): `--resume SID --fork-session` while this one keeps running. Two windows on one
    thread duplicate work (feedback_one_window_per_thread), so the old window stops once the new one is up.

Guards (fail closed, never forced):
  - RAM: opening needs the shared floor free (bin/agents/ram-floor.json, 1500 MB: a session takes ~1.4 GB
    while it starts). `open` exits 4 under it. A relay waits for it, up to RELAY_RAM_WAIT_MIN, then logs and
    writes one inbox.md line instead of opening.
  - Never two writers on one transcript: `open SID` on a session that is still running exits 3.
  - A lifeboat (`arm`) reopens only if the shell around claude survived. Shell gone = Kenneth closed the tab.
    A handoff relay (`open self`) always reopens: Kenneth asked for the move.
  - It never kills anything. `disarm` deletes the relay's flag file and the relay exits on its next poll.
  - The new tab gets the session-scoped CLAUDE_* variables scrubbed, so it starts as a top-level session
    that registers as a peer, not as a child of the session that opened it.

Exit codes follow route.py: 0 done, 2 unknown session, 3 the session is still running, 4 RAM guard.
Briefs, relay flags and the log live in runtime/handoff/ (gitignored: briefs quote the conversation).
"""
from __future__ import annotations

import argparse
import base64
import ctypes
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import time
from ctypes import wintypes
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import keeper  # noqa: E402  shared paths, RAM floor, quoting, detached launch

OUT = keeper.RUNTIME / "handoff"
LOG = OUT / "handoff.log"
LAST_OPEN = OUT / "last-open"
OPEN_SETTLE_S = 120
LIST_HOURS = 12
RELAY_POLL_S = 3
RELAY_RAM_WAIT_MIN = 15
RELAY_MAX_H = 24
ASKS_KEPT = 20
SAID_KEPT = 4
FILES_KEPT = 40
# pulse thresholds. 88 % is the reaper's PressurePct; under 1 GB free is where sessions started dying.
WARN_COMMIT, DANGER_COMMIT, DANGER_MB, BATTERY_WARN = 88, 93, 1000, 25
PULSE_REPEAT_MIN = 60

# Set by Claude Code for its own session and inherited by every tool shell. A tab opened with them
# still set believes it is a child session (and never registers as a peer). User-scope CLAUDE_CODE_*
# settings are left alone, which is why this is a list and not a prefix.
SESSION_ENV = ("CLAUDECODE", "CLAUDE_PID", "CLAUDE_CODE_SESSION_ID", "CLAUDE_CODE_CHILD_SESSION",
               "CLAUDE_CODE_ENTRYPOINT", "CLAUDE_CODE_MESSAGING_SOCKET", "CLAUDE_CODE_MESSAGING_TOKEN",
               "CLAUDE_CODE_SESSION_ATTENDED", "CLAUDE_CODE_SSE_PORT")

CONTINUED = "This session is being continued from a previous conversation"
COMMAND_RE = re.compile(r"<command-name>(/[^<]+)</command-name>(?:.*?<command-args>(.*?)</command-args>)?", re.S)
ARTIFACT_RE = re.compile(r"Published (.+?) at (https://claude\.ai/(?:code/)?artifact/[A-Za-z0-9_-]+)")
SKIP_ROWS = ('{"type":"api-request-blob"', '{"type":"file-history-snapshot"', '{"type":"progress"')


# --- small helpers ---------------------------------------------------------------------------

def log(msg: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    with open(LOG, "a", encoding="utf-8") as fh:
        fh.write("%s %s\n" % (keeper.iso(keeper.now()), msg))


def local(ts: str | None) -> str:
    """Transcript timestamps are UTC ISO; Kenneth reads ET wall clock (lib/day.mjs, 10-21)."""
    if not ts:
        return "?"
    try:
        t = dt.datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone()
        return t.strftime("%m-%d %H:%M")
    except ValueError:
        return ts[:16]


def one_line(s: str, n: int) -> str:
    s = " / ".join(x.strip() for x in s.strip().splitlines() if x.strip())
    return s if len(s) <= n else s[: n - 3] + "..."


def clean_env() -> dict:
    return {k: v for k, v in os.environ.items() if k.upper() not in SESSION_ENV}


# --- processes (ctypes: this runs inside a hook, so no PowerShell round trips) -----------------

_k32 = ctypes.WinDLL("kernel32", use_last_error=True)
_k32.OpenProcess.restype = wintypes.HANDLE
_k32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
_k32.CreateToolhelp32Snapshot.restype = wintypes.HANDLE
_PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
_STILL_ACTIVE = 259
_FILETIME_SLACK = 20_000_000          # 2 s in 100 ns ticks; procStart is the creation FILETIME


def proc_start(pid: int) -> int | None:
    """The process creation time as a FILETIME integer, or None when the pid is not running."""
    h = _k32.OpenProcess(_PROCESS_QUERY_LIMITED_INFORMATION, False, int(pid))
    if not h:
        return None
    try:
        code = wintypes.DWORD()
        if not _k32.GetExitCodeProcess(h, ctypes.byref(code)) or code.value != _STILL_ACTIVE:
            return None
        c, e, k, u = wintypes.FILETIME(), wintypes.FILETIME(), wintypes.FILETIME(), wintypes.FILETIME()
        if not _k32.GetProcessTimes(h, ctypes.byref(c), ctypes.byref(e), ctypes.byref(k), ctypes.byref(u)):
            return None
        return (c.dwHighDateTime << 32) | c.dwLowDateTime
    finally:
        _k32.CloseHandle(h)


def alive(pid, start=None) -> bool:
    """Running AND the same process: Windows recycles pids, so a recorded start time must match."""
    if not pid:
        return False
    s = proc_start(int(pid))
    if s is None:
        return False
    try:
        return start in (None, "") or abs(s - int(start)) <= _FILETIME_SLACK
    except (TypeError, ValueError):
        return True


class _PE32(ctypes.Structure):
    _fields_ = [("dwSize", wintypes.DWORD), ("cntUsage", wintypes.DWORD), ("th32ProcessID", wintypes.DWORD),
                ("th32DefaultHeapID", ctypes.c_size_t), ("th32ModuleID", wintypes.DWORD),
                ("cntThreads", wintypes.DWORD), ("th32ParentProcessID", wintypes.DWORD),
                ("pcPriClassBase", ctypes.c_long), ("dwFlags", wintypes.DWORD),
                ("szExeFile", ctypes.c_wchar * 260)]


def parent(pid: int) -> tuple[int, str] | None:
    """(parent pid, parent exe name) from a toolhelp snapshot."""
    snap = _k32.CreateToolhelp32Snapshot(0x2, 0)
    if not snap or snap == wintypes.HANDLE(-1).value:
        return None
    try:
        e = _PE32()
        e.dwSize = ctypes.sizeof(_PE32)
        table, ok = {}, _k32.Process32FirstW(snap, ctypes.byref(e))
        while ok:
            table[e.th32ProcessID] = (e.th32ParentProcessID, e.szExeFile)
            ok = _k32.Process32NextW(snap, ctypes.byref(e))
    finally:
        _k32.CloseHandle(snap)
    me = table.get(int(pid))
    if not me or me[0] not in table:
        return None
    return me[0], table[me[0]][1]


def commit_pct() -> float:
    m = keeper.MEMSTAT()
    m.dwLength = ctypes.sizeof(keeper.MEMSTAT)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    return round(100.0 * (1 - m.ullAvailPageFile / m.ullTotalPageFile), 1) if m.ullTotalPageFile else -1.0


def battery() -> tuple[bool, int]:
    p = keeper.POWERSTAT()
    if not ctypes.windll.kernel32.GetSystemPowerStatus(ctypes.byref(p)):
        return False, 255
    return p.ACLineStatus == 0, p.BatteryLifePercent & 0xFF


# --- sessions --------------------------------------------------------------------------------

def session_files() -> list[dict]:
    out = []
    for f in keeper.SESSIONS.glob("*.json"):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if isinstance(d, dict) and d.get("sessionId") and d.get("pid"):
            out.append(d)
    return out


def live_sessions() -> dict[str, dict]:
    return {d["sessionId"]: d for d in session_files() if alive(d["pid"], d.get("procStart"))}


def resolve(arg: str | None) -> str:
    if not arg or arg == "self":
        sid = os.environ.get("CLAUDE_CODE_SESSION_ID")
        if not sid:
            raise LookupError("`self` only works from inside a Claude session (CLAUDE_CODE_SESSION_ID unset)")
        return sid
    hits = sorted({p.stem for p in keeper.PROJECTS.glob("*/%s*.jsonl" % arg)})
    if len(hits) != 1:
        raise LookupError("%s matches %d transcripts" % (arg, len(hits)))
    return hits[0]


# --- reading a transcript --------------------------------------------------------------------

def read_thread(path: Path) -> dict:
    t = {"title": None, "custom": None, "cwd": None, "entry": None, "first": None, "last": None, "asks": [],
         "summary": None, "said": [], "files": {}, "artifacts": {}, "pending": {}, "ctx": None, "bg": []}
    names = {}

    def ask(ts, text):
        text = text.strip()
        if text.startswith("<") and not text.startswith("<pasted_content"):
            return                        # task notifications, reminders, command stdout: not Kenneth
        if text and not (t["asks"] and t["asks"][-1][1] == text):
            t["asks"].append((ts, text))

    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if line.startswith(SKIP_ROWS):
                continue
            try:
                r = json.loads(line)
            except ValueError:
                continue
            typ, ts = r.get("type"), r.get("timestamp")
            if typ == "ai-title":
                t["title"] = r.get("aiTitle") or t["title"]
                continue
            if typ == "custom-title":
                t["custom"] = r.get("customTitle") or t["custom"]
                continue
            if typ == "queue-operation" and r.get("operation") == "enqueue" and isinstance(r.get("content"), str):
                ask(ts, r["content"])     # typed mid-turn; may never have been delivered if the thread died
                continue
            if typ not in ("user", "assistant") or r.get("isSidechain") or "message" not in r:
                continue
            t["cwd"] = t["cwd"] or r.get("cwd")
            t["entry"] = t["entry"] or r.get("entrypoint")
            t["first"] = t["first"] or ts
            t["last"] = ts or t["last"]
            m = r["message"]
            content = m.get("content")
            if typ == "user":
                blocks = [{"type": "text", "text": content}] if isinstance(content, str) else (content or [])
                for b in blocks:
                    if not isinstance(b, dict):
                        continue
                    if b.get("type") == "tool_result":
                        tid = b.get("tool_use_id")
                        name = names.get(tid)
                        t["pending"].pop(tid, None)
                        if name == "Artifact":
                            body = b.get("content")
                            if isinstance(body, list):
                                body = " ".join(x.get("text", "") for x in body if isinstance(x, dict))
                            for pth, url in ARTIFACT_RE.findall(str(body or "")):
                                t["artifacts"][url] = (ts, pth)
                        continue
                    if b.get("type") != "text" or r.get("isMeta"):
                        continue
                    text = b.get("text") or ""
                    if r.get("isCompactSummary") or text.startswith(CONTINUED):
                        t["summary"] = (ts, text)
                    elif "<command-name>" in text:
                        c = COMMAND_RE.search(text)
                        if c and c.group(1) not in ("/exit", "/clear", "/compact"):
                            ask(ts, ("%s %s" % (c.group(1), (c.group(2) or "").strip())).strip())
                    elif text.startswith("[Request interrupted"):
                        continue
                    else:
                        ask(ts, text)
            else:
                for b in content or []:
                    if not isinstance(b, dict):
                        continue
                    if b.get("type") == "text" and b.get("text", "").strip():
                        t["said"].append((ts, b["text"]))
                        t["said"] = t["said"][-SAID_KEPT:]
                    elif b.get("type") == "tool_use":
                        inp = b.get("input") or {}
                        names[b.get("id")] = b.get("name")
                        t["pending"][b.get("id")] = (ts, b.get("name"), inp)
                        if b.get("name") in ("Edit", "Write", "NotebookEdit") and inp.get("file_path"):
                            t["files"][inp["file_path"]] = ts
                        if inp.get("run_in_background") and b.get("name") in ("Bash", "PowerShell", "Agent"):
                            t["bg"].append((ts, b.get("name"), inp.get("description") or inp.get("command", "")))
                u = m.get("usage") or {}
                if u:
                    t["ctx"] = sum(int(u.get(k) or 0) for k in
                                   ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
    return t


def _summary_excerpt(text: str) -> str:
    """The head (what was asked) plus the tail sections (what was pending), which is where the
    compaction summary keeps the state a continuation needs."""
    body = text.split("Summary:", 1)[-1].strip()
    # The trailer is an instruction to the compacted model ("continue without asking"). Quoted in a brief
    # it would steer whoever reads it, so it stops here.
    body = body.split("If you need specific details from before compaction", 1)[0].rstrip()
    head = body[:1800]
    cut = min([i for i in (body.find("Pending Tasks"), body.find("Current Work")) if i > 1800] or [-1])
    if cut > 0:
        cut = body.rfind("\n", 0, cut) + 1
    tail = body[cut:cut + 4200] if cut > 0 else ""
    return head + ("\n\n[...]\n\n" + tail if tail else "")


def rel(p: str) -> str:
    try:
        return str(Path(p).resolve().relative_to(keeper.REPO)).replace("\\", "/")
    except (ValueError, OSError):
        return p


def brief_path(sid: str, t: dict) -> Path:
    day = (local(t.get("last")) if t.get("last") else keeper.now().strftime("%m-%d"))[:5]
    year = keeper.now().year
    return OUT / ("%d-%s-%s.md" % (year, day, sid[:8]))


def write_brief(sid: str, path: Path, live: dict | None, nxt: str | None) -> Path:
    t = read_thread(path)
    out = brief_path(sid, t)
    OUT.mkdir(parents=True, exist_ok=True)
    marker = "\n## Next (from the session itself)\n"
    if nxt is None and out.exists():
        prev = out.read_text(encoding="utf-8")
        if marker in prev:
            nxt = prev.split(marker, 1)[1].strip()
    title = t["custom"] or t["title"] or "untitled"
    state = ("running, pid %s (%s)" % (live["pid"], live.get("name") or "")) if live else "not running"
    L = ["# Handoff: %s (%s)" % (title, sid[:8]), "",
         "Written %s by os/forge/keeper/handoff.py from the transcript. Session `%s` is %s." % (
             keeper.now().strftime("%Y-%m-%d %H:%M"), sid, state),
         "Active %s to %s ET. Context at its last turn: ~%sk tokens. Transcript: `%s` (%.1f MB)." % (
             local(t["first"]), local(t["last"]), (t["ctx"] or 0) // 1000, path, path.stat().st_size / 1e6),
         "Scratchpad: `%s`" % (Path(os.environ.get("TEMP", "")) / "claude" / path.parent.name / sid / "scratchpad"),
         "Continue it: `claude --resume %s` (full context), or a fresh session told to read this file." % sid, ""]
    L += ["## What Kenneth asked (verbatim, oldest first, last %d)" % ASKS_KEPT]
    L += ["- %s  %s" % (local(ts), one_line(a, 700)) for ts, a in t["asks"][-ASKS_KEPT:]] or ["- (none recorded)"]
    if t["summary"]:
        L += ["", "## Where it stood at its last compaction (%s)" % local(t["summary"][0]), "",
              _summary_excerpt(t["summary"][1])]
    L += ["", "## The last things it said"]
    L += ["- %s  %s" % (local(ts), one_line(s, 900)) for ts, s in t["said"]] or ["- (nothing)"]
    if t["pending"]:
        L += ["", "## In flight when the transcript stops (tool calls with no result)"]
        L += ["- %s  %s %s" % (local(ts), n, one_line(json.dumps(i, ensure_ascii=False), 400))
              for ts, n, i in t["pending"].values()]
    if t["bg"]:
        L += ["", "## Background work it started (check its output before re-running)"]
        L += ["- %s  %s: %s" % (local(ts), n, one_line(d, 200)) for ts, n, d in t["bg"][-10:]]
    if t["files"]:
        files = sorted(t["files"].items(), key=lambda kv: kv[1] or "")[-FILES_KEPT:]
        L += ["", "## Files it wrote or edited (%d, newest last)" % len(t["files"])]
        L += ["- %s  `%s`" % (local(ts), rel(p)) for p, ts in files]
    if t["artifacts"]:
        L += ["", "## Artifacts it published"]
        L += ["- %s  %s  (`%s`)" % (local(ts), url, rel(p)) for url, (ts, p) in t["artifacts"].items()]
    L += ["", "## Rules for whoever picks this up",
          "- One window per thread: if the old window is still running, it stops; this one owns the thread.",
          "- Don't redo anything above that has a result. Check background output and %TEMP% logs first.",
          "- Kenneth's standing rules still hold: nothing sends, nothing posts, drafts only unless he ratified otherwise."]
    if nxt:
        L += [marker.strip(), "", nxt.strip()]
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    return out


# --- opening a tab ---------------------------------------------------------------------------

def open_tab(title: str, cwd: str, argv: list[str]) -> None:
    """keeper.open_tab, plus the session env scrubbed inside the new shell and in the launcher."""
    claude = shutil.which("claude") or "claude"
    scrub = "foreach ($n in @(%s)) { Remove-Item -Path ('env:' + $n) -ErrorAction SilentlyContinue }" % (
        ",".join(keeper._ps_quote(n) for n in SESSION_ENV))
    script = "%s; & %s %s" % (scrub, keeper._ps_quote(claude), " ".join(keeper._ps_quote(x) for x in argv))
    enc = base64.b64encode(script.encode("utf-16-le")).decode("ascii")
    shell = ["powershell.exe", "-NoLogo", "-NoExit", "-EncodedCommand", enc]
    wt = shutil.which("wt")
    cmd = ([wt, "-w", keeper.WINDOW, "new-tab", "--title", title, "-d", cwd] + shell) if wt else \
        (["cmd", "/c", "start", title, "/D", cwd] + shell)
    subprocess.Popen(cmd, env=clean_env(), **keeper.DETACH)


def fresh_prompt(sid: str, brief: Path) -> str:
    p = ("You are continuing Kenneth's thread %s, which stopped at %s. Read %s first: it has his asks "
         "verbatim, where the work stood, the step in flight, and the files touched. Read the transcript it "
         "names only where the brief is not enough. Then continue the open work. Do not redo anything the brief "
         "shows as finished." % (sid, keeper.now().strftime("%H:%M"), rel(str(brief))))
    return p.replace(";", ",").replace('"', "'")


def ram_ok() -> tuple[bool, int, int]:
    """Free RAM over the floor AND no open in the last OPEN_SETTLE_S: a session that just launched has not
    taken its ~1.4 GB yet, so two queued relays crossing the floor together would both open."""
    free, floor = keeper.free_mb(), keeper.revive_mb()
    try:
        settled = time.time() - LAST_OPEN.stat().st_mtime >= OPEN_SETTLE_S
    except OSError:
        settled = True
    return free >= floor and settled, free, floor


def launch(sid: str, path: Path, mode: str, brief: Path, title: str, cwd: str) -> None:
    argv = {"resume": ["--resume", sid], "fork": ["--resume", sid, "--fork-session"],
            "fresh": [fresh_prompt(sid, brief)]}[mode]
    open_tab(title, cwd, argv)
    LAST_OPEN.write_text(sid, encoding="utf-8")
    log("OPEN %s %s (%s) brief=%s" % (mode, sid, title, rel(str(brief))))


def tab_title(t: dict, sid: str) -> str:
    return one_line(t.get("custom") or t.get("title") or ("thread " + sid[:8]), 32)


# --- relay (handoff after /exit, and the lifeboat) -------------------------------------------

def flag_path(sid: str) -> Path:
    return OUT / ("relay-%s.json" % sid[:8])


def arm(sid: str, live: dict, mode: str, fresh: bool, ram_wait_min: int = RELAY_RAM_WAIT_MIN) -> str:
    f = flag_path(sid)
    if f.exists():
        try:
            cur = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            cur = {}
        if alive(cur.get("relayPid"), cur.get("relayStart")):
            cur.update(mode=mode, fresh=fresh)
            f.write_text(json.dumps(cur, indent=1), encoding="utf-8")
            return "relay already armed (pid %s), mode now %s" % (cur["relayPid"], mode)
    sh = parent(int(live["pid"])) if live.get("pid") else None
    shell_pid = sh[0] if sh and sh[1].lower() in ("powershell.exe", "pwsh.exe", "cmd.exe") else None
    d = {"sid": sid, "pid": live.get("pid"), "procStart": live.get("procStart"), "cwd": live.get("cwd"),
         "shellPid": shell_pid, "shellStart": proc_start(shell_pid) if shell_pid else None,
         "mode": mode, "fresh": fresh, "ramWaitMin": ram_wait_min, "armedAt": keeper.iso(keeper.now())}
    OUT.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(d, indent=1), encoding="utf-8")
    exe = Path(sys.executable)
    pyw = exe.with_name("pythonw.exe") if exe.with_name("pythonw.exe").exists() else exe
    args = [str(pyw), str(Path(__file__).resolve()), "_relay", sid]
    # Leave Claude's job object so the relay outlives the claude it watches. Falls back when the job
    # forbids breakaway; Claude's job sets SILENT_BREAKAWAY_OK and no KILL_ON_JOB_CLOSE (checked 10-28).
    flags = keeper.DETACH["creationflags"]
    rest = {k: v for k, v in keeper.DETACH.items() if k != "creationflags"}
    try:
        subprocess.Popen(args, env=clean_env(), creationflags=flags | 0x01000000, **rest)
    except OSError:
        subprocess.Popen(args, env=clean_env(), creationflags=flags, **rest)
    log("ARM %s %s pid=%s shell=%s" % (mode, sid, live["pid"], shell_pid))
    return "relay armed (%s)" % mode


def relay(sid: str) -> int:
    f = flag_path(sid)
    try:
        d = json.loads(f.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return 0
    d.update(relayPid=os.getpid(), relayStart=proc_start(os.getpid()))
    f.write_text(json.dumps(d, indent=1), encoding="utf-8")
    deadline = time.time() + RELAY_MAX_H * 3600
    while alive(d["pid"], d.get("procStart")):
        time.sleep(RELAY_POLL_S)
        if not f.exists():
            log("DISARMED %s" % sid)
            return 0
        if time.time() > deadline:
            log("EXPIRED %s after %dh" % (sid, RELAY_MAX_H))
            f.unlink(missing_ok=True)
            return 0
        try:
            d.update({k: v for k, v in json.loads(f.read_text(encoding="utf-8")).items() if k in ("mode", "fresh")})
        except (OSError, ValueError):
            pass
    if not f.exists():
        return 0
    if d["mode"] == "crash" and d.get("shellPid") and not alive(d["shellPid"], d.get("shellStart")):
        log("CLOSED %s (tab closed, not a crash) - not reopened" % sid)
        f.unlink(missing_ok=True)
        return 0
    path = keeper.transcript(sid)
    if not path:
        log("SKIP %s: no transcript" % sid)
        f.unlink(missing_ok=True)
        return 0
    brief = write_brief(sid, path, None, None)
    t = read_thread(path)
    wait_min = int(d.get("ramWaitMin") or RELAY_RAM_WAIT_MIN)
    wait_until = time.time() + wait_min * 60
    ok, free, floor = ram_ok()
    while not ok and time.time() < wait_until:
        time.sleep(10)
        if not f.exists():
            log("DISARMED %s while waiting for RAM" % sid)
            return 0
        ok, free, floor = ram_ok()
    if not ok:
        log("GAVE UP %s: %d MB free < %d floor after %d min" % (sid, free, floor, wait_min))
        keeper._inbox("handoff: thread %s (%s) ended but RAM stayed under the floor (%d < %d MB). Reopen with "
                      "`py -3 os/forge/keeper/handoff.py open %s` once RAM frees. Brief: %s" % (
                          sid[:8], tab_title(t, sid), free, floor, sid[:8], rel(str(brief))))
        f.unlink(missing_ok=True)
        return 0
    launch(sid, path, "fresh" if d.get("fresh") else "resume", brief, tab_title(t, sid), d.get("cwd") or str(keeper.REPO))
    f.unlink(missing_ok=True)
    return 0


# --- pulse (UserPromptSubmit hook) -----------------------------------------------------------

def pressure() -> tuple[str | None, str]:
    free, floor, commit = keeper.free_mb(), keeper.revive_mb(), commit_pct()
    on_batt, pct = battery()
    why = "%d MB free (floor %d), commit %.0f%%%s" % (free, floor, commit, (", battery %d%%" % pct) if on_batt else "")
    if free < DANGER_MB or commit >= DANGER_COMMIT:
        return "danger", why
    if free < floor or commit >= WARN_COMMIT or (on_batt and pct < BATTERY_WARN):
        return "warn", why
    return None, why


def pulse() -> int:
    try:
        raw = sys.stdin.read() if not sys.stdin.isatty() else ""
        data = json.loads(raw) if raw.strip() else {}
        sid = data.get("session_id") or os.environ.get("CLAUDE_CODE_SESSION_ID")
        me = next((d for d in session_files() if d.get("sessionId") == sid), None)
        if not sid or not me or me.get("kind") != "interactive":
            return 0                      # headless fleet runs never hear from this
        level, why = pressure()
        stamp = OUT / ("pulse-%s.json" % sid[:8])
        if not level:
            stamp.unlink(missing_ok=True)
            return 0
        prev = {}
        try:
            prev = json.loads(stamp.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            pass
        rank = {"warn": 1, "danger": 2}
        last = keeper.parse(prev.get("at"))
        if rank[level] <= rank.get(prev.get("level"), 0) and last and \
                (keeper.now() - last).total_seconds() < PULSE_REPEAT_MIN * 60:
            return 0
        OUT.mkdir(parents=True, exist_ok=True)
        stamp.write_text(json.dumps({"level": level, "at": keeper.iso(keeper.now())}), encoding="utf-8")
        path = Path(data["transcript_path"]) if data.get("transcript_path") else keeper.transcript(sid)
        brief = write_brief(sid, path, me, None) if path and path.exists() else None
        where = (" Brief refreshed: %s." % rel(str(brief))) if brief else ""
        if level == "danger":
            msg = ("[handoff pulse] DANGER, this thread may be killed: %s.%s Tell Kenneth in one line before the "
                   "next long step and offer the handoff skill: `py -3 os/forge/keeper/handoff.py arm self` "
                   "(lifeboat, reopens this thread if it dies) or `open self` (moves it to a new tab after he types "
                   "/exit here). Finish only the current step; no subagents, workflows or renders until it clears."
                   % (why, where))
        else:
            msg = ("[handoff pulse] The box is under memory pressure: %s.%s Mention it to Kenneth once, in one line; "
                   "the handoff skill can arm a lifeboat (`py -3 os/forge/keeper/handoff.py arm self`). Avoid "
                   "starting new subagents or renders until it clears." % (why, where))
        log("PULSE %s %s %s" % (level, sid[:8], why))
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": msg}}))
    except Exception:  # noqa: BLE001  a hook must never block Kenneth's prompt
        pass
    return 0


# --- commands --------------------------------------------------------------------------------

def cmd_list(a) -> int:
    live = live_sessions()
    cutoff = time.time() - a.hours * 3600
    rows = []
    for p in keeper.PROJECTS.glob("*/*.jsonl"):
        try:
            if p.stat().st_mtime < cutoff:
                continue
        except OSError:
            continue
        rows.append(p)
    rows.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    for p in rows:
        sid = p.stem
        s = live.get(sid)
        if s and s.get("kind") != "interactive":
            continue
        t = read_thread(p)
        if not t["asks"] or t["entry"] != "cli":
            continue                      # sdk-cli transcripts are fleet and app runs, not Kenneth's terminal threads
        relay_on = flag_path(sid).exists()
        print("%-8s %-5s %s  %-34s last ask: %s%s" % (
            sid[:8], "LIVE" if s else "dead", local(t["last"]), tab_title(t, sid)[:34],
            one_line(t["asks"][-1][1], 80), "  [relay armed]" if relay_on else ""))
    return 0


def cmd_brief(a) -> int:
    sid = resolve(a.sid)
    path = keeper.transcript(sid)
    if not path:
        print("no transcript for %s" % sid)
        return 2
    out = write_brief(sid, path, live_sessions().get(sid), a.next)
    print(rel(str(out)))
    return 0


def cmd_open(a) -> int:
    sid = resolve(a.sid)
    path = keeper.transcript(sid)
    if not path:
        print("no transcript for %s" % sid)
        return 2
    live = live_sessions().get(sid)
    me = sid == os.environ.get("CLAUDE_CODE_SESSION_ID")
    brief = write_brief(sid, path, live, a.next)
    t = read_thread(path)
    if live and not me:
        print("%s is still running (pid %s, %s). Open it from inside that window with `open self`, or let it "
              "end first. Brief: %s" % (sid[:8], live["pid"], live.get("name") or "", rel(str(brief))))
        return 3
    if live and me and not a.now:
        msg = arm(sid, live, "always", a.fresh)
        print("%s. Kenneth types /exit in this window; once this claude ends (and %d MB is free) the thread "
              "reopens in a new tab of the '%s' window with %s. Brief: %s" % (
                  msg, keeper.revive_mb(), keeper.WINDOW, "a fresh session reading the brief" if a.fresh
                  else "`claude --resume %s`" % sid[:8], rel(str(brief))))
        return 0
    ok, free, floor = ram_ok()
    if not ok and a.wait and not live:
        # A relay whose claude is already gone skips straight to the RAM wait, then opens or gives up.
        print(arm(sid, {"pid": None, "cwd": t["cwd"]}, "always", a.fresh, a.wait) +
              ": %d MB free < %d floor, so %s opens by itself once RAM frees (waits up to %d min, then one "
              "inbox.md line). Brief: %s" % (free, floor, sid[:8], a.wait, rel(str(brief))))
        return 0
    if not ok:
        print("RAM guard: %d MB free (floor %d MB), or another thread opened under %d s ago. Not opened. Close "
              "something (Chrome tabs, Spotify, Comet) or re-run with --wait N to open it by itself within N "
              "minutes. Brief: %s" % (free, floor, OPEN_SETTLE_S, rel(str(brief))))
        return 4
    mode = "fork" if (live and me) else ("fresh" if a.fresh else "resume")
    launch(sid, path, mode, brief, tab_title(t, sid), (live or {}).get("cwd") or t["cwd"] or str(keeper.REPO))
    print("opened %s in a new tab of the '%s' window (%s). Brief: %s%s" % (
        sid[:8], keeper.WINDOW, mode, rel(str(brief)),
        ". It opens idle: type 'continue' there." if mode != "fresh" else ""))
    return 0


def cmd_arm(a) -> int:
    sid = resolve(a.sid)
    live = live_sessions().get(sid)
    if not live:
        print("%s is not running; use `open %s` to bring it back." % (sid[:8], sid[:8]))
        return 2
    print(arm(sid, live, "crash", a.fresh) + ": if %s dies while its shell is still open, it reopens in a new "
          "tab. Closing the tab does not trigger it." % sid[:8])
    return 0


def cmd_disarm(a) -> int:
    sid = resolve(a.sid)
    f = flag_path(sid)
    if not f.exists():
        print("no relay armed for %s" % sid[:8])
        return 0
    f.unlink()
    log("DISARM %s (by hand)" % sid)
    print("disarmed %s; the relay exits within %d s" % (sid[:8], RELAY_POLL_S))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(prog="handoff.py", description="Continue a Claude thread in another window.")
    sub = ap.add_subparsers(dest="cmd")
    p = sub.add_parser("list")
    p.add_argument("--hours", type=float, default=LIST_HOURS)
    p = sub.add_parser("brief")
    p.add_argument("sid", nargs="?", default="self")
    p.add_argument("--next", default=None, help="what the session was about to do; kept across refreshes")
    p = sub.add_parser("open")
    p.add_argument("sid", nargs="?", default="self")
    p.add_argument("--fresh", action="store_true", help="new session that reads the brief, not --resume")
    p.add_argument("--now", action="store_true", help="self only: fork into a new tab now")
    p.add_argument("--wait", type=int, default=0, metavar="MIN",
                   help="dead thread under the RAM floor: open it by itself once RAM frees, waiting up to MIN minutes")
    p.add_argument("--next", default=None)
    for name in ("arm", "disarm"):
        p = sub.add_parser(name)
        p.add_argument("sid", nargs="?", default="self")
        p.add_argument("--fresh", action="store_true")
    sub.add_parser("pulse")
    p = sub.add_parser("_relay")
    p.add_argument("sid")
    a = ap.parse_args()
    if a.cmd == "pulse":
        return pulse()
    if a.cmd == "_relay":
        return relay(a.sid)
    fn = {"list": cmd_list, "brief": cmd_brief, "open": cmd_open, "arm": cmd_arm, "disarm": cmd_disarm}.get(a.cmd)
    if not fn:
        ap.print_help()
        return 2
    try:
        return fn(a)
    except LookupError as e:
        print(e)
        return 2


if __name__ == "__main__":
    sys.exit(main())
