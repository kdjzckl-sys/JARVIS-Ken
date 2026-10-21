"""TOTP step-up shared with the Teams front door. Stdlib only, SELF-CONTAINED.

Ultron P1-1 (os/forge/audits/2026-10-21-command-channel-phase-a.md): every
approve, every edit and every kill-clear needs a fresh 6-digit code, verified
in-module, against THE SAME seed and THE SAME persisted single-use counter as
the Teams window unlock (os/forge/teams-front-door/src/teams_channel.py
TotpGate). One counter means one code is spent once, across both: a code that
unlocked the Teams window can't also approve, and a code spent on an approval
can't unlock the window.

Compatibility with TotpGate, kept exact on purpose:
  * seed: env JARVIS_TEAMS_TOTP_SEED, base32, >= 16 bytes (decode_seed == decode_totp_seed)
  * code: RFC 6238 over RFC 4226, HMAC-SHA1, 30 s step, 6 digits, +-1 step,
    constant-time compare, highest matching step wins (totp_code == totp_code)
  * state file: %LOCALAPPDATA%\\jarvis\\teams\\totp-state.json, the SAME keys and
    types TotpGate validates: {"last_counter": int, "locked_day": "YYYY-MM-DD",
    "locked_count": int}. Unknown keys are preserved on write (TotpGate does too).
  * single use: only a step STRICTLY above last_counter is accepted, and the new
    last_counter is persisted (fsync + atomic replace) BEFORE success is returned.
  * Locked tally: every refusal (no code, bad code, replay) increments
    locked_count for the ET day in the same file; at TOTP_HARD_LOCK_AT nothing
    verifies until the next ET day. Same thresholds as TotpGate.

What this module adds over TotpGate:
  * a cross-process lock (<state>.lock) around read-modify-write, and unique
    temp names. TotpGate only holds a threading.Lock and writes a fixed
    "<state>.tmp", so until teams_channel.py takes the same file lock a Teams
    unlock and an approval landing in the same few milliseconds could both
    read the same last_counter. See the fix-pass report for the teams side.
  * evidence(): an HMAC under a key derived from the seed, so the executor can
    check that a stored approval / kill-clear was made by something that held
    the seed. A same-user forger now has to read the seed, not just call a
    function or write a JSON file.

The key is cached in-process on first load (load_key()), because the Teams
process pops JARVIS_TEAMS_TOTP_SEED from its environment at startup: call
load_key() BEFORE that pop.
"""
from __future__ import annotations

import base64
import datetime as _dt
import hashlib
import hmac
import json
import os
import re
import struct
import tempfile
import time
from pathlib import Path
from typing import Any, Optional

SEED_ENV = "JARVIS_TEAMS_TOTP_SEED"
STATE_ENV = "JARVIS_TEAMS_TOTP_STATE"     # same file as teams.totp_state_path when that is set
STEP_S = 30
DIGITS = 6
SKEW_STEPS = 1
MIN_KEY_BYTES = 16
ALERT_AT = 4                              # TotpGate.TOTP_ALERT_AT
HARD_LOCK_AT = 10                         # TotpGate.TOTP_HARD_LOCK_AT
STATE_FILENAME = "totp-state.json"
_EVIDENCE_LABEL = b"jarvis command-channel step-up evidence v1"
_CODE = re.compile(r"^[0-9]{6}$")


class StepUpRefused(Exception):
    """outcome is one of: no_seed, no_code, bad_code, replay, hard_locked, state_error."""

    def __init__(self, outcome: str, message: str, locked_count: int = 0):
        super().__init__(message)
        self.outcome = outcome
        self.locked_count = locked_count


# ------------------------------------------------------------------ seed / code


def decode_seed(seed: str) -> Optional[bytes]:
    """Byte-for-byte the rule of teams_channel.decode_totp_seed."""
    s = re.sub(r"[\s-]", "", seed or "").upper().rstrip("=")
    if not s or not re.fullmatch(r"[A-Z2-7]+", s):
        return None
    try:
        key = base64.b32decode(s + "=" * (-len(s) % 8))
    except (ValueError, TypeError):
        return None
    return key if len(key) >= MIN_KEY_BYTES else None


def totp_code(key: bytes, counter: int, digits: int = DIGITS) -> str:
    mac = hmac.new(key, struct.pack(">Q", counter), hashlib.sha1).digest()
    off = mac[-1] & 0x0F
    value = struct.unpack(">I", mac[off:off + 4])[0] & 0x7FFFFFFF
    return str(value % (10 ** digits)).zfill(digits)


_KEY: Optional[bytes] = None


def load_key() -> Optional[bytes]:
    """The seed key, from JARVIS_TEAMS_TOTP_SEED, cached for the life of the process.
    None when no valid seed is available: every caller fails closed on None."""
    global _KEY
    if _KEY is None:
        k = decode_seed(os.environ.get(SEED_ENV, ""))
        if k is not None:
            _KEY = k
    return _KEY


def forget_key() -> None:
    """Drop the cached key (seed rotation; tests)."""
    global _KEY
    _KEY = None


# ------------------------------------------------------------------ state file


def state_path() -> Path:
    raw = os.environ.get(STATE_ENV)
    if raw:
        return Path(raw)
    base = os.environ.get("LOCALAPPDATA") or str(Path.home() / "AppData" / "Local")
    return Path(base) / "jarvis" / "teams" / STATE_FILENAME


