"""The warm lane.

Ultron's 2026-10-14 fixes gated the third-party fast lane to an EMPTY chain: no
hosted free provider may receive Class A meeting content. That was correct, and
it sent every question to the deep lane, whose cold `claude -p` start costs
22-67s. Safe, and useless live.

The warm lane keeps the deep lane's provider and auth (Anthropic, the
subscription the CLI is already logged in with: Class A-clean, no exception)
and removes the cold start. ONE `claude -p --input-format stream-json` process
is booted in the background when a meeting is armed and fed one JSON line per
question. Measured on this box, 2026-10-15: boot 5.8s once, first token
1.0-1.1s, full answer 1.3-1.7s.

What it is not allowed to do:
  - Use tools. The CLI gets an EMPTY tool allowlist (`--tools ""`) and an
    empty strict MCP set, and the claim is not trusted: boot refuses to go
    ready unless the CLI's own stream-json `init` event reports zero tools and
    zero MCP servers, and any later `init` showing a tool kills the process
    (Ultron P1-1, 2026-10-15: a name denylist left ~16 harness tools reachable,
    some outbound, and the set changed between CLI updates). Fail closed: the
    HUD says WARM LANE DOWN and fast questions go to the deep lane. It answers
    under FAST_SYSTEM, the same "you cannot look anything up, say 'unverified -
    hit deep'" posture as the fast lane, and Session escalates that line.
  - Leave a copy of the meeting on disk. `--no-session-persistence` stops the
    CLI writing each session to ~/.claude/projects (Ultron P2-1), and
    `--settings {"disableAllHooks": true}` keeps user-scope hooks, which would
    receive the transcript path, out of it (Ultron P3-1).
  - Run inside the repo. It is spawned in a fresh temp dir outside JARVIS, so
    no project CLAUDE.md, settings or hooks load (the auto-commit Stop hook
    would otherwise fire per question). Spawning refuses a dir inside the repo.
  - Outlive the meeting. Disarm, end and exit kill the whole process tree
    (brain._ProcessTree: a job object, taskkill /T fallback).

Lifecycle: start() on arm (never blocks) -> priming question -> ready. One
question at a time. cancel() kills and respawns. A process that dies on its
own is respawned. Every N questions it is recycled, because the session keeps
history and every question re-sends the earlier ones.
"""
from __future__ import annotations

import atexit
import json
import os
import queue
import re
import shutil
import subprocess
import tempfile
import threading
import time
from pathlib import Path
from typing import Callable

from .brain import Answer, _ProcessTree, apply_event, parse_event
from .config import REPO, FastConfig
from .fastbrain import FAST_SYSTEM

OFF, BOOTING, READY, FAILED = "off", "booting", "ready", "failed"

WARM_SYSTEM = FAST_SYSTEM + """

Each message in this conversation is a NEW question from the same live meeting, \
carrying its own transcript snapshot. Earlier messages are stale context: answer \
only the latest one."""

# A belt only. The control is the empty `--tools ""` allowlist plus the init
# assertion (init_is_clean): a denylist cannot keep up with an auto-updating CLI.
NO_TOOLS = ("Bash", "BashOutput", "KillShell", "Edit", "MultiEdit", "Write", "NotebookEdit",
            "Read", "Glob", "Grep", "LS", "WebFetch", "WebSearch", "Task", "Agent",
            "TodoWrite", "Skill", "SlashCommand", "ExitPlanMode")

PRIME = "Reply with just: ready."

# A pinned id carries a version digit (claude-haiku-5-5). A bare alias like
# "haiku" or "claude-haiku" can move under a Class A workload: refused.
_PINNED = re.compile(r"claude-[a-z0-9.-]*\d[a-z0-9.-]*")

RETRY_AFTER_SECONDS = 60.0     # a failed boot is not retried by every keypress
DRAIN_GRACE_SECONDS = 3.0      # a superseded answer this close to done is drained, not killed
MAX_UNEXPECTED_DEATHS = 3      # consecutive deaths after boot before the lane gives up


def is_init_event(ev: dict | None) -> bool:
    return bool(ev) and ev.get("type") == "system" and ev.get("subtype") == "init"


def init_is_clean(ev: dict | None) -> tuple[bool, str]:
    """The CLI's own report of what the model can call. Clean only if BOTH
    lists are present and empty; a missing or malformed field fails closed."""
    if not is_init_event(ev):
        return False, "no init event from the CLI"
    tools, mcp = ev.get("tools"), ev.get("mcp_servers")
    if not isinstance(tools, list) or not isinstance(mcp, list):
        return False, f"init event missing tools/mcp_servers (tools={tools!r} mcp={mcp!r})"
    if tools or mcp:
        names = [m.get("name") if isinstance(m, dict) else m for m in mcp]
        return False, f"warm process exposes tools={tools[:12]!r} mcp={names[:6]!r}; refusing (fail closed)"
    return True, "ok"


