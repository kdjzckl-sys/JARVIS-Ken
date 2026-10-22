"""Section builders. Class C: no model, no network, read-only against every source.

Ruling: os/forge/audits/2026-10-21-cockpit-offbox-state-classes.md.

THE RULE EVERY BUILDER FOLLOWS. A section is built field by field from named
fields of a structured source. No record is ever spread, copied or passed
through. Every string that leaves a builder is an enum member chosen by code
(`_enum`), or a timestamp this module formatted (`iso`). If a source is missing
or unreadable, the section is ABSENT ({"source_ts": None, "data": None}): never
zeros, never a partial default.

Free text is read in exactly three places, and none of it can leave:
  - calendar titles: matched against calendar_rules.json to pick a category enum,
  - brief markdown: only heading/bullet SHAPES are counted,
  - agent-usage.log: only the key=value fields named below are parsed.
"""
from __future__ import annotations

import csv
import datetime as dt
import importlib.util
import io
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Optional

try:
    from zoneinfo import ZoneInfo
    ET = ZoneInfo("America/New_York")
except Exception:  # pragma: no cover - tzdata missing; the box has it (os/self/nonneg.py needs it too)
    ET = None

UTC = dt.timezone.utc
HERE = Path(__file__).resolve().parent
CODE_REPO = HERE.parents[3]                     # the JARVIS checkout this exporter ships in
SCHEMA = json.loads((HERE.parent / "schema" / "snapshot.schema.json").read_text(encoding="utf-8"))
DEFS = SCHEMA["$defs"]

OS_IDS = ("auctus", "altego", "career", "forge", "self")
OS_ENUM = tuple(DEFS["os"]["enum"])
AGENT_ENUM = frozenset(DEFS["agent"]["enum"])
LOOP_ENUM = tuple(DEFS["loop_id"]["enum"])
LOOP_STATUS_ENUM = frozenset(DEFS["loop_status"]["enum"])
STAGE_ENUM = tuple(DEFS["stage"]["enum"])
CATEGORY_ENUM = frozenset(DEFS["category"]["enum"])
LANE_ENUM = tuple(DEFS["lane"]["enum"])
LANE_MODE_ENUM = frozenset(DEFS["lane_mode"]["enum"])
SEVERITY_ENUM = tuple(DEFS["severity"]["enum"])

# The wire never names Kenneth's own entities. The revolver guard treats
# "auctus", "altego" and "jarvis" as identity terms (guard.mjs
# IDENTITY_TERMS_DEFAULT), and a leaked snapshot should not say whose fleet it
# describes. So OSes travel as their codenames and scheduled tasks as neutral ids;
# the app maps them back to labels on the server.
CODENAME = {"auctus": "torque", "altego": "prism", "career": "outcry", "forge": "anvil", "self": "ballast",
            "kernel": "kernel"}

# Scheduled task name (box) -> loop id (wire). Closed: a task not listed here is
# counted in `unlisted` and never named, because task names can carry text
# (sticky-note reminders embed firm names in theirs).
TASK_TO_LOOP = {
    "JARVIS-Agent-Bmw": "agent-bmw", "JARVIS-Agent-Bmw-Nightly": "agent-bmw-nightly",
    "JARVIS-Agent-Dyno": "agent-dyno", "JARVIS-Agent-Lambo": "agent-lambo",
    "JARVIS-Agent-Mercedes": "agent-mercedes", "JARVIS-Agent-Aston": "agent-aston",
    "JARVIS-Agent-Rolls": "agent-rolls", "JARVIS-Agent-Spotter": "agent-spotter",
    "JARVIS-Auctus-Boutique-Filter": "boutique-filter",
    "JARVIS-Agent-Maybach": "agent-maybach", "JARVIS-Agent-Bugatti": "agent-bugatti",
    "JARVIS-Agent-Ferrari": "agent-ferrari",
    "JARVIS-Agent-Hunter": "agent-hunter", "JARVIS-Agent-Extro": "agent-extro",
    "JARVIS-Agent-Pirate": "agent-pirate", "JARVIS-Agent-Kenny": "agent-kenny",
    "JARVIS-Agent-Kenny-Open": "agent-kenny-open", "JARVIS-Agent-Kenny-Midday": "agent-kenny-midday",
    "JARVIS-Agent-Kenny-Preclose": "agent-kenny-preclose", "JARVIS-Agent-Kenny-Close": "agent-kenny-close",
    "JARVIS-Agent-Kenny-Postclose": "agent-kenny-postclose", "JARVIS-Agent-Kenny-Podcast": "agent-kenny-podcast",
    "JARVIS-Connect-Queue": "connect-queue", "JARVIS-Connect-Sheet": "connect-sheet",
    "JARVIS-Agent-Reaper": "agent-reaper", "JARVIS-Agent-Vision": "agent-vision",
    "JARVIS-Agent-Structuro": "agent-structuro", "JARVIS-Agent-Ford": "agent-ford",
    "JARVIS-Agent-Berkshire": "agent-berkshire",
    "JARVIS-Agent-Chairman": "agent-chairman", "JARVIS-Agent-Chairman-Digest": "agent-chairman-digest",
    "JARVIS-Daily-Brief": "daily-brief", "JARVIS-Agent-Inbox": "agent-inbox", "JarvisWatchdog": "watchdog",
}

