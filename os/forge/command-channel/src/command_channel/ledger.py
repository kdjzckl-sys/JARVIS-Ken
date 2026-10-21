"""Actions ledger: append-only JSONL, hash-chained, fsync on every write.

Each line is one JSON object carrying `prev_sha256` (the previous line's
`sha256`, or 64 zeros for the first line) and its own `sha256`: the sha256 of
the canonical bytes of the record WITHOUT its `sha256` field. `verify` walks the
chain and reports the first break. A chain break means the counts the lanes'
caps are computed from cannot be trusted, so lanes.check() refuses on one.

Path: <state>/ledger/actions.jsonl (Class A: exact text and recipients).

Off-box anchor (ultron P2-2): a prefix of a valid chain is a valid chain, so
truncation verified clean. anchor() writes {date, lines, head_sha256} to
os/forge/command-channel/anchors/YYYY-MM-DD.json, a Class C file the repo's
auto-commit pushes (a digest and a count: no content, no handle to act on).
verify() then also requires every anchor's line count and head to still hold.
Written at each brief build and on every KILL_TRIP.

Kill clears and cap raises (ultron P2-1/P2-5) are ledger lines whose note
carries the consumed TOTP step and an HMAC under the step-up seed
(stepup.evidence). ledger.append() itself can't authenticate anyone, so the
readers (lanes.is_killed, lanes.cap_for) verify that evidence and ignore a
row that fails it.
"""
from __future__ import annotations

import datetime as dt
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterator, Optional

from . import common as c

GENESIS = "0" * 64
OUTCOMES = ("CLICKING", "SENT", "UNCONFIRMED", "FAILED", "REFUSED", "KILL_TRIP", "KILL_CLEAR", "CAP_RAISE")
# Outcomes that mean "this may have reached the recipient". Caps count these.
TRANSPORTED = ("CLICKING", "SENT", "UNCONFIRMED")
MAX_CLOCK_SKEW = dt.timedelta(minutes=5)

_DECISION_REF = r"decisions/[0-9]{4}-[0-9]{2}-[0-9]{2}-[a-z0-9-]+\.md"
_APPROVED_BY = re.compile(
    r"^(aad:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"
    r"|policy:[a-z0-9][a-z0-9-]{0,63}"
    r"|ratified-lane:" + _DECISION_REF +
    r"|board:" + _DECISION_REF +
    r"|stepup:kenneth"
    r"|none)$")
CLEAR_NOTE = re.compile(r"^totp-step=(?P<step>[0-9]{1,15}); clears=(?P<clears>[0-9a-f]{64}); "
                        r"evidence=(?P<mac>[0-9a-f]{64})(?:; (?P<rest>.*))?$", re.S)
RAISE_NOTE = re.compile(r"^cap=(?P<cap>[0-9]{1,3}); totp-step=(?P<step>[0-9]{1,15}); "
                        r"evidence=(?P<mac>[0-9a-f]{64})(?:; (?P<rest>.*))?$", re.S)
_NOTE_RULES = {"KILL_CLEAR": CLEAR_NOTE, "CAP_RAISE": RAISE_NOTE}

# None = automatic: the repo's anchors/ for the real state, <state>/anchors for
# an overridden JARVIS_CC_STATE (tests, scratch runs), which must never write
# into the pushed repo. Tests may also set this to a Path.
ANCHOR_DIR: Optional[Path] = None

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
        raise LedgerError(f"approved_by {ab!r} is not aad:<guid> | policy:<lane> | ratified-lane:<decision> | "
                          f"board:<decision> | stepup:kenneth | none")
    rule = _NOTE_RULES.get(rec.get("outcome"))
    if rule is not None and not (isinstance(rec.get("note"), str) and rule.match(rec["note"])):
        raise LedgerError(f"{rec.get('outcome')} needs a note carrying the step-up step and its evidence")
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
    if "ts_utc" in rec and not (isinstance(rec.get("source"), dict) and rec["source"].get("importer")):
        # ultron P3-3: a caller-chosen timestamp of yesterday would drop a CLICKING
        # out of today's cap. Only an importer replays history.
        try:
            off = abs(c.parse_ts(rec["ts_utc"]) - t)
        except Exception:
            raise LedgerError("ts_utc is not an ISO timestamp with a zone") from None
        if off > MAX_CLOCK_SKEW:
            raise LedgerError(f"ts_utc is {off} away from now; only an importer may write a past timestamp")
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
    head: str = GENESIS


