"""A FAKE JARVIS source tree, built fresh relative to `now`.

Used by the tests and by the local preview. Nothing here is real: every name,
address and title is invented, and the Class A ones are CANARIES, chosen to be
unmistakable so a test can assert none of them ever reaches a snapshot.

The tree mirrors the real source paths the exporter reads, so the exporter runs
against it unmodified with --repo / --cc-state / --calendar-dir / --fomc.
"""
from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

UTC = dt.timezone.utc

# Every Class A canary. A snapshot or heartbeat containing any of these (case-
# insensitive) is a leak. Kept distinctive so no enum, number or timestamp can
# ever collide with one by accident.
CANARIES = {
    "prospect_company": "Zyntrax Holloway Dental Group",
    "prospect_email": "canary.prospect@zyntrax-holloway.test",
    "prospect_phone": "+1 555 014 7731",
    "deal_note": "CANARY-NOTE owner wants pricing before Friday",
    "suppressed_email": "canary.suppressed@quillmere-ortho.test",
    "contact_name": "Quintavious Marrowby",
    "calendar_title": "Lunch w Quintavious Marrowby re Zyntrax",
    "calendar_location": "14 Larkspur Lane Apt 3",
    "calendar_meeting_link": "https://meet.example.test/canary-room?pwd=CANARYPASS",
    "brief_path": "JARVIS/wiki/raw/agents/bmw/2026-10-22-zyntrax-holloway-dental.md",
    "error_text": "CANARY-ERR leads.csv row 41 marrowby@zyntrax-holloway.test",
    "sticky_task": "JARVIS-Sticky-2026-10-20-Zyntrax-Holloway",
    "escalation_headline": "CANARY-ESC Zyntrax deal at risk, call Marrowby",
    "question_text": "CANARY-Q should I reply to Marrowby tonight",
    "audit_subject": "CANARY-SUBJ quick question about Zyntrax ops",
    "approval_recipient": "canary.approval@zyntrax-holloway.test",
    "brief_line": "CANARY-BRIEF reply from Quintavious Marrowby",
}


def _w(p: Path, text: str) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="\n")


def _j(p: Path, obj) -> None:
    _w(p, json.dumps(obj, indent=1))


def _et_naive(t: dt.datetime) -> str:
    """The box writes Eastern naive times in agent-usage.log / loop-health.json."""
    try:
        from zoneinfo import ZoneInfo
        return t.astimezone(ZoneInfo("America/New_York")).strftime("%Y-%m-%dT%H:%M:%S")
    except Exception:
        return t.astimezone().strftime("%Y-%m-%dT%H:%M:%S")


def _z(t: dt.datetime) -> str:
    return t.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


MANIFESTS = {
    "auctus": {"agents": ["torque", "rolls", "mercedes", "bmw", "bosch", "dyno", "cruise", "apex", "paddock", "spark",
                          "lambo", "aston", "spotter", "maverick"],
               "loops": [{"id": "rev-engine"}, {"id": "auctus-content", "lanes": ["aston-content"]}],
               "scheduled_tasks": ["JARVIS-Agent-Bmw", "JARVIS-Agent-Bmw-Nightly", "JARVIS-Agent-Dyno",
                                   "JARVIS-Agent-Lambo", "JARVIS-Agent-Mercedes", "JARVIS-Agent-Aston",
                                   "JARVIS-Agent-Rolls", "JARVIS-Agent-Spotter", "JARVIS-Auctus-Boutique-Filter"],
               "north_star": {"metric": "qualified calls per week", "target": 15}},
    "altego": {"agents": ["prism", "maybach", "bugatti", "ferrari", "midas", "pagani"],
               "scheduled_tasks": ["JARVIS-Agent-Maybach", "JARVIS-Agent-Bugatti", "JARVIS-Agent-Ferrari"],
               "north_star": {"metric": "Instagram reach", "target": "text target"}},
    "career": {"agents": ["outcry", "hunter", "extro", "pirate", "belfort", "kenny", "gordon"],
               "scheduled_tasks": ["JARVIS-Agent-Hunter", "JARVIS-Agent-Extro", "JARVIS-Agent-Pirate",
                                   "JARVIS-Agent-Kenny", "JARVIS-Agent-Kenny-Close", "JARVIS-Connect-Queue"],
               "north_star": {"metric": "live recruiting conversations per week"}},
    "forge": {"agents": ["anvil", "stark", "ultron", "vision", "pitch-seat"],
              "scheduled_tasks": ["JARVIS-Agent-Reaper", "JARVIS-Agent-Vision"],
              "north_star": {"metric": "verified increments", "target": "escapes: 0"}},
    "self": {"agents": ["ballast", "bolt", "structuro", "ford", "berkshire"],
             "scheduled_tasks": ["JARVIS-Agent-Structuro", "JARVIS-Agent-Ford", "JARVIS-Agent-Berkshire"],
             "north_star": {"metric": "non-negotiables held per week", "target": "7/7"}},
}


