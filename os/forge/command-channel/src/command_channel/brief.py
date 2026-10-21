"""Morning command brief assembler. Class C: no model calls, no network.

Reads EXISTING artifacts read-only and writes <state>/brief/YYYY-MM-DD.md plus
<state>/brief/YYYY-MM-DD.card.json (Adaptive Card 1.5). Delivery to Teams comes
later (PLAN.md blocker 3); this only assembles.

Freshness fix (send-authority override, 2026-10-21): lane state is read LIVE
from each lane's own config/state files at assembly time, never from another
agent's prose. Every section names its sources with mtime and age; a section
whose source is older than its threshold (default 26h) is labelled STALE with
the age, and a missing source is labelled MISSING / "no source". Nothing is
invented to fill a gap.

Budget: readable and actionable in under 5 minutes. Each section is capped;
overflow points at the source path. EXCEPT "SENT AS YOU" (ultron P1-3): it is
Gate 1's only kill-condition detector, so it is never capped, shows one line
per action with its final outcome and the FULL text, covers everything since
the previous brief (and at least the last 24h; 7 days when no brief is on
record), flags CLICKING-with-no-outcome as UNCONFIRMED?, and lists items stuck
in `executing` for more than 15 minutes.

Labels (ultron P3-5): STALE past threshold, MISSING with no source, PARTIAL
when any non-live source is missing, NO RECAP when an OS recap has nothing but
its static manifest.

Card (ultron P2-7): Teams on a tenant Kenneth doesn't own (Seton Hall today)
gets the SKELETON only: section titles, line counts, freshness labels, newest
source time, and the ledger head/lines. No line text. The full card needs the
configured tenant to be owned (approvals.tenant_class). The markdown stays on
the box and must be rendered as text, never as markdown.
"""
from __future__ import annotations

import csv
import datetime as dt
import io
import json
import os
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Optional

from . import approvals
from . import common as c
from . import lanes
from . import ledger

DEFAULT_STALE_H = 26
WEEKLY_STALE_H = 8 * 24
SECTION_MAX_LINES = 12
LINE_MAX_CHARS = 220
CARD_MAX_BYTES = 26000
CARD_TEXT_CHARS = 200
SENT_MIN_WINDOW = dt.timedelta(hours=24)
SENT_FALLBACK_WINDOW = dt.timedelta(days=7)
FINAL = ("SENT", "UNCONFIRMED", "FAILED")
LEDGER_EVENTS = ("KILL_TRIP", "KILL_CLEAR", "CAP_RAISE")
OS_IDS = ("auctus", "altego", "career", "forge", "self")


@dataclass
class Source:
    path: Path
    mtime: Optional[dt.datetime]
    threshold_h: float
    live: bool = False             # state read live at assembly (never stale by construction)

    def age_h(self, now: dt.datetime) -> Optional[float]:
        if self.live:
            return 0.0
        return None if self.mtime is None else max(0.0, (now - self.mtime).total_seconds() / 3600)


@dataclass
class Section:
    title: str
    lines: list[str] = field(default_factory=list)
    sources: list[Source] = field(default_factory=list)
    overflow_hint: Optional[str] = None
    no_source: bool = False
    uncapped: bool = False                 # never cut by SECTION_MAX_LINES / clip()
    manifest_only: bool = False            # an OS recap with nothing but os.json
    card_lines: Optional[list[str]] = None  # shorter lines for the (owned-tenant) card


class Ctx:
    def __init__(self, root: Path, now: dt.datetime):
        self.root, self.now = root, now

    def p(self, rel: str) -> Path:
        return self.root / rel

    def src(self, path: Optional[Path], threshold_h: float = DEFAULT_STALE_H, live: bool = False) -> Source:
        if path is None:
            return Source(Path("(none)"), None, threshold_h)
        if live:
            return Source(path, None, threshold_h, live=True)
        try:
            m = dt.datetime.fromtimestamp(path.stat().st_mtime, c.UTC)
        except OSError:
            m = None
        return Source(path, m, threshold_h)

    def rel(self, p: Path) -> str:
        try:
            return p.relative_to(self.root).as_posix()
        except ValueError:
            return str(p)


# --------------------------------------------------------------- read helpers


def read_text(p: Optional[Path]) -> str:
    if p is None:
        return ""
    try:
        return p.read_text(encoding="utf-8-sig", errors="replace")
    except OSError:
        return ""


