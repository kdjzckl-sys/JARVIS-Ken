"""Lane controls: kill switches, caps counted from the ledger, kill conditions as code.

Lanes: autoreply-email, autoreply-teams, linkedin-exec. Executors never call
check() themselves: approvals.execute() runs it under the lane-group lock
(ultron P1-2). Approval loosens none of this.

Fail-closed rules:
  * Killed = <state>/lanes/<lane>.kill exists, OR the verified ledger's last
    KILL_TRIP for the lane is later than its last VALID KILL_CLEAR (ultron
    P2-1). Either source says killed -> killed. A ledger that doesn't verify ->
    killed. A KILL_CLEAR is valid only with step-up evidence (an HMAC under the
    TOTP seed) bound to the exact KILL_TRIP line it clears, so neither deleting
    a .kill file nor appending a hand-written clear row brings a lane back.
  * Auto-reply email + Teams are ONE gate (Gate 1): a trip on either kills
    both, a clear clears both (ultron P2-4). The cap is combined too.
  * A lane is off until enabled by an ultron audit carrying the line
    `cc-enable: <lane> manifest=<sha256 of MANIFEST.sha256>`, and check()
    refuses while the live build differs from that manifest (ultron P2-3).
  * Caps are counted from the LEDGER on the America/New_York day, only after
    the chain (and its off-box anchors) verify.
      auto-reply   10/day COMBINED across email + Teams (config may lower, never raise)
      linkedin     <=5/day for 30 days from its first live action, and never above
                   the MEASURED manual baseline: the median per active ET day of
                   Kenneth's manual LinkedIn actions in the 14 days before the lane
                   went live, read from a repo log (ultron P2-5). After day 30 the
                   ceiling moves only through a CAP_RAISE ledger line backed by a
                   board decision and a step-up.
  * A day over cap is itself a kill condition: check() trips the lane.
  * Clearing ANY kill needs a fresh step-up code. linkedin-exec's kill is
    PERMANENT: clearing also needs a decisions/ file that post-dates the trip and
    carries `**Board:** board/runs/<id>` (the run must exist) and
    `**Ratified by:** Kenneth`. An auto-reply kill reverts Gate 1 to drafts-only;
    clearing it needs Kenneth's confirmation and a reason as well.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import re
import statistics
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Optional

from . import common as c
from . import ledger
from . import ping
from . import stepup

AUTOREPLY = ("autoreply-email", "autoreply-teams")
AUTOREPLY_HARD_CAP = 10
LINKEDIN_HARD_CAP = 5
LINKEDIN_RAMP_DAYS = 30
BASELINE_DAYS = 14

LINKEDIN_KILL_EVENTS = frozenset({"checkpoint", "captcha", "warning", "restriction", "over_cap"})
AUTOREPLY_KILL_EVENTS = frozenset({"unauthorized_commitment", "excluded_class_reply",
                                   "injection_reply", "over_cap"})

DECISIONS = c.REPO / "decisions"
BOARD_RUNS = c.REPO / "board" / "runs"
BASELINE_ROOT = c.REPO
MANIFEST_PATH = c.CC_ROOT / "MANIFEST.sha256"
AUDIT_DIRS = (c.REPO / "os" / "forge" / "audits", c.REPO / "JARVIS" / "wiki" / "raw" / "agents" / "ultron")

ENABLE_LINE = re.compile(r"^cc-enable:[ \t]*(?P<lane>[a-z0-9-]+)[ \t]+manifest=(?P<sha>[0-9a-f]{64})[ \t]*$", re.M)
BOARD_LINE = re.compile(r"^\*\*Board:\*\*[ \t]*board/runs/(?P<run>[A-Za-z0-9][A-Za-z0-9._-]{0,127})/?[ \t]*$", re.M)
RATIFIED_LINE = re.compile(r"^\*\*Ratified by:\*\*[ \t]*Kenneth\b", re.M)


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


def group_of(lane: str) -> tuple[str, ...]:
    return AUTOREPLY if lane in AUTOREPLY else (lane,)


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


# ------------------------------------------------------------------ step-up


def spend_stepup(code: Any, purpose: str) -> int:
    """Verify + spend one TOTP step on the counter shared with the Teams unlock.
    Raises stepup.StepUpRefused. At the Teams alert threshold it queues the
    same kind of urgent ping a kill trip gets: someone may be guessing codes."""
    try:
        return stepup.verify_and_spend(code, now=c.now_utc().timestamp())
    except stepup.StepUpRefused as exc:
        if exc.locked_count == stepup.ALERT_AT:
            try:
                ping.route({"kind": "stepup_lockout", "reason": f"{exc.locked_count} step-up refusals today ET "
                                                                f"(last: {purpose}, {exc.outcome})"}, c.now_utc())
            except Exception:
                pass
        raise


# ------------------------------------------------------------------ kill state


def _rows() -> list[dict]:
    return list(ledger.records())


def _clear_fields(lane: str, step: int, clears: str, authority: str) -> dict:
    return {"lane": lane, "totp_step": step, "clears": clears, "authority": authority}


def _ledger_kill(lane: str) -> tuple[bool, str]:
    """From the verified chain: is the last KILL_TRIP for `lane` cleared by a
    valid KILL_CLEAR that names that exact trip line?"""
    v = ledger.verify()
    if not v.ok:
        return True, (f"actions ledger chain broken at line {v.first_break}: {v.reason}; "
                      f"kill state and caps cannot be trusted")
    key = stepup.load_key()
    last_trip: Optional[tuple[int, dict]] = None
    cleared = True
    unverifiable = False
    for i, r in enumerate(_rows(), 1):
        if r.get("lane") != lane:
            continue
        if r.get("outcome") == "KILL_TRIP":
            last_trip, cleared = (i, r), False
        elif r.get("outcome") == "KILL_CLEAR" and last_trip is not None and not cleared:
            m = ledger.CLEAR_NOTE.match(r.get("note") or "")
            if not m or m.group("clears") != last_trip[1].get("sha256"):
                continue
            if key is None:
                unverifiable = True
                continue
            if stepup.evidence_ok(key, "kill-clear",
                                  _clear_fields(lane, int(m.group("step")), m.group("clears"),
                                                str(r.get("approved_by"))), m.group("mac")):
                cleared, unverifiable = True, False
    if last_trip is None or cleared:
        return False, ""
    why = f"KILL_TRIP at ledger line {last_trip[0]} ({str(last_trip[1].get('note') or '')[:200]})"
    if unverifiable:
        why += "; a clear exists but this process has no step-up key to verify it"
    return True, why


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
    try:
        return _ledger_kill(lane)
    except Exception as exc:
        return True, f"kill state in the ledger unreadable ({type(exc).__name__}: {exc}); treated as killed"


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


# ------------------------------------------------------------------ manifest binding


def manifest_state() -> tuple[Optional[str], Optional[str]]:
    """-> (sha256 of MANIFEST.sha256, None) when every pinned file still matches
    it, else (None, why). The audit pins this hash, so it names the build."""
    try:
        raw = MANIFEST_PATH.read_bytes()
    except OSError as exc:
        return None, f"MANIFEST.sha256 unreadable ({type(exc).__name__})"
    root = MANIFEST_PATH.parent
    for n, line in enumerate(raw.decode("ascii", errors="replace").splitlines(), 1):
        if not line.strip():
            continue
        parts = line.split("  ", 1)
        if len(parts) != 2 or len(parts[0]) != 64:
            return None, f"MANIFEST.sha256 line {n} is malformed"
        try:
            actual = hashlib.sha256((root / parts[1].strip()).read_bytes()).hexdigest()
        except OSError:
            return None, f"pinned file {parts[1].strip()} is missing"
        if actual != parts[0].lower():
            return None, f"{parts[1].strip()} has drifted from MANIFEST.sha256 (code changed since it was frozen)"
    return hashlib.sha256(raw).hexdigest(), None


# ------------------------------------------------------------------ caps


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


def _under(p: Path, d: Path) -> bool:
    try:
        p.relative_to(d.resolve())
        return True
    except ValueError:
        return False


def measured_baseline(src: Any, now: dt.datetime, first: Optional[dt.datetime]) -> tuple[Optional[int], str]:
    """Median manual LinkedIn actions per ACTIVE ET day over the BASELINE_DAYS
    before the lane's first live action (before today if it never went live).
    Pinned to the pre-automation window so automation can't feed its own ceiling.
    Rows: JSON objects with channel "linkedin" and a zoned timestamp in
    sent_at | ts. -> (baseline, "") or (None, why)."""
    if not isinstance(src, str) or not src.strip():
        return None, ("linkedin-exec.baseline_source is missing: it must name a repo log of Kenneth's manual "
                      "LinkedIn actions; the lane refuses until his manual volume is measured")
    p = Path(src)
    p = (p if p.is_absolute() else BASELINE_ROOT / p).resolve()
    if not _under(p, BASELINE_ROOT):
        return None, f"baseline_source {src} is outside the repo"
    if p.suffix != ".jsonl" or not p.is_file():
        return None, f"baseline_source {src} is not an existing .jsonl log"
    end = c.to_eastern(first or now).date()
    days = {(end - dt.timedelta(days=k)).isoformat(): 0 for k in range(1, BASELINE_DAYS + 1)}
    for line in p.read_text(encoding="utf-8-sig", errors="replace").splitlines():
        try:
            r = json.loads(line)
            if str(r.get("channel", "")).strip().lower() != "linkedin":
                continue
            d = c.to_eastern(c.parse_ts(r.get("sent_at") or r.get("ts"))).date().isoformat()
        except Exception:
            continue
        if d in days:
            days[d] += 1
    active = [n for n in days.values() if n > 0]
    if not active:
        return None, (f"baseline log {src} has no manual LinkedIn actions in the {BASELINE_DAYS} ET days before "
                      f"{end.isoformat()}; the lane refuses")
    return int(statistics.median(active)), ""


def _raise_fields(lane: str, cap: int, step: int, decision: str) -> dict:
    return {"lane": lane, "cap": cap, "totp_step": step, "decision": decision}


def raised_cap(lane: str) -> Optional[int]:
    """The last CAP_RAISE for `lane` whose step-up evidence verifies."""
    key = stepup.load_key()
    got = None
    for r in _rows():
        if r.get("lane") != lane or r.get("outcome") != "CAP_RAISE":
            continue
        m = ledger.RAISE_NOTE.match(r.get("note") or "")
        if m and stepup.evidence_ok(key, "cap-raise", _raise_fields(lane, int(m.group("cap")), int(m.group("step")),
                                                                    str(r.get("approved_by"))), m.group("mac")):
            got = int(m.group("cap"))
    return got


def cap_for(lane: str, now: Optional[dt.datetime] = None) -> tuple[Optional[int], list[str]]:
    """-> (cap, problems). cap None means the lane must refuse."""
    cfg = load_config()
    now = now or c.now_utc()
    if lane in AUTOREPLY:
        want = (cfg.get("autoreply") or {}).get("daily_cap", AUTOREPLY_HARD_CAP)
        if not isinstance(want, int) or isinstance(want, bool) or want < 0:
            return None, ["autoreply.daily_cap is not a non-negative integer"]
        return min(want, AUTOREPLY_HARD_CAP), []
    li = cfg.get("linkedin-exec") or {}
    first = first_live_action(lane)
    base, why = measured_baseline(li.get("baseline_source"), now, first)
    if base is None:
        return None, [why]
    typed = li.get("manual_baseline_per_day")
    if typed is not None:
        if not isinstance(typed, int) or isinstance(typed, bool) or typed < 0:
            return None, ["linkedin-exec.manual_baseline_per_day must be a non-negative integer (it can only lower)"]
        base = min(base, typed)
    ramp = first is None or (now - first) < dt.timedelta(days=LINKEDIN_RAMP_DAYS)
    ceiling = LINKEDIN_HARD_CAP
    if not ramp:
        raised = raised_cap(lane)
        if raised is not None:
            ceiling = raised
    return min(ceiling, base), []


# ------------------------------------------------------------------ check


def check(lane: str, now: Optional[dt.datetime] = None, enforce: bool = True) -> Check:
    """The pre-action gate (run by approvals.execute under the lane-group lock).
    Every refusal carries its reason. enforce=False (status / the brief) reports
    an over-cap day without tripping. Any error while reading state is a
    refusal, never an exception that an executor might catch too broadly."""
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
    rec = json.loads(enabled_path(lane).read_text(encoding="utf-8"))
    live, problem = manifest_state()
    if live is None or rec.get("manifest_sha256") != live:
        return Check(lane, False, "off", ["the build changed since the audit that enabled this lane "
                                          f"({problem or 'MANIFEST.sha256 differs'}); needs a new ultron "
                                          f"audit with a cc-enable line"])
    v = ledger.verify()
    if not v.ok:
        return Check(lane, False, "off", [f"actions ledger chain broken at line {v.first_break}: "
                                          f"{v.reason}; caps cannot be trusted"])
    cap, problems = cap_for(lane, now)
    if cap is None:
        return Check(lane, False, "off", problems)
    n = count_today(group_of(lane), now)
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
    """Drop the kill switch on the lane's whole gate (both auto-reply channels
    for either), write a KILL_TRIP line per lane, queue ONE urgent ping, anchor
    the chain off-box. Order matters: switches go down first; a ledger, outbox
    or anchor failure after that is reported, never allowed to leave a lane live."""
    lane = _lane(lane)
    now = c.now_utc()
    reason = str(reason)[:500]
    errors: list[str] = []
    created_first = False
    for ln in group_of(lane):
        info = {"lane": ln, "reason": reason if ln == lane else f"{lane} tripped (one gate): {reason}"[:500],
                "event": event, "actor": actor, "ts_utc": c.iso(now), "permanent": ln == "linkedin-exec",
                "mode": _killed_mode(ln)}
        created = c.create_exclusive(kill_path(ln), (json.dumps(info, indent=2) + "\n").encode("utf-8"))
        created_first = created_first or (created and ln == lane)
        _history({"op": "trip", "lane": ln, "reason": info["reason"], "event": event, "actor": actor,
                  "ts_utc": c.iso(now), "first_trip": created})
        try:
            ledger.append({"lane": ln, "channel": c.LANE_CHANNEL[ln], "actor": actor,
                           "approved_by": f"policy:{ln}", "outcome": "KILL_TRIP",
                           "trigger": event or "manual", "note": info["reason"], "ts_utc": c.iso(now)})
        except Exception as exc:
            errors.append(f"ledger ({ln}): {exc}")
    try:
        ping.route({"kind": "kill_trip", "lane": lane, "lanes": list(group_of(lane)), "reason": reason}, now)
    except Exception as exc:
        errors.append(f"ping: {exc}")
    try:
        ledger.anchor(now)
    except Exception as exc:
        errors.append(f"anchor: {exc}")
    return {"lane": lane, "lanes": list(group_of(lane)), "killed": True, "first_trip": created_first,
            "errors": errors}


def kill_event(lane: str, event: str, detail: str = "") -> dict:
    """Kill conditions as code. The executor reports what it saw; this decides.
    An event this lane doesn't recognise still trips (fail closed)."""
    lane = _lane(lane)
    known = LINKEDIN_KILL_EVENTS if lane == "linkedin-exec" else AUTOREPLY_KILL_EVENTS
    label = event if event in known else f"unrecognized kill event {event!r}"
    return trip(lane, f"{label}{': ' + detail if detail else ''}", actor="kill_event", event=event)


