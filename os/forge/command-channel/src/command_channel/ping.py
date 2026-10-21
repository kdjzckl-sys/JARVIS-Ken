"""Urgent-ping policy: deterministic rules -> PING or BATCH, plus the outbox.

SELF-CONTAINED ON PURPOSE: this file imports nothing from its package, because
apply.py installs it byte-for-byte into jarvis-voice as jarvis_voice/cc_ping.py,
where the bus `escalate` handler calls route_escalation(). Keep it that way.

No model, no network. The Teams proactive sender does not exist yet (PLAN.md
blocker 3), so a PING lands as one JSON file in <state>/outbox/pings/ and a
BATCH as one line in <state>/outbox/batch.jsonl, which the morning brief reads.

Event shapes (closed vocabulary, `kind` selects):
  {"kind": "escalation", "severity": "P0".."P3", "from", "surface", "headline", "brief"}
  {"kind": "tape", "metric": "spx_intraday_move_pct"|"vix_level"|"us10y_move_bp", "value": float}
  {"kind": "calendar_conflict", "starts_at": ISO-8601 with zone, "title"}
  {"kind": "reply", "from": "<address or id>", "channel", "summary"}
  {"kind": "kill_trip", "lane", "reason"}   <- always PING, policy file or not
"""
from __future__ import annotations

import datetime as _dt
import hashlib
import json
import os
import secrets
import tempfile
from pathlib import Path
from typing import Any, Optional

PING, BATCH = "PING", "BATCH"
KINDS = ("escalation", "tape", "calendar_conflict", "reply", "kill_trip")
_UTC = _dt.timezone.utc


class PolicyError(Exception):
    pass


# ------------------------------------------------------------------ paths


def _state_dir() -> Path:
    raw = os.environ.get("JARVIS_CC_STATE")
    if raw:
        return Path(raw).resolve()
    lad = os.environ.get("LOCALAPPDATA")
    if not lad:
        raise PolicyError("LOCALAPPDATA unset and JARVIS_CC_STATE not given")
    return (Path(lad) / "jarvis" / "command-channel").resolve()


def policy_path() -> Path:
    """JARVIS_CC_POLICY, else the repo copy found by walking up from this file
    (works from src/command_channel/ and from jarvis-voice/jarvis_voice/)."""
    env = os.environ.get("JARVIS_CC_POLICY")
    if env:
        return Path(env)
    rel = Path("os") / "forge" / "command-channel" / "config" / "ping_policy.json"
    for parent in Path(__file__).resolve().parents:
        cand = parent / rel
        if cand.is_file():
            return cand
    raise PolicyError("ping_policy.json not found (set JARVIS_CC_POLICY)")


def _now() -> _dt.datetime:
    return _dt.datetime.now(_UTC)


def _nth_sunday(year: int, month: int, n: int) -> _dt.date:
    d = _dt.date(year, month, 1)
    d += _dt.timedelta(days=(6 - d.weekday()) % 7)
    return d + _dt.timedelta(weeks=n - 1)


def _eastern(t: _dt.datetime) -> _dt.datetime:
    u = t.astimezone(_UTC)
    start = _dt.datetime.combine(_nth_sunday(u.year, 3, 2), _dt.time(7), _UTC)
    end = _dt.datetime.combine(_nth_sunday(u.year, 11, 1), _dt.time(6), _UTC)
    return u.astimezone(_dt.timezone(_dt.timedelta(hours=-4 if start <= u < end else -5)))


def _atomic_write(path: Path, data: bytes) -> None:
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


# ------------------------------------------------------------------ policy