def read_json(p: Optional[Path]) -> Any:
    try:
        return json.loads(read_text(p)) if p and p.is_file() else None
    except Exception:
        return None


_DATED = re.compile(r"(\d{4}-\d{2}-\d{2})")


def latest(d: Path, pattern: str) -> Optional[Path]:
    """Newest match by the date in its name, then by mtime."""
    try:
        files = [f for f in d.glob(pattern) if f.is_file()]
    except OSError:
        return None
    if not files:
        return None

    def key(f: Path):
        m = _DATED.search(f.name)
        try:
            mt = f.stat().st_mtime
        except OSError:
            mt = 0
        return (m.group(1) if m else "", mt)
    return max(files, key=key)


def frontmatter(text: str) -> dict:
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end < 0:
        return {}
    out = {}
    for line in text[3:end].splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip()
    return out


def section_body(text: str, heading_prefix: str) -> list[str]:
    """Non-empty lines under the first '## <heading_prefix>...' up to the next '## '."""
    lines = text.splitlines()
    out: list[str] = []
    inside = False
    for ln in lines:
        if ln.startswith("## "):
            if inside:
                break
            inside = ln[3:].strip().lower().startswith(heading_prefix.lower())
            continue
        if inside and ln.strip():
            out.append(ln.rstrip())
    return out


def clip(s: str, n: int = LINE_MAX_CHARS) -> str:
    s = " ".join(s.split())
    return s if len(s) <= n else s[: n - 1] + "…"


def fmt_age(h: Optional[float]) -> str:
    if h is None:
        return "missing"
    return f"{h:.0f}h" if h < 48 else f"{h / 24:.1f}d"


# --------------------------------------------------------------- sections


def sec_os(cx: Ctx) -> list[Section]:
    chairman = latest(cx.p("JARVIS/wiki/raw/agents/chairman"), "*-executive-brief.md")
    ch_text = read_text(chairman)
    rollups = {"auctus": (latest(cx.p("JARVIS/wiki/raw/agents/rolls"), "*-auctus-rollup.md"), "Auctus"),
               "altego": (latest(cx.p("JARVIS/wiki/raw/agents/maybach"), "*-altego-rollup.md"), "Alt. Ego")}
    chair_heading = {"auctus": "Auctus", "altego": "Alt. Ego", "career": "Career", "self": "Self",
                     "forge": "Fleet health"}
    out = []
    for os_id in OS_IDS:
        manifest = cx.p(f"os/{os_id}/os.json")
        m = read_json(manifest) or {}
        ident = m.get("identity") or {}
        title = f"{os_id}" + (f" ({ident.get('codename')})" if ident.get("codename") else "")
        s = Section(f"OS recap: {title}")
        s.sources.append(cx.src(manifest, 24 * 365))
        ns = m.get("north_star")
        if ns:
            s.lines.append("North star: " + clip(ns if isinstance(ns, str) else json.dumps(ns, ensure_ascii=False), 160))
        if os_id in rollups and rollups[os_id][0] is not None:
            rp = rollups[os_id][0]
            s.sources.append(cx.src(rp, WEEKLY_STALE_H))
            one = section_body(read_text(rp), "The one thing")
            if one:
                s.lines.append("Weekly one thing: " + clip(" ".join(one), 300))
        elif os_id in rollups:
            s.sources.append(cx.src(None, WEEKLY_STALE_H))
        if chairman is not None:
            body = section_body(ch_text, chair_heading[os_id])
            if body:
                s.sources.append(cx.src(chairman))
                s.lines += ["Chairman: " + clip(b.lstrip("-* ")) for b in body[:4]]
        mem = cx.p(f"os/{os_id}/MEMORY.md")
        mem_lines = [ln for ln in read_text(mem).splitlines() if re.match(r"^- \d{4}-\d{2}-\d{2}", ln)]
        if mem_lines:
            s.sources.append(cx.src(mem, 72))
            s.lines += ["Memory: " + clip(ln[2:], 200) for ln in mem_lines[-2:]]
        if not s.lines:
            s.no_source = True
        out.append(s)
    if chairman is None:
        out[0].lines.insert(0, "Chairman executive brief: MISSING")
    return out


