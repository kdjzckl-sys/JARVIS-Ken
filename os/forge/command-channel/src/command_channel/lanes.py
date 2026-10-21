"""Lane controls: kill switches, caps counted from the ledger, kill conditions as code.

Lanes: autoreply-email, autoreply-teams, linkedin-exec. A future executor calls
check(lane) before EVERY action; approval loosens none of this.

Fail-closed rules:
  * Kill switch = <state>/lanes/<lane>.kill. Present = killed. If its existence
    cannot be determined (permission error, state dir missing), the lane is
    treated as killed.
  * A lane is off until enabled with an ultron audit file on record
    (<state>/lanes/<lane>.enabled). "Nothing goes live before its ultron audit."
  * Caps are counted from the LEDGER on the America/New_York day, never from
    gate ALLOWs, and only after the ledger chain verifies. A broken chain refuses.
      auto-reply   10/day COMBINED across email + Teams (config may lower, never raise)
      linkedin     <=5/day for 30 days from its first live action, and never above
                   manual_baseline_per_day (required, with a source note). Missing
                   baseline = refuse.
  * A day over cap is itself a kill condition: check() trips the lane.
  * linkedin-exec kill is PERMANENT: clear() needs a board decision file under
    decisions/ that post-dates the trip. An auto-reply kill reverts the lane to
    drafts-only; clear() needs Kenneth's explicit confirmation and a reason.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Optional

from . import common as c
from . import ledger
from . import ping

AUTOREPLY = ("autoreply-email", "autoreply-teams")
AUTOREPLY_HARD_CAP = 10
LINKEDIN_HARD_CAP = 5
LINKEDIN_RAMP_DAYS = 30

LINKEDIN_KILL_EVENTS = frozenset({"checkpoint", "captcha", "warning", "restriction", "over_cap"})
AUTOREPLY_KILL_EVENTS = frozenset({"unauthorized_commitment", "excluded_class_reply",
                                   "injection_reply", "over_cap"})

DECISIONS = c.REPO / "decisions"
AUDIT_DIRS = (c.REPO / "os" / "forge" / "audits", c.REPO / "JARVIS" / "wiki" / "raw" / "agents" / "ultron")


class LaneError(Exception):
    pass


@dataclass
class Check:
    lane: str
    allowed: bool
    mode: str                      # live | drafts-only | manual-only | off
    reasons: list[str] = field(default_factory=list)
    count_today: Optional[int] = None
    cap: Optional[int] = None

    def as_dict(self) -> dict:
        return self.__dict__.copy()


def _lane(lane: str) -> str:
    if lane not in c.LANES:
        raise LaneError(f"unknown lane {lane!r}; lanes are {c.LANES}")
    return lane


def _dir() -> Path:
    return c.sub("lanes")


def kill_path(lane: str) -> Path:
    return _dir() / f"{_lane(lane)}.kill"


def enabled_path(lane: str) -> Path:
    return _dir() / f"{_lane(lane)}.enabled"


def _exists(p: Path) -> Optional[bool]:
    """True / False, or None if it cannot be determined."""
    try:
        os.stat(p)
        return True
    except FileNotFoundError:
        return False
    except OSError:
        return None


def is_killed(lane: str) -> tuple[bool, str]:
    try:
        st = _exists(kill_path(lane))
    except Exception as exc:  # state dir unresolvable / unsafe
        return True, f"lane state unreadable ({exc}); treated as killed"
    if st is None:
        return True, "kill switch state unreadable; treated as killed"
    if st:
        info = read_kill(lane)
        return True, f"kill switch down: {info.get('reason', '(unreadable kill file)')}"
    return False, ""


def read_kill(lane: str) -> dict:
    try:
        return json.loads(kill_path(lane).read_text(encoding="utf-8"))
    except Exception:
        return {}


def _killed_mode(lane: str) -> str:
    return "manual-only" if lane == "linkedin-exec" else "drafts-only"


def load_config() -> dict:
    p = _dir() / "config.json"
    if not p.exists():
        return {}
    return json.loads(p.read_text(encoding="utf-8-sig"))


def _rec_day_et(r: dict) -> Optional[str]:
    try:
        return c.to_eastern(c.parse_ts(r.get("ts_utc"))).date().isoformat()
    except Exception:
        return None


def _transported(lanes: tuple[str, ...]) -> list[dict]:
    return [r for r in ledger.records() if r.get("lane") in lanes and r.get("outcome") in ledger.TRANSPORTED]


def count_today(lanes: tuple[str, ...], now: Optional[dt.datetime] = None) -> int:
    """Distinct actions that may have gone out today (ET). CLICKING then SENT for
    the same approval counts once; a record that has no approval_id counts by
    its own line hash."""
    day = c.et_day(now)
    keys = set()
    for r in _transported(lanes):
        d = _rec_day_et(r)
        if d is None or d == day:          # an undatable record counts against today
            keys.add(r.get("approval_id") or r.get("sha256"))
    return len(keys)


def first_live_action(lane: str) -> Optional[dt.datetime]:
    ts = []
    for r in _transported((lane,)):
        try:
            ts.append(c.parse_ts(r.get("ts_utc")))
        except Exception:
            continue
    return min(ts) if ts else None


def cap_for(lane: str, now: Optional[dt.datetime] = None) -> tuple[Optional[int], list[str]]:
    """-> (cap, problems). cap None means the lane must refuse."""
    cfg = load_config()
    if lane in AUTOREPLY:
        want = (cfg.get("autoreply") or {}).get("daily_cap", AUTOREPLY_HARD_CAP)
        if not isinstance(want, int) or isinstance(want, bool) or want < 0:
            return None, ["autoreply.daily_cap is not a non-negative integer"]
        return min(want, AUTOREPLY_HARD_CAP), []
    li = cfg.get("linkedin-exec") or {}
    base = li.get("manual_baseline_per_day")
    src = li.get("baseline_source")
    if not isinstance(base, int) or isinstance(base, bool) or base < 0:
        return None, ["linkedin-exec.manual_baseline_per_day is missing; the lane refuses until "
                      "Kenneth's manual volume is recorded"]
    if not isinstance(src, str) or len(src.strip()) < 10:
        return None, ["linkedin-exec.baseline_source (where the manual baseline came from) is missing"]
    first = first_live_action(lane)
    now = now or c.now_utc()
    ramp = first is None or (now - first) < dt.timedelta(days=LINKEDIN_RAMP_DAYS)
    ceiling = LINKEDIN_HARD_CAP
    if not ramp:
        after = li.get("cap_after_day30")
        if isinstance(after, int) and not isinstance(after, bool) and after >= 0 \
                and isinstance(li.get("cap_after_day30_decision"), str):
            ceiling = after
    return min(ceiling, base), []


def check(lane: str, now: Optional[dt.datetime] = None, enforce: bool = True) -> Check:
    """The executor's pre-action gate. Every refusal carries its reason.
    enforce=False (status / the brief) reports an over-cap day without tripping.
    Any error while reading state is a refusal, never an exception that an
    executor might catch too broadly."""
    lane = _lane(lane)
    try:
        return _check(lane, now or c.now_utc(), enforce)
    except Exception as exc:
        return Check(lane, False, "off", [f"lane state error ({type(exc).__name__}: {exc}); refusing"])


def _check(lane: str, now: dt.datetime, enforce: bool) -> Check:
    killed, why = is_killed(lane)
    if killed:
        return Check(lane, False, _killed_mode(lane), [why])
    en = _exists(enabled_path(lane))
    if en is not True:
        return Check(lane, False, "off", ["lane not enabled: no ultron audit recorded "
                                          "(cc.py lane enable --audit <file>)" if en is False
                                          else "enable state unreadable"])
    v = ledger.verify()
    if not v.ok:
        return Check(lane, False, "off", [f"actions ledger chain broken at line {v.first_break}: "
                                          f"{v.reason}; caps cannot be trusted"])
    cap, problems = cap_for(lane, now)
    if cap is None:
        return Check(lane, False, "off", problems)
    group = AUTOREPLY if lane in AUTOREPLY else (lane,)
    n = count_today(group, now)
    if n > cap:
        if not enforce:
            return Check(lane, False, "live", [f"OVER CAP ({n}/{cap}); next check() trips the lane"], n, cap)
        trip(lane, f"day over cap: {n} actions today against a cap of {cap}", actor="lanes.check",
             event="over_cap")
        return Check(lane, False, _killed_mode(lane), [f"over cap ({n}/{cap}); lane tripped"], n, cap)
    if n >= cap:
        return Check(lane, False, "live", [f"daily cap reached ({n}/{cap}, ET day)"], n, cap)
    return Check(lane, True, "live", [], n, cap)


# ------------------------------------------------------------------ kill


def trip(lane: str, reason: str, actor: str = "lanes", event: Optional[str] = None) -> dict:
    """Drop the kill switch, write a KILL_TRIP ledger line, queue an URGENT ping.
    Order matters: the switch goes down first; a ledger or outbox failure after
    that is reported, never allowed to leave the lane live."""
    lane = _lane(lane)
    now = c.now_utc()
    kp = kill_path(lane)
    first = {"lane": lane, "reason": str(reason)[:500], "event": event, "actor": actor,
             "ts_utc": c.iso(now), "permanent": lane == "linkedin-exec", "mode": _killed_mode(lane)}
    created = c.create_exclusive(kp, (json.dumps(first, indent=2) + "\n").encode("utf-8"))
    errors: list[str] = []
    _history({"op": "trip", "lane": lane, "reason": first["reason"], "event": event, "actor": actor,
              "ts_utc": c.iso(now), "first_trip": created})
    try:
        ledger.append({"lane": lane, "channel": c.LANE_CHANNEL[lane], "actor": actor,
                       "approved_by": f"policy:{lane}", "outcome": "KILL_TRIP",
                       "trigger": event or "manual", "note": first["reason"], "ts_utc": c.iso(now)})
    except Exception as exc:
        errors.append(f"ledger: {exc}")
    try:
        ping.route({"kind": "kill_trip", "lane": lane, "reason": first["reason"]}, now)
    except Exception as exc:
        errors.append(f"ping: {exc}")
    return {"lane": lane, "killed": True, "first_trip": created, "errors": errors}


def kill_event(lane: str, event: str, detail: str = "") -> dict:
    """Kill conditions as code. The executor reports what it saw; this decides.
    An event this lane doesn't recognise still trips (fail closed)."""
    lane = _lane(lane)
    known = LINKEDIN_KILL_EVENTS if lane == "linkedin-exec" else AUTOREPLY_KILL_EVENTS
    label = event if event in known else f"unrecognized kill event {event!r}"
    return trip(lane, f"{label}{': ' + detail if detail else ''}", actor="kill_event", event=event)