def build(root: Path, now: dt.datetime, *, with_cc: bool = True, with_calendar: bool = True,
          with_fomc: bool = True) -> dict:
    """Write the fake tree under root. Returns the paths the exporter needs."""
    root = Path(root)
    repo = root / "repo"
    c = CANARIES
    for oid, m in MANIFESTS.items():
        _j(repo / "os" / oid / "os.json", {"id": oid, **m})
    _j(repo / "os" / "kernel.json", {"id": "kernel", "agents": ["chairman", "nissan", "clipper", "inbox-processor",
                                                                 "hermes-mail", "claude", "general-purpose"]})

    # agent-usage.log: 24 h of runs. Canary brief paths and error text ride along,
    # exactly like the real log, and must not cross.
    lines = []
    pattern = [("bmw", "ok"), ("dyno", "error"), ("lambo", "ok"), ("aston-content", "ok"), ("maybach", "ok"),
               ("ferrari", "skipped"), ("hunter", "ok"), ("extro", "error"), ("kenny", "ok"), ("ultron", "ok"),
               ("vision", "ok"), ("stark", "timeout"), ("structuro", "ok"), ("chairman", "ok"), ("clipper", "ok")]
    for h in range(26):
        for i, (agent, status) in enumerate(pattern):
            if (h + i) % 3:
                continue
            t = now - dt.timedelta(hours=h, minutes=7 * i % 60)
            extra = f" reason=budget" if status == "skipped" else ""
            err = f' error="{c["error_text"]}"' if status == "error" else ""
            lines.append(f"{_et_naive(t)} agent={agent} status={status}{extra} cost_usd=0.{(h * 7 + i) % 90 + 10} "
                         f"turns={3 + i} duration_ms={40000 + i * 1000} brief={c['brief_path']}{err}")
    lines.sort()
    _w(repo / "runtime" / "agent-usage.log", "\n".join(lines) + "\n")

    loops = []
    names = [t for m in MANIFESTS.values() for t in m["scheduled_tasks"]] + [
        "JARVIS-Agent-Chairman", "JARVIS-Daily-Brief", c["sticky_task"], "JARVIS-Reels-Rerender"]
    for i, n in enumerate(names):
        status = "failed" if i in (2, 13, len(names) - 2) else ("running" if i == 5 else "ok")
        loops.append({"name": n, "status": status, "code": 1 if status == "failed" else 0,
                      "label": c["error_text"] if status == "failed" else "success",
                      "lastRun": _et_naive(now - dt.timedelta(hours=1 + i % 5)),
                      "nextRun": _et_naive(now + dt.timedelta(hours=2 + i % 7)),
                      "ranAgoHrs": 1.0, "cadenceHrs": 24.0, "stale": i == 9})
    summary = {"total": len(loops), "ok": sum(l["status"] == "ok" for l in loops),
               "failed": sum(l["status"] == "failed" for l in loops), "killed": 0, "stale": 1, "deferred": 0,
               "never": 0, "running": 1, "pending": 0, "idle": 0}
    _j(repo / "runtime" / "loop-health.json", {"generated": _et_naive(now - dt.timedelta(minutes=4)),
                                               "summary": summary, "attention": 4, "loops": loops})

    # Pipeline + north star (Auctus). Deal titles/channels are the canaries.
    deals = [{"id": f"d{i}", "title": c["prospect_company"] if i == 0 else f"Fake Co {i}",
              "subtitle": c["deal_note"], "stage": ("sourced", "contacted", "meeting", "won")[i % 4],
              "channels": {"email": c["prospect_email"], "phone": c["prospect_phone"]},
              "notes": c["deal_note"], "acv": 2500} for i in range(23)]
    _j(repo / "areas" / "auctus" / "lambo" / "deals.json", {"pipeline": "auctus", "updated": _z(now), "deals": deals})
    today = now.astimezone(UTC).date()
    log = ["date,company,event,from_stage,to_stage,acv,source,notes"]
    for d in range(10):
        day = (today - dt.timedelta(days=d)).isoformat()
        log.append(f"{day},{c['prospect_company']},stage-change,contacted,meeting,,bmw,{c['deal_note']}")
        if d % 3 == 0:
            log.append(f"{day},Fake Co 2,call,,,,dial,{c['contact_name']}")
    _w(repo / "areas" / "auctus" / "lambo" / "log.csv", "\n".join(log) + "\n")
    _w(repo / "areas" / "auctus" / "cruise" / "suppression.txt", f"{c['suppressed_email']}  # 2026-10-01 opted out\n")
    _w(repo / "areas" / "network" / "contacts" / "quintavious-marrowby.md",
       f"---\nname: {c['contact_name']}\nfirm: {c['prospect_company']}\n---\n")

    _j(repo / "os" / "altego" / "dashboard" / "latest.json",
       {"date": today.isoformat(), "taken_at": _z(now - dt.timedelta(hours=6)), "reels_posted": 3, "ig_reach": 1840,
        "note": c["deal_note"]})

    # Self: two non-negotiables with check-ins this week. No health values exist
    # in this store and none may appear even if they did.
    _j(repo / "os" / "self" / "spec.json", {"non_negotiables": [
        {"id": "sleep", "compass_line": "8+ hours of sleep.", "cadence": {"kind": "daily"},
         "cadence_source": "COMPASS", "prompt": "Slept 8+?"},
        {"id": "gym", "compass_line": "At least 4 days/week in the gym.", "cadence": {"kind": "weekly_count", "n": 4},
         "cadence_source": "COMPASS", "prompt": "Gym today?"}]})
    _w(repo / "compass.md", "- 8+ hours of sleep.\n- At least 4 days/week in the gym.\n")
    rows = []
    for d in range(3):
        day = (now.astimezone(UTC) - dt.timedelta(days=d)).date().isoformat()
        rows.append(json.dumps({"day": day, "id": "sleep", "held": True, "outcome_source": "checkin",
                                "recorded_at": _z(now)}))
        rows.append(json.dumps({"day": day, "id": "gym", "held": d != 1, "outcome_source": "checkin",
                                "recorded_at": _z(now)}))
    _w(repo / "os" / "self" / "data" / "checkins.jsonl", "\n".join(rows) + "\n")

    _j(repo / "bin" / "outbound" / "gate.config.json", {"daily_cap": 10, "physical_address": "CANARY 9 Fake St",
                                                        "channel": "gmail", "gate_version": 1})
    audit = []
    for k in range(4):
        t = now - dt.timedelta(minutes=30 * (k + 1))
        audit.append(json.dumps({"ts": t.isoformat(), "decision": "CLICKING" if k < 3 else "DENY", "lane": "auctus",
                                 "to": c["prospect_email"], "subject": c["audit_subject"], "reasons": [c["deal_note"]]}))
    audit.append(json.dumps({"ts": (now - dt.timedelta(minutes=20)).isoformat(), "decision": "SENT",
                             "to": c["prospect_email"], "subject": c["audit_subject"]}))
    _w(repo / "bin" / "outbound" / "audit.jsonl", "\n".join(audit) + "\n")

    _j(repo / "jarvis-voice" / "runtime" / "status.json", {
        "online": True,
        "pending_escalations": [{"id": "e1", "severity": "P1", "from": "ultron", "headline": c["escalation_headline"]},
                                {"id": "e2", "severity": "P0", "from": "dyno", "headline": c["escalation_headline"]}],
        "pending_questions": [{"id": "q1", "from": "extro", "question": c["question_text"], "ts": _z(now)}]})
    _w(repo / "runtime" / "answered-flags.jsonl", json.dumps({"id": "e2"}) + "\n")

    cc_state = root / "cc-state"
    if with_cc:
        items = cc_state / "approvals" / "items"
        for k, lane in enumerate(("autoreply-email", "autoreply-email", "linkedin-exec")):
            _j(items / f"ap-2026102200000{k}-00000000000{k}.json", {
                "id": f"ap-2026102200000{k}-00000000000{k}", "lane": lane, "status": "pending",
                "created_at": _z(now - dt.timedelta(minutes=40 + 25 * k)),
                "expires_at": _z(now + dt.timedelta(hours=10)),
                "payload": {"to": c["approval_recipient"], "body": c["brief_line"]}})
        brief = cc_state / "brief"
        _w(brief / f"{now.astimezone(UTC).date().isoformat()}.md", "\n".join([
            "# Morning command brief", "",
            "## NEEDS KENNETH", f"- APPROVE? email (autoreply-email) from cruise: {c['brief_line']}",
            f"- QUESTION from extro: {c['question_text']}", "",
            "## SENT AS YOU (since the previous brief; from the actions ledger)",
            f"- 10-22 06:05 ET SENT autoreply-email/email -> {c['prospect_email']}: {c['brief_line']}",
            "- Ledger: 3 lines, head deadbeef", "",
            "## Calendar [MISSING]", "- no source", "",
            "## Markets [STALE 30h: state.md]", f"- {c['deal_note']}", ""]))
        _j(brief / "last.json", {"assembled_at": _z(now - dt.timedelta(hours=2)), "markdown": "x"})
        (cc_state / "lanes").mkdir(parents=True, exist_ok=True)
        (cc_state / "ledger").mkdir(parents=True, exist_ok=True)

    cal = root / "calendar"
    if with_calendar:
        base = now.astimezone(UTC).replace(minute=0, second=0, microsecond=0)
        evs = []
        spec = [(2, 1.5, c["calendar_title"]), (3, 1, "MATH 2411 lecture"), (3.5, 1, "Discovery call"),
                (6, 1, "Gym"), (20, 2, "Intern shift"), (27, 1.25, "PHYS 1001 recitation"),
                (30, 0.5, "Zoom sync"), (44, 1, "Dinner")]
        for k, (off, dur, title) in enumerate(spec):
            s = base + dt.timedelta(hours=off)
            evs.append({"id": f"ev{k}", "title": title, "start": s.isoformat(),
                        "end": (s + dt.timedelta(hours=dur)).isoformat(), "all_day": False,
                        "location": c["calendar_location"] if k == 0 else None, "status": "confirmed",
                        "link": c["calendar_meeting_link"]})
        evs.append({"id": "allday", "title": "Holiday", "start": today.isoformat(), "end": today.isoformat(),
                    "all_day": True, "location": None, "status": "confirmed"})
        _j(cal / "fake-account.snapshot.json", {"account": "fake-account", "taken": _z(now - dt.timedelta(minutes=9)),
                                                "window": {}, "events": evs})

    fomc = root / "fomc" / "snapshot.json"
    if with_fomc:
        meeting = (now.astimezone(UTC).date() + dt.timedelta(days=6)).isoformat()
        _j(fomc, {"generated_at": _z(now - dt.timedelta(hours=20)), "forecast": {
            "meeting": meeting, "days_away": 6, "p_cut": 0.04, "p_hold": 0.71, "p_hike": 0.25, "expected_bp": 5.3,
            "market": {"exp_move_bp": 2.1, "p_cut": 0.02, "p_hold": 0.9, "p_hike": 0.08, "call": "hold"},
            "drivers_tightening": [{"name": c["deal_note"]}]}})
    return {"repo": repo, "cc_state": cc_state, "calendar_dir": cal, "fomc": fomc}