def sec_markets(cx: Ctx) -> Section:
    s = Section("Markets")
    state = cx.p("areas/personal/kenny/state.md")
    comm = cx.p("areas/personal/kenny/commentary.md")
    reads = [ln for ln in read_text(state).splitlines() if re.match(r"^- \d{4}-\d{2}-\d{2} \d{2}:\d{2} \|", ln)]
    if reads:
        s.sources.append(cx.src(state))
        s.lines.append("Last read: " + clip(reads[-1][2:], 300))
    tape = section_body(read_text(comm), "Tape")
    if tape:
        s.sources.append(cx.src(comm))
        s.lines += [clip(t.lstrip("-* ")) for t in tape[:5]]
    if not s.lines:
        s.no_source = True
        s.lines.append("no source: kenny state.md / commentary.md not found")
    s.lines.append("Tape thresholds for pings are default, unratified (config/ping_policy.json).")
    return s


def sec_calendar(cx: Ctx) -> Section:
    s = Section("Calendar")
    lad = os.environ.get("LOCALAPPDATA")
    watch = Path(lad) / "jarvis" / "calendar-mcp" / "_watch" if lad else None
    changes = watch / "changes.jsonl" if watch else None
    if changes and changes.is_file():
        s.sources.append(cx.src(changes))
        rows = []
        for ln in read_text(changes).splitlines()[-200:]:
            try:
                r = json.loads(ln)
            except Exception:
                continue
            ts = r.get("ts") or r.get("at") or ""
            try:
                if (cx.now - c.parse_ts(ts)) > dt.timedelta(hours=24):
                    continue
            except Exception:
                continue
            rows.append(clip(f"{r.get('change', r.get('kind', 'change'))}: {r.get('summary', r.get('title', ''))}"))
        s.lines += rows or ["no calendar changes in the last 24h"]
    else:
        s.no_source = True
        s.lines.append("no source: no local calendar artifact on this box (calendar-mcp watch cache absent). "
                       "Not inferred.")
    return s


def _answered_ids(cx: Ctx) -> set[str]:
    ids = set()
    for ln in read_text(cx.p("runtime/answered-flags.jsonl")).splitlines():
        try:
            ids.add(str(json.loads(ln).get("id")))
        except Exception:
            continue
    return ids


def sec_needs(cx: Ctx) -> Section:
    s = Section("NEEDS KENNETH")
    try:
        pend = approvals.list_items("pending")
        s.sources.append(cx.src(c.sub("approvals") / "items", live=True))
    except Exception as exc:
        pend = []
        s.lines.append(f"approvals queue unreadable: {exc}")
    for it in pend:
        try:
            if c.parse_ts(it["expires_at"]) <= cx.now:
                continue
        except Exception:
            continue
        s.lines.append(f"APPROVE? {it['action_type']} ({it['lane']}) from {it['origin_agent']}: "
                       f"tap the card, or `cc.py card {it['id']}`; expires "
                       f"{c.to_eastern(c.parse_ts(it['expires_at'])).strftime('%a %H:%M ET')}")
    status = cx.p("jarvis-voice/runtime/status.json")
    st = read_json(status)
    if st is not None:
        s.sources.append(cx.src(status))
        answered = _answered_ids(cx)
        for e in st.get("pending_escalations") or []:
            if str(e.get("id")) not in answered:
                s.lines.append(clip(f"ESCALATION [{e.get('severity')}] {e.get('from')}: {e.get('headline')}"
                                    f" -> answer in the cockpit flag card"))
        for q in st.get("pending_questions") or []:
            if str(q.get("id")) not in answered:
                s.lines.append(clip(f"QUESTION from {q.get('from')}: {q.get('question')} -> reply in the cockpit"))
    chairman = latest(cx.p("JARVIS/wiki/raw/agents/chairman"), "*-executive-brief.md")
    flags = section_body(read_text(chairman), "Flags for Kenneth")
    if flags:
        s.sources.append(cx.src(chairman))
        s.lines += ["CHAIRMAN FLAG: " + clip(f.lstrip("-* 0123456789.")) for f in flags[:4]]
    inbox = cx.p("inbox.md")
    task = [ln for ln in section_body(read_text(inbox), "For your task tool") if re.match(r"^- \[P[01]\]", ln)]
    if task:
        s.sources.append(cx.src(inbox))
        s.lines += ["INBOX " + clip(t[2:]) for t in task[:4]]
    batch = c.sub("outbox") / "batch.jsonl"
    if batch.is_file():
        recent = []
        for ln in read_text(batch).splitlines():
            try:
                r = json.loads(ln)
                if (cx.now - c.parse_ts(r["ts_utc"])) <= dt.timedelta(hours=24):
                    recent.append(r)
            except Exception:
                continue
        if recent:
            s.lines.append(f"{len(recent)} batched alert(s) in the last 24h: {cx.rel(batch)}")
    if not s.lines:
        s.lines.append("nothing waiting on you")
    s.overflow_hint = "jarvis-voice/runtime/status.json, inbox.md, cc.py list --status pending"
    return s