def load_policy(path: Optional[Path] = None) -> dict:
    p = path or policy_path()
    try:
        pol = json.loads(Path(p).read_text(encoding="utf-8-sig"))
    except Exception as exc:
        raise PolicyError(f"policy unreadable: {exc}") from None
    if not isinstance(pol, dict) or not isinstance(pol.get("rules"), list):
        raise PolicyError("policy has no rules list")
    seen = set()
    for r in pol["rules"]:
        if not isinstance(r, dict) or not isinstance(r.get("id"), str) or r.get("action") not in (PING, BATCH):
            raise PolicyError(f"malformed rule: {r!r}")
        if r["id"] in seen:
            raise PolicyError(f"duplicate rule id {r['id']}")
        seen.add(r["id"])
        if not isinstance(r.get("when"), dict) or r["when"].get("kind") not in KINDS:
            raise PolicyError(f"rule {r['id']}: when.kind must be one of {KINDS}")
    qh = pol.get("quiet_hours")
    if not isinstance(qh, dict) or not isinstance(qh.get("breakthrough_rules"), list):
        raise PolicyError("quiet_hours.breakthrough_rules missing")
    for k in ("start", "end"):
        _hhmm(qh.get(k))
    return pol


def _hhmm(s: Any) -> _dt.time:
    if not isinstance(s, str) or len(s) != 5 or s[2] != ":":
        raise PolicyError(f"bad HH:MM {s!r}")
    return _dt.time(int(s[:2]), int(s[3:]))


def in_quiet_hours(pol: dict, now: _dt.datetime) -> bool:
    t = _eastern(now).time()
    start, end = _hhmm(pol["quiet_hours"]["start"]), _hhmm(pol["quiet_hours"]["end"])
    return (t >= start or t < end) if start > end else (start <= t < end)


def load_priority_contacts() -> tuple[set[str], Optional[str]]:
    """<state>/priority_contacts.json: {"contacts": ["a@example.com", ...]}.
    Lives outside the repo (names and addresses). Missing = empty list."""
    p = _state_dir() / "priority_contacts.json"
    if not p.exists():
        return set(), None
    try:
        data = json.loads(p.read_text(encoding="utf-8-sig"))
        return {str(x).strip().lower() for x in data.get("contacts", []) if str(x).strip()}, None
    except Exception as exc:
        return set(), f"priority_contacts.json unreadable: {exc}"


def _num(v: Any) -> Optional[float]:
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return None
    return float(v)


def _matches(when: dict, ev: dict, now: _dt.datetime, prio: set[str]) -> bool:
    if ev.get("kind") != when.get("kind"):
        return False
    kind = when["kind"]
    if kind == "kill_trip":
        return True
    if kind == "escalation":
        return str(ev.get("severity", "")).strip().upper() in [s.upper() for s in when.get("severity_in", [])]
    if kind == "tape":
        if ev.get("metric") != when.get("metric"):
            return False
        v = _num(ev.get("value"))
        if v is None:
            return False
        if "abs_gte" in when:
            return abs(v) >= float(when["abs_gte"])
        if "gte" in when:
            return v >= float(when["gte"])
        return False
    if kind == "calendar_conflict":
        try:
            start = _dt.datetime.fromisoformat(str(ev.get("starts_at")).replace("Z", "+00:00"))
        except Exception:
            return False
        if start.tzinfo is None:
            return False
        hours = (start - now).total_seconds() / 3600.0
        return 0 <= hours < float(when.get("starts_within_hours_lt", 24))
    if kind == "reply":
        if not when.get("from_priority_contact"):
            return False
        return str(ev.get("from", "")).strip().lower() in prio
    return False


def evaluate(event: dict, now: Optional[_dt.datetime] = None, policy: Optional[dict] = None) -> dict:
    """-> {"action": PING|BATCH, "rule": <id>, "reason": str}. Deterministic:
    rules are tried in file order, first match wins, default BATCH. Quiet hours
    demote a PING to BATCH unless the rule is a breakthrough rule. A kill trip
    is PING no matter what the file says."""
    now = now or _now()
    if not isinstance(event, dict) or event.get("kind") not in KINDS:
        raise PolicyError(f"event kind must be one of {KINDS}")
    if event["kind"] == "kill_trip":
        return {"action": PING, "rule": "kill-trip", "reason": "kill-switch trips always ping"}
    pol = policy if policy is not None else load_policy()
    prio, prio_err = load_priority_contacts() if event["kind"] == "reply" else (set(), None)
    for rule in pol["rules"]:
        if _matches(rule["when"], event, now, prio):
            if rule["action"] == PING and in_quiet_hours(pol, now) \
                    and rule["id"] not in pol["quiet_hours"]["breakthrough_rules"]:
                return {"action": BATCH, "rule": f"quiet-hours({rule['id']})",
                        "reason": "matched a ping rule inside quiet hours; batched to the brief"}
            return {"action": rule["action"], "rule": rule["id"], "reason": rule.get("note", "")}
    return {"action": BATCH, "rule": "default",
            "reason": prio_err or "no rule matched"}


