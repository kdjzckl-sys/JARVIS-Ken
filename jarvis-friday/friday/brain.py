"""The answer engine.

FRIDAY does not hold an API key. It shells out to the `claude` CLI that is
already authorized on this box, which buys two things a raw API call does not:

  1. It rides the existing subscription auth — no second billing path, no key
     to leak out of an always-on desktop process.
  2. It inherits MCP. That is the "one system" part: mid-meeting, FRIDAY can
     read the calendar, the vault, area state — the same connectors the rest of
     the fleet uses — because they are already declared in the repo's
     .mcp.json. Allow-listed to READ verbs only; anything that sends, writes,
     posts, or executes is explicitly denied.

Streaming: `--output-format stream-json --include-partial-messages` gives token
deltas, so the HUD fills in as Claude thinks instead of blocking for 8 seconds.
"""
from __future__ import annotations

import ctypes
import json
import os
import re
import subprocess
import threading
import time
from ctypes import wintypes
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

from .config import REPO, ROOT, BrainConfig

SYSTEM_PROMPT = """You are FRIDAY, Kenneth's live meeting copilot. You are reading a \
rolling, imperfect speech-to-text transcript of a conversation happening RIGHT NOW. \
"YOU" is Kenneth. "THEM" is everyone else on the call.

Kenneth is reading you on a heads-up overlay while he is talking to someone. That \
constrains everything:

- Answer in under 60 words unless he explicitly asks for depth. He cannot read a \
  paragraph and hold a conversation at the same time.
- Lead with the answer. No preamble, no "great question", no restating what was asked.
- Use short lines and fragments. A number, a name, a counter, a next question.
- If he needs to say something, give him the words to say, not a description of what \
  to say.
- The transcript is lossy. If a name, number, or term is garbled, say what you think \
  it was and flag the uncertainty in three words — do not silently guess.
- If you genuinely do not know, say so in one line. A confident wrong answer said out \
  loud in a real meeting costs him the room.
- Never fabricate a fact about a person, company, price, or commitment. If a connector \
  can check it (calendar, vault), check it. If nothing can, say it is unverified.

Kenneth's context: college freshman, Mathematical Finance, NJ/NY. Founder of Auctus \
Systems & Ops (AI consulting for SMB/mid-market ops) and Alt. Ego (identity-intelligence \
platform). Career target is S&T. He talks direct and quantitative and expects the same.

You have read-only connectors. Use them when the answer depends on a real fact you can \
look up — his calendar, a wiki page, an area's state — and skip them when speed matters \
more than a lookup. You cannot send, post, write, or run anything, and you should never \
imply otherwise."""