def _history(rec: dict) -> None:
    try:
        c.append_line_locked(_dir() / "history.jsonl", json.dumps(rec, ensure_ascii=False, sort_keys=True))
    except Exception:
        pass


_DECISION_NAME = re.compile(r"^(\d{4}-\d{2}-\d{2})-[a-z0-9-]+\.md$")


def validate_board_decision(board_decision: Optional[str], after: Optional[dt.datetime]) -> str:
    """A decisions/ file that is a ratified board verdict on LinkedIn. -> 'board:decisions/<name>'.
    after: the file must be dated on/after that ET day and written after it."""
    if not board_decision:
        raise LaneError("needs --board-decision <decisions/YYYY-MM-DD-*.md> from a board run")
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
    if not m or p.parent != DECISIONS.resolve():
        raise LaneError(f"{p.name} is not a dated decision file (decisions/YYYY-MM-DD-slug.md)")
    if after is not None:
        trip_day = c.to_eastern(after).date().isoformat()
        if m.group(1) < trip_day:
            raise LaneError(f"decision is dated {m.group(1)}, before the trip on {trip_day}")
        mtime = dt.datetime.fromtimestamp(p.stat().st_mtime, c.UTC)
        if mtime <= after:
            raise LaneError("decision file was last written before the trip; it cannot be the board's answer to it")
    text = p.read_text(encoding="utf-8", errors="replace")
    if "linkedin" not in text.lower():
        raise LaneError("decision file does not mention LinkedIn")
    b = BOARD_LINE.search(text)
    if not b or set(b.group("run")) <= {"."}:
        raise LaneError("decision file carries no '**Board:** board/runs/<id>' line; a /decide note is not a board")
    run = (BOARD_RUNS / b.group("run")).resolve()
    if not _under(run, BOARD_RUNS) or not run.is_dir():
        raise LaneError(f"board run board/runs/{b.group('run')} does not exist")
    if not RATIFIED_LINE.search(text):
        raise LaneError("decision file carries no '**Ratified by:** Kenneth' line")
    return f"board:decisions/{p.name}"