# ------------------------------------------------------------------ outbox


def _recent_ping_count(outdir: Path, now: _dt.datetime) -> int:
    if not outdir.is_dir():
        return 0
    """PINGs enqueued in the hour before `now`, by the timestamp in their file
    name (not mtime, so the count follows the evaluator's clock). A name that
    doesn't parse counts (fail toward fewer pages, never more)."""
    cutoff = now - _dt.timedelta(hours=1)
    n = 0
    for p in outdir.glob("*.json"):
        try:
            t = _dt.datetime.strptime(p.name[:16], "%Y%m%dT%H%M%SZ").replace(tzinfo=_UTC)
        except ValueError:
            n += 1
            continue
        if cutoff <= t <= now:
            n += 1
    return n


def enqueue(event: dict, decision: dict, now: Optional[_dt.datetime] = None,
            max_per_hour: Optional[int] = None) -> Path:
    """Write a PING to outbox/pings/<ts>-<rand>.json, a BATCH to outbox/batch.jsonl.
    A PING beyond max_per_hour (kill trips exempt) is demoted to BATCH so one
    noisy agent cannot page Kenneth all night."""
    now = now or _now()
    base = _state_dir() / "outbox"
    pings = base / "pings"
    rec = {"ts_utc": now.isoformat(timespec="seconds"),
           "ts_et": _eastern(now).isoformat(timespec="seconds"),
           "decision": dict(decision), "event": event}
    if decision.get("action") == PING and decision.get("rule") != "kill-trip" and max_per_hour is not None \
            and _recent_ping_count(pings, now) >= max_per_hour:
        rec["decision"] = {"action": BATCH, "rule": f"rate-cap({decision.get('rule')})",
                           "reason": f"more than {max_per_hour} pings in the last hour"}
    data = json.dumps(rec, ensure_ascii=False, sort_keys=True)
    if rec["decision"]["action"] == PING:
        name = now.strftime("%Y%m%dT%H%M%SZ") + "-" + secrets.token_hex(4) + ".json"
        out = pings / name
        _atomic_write(out, (data + "\n").encode("utf-8"))
        return out
    base.mkdir(parents=True, exist_ok=True)
    out = base / "batch.jsonl"
    with open(out, "ab") as f:
        f.write(data.encode("utf-8") + b"\n")
        f.flush()
        os.fsync(f.fileno())
    return out


def route(event: dict, now: Optional[_dt.datetime] = None) -> dict:
    """Evaluate and enqueue. If the policy can't be read, the event still goes
    out as a PING (rule evaluator-error): a broken policy file must not silently
    swallow a P0."""
    now = now or _now()
    try:
        pol = load_policy() if event.get("kind") != "kill_trip" else None
        decision = evaluate(event, now, pol)
        cap = pol.get("max_pings_per_hour") if pol else None
    except PolicyError as exc:
        decision, cap = {"action": PING, "rule": "evaluator-error", "reason": str(exc)}, None
    path = enqueue(event, decision, now, cap if isinstance(cap, int) else None)
    return {**decision, "outbox": str(path)}


def route_escalation(msg: dict) -> dict:
    """Bus hook: agent.escalate message -> event -> route(). Only the fields the
    policy reads are copied, each as a capped string (the bus is writable by
    every agent, so nothing here is trusted beyond its literal value)."""
    def s(k: str, cap: int = 500) -> str:
        v = msg.get(k, "")
        return (v if isinstance(v, str) else json.dumps(v, ensure_ascii=False))[:cap]
    ev = {"kind": "escalation", "severity": s("severity", 8), "from": s("from", 64),
          "surface": s("surface", 120), "headline": s("headline", 300), "brief": s("brief", 300),
          "bus_id": s("id", 80),
          "digest": hashlib.sha256(json.dumps(msg, sort_keys=True, default=str).encode("utf-8")).hexdigest()}
    return route(ev)
