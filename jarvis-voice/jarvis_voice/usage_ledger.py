"""Cost-ledger writer for the Python `claude -p` dispatch paths.

The Python twin of bin/lib/usage-ledger.ps1. Same line format, same hash chain,
same Windows named mutex -- so PowerShell and Python writers serialise against
each other rather than racing.

WHY (2026-08-17): runtime/agent-usage.log is what /usage, the /dash AI-OPS panel
and _runner.ps1's budget guard read, but only _runner.ps1 wrote to it. The
PowerShell side was wired the same day; these three Python paths spend on the
same Anthropic budget and were equally invisible:

  * subagent_client.py  -- `claude -p --agent <codename>`, the heavy real-tool
    dispatch behind voice and the agent bus (audits, build-loop).
  * mail_triage_dispatch.py -- hermes-mail triage passes.
  * app_bridge.py -- connector lookups (Calendar/Drive/Gmail read-only).

ATTRIBUTION: lane-suffixed tokens (`agent=ultron-dispatch`), matching the
PowerShell side. Totals become truthful; per-agent DailyBudgetUsd caps in
_runner.ps1 (which compares with -eq) are not silently retuned. See the header
of bin/lib/usage-ledger.ps1 for the full rationale.

THE LOCK IS NOT OPTIONAL. The chain is h(n)=SHA256(h(n-1) + "\n" + line(n)).
Before 08-17 the ledger append was unlocked while the chain append was locked, so
file order and seal order could diverge -- which is exactly what happened at
ledger line 56 on 07-31 and read as "TAMPERING DETECTED" for 17 days. One mutex
spans normalise + append + seal here too.

Every function is best-effort: a ledger failure must never fail the work that
already happened and already cost money.
"""

from __future__ import annotations

import hashlib
import logging
import os
import re
from datetime import datetime
from pathlib import Path
from typing import Any, Mapping, Optional

log = logging.getLogger(__name__)

MUTEX_NAME = "Global\\JarvisLedgerChain"
_MUTEX_TIMEOUT_MS = 5000


def _repo_root() -> Path:
    """<repo>; this file is <repo>/jarvis-voice/jarvis_voice/usage_ledger.py."""
    env = os.environ.get("JARVIS_REPO_ROOT")
    if env:
        return Path(env)
    return Path(__file__).resolve().parents[2]


def _ledger_path(repo_root: Optional[Path] = None) -> Path:
    return (repo_root or _repo_root()) / "runtime" / "agent-usage.log"


def _chain_dir() -> Path:
    local = os.environ.get("LOCALAPPDATA") or str(Path.home() / "AppData" / "Local")
    return Path(local) / "jarvis" / "ledger"


class _NamedMutex:
    """Cross-process, cross-language Windows named mutex.

    Falls back to a no-op if the Win32 call is unavailable (non-Windows, or a
    handle failure). A missing lock degrades to the pre-08-17 behaviour -- worse,
    but never fatal.
    """

    def __init__(self, name: str) -> None:
        self._name = name
        self._handle = None
        self._acquired = False
        self._k32 = None

    def __enter__(self) -> "_NamedMutex":
        try:
            import ctypes
            from ctypes import wintypes

            k32 = ctypes.WinDLL("kernel32", use_last_error=True)
            k32.CreateMutexW.argtypes = [wintypes.LPCVOID, wintypes.BOOL, wintypes.LPCWSTR]
            k32.CreateMutexW.restype = wintypes.HANDLE
            k32.WaitForSingleObject.argtypes = [wintypes.HANDLE, wintypes.DWORD]
            k32.WaitForSingleObject.restype = wintypes.DWORD
            k32.ReleaseMutex.argtypes = [wintypes.HANDLE]
            k32.ReleaseMutex.restype = wintypes.BOOL
            k32.CloseHandle.argtypes = [wintypes.HANDLE]

            handle = k32.CreateMutexW(None, False, self._name)
            if handle:
                self._k32 = k32
                self._handle = handle
                # 0 = signalled, 0x80 = abandoned (previous owner died holding it;
                # we still own it now and must release).
                rc = k32.WaitForSingleObject(handle, _MUTEX_TIMEOUT_MS)
                self._acquired = rc in (0, 0x80)
        except Exception:  # pragma: no cover - platform/handle failure
            self._handle = None
            self._acquired = False
        return self

    def __exit__(self, *exc: Any) -> None:
        try:
            if self._k32 and self._handle:
                if self._acquired:
                    self._k32.ReleaseMutex(self._handle)
                self._k32.CloseHandle(self._handle)
        except Exception:  # pragma: no cover
            pass