def is_pinned(model: str | None) -> bool:
    return bool(model) and bool(_PINNED.fullmatch(str(model)))


def project_dir(cwd: Path) -> Path:
    """Where the CLI keeps per-cwd state: <config>/projects/<cwd, every
    non-alphanumeric as '-'>. Matches the dirs it created for the warm temp cwds
    (C--Users-...-Temp-friday-warm-2ant-6ya for ...\\friday-warm-2ant_6ya)."""
    base = Path(os.environ.get("CLAUDE_CONFIG_DIR") or (Path.home() / ".claude"))
    return base / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(cwd))


def _inside(path: Path, root: Path) -> bool:
    p, r = path.resolve(), root.resolve()
    return p == r or r in p.parents


class _Proc:
    """One spawned CLI. Fields are written by the boot/reader threads and read
    under WarmBrain._mu; the queue is consumed by exactly one thread at a time
    (the boot thread until `ready`, then the asking thread)."""

    def __init__(self) -> None:
        self.popen: subprocess.Popen | None = None
        self.tree: _ProcessTree | None = None
        self.pid: int | None = None
        self.workdir: Path | None = None
        self.q: queue.Queue = queue.Queue()
        self.ready = threading.Event()
        self.dead = threading.Event()
        self.killed = False
        self.error: str | None = None
        self.boot_seconds: float | None = None
        self.questions = 0
        self.err_tail: list[str] = []
        self.init: dict | None = None            # the CLI's system/init event
        self.unsafe: str | None = None           # set when an init event shows any tool


