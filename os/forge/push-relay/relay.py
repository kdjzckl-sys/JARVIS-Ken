"""push-relay: free phone push for JARVIS through Claude Code Remote Control. Class C, stdlib, no network.

Why: Kenneth (2026-11-04) picked option 1 for push. Claude Code's PushNotification tool reaches his phone when Remote
Control is connected, and the seats run with --remote-control. Scheduled `claude -p` loops are not Remote Control sessions,
so they can't push. They drop a line here instead, and one live seat (ANVIL) watches this outbox and pushes it. Nothing in
this file opens a socket: the push itself is the seat's tool call, which stays inside Anthropic.

  py -3 -I os/forge/push-relay/relay.py notify --from <source> "<one line, <=200 chars>"   # any loop or script
  py -3 -I os/forge/push-relay/relay.py wait      # the seat runs this in the background; exits on new lines
  py -3 -I os/forge/push-relay/relay.py status

Guards ("a notification he didn't need is annoying in a way that accumulates"):
  - one line, whitespace collapsed, cut to 200 chars; source must be [a-z0-9_-]{1,32}
  - the same source + message inside 30 min is dropped (dedupe)
  - at most 6 per source per hour and 20 a day overall; over cap the line is dropped and notify still exits 0,
    so a chatty loop never breaks on the relay
  - `wait` prints at most 5 lines per wake; past that, 4 lines plus "N more queued"
  - one watcher at a time (lock with a live-pid check that never signals the pid)
State lives outside the repo (%LOCALAPPDATA%/jarvis/push-relay), because messages can carry Class A text and os/forge is pushed.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import time
from pathlib import Path

MAX_LEN = 200
DEDUPE_S = 30 * 60
PER_SOURCE_HOUR = 6
GLOBAL_DAY = 20
MAX_BATCH = 5
SOURCE_RX = re.compile(r"^[a-z0-9_-]{1,32}$")


def state_dir() -> Path:
    o = os.environ.get("PUSH_RELAY_STATE")
    if o:
        return Path(o)
    base = os.environ.get("LOCALAPPDATA") or str(Path.home() / ".local" / "share")
    return Path(base) / "jarvis" / "push-relay"


def _now() -> float:
    return time.time()


def _pid_alive(pid: int) -> bool:
    """True if pid is a running process. Never signals it (os.kill on Windows TERMINATES the target)."""
    if pid <= 0:
        return False
    if os.name == "nt":
        import ctypes
        k32 = ctypes.windll.kernel32
        h = k32.OpenProcess(0x1000, False, pid)  # PROCESS_QUERY_LIMITED_INFORMATION
        if not h:
            return False
        try:
            code = ctypes.c_ulong()
            ok = k32.GetExitCodeProcess(h, ctypes.byref(code))
            return bool(ok) and code.value == 259  # STILL_ACTIVE
        finally:
            k32.CloseHandle(h)
    try:
        os.kill(pid, 0)  # POSIX: signal 0 only checks
        return True
    except OSError:
        return False


class _FileLock:
    """Exclusive-create lock for the short append/dedupe section. Stale after 10 s."""

    def __init__(self, path: Path):
        self.path = path

    def __enter__(self):
        deadline = _now() + 5
        while True:
            try:
                fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                os.write(fd, str(os.getpid()).encode())
                os.close(fd)
                return self
            except FileExistsError:
                try:
                    if _now() - self.path.stat().st_mtime > 10:
                        self.path.unlink(missing_ok=True)
                        continue
                except OSError:
                    continue
                if _now() > deadline:
                    raise TimeoutError("outbox lock busy")
                time.sleep(0.05)

    def __exit__(self, *a):
        self.path.unlink(missing_ok=True)


def clean_message(msg: str) -> str:
    m = re.sub(r"\s+", " ", str(msg or "")).strip()
    if len(m) > MAX_LEN:
        m = m[: MAX_LEN - 3].rstrip() + "..."
    return m


def _read_entries(outbox: Path) -> list[dict]:
    out = []
    try:
        with open(outbox, encoding="utf-8") as fh:
            for line in fh:
                try:
                    out.append(json.loads(line))
                except ValueError:
                    continue
    except FileNotFoundError:
        pass
    return out


def notify(source: str, message: str, kind: str = "info") -> tuple[bool, str]:
    """Queue one push. Returns (queued, reason). Never raises on caps or dupes."""
    if not SOURCE_RX.match(source or ""):
        return False, "bad source (want [a-z0-9_-]{1,32})"
    msg = clean_message(message)
    if not msg:
        return False, "empty message"
    kind = kind if kind in ("info", "action", "alert") else "info"
    sd = state_dir()
    sd.mkdir(parents=True, exist_ok=True)
    outbox = sd / "outbox.jsonl"
    with _FileLock(sd / "outbox.lock"):
        now = _now()
        recent = [e for e in _read_entries(outbox) if now - float(e.get("t", 0)) < 86400]
        if any(e.get("src") == source and e.get("msg") == msg and now - float(e["t"]) < DEDUPE_S for e in recent):
            return False, "duplicate within 30 min"
        if sum(1 for e in recent if e.get("src") == source and now - float(e["t"]) < 3600) >= PER_SOURCE_HOUR:
            return False, f"source cap ({PER_SOURCE_HOUR}/hour)"
        if len(recent) >= GLOBAL_DAY:
            return False, f"daily cap ({GLOBAL_DAY}/day)"
        rec = {"t": now, "at": dt.datetime.now().isoformat(timespec="seconds"), "src": source, "kind": kind, "msg": msg}
        with open(outbox, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(rec, ensure_ascii=True) + "\n")
    return True, "queued"


def _cursor_path() -> Path:
    return state_dir() / "cursor"


def _read_cursor(outbox: Path) -> int:
    try:
        return int(_cursor_path().read_text(encoding="utf-8").strip())
    except (OSError, ValueError):
        size = outbox.stat().st_size if outbox.exists() else 0
        _write_cursor(size)  # first arm: start at the end, never replay history
        return size


def _write_cursor(pos: int) -> None:
    p = _cursor_path()
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_text(str(pos), encoding="utf-8")
    os.replace(tmp, p)


def take_new(outbox: Path) -> tuple[list[dict], int]:
    """New complete entries past the cursor, and the offset after them. Does not move the cursor."""
    pos = _read_cursor(outbox)
    if not outbox.exists():
        return [], pos
    size = outbox.stat().st_size
    if size < pos:  # outbox was rotated or truncated: start over from its top
        pos = 0
    if size == pos:
        return [], pos
    with open(outbox, "rb") as fh:
        fh.seek(pos)
        chunk = fh.read(size - pos)
    end = chunk.rfind(b"\n")
    if end < 0:
        return [], pos  # a line is mid-write; take it next poll
    entries = []
    for line in chunk[: end + 1].decode("utf-8", errors="replace").splitlines():
        try:
            entries.append(json.loads(line))
        except ValueError:
            continue
    return entries, pos + end + 1


def format_batch(entries: list[dict]) -> list[str]:
    lines = [f"PUSH {e.get('src', '?')}: {e.get('msg', '')}" for e in entries]
    if len(lines) > MAX_BATCH:
        extra = len(lines) - (MAX_BATCH - 1)
        lines = lines[: MAX_BATCH - 1] + [f"PUSH relay: {extra} more queued (relay.py status)"]
    return lines


def acquire_watch_lock() -> tuple[bool, str]:
    lock = state_dir() / "watcher.lock"
    lock.parent.mkdir(parents=True, exist_ok=True)
    try:
        other = int(lock.read_text(encoding="utf-8").split()[0])
    except (OSError, ValueError, IndexError):
        other = 0
    if other and other != os.getpid() and _pid_alive(other):
        return False, f"another watcher is live (pid {other})"
    lock.write_text(f"{os.getpid()} {dt.datetime.now().isoformat(timespec='seconds')}", encoding="utf-8")
    return True, ""


def release_watch_lock() -> None:
    lock = state_dir() / "watcher.lock"
    try:
        if int(lock.read_text(encoding="utf-8").split()[0]) == os.getpid():
            lock.unlink()
    except (OSError, ValueError, IndexError):
        pass


def wait(poll_s: float = 5.0, max_wait_s: float | None = None) -> int:
    ok, why = acquire_watch_lock()
    if not ok:
        print(f"RELAY-REFUSED {why}", flush=True)
        return 4
    outbox = state_dir() / "outbox.jsonl"
    start = _now()
    try:
        while True:
            entries, new_pos = take_new(outbox)
            if entries:
                for line in format_batch(entries):
                    print(line, flush=True)
                _write_cursor(new_pos)  # after printing: a crash re-delivers rather than drops
                return 0
            if max_wait_s is not None and _now() - start >= max_wait_s:
                print("RELAY-IDLE", flush=True)
                return 0
            time.sleep(poll_s)
    finally:
        release_watch_lock()


def status() -> int:
    sd = state_dir()
    outbox = sd / "outbox.jsonl"
    entries = _read_entries(outbox)
    pending, _ = take_new(outbox) if outbox.exists() else ([], 0)
    lock = sd / "watcher.lock"
    try:
        pid = int(lock.read_text(encoding="utf-8").split()[0])
    except (OSError, ValueError, IndexError):
        pid = 0
    now = _now()
    print(f"state     : {sd}")
    print(f"watcher   : {'pid ' + str(pid) + ' live' if pid and _pid_alive(pid) else 'NONE (nothing will reach the phone)'}")
    print(f"queued    : {len(pending)} not yet handed to the seat")
    print(f"last 24 h : {sum(1 for e in entries if now - float(e.get('t', 0)) < 86400)} of {GLOBAL_DAY} allowed")
    if entries:
        print(f"last      : {entries[-1].get('at')} from {entries[-1].get('src')}")
    return 0


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="relay.py")
    sub = ap.add_subparsers(dest="cmd", required=True)
    n = sub.add_parser("notify")
    n.add_argument("--from", dest="src", required=True)
    n.add_argument("--kind", default="info")
    n.add_argument("message", nargs="+")
    w = sub.add_parser("wait")
    w.add_argument("--poll", type=float, default=5.0)
    w.add_argument("--max-wait", type=float, default=None)
    sub.add_parser("status")
    a = ap.parse_args(argv)
    if a.cmd == "notify":
        try:
            queued, why = notify(a.src, " ".join(a.message), a.kind)
        except TimeoutError as e:
            print(f"push-relay: not queued ({e})", file=sys.stderr)
            return 0
        print(f"push-relay: {why}", file=sys.stderr if not queued else sys.stdout)
        return 0 if queued or "cap" in why or "duplicate" in why else 2
    if a.cmd == "wait":
        return wait(a.poll, a.max_wait)
    return status()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