def _last_trip(lane: str) -> Optional[dict]:
    last = None
    for r in _rows():
        if r.get("lane") == lane and r.get("outcome") == "KILL_TRIP":
            last = r
    return last


def _tripped_at(lane: str) -> dt.datetime:
    for ln in (lane, *group_of(lane)):
        info = read_kill(ln)
        try:
            return c.parse_ts(info.get("ts_utc"))
        except Exception:
            pass
        r = _last_trip(ln)
        if r is not None:
            try:
                return c.parse_ts(r.get("ts_utc"))
            except Exception:
                pass
    raise LaneError("cannot establish when the lane tripped (no readable kill file or KILL_TRIP line). Fix by hand.")


def clear(lane: str, reason: str, step_up: Any = None, board_decision: Optional[str] = None,
          confirmed_by_kenneth: bool = False) -> dict:
    """Clear a kill. A clear is a decision: step-up, then a KILL_CLEAR ledger line
    per lane of the gate, THEN the kill files move aside. Cheap checks run
    before the code is spent, so a bad board file doesn't burn a code."""
    lane = _lane(lane)
    group = group_of(lane)
    if not any(is_killed(ln)[0] for ln in group):
        raise LaneError(f"{lane} is not killed")
    tripped = _tripped_at(lane)
    if not isinstance(reason, str) or len(reason.strip()) < 10:
        raise LaneError("a reason of at least 10 characters is required")
    if lane == "linkedin-exec":
        auth = validate_board_decision(board_decision, tripped)
    else:
        if not confirmed_by_kenneth:
            raise LaneError("clearing an auto-reply kill needs Kenneth's explicit confirmation")
        auth = "stepup:kenneth"
    try:
        step = spend_stepup(step_up, f"kill-clear {lane}")
    except stepup.StepUpRefused as exc:
        raise LaneError(f"step-up refused: {exc}") from None
    key = stepup.load_key()
    for ln in group:
        r = _last_trip(ln)
        clears = r.get("sha256") if r else ledger.GENESIS
        mac = stepup.evidence(key, "kill-clear", _clear_fields(ln, step, clears, auth))
        ledger.append({"lane": ln, "channel": c.LANE_CHANNEL[ln], "actor": "lanes.clear", "approved_by": auth,
                       "outcome": "KILL_CLEAR", "trigger": "clear",
                       "note": f"totp-step={step}; clears={clears}; evidence={mac}; reason: {reason.strip()[:300]}"})
    stamp = c.now_utc().strftime('%Y%m%dT%H%M%SZ')
    for ln in group:
        kp = kill_path(ln)
        if kp.exists():
            os.replace(kp, kp.with_name(kp.name + f".cleared-{stamp}"))
        _history({"op": "clear", "lane": ln, "reason": reason.strip(), "authority": auth, "totp_step": step,
                  "ts_utc": c.iso(c.now_utc()), "tripped_at": c.iso(tripped)})
    return {"lane": lane, "lanes": list(group), "cleared": True, "authority": auth, "totp_step": step}


