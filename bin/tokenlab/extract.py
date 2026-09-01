#!/usr/bin/env python3
"""extract.py - turn Claude Code's session transcripts into one row per API call.

WHY THIS EXISTS. runtime/agent-usage.log records cost_usd, turns and duration for
_runner dispatches only. It carries no tokens, no model and no effort level, so it
can tell you that a run cost $1.47 and nothing about WHY. The transcripts under
~/.claude/projects/**/*.jsonl carry the full usage object on every assistant
message - model, effort, input/output/thinking tokens, and the cache split by TTL.
That is the substrate a routing decision actually needs.

THE ONE TRAP: DEDUPE ON requestId. A single API response is written to the JSONL
once per content block, so a message with 3 content blocks appears 3 times carrying
the SAME usage object. Summing rows naively over-counts spend by ~3x. Measured on a
live session: 31 assistant rows, 10 real API calls. Every row is keyed by requestId
(falling back to message.id, then uuid) and the first occurrence wins.

DAYS ARE ET, NOT UTC. Same rule as lib/day.mjs - a UTC day boundary reads $0 on a
$151 evening. Timestamps are UTC in the file and converted to America/New_York here.

This layer is Class C: deterministic, no model, no keys, $0 to run.

  python bin/tokenlab/extract.py                 # all projects
  python bin/tokenlab/extract.py --since 2026-08-01
"""
import argparse, json, os, sys, glob
from datetime import datetime, timezone, timedelta

try:
    from zoneinfo import ZoneInfo
    ET = ZoneInfo("America/New_York")
except Exception:                                  # tzdata absent - see header
    ET = timezone(timedelta(hours=-4))             # EDT; correct Mar-Nov only

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PROJECTS = os.path.join(os.path.expanduser("~"), ".claude", "projects")
OUT_DIR = os.path.join(REPO, "runtime", "tokenlab")


def et_parts(ts):
    """ISO-8601 UTC string -> (et_iso, et_date, et_hour). None-safe."""
    if not ts:
        return None, None, None
    try:
        dt = datetime.fromisoformat(ts.replace("Z", "+00:00"))
    except ValueError:
        return None, None, None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    e = dt.astimezone(ET)
    return e.isoformat(), e.strftime("%Y-%m-%d"), e.hour


def rows_from(path, project):
    """Yield one dict per assistant message carrying a usage object."""
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if '"assistant"' not in line:
                continue
            try:
                o = json.loads(line)
            except (json.JSONDecodeError, ValueError):
                continue
            if o.get("type") != "assistant":
                continue
            msg = o.get("message") or {}
            u = msg.get("usage")
            if not u:
                continue
            cc = u.get("cache_creation") or {}
            # cache_creation_input_tokens is the total; the per-TTL split matters
            # because a 1h write costs 2x base input and a 5m write costs 1.25x.
            # When the split is missing, attribute the whole write to 5m - the
            # CHEAPER assumption, so an unexplained number can never inflate a
            # cost case for changing something.
            c5 = cc.get("ephemeral_5m_input_tokens")
            c1 = cc.get("ephemeral_1h_input_tokens")
            total_write = u.get("cache_creation_input_tokens") or 0
            if c5 is None and c1 is None:
                c5, c1 = total_write, 0
            else:
                c5, c1 = c5 or 0, c1 or 0
            st = u.get("server_tool_use") or {}
            det = u.get("output_tokens_details") or {}
            iso, day, hour = et_parts(o.get("timestamp"))
            yield {
                "req": o.get("requestId") or msg.get("id") or o.get("uuid"),
                "ts": iso, "day": day, "hour": hour,
                "project": project,
                "session": o.get("sessionId") or o.get("session_id"),
                "cwd": o.get("cwd"),
                "branch": o.get("gitBranch"),
                "cc_version": o.get("version"),
                "entrypoint": o.get("entrypoint"),
                "sidechain": bool(o.get("isSidechain")),
                "effort": o.get("effort"),
                "model": msg.get("model"),
                "tier": u.get("service_tier"),
                "speed": u.get("speed"),
                "in": u.get("input_tokens") or 0,
                "c5m": c5,
                "c1h": c1,
                "read": u.get("cache_read_input_tokens") or 0,
                "out": u.get("output_tokens") or 0,
                "think": det.get("thinking_tokens") or 0,
                "web_search": st.get("web_search_requests") or 0,
                "web_fetch": st.get("web_fetch_requests") or 0,
            }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--projects", default=PROJECTS)
    ap.add_argument("--since", default=None, help="ET date floor, YYYY-MM-DD")
    ap.add_argument("--out", default=os.path.join(OUT_DIR, "calls.jsonl"))
    a = ap.parse_args()

    if not os.path.isdir(a.projects):
        sys.exit("extract: no transcript dir at %s" % a.projects)

    files = glob.glob(os.path.join(a.projects, "*", "*.jsonl"))
    seen, kept, dropped_dup, dropped_date, bad = set(), [], 0, 0, 0
    for path in files:
        project = os.path.basename(os.path.dirname(path))
        try:
            for r in rows_from(path, project):
                if not r["req"]:
                    bad += 1
                    continue
                if r["req"] in seen:
                    dropped_dup += 1
                    continue
                if a.since and (r["day"] or "") < a.since:
                    dropped_date += 1
                    continue
                seen.add(r["req"])
                kept.append(r)
        except OSError:
            bad += 1

    kept.sort(key=lambda r: r["ts"] or "")
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    with open(a.out, "w", encoding="utf-8") as fh:
        for r in kept:
            fh.write(json.dumps(r, separators=(",", ":")) + "\n")

    meta = {
        "extracted_at": datetime.now(ET).isoformat(),
        "transcript_files": len(files),
        "api_calls": len(kept),
        "duplicate_rows_collapsed": dropped_dup,
        "rows_before_since_filter": dropped_date,
        "unusable_rows": bad,
        "first_day": kept[0]["day"] if kept else None,
        "last_day": kept[-1]["day"] if kept else None,
        "out": a.out,
    }
    with open(os.path.join(OUT_DIR, "meta.json"), "w", encoding="utf-8") as fh:
        json.dump(meta, fh, indent=2)
    print(json.dumps(meta, indent=2))


if __name__ == "__main__":
    main()
