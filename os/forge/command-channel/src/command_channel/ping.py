"""Urgent-ping policy: deterministic rules -> PING or BATCH, plus the outbox.

SELF-CONTAINED ON PURPOSE: this file imports nothing from its package, because
apply.py installs it byte-for-byte into jarvis-voice as jarvis_voice/cc_ping.py,
where the bus `escalate` handler calls route_escalation(). Keep it that way.

No model, no network. The Teams proactive sender does not exist yet (PLAN.md
blocker 3), so a PING lands as one JSON file in <state>/outbox/pings/ and a
BATCH as one line in <state>/outbox/batch.jsonl, which the morning brief reads.

Who may page through quiet hours (ultron P2-6). The bus is unauthenticated and
noisy by history (130 P0s in 4 months, 119 from chairman, the same nag daily),
so severity alone doesn't page at night. Only ultron P0s (`p0-security`, which
matches `from_in`) and code-generated kill trips break quiet hours. On top of
the policy, route() dedupes: a bus id is routed once ever (a lost cursor
replays the whole bus), the same (from, surface) pages at most once per rule's
dedupe_hours, an escalation older than STALE_ESCALATION_H is batched, and no
sender pages more than max_pings_per_hour_per_sender under the global
max_pings_per_hour. `from` is self-asserted: these limits cut honest noise,
they authenticate nothing, and nothing is DROPPED except an exact bus-id repeat.

Event shapes (closed vocabulary, `kind` selects):
  {"kind": "escalation", "severity": "P0".."P3", "from", "surface", "headline", "brief", "bus_id", "ts"}
  {"kind": "tape", "metric": "spx_intraday_move_pct"|"vix_level"|"us10y_move_bp", "value": float}
  {"kind": "calendar_conflict", "starts_at": ISO-8601 with zone, "title"}
  {"kind": "reply", "from": "<address or id>", "channel", "summary"}
  {"kind": "kill_trip", "lane", "lanes", "reason"}   <- always PING, never deduped or capped
  {"kind": "stepup_lockout", "reason"}               <- always PING (someone may be guessing codes)
"""
from __future__ import annotations

import datetime as _dt
import hashlib
import json
import os
import re
import secrets
import tempfile
import time
from pathlib import Path
from typing import Any, Optional

PING, BATCH, DUPLICATE = "PING", "BATCH", "DUPLICATE"
KINDS = ("escalation", "tape", "calendar_conflict", "reply", "kill_trip", "stepup_lockout")
UNCONDITIONAL = ("kill_trip", "stepup_lockout")
STALE_ESCALATION_H = 2
DEFAULT_MAX_PER_HOUR = 6
DEFAULT_MAX_PER_SENDER = 2
_UTC = _dt.timezone.utc
_SLUG = re.compile(r"^[a-z0-9][a-z0-9-]{0,63}$")


class PolicyError(Exception):
    pass


# ------------------------------------------------------------------ paths


def _repo_root() -> Optional[Path]:
    for parent in Path(__file__).resolve().parents:
        if (parent / ".git").exists() or (parent / "os" / "forge" / "command-channel").is_dir():
            return parent
    return None


def _state_dir() -> Path:
    raw = os.environ.get("JARVIS_CC_STATE")
    if raw:
        base = Path(raw).resolve()
    else:
        lad = os.environ.get("LOCALAPPDATA")
        if not lad:
            raise PolicyError("LOCALAPPDATA unset and JARVIS_CC_STATE not given")
        base = (Path(lad) / "jarvis" / "command-channel").resolve()
    repo = _repo_root()
    if repo is not None:                  # ultron P3-4: headlines must never land in the pushed repo
        try:
            base.relative_to(repo.resolve())
        except ValueError:
            pass
        else:
            raise PolicyError(f"state dir {base} is inside the repo; refusing")
    return base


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