def eastern_date(epoch: float) -> str:
    """Same rule as teams_channel._us_eastern_date (US DST since 2007, no tzdata)."""
    utc = _dt.datetime.fromtimestamp(epoch, tz=_dt.timezone.utc)
    y = utc.year
    mar_first_sun = 1 + (6 - _dt.date(y, 3, 1).weekday()) % 7
    nov_first_sun = 1 + (6 - _dt.date(y, 11, 1).weekday()) % 7
    dst_start = _dt.datetime(y, 3, mar_first_sun + 7, 7, tzinfo=_dt.timezone.utc)
    dst_end = _dt.datetime(y, 11, nov_first_sun, 6, tzinfo=_dt.timezone.utc)
    offset = -4 if dst_start <= utc < dst_end else -5
    return (utc + _dt.timedelta(hours=offset)).date().isoformat()


class _FileLock:
    """Exclusive lock on <path>; the OS drops it if the holder dies."""

    def __init__(self, path: Path, timeout: float = 10.0):
        self.path, self.timeout, self.fh = path, timeout, None

    def __enter__(self) -> "_FileLock":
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
                    raise TimeoutError(f"could not lock {self.path}")
                time.sleep(0.02)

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


def _load(p: Path) -> dict:
    """TotpGate._load's rules: missing = fresh; unreadable / corrupt / malformed = error."""
    try:
        raw = p.read_bytes()
    except FileNotFoundError:
        return {"last_counter": -1, "locked_day": "", "locked_count": 0}
    except OSError as e:
        raise StepUpRefused("state_error", f"step-up state unreadable ({type(e).__name__})") from None
    try:
        st = json.loads(raw.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        raise StepUpRefused("state_error", "step-up state is corrupt") from None
    if (not isinstance(st, dict) or type(st.get("last_counter")) is not int
            or not isinstance(st.get("locked_day"), str)
            or type(st.get("locked_count")) is not int or st["locked_count"] < 0):
        raise StepUpRefused("state_error", "step-up state is malformed")
    return st


def _save(p: Path, st: dict) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=p.name + ".", suffix=".tmp", dir=str(p.parent))
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(json.dumps(st, sort_keys=True).encode("utf-8"))
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, p)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def read_state(path: Optional[Path] = None) -> dict:
    """Read-only view (claim() re-checks a recorded step against last_counter)."""
    p = path or state_path()
    with _FileLock(p.with_name(p.name + ".lock")):
        return _load(p)


# ------------------------------------------------------------------ verify


def _matching_step(key: bytes, code: str, now: float) -> Optional[int]:
    t = int(now // STEP_S)
    hit = None
    for ctr in range(t - SKEW_STEPS, t + SKEW_STEPS + 1):
        if ctr >= 0 and hmac.compare_digest(totp_code(key, ctr), code):
            hit = ctr                     # ascending, so the highest match wins (as TotpGate)
    return hit


def _lock_out(p: Path, st: dict, outcome: str, message: str, now: float) -> StepUpRefused:
    day = eastern_date(now)
    if st.get("locked_day") != day:
        st["locked_day"], st["locked_count"] = day, 0
    st["locked_count"] += 1
    try:
        _save(p, st)
    except OSError:
        pass                              # the refusal stands either way
    return StepUpRefused(outcome, f"{message} (Locked {st['locked_count']} today ET)", st["locked_count"])


def verify_and_spend(code: Any, now: Optional[float] = None, key: Optional[bytes] = None,
                     path: Optional[Path] = None) -> int:
    """Verify a 6-digit code and spend its step. Returns the step. Raises
    StepUpRefused otherwise; every refusal except no_seed/state_error is
    counted in the shared Locked tally first."""
    now = time.time() if now is None else float(now)
    key = key if key is not None else load_key()
    if not key:
        raise StepUpRefused("no_seed", f"no step-up seed ({SEED_ENV}) in this process; failing closed")
    p = path or state_path()
    with _FileLock(p.with_name(p.name + ".lock")):
        st = _load(p)
        if st["locked_day"] == eastern_date(now) and st["locked_count"] >= HARD_LOCK_AT:
            raise _lock_out(p, st, "hard_locked", "step-up hard-locked for the rest of the ET day", now)
        if not isinstance(code, str) or not _CODE.match(code.strip()):
            raise _lock_out(p, st, "no_code", "a fresh 6-digit step-up code is required", now)
        step = _matching_step(key, code.strip(), now)
        if step is None:
            raise _lock_out(p, st, "bad_code", "step-up code does not verify", now)
        if step <= st["last_counter"]:
            raise _lock_out(p, st, "replay", "step-up code already spent (single use, shared with the Teams unlock)",
                            now)
        st["last_counter"] = step
        try:
            _save(p, st)                  # spend BEFORE reporting success
        except OSError as e:
            raise StepUpRefused("state_error", f"could not persist the spent step ({type(e).__name__})") from None
        return step


# ------------------------------------------------------------------ evidence


def _evidence_key(key: bytes) -> bytes:
    return hmac.new(key, _EVIDENCE_LABEL, hashlib.sha256).digest()


def evidence(key: bytes, purpose: str, fields: dict) -> str:
    body = json.dumps({"purpose": purpose, "v": 1, **fields}, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":")).encode("utf-8")
    return hmac.new(_evidence_key(key), body, hashlib.sha256).hexdigest()


def evidence_ok(key: Optional[bytes], purpose: str, fields: dict, mac: Any) -> bool:
    if not key or not isinstance(mac, str) or len(mac) != 64:
        return False
    return hmac.compare_digest(evidence(key, purpose, fields), mac)