# Scheduled tasks the kernel runs. kernel.json declares no scheduled_tasks, so the
# owner is written down here rather than inferred from a name.
KERNEL_LOOPS = ("JARVIS-Agent-Chairman", "JARVIS-Agent-Chairman-Digest", "JARVIS-Daily-Brief",
                "JARVIS-Agent-Inbox", "JarvisWatchdog")

USAGE_TAIL_BYTES = 4 * 1024 * 1024
TS_RX = re.compile(r"^(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2})\s")
KV_RX = re.compile(r"\b(agent|base|status|reason|cost_usd)=(\S+)")
CC_LANES = ("autoreply-email", "autoreply-teams", "linkedin-exec")


def absent() -> dict:
    return {"source_ts": None, "data": None}


def present(source_ts: str, data: dict) -> dict:
    return {"source_ts": source_ts, "data": data}


# ------------------------------------------------------------------ time

def iso(t: dt.datetime) -> str:
    """The only timestamp format that leaves the box: UTC, whole seconds, Z."""
    if t.tzinfo is None:
        raise ValueError("naive datetime reached iso()")
    return t.astimezone(UTC).replace(microsecond=0).strftime("%Y-%m-%dT%H:%M:%SZ")


def local_naive(s: str) -> dt.datetime:
    """Box-local naive timestamps (agent-usage.log, loop-health.json) are Eastern."""
    t = dt.datetime.fromisoformat(s)
    if t.tzinfo is None:
        t = t.replace(tzinfo=ET) if ET else t.astimezone()
    return t.astimezone(UTC)


def parse_any(s: Any) -> dt.datetime:
    """ISO-8601 with Z / offset / naive-as-Eastern. Raises on anything else."""
    if not isinstance(s, str) or not s:
        raise ValueError("no timestamp")
    v = s.strip()
    if v.endswith("Z"):
        v = v[:-1] + "+00:00"
    t = dt.datetime.fromisoformat(v)
    if t.tzinfo is None:
        t = t.replace(tzinfo=ET) if ET else t.astimezone()
    return t.astimezone(UTC)


def mtime(p: Path) -> Optional[dt.datetime]:
    try:
        return dt.datetime.fromtimestamp(p.stat().st_mtime, UTC)
    except OSError:
        return None


def et_date(t: dt.datetime) -> dt.date:
    return t.astimezone(ET).date() if ET else t.astimezone().date()


# ------------------------------------------------------------------ helpers

def _enum(value: Any, allowed, default: Optional[str] = None) -> Optional[str]:
    return value if isinstance(value, str) and value in allowed else default


def _int(v: Any) -> Optional[int]:
    if isinstance(v, bool):
        return None
    if isinstance(v, int):
        return v if 0 <= v <= 1_000_000 else None
    if isinstance(v, float) and v.is_integer():
        return _int(int(v))
    return None


def _prob(v: Any) -> float:
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        raise ValueError("not a probability")
    f = float(v)
    if not 0.0 <= f <= 1.0:
        raise ValueError("probability out of range")
    return round(f, 4)


def read_json(p: Path) -> Any:
    return json.loads(p.read_text(encoding="utf-8-sig"))


def read_tail(p: Path, n: int) -> str:
    with open(p, "rb") as fh:
        fh.seek(0, os.SEEK_END)
        size = fh.tell()
        fh.seek(max(0, size - n))
        raw = fh.read()
    text = raw.decode("utf-8", errors="replace")
    if size > n:                                  # drop the torn first line
        text = text.split("\n", 1)[-1]
    return text


@dataclass
class Ctx:
    root: Path
    now: dt.datetime
    cc_state: Path
    calendar_dir: Path
    fomc_snapshot: Path
    problems: list[str] = field(default_factory=list)   # LOCAL ONLY: section + exception type, never values

    def p(self, rel: str) -> Path:
        return self.root / rel