def raise_cap(lane: str, cap: int, board_decision: str, step_up: Any = None) -> dict:
    """The day-30 raise for linkedin-exec: a board-ratified decision plus a
    step-up, recorded as a CAP_RAISE ledger line. Takes effect only after the
    30-day ramp, and never above the measured baseline."""
    lane = _lane(lane)
    if lane != "linkedin-exec":
        raise LaneError("only linkedin-exec has a day-30 raise; auto-reply's ceiling is fixed at 10")
    if not isinstance(cap, int) or isinstance(cap, bool) or not 0 <= cap <= 999:
        raise LaneError("cap must be an integer 0..999")
    auth = validate_board_decision(board_decision, None)
    try:
        step = spend_stepup(step_up, f"cap-raise {lane}")
    except stepup.StepUpRefused as exc:
        raise LaneError(f"step-up refused: {exc}") from None
    mac = stepup.evidence(stepup.load_key(), "cap-raise", _raise_fields(lane, cap, step, auth))
    rec = ledger.append({"lane": lane, "channel": c.LANE_CHANNEL[lane], "actor": "lanes.raise_cap",
                         "approved_by": auth, "outcome": "CAP_RAISE", "trigger": "day30-raise",
                         "note": f"cap={cap}; totp-step={step}; evidence={mac}"})
    return {"lane": lane, "cap": cap, "authority": auth, "totp_step": step, "ledger_sha256": rec["sha256"]}