def _format_cost(cost: Any) -> str:
    """Match PowerShell's ToString('0.########', InvariantCulture).

    Readers match cost_usd=([0-9.]+): a value in scientific notation or under a
    comma-decimal locale silently reads as 0.
    """
    try:
        c = float(cost)
    except (TypeError, ValueError):
        c = 0.0
    if c < 0 or c != c:  # negative or NaN
        c = 0.0
    s = f"{c:.8f}".rstrip("0").rstrip(".")
    return s or "0"


def _clean(value: Any, max_len: int = 160) -> str:
    """One line, ASCII, no double quotes -- the value goes inside detail="...".

    A newline would split one record into two unparseable ones.
    """
    if value is None:
        return ""
    text = re.sub(r"\s+", " ", str(value)).replace('"', "'").strip()
    text = re.sub(r"[^\x20-\x7E]", "", text)
    return text[:max_len]


def _seal(line: str) -> None:
    """Append h(n)=SHA256(h(n-1)+"\\n"+line) to the chain. Caller holds the mutex."""
    chain_dir = _chain_dir()
    chain_dir.mkdir(parents=True, exist_ok=True)
    chain_path = chain_dir / "agent-usage.chain"

    prev = ""
    if chain_path.exists():
        try:
            existing = [
                ln.strip()
                for ln in chain_path.read_text(encoding="utf-8-sig").splitlines()
                if ln.strip()
            ]
            if existing:
                prev = existing[-1]
        except Exception:
            prev = ""

    digest = hashlib.sha256((prev + "\n" + line).encode("utf-8")).hexdigest()
    with open(chain_path, "a", encoding="utf-8", newline="") as fh:
        fh.write(digest + "\r\n")


def _record_seal_failure(line: str, err: Exception) -> None:
    """Durable notice. A seal that fails only to a log nobody reads is how ledger
    line 56 went unnoticed for 17 days."""
    try:
        chain_dir = _chain_dir()
        chain_dir.mkdir(parents=True, exist_ok=True)
        with open(chain_dir / "seal-failures.log", "a", encoding="utf-8", newline="") as fh:
            fh.write(
                f"{datetime.now():%Y-%m-%dT%H:%M:%S} seal_failed pid={os.getpid()} "
                f'msg="{_clean(err)}" line="{_clean(line)}"\r\n'
            )
    except Exception:
        pass