def sec_loops(cx: Ctx) -> Section:
    s = Section("Loop reports")
    hunter = latest(cx.p("JARVIS/wiki/raw/agents/hunter"), "*-hunter-daily.md")
    if hunter:
        fm = frontmatter(read_text(hunter))
        s.sources.append(cx.src(hunter))
        s.lines.append(f"Applications (hunter): sourced {fm.get('sourced', '?')}, packets {fm.get('packets', '?')}, "
                       f"submitted {fm.get('submitted', '?')}")
    sweep = cx.p("areas/career/leads/sweep-log.csv")
    if sweep.is_file():
        rows = list(csv.DictReader(io.StringIO(read_text(sweep))))
        if rows:
            r = rows[-1]
            s.sources.append(cx.src(sweep))
            s.lines.append(f"Programs/postings sweep {r.get('date')}: net new {r.get('net_new')}, relevant "
                           f"{r.get('relevant')}, pending {r.get('pending')}, approved {r.get('approved')}, "
                           f"submitted {r.get('submitted')}")
    lh = cx.p("runtime/loop-health.json")
    h = read_json(lh)
    bad_loops: list[str] = []
    if h:
        s.sources.append(cx.src(lh))
        sm = h.get("summary") or {}
        s.lines.append("Loops: " + ", ".join(f"{k} {v}" for k, v in sm.items() if v))
        for lp in (h.get("loops") or []):
            if lp.get("status") in ("failed", "killed") or lp.get("stale"):
                bad_loops.append(f"{lp.get('name')} ({lp.get('status')}{', stale' if lp.get('stale') else ''})")
    cq = cx.p("areas/network/connect/queue.json")
    q = read_json(cq)
    if q:
        s.sources.append(cx.src(cq))
        due = [f for f in q.get("followups") or [] if (f.get("days_overdue") or 0) >= 0 and not f.get("replied")]
        s.lines.append(f"Networking: {len(q.get('moves') or [])} moves queued, {len(due)} follow-ups due")
    audit = cx.p("bin/outbound/audit.jsonl")
    out_24 = 0
    if audit.is_file():
        s.sources.append(cx.src(audit, 24 * 30))
        for ln in read_text(audit).splitlines():
            try:
                r = json.loads(ln)
                if r.get("decision") == "SENT" and (cx.now - c.parse_ts(r.get("ts"))) <= dt.timedelta(hours=24):
                    out_24 += 1
            except Exception:
                continue
    s.lines.append(f"Email out (Auctus send log, 24h): {out_24}. Email in: no source "
                   f"(hermes-mail triage is not registered).")
    if bad_loops:
        more = f" (+{len(bad_loops) - 4} more in runtime/loop-health.json)" if len(bad_loops) > 4 else ""
        s.lines.append(clip(f"Failing/stale loops: {', '.join(bad_loops[:4])}{more}", 400))
    return s


def sec_kpis(cx: Ctx) -> Section:
    s = Section("KPI snapshot")
    board = cx.p("areas/auctus/lambo/board.md")
    funnel = section_body(read_text(board), "Funnel")
    if funnel:
        s.sources.append(cx.src(board))
        s.lines.append("Auctus funnel: " + clip(", ".join(f.lstrip("-* ").replace("**", "") for f in funnel), 300))
    dash = cx.p("os/altego/dashboard/latest.json")
    d = read_json(dash)
    if d:
        s.sources.append(cx.src(dash, 72))
        d7 = d.get("d7") or {}
        nz = [f"{k} {v}" for k, v in d7.items() if v]
        zeros = len(d7) - len(nz)
        s.lines.append("Alt. Ego 7d: " + clip(", ".join(nz) + (f" ({zeros} metrics at 0)" if zeros else ""), 300))
        s.lines.append(f"Instagram reach: {d.get('ig_reach') if d.get('ig_reach') is not None else 'no data'}")
    perf = cx.p("areas/content/auctus/performance.jsonl")
    if perf.is_file():
        rows = [ln for ln in read_text(perf).splitlines() if ln.strip()]
        s.sources.append(cx.src(perf, 24 * 14))
        s.lines.append(f"Auctus posts tracked: {len(rows)}")
    s.lines.append("LinkedIn KPIs: no source.")
    return s