# ------------------------------------------------------------------ ownership (manifests)

def manifests(cx: Ctx) -> dict[str, dict]:
    out = {}
    for oid in OS_IDS:
        try:
            out[oid] = read_json(cx.p(f"os/{oid}/os.json"))
        except Exception:
            out[oid] = {}
    try:
        out["kernel"] = read_json(cx.p("os/kernel.json"))
    except Exception:
        out["kernel"] = {}
    return out


def _ids(entries: Any, key: str = "id") -> list[str]:
    out = []
    for e in entries or []:
        if isinstance(e, str):
            out.append(e)
        elif isinstance(e, dict):
            v = e.get(key) or e.get("id") or e.get("name") or e.get("path")
            if isinstance(v, str):
                out.append(v)
    return out


def name_to_os(ms: dict[str, dict]) -> dict[str, str]:
    """agent -> loop id -> loop alias -> goal -> dispatch lane, as os/health.py
    resolves `base=`. First declaration wins; agents win over everything.
    Values are wire codenames."""
    out: dict[str, str] = {}
    for oid, m in ms.items():
        for a in _ids(m.get("agents")):
            out[a] = CODENAME[oid]
    for oid, m in ms.items():
        for lp in _ids(m.get("loops")):
            out.setdefault(lp, CODENAME[oid])
        for e in m.get("loops") or []:
            if isinstance(e, dict):
                for alias in e.get("lanes") or []:
                    if isinstance(alias, str):
                        out.setdefault(alias, CODENAME[oid])
        for g in _ids(m.get("goals")):
            out.setdefault(g, CODENAME[oid])
        for lane in _ids(m.get("dispatch_lanes")):
            out.setdefault(lane, CODENAME[oid])
    return out


def loop_to_os(ms: dict[str, dict]) -> dict[str, str]:
    """scheduled task name -> wire codename of its owning OS."""
    out = {name: "kernel" for name in KERNEL_LOOPS}
    for oid in OS_IDS:
        for t in _ids(ms.get(oid, {}).get("scheduled_tasks"), "name"):
            out[t] = CODENAME[oid]
    return out


# ------------------------------------------------------------------ fleet

def _run_status(status: str, reason: str) -> str:
    s = status.rstrip(".").lower()
    if s in ("ok", "cached"):
        return "ok"
    if s == "timeout" or reason == "timeout":
        return "timeout"
    if s == "skipped" and reason == "budget":
        return "budget"
    if s in ("skipped", "deferred"):
        return "skipped"
    return "fail"