def _history(rec: dict) -> None:
    try:
        c.append_line_fsync(_dir() / "history.jsonl", json.dumps(rec, ensure_ascii=False, sort_keys=True))
    except Exception:
        pass


_DECISION_NAME = re.compile(r"^(\d{4}-\d{2}-\d{2})-[a-z0-9-]+\.md$")


def clear(lane: str, reason: str, board_decision: Optional[str] = None,
          confirmed_by_kenneth: bool = False) -> dict:
    lane = _lane(lane)
    kp = kill_path(lane)
    if not kp.exists():
        raise LaneError(f"{lane} is not killed")
    info = read_kill(lane)
    try:
        tripped = c.parse_ts(info.get("ts_utc"))
    except Exception:
        raise LaneError("kill file unreadable; cannot establish when it tripped. Fix by hand.") from None
    if not isinstance(reason, str) or len(reason.strip()) < 10:
        raise LaneError("a reason of at least 10 characters is required")
    if lane == "linkedin-exec":
        if not board_decision:
            raise LaneError("linkedin-exec kill is permanent: clearing needs --board-decision <decisions/...md>")
        p = Path(board_decision)
        if not p.is_absolute():
            p = c.REPO / p
        p = p.resolve()
        try:
            p.relative_to(DECISIONS.resolve())
        except ValueError:
            raise LaneError(f"{p} is not under {DECISIONS}") from None
        if not p.is_file():
            raise LaneError(f"board decision {p} does not exist")
        m = _DECISION_NAME.match(p.name)
        if not m:
            raise LaneError(f"{p.name} is not a dated decision file (YYYY-MM-DD-slug.md)")
        trip_day = c.to_eastern(tripped).date().isoformat()
        if m.group(1) < trip_day:
            raise LaneError(f"decision is dated {m.group(1)}, before the trip on {trip_day}")
        mtime = dt.datetime.fromtimestamp(p.stat().st_mtime, c.UTC)
        if mtime <= tripped:
            raise LaneError("decision file was last written before the trip; it cannot be the board's answer to it")
        if "linkedin" not in p.read_text(encoding="utf-8", errors="replace").lower():
            raise LaneError("decision file does not mention LinkedIn")
        auth = f"board:decisions/{p.relative_to(DECISIONS.resolve()).as_posix()}"
    else:
        if not confirmed_by_kenneth:
            raise LaneError("clearing an auto-reply kill needs Kenneth's explicit confirmation")
        auth = "kenneth"
    os.replace(kp, kp.with_name(kp.name + f".cleared-{c.now_utc().strftime('%Y%m%dT%H%M%SZ')}"))
    _history({"op": "clear", "lane": lane, "reason": reason.strip(), "authority": auth,
              "ts_utc": c.iso(c.now_utc()), "tripped_at": info.get("ts_utc")})
    return {"lane": lane, "cleared": True, "authority": auth}