def write_agent_usage(
    agent: str,
    lane: str,
    status: str = "ok",
    cost_usd: Any = 0.0,
    turns: Any = None,
    duration_ms: Any = None,
    reason: str = "",
    detail: str = "",
    brief: str = "",
    extra: Optional[Mapping[str, Any]] = None,
    repo_root: Optional[Path] = None,
) -> Optional[str]:
    """Append one canonical line to runtime/agent-usage.log and seal it.

    Returns the line written, or None on failure. Never raises.

    FIELD ORDER MATTERS: every reader uses an unanchored `agent=(\\S+)` and takes
    the FIRST match, so agent= must lead. `base=` (not `base_agent=`) for the same
    reason.
    """
    try:
        path = _ledger_path(repo_root)
        path.parent.mkdir(parents=True, exist_ok=True)

        token = f"{agent}-{lane}" if lane else agent
        parts = [f"{datetime.now():%Y-%m-%dT%H:%M:%S}", f"agent={token}", f"status={status}"]
        if reason:
            parts.append(f"reason={reason}")
        parts.append(f"cost_usd={_format_cost(cost_usd)}")
        if turns is not None:
            try:
                parts.append(f"turns={int(turns)}")
            except (TypeError, ValueError):
                pass
        if duration_ms is not None:
            try:
                parts.append(f"duration_ms={int(duration_ms)}")
            except (TypeError, ValueError):
                pass
        parts.append(f"lane={lane}")
        parts.append(f"base={agent}")
        for key, value in (extra or {}).items():
            cleaned = _clean(value, 60).replace(" ", "_")
            if cleaned:
                parts.append(f"{key}={cleaned}")
        if brief:
            parts.append(f"brief={brief}")
        detail_clean = _clean(detail)
        if detail_clean:
            parts.append(f'detail="{detail_clean}"')

        line = " ".join(parts)

        # Seal ONLY the canonical ledger. The chain is one global file; sealing a
        # line appended to some other ledger (a test dir) pushes a hash with no
        # matching record and makes ledger-seal.ps1 -Verify report deleted lines.
        canonical = path.resolve() == _ledger_path().resolve()

        with _NamedMutex(MUTEX_NAME):
            # Add-Content adds no leading newline, so appending to a file whose
            # last line is unterminated GLUES the new record onto it.
            try:
                if path.exists() and path.stat().st_size > 0:
                    with open(path, "rb") as fh:
                        fh.seek(-1, os.SEEK_END)
                        if fh.read(1) not in (b"\n", b"\r"):
                            with open(path, "a", encoding="utf-8", newline="") as out:
                                out.write("\r\n")
            except Exception:
                pass

            with open(path, "a", encoding="utf-8", newline="") as fh:
                fh.write(line + "\r\n")

            if canonical:
                try:
                    _seal(line)
                except Exception as err:  # seal failure must not fail the run
                    log.warning("ledger seal failed (run continues): %s", err)
                    _record_seal_failure(line, err)

        return line
    except Exception as err:
        log.warning("write_agent_usage failed (work continues): %s", err)
        return None


def ledger_from_envelope(
    agent: str,
    lane: str,
    envelope: Optional[Mapping[str, Any]],
    extra: Optional[Mapping[str, Any]] = None,
    repo_root: Optional[Path] = None,
    fallback_detail: str = "",
) -> Optional[str]:
    """Ledger a `claude -p --output-format json` result envelope.

    A missing/unparseable envelope is recorded as an error with cost UNKNOWN
    rather than skipped -- a silent skip is the blind spot this module closes.
    """
    if not envelope:
        return write_agent_usage(
            agent, lane, status="error", reason="envelope_unreadable", cost_usd=0,
            extra=extra, repo_root=repo_root,
            detail=fallback_detail or "no readable result envelope; cost UNKNOWN, not zero",
        )

    is_error = bool(envelope.get("is_error"))
    if is_error:
        # `subtype` is not a reliable error name -- a prompt-too-long failure was
        # observed carrying is_error=true AND subtype="success".
        api_status = envelope.get("api_error_status")
        subtype = envelope.get("subtype")
        if api_status:
            reason = f"api_{api_status}"
        elif subtype and str(subtype) != "success":
            reason = f"api_{subtype}"
        else:
            reason = "api_error"
    else:
        reason = ""

    return write_agent_usage(
        agent,
        lane,
        status="error" if is_error else "ok",
        reason=reason,
        cost_usd=envelope.get("total_cost_usd", 0.0),
        turns=envelope.get("num_turns"),
        duration_ms=envelope.get("duration_ms"),
        detail=_clean(envelope.get("result")) if is_error else "",
        extra=extra,
        repo_root=repo_root,
    )