def sec_fleet(cx: Ctx) -> dict:
    log = cx.p("runtime/agent-usage.log")
    src = mtime(log)
    if src is None:
        return absent()
    owner = name_to_os(manifests(cx))
    hour0 = cx.now.astimezone(UTC).replace(minute=0, second=0, microsecond=0) - dt.timedelta(hours=23)
    end = hour0 + dt.timedelta(hours=24)
    by: dict[str, dict] = {
        o: {"os": o, "runs": 0, "fails": 0, "cost": 0.0, "hours": [[0, 0] for _ in range(24)], "agents": {}}
        for o in OS_ENUM
    }
    for line in read_tail(log, USAGE_TAIL_BYTES).splitlines():
        m = TS_RX.match(line)
        if not m:
            continue
        try:
            t = local_naive(m.group(1))
        except ValueError:
            continue
        if not hour0 <= t < end:
            continue
        kv = dict(KV_RX.findall(line))
        name = kv.get("base") or kv.get("agent") or ""
        if not name:
            continue
        status = _run_status(kv.get("status", ""), kv.get("reason", ""))
        try:
            cost = float(kv.get("cost_usd", "0") or 0)
            if not 0 <= cost < 10_000:
                cost = 0.0
        except ValueError:
            cost = 0.0
        o = owner.get(name, "kernel")
        agent = name if name in AGENT_ENUM else "other"
        b = by[o]
        b["runs"] += 1
        failed = status in ("fail", "timeout")
        b["fails"] += failed
        b["cost"] += cost
        b["hours"][int((t - hour0).total_seconds() // 3600)][1 if failed else 0] += 1
        a = b["agents"].setdefault(agent, {"runs": 0, "fails": 0, "last": None, "last_status": "ok"})
        a["runs"] += 1
        a["fails"] += failed
        if a["last"] is None or t >= a["last"]:
            a["last"], a["last_status"] = t, status
    by_os = []
    for o in OS_ENUM:
        b = by[o]
        by_os.append({
            "os": o,
            "runs": b["runs"],
            "fails": b["fails"],
            "cost_usd": round(b["cost"], 2),
            "hours": [{"ok": h[0], "fail": h[1]} for h in b["hours"]],
            "agents": [
                {"agent": ag, "runs": v["runs"], "fails": v["fails"], "last_ts": iso(v["last"]),
                 "last_status": v["last_status"]}
                for ag, v in sorted(b["agents"].items(), key=lambda kv: (-kv[1]["runs"], kv[0]))
            ][:64],
        })
    return present(iso(src), {"window_start": iso(hour0), "by_os": by_os})


# ------------------------------------------------------------------ loops

def sec_loops(cx: Ctx) -> dict:
    p = cx.p("runtime/loop-health.json")
    try:
        h = read_json(p)
        gen = local_naive(h["generated"])
    except Exception:
        return absent()
    owner = loop_to_os(manifests(cx))
    sm = h.get("summary") or {}
    summary = {k: (_int(sm.get(k)) or 0) for k in
               ("total", "ok", "failed", "killed", "stale", "running", "never", "deferred", "pending", "idle")}
    items, unl_total, unl_fail = [], 0, 0
    for lp in h.get("loops") or []:
        if not isinstance(lp, dict):
            continue
        name = lp.get("name")
        status = _enum(lp.get("status"), LOOP_STATUS_ENUM, "failed")
        stale = lp.get("stale") is True
        loop_id = TASK_TO_LOOP.get(name) if isinstance(name, str) else None
        if loop_id not in LOOP_ENUM:
            unl_total += 1
            unl_fail += status in ("failed", "killed") or stale
            continue

        def ts(k):
            try:
                return iso(local_naive(lp[k])) if lp.get(k) else None
            except Exception:
                return None

        items.append({"loop_id": loop_id, "os": owner.get(name, "kernel"), "last_status": status,
                      "last_run": ts("lastRun"), "next_run": ts("nextRun"), "stale": stale})
    items.sort(key=lambda i: (OS_ENUM.index(i["os"]), LOOP_ENUM.index(i["loop_id"])))
    return present(iso(gen), {"summary": summary, "unlisted": {"total": unl_total, "failing": unl_fail},
                              "items": items[:64]})


# ------------------------------------------------------------------ north star

def _nonneg_module(cx: Ctx):
    """os/self/nonneg.py from THIS checkout, pointed at cx.root's store. Its
    paths are module globals read at call time, so repointing them is enough."""
    spec = importlib.util.spec_from_file_location("_cockpit_nonneg", CODE_REPO / "os" / "self" / "nonneg.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.SPEC = str(cx.p("os/self/spec.json"))
    mod.STORE = str(cx.p("os/self/data/checkins.jsonl"))
    mod.COMPASS = str(cx.p("compass.md"))
    return mod


def ns_auctus(cx: Ctx) -> dict:
    """Qualified calls, last 7 ET days: log.csv rows that booked a meeting
    (to_stage=meeting) or logged a call (event=call). Reads two columns."""
    p = cx.p("areas/auctus/lambo/log.csv")
    src = mtime(p)
    target = None
    try:
        t = read_json(cx.p("os/auctus/os.json"))["north_star"]["target"]
        target = t if isinstance(t, (int, float)) and not isinstance(t, bool) and t >= 0 else None
    except Exception:
        pass
    if src is None:
        return {"os": "torque", "metric_id": "torque_qualified_calls_7d", "value": None, "target": target,
                "source_ts": None}
    first = et_date(cx.now) - dt.timedelta(days=6)
    n = 0
    with open(p, encoding="utf-8-sig", errors="replace", newline="") as fh:
        for r in csv.DictReader(fh):
            try:
                d = dt.date.fromisoformat((r.get("date") or "")[:10])
            except ValueError:
                continue
            if d >= first and (r.get("to_stage") == "meeting" or r.get("event") == "call"):
                n += 1
    return {"os": "torque", "metric_id": "torque_qualified_calls_7d", "value": n, "target": target,
            "source_ts": iso(src)}


def ns_altego(cx: Ctx) -> dict:
    item = {"os": "prism", "metric_id": "prism_ig_reach", "value": None, "target": None, "source_ts": None}
    try:
        d = read_json(cx.p("os/altego/dashboard/latest.json"))
        item["source_ts"] = iso(parse_any(d["taken_at"]))
        item["value"] = _int(d.get("ig_reach"))
    except Exception:
        pass
    return item


def ns_self(cx: Ctx) -> dict:
    """BALLAST crosses ONLY non_negotiables_held / total (ruling: no health data)."""
    item = {"os": "ballast", "metric_id": "ballast_nonneg_held", "value": None, "target": None, "source_ts": None}
    store = cx.p("os/self/data/checkins.jsonl")
    src = mtime(store)
    if src is None or not cx.p("os/self/spec.json").is_file():
        return item
    w = _nonneg_module(cx).score_week()
    held, total = _int(w.get("nonneg_held")), _int(w.get("n_nonneg"))
    if held is None or total is None:
        return item
    # A week with no check-in rows is UNKNOWN in nonneg.py, not 0/6 missed
    # (ultron 10-22 P3-2b). No evidence crosses as null.
    if not _int(w.get("known_slots")):
        return item
    item.update(value=held, target=total, source_ts=iso(src))
    return item


def sec_north_star(cx: Ctx) -> dict:
    items = []
    for fn in (ns_auctus, ns_altego):
        try:
            items.append(fn(cx))
        except Exception as exc:
            cx.problems.append(f"north_star.{fn.__name__}: {type(exc).__name__}")
    # career and forge declare north stars that no structured source measures yet
    # (ruling, "Not checked"). They cross as an explicit null, never as a zero.
    items.append({"os": "outcry", "metric_id": "outcry_live_conversations_7d", "value": None, "target": None,
                  "source_ts": None})
    items.append({"os": "anvil", "metric_id": "anvil_verified_increments_7d", "value": None, "target": None,
                  "source_ts": None})
    try:
        items.append(ns_self(cx))
    except Exception as exc:
        cx.problems.append(f"north_star.ns_self: {type(exc).__name__}")
    items.sort(key=lambda i: OS_ENUM.index(i["os"]))
    stamps = [i["source_ts"] for i in items if i["source_ts"]]
    if not stamps:
        return absent()
    return present(max(stamps), {"items": items})


# ------------------------------------------------------------------ KPIs

def sec_kpis(cx: Ctx) -> dict:
    ig = None
    try:
        d = read_json(cx.p("os/altego/dashboard/latest.json"))
        ig = {"source_ts": iso(parse_any(d["taken_at"])), "reach": _int(d.get("ig_reach")),
              "reels_posted": _int(d.get("reels_posted"))}
    except Exception:
        ig = None
    pipe = None
    dp = cx.p("areas/auctus/lambo/deals.json")
    src = mtime(dp)
    if src is not None:
        try:
            raw = read_json(dp)
            deals = raw.get("deals") if isinstance(raw, dict) else raw
            counts = {s: 0 for s in STAGE_ENUM}
            for r in deals or []:
                if isinstance(r, dict):
                    counts[_enum(r.get("stage"), STAGE_ENUM, "other")] += 1
            pipe = {"source_ts": iso(src), "stages": [{"stage": s, "count": counts[s]} for s in STAGE_ENUM]}
        except Exception as exc:
            cx.problems.append(f"kpis.pipeline: {type(exc).__name__}")
    stamps = [x["source_ts"] for x in (ig, pipe) if x]
    if not stamps:
        return absent()
    return present(max(stamps), {"instagram": ig, "pipeline": pipe})


# ------------------------------------------------------------------ brief skeleton

NEEDS_EMPTY = "- nothing waiting on you"
SENT_LINE = re.compile(r"^- (\d{2}-\d{2} \d{2}:\d{2} ET |STUCK )")
MORE_LINE = re.compile(r"^- … (\d+) more")


def sec_brief(cx: Ctx) -> dict:
    d = cx.cc_state / "brief"
    if not d.is_dir():
        return absent()
    mds = sorted(p for p in d.glob("*.md") if re.match(r"^\d{4}-\d{2}-\d{2}\.md$", p.name))
    if not mds:
        return absent()
    md = mds[-1]
    src = mtime(md)
    gen = src
    try:
        gen = parse_any(read_json(d / "last.json")["assembled_at"])
    except Exception:
        pass
    sections = stale = missing = needs = sent = 0
    cur = None
    for line in md.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("## "):
            sections += 1
            stale += "[STALE" in line
            missing += line.rstrip().endswith("[MISSING]")
            cur = "needs" if line.startswith("## NEEDS KENNETH") else ("sent" if line.startswith("## SENT AS YOU")
                                                                         else None)
            continue
        if cur == "needs" and line.startswith("- ") and line.strip() != NEEDS_EMPTY:
            m = MORE_LINE.match(line)
            needs += int(m.group(1)) if m else 1
        elif cur == "sent" and SENT_LINE.match(line):
            sent += 1
    return present(iso(src), {"generated_at": iso(gen), "sections": sections, "stale_sections": stale,
                              "missing_sections": missing, "needs_kenneth": needs, "sent_as_you": sent})


# ------------------------------------------------------------------ approvals

def _answered(cx: Ctx) -> set[str]:
    ids: set[str] = set()
    p = cx.p("runtime/answered-flags.jsonl")
    if not p.is_file():
        return ids
    for ln in p.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            ids.add(str(json.loads(ln).get("id")))
        except Exception:
            continue
    return ids


def _approval_queue(cx: Ctx) -> Optional[list[dict]]:
    if not cx.cc_state.is_dir():
        return None
    items = cx.cc_state / "approvals" / "items"
    pending: dict[str, list[dt.datetime]] = {lane: [] for lane in LANE_ENUM}
    if items.is_dir():
        for p in sorted(items.glob("ap-*.json")):
            try:
                it = read_json(p)
            except Exception:
                continue
            if it.get("status") != "pending":
                continue
            lane = _enum(it.get("lane"), LANE_ENUM)
            if lane is None:
                continue
            try:
                if parse_any(it.get("expires_at")) <= cx.now:
                    continue
                created = parse_any(it.get("created_at"))
            except Exception:
                created = None
            pending[lane].append(created)
    out = []
    # Only lanes whose approvals pass through cc. cold-email's do not, so it is
    # omitted rather than reported as "0 pending" (ultron 10-22 P3-2a).
    for lane in (ln for ln in LANE_ENUM if ln in CC_LANES):
        ages = [c for c in pending[lane] if c is not None]
        oldest = None
        if ages:
            oldest = _int(max(0, int((cx.now - min(ages)).total_seconds() // 60)))
        out.append({"lane": lane, "pending": len(pending[lane]), "oldest_pending_age_min": oldest})
    return out


def sec_approvals(cx: Ctx) -> dict:
    sp = cx.p("jarvis-voice/runtime/status.json")
    src = mtime(sp)
    if src is None:
        return absent()
    st = read_json(sp)
    answered = _answered(cx)
    sev = {s: 0 for s in SEVERITY_ENUM}
    for e in st.get("pending_escalations") or []:
        if isinstance(e, dict) and str(e.get("id")) not in answered:
            sev[_enum(e.get("severity"), SEVERITY_ENUM, "P1")] += 1
    questions = sum(1 for q in st.get("pending_questions") or []
                    if isinstance(q, dict) and str(q.get("id")) not in answered)
    return present(iso(src), {"queue": _approval_queue(cx),
                              "escalations": [{"severity": s, "count": sev[s]} for s in SEVERITY_ENUM],
                              "questions": questions})


# ------------------------------------------------------------------ calendar

def load_rules() -> tuple[list[tuple[str, re.Pattern]], dict[str, str]]:
    cfg = read_json(HERE / "calendar_rules.json")
    rules = []
    for r in cfg.get("rules") or []:
        cat = r.get("category")
        if cat not in CATEGORY_ENUM:
            raise ValueError("calendar_rules.json: category outside the enum")
        rules.append((cat, re.compile(r["pattern"], re.I)))
    defaults = {}
    for acct, cat in (cfg.get("account_default") or {}).items():
        if cat not in CATEGORY_ENUM:
            raise ValueError("calendar_rules.json: account default outside the enum")
        defaults[acct] = cat
    return rules, defaults


def categorize(title: Any, account: str, rules, defaults) -> str:
    t = title if isinstance(title, str) else ""
    for cat, rx in rules:
        if rx.search(t):
            return cat
    return defaults.get(account, "other")


def calendar_events(cx: Ctx) -> tuple[Optional[dt.datetime], list[dict]]:
    """(oldest snapshot time, events). None when there is no snapshot at all."""
    if not cx.calendar_dir.is_dir():
        return None, []
    oldest, events = None, []
    for p in sorted(cx.calendar_dir.glob("*.snapshot.json")):
        try:
            snap = read_json(p)
            taken = parse_any(snap["taken"])
        except Exception:
            continue
        oldest = taken if oldest is None or taken < oldest else oldest
        acct = str(snap.get("account") or p.name[: -len(".snapshot.json")])
        for e in snap.get("events") or []:
            if isinstance(e, dict):
                events.append({"title": e.get("title"), "start": e.get("start"), "end": e.get("end"),
                               "all_day": e.get("all_day"), "status": e.get("status"), "_account": acct})
    if oldest is None:
        return None, []
    return oldest, events


def sec_calendar(cx: Ctx) -> dict:
    oldest, events = calendar_events(cx)
    if oldest is None:
        return absent()
    rules, defaults = load_rules()
    start, end = cx.now, cx.now + dt.timedelta(hours=48)
    blocks = []
    for e in events:
        if e.get("all_day") or str(e.get("status") or "").lower() == "cancelled":
            continue
        try:
            s, f = parse_any(e.get("start")), parse_any(e.get("end"))
        except Exception:
            continue
        if f <= start or s >= end or f <= s:
            continue
        blocks.append({"s": max(s, start), "f": min(f, end),
                       "category": categorize(e.get("title"), e["_account"], rules, defaults)})
    blocks.sort(key=lambda b: (b["s"], b["f"]))
    for i, b in enumerate(blocks):
        b["conflict"] = any(o is not b and o["s"] < b["f"] and b["s"] < o["f"] for o in blocks)
    blocks = blocks[:80]
    day = cx.now + dt.timedelta(hours=24)
    conflicts = sum(1 for b in blocks if b["conflict"] and b["s"] < day)
    return present(iso(oldest), {
        "window_start": iso(start), "window_end": iso(end), "conflicts_24h": conflicts,
        "blocks": [{"start": iso(b["s"]), "end": iso(b["f"]), "category": b["category"], "conflict": b["conflict"]}
                   for b in blocks],
    })


# ------------------------------------------------------------------ markets

def sec_markets(cx: Ctx) -> dict:
    """FOMC engine numbers only. No quotes (no structured quote store exists on
    the box), no headlines, no kenny narrative, no positions."""
    try:
        snap = read_json(cx.fomc_snapshot)
        gen = parse_any(snap["generated_at"])
        f = snap["forecast"]
        meeting = dt.date.fromisoformat(str(f["meeting"])[:10])
        exp = float(f["expected_bp"])
        if not -500 <= exp <= 500:
            raise ValueError("expected_bp out of range")
        market = None
        mk = f.get("market")
        if isinstance(mk, dict):
            try:
                mexp = float(mk["exp_move_bp"])
                if not -500 <= mexp <= 500:
                    raise ValueError("market bp out of range")
                market = {"p_cut": _prob(mk["p_cut"]), "p_hold": _prob(mk["p_hold"]),
                          "p_hike": _prob(mk["p_hike"]), "expected_bp": round(mexp, 1)}
            except Exception:
                market = None
        days = (meeting - et_date(cx.now)).days
        if not -7 <= days <= 400:
            raise ValueError("meeting date out of range")
        data = {"fomc": {"meeting": meeting.isoformat(), "days_away": days, "p_cut": _prob(f["p_cut"]),
                         "p_hold": _prob(f["p_hold"]), "p_hike": _prob(f["p_hike"]),
                         "expected_bp": round(exp, 1), "market": market, "engine_generated_at": iso(gen)}}
    except Exception:
        return absent()
    return present(iso(gen), data)


# ------------------------------------------------------------------ lanes

def _auctus_lane(cx: Ctx, today_utc: str) -> Optional[dict]:
    gp = cx.p("bin/outbound/gate.config.json")
    try:
        g = read_json(gp)
    except Exception:
        return None
    killed = cx.p("bin/outbound/KILLSWITCH").exists()
    sent = denied = 0
    last = None
    audit = cx.p("bin/outbound/audit.jsonl")
    if audit.is_file():
        for ln in audit.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                r = json.loads(ln)
                t = parse_any(r.get("ts"))
            except Exception:
                continue
            dec = r.get("decision")
            day = t.strftime("%Y-%m-%d")
            if dec == "CLICKING" and day == today_utc:            # send_cdp's cap counts per UTC day
                sent += 1
            elif dec in ("DENY", "DENY_ALL", "REFUSED") and day == today_utc:
                denied += 1
            if dec == "SENT" and (last is None or t > last):
                last = t
    mode = "off" if killed or not g.get("physical_address") else "live"
    return {"lane": "cold-email", "mode": mode, "kill_switch": "down" if killed else "up",
            "executed_today": sent, "cap": _int(g.get("daily_cap")), "denied_today": denied,
            "last_action_ts": iso(last) if last else None, "kill_condition_tripped": None}


def cc_child_state_env(cc_state: Path) -> dict[str, str]:
    """JARVIS_CC_STATE for the cc child, ONLY when it is not the default dir.

    cc treats any set override as a scratch run and verifies the ledger against
    <state>/anchors instead of the pushed repo anchors (ultron 10-22 P2-1). The
    real cockpit must see exactly what real enforcement sees, so on the default
    path the variable is left unset."""
    lad = os.environ.get("LOCALAPPDATA", "")
    default = (Path(lad) / "jarvis" / "command-channel") if lad else None
    if default is not None and Path(cc_state).resolve() == default.resolve():
        return {}
    return {"JARVIS_CC_STATE": str(cc_state)}


def cc_lane_status(cc_state: Path) -> list[dict]:
    """`cc.py lane status` in a child process: the authoritative kill/enable/cap
    logic, without that code (or its step-up key) running inside the exporter."""
    cc = CODE_REPO / "os" / "forge" / "command-channel" / "cc.py"
    env = {k: v for k, v in os.environ.items() if k in ("SYSTEMROOT", "PATH", "LOCALAPPDATA", "USERPROFILE",
                                                         "APPDATA", "TEMP", "TMP", "HOME")}
    env.update(cc_child_state_env(cc_state))
    r = subprocess.run([sys.executable, "-I", "-B", str(cc), "lane", "status"], capture_output=True,
                       timeout=60, env=env, cwd=str(cc.parent))
    if r.returncode != 0:
        raise RuntimeError("cc.py lane status failed")
    rows = json.loads(r.stdout.decode("utf-8"))
    if not isinstance(rows, list):
        raise RuntimeError("cc.py lane status: not a list")
    return rows


def _cc_ledger_facts(cx: Ctx) -> dict[str, dict]:
    facts = {lane: {"denied": 0, "last": None} for lane in CC_LANES}
    p = cx.cc_state / "ledger" / "actions.jsonl"
    if not p.is_file():
        return facts
    today = et_date(cx.now)
    for ln in p.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            r = json.loads(ln)
            t = parse_any(r.get("ts_utc"))
        except Exception:
            continue
        lane = r.get("lane")
        if lane not in facts:
            continue
        if r.get("outcome") == "REFUSED" and et_date(t) == today:
            facts[lane]["denied"] += 1
        if r.get("outcome") in ("CLICKING", "SENT", "UNCONFIRMED"):
            if facts[lane]["last"] is None or t > facts[lane]["last"]:
                facts[lane]["last"] = t
    return facts


def sec_lanes(cx: Ctx, cc_status: Callable[[Path], list[dict]] = cc_lane_status) -> dict:
    items, stamps = [], []
    a = _auctus_lane(cx, cx.now.astimezone(UTC).strftime("%Y-%m-%d"))
    if a is not None:
        items.append(a)
        stamps.append(cx.now)
    if cx.cc_state.is_dir():
        try:
            rows = cc_status(cx.cc_state)
            facts = _cc_ledger_facts(cx)
            for st in rows:
                lane = _enum(st.get("lane"), CC_LANES)
                if lane is None:
                    continue
                mode = _enum(st.get("mode"), LANE_MODE_ENUM, "off")
                kill = st.get("kill") if isinstance(st.get("kill"), dict) else None
                if kill is not None and kill.get("permanent") is True:
                    ks = "permanent"
                elif kill is not None or mode in ("drafts-only", "manual-only"):
                    ks = "down"
                else:
                    ks = "up"
                items.append({"lane": lane, "mode": mode, "kill_switch": ks,
                              "executed_today": _int(st.get("count_today")), "cap": _int(st.get("cap")),
                              "denied_today": facts[lane]["denied"],
                              "last_action_ts": iso(facts[lane]["last"]) if facts[lane]["last"] else None,
                              "kill_condition_tripped": bool(kill is not None and kill.get("event"))})
            stamps.append(cx.now)
        except Exception as exc:
            cx.problems.append(f"lanes.cc: {type(exc).__name__}")
    if not items:
        return absent()
    items.sort(key=lambda i: LANE_ENUM.index(i["lane"]))
    return present(iso(max(stamps)), {"items": items})


BUILDERS: tuple[tuple[str, Callable[[Ctx], dict]], ...] = (
    ("fleet", sec_fleet), ("loops", sec_loops), ("north_star", sec_north_star), ("kpis", sec_kpis),
    ("brief", sec_brief), ("approvals", sec_approvals), ("calendar", sec_calendar), ("markets", sec_markets),
    ("lanes", sec_lanes),
)