class _Lock:
    """Exclusive lock on <path> (ultron P3-2: unlocked appends tear on Windows)."""

    def __init__(self, path: Path, timeout: float = 20.0):
        self.path, self.timeout, self.fh = path, timeout, None

    def __enter__(self) -> "_Lock":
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
        fi = r["when"].get("from_in")
        if fi is not None and not (isinstance(fi, list) and all(isinstance(x, str) for x in fi)):
            raise PolicyError(f"rule {r['id']}: from_in must be a list of sender slugs")
        dh = r.get("dedupe_hours")
        if dh is not None and (isinstance(dh, bool) or not isinstance(dh, (int, float)) or dh < 0):
            raise PolicyError(f"rule {r['id']}: dedupe_hours must be a non-negative number")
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
    if kind in UNCONDITIONAL:
        return True
    if kind == "escalation":
        if str(ev.get("severity", "")).strip().upper() not in [s.upper() for s in when.get("severity_in", [])]:
            return False
        if "from_in" in when:
            return str(ev.get("from", "")).strip().lower() in [s.lower() for s in when["from_in"]]
        return True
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
    """-> {"action": PING|BATCH, "rule": <id>, "reason": str}. Deterministic and
    pure: rules are tried in file order, first match wins, default BATCH. Quiet
    hours demote a PING to BATCH unless the rule is a breakthrough rule. Kill
    trips and step-up lockouts are PING no matter what the file says."""
    now = now or _now()
    if not isinstance(event, dict) or event.get("kind") not in KINDS:
        raise PolicyError(f"event kind must be one of {KINDS}")
    if event["kind"] in UNCONDITIONAL:
        return {"action": PING, "rule": event["kind"].replace("_", "-"), "reason": "always pings"}
    pol = policy if policy is not None else load_policy()
    prio, prio_err = load_priority_contacts() if event["kind"] == "reply" else (set(), None)
    for rule in pol["rules"]:
        if _matches(rule["when"], event, now, prio):
            if rule["action"] == PING and in_quiet_hours(pol, now) \
                    and rule["id"] not in pol["quiet_hours"]["breakthrough_rules"]:
                return {"action": BATCH, "rule": f"quiet-hours({rule['id']})",
                        "reason": "matched a ping rule inside quiet hours; batched to the brief"}
            return {"action": rule["action"], "rule": rule["id"], "reason": rule.get("note", ""),
                    **({"dedupe_hours": rule["dedupe_hours"]} if "dedupe_hours" in rule else {})}
    return {"action": BATCH, "rule": "default",
            "reason": prio_err or "no rule matched"}


# ------------------------------------------------------------------ outbox


def _ping_files_last_hour(outdir: Path, now: _dt.datetime) -> list[Path]:
    """PING files enqueued in the hour before `now`, by the timestamp in their
    name (not mtime, so the count follows the evaluator's clock). A name that
    doesn't parse counts (fail toward fewer pages, never more)."""
    if not outdir.is_dir():
        return []
    cutoff = now - _dt.timedelta(hours=1)
    out = []
    for p in outdir.glob("*.json"):
        try:
            t = _dt.datetime.strptime(p.name[:16], "%Y%m%dT%H%M%SZ").replace(tzinfo=_UTC)
        except ValueError:
            out.append(p)
            continue
        if cutoff <= t <= now:
            out.append(p)
    return out


def _sender(event: dict) -> str:
    return str(event.get("from") or event.get("kind") or "?").strip().lower()[:64]


def _sender_count(files: list[Path], sender: str) -> int:
    n = 0
    for p in files:
        try:
            ev = json.loads(p.read_text(encoding="utf-8")).get("event") or {}
        except Exception:
            n += 1                       # unreadable counts against everyone (fewer pages)
            continue
        if ev.get("kind") not in UNCONDITIONAL and _sender(ev) == sender:
            n += 1
    return n


def _load_seen(base: Path) -> dict:
    try:
        s = json.loads((base / "seen.json").read_text(encoding="utf-8"))
        if isinstance(s, dict) and isinstance(s.get("bus_ids"), dict) and isinstance(s.get("pairs"), dict):
            return s
    except FileNotFoundError:
        pass
    except Exception:
        pass                              # a corrupt file resets dedupe; caps still bound the pages
    return {"bus_ids": {}, "pairs": {}}


def _parse(ts: Any) -> Optional[_dt.datetime]:
    try:
        t = _dt.datetime.fromisoformat(str(ts).replace("Z", "+00:00"))
    except Exception:
        return None
    return t.astimezone(_UTC) if t.tzinfo else None


def _demote(decision: dict, rule: str, reason: str) -> dict:
    return {"action": BATCH, "rule": f"{rule}({decision.get('rule')})", "reason": reason}