class WarmBrain:
    def __init__(self, cfg: FastConfig, cli: str = "claude"):
        self.cfg = cfg
        self.cli = cli
        self.model = cfg.warm_model
        self._ask_lock = threading.Lock()        # one question at a time
        self._mu = threading.RLock()             # _p, state, counters
        self._p: _Proc | None = None
        self._want = False                       # armed: keep a process up
        self._closed = False                     # FRIDAY is exiting: never spawn again
        self.state = OFF
        self.last_error: str | None = None
        self.boot_seconds: float | None = None
        self.spawns = 0
        self.init_tools: list | None = None      # from the last boot's verified init event
        self.init_mcp: list | None = None
        self._failed_at = 0.0
        self._deaths = 0
        self.on_change: Callable[[], None] | None = None
        atexit.register(self.shutdown)

    # ── introspection ────────────────────────────────────────────────────────

    @property
    def enabled(self) -> bool:
        return bool(self.cfg.warm)

    @property
    def pid(self) -> int | None:
        p = self._p
        return p.pid if p else None

    @property
    def workdir(self) -> Path | None:
        p = self._p
        return p.workdir if p else None

    def status(self) -> dict:
        p = self._p
        return {
            "enabled": self.enabled, "state": self.state if self.enabled else OFF,
            "model": self.model, "pid": p.pid if p else None,
            "boot_seconds": None if self.boot_seconds is None else round(self.boot_seconds, 1),
            "questions": p.questions if p else 0, "spawns": self.spawns,
            "recycle_after": self.cfg.warm_recycle_after, "error": self.last_error,
            "init_tools": self.init_tools, "init_mcp_servers": self.init_mcp,
        }

    def _changed(self) -> None:
        cb = self.on_change
        if cb:
            try:
                cb()
            except Exception:
                pass

    # ── process ──────────────────────────────────────────────────────────────

    def _argv(self) -> list[str]:
        return [
            self.cli, "-p",
            "--input-format", "stream-json",
            "--output-format", "stream-json",
            "--verbose", "--include-partial-messages",
            "--model", self.model,
            "--permission-mode", "default",
            "--disable-slash-commands",
            "--strict-mcp-config", "--mcp-config", '{"mcpServers":{}}',
            "--tools", "",                         # empty ALLOWLIST: the control
            "--disallowedTools", ",".join(NO_TOOLS),   # belt
            "--no-session-persistence",            # no ~/.claude/projects/*.jsonl copy
            "--settings", '{"disableAllHooks":true}',
            "--append-system-prompt", WARM_SYSTEM,
        ]

    @staticmethod
    def _workdir() -> Path:
        """A fresh, empty dir OUTSIDE the repo. Refuses rather than fall back
        into it: inside the repo the CLI would load project hooks."""
        bases = [Path(tempfile.gettempdir()),
                 Path(os.environ.get("LOCALAPPDATA") or Path.home()) / "jarvis" / "friday"]
        for base in bases:
            try:
                base.mkdir(parents=True, exist_ok=True)
                if not _inside(base, REPO):
                    WarmBrain._sweep_stale(base)
                d = Path(tempfile.mkdtemp(prefix="friday-warm-", dir=str(base)))
            except Exception:
                continue
            if not _inside(d, REPO):
                return d
            shutil.rmtree(d, ignore_errors=True)
        raise RuntimeError("no working directory outside the repo is available")

    def _spawn_locked(self) -> _Proc:
        """Caller holds _mu. Starts the boot thread; returns at once."""
        p = _Proc()
        self._p = p
        self.state = BOOTING
        self.spawns += 1
        threading.Thread(target=self._boot, args=(p,), name="friday-warm-boot", daemon=True).start()
        return p

    def _boot(self, p: _Proc) -> None:
        t0 = time.time()
        self._changed()
        if not is_pinned(self.model):
            self._fail(p, f"fast.warm_model {self.model!r} is not a pinned id (e.g. claude-haiku-5-5)")
            return
        try:
            wd = self._workdir()
        except Exception as e:
            self._fail(p, str(e))
            return
        p.workdir = wd
        try:
            popen = subprocess.Popen(
                self._argv(), cwd=str(wd),
                stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                text=True, encoding="utf-8", errors="replace", bufsize=1,
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
            )
        except FileNotFoundError:
            self._fail(p, f"`{self.cli}` not found on PATH")
            return
        except Exception as e:
            self._fail(p, f"could not start {self.cli}: {e}")
            return
        p.popen, p.pid, p.tree = popen, popen.pid, _ProcessTree(popen)
        with self._mu:
            orphan = p.killed or p is not self._p or not self._want or self._closed
        if orphan:                                   # disarmed while Popen ran
            self._kill(p)
            return
        threading.Thread(target=self._pump_out, args=(p,), name="friday-warm-out", daemon=True).start()
        err_pump = threading.Thread(target=self._pump_err, args=(p,), name="friday-warm-err", daemon=True)
        err_pump.start()

        ans, status = self._exchange(p, PRIME, t0 + self.cfg.warm_boot_timeout_seconds,
                                     stop=lambda: p.killed)
        if status != "ok" or ans.error:
            if p.killed:
                return
            if status == "dead":
                err_pump.join(timeout=1.0)           # let the exit reason land before reporting it
            tail = next((e for e in reversed(p.err_tail) if e.strip()), "")
            why = p.unsafe or ans.error or {"timeout": f"no answer within {self.cfg.warm_boot_timeout_seconds:.0f}s",
                                "dead": "process exited during boot"}.get(status, status)
            self._fail(p, why + (f" ({tail[:160]})" if tail else ""))
            return
        clean, why = init_is_clean(p.init)
        if not clean or p.unsafe:
            self._fail(p, p.unsafe or why)
            return
        self.init_tools, self.init_mcp = list(p.init["tools"]), list(p.init["mcp_servers"])
        p.boot_seconds = time.time() - t0
        with self._mu:
            if p is not self._p or p.killed:
                return
            p.ready.set()
            self.state, self.boot_seconds, self.last_error = READY, p.boot_seconds, None
        self._changed()

    def _pump_out(self, p: _Proc) -> None:
        try:
            for line in p.popen.stdout:
                p.q.put(line)
        except Exception:
            pass
        p.dead.set()
        p.q.put(None)
        self._on_exit(p)

    @staticmethod
    def _pump_err(p: _Proc) -> None:
        # Drained so a chatty stderr cannot fill the pipe and stall the CLI.
        try:
            for eline in p.popen.stderr:
                p.err_tail.append(eline.rstrip())
                del p.err_tail[:-20]
        except Exception:
            pass

    def _on_exit(self, p: _Proc) -> None:
        """The process died without being asked to. Respawn if a meeting still
        wants it; deaths during boot are the boot thread's to report."""
        with self._mu:
            if p.killed or p is not self._p or not p.ready.is_set():
                return
            code = p.popen.poll() if p.popen else None
            self._deaths += 1
            if not self._want or self._closed:
                self._p, self.state = None, OFF
            elif self._deaths >= MAX_UNEXPECTED_DEATHS:
                self._p, self.state = None, FAILED
                self.last_error = f"warm process died {self._deaths} times in a row (last exit {code})"
                self._failed_at = time.time()
            else:
                self.last_error = f"warm process exited (code {code}); respawned"
                self._spawn_locked()
        self._kill(p, intentional=False)             # its children, if any survived it
        self._changed()

    def _exchange(self, p: _Proc, text: str, deadline: float,
                  on_delta: Callable[[str], None] | None = None,
                  stop: Callable[[], bool] | None = None) -> tuple[Answer, str]:
        """Send one user turn and read to its `result`. -> (answer, status), status
        one of ok | timeout | stopped | dead."""
        ans = Answer(prompt_kind="warm")
        msg = {"type": "user", "message": {"role": "user", "content": text}}
        try:
            p.popen.stdin.write(json.dumps(msg) + "\n")
            p.popen.stdin.flush()
        except Exception:
            return ans, "dead"
        return ans, self._read_to_result(p, ans, deadline, on_delta, stop)

    @staticmethod
    def _read_to_result(p: _Proc, ans: Answer, deadline: float,
                        on_delta: Callable[[str], None] | None = None,
                        stop: Callable[[], bool] | None = None) -> str:
        while True:
            if stop and stop():
                return "stopped"
            if time.time() >= deadline:
                return "timeout"
            try:
                line = p.q.get(timeout=0.05)
            except queue.Empty:
                continue
            if line is None:
                return "dead"
            ev = parse_event(line)
            if is_init_event(ev):
                # Every init the CLI emits is checked, not just the boot one: a
                # tool appearing mid-session stops the answer before it is used.
                p.init = ev
                clean, why = init_is_clean(ev)
                if not clean:
                    p.unsafe = why
                    return "unsafe"
                continue
            if ev is not None and apply_event(ev, ans, on_delta):
                return "ok"

    def _fail(self, p: _Proc, why: str) -> None:
        with self._mu:
            p.error = why
            current = p is self._p
            if current:
                self._p = None
                self.state, self.last_error, self._failed_at = FAILED, why, time.time()
        if current:
            self._changed()                          # the HUD hears before the teardown
        self._kill(p)

    def _kill(self, p: _Proc | None, intentional: bool = True) -> None:
        """Kill the CLI and everything it spawned; remove its temp dir.
        `killed` marks a kill FRIDAY chose (cancel, disarm, recycle), so an
        answer cut short by it reads as cancelled, not as a crash."""
        if p is None:
            return
        if intentional:
            p.killed = True
        if p.tree is not None:
            p.tree.terminate()
            p.tree.close()
        if p.popen is not None:
            try:
                p.popen.kill()
            except Exception:
                pass
            try:
                p.popen.wait(timeout=3)
            except Exception:
                pass
        p.dead.set()
        self._cleanup(p)

    @staticmethod
    def _cleanup(p: _Proc, sync_seconds: float = 1.0) -> None:
        """Remove the temp dir. Windows holds a just-killed process's cwd until
        the process object is gone, so removal is retried: `sync_seconds` on this
        thread, then off-thread for ~5s more. A dir that still survives (FRIDAY
        killed hard) is swept by the next spawn, see _sweep_stale()."""
        wd = p.workdir
        if wd is None:
            return
        WarmBrain._remove_project_scaffold(wd)
        end = time.time() + sync_seconds
        while True:
            shutil.rmtree(wd, ignore_errors=True)
            if not wd.exists() or time.time() >= end:
                break
            time.sleep(0.1)
        if not wd.exists():
            return

        def retry() -> None:
            for _ in range(25):
                time.sleep(0.2)
                shutil.rmtree(wd, ignore_errors=True)
                if not wd.exists():
                    return

        threading.Thread(target=retry, name="friday-warm-rmdir", daemon=True).start()

    @staticmethod
    def _remove_project_scaffold(wd: Path) -> None:
        """With --no-session-persistence the CLI writes no transcript, but it still
        creates an empty ~/.claude/projects/<cwd-slug>/memory/ per spawn: one
        dir per arm, forever. Removed only while it holds NO files. A dir with a
        file in it is left alone as evidence (selftest --live-warm flags it)."""
        d = project_dir(wd)
        try:
            if d.is_dir() and not any(f.is_file() for f in d.rglob("*")):
                shutil.rmtree(d, ignore_errors=True)
        except OSError:
            pass

    @staticmethod
    def _sweep_stale(base: Path, older_than: float = 3600.0) -> None:
        """Remove EMPTY friday-warm-* dirs older than an hour (os.rmdir refuses
        a non-empty dir, and a live process's cwd cannot be removed on Windows)."""
        cutoff = time.time() - older_than
        try:
            for d in base.glob("friday-warm-*"):
                try:
                    if d.is_dir() and d.stat().st_mtime < cutoff:
                        os.rmdir(d)
                except OSError:
                    pass
        except OSError:
            pass

    def _replace(self, p: _Proc, why: str, background: bool = False) -> None:
        """Kill `p`; if it is still the current process and a meeting wants the
        lane, boot a successor in the background. The swap is synchronous, so
        the next question can never be written to `p`; with background=True only
        the kill itself is off-thread (a recycle must not delay the answer)."""
        with self._mu:
            current = p is self._p
            if current:
                self._p = None
                self.state = OFF
                if self._want and not self._closed:
                    self._spawn_locked()
        if background:
            p.killed = True
            threading.Thread(target=self._kill, args=(p,), name="friday-warm-kill", daemon=True).start()
        else:
            self._kill(p)
        if current:
            self._changed()

    # ── public ───────────────────────────────────────────────────────────────

    def start(self) -> None:
        """Arm. Boots in the background; never blocks the caller."""
        if not self.enabled:
            return
        with self._mu:
            if self._closed:
                return
            self._want = True
            p = self._p
            if p is not None and not p.dead.is_set() and p.error is None:
                return                               # booting or ready already
            self._spawn_locked()

    def cancel(self) -> None:
        """Kill the process in flight and boot a fresh one."""
        p = self._p
        if p is not None:
            self._replace(p, "cancelled")

    def close(self) -> None:
        """Disarm / end: kill the tree, keep nothing running."""
        with self._mu:
            self._want = False
            p, self._p = self._p, None
            self.state = OFF
        self._kill(p)
        self._changed()

    def shutdown(self) -> None:
        with self._mu:
            self._closed = True
        self.close()

    def ask(self, prompt: str,
            on_delta: Callable[[str], None] | None = None,
            stop: Callable[[], bool] | None = None) -> Answer:
        """Blocking. The timeout covers any wait for boot. Any failure comes back
        as Answer.error, which Session routes to the deep lane."""
        started = time.time()

        def done(a: Answer, err: str | None = None) -> Answer:
            if err:
                a.error = err
            a.started_at, a.finished_at = started, time.time()
            return a

        if not self.enabled:
            return done(Answer(prompt_kind="warm"), "warm lane disabled in config")
        timeout = float(self.cfg.warm_timeout_seconds)
        deadline = started + timeout
        with self._ask_lock:
            with self._mu:
                if self._closed:
                    return done(Answer(prompt_kind="warm"), "cancelled")
                p = self._p
                if p is None or p.dead.is_set() or p.error is not None:
                    if self.state == FAILED and time.time() - self._failed_at < RETRY_AFTER_SECONDS:
                        return done(Answer(prompt_kind="warm"), f"warm lane down: {self.last_error}")
                    self._want = True
                    p = self._spawn_locked()
            while not p.ready.is_set():
                if p.error is not None or (p.dead.is_set() and not p.ready.is_set()):
                    return done(Answer(prompt_kind="warm"),
                                f"warm lane could not start: {p.error or self.last_error or 'process exited'}")
                if stop and stop():
                    return done(Answer(prompt_kind="warm"), "cancelled")
                if time.time() >= deadline:
                    return done(Answer(prompt_kind="warm"), f"warm lane still booting after {timeout:.0f}s")
                p.ready.wait(0.05)

            ans, status = self._exchange(p, prompt, deadline, on_delta, stop)
            if status == "ok":
                p.questions += 1
                with self._mu:
                    self._deaths = 0
                if p.questions >= self.cfg.warm_recycle_after:
                    self._replace(p, "recycled", background=True)
            elif status == "stopped":
                # Superseded. Draining the stale answer keeps the warm process
                # (~1.5s); a kill would cost the next question a 6s boot.
                scratch = Answer(prompt_kind="warm")
                drained = self._read_to_result(p, scratch, time.time() + DRAIN_GRACE_SECONDS)
                if drained == "ok":
                    p.questions += 1
                    if p.questions >= self.cfg.warm_recycle_after:
                        self._replace(p, "recycled", background=True)
                elif drained == "unsafe":
                    self._fail(p, p.unsafe or "unsafe init")
                else:
                    self._replace(p, "superseded answer overran", background=True)
                ans.error = "cancelled"
            elif status == "unsafe":
                # The CLI reported a tool mid-session: nothing it said is used.
                ans.text = ""
                ans.error = f"warm lane refused: {p.unsafe}"
                self._fail(p, p.unsafe or "unsafe init")
            elif status == "timeout":
                self._replace(p, "timed out")
                ans.error = f"warm lane timed out after {timeout:.0f}s"
            else:                                    # dead
                ans.error = "cancelled" if p.killed else "warm process died mid-answer"
                if not p.killed:
                    self._replace(p, "died")
            return done(ans)