def sec_lane_state(cx: Ctx) -> Section:
    """LIVE from each lane's own state files. Never from prose."""
    s = Section("Send lanes (live state)")
    gate = cx.p("bin/outbound/gate.config.json")
    g = read_json(gate)
    ks = cx.p("bin/outbound/KILLSWITCH")
    if g is not None:
        s.sources.append(cx.src(gate, 24 * 365))
        today = cx.now.astimezone(c.UTC).date().isoformat()     # send_cdp counts its cap per UTC day
        clicked = 0
        audit = cx.p("bin/outbound/audit.jsonl")
        for ln in read_text(audit).splitlines():
            try:
                r = json.loads(ln)
            except Exception:
                continue
            if r.get("decision") == "CLICKING" and str(r.get("ts", "")).startswith(today):
                clicked += 1
        s.lines.append(f"Auctus email auto-send (cruise gate): killswitch {'DOWN' if ks.exists() else 'up (not present)'}, "
                       f"physical_address {'set' if g.get('physical_address') else 'UNSET (gate denies all)'}, "
                       f"cap {g.get('daily_cap')}/day UTC, {clicked} transported today (UTC)")
    else:
        s.lines.append("Auctus email auto-send: gate.config.json MISSING")
    batches = latest(cx.p("runtime/autosend"), "*.json")
    if batches:
        s.sources.append(cx.src(batches, 24 * 30))
        s.lines.append(f"  last autosend batch file: {cx.rel(batches)}")
    outlook = cx.p("bin/network/outlook_send.py")
    s.lines.append("S&T Outlook backup auto-send: " + ("transport present: " + cx.rel(outlook) if outlook.exists()
                                                       else "NOT BUILT (bin/network/outlook_send.py absent)"))
    try:
        for st in lanes.status(cx.now):
            reason = "; ".join(st["reasons"]) if st["reasons"] else "ok"
            cnt = f", {st['count_today']}/{st['cap']} today ET" if st.get("cap") is not None else ""
            s.lines.append(clip(f"{st['lane']}: {'LIVE' if st['allowed'] else st['mode'].upper()}{cnt} ({reason})"))
        s.sources.append(cx.src(c.sub("lanes"), live=True))
    except Exception as exc:
        s.lines.append(f"command-channel lanes: state unreadable ({exc}); treat as killed")
    return s


def sec_sent_as_you(cx: Ctx) -> Section:
    s = Section("SENT AS YOU (last 24h, from the actions ledger)")
    lp = ledger.path()
    s.sources.append(cx.src(lp, live=True))
    v = ledger.verify()
    if not v.ok:
        s.lines.append(f"LEDGER CHAIN BROKEN at line {v.first_break}: {v.reason}. Counts below are not trustworthy.")
    n = 0
    for r in ledger.records():
        try:
            if (cx.now - c.parse_ts(r.get("ts_utc"))) > dt.timedelta(hours=24):
                continue
        except Exception:
            continue
        if r.get("outcome") not in ("SENT", "UNCONFIRMED", "CLICKING", "KILL_TRIP", "FAILED"):
            continue
        n += 1
        when = str(r.get("ts_et", ""))[11:16]
        text = r.get("text") or r.get("note") or ""
        s.lines.append(clip(f"{when} ET {r.get('outcome')} {r.get('lane')}/{r.get('channel')} -> "
                            f"{r.get('recipient') or '-'}: {text}"))
    if n == 0:
        s.lines.append("nothing sent as you in the last 24h")
    s.overflow_hint = f"{lp} (cc.py ledger verify)"
    return s


# --------------------------------------------------------------- assemble


def freshness(sec: Section, now: dt.datetime) -> tuple[str, list[str]]:
    """-> (label, source lines). Label is OK, STALE <age>: <source> or MISSING."""
    worst: Optional[tuple[float, Path]] = None
    lines = []
    missing = False
    for s in sec.sources:
        age = s.age_h(now)
        if s.live:
            lines.append(f"{s.path} (read live at assembly)")
            continue
        lines.append(f"{s.path} (mtime {s.mtime.isoformat(timespec='minutes') if s.mtime else 'missing'}, "
                     f"age {fmt_age(age)})")
        if age is None:
            missing = True
        elif age > s.threshold_h and (worst is None or age > worst[0]):
            worst = (age, s.path)
    if sec.no_source or (missing and not sec.lines):
        return "MISSING", lines
    if worst is not None:
        return f"STALE {fmt_age(worst[0])}: {worst[1].name}", lines
    return "OK", lines