def route(event: dict, now: Optional[_dt.datetime] = None) -> dict:
    """Evaluate, dedupe, rate-cap, enqueue. If the policy can't be read the event
    still goes out as a PING (rule evaluator-error), under the default caps: a
    broken policy file must not silently swallow a P0, nor page all night."""
    now = now or _now()
    base = _state_dir() / "outbox"
    pings = base / "pings"
    kind = event.get("kind") if isinstance(event, dict) else None
    with _Lock(base / "outbox.lock"):
        pol = None
        try:
            pol = load_policy() if kind not in UNCONDITIONAL else None
            decision = evaluate(event, now, pol)
        except PolicyError as exc:
            decision = {"action": PING, "rule": "evaluator-error", "reason": str(exc)}
        seen = _load_seen(base)
        pair = None
        if kind == "escalation":
            bid = str(event.get("bus_id") or "")
            if bid and bid in seen["bus_ids"]:
                return {"action": DUPLICATE, "rule": "dedupe-bus-id",
                        "reason": "this bus message was already routed", "outbox": None}
            sent_at = _parse(event.get("ts"))
            pair = f"{_sender(event)}|{str(event.get('surface', ''))[:120]}"
            if decision["action"] == PING and sent_at is not None \
                    and now - sent_at > _dt.timedelta(hours=STALE_ESCALATION_H):
                decision = _demote(decision, "stale", f"escalation is older than {STALE_ESCALATION_H}h (bus replay?)")
            dh = decision.get("dedupe_hours")
            last = _parse(seen["pairs"].get(pair))
            if decision["action"] == PING and dh and last is not None and now - last < _dt.timedelta(hours=dh):
                decision = _demote(decision, "dedupe", f"same sender and surface paged within {dh}h")
        if decision["action"] == PING and kind not in UNCONDITIONAL:
            cap = (pol or {}).get("max_pings_per_hour", DEFAULT_MAX_PER_HOUR)
            per = (pol or {}).get("max_pings_per_hour_per_sender", DEFAULT_MAX_PER_SENDER)
            recent = _ping_files_last_hour(pings, now)
            if isinstance(cap, int) and len(recent) >= cap:
                decision = _demote(decision, "rate-cap", f"more than {cap} pings in the last hour")
            elif isinstance(per, int) and _sender_count(recent, _sender(event)) >= per:
                decision = _demote(decision, "sender-cap", f"more than {per} pings from this sender in the last hour")
        rec = {"ts_utc": now.isoformat(timespec="seconds"),
               "ts_et": _eastern(now).isoformat(timespec="seconds"),
               "decision": {k: v for k, v in decision.items() if k != "dedupe_hours"}, "event": event}
        data = json.dumps(rec, ensure_ascii=False, sort_keys=True)
        if decision["action"] == PING:
            out = pings / (now.strftime("%Y%m%dT%H%M%SZ") + "-" + secrets.token_hex(4) + ".json")
            _atomic_write(out, (data + "\n").encode("utf-8"))
        else:
            base.mkdir(parents=True, exist_ok=True)
            out = base / "batch.jsonl"
            with open(out, "ab") as f:
                f.write(data.encode("utf-8") + b"\n")
                f.flush()
                os.fsync(f.fileno())
        if kind == "escalation":
            if event.get("bus_id"):
                seen["bus_ids"][str(event["bus_id"])] = now.isoformat(timespec="seconds")
            if decision["action"] == PING and pair:
                seen["pairs"][pair] = now.isoformat(timespec="seconds")
            _atomic_write(base / "seen.json", json.dumps(seen, sort_keys=True).encode("utf-8"))
    return {**rec["decision"], "outbox": str(out)}


def route_escalation(msg: dict) -> dict:
    """Bus hook: agent.escalate message -> event -> route(). Only the fields the
    policy reads are copied, each as a capped string (the bus is writable by
    every agent, so nothing here is trusted beyond its literal value)."""
    def s(k: str, cap: int = 500) -> str:
        v = msg.get(k, "")
        return (v if isinstance(v, str) else json.dumps(v, ensure_ascii=False))[:cap]
    ev = {"kind": "escalation", "severity": s("severity", 8), "from": s("from", 64),
          "surface": s("surface", 120), "headline": s("headline", 300), "brief": s("brief", 300),
          "bus_id": s("id", 80), "ts": s("ts", 40),
          "digest": hashlib.sha256(json.dumps(msg, sort_keys=True, default=str).encode("utf-8")).hexdigest()}
    return route(ev)


# ------------------------------------------------------------------ Teams text


def teams_text(rec: dict, restricted: bool) -> str:
    """The text a Phase B proactive sender may put on Teams for one outbox record.
    restricted (Seton Hall, or any tenant Kenneth doesn't own): a fixed-vocabulary
    line with no headline, reason, title or summary (ultron P2-7). Owned: plus
    the capped detail."""
    ev = rec.get("event") or {}
    kind = ev.get("kind")
    frm = str(ev.get("from", "")).strip().lower()
    frm = frm if _SLUG.match(frm) else "unknown sender"
    sev = str(ev.get("severity", "")).strip().upper()
    sev = sev if sev in ("P0", "P1", "P2", "P3") else "P?"
    if kind == "kill_trip":
        names = [x for x in (ev.get("lanes") or [ev.get("lane")]) if isinstance(x, str) and _SLUG.match(x)]
        head, detail = f"KILL TRIP: {', '.join(names) or 'a lane'}", ev.get("reason")
    elif kind == "stepup_lockout":
        head, detail = "Step-up lockout threshold reached", ev.get("reason")
    elif kind == "escalation":
        head, detail = f"{sev} escalation from {frm}", ev.get("headline")
    elif kind == "tape":
        head, detail = "Market move past a ping threshold", f"{ev.get('metric')} {ev.get('value')}"
    elif kind == "calendar_conflict":
        head, detail = "Calendar conflict within 24h", ev.get("title")
    elif kind == "reply":
        head, detail = "Reply from a priority contact", ev.get("summary")
    else:
        head, detail = "Alert", None
    if restricted or not detail:
        return head + ". Details on the box (cockpit, tailnet)." if restricted else head
    return f"{head}: {str(detail)[:300]}"