def verify(p: Optional[Path] = None) -> VerifyResult:
    """Walk the chain. For the live ledger (no explicit path) every off-box
    anchor must also still hold: a truncated or rewritten prefix fails here."""
    anchored = p is None
    p = p or path()
    if not p.exists():
        return _check_anchors(VerifyResult(True, 0, None, "empty ledger"), []) if anchored \
            else VerifyResult(True, 0, None, "empty ledger")
    raw = p.read_bytes()
    if raw and not raw.endswith(b"\n"):
        n = raw.count(b"\n") + 1
        return VerifyResult(False, n, n, "last line is partial (no trailing newline)")
    prev = GENESIS
    n = 0
    shas: list[str] = []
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
        shas.append(prev)
    v = VerifyResult(True, n, None, "chain intact", prev)
    return _check_anchors(v, shas) if anchored else v


# ------------------------------------------------------------------ anchors


def anchor_dir() -> Path:
    if ANCHOR_DIR is not None:
        return ANCHOR_DIR
    if c.state_overridden():
        return c.sub("anchors")
    return c.CC_ROOT / "anchors"


def read_anchors() -> list[dict]:
    """Every anchor file. A file that can't be read or is malformed raises: an
    unreadable anchor must fail verification, not be skipped."""
    d = anchor_dir()
    if not d.is_dir():
        return []
    out = []
    for f in sorted(d.glob("*.json")):
        try:
            a = json.loads(f.read_text(encoding="utf-8"))
        except Exception as exc:
            raise LedgerError(f"anchor {f.name} unreadable: {exc}") from None
        if not (isinstance(a, dict) and type(a.get("lines")) is int and a["lines"] >= 0
                and isinstance(a.get("head_sha256"), str) and len(a["head_sha256"]) == 64):
            raise LedgerError(f"anchor {f.name} is malformed")
        out.append({**a, "_file": f.name})
    return out


def _check_anchors(v: VerifyResult, shas: list[str]) -> VerifyResult:
    try:
        anchors = read_anchors()
    except LedgerError as exc:
        return VerifyResult(False, v.lines, v.lines, str(exc), v.head)
    for a in anchors:
        if a["lines"] > v.lines:
            return VerifyResult(False, v.lines, v.lines,
                                f"ledger has {v.lines} lines but anchor {a['_file']} recorded {a['lines']} "
                                f"(truncated?)", v.head)
        want = GENESIS if a["lines"] == 0 else shas[a["lines"] - 1]
        if want != a["head_sha256"]:
            return VerifyResult(False, v.lines, a["lines"] or 1,
                                f"line {a['lines']} does not match anchor {a['_file']} (history rewritten?)", v.head)
    return v


def anchor(now: Optional[dt.datetime] = None) -> dict:
    """Write today's (ET) anchor. Refuses on a broken chain, and refuses to move
    an anchor backwards (fewer lines than today's file already records)."""
    v = verify()
    if not v.ok:
        raise LedgerError(f"chain does not verify ({v.reason}); not anchoring a broken ledger")
    now = now or c.now_utc()
    day = c.et_day(now)
    f = anchor_dir() / f"{day}.json"
    if f.exists():
        try:
            old = json.loads(f.read_text(encoding="utf-8"))
        except Exception as exc:
            raise LedgerError(f"existing anchor {f.name} unreadable: {exc}") from None
        if isinstance(old, dict) and type(old.get("lines")) is int and old["lines"] > v.lines:
            raise LedgerError(f"ledger shrank below today's anchor ({v.lines} < {old['lines']})")
    rec = {"date": day, "lines": v.lines, "head_sha256": v.head, "written_at": c.iso(now)}
    c.atomic_write_json(f, rec)
    return {**rec, "path": str(f)}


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