def assemble(root: Optional[Path] = None, now: Optional[dt.datetime] = None) -> tuple[list[Section], dt.datetime]:
    root = root or c.REPO
    now = now or c.now_utc()
    cx = Ctx(root, now)
    secs: list[Section] = []
    builders = [sec_needs, sec_lane_state, sec_sent_as_you, sec_os, sec_markets, sec_calendar, sec_loops, sec_kpis]
    for b in builders:
        try:
            r = b(cx)
            secs += r if isinstance(r, list) else [r]
        except Exception as exc:          # one broken source never kills the brief
            secs.append(Section(b.__name__.replace("sec_", "").replace("_", " "),
                                [f"section failed to assemble: {type(exc).__name__}: {exc}"], no_source=True))
    return secs, now


def to_markdown(secs: list[Section], now: dt.datetime) -> str:
    et = c.to_eastern(now)
    out = [f"# Morning command brief — {et.strftime('%a %Y-%m-%d')}",
           f"_Assembled {et.strftime('%H:%M ET')} from local artifacts. Class C: no model, no network. "
           f"Sections older than their threshold are marked STALE._", ""]
    for s in secs:
        label, src_lines = freshness(s, now)
        tag = "" if label == "OK" else f" [{label}]"
        out.append(f"## {s.title}{tag}")
        body = s.lines[:SECTION_MAX_LINES]
        out += [f"- {c.escape_hidden(ln)[0]}" for ln in body]
        if len(s.lines) > SECTION_MAX_LINES:
            out.append(f"- … {len(s.lines) - SECTION_MAX_LINES} more: {s.overflow_hint or 'see sources'}")
        out.append("<sub>sources: " + "; ".join(src_lines or ["none"]) + "</sub>")
        out.append("")
    return "\n".join(out)


def to_card(secs: list[Section], now: dt.datetime, md_path: Path) -> dict:
    et = c.to_eastern(now)
    body: list[dict] = [{"type": "TextBlock", "size": "Medium", "weight": "Bolder", "wrap": True,
                         "text": f"Morning brief {et.strftime('%a %b %d, %H:%M ET')}"}]
    for s in secs:
        label, _ = freshness(s, now)
        body.append({"type": "TextBlock", "weight": "Bolder", "wrap": True, "spacing": "Medium",
                     "text": s.title + ("" if label == "OK" else f" [{label}]"),
                     "color": "Default" if label == "OK" else "Warning"})
        lines = [c.escape_hidden(ln)[0] for ln in s.lines[:SECTION_MAX_LINES]]
        if len(s.lines) > SECTION_MAX_LINES:
            lines.append(f"… {len(s.lines) - SECTION_MAX_LINES} more in the full brief")
        body.append({"type": "RichTextBlock", "inlines": [{"type": "TextRun", "text": "\n".join(lines)}]})
    card = {"type": "AdaptiveCard", "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
            "version": "1.5", "body": body}
    dropped = 0
    while len(c.canonical_bytes(card)) > CARD_MAX_BYTES and len(body) > 3:
        del body[-2:]                      # one section = heading + RichTextBlock
        dropped += 1
    tail = f"Full brief: {md_path}"
    if dropped:
        tail = f"{dropped} section(s) did not fit the card. " + tail
    body.append({"type": "TextBlock", "wrap": True, "isSubtle": True, "text": tail})
    return card


def build(root: Optional[Path] = None, now: Optional[dt.datetime] = None,
          out_dir: Optional[Path] = None) -> dict:
    secs, now = assemble(root, now)
    out_dir = out_dir or c.sub("brief")
    day = c.et_day(now)
    md_path = out_dir / f"{day}.md"
    card_path = out_dir / f"{day}.card.json"
    md = to_markdown(secs, now)
    c.atomic_write_bytes(md_path, md.encode("utf-8"))
    c.atomic_write_json(card_path, to_card(secs, now, md_path))
    return {"markdown": str(md_path), "card": str(card_path), "sections": len(secs),
            "stale": [s.title for s in secs if freshness(s, now)[0].startswith("STALE")],
            "missing": [s.title for s in secs if freshness(s, now)[0] == "MISSING"],
            "lines": md.count("\n") + 1}