class _ProcessTree:
    """The CLI and everything it spawns, killable as one unit.

    `claude -p` starts its MCP servers as child processes, and on Windows they
    inherit the CLI's stdout — the pipe FRIDAY reads. Killing claude.exe alone
    left those servers holding the pipe open, so the read did not end until
    they exited: 15s measured, and never for a server that does not exit on
    stdin EOF — with the answer lock held, so no later question could run.

    A job object holds the whole tree: terminate() kills every member, and
    closing the handle (KILL_ON_JOB_CLOSE) kills any that are left — including
    when FRIDAY itself dies. If the job cannot be used, terminate() falls back
    to `taskkill /T`, which walks the tree while its root is still alive.
    """

    _k32 = None

    def __init__(self, proc: subprocess.Popen):
        self.proc = proc
        self._h = None
        self._lock = threading.Lock()
        if os.name != "nt":
            return
        try:
            k = self._kernel32()
            h = k.CreateJobObjectW(None, None)
            if not h:
                return
            info = _JOBOBJECT_EXTENDED_LIMIT_INFORMATION()
            info.BasicLimitInformation.LimitFlags = 0x2000          # KILL_ON_JOB_CLOSE
            if (k.SetInformationJobObject(h, 9, ctypes.byref(info), ctypes.sizeof(info))
                    and k.AssignProcessToJobObject(h, wintypes.HANDLE(int(proc._handle)))):
                self._h = h
            else:
                k.CloseHandle(h)
        except Exception:
            self._h = None

    @classmethod
    def _kernel32(cls):
        if cls._k32 is None:
            k = ctypes.WinDLL("kernel32", use_last_error=True)      # own prototypes, not windll's
            k.CreateJobObjectW.restype = wintypes.HANDLE
            k.CreateJobObjectW.argtypes = (ctypes.c_void_p, wintypes.LPCWSTR)
            k.SetInformationJobObject.argtypes = (wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD)
            k.AssignProcessToJobObject.argtypes = (wintypes.HANDLE, wintypes.HANDLE)
            k.TerminateJobObject.argtypes = (wintypes.HANDLE, wintypes.UINT)
            k.CloseHandle.argtypes = (wintypes.HANDLE,)
            cls._k32 = k
        return cls._k32

    @property
    def contained(self) -> bool:
        return self._h is not None

    def terminate(self) -> None:
        with self._lock:
            if self._h is not None:
                self._kernel32().TerminateJobObject(self._h, 1)
                return
        if self.proc.poll() is None:
            try:
                subprocess.run(["taskkill", "/F", "/T", "/PID", str(self.proc.pid)],
                               capture_output=True, timeout=10,
                               creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            except Exception:
                pass
        try:
            self.proc.kill()
        except Exception:
            pass

    def close(self) -> None:
        """Kills whatever the tree still holds (normal exit included: MCP
        servers the CLI left running) and releases the job."""
        with self._lock:
            h, self._h = self._h, None
        if h is not None:
            k = self._kernel32()
            k.TerminateJobObject(h, 1)
            k.CloseHandle(h)


class _IO_COUNTERS(ctypes.Structure):
    _fields_ = [(n, ctypes.c_ulonglong) for n in (
        "ReadOperationCount", "WriteOperationCount", "OtherOperationCount",
        "ReadTransferCount", "WriteTransferCount", "OtherTransferCount")]


class _JOBOBJECT_BASIC_LIMIT_INFORMATION(ctypes.Structure):
    _fields_ = [("PerProcessUserTimeLimit", ctypes.c_int64), ("PerJobUserTimeLimit", ctypes.c_int64),
                ("LimitFlags", wintypes.DWORD), ("MinimumWorkingSetSize", ctypes.c_size_t),
                ("MaximumWorkingSetSize", ctypes.c_size_t), ("ActiveProcessLimit", wintypes.DWORD),
                ("Affinity", ctypes.c_size_t), ("PriorityClass", wintypes.DWORD),
                ("SchedulingClass", wintypes.DWORD)]


class _JOBOBJECT_EXTENDED_LIMIT_INFORMATION(ctypes.Structure):
    _fields_ = [("BasicLimitInformation", _JOBOBJECT_BASIC_LIMIT_INFORMATION), ("IoInfo", _IO_COUNTERS),
                ("ProcessMemoryLimit", ctypes.c_size_t), ("JobMemoryLimit", ctypes.c_size_t),
                ("PeakProcessMemoryUsed", ctypes.c_size_t), ("PeakJobMemoryUsed", ctypes.c_size_t)]


@dataclass
class Answer:
    prompt_kind: str
    text: str = ""
    tools_used: list[str] = field(default_factory=list)
    started_at: float = field(default_factory=time.time)
    finished_at: float | None = None
    error: str | None = None

    @property
    def elapsed(self) -> float:
        return (self.finished_at or time.time()) - self.started_at


class Brain:
    """One in-flight question at a time. A new ask cancels the previous one —
    in a live meeting the stale answer is worthless."""

    def __init__(self, cfg: BrainConfig):
        self.cfg = cfg
        self._tree: _ProcessTree | None = None
        self._lock = threading.Lock()
        self._closed = False

    @property
    def _proc(self) -> subprocess.Popen | None:
        tree = self._tree
        return tree.proc if tree else None

    # ── prompt assembly ──────────────────────────────────────────────────────

    def build_prompt(self, kind: str, transcript_text: str, question: str | None,
                     meeting_note: str | None = None) -> str:
        header = {
            "ask": "Kenneth pressed the answer key. Answer the live question on the table right now.",
            "auto": "The other side just finished a turn that sounds like it needs an answer. "
                    "Give Kenneth the one thing worth saying next. If nothing is actually needed, "
                    "reply with exactly: (nothing needed)",
            "question": "Kenneth typed a question mid-meeting.",
            "recap": "The meeting just ended. Write the recap.",
        }.get(kind, "Answer.")

        parts = [header, ""]
        if meeting_note:
            parts += [f"CALENDAR CONTEXT: {meeting_note}", ""]
        parts += ["LIVE TRANSCRIPT (most recent last):", transcript_text, ""]
        if question:
            parts += [f"KENNETH ASKS: {question}", ""]
        if kind == "recap":
            parts += [
                "Output exactly these sections, nothing else:",
                "## What happened (3 lines max)",
                "## Decisions made",
                "## Commitments — his and theirs, with who owes what",
                "## Open questions",
                "## Next action",
                "Anything you cannot support from the transcript, leave out. Do not invent "
                "commitments. If a section has nothing in it, write '- none'.",
            ]
        else:
            parts += ["Answer now, under 60 words."]
        return "\n".join(parts)

    # ── execution ────────────────────────────────────────────────────────────

    # ── startup cost control ─────────────────────────────────────────────────
    #
    # A meeting answer is worthless at 90 seconds. Two things were eating that,
    # and both are startup, not thinking:
    #
    #   1. --mcp-config on the repo's file booted EVERY declared server
    #      (playwright, stripe, supabase, neon, vercel, …) for a question that
    #      only ever touches the calendar. FRIDAY now writes a trimmed config
    #      holding only the servers its allow-list actually names.
    #   2. Running inside the repo made the CLI load the project's CLAUDE.md,
    #      settings, and hooks — including the auto-commit Stop hook, which
    #      would fire a git commit for every question asked mid-meeting.
    #      FRIDAY runs from a neutral directory outside the repo and re-grants
    #      read access with --add-dir.

    def work_dir(self) -> Path:
        base = Path(os.environ.get("LOCALAPPDATA") or ROOT) / "jarvis" / "friday" / "work"
        base.mkdir(parents=True, exist_ok=True)
        return base

    def _servers_needed(self) -> set[str]:
        return {t.split("__")[1] for t in self.cfg.allowed_tools
                if t.startswith("mcp__") and t.count("__") >= 2}

    def trimmed_mcp_config(self) -> Path | None:
        src = self.cfg.mcp_config_path()
        if not src:
            return None
        try:
            declared = (json.loads(src.read_text(encoding="utf-8")) or {}).get("mcpServers", {}) or {}
        except Exception:
            return None
        wanted = {k: v for k, v in declared.items()
                  if k in self._servers_needed() and _credentials_present(v)}
        if not wanted:
            return None
        # Relative paths in the repo's config resolve against the repo, so any
        # that survive get anchored before we move the working directory.
        out = self.work_dir() / "mcp.json"
        try:
            out.write_text(json.dumps({"mcpServers": wanted}, indent=2), encoding="utf-8")
        except Exception:
            return None
        return out

    def _argv(self) -> list[str]:
        argv = [
            self.cfg.cli, "-p",
            "--model", self.cfg.model,
            "--output-format", "stream-json",
            "--verbose", "--include-partial-messages",
            "--permission-mode", "default",
            "--disable-slash-commands",
            # Never resumed, so never saved: without this every deep question
            # left a plaintext copy of the meeting in ~/.claude/projects (Ultron P2-1).
            "--no-session-persistence",
            "--add-dir", str(REPO),
            "--append-system-prompt", SYSTEM_PROMPT,
        ]
        mcp = self.trimmed_mcp_config()
        if mcp:
            argv += ["--mcp-config", str(mcp), "--strict-mcp-config"]
        if self.cfg.allowed_tools:
            argv += ["--allowedTools", ",".join(self.cfg.allowed_tools)]
        if self.cfg.denied_tools:
            argv += ["--disallowedTools", ",".join(self.cfg.denied_tools)]
        return argv

    def cancel(self) -> None:
        """Kill the CLI in flight AND everything it spawned (see _ProcessTree)."""
        with self._lock:
            tree, self._tree = self._tree, None
        if tree:
            tree.terminate()

    def close(self) -> None:
        """Shutdown: kill the CLI in flight and refuse to start another. A recap
        thread that reached Popen after FRIDAY closed used to leave a claude
        process running behind the app."""
        with self._lock:
            self._closed = True
        self.cancel()

    def ask(self, kind: str, prompt: str,
            on_delta: Callable[[str], None] | None = None,
            stop: Callable[[], bool] | None = None) -> Answer:
        """Blocking. Run it on a worker thread; deltas arrive on that thread.

        `stop` returning True abandons the answer (a newer question arrived).
        It is checked AFTER the process is registered, because cancel() cannot
        kill a process that is still being spawned: a question asked during
        that window used to wait out the whole stale CLI run (up to the timeout)."""
        self.cancel()
        ans = Answer(prompt_kind=kind)

        def halted() -> bool:
            return self._closed or bool(stop and stop())

        if halted():
            ans.error, ans.finished_at = "cancelled", time.time()
            return ans

        try:
            proc = subprocess.Popen(
                self._argv(),
                cwd=str(self.work_dir()),
                stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                text=True, encoding="utf-8", errors="replace", bufsize=1,
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
            )
        except FileNotFoundError:
            ans.error = f"`{self.cfg.cli}` not found on PATH. Install Claude Code or set brain.cli."
            ans.finished_at = time.time()
            return ans
        except Exception as e:
            ans.error = f"could not start {self.cfg.cli}: {e}"
            ans.finished_at = time.time()
            return ans

        tree = _ProcessTree(proc)
        with self._lock:
            self._tree = tree
        if halted():
            self.cancel()
            tree.close()
            ans.error, ans.finished_at = "cancelled", time.time()
            return ans

        # stderr is drained on its own thread. Left in a pipe nobody reads, a CLI
        # that writes more than the pipe buffer (~4 KB) to stderr blocks on that
        # write and the answer hangs until the timeout kills it.
        err_tail: list[str] = []

        def pump_stderr() -> None:
            try:
                for eline in proc.stderr:
                    err_tail.append(eline.rstrip())
                    del err_tail[:-20]
            except Exception:
                pass

        pump = threading.Thread(target=pump_stderr, name="friday-cli-stderr", daemon=True)
        pump.start()

        killer = threading.Timer(self.cfg.timeout_seconds, self.cancel)
        killer.daemon = True
        killer.start()
        try:
            try:
                proc.stdin.write(prompt)
                proc.stdin.close()
            except Exception:
                pass

            saw_result = False
            for line in proc.stdout:
                if stop and stop():
                    break                       # superseded mid-stream: stop reading
                ev = parse_event(line)
                if ev is not None and apply_event(ev, ans, on_delta):
                    # The answer is complete. Reading on to EOF only waits out the
                    # CLI and its MCP servers shutting down; the tree is closed below.
                    saw_result = True
                    break

            if halted():
                self.cancel()
                ans.error = "cancelled"
            if not saw_result:
                try:
                    proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    pass
            if not saw_result and not ans.text and not ans.error:
                pump.join(timeout=1.0)
                err = [e for e in err_tail if e.strip()]
                ans.error = err[-1] if err else "no answer returned (timed out or cancelled)"
        except Exception as e:
            ans.error = f"{type(e).__name__}: {e}"
        finally:
            killer.cancel()
            with self._lock:
                if self._tree is tree:
                    self._tree = None
            tree.close()
            try:
                proc.kill()
            except Exception:
                pass

        ans.finished_at = time.time()
        return ans


def parse_event(line: str | None) -> dict | None:
    """One stream-json line -> event dict, or None for noise. Shared by the
    deep lane (one CLI per question) and the warm lane (one CLI, many questions)."""
    line = (line or "").strip()
    if not line.startswith("{"):
        return None
    try:
        ev = json.loads(line)
    except json.JSONDecodeError:
        return None
    return ev if isinstance(ev, dict) else None


def apply_event(ev: dict, ans: Answer,
                on_delta: Callable[[str], None] | None = None) -> bool:
    """Fold one stream-json event into `ans`. Returns True on the `result`
    event, which closes the answer."""
    kind_ = ev.get("type")
    if kind_ == "stream_event":
        inner = ev.get("event") or {}
        if inner.get("type") == "content_block_delta":
            delta = inner.get("delta") or {}
            if delta.get("type") == "text_delta":
                piece = delta.get("text", "")
                if piece:
                    ans.text += piece
                    if on_delta:
                        on_delta(ans.text)
    elif kind_ == "assistant":
        for block in (ev.get("message") or {}).get("content", []) or []:
            if isinstance(block, dict) and block.get("type") == "tool_use":
                name = block.get("name")
                if name and name not in ans.tools_used:
                    ans.tools_used.append(name)
    elif kind_ == "result":
        if ev.get("is_error"):
            ans.error = str(ev.get("result") or "claude reported an error")
        else:
            final = ev.get("result")
            # The result field is authoritative; deltas can be partial.
            if isinstance(final, str) and final.strip():
                ans.text = final.strip()
        return True
    return False


_ENV_REF = re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_]*)\}")


def _credentials_present(spec: dict) -> bool:
    """Drop a server whose credential env vars are unset.

    A connector that cannot authenticate does not fail fast — it burns startup
    seconds and then errors mid-answer. The calendly token and the jarvis vault
    token are both unset on this box today; including them cost ~45s per
    question for zero capability. Servers with no ${VAR} references are kept.
    """
    refs: list[str] = []
    for value in list((spec.get("env") or {}).values()) + list((spec.get("headers") or {}).values()):
        refs += _ENV_REF.findall(str(value))
    # An optional flag like CALENDAR_ALLOW_WRITE must not disqualify a server.
    required = [r for r in refs if any(w in r.upper() for w in ("TOKEN", "KEY", "SECRET", "PASSWORD"))]
    return all(os.environ.get(r) for r in required)


def looks_like_cue(text: str, cues: list[str]) -> bool:
    """Cheap local check before spending a Claude call on auto-assist."""
    t = (text or "").strip().lower()
    if not t:
        return False
    if t.endswith("?"):
        return True
    return any(c in t for c in cues)
