"""Shared primitives for the command channel. Stdlib only.

State dir: %LOCALAPPDATA%\\jarvis\\command-channel (override: JARVIS_CC_STATE).
It holds exact outbound text and recipients (Class A), so it must never sit
inside the repo: os/forge is auto-committed and pushed. state_dir() refuses a
path inside the repo, and refuses to guess when LOCALAPPDATA is unset.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import re
import tempfile
import time
import unicodedata
from pathlib import Path
from typing import Any, Optional

HERE = Path(__file__).resolve().parent
# src/command_channel -> src -> command-channel -> forge -> os -> JARVIS
REPO = HERE.parents[4]

LANES = ("autoreply-email", "autoreply-teams", "linkedin-exec")
LANE_CHANNEL = {"autoreply-email": "email", "autoreply-teams": "teams", "linkedin-exec": "linkedin"}

UTC = dt.timezone.utc


class StateError(Exception):
    """The state dir cannot be resolved or is unsafe. Callers fail closed."""


# --------------------------------------------------------------------- state


def state_dir(create: bool = True) -> Path:
    raw = os.environ.get("JARVIS_CC_STATE")
    if raw:
        base = Path(raw)
    else:
        lad = os.environ.get("LOCALAPPDATA")
        if not lad:
            raise StateError("LOCALAPPDATA is unset and JARVIS_CC_STATE is not given; refusing to guess")
        base = Path(lad) / "jarvis" / "command-channel"
    base = base.resolve()
    try:
        base.relative_to(REPO.resolve())
    except ValueError:
        pass
    else:
        raise StateError(f"state dir {base} is inside the repo; Class A state must live outside it")
    if create:
        base.mkdir(parents=True, exist_ok=True)
    return base


def sub(name: str, create: bool = True) -> Path:
    p = state_dir(create) / name
    if create:
        p.mkdir(parents=True, exist_ok=True)
    return p


# --------------------------------------------------------------------- bytes


def canonical_bytes(obj: Any) -> bytes:
    """JSON, sorted keys, fixed separators, UTF-8, no ASCII escaping, no
    normalization. A lone surrogate cannot be encoded and raises: refuse it."""
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"),
                      allow_nan=False).encode("utf-8")


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def atomic_write_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def atomic_write_json(path: Path, obj: Any) -> None:
    atomic_write_bytes(path, (json.dumps(obj, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8"))


def append_line_fsync(path: Path, line: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "ab") as f:
        f.write(line.encode("utf-8") + b"\n")
        f.flush()
        os.fsync(f.fileno())


def create_exclusive(path: Path, content: bytes = b"") -> bool:
    """Atomic single-use primitive: True if this call created the file, False if
    it already existed. O_CREAT|O_EXCL is atomic on NTFS and POSIX."""
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        fd = os.open(str(path), os.O_CREAT | os.O_EXCL | os.O_WRONLY | getattr(os, "O_BINARY", 0))
    except FileExistsError:
        return False
    try:
        os.write(fd, content)
        os.fsync(fd)
    finally:
        os.close(fd)
    return True


class FileLock:
    """Process-wide exclusive lock on <path>. Released by the OS if the holder
    dies, so there is no stale-lock breaking to get wrong."""

    def __init__(self, path: Path, timeout: float = 20.0):
        self.path, self.timeout, self.fh = path, timeout, None

    def __enter__(self) -> "FileLock":
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.fh = open(self.path, "a+b")
        deadline = time.monotonic() + self.timeout
        while True:
            try:
                if os.name == "nt":
                    import msvcrt
                    self.fh.seek(0)
                    msvcrt.locking(self.fh.fileno(), msvcrt.LK_NBLCK, 1)
                else:
                    import fcntl
                    fcntl.flock(self.fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                return self
            except OSError:
                if time.monotonic() > deadline:
                    self.fh.close()
                    raise TimeoutError(f"could not lock {self.path} within {self.timeout}s")
                time.sleep(0.05)

    def __exit__(self, *exc: Any) -> None:
        try:
            if os.name == "nt":
                import msvcrt
                self.fh.seek(0)
                msvcrt.locking(self.fh.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                import fcntl
                fcntl.flock(self.fh.fileno(), fcntl.LOCK_UN)
        finally:
            self.fh.close()


# --------------------------------------------------------------------- clock


def now_utc() -> dt.datetime:
    """Tests patch this. Everything time-dependent goes through it."""
    return dt.datetime.now(UTC)


def _nth_sunday(year: int, month: int, n: int) -> dt.date:
    d = dt.date(year, month, 1)
    d += dt.timedelta(days=(6 - d.weekday()) % 7)
    return d + dt.timedelta(weeks=n - 1)


def to_eastern(t: dt.datetime) -> dt.datetime:
    """UTC -> America/New_York by the US rule (2nd Sun Mar 07:00 UTC to 1st Sun
    Nov 06:00 UTC). Deterministic, no tzdata (not stdlib; absent on some boxes)."""
    if t.tzinfo is None:
        raise ValueError("naive datetime; refusing to guess its zone")
    u = t.astimezone(UTC)
    start = dt.datetime.combine(_nth_sunday(u.year, 3, 2), dt.time(7), UTC)
    end = dt.datetime.combine(_nth_sunday(u.year, 11, 1), dt.time(6), UTC)
    off = -4 if start <= u < end else -5
    return u.astimezone(dt.timezone(dt.timedelta(hours=off)))


def et_day(t: Optional[dt.datetime] = None) -> str:
    return to_eastern(t or now_utc()).date().isoformat()


def parse_ts(s: Any) -> dt.datetime:
    if not isinstance(s, str) or not s:
        raise ValueError("timestamp missing")
    t = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    if t.tzinfo is None:
        raise ValueError(f"timestamp {s!r} has no zone")
    return t.astimezone(UTC)


def iso(t: dt.datetime) -> str:
    return t.astimezone(UTC).isoformat(timespec="seconds")


# ------------------------------------------------------------- invisibles

# Default_Ignorable_Code_Point plus Hangul fillers (render blank, category Lo).
_DEFAULT_IGNORABLE = (
    (0x00AD, 0x00AD), (0x034F, 0x034F), (0x061C, 0x061C), (0x115F, 0x1160),
    (0x17B4, 0x17B5), (0x180B, 0x180F), (0x200B, 0x200F), (0x202A, 0x202E),
    (0x2060, 0x206F), (0x3164, 0x3164), (0xFE00, 0xFE0F), (0xFEFF, 0xFEFF),
    (0xFFA0, 0xFFA0), (0xFFF0, 0xFFF8), (0x1BCA0, 0x1BCA3), (0x1D173, 0x1D17A),
    (0xE0000, 0xE0FFF),
)
_ESCAPE_CATEGORIES = frozenset({"Cc", "Cf", "Cs", "Co", "Cn", "Zl", "Zp", "Zs"})
_KEEP = frozenset({"\n", "\t", " "})


def is_hidden(ch: str) -> bool:
    if ch in _KEEP:
        return False
    cp = ord(ch)
    if unicodedata.category(ch) in _ESCAPE_CATEGORIES:
        return True
    return any(lo <= cp <= hi for lo, hi in _DEFAULT_IGNORABLE)


def escape_hidden(s: str) -> tuple[str, int]:
    """Make every byte the hash covers visible. Invisible, bidi, format,
    private-use, unassigned and non-ASCII-space characters become <U+XXXX>.
    A literal '<U+' in the input is escaped too, so the render is injective:
    no input can display the same as a different input.
    Returns (rendered, number_of_escapes)."""
    out: list[str] = []
    n = 0
    i = 0
    while i < len(s):
        ch = s[i]
        if is_hidden(ch):
            out.append(f"<U+{ord(ch):04X}>")
            n += 1
        elif ch == "<" and s.startswith("<U+", i):
            out.append("<U+003C>")
            n += 1
        else:
            out.append(ch)
        i += 1
    return "".join(out), n


_SLUG = re.compile(r"^[a-z0-9][a-z0-9-]{0,63}$")


def is_slug(s: Any) -> bool:
    return isinstance(s, str) and bool(_SLUG.match(s))


def norm_guid(s: Any) -> str:
    if not isinstance(s, str):
        return ""
    return s.strip().strip("{}").lower()


_GUID = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$")


def is_guid(s: Any) -> bool:
    return bool(_GUID.match(norm_guid(s)))