def enable(lane: str, audit_file: str) -> dict:
    lane = _lane(lane)
    p = Path(audit_file)
    if not p.is_absolute():
        p = c.REPO / p
    p = p.resolve()
    if not any(_under(p, d) for d in AUDIT_DIRS):
        raise LaneError(f"{p} is not under an ultron audit folder ({', '.join(str(d) for d in AUDIT_DIRS)})")
    if not p.is_file():
        raise LaneError(f"audit file {p} does not exist")
    rec = {"lane": lane, "audit": str(p), "audit_sha256": c.sha256_hex(p.read_bytes()),
           "ts_utc": c.iso(c.now_utc())}
    c.atomic_write_json(enabled_path(lane), rec)
    _history({"op": "enable", **rec})
    return rec


def disable(lane: str, reason: str) -> dict:
    lane = _lane(lane)
    ep = enabled_path(lane)
    if ep.exists():
        ep.unlink()
    _history({"op": "disable", "lane": lane, "reason": reason, "ts_utc": c.iso(c.now_utc())})
    return {"lane": lane, "enabled": False}


def _under(p: Path, d: Path) -> bool:
    try:
        p.relative_to(d.resolve())
        return True
    except ValueError:
        return False


def status(now: Optional[dt.datetime] = None) -> list[dict]:
    """Read-only: never trips, never writes."""
    out = []
    for lane in c.LANES:
        killed = is_killed(lane)[0]
        d = check(lane, now, enforce=False).as_dict()
        d["kill"] = read_kill(lane) if killed else None
        out.append(d)
    return out
