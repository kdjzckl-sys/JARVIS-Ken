"""Actions ledger: append-only JSONL, hash-chained, fsync on every write.

Each line is one JSON object carrying `prev_sha256` (the previous line's
`sha256`, or 64 zeros for the first line) and its own `sha256`: the sha256 of
the canonical bytes of the record WITHOUT its `sha256` field. `verify` walks the
chain and reports the first break. A chain break means the counts the lanes'
caps are computed from cannot be trusted, so lanes.check() refuses on one.

Path: <state>/ledger/actions.jsonl (Class A: exact text and recipients).
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterator, Optional

from . import common as c

GENESIS = "0" * 64
OUTCOMES = ("CLICKING", "SENT", "UNCONFIRMED", "FAILED", "REFUSED", "KILL_TRIP")
# Outcomes that mean "this may have reached the recipient". Caps count these.
TRANSPORTED = ("CLICKING", "SENT", "UNCONFIRMED")

_APPROVED_BY = re.compile(
    r"^(aad:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"
    r"|policy:[a-z0-9][a-z0-9-]{0,63}"
    r"|ratified-lane:decisions/[0-9]{4}-[0-9]{2}-[0-9]{2}-[a-z0-9-]+\.md"
    r"|none)$")

FIELDS = ("ts_utc", "ts_et", "lane", "channel", "actor", "as_identity", "recipient", "text",
          "text_sha256", "trigger", "approved_by", "approval_id", "outcome", "kind", "note",
          "source")


class LedgerError(Exception):
    pass


def path() -> Path:
    return c.sub("ledger") / "actions.jsonl"


def _lock_path() -> Path:
    return c.sub("ledger") / "actions.lock"


def line_sha(rec: dict) -> str:
    body = {k: v for k, v in rec.items() if k != "sha256"}
    return c.sha256_hex(c.canonical_bytes(body))


def _last_sha(p: Path) -> str:
    if not p.exists() or p.stat().st_size == 0:
        return GENESIS
    with open(p, "rb") as f:
        f.seek(0, 2)
        size = f.tell()
        block = min(size, 1 << 16)
        while True:
            f.seek(size - block)
            tail = f.read(block)
            stripped = tail.rstrip(b"\n")
            nl = stripped.rfind(b"\n")
            if nl >= 0 or block == size:
                last = stripped[nl + 1:] if nl >= 0 else stripped
                break
            block = min(size, block * 2)
    if not tail.endswith(b"\n"):
        raise LedgerError("ledger's last line is partial (crash mid-write?); run verify, refusing to append")
    try:
        rec = json.loads(last.decode("utf-8"))
    except Exception as exc:
        raise LedgerError(f"ledger's last line is unparseable: {exc}") from None
    sha = rec.get("sha256")
    if not isinstance(sha, str) or line_sha(rec) != sha:
        raise LedgerError("ledger's last line does not hash to its own sha256; refusing to append")
    return sha


def _validate(rec: dict) -> None:
    unknown = set(rec) - set(FIELDS)
    if unknown:
        raise LedgerError(f"unknown ledger fields: {sorted(unknown)}")
    if rec.get("outcome") not in OUTCOMES:
        raise LedgerError(f"outcome {rec.get('outcome')!r} not in {OUTCOMES}")
    if not c.is_slug(rec.get("lane")):
        raise LedgerError(f"lane {rec.get('lane')!r} is not a slug")
    ab = rec.get("approved_by")
    if not isinstance(ab, str) or not _APPROVED_BY.match(ab):
        raise LedgerError(f"approved_by {ab!r} is not aad:<guid> | policy:<lane> | ratified-lane:<decision> | none")
    text = rec.get("text")
    if text is not None:
        if not isinstance(text, str):
            raise LedgerError("text must be a string or null")
        want = c.sha256_hex(text.encode("utf-8"))
        if rec.get("text_sha256") != want:
            raise LedgerError("text_sha256 does not match text")


def append(fields: dict[str, Any]) -> dict:
    """Append one record. Fills ts and text_sha256; validates; chains; fsyncs."""
    rec = {k: v for k, v in fields.items() if v is not None or k in ("text", "recipient")}
    t = c.now_utc()
    rec.setdefault("ts_utc", c.iso(t))
    rec.setdefault("ts_et", c.to_eastern(c.parse_ts(rec["ts_utc"])).isoformat(timespec="seconds"))
    if isinstance(rec.get("text"), str) and "text_sha256" not in rec:
        rec["text_sha256"] = c.sha256_hex(rec["text"].encode("utf-8"))
    for k in FIELDS:
        rec.setdefault(k, None)
    rec.pop("sha256", None)
    _validate(rec)
    p = path()
    with c.FileLock(_lock_path()):
        rec["prev_sha256"] = _last_sha(p)
        rec["sha256"] = line_sha(rec)
        c.append_line_fsync(p, json.dumps(rec, ensure_ascii=False, sort_keys=True))
    return rec


@dataclass
class VerifyResult:
    ok: bool
    lines: int
    first_break: Optional[int]
    reason: str


def verify(p: Optional[Path] = None) -> VerifyResult:
    p = p or path()
    if not p.exists():
        return VerifyResult(True, 0, None, "empty ledger")
    raw = p.read_bytes()
    if raw and not raw.endswith(b"\n"):
        n = raw.count(b"\n") + 1
        return VerifyResult(False, n, n, "last line is partial (no trailing newline)")
    prev = GENESIS
    n = 0
    for n, line in enumerate(raw.split(b"\n")[:-1] if raw else [], 1):
        try:
            rec = json.loads(line.decode("utf-8"))
        except Exception as exc:
            return VerifyResult(False, n, n, f"unparseable: {exc}")
        if not isinstance(rec, dict):
            return VerifyResult(False, n, n, "not an object")
        if rec.get("prev_sha256") != prev:
            return VerifyResult(False, n, n, "prev_sha256 does not link to the previous line")
        if rec.get("sha256") != line_sha(rec):
            return VerifyResult(False, n, n, "line content does not hash to its sha256 (edited?)")
        prev = rec["sha256"]
    return VerifyResult(True, n, None, "chain intact")


def records(p: Optional[Path] = None) -> Iterator[dict]:
    """Parsed records; an unparseable line is skipped. Callers that make
    security decisions must verify() first (lanes.check does), which refuses on
    any such line."""
    p = p or path()
    if not p.exists():
        return
    with open(p, "rb") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                r = json.loads(line.decode("utf-8"))
            except Exception:
                continue
            if isinstance(r, dict):
                yield r


def source_keys(p: Optional[Path] = None) -> set[tuple[str, str]]:
    keys: set[tuple[str, str]] = set()
    for r in records(p):
        s = r.get("source")
        if isinstance(s, dict) and s.get("importer") and s.get("record_id"):
            keys.add((str(s["importer"]), str(s["record_id"])))
    return keys