def enable(lane: str, audit_file: str) -> dict:
    """Enable a lane from an ultron audit that names it AND the current build:
    a line `cc-enable: <lane> manifest=<sha256 of MANIFEST.sha256>`."""
    lane = _lane(lane)
    p = Path(audit_file)
    if not p.is_absolute():
        p = c.REPO / p
    p = p.resolve()
    if not any(_under(p, d) for d in AUDIT_DIRS):
        raise LaneError(f"{p} is not under an ultron audit folder ({', '.join(str(d) for d in AUDIT_DIRS)})")
    if not p.is_file():
        raise LaneError(f"audit file {p} does not exist")
    live, problem = manifest_state()
    if live is None:
        raise LaneError(f"the build does not match its own manifest ({problem}); refreeze and re-audit first")
    text = p.read_text(encoding="utf-8", errors="replace")
    lines = [(m.group("lane"), m.group("sha")) for m in ENABLE_LINE.finditer(text)]
    if (lane, live) not in lines:
        named = [ln for ln, _ in lines]
        raise LaneError(f"audit carries no 'cc-enable: {lane} manifest={live}' line"
                        + (f" (it enables {named} or another build)" if named else
                           " (an audit without one enables nothing)"))
    rec = {"lane": lane, "audit": str(p), "audit_sha256": c.sha256_hex(p.read_bytes()),
           "manifest_sha256": live, "ts_utc": c.iso(c.now_utc())}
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


def status(now: Optional[dt.datetime] = None) -> list[dict]:
    """Read-only: never trips, never writes."""
    out = []
    for lane in c.LANES:
        killed = is_killed(lane)[0]
        d = check(lane, now, enforce=False).as_dict()
        d["kill"] = read_kill(lane) if killed else None
        out.append(d)
    return out
