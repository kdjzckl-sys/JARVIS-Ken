"""The Auctus outreach desk: one list a day of who to call, email and connect with, and the one-line log.

Kenneth 2026-11-20: "create a system of outreach for Auctus". The machine drafts plenty: log.csv holds
1,065 `drafted` rows against 18 `email-sent`, 24 LinkedIn invites and 7 logged calls. The SOP already says
the constraint is the send verb (docs/outreach-sop.md section 0). So this adds no drafting. It keeps every
lead on one cadence (cadence.json), works out each lead's next touch from what really happened, and hands
Kenneth a capped list for the day. Every touch is still his to make.

Class C: deterministic, no model, no network, NO SEND PATH. It reads the stores below; it writes only
desk/<date>.md + desk/<date>.json next to this file, and `log` appends one row to lambo's log.csv.

  py -3 -I os/auctus/outreach/desk.py                     # today's desk (ET date)
  py -3 -I os/auctus/outreach/desk.py --date 2026-11-23   # a given day
  py -3 -I os/auctus/outreach/desk.py score [--date D]    # this ISO week: touches, outcomes, north star
  py -3 -I os/auctus/outreach/desk.py log <lead> call --outcome voicemail --note "asked for Tom, in Tue"
  py -3 -I os/auctus/outreach/desk.py log <lead> email | li-invite | li-dm | reply | booked  [--note ...]

Reads (all read-only)
  areas/auctus/lambo/deals.json            stage, channels, qual, notes (Kenneth's dated call notes "11/16: ...")
  areas/auctus/lambo/log.csv               call / email-sent / linkedin-invite-sent / linkedin-dm-sent / stage rows
  areas/auctus/enrich/channels.json        bosch sidecar; only confidence == "verified" emails are usable
  areas/auctus/cruise/suppression.txt      bounces and opt-outs (email off for good)
  os/auctus/outbound/followups/state.json  SHU Outlook email threads and their touch-2/3 status
  areas/auctus/lambo/open-today.json       who is open right now (hours sidecar ranking)
  os/auctus/inbound/inbound.jsonl          held calls (score only)

Rules it enforces (cadence.json holds the numbers)
  - One cadence for every lead: call, email and LinkedIn over 10 business days, then rest.
  - A new lead enters only with a STRONG dated signal (Kenneth 2026-11-12). Leads he has already spoken to
    are worked regardless. Dated-but-unchecked BMW signals go to a signal-check queue, not onto the desk.
  - Email only to a verified address or a thread already sent; never to a suppressed one.
  - Stop for good on not-interested / remove / do-not-call; phone off on a bad number; any reply, callback
    request or booking goes to lambo first.
  - Daily caps keep the desk to roughly three hours.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
DEALS = REPO / "areas" / "auctus" / "lambo" / "deals.json"
LOG = REPO / "areas" / "auctus" / "lambo" / "log.csv"
SIDECAR = REPO / "areas" / "auctus" / "enrich" / "channels.json"
SUPPRESSION = REPO / "areas" / "auctus" / "cruise" / "suppression.txt"
FOLLOWUPS = REPO / "os" / "auctus" / "outbound" / "followups" / "state.json"
OPEN_TODAY = REPO / "areas" / "auctus" / "lambo" / "open-today.json"
INBOUND = REPO / "os" / "auctus" / "inbound" / "inbound.jsonl"
SHU_INDEX = HERE / "shu-drafts.json"      # shu_drafts_index.ps1 (read-only Outlook): drafts by folder + Sent Items
CADENCE = HERE / "cadence.json"
OUT = HERE / "desk"

ET = ZoneInfo("America/New_York")
HOLIDAYS = {dt.date(2026, 11, 26), dt.date(2026, 12, 25), dt.date(2027, 1, 1)}
EPISODE_GAP_DAYS = 30          # touches further apart than this start a new sequence
GRACE_BDAYS = 5                # a sequence still counts as running this long past its last step

TZ_BY_STATE = {"CA": "America/Los_Angeles", "WA": "America/Los_Angeles", "OR": "America/Los_Angeles",
               "NV": "America/Los_Angeles", "AZ": "America/Phoenix", "CO": "America/Denver",
               "UT": "America/Denver", "NM": "America/Denver", "TX": "America/Chicago",
               "IL": "America/Chicago", "MN": "America/Chicago", "WI": "America/Chicago",
               "MO": "America/Chicago", "TN": "America/Chicago", "LA": "America/Chicago",
               "OK": "America/Chicago", "KS": "America/Chicago", "IA": "America/Chicago"}
STATE_TAG = re.compile(r",\s*([A-Z]{2})\b")

# Kenneth's own dated notes inside deals.json notes: "11/16: left voicemail". The colon is what separates
# them from prose like "Gap 6/7." (89 such notes on 2026-11-20).
DATED_NOTE = re.compile(r"(?<![\d/])(1[0-2]|0?[1-9])/([12]\d|3[01]|0?[1-9]):\s*(.*?)(?=(?:\s{2,}|\s·\s|\s/\s)(?:1[0-2]|0?[1-9])/\d{1,2}:|\s·\s|$)")
LOST = re.compile(r"\bnot (?:\w+ ){0,4}interested\b|\bno interest\b|\bremove (?:me|us|them|him|her)\b|\bdo not call\b|"
                  r"\bdon'?t call\b|\bstop calling\b|\bnot a fit\b|\bwe'?re (?:all )?set\b|\bno thanks\b", re.I)
BAD_PHONE = re.compile(r"\bwrong number\b|\bbad number\b|\bdisconnected\b|\bnot in service\b|"
                       r"\bno longer in service\b|\binvalid number\b|\bfax (?:line|number|tone)\b", re.I)
CALLBACK = re.compile(r"\bcall (?:\w+ )?back\b|\bcallback\b|\bcall again\b|\bremind me to call\b|"
                      r"\btry (?:again )?(?:tomorrow|tmr|tmrw|next week|monday|tuesday|wednesday|thursday|friday)\b|"
                      r"\bin the office (?:on |tomorrow|tmr)|\bback (?:on|in) (?:monday|tuesday|wednesday|thursday|friday)", re.I)
# BMW's analyst notes use the same "07/10: ..." prefix ("07/10: Founder/owner ... DATED 2nd-office signal").
# Those are research, not a call. Kenneth's call notes are short and carry none of these markers.
ANALYST = re.compile(r"Signal:|SIGNAL|\bBMW\b|\bGap \d|corroborat|verified|NET-NEW|\bsources?\b|https?://|\bD&B\b|"
                     r"\bemployees\b|\blic\.|LinkedIn confirmed|\bAlt line\b|\boffice line\b|\broster\b|\bHQ\b|\bADV\b|"
                     r"Form D|name-only|single-source|\bfounded\b|\bBBB\b|\bin batch\b|\bthis run\b|\bband\b", re.I)
KENNETH_NOTE_MAX = 160
CALLBACK_STALE_BDAYS = 15      # a callback request older than ~3 weeks is a re-engage, not a callback


def is_kenneth_note(text: str) -> bool:
    return len(text) <= KENNETH_NOTE_MAX and not ANALYST.search(text)


DIAL_ONLY = re.compile(r"^\s*(?:\[[\w-]+\]\s*)?(?:t=\S+\s*)?(?:dialed|called|no answer|busy|left (?:a )?(?:voicemail|vm|message)|voicemail|vm)\b", re.I)


def is_conversation(text: str) -> bool:
    """A real exchange with a person at the firm (warm-250's A/B line): not a dial, a voicemail or a gatekeeper."""
    return not (DIAL_ONLY.search(text) or VOICEMAIL.search(text) or GATEKEEPER.search(text))


VOICEMAIL = re.compile(r"\bvoicemail\b|\bvm\b|\bno answer\b|\bdidn'?t pick up\b|\bno one picked\b|\bleft (?:a )?message\b", re.I)
GATEKEEPER = re.compile(r"\bgk\b|\bgatekeeper\b|\breceptionist\b|\bassistant\b|\bfront desk\b|\bin a meeting\b|\bnot in\b", re.I)
WEEKDAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
ROLE_LOCAL = {"info", "contact", "office", "admin", "hello", "sales", "support", "team", "mail", "inquiries",
              "inquiry", "general", "service", "help", "hr", "careers", "jobs", "billing", "accounts", "reception"}
OPEN_RANK = {"open-now": 0, "opens-later": 1, "likely-open": 2, "unknown": 3, "closed": 4}
EVENT_CHANNEL = {"call": "call", "email-sent": "email", "linkedin-invite-sent": "linkedin",
                 "linkedin-dm-sent": "linkedin"}


# ---------------------------------------------------------------- dates
def et_today() -> dt.date:
    return dt.datetime.now(ET).date()


def is_bday(d: dt.date) -> bool:
    return d.weekday() < 5 and d not in HOLIDAYS


def bday_add(d: dt.date, n: int) -> dt.date:
    while not is_bday(d):
        d += dt.timedelta(days=1)
    while n > 0:
        d += dt.timedelta(days=1)
        if is_bday(d):
            n -= 1
    return d


def bdays_between(a: dt.date, b: dt.date) -> int:
    """Business days from a to b (0 if same day; negative if b is before a)."""
    if b < a:
        return -bdays_between(b, a)
    n, d = 0, a
    while d < b:
        d += dt.timedelta(days=1)
        if is_bday(d):
            n += 1
    return n


def note_date(month: int, day: int, today: dt.date) -> dt.date | None:
    year = today.year if month <= today.month else today.year - 1
    try:
        return dt.date(year, month, day)
    except ValueError:
        return None


def next_weekday(after: dt.date, name: str) -> dt.date:
    target = WEEKDAYS.index(name)
    d = after + dt.timedelta(days=1)
    while d.weekday() != target:
        d += dt.timedelta(days=1)
    return d


def callback_due(text: str, said_on: dt.date) -> dt.date:
    t = text.lower()
    for name in WEEKDAYS[:5]:
        if re.search(r"\b" + name + r"\b", t):
            return next_weekday(said_on, name)
    if "next week" in t:
        return next_weekday(said_on, "monday")
    return bday_add(said_on, 1)


# ---------------------------------------------------------------- stores
def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", (s or "").lower().replace("&", "and"))


def load_json(p: Path, default):
    try:
        return json.loads(p.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return default


def load_log() -> list[dict]:
    try:
        with LOG.open(encoding="utf-8", errors="replace", newline="") as fh:
            return list(csv.DictReader(fh))
    except OSError:
        return []


def suppressed() -> set[str]:
    try:
        out = set()
        for ln in SUPPRESSION.read_text(encoding="utf-8").splitlines():
            a = ln.split("#", 1)[0].strip().lower()     # "addr  # bounced 2026-10-20 (...)"
            if a:
                out.add(a)
        return out
    except OSError:
        return set()


def lead_state(deal: dict) -> str:
    v = str(deal.get("hq_state") or "").strip().upper()
    if len(v) == 2:
        return v
    tags = STATE_TAG.findall(str(deal.get("subtitle") or "")) or STATE_TAG.findall(str(deal.get("notes") or "")[-80:])
    return tags[-1] if tags else ""


def dm_name(deal: dict) -> str:
    """The person to ask for. Subtitles are "Name · Title"; some carry a double-encoded or broken middle dot."""
    sub = str(deal.get("subtitle") or "")
    return re.split(r"\s+(?:·|Â·|�)\s+", sub)[0].strip()[:40]


# Kenneth's strong-signal list (2026-11-12, os/auctus/2026-11-12-upmarket-10mm-segment.md): an ops/admin/
# finance/CS/coordinator/estimator opening, an acquisition or merger, a new location or relocation, a C-suite
# or managing-partner change, a new practice. A BMW signal that is dated, rated 4+, inside 18 months AND names
# one of these is auto-checked strong; the desk prints the category so the call opens on the event.
# "platform" is NOT an M&A word: "runs the Qualia Connect platform" is a tool, not a deal (seen 2026-11-20).
STRONG_CATEGORIES = {
    "m&a": r"\b(acquir|acquisition|merg|combined with|joined the firm|joins? forces|tuck-?in|add-?on)",
    "leadership": r"\b(named|appoint|hired|promot|joins? as|new) .{0,40}\b(ceo|coo|cfo|cto|president|managing (partner|director)|chief|partner|principal|head of)",
    "new-location": r"\b(open(ed|s|ing)? (a |its |their )?(new |second |\w+ )?(office|location|branch|studio|showroom|store)|new (office|location|branch|headquarters|hq)|relocat|expan(d|sion) (to|into))",
    "ops-hiring": r"\b(hiring|job|open role|opening|careers?|posting|recruit).{0,60}\b(operations?|admin|office manager|coordinator|estimator|bookkeep|accounting|controller|customer service|closing|processor|dispatcher|scheduler)",
    "new-practice": r"\b(launch(ed|es)?|new (practice|division|fund|service line|department)|closed .{0,20}fund)",
}
MONTHS = {m: i for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
SIG_DATE = re.compile(r"(20(?:25|26))-(\d\d)(?:-(\d\d))?|(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.? (?:(\d{1,2}), )?(20(?:25|26))")
STRONG_WINDOW_DAYS = 548       # ~18 months


def latest_signal_date(text: str) -> dt.date | None:
    best = None
    for m in SIG_DATE.finditer(text):
        try:
            if m.group(1):
                d = dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3) or 1))
            else:
                d = dt.date(int(m.group(6)), MONTHS[m.group(4)[:3].lower()], int(m.group(5) or 1))
        except ValueError:
            continue
        best = d if not best or d > best else best
    return best


def signal_of(deal: dict, today: dt.date | None = None) -> tuple[str, str]:
    """(tier, text). tier: strong | checked-no | dated | undated | none. An auto-checked signal's text starts
    with its category, e.g. "[m&a] Acquired MAKRAF IME ..."."""
    today = today or et_today()
    n = deal.get("notes") or ""
    m = re.search(r"SIGNAL CHECK[^:]{0,30}?\(?STRONG\)?:?\s*(.+?)(?=\s·\s|\s/\s|$)", n)
    if m:
        return "strong", m.group(1)[:170]
    if re.search(r"SIGNAL CHECK[^·/]{0,20}no strong", n):
        return "checked-no", ""
    sig = re.search(r"Signal:\s*(.+?)(?=\s·\s|$)", n)
    text = sig.group(1)[:170] if sig else ""
    if "signal-first" in str(deal.get("source") or ""):
        return "strong", text
    score = re.search(r"\bsignal (\d)\b", n)
    when = latest_signal_date(sig.group(1)) if sig else None
    if when and score and int(score.group(1)) >= 4:
        if when <= today and (today - when).days <= STRONG_WINDOW_DAYS:
            for cat, rx in STRONG_CATEGORIES.items():
                if re.search(rx, sig.group(1), re.I):
                    return "strong", f"[{cat}] {text}"
        return "dated", text
    return ("undated" if sig else "none"), text


def usable_email(deal: dict, side: dict, sent_to: set[str], supp: set[str]) -> tuple[str, str]:
    """(address, why). Only a verified address or one already in a sent thread; never a suppressed one."""
    sc = ((side.get(deal["id"]) or {}).get("channels") or {}).get("email") or {}
    cands = []
    if sc.get("confidence") == "verified" and sc.get("value"):
        cands.append((sc["value"], "verified"))
    raw = str((deal.get("channels") or {}).get("email") or "")
    for a in re.findall(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}", raw):
        if a.lower() in sent_to:
            cands.append((a, "thread"))
    for a, why in cands:
        if a.lower() not in supp:
            return a, why
    return "", ""


# ---------------------------------------------------------------- touches
EMAIL_RX = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")


def lead_addresses(deal: dict, side: dict, fu_rows: list[dict]) -> set[str]:
    """Every address on file for a lead (any confidence): used only to RECOGNISE a draft or a sent email."""
    out = {a.lower() for a in EMAIL_RX.findall(str((deal.get("channels") or {}).get("email") or ""))}
    sc = ((side.get(deal["id"]) or {}).get("channels") or {}).get("email") or {}
    if sc.get("value"):
        out.add(str(sc["value"]).lower())
    out |= {str(r.get("to") or "").lower() for r in fu_rows if r.get("to")}
    return {a for a in out if "@" in a}


FREEMAIL = {"gmail.com", "googlemail.com", "yahoo.com", "aol.com", "outlook.com", "hotmail.com", "live.com",
            "msn.com", "icloud.com", "me.com", "comcast.net", "verizon.net", "optonline.net", "att.net",
            "protonmail.com", "proton.me", "ymail.com"}
AUTO_SUBJ = re.compile(r"^\s*(automatic reply|auto[- ]?reply|autoreply|out of (the )?office|ooo\b|undeliverable|"
                       r"delivery status|read:|accepted:|declined:|tentative:)", re.I)
AUTO_FROM = re.compile(r"no-?reply|do-?not-?reply|mailer-daemon|postmaster|notifications?|bounce", re.I)
FOLLOWUP_CAT = re.compile(r"Auctus follow-up (\d)|Follow-up touch (\d)", re.I)


def inbound_from_lead(addrs: set[str], first_sent: str, inbox: list[dict]) -> tuple[list[dict], list[dict]]:
    """(replies, auto) from the SHU Inbox index: mail from one of the lead's addresses, or from the lead's own
    company domain (never a free-mail domain), dated on or after the first SHU send to them."""
    doms = {a.split("@", 1)[1] for a in addrs if "@" in a and a.split("@", 1)[1] not in FREEMAIL}
    replies, auto = [], []
    for r in inbox:
        f = str(r.get("from") or "").lower()
        if r.get("kind") != "mail" or "@" not in f:
            continue
        if f not in addrs and f.split("@", 1)[1] not in doms:
            continue
        if not first_sent or str(r.get("date") or "") < first_sent:
            continue
        robot = AUTO_SUBJ.search(str(r.get("subject") or "")) or AUTO_FROM.search(f.split("@", 1)[0])
        (auto if robot else replies).append(r)
    return replies, auto


def drafts_by_any(addrs: set[str], drafts_by: dict[str, list]) -> list[dict]:
    return [r for a in sorted(addrs) for r in drafts_by.get(a, [])]


def bounced_addrs(inbox: list[dict]) -> set[str]:
    """Every address a non-delivery report in the SHU Inbox names."""
    return {str(a).lower() for r in inbox if r.get("kind") == "ndr" for a in (r.get("named") or [])}


def touches_for(deal: dict, log_rows: list[dict], fu_rows: list[dict], today: dt.date,
                sent_dates: list[str] | None = None) -> tuple[list[tuple], list[tuple]]:
    """(touches, notes). touches = sorted {(date, channel)}; notes = [(date, text, source)] newest last.
    sent_dates: SHU Sent Items dates for this lead's addresses (a send from SHU writes no log row)."""
    seen, notes = set(), []
    for s in sent_dates or []:
        try:
            d = dt.date.fromisoformat(s[:10])
        except ValueError:
            continue
        if d <= today:
            seen.add((d, "email"))
    for r in log_rows:
        ch = EVENT_CHANNEL.get(r.get("event") or "")
        try:
            d = dt.date.fromisoformat((r.get("date") or "")[:10])
        except ValueError:
            continue
        if d > today:
            continue
        if ch:
            seen.add((d, ch))
        if r.get("event") == "call" and r.get("notes"):
            notes.append((d, r["notes"], "log"))
        elif r.get("event") == "note" and r.get("notes") and is_kenneth_note(r["notes"]):
            notes.append((d, r["notes"], "log"))
    for m in DATED_NOTE.finditer(deal.get("notes") or ""):
        d = note_date(int(m.group(1)), int(m.group(2)), today)
        text = m.group(3).strip()
        if d and d <= today and (today - d).days <= 180 and is_kenneth_note(text):
            notes.append((d, text, "kenneth"))
            if not re.match(r"(?i)\s*(draft|send|e-?mail)\b", text):
                seen.add((d, "call"))
    for f in fu_rows:
        for t in f.get("touches") or []:
            try:
                seen.add((dt.date.fromisoformat(t["date"]), "email"))
            except (KeyError, ValueError):
                pass
    notes.sort(key=lambda x: x[0])
    return sorted(seen), notes


def current_episode(touches: list[tuple]) -> list[tuple]:
    if not touches:
        return []
    ep = [touches[0]]
    for t in touches[1:]:
        if (t[0] - ep[-1][0]).days > EPISODE_GAP_DAYS:
            ep = [t]
        else:
            ep.append(t)
    return ep


def outcome_flags(notes: list[tuple]) -> dict:
    """lost / bad_phone from any note; callback from the newest note only if nothing touched it since."""
    flags = {"lost": "", "bad_phone": "", "callback": None, "last_note": ""}
    for d, text, _src in notes:
        if LOST.search(text):
            flags["lost"] = f"{d:%m/%d}: {text[:90]}"
        if BAD_PHONE.search(text):
            flags["bad_phone"] = f"{d:%m/%d}: {text[:90]}"
    if notes:
        d, text, _src = notes[-1]
        flags["last_note"] = f"{d:%m/%d}: {text[:110]}"
        if CALLBACK.search(text):
            flags["callback"] = (callback_due(text, d), f"{d:%m/%d}: {text[:110]}", d)
    return flags


# ---------------------------------------------------------------- the plan
def plan(today: dt.date, cad: dict | None = None) -> dict:
    cad = cad or load_json(CADENCE, {})
    steps = cad["steps"]
    by_ch: dict[str, list] = {}
    for s in steps:
        by_ch.setdefault(s["channel"], []).append(s)
    last_day = max(s["day"] for s in steps)
    caps = cad["daily_caps"]
    rest = cad["end"]["rest_business_days"]
    markets = set(cad["enroll_rule"]["markets"])

    deals = load_json(DEALS, {"deals": []})["deals"]
    side = load_json(SIDECAR, {}).get("leads", {})
    supp = suppressed()
    fu = load_json(FOLLOWUPS, {}).get("rows", [])
    fu_by_lead: dict[str, list] = {}
    sent_to = set()
    for r in fu:
        fu_by_lead.setdefault(r.get("lead") or "", []).append(r)
        if r.get("to"):
            sent_to.add(r["to"].lower())
    opened = {r["id"]: r for r in load_json(OPEN_TODAY, {}).get("leads", []) if isinstance(r, dict) and r.get("id")}
    shu = load_json(SHU_INDEX, {})
    drafts_by: dict[str, list] = {}
    for r in shu.get("drafts", []):
        drafts_by.setdefault(r.get("to", ""), []).append(r)
    sent_by: dict[str, list] = {}
    sent_rows: dict[str, list] = {}
    for r in shu.get("sent", []):
        sent_by.setdefault(r.get("to", ""), []).append(r.get("date", ""))
        sent_rows.setdefault(r.get("to", ""), []).append(r)
        sent_to.add(r.get("to", ""))
    inbox = shu.get("inbox", [])
    bounced = bounced_addrs(inbox)
    supp = supp | bounced                      # a bounce in the SHU Inbox turns email off even before it's suppressed
    min_gap = cad.get("min_gap_bdays", {})

    log_by: dict[str, list] = {}
    index = {}
    for dl in deals:
        index[norm(dl.get("title", ""))] = dl["id"]
        index.setdefault(norm(dl["id"]), dl["id"])
    for r in load_log():
        lid = index.get(norm(r.get("company", "")))
        if lid:
            log_by.setdefault(lid, []).append(r)
        if r.get("event") == "email-sent":
            for a in re.findall(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}", r.get("notes") or ""):
                sent_to.add(a.lower())

    calls, emails, links, callbacks, enroll_pool, replies, dead_drafts = [], [], [], [], [], [], []
    stats = {"active_sequences": 0, "resting": 0, "lost": 0, "strong_unenrolled": 0,
             "dated_unchecked": 0, "checked_no": 0, "spoken": 0}
    check_queue = []

    for dl in deals:
        if dl.get("stage") not in ("sourced", "contacted"):
            continue
        q = dl.get("qual") or {}
        addrs = lead_addresses(dl, side, fu_by_lead.get(dl["id"], []))
        sent_dates = [s for a in addrs for s in sent_by.get(a, [])]
        touches, notes = touches_for(dl, log_by.get(dl["id"], []), fu_by_lead.get(dl["id"], []), today, sent_dates)
        flags = outcome_flags(notes)
        came_back, auto = inbound_from_lead(addrs, min(sent_dates) if sent_dates else "", inbox)
        if came_back:
            # lambo owns it from here: every channel goes quiet
            last = sorted(came_back, key=lambda r: r.get("date", ""))[-1]
            replies.append({"id": dl["id"], "company": dl.get("title", ""), "from": last.get("from"),
                            "date": last.get("date"), "subject": last.get("subject", "")[:80], "n": len(came_back)})
            continue
        dead = sorted(a for a in addrs if a in bounced or a in supp)
        for r in drafts_by_any(addrs, drafts_by):
            if r.get("to") in dead:
                dead_drafts.append({"id": dl["id"], "company": dl.get("title", ""), "to": r.get("to"),
                                    "folder": r.get("folder", ""), "subject": r.get("subject", "")[:60]})
        if flags["lost"]:
            stats["lost"] += 1
            continue
        spoken = any(src == "kenneth" and is_conversation(t) for _d, t, src in notes)
        stats["spoken"] += spoken
        tier, sig_text = signal_of(dl, today)
        if q.get("disqualified") and not spoken:
            continue
        state = lead_state(dl)
        phone = str((dl.get("channels") or {}).get("phone") or "").strip()
        if flags["bad_phone"]:
            phone = ""
        email, email_why = usable_email(dl, side, sent_to, supp)
        written = [r for a in addrs for r in drafts_by.get(a, [])]
        draft_note = ""
        if written:
            w = sorted(written, key=lambda r: r.get("modified", ""))[-1]
            if email and w.get("to") == email.lower():
                if re.search(r"Auctus send \d", w.get("folder", "")) or "Auctus first touch" in (w.get("categories") or ""):
                    draft_note = f"WRITTEN: {w.get('folder')} · \"{w.get('subject', '')[:60]}\" (read, edit, send)"
                elif "hold" in w.get("folder", "").lower():
                    # held 11-12 for no signal, in the retired "Quick call about X" shape: rewrite, don't send
                    draft_note = f"REWRITE: old draft in {w.get('folder')} (pre-11-12 shape); write it signal-first"
            else:
                stats["drafts_unverified"] = stats.get("drafts_unverified", 0) + 1
        li = str((dl.get("channels") or {}).get("linkedin") or "").strip()
        if not li.startswith("http"):
            li = ""
        avail = {"call": bool(phone), "email": bool(email), "linkedin": bool(li)}
        base = {"id": dl["id"], "company": dl.get("title", ""), "dm": dm_name(dl), "phone": phone,
                "email": email, "email_why": email_why, "linkedin": li, "state": state,
                "window_et": call_window_et(state, today, cad), "signal": sig_text, "tier": tier,
                "spoken": spoken, "last_note": flags["last_note"], "stage": dl.get("stage"), "draft": draft_note,
                "open": (opened.get(dl["id"]) or {}).get("status", "unknown"), "qual": q.get("score") or 0,
                "bounced": dead, "auto_replies": [f"{r.get('date')}: {r.get('subject', '')[:60]}" for r in auto]}
        thread = sorted(sent_rows.get(email.lower(), []), key=lambda r: r.get("date", "")) if email else []
        fu_drafted = {}
        for r in written:
            m = FOLLOWUP_CAT.search(r.get("categories") or "")
            if m and email and r.get("to") == email.lower():
                fu_drafted[int(m.group(1) or m.group(2))] = r

        ep = current_episode(touches)
        last_touch = ep[-1][0] if ep else None
        if flags["callback"] and phone:
            due, said, said_on = flags["callback"]
            fresh = bdays_between(said_on, today) <= CALLBACK_STALE_BDAYS
            if fresh and due <= today and not any(t[0] > said_on for t in touches):
                callbacks.append({**base, "step": "callback", "due": due.isoformat(),
                                  "overdue": max(0, bdays_between(due, today)),
                                  "what": f"They asked for a call back: {said}"})

        if ep:
            d0 = ep[0][0]
            age = bdays_between(d0, today)
            if age <= last_day + GRACE_BDAYS:
                stats["active_sequences"] += 1
                done = {c: len({t[0] for t in ep if t[1] == c}) for c in by_ch}
                last_on = {c: max((t[0] for t in ep if t[1] == c), default=None) for c in by_ch}
                for ch, ch_steps in by_ch.items():
                    k = done.get(ch, 0)
                    if k >= len(ch_steps) or not avail[ch]:
                        continue
                    s = ch_steps[k]
                    due = bday_add(d0, s["day"])
                    if due > today or (last_on[ch] and last_on[ch] >= today):
                        continue
                    if k and last_on[ch] and bdays_between(last_on[ch], today) < min_gap.get(ch, 1):
                        continue
                    item = {**base, "step": s["id"], "due": due.isoformat(), "day": age,
                            "overdue": max(0, bdays_between(due, today)), "what": s["what"]}
                    if ch == "email":
                        fr = fu_by_lead.get(dl["id"]) or []
                        if fr:
                            item["followups"] = f"{fr[-1].get('status')}: {fr[-1].get('why') or fr[-1].get('hint') or ''}"[:160]
                        if s["id"] != "email-1":
                            item["draft"] = ""          # a first-touch draft is never a thread reply
                            n = int(s["id"].split("-")[1])
                            if thread:
                                t0 = thread[-1]
                                item["thread"] = {"entry_id": t0.get("entry_id", ""), "conv": t0.get("conv", ""),
                                                  "subject": t0.get("subject", ""), "greeting": t0.get("greeting", ""),
                                                  "last_sent": t0.get("date", ""), "first_sent": thread[0].get("date", ""),
                                                  "sent_count": len({(r.get("date"), r.get("subject")) for r in thread})}
                            if n in fu_drafted:
                                item["followups"] = (f"DRAFTED: follow-up {n} saved in SHU Outlook Drafts "
                                                     f"{fu_drafted[n].get('modified', '')} (category "
                                                     f"'{fu_drafted[n].get('categories')}'): read it and send by hand")
                            elif thread:
                                item["followups"] = (f"NEEDS DRAFTING: follow-up {n} in the thread "
                                                     f"\"{thread[-1].get('subject', '')[:50]}\" (last sent "
                                                     f"{thread[-1].get('date')}); followup.py writes it")
                            elif not fr:
                                last_sent = max(sent_dates) if sent_dates else ""
                                item["followups"] = (f"REPLY IN THREAD to the email sent {last_sent} (not from SHU, "
                                                     "so followup.py can't reach the thread): write it by hand")
                    {"call": calls, "email": emails, "linkedin": links}[ch].append(item)
                continue
            if last_touch and bdays_between(last_touch, today) < rest:
                stats["resting"] += 1
                continue
        # never touched, or rested long enough: an enrollment candidate
        if state not in markets:
            continue
        if not (avail["call"] or avail["email"]):
            continue
        if tier == "strong" or spoken:
            stats["strong_unenrolled"] += 1
            enroll_pool.append({**base, "reengage": bool(ep)})
        elif tier == "dated":
            stats["dated_unchecked"] += 1
            check_queue.append({"id": dl["id"], "company": dl.get("title", ""), "signal": sig_text,
                                "source": dl.get("source", "")})
        elif tier == "checked-no":
            stats["checked_no"] += 1

    enroll_pool.sort(key=lambda r: (0 if r["spoken"] else 1, 1 if r["signal"].startswith("[") else 0,
                                    OPEN_RANK.get(r["open"], 3),
                                    0 if r["email"] else 1, -(r["qual"] or 0), r["company"]))
    new = enroll_pool[: caps["new_enrollments"]]
    first = {c: by_ch[c][0] for c in by_ch}
    for r in new:
        for ch, lst in (("call", calls), ("email", emails), ("linkedin", links)):
            ok = {"call": r["phone"], "email": r["email"], "linkedin": r["linkedin"]}[ch]
            if ok:
                lst.append({**r, "step": first[ch]["id"], "due": today.isoformat(), "day": 0, "overdue": 0,
                            "what": first[ch]["what"], "new": True})

    called = {c["id"] for c in callbacks}
    calls = [c for c in calls if c["id"] not in called]
    order = lambda r: (1 if r.get("new") else 0, -r.get("overdue", 0), 0 if r.get("spoken") else 1,
                       OPEN_RANK.get(r["open"], 3), r["company"])
    callbacks.sort(key=lambda r: (r["due"], r["company"]))
    calls.sort(key=order)
    emails.sort(key=lambda r: (0 if (r.get("followups") or r.get("draft")) else 1,) + order(r))
    links.sort(key=order)
    # Follow-ups come first, but a share of the call block is held for new leads so the pipeline keeps moving.
    seq_calls = [c for c in calls if not c.get("new")]
    new_calls = [c for c in calls if c.get("new")]
    reserve = min(caps.get("reserve_new_calls", 0), len(new_calls))
    room = max(0, caps["calls"] - len(callbacks) - reserve)
    call_list = (callbacks + seq_calls[:room] + new_calls[:reserve])[: caps["calls"]]
    calls = callbacks + calls
    days_left = round(stats["strong_unenrolled"] / caps["new_enrollments"], 1) if caps["new_enrollments"] else 0
    return {
        "date": today.isoformat(), "weekday": WEEKDAYS[today.weekday()].title(),
        "business_day": is_bday(today), "caps": caps, "stats": stats,
        "supply_days": days_left,
        "callbacks": len(callbacks), "calls": call_list, "calls_over_cap": max(0, len(calls) - len(call_list)),
        "emails": emails[: caps["emails"]], "emails_over_cap": max(0, len(emails) - caps["emails"]),
        "linkedin": links[: caps["linkedin"]], "linkedin_over_cap": max(0, len(links) - caps["linkedin"]),
        "new": [r["id"] for r in new],
        "totals": {c: len(v) for c, v in by_ch.items()},
        "replies": sorted(replies, key=lambda r: r.get("date", ""), reverse=True),
        "bounced_seen": sorted(bounced),
        "dead_drafts": dead_drafts,
        "shu_index_built": shu.get("built", ""),
        "signal_check_queue": check_queue[:60],
    }


def call_window_et(state: str, day: dt.date, cad: dict) -> str:
    w = cad["call_window_local"]
    tz = ZoneInfo(TZ_BY_STATE.get(state, "America/New_York"))
    h1, m1 = map(int, w["start"].split(":"))
    h2, m2 = map(int, w["end"].split(":"))
    a = dt.datetime(day.year, day.month, day.day, h1, m1, tzinfo=tz).astimezone(ET)
    b = dt.datetime(day.year, day.month, day.day, h2, m2, tzinfo=tz).astimezone(ET)
    fmt = lambda t: t.strftime("%I:%M %p").lstrip("0").replace(":00 ", " ")
    return f"{fmt(a)}-{fmt(b)} ET"


# ---------------------------------------------------------------- render
def cell(s) -> str:
    return str(s or "").replace("|", "/").replace("\n", " ").strip()


def render(p: dict) -> str:
    st, caps = p["stats"], p["caps"]
    L = [f"# Outreach desk: {p['weekday']} {p['date']}", ""]
    if not p["business_day"]:
        L += ["**Not a business day.** No cold calls. Replies and callbacks only if someone asked for today.", ""]
    L += [f"**Today:** {len(p['calls'])} calls ({p['callbacks']} callbacks) · {len(p['emails'])} emails · "
          f"{len(p['linkedin'])} LinkedIn · {len(p['new'])} new leads enter the sequence.",
          f"**Sequences running:** {st['active_sequences']} · resting {st['resting']} · stopped (not interested) {st['lost']}.",
          f"**Supply:** {st['strong_unenrolled']} strong-signal leads waiting = {p['supply_days']} days at "
          f"{caps['new_enrollments']}/day. {st['dated_unchecked']} more have a dated but unchecked signal "
          f"(signal-check queue in the JSON).", ""]
    built = p.get("shu_index_built", "")
    if not built or built[:10] < (dt.date.fromisoformat(p["date"]) - dt.timedelta(days=1)).isoformat():
        L += [f"> **Outlook index is stale ({built or 'never built'}).** Run "
              "`powershell -NoProfile -File os\\auctus\\outreach\\shu_drafts_index.ps1` first, or emails you sent "
              "from SHU won't count and finished steps will show as due.", ""]
    if p["supply_days"] < 10:
        L += [f"> **Refill now.** Under 10 days of strong-signal leads. Run the signal check on the next "
              f"{len(p['signal_check_queue'])} dated leads (queue in desk/{p['date']}.json) before the pool runs dry.", ""]
    L += ["## 1. Replies first",
          "", "Anything that came back goes to lambo before you dial: `/front-door`. Check SHU Outlook Inbox + Junk "
          "and the Auctus inbox. Every channel goes quiet on a lead the moment it replies.", ""]
    if p.get("replies"):
        L += ["Found in the SHU Inbox (these leads are off every list below until lambo hands them back):", "",
              "| Lead | From | Date | Subject |", "|---|---|---|---|"]
        for r in p["replies"]:
            L.append(f"| {cell(r['company'])} `{r['id']}` | {cell(r['from'])} | {r['date']} | {cell(r['subject'])} |")
        L.append("")
    L += ["## 2. Calls", "",
          "Callbacks first, then sequence calls (most overdue first), then new leads. Never leave your number "
          "with a gatekeeper: ask when the decision-maker is in. Log each one: "
          "`desk.py log <id> call --outcome <voicemail|gatekeeper|spoke|callback|not-interested|bad-number> --note \"...\"`"
          " (or /dial).", "",
          "| # | Lead | Ask for | Phone | Their hours | Step | Why them | Last note |",
          "|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(p["calls"], 1):
        of = p.get("totals", {}).get("call")
        step = (r["step"] + (f" of {of}" if of and r["step"].startswith("call-") else "") + (" (new)" if r.get("new") else "")
                + (f" +{r['overdue']}d late" if r.get("overdue") else ""))
        L.append(f"| {i} | {cell(r['company'])} `{r['id']}` | {cell(r['dm'])} | {cell(r['phone'])} | {r['window_et']} | "
                 f"{step} | {cell(r['signal'])[:120]} | {cell(r['last_note'] or '(none yet)')[:100]} |")
    if p["calls_over_cap"]:
        L.append(f"\n{p['calls_over_cap']} more calls are due but over today's cap of {caps['calls']}; they lead tomorrow.")
    L += ["", "## 3. Emails", "",
          "WRITTEN and DRAFTED rows are already in SHU Outlook Drafts: read, edit, send. Follow-ups 2-5 are replies "
          "inside the original thread: `py -3 -I os/auctus/outreach/followup.py` writes them and "
          "`followup_drafts.ps1 -Create` saves them to Drafts (never sends). REWRITE rows need a new first email "
          "(tell TORQUE \"draft today's desk emails\"). SHU sends are picked up from Sent Items.", "",
          "| # | Lead | To | Step | Status / why them |", "|---|---|---|---|---|"]
    for i, r in enumerate(p["emails"], 1):
        status = r.get("followups") or r.get("draft") or ("NEEDS DRAFTING · " + cell(r["signal"])[:90])
        L.append(f"| {i} | {cell(r['company'])} `{r['id']}` | {cell(r['email'])} ({r['email_why']}) | "
                 f"{r['step']} of {p.get('totals', {}).get('email', '?')}{' (new)' if r.get('new') else ''} | {cell(status)} |")
    if p.get("dead_drafts"):
        L += ["", "**Don't send these.** The address bounced or is suppressed, but a draft to it is still in SHU Outlook "
              "Drafts. Delete each one by hand; the lead stays on calls and LinkedIn.", "",
              "| Lead | Address | Draft in | Subject |", "|---|---|---|---|"]
        for r in p["dead_drafts"]:
            L.append(f"| {cell(r['company'])} `{r['id']}` | {cell(r['to'])} | {cell(r['folder'])} | {cell(r['subject'])} |")
    L += ["", "## 4. LinkedIn (by hand, never automated)", "",
          "Connection request with no pitch on step 1; a short DM on step 2 only if they accepted. "
          "Log: `desk.py log <id> li-invite` / `li-dm`.", "",
          "| # | Lead | Person | Profile | Step |", "|---|---|---|---|---|"]
    for i, r in enumerate(p["linkedin"], 1):
        L.append(f"| {i} | {cell(r['company'])} | {cell(r['dm'])} | {r['linkedin']} | {r['step']}"
                 f"{' (if accepted)' if r['step'] != 'li-1' else ''} |")
    L += ["", "## 5. End of day", "",
          "`py -3 -I os/auctus/outreach/desk.py score` shows the week: touches by channel, what came back, "
          "and qualified calls against 15. A day that isn't logged didn't happen to the scoreboard.", ""]
    return "\n".join(L)


# ---------------------------------------------------------------- score
def score(today: dt.date) -> str:
    monday = today - dt.timedelta(days=today.weekday())
    week = (monday, monday + dt.timedelta(days=6))
    deals = load_json(DEALS, {"deals": []})["deals"]
    index = {norm(d.get("title", "")): d["id"] for d in deals}
    seen: set = set()
    buckets = {"voicemail/no answer": 0, "gatekeeper": 0, "callback asked": 0, "other conversation": 0}
    booked, replies = set(), set()
    for r in load_log():
        try:
            d = dt.date.fromisoformat((r.get("date") or "")[:10])
        except ValueError:
            continue
        if not (week[0] <= d <= week[1]):
            continue
        lid = index.get(norm(r.get("company", ""))) or norm(r.get("company", ""))
        ch = EVENT_CHANNEL.get(r.get("event") or "")
        if ch:
            seen.add((lid, d, ch if r.get("event") != "linkedin-dm-sent" else "linkedin-dm"))
        if r.get("event") == "reply":
            replies.add(lid)
        if r.get("to_stage") in ("meeting", "proposal", "won") and r.get("from_stage") in ("sourced", "contacted", ""):
            booked.add(lid)
    for dl in deals:
        for m in DATED_NOTE.finditer(dl.get("notes") or ""):
            d = note_date(int(m.group(1)), int(m.group(2)), today)
            if not d or not (week[0] <= d <= week[1]):
                continue
            text = m.group(3).strip()
            if not is_kenneth_note(text):
                continue
            if not re.match(r"(?i)\s*(draft|send|e-?mail)\b", text):
                if (dl["id"], d, "call") not in seen:
                    seen.add((dl["id"], d, "call"))
                    if CALLBACK.search(text):
                        buckets["callback asked"] += 1
                    elif VOICEMAIL.search(text):
                        buckets["voicemail/no answer"] += 1
                    elif GATEKEEPER.search(text):
                        buckets["gatekeeper"] += 1
                    else:
                        buckets["other conversation"] += 1
    fu_rows = load_json(FOLLOWUPS, {}).get("rows", [])
    for f in fu_rows:
        for t in f.get("touches") or []:
            try:
                d = dt.date.fromisoformat(t["date"])
            except (KeyError, ValueError):
                continue
            if week[0] <= d <= week[1]:
                seen.add((f.get("lead"), d, "email"))
    # SHU Outlook sends write no log row: count Sent Items mail to any address on file for a lead
    side = load_json(SIDECAR, {}).get("leads", {})
    fu_by: dict[str, list] = {}
    for f in fu_rows:
        fu_by.setdefault(f.get("lead") or "", []).append(f)
    owner = {}
    for dl in deals:
        for a in lead_addresses(dl, side, fu_by.get(dl["id"], [])):
            owner.setdefault(a, dl["id"])
    for s in load_json(SHU_INDEX, {}).get("sent", []):
        lid = owner.get(s.get("to", ""))
        try:
            d = dt.date.fromisoformat(str(s.get("date", ""))[:10])
        except ValueError:
            continue
        if lid and week[0] <= d <= week[1]:
            seen.add((lid, d, "email"))
    held = qualified = 0
    try:
        for ln in INBOUND.read_text(encoding="utf-8").splitlines():
            try:
                r = json.loads(ln)
            except ValueError:
                continue
            d = str(r.get("date") or "")[:10]
            if d and week[0].isoformat() <= d <= week[1].isoformat() and str(r.get("held")) == "yes":
                held += 1
                qualified += str(r.get("qualified")) == "yes"
    except OSError:
        pass
    by = {c: sum(1 for s in seen if s[2] == c) for c in ("call", "email", "linkedin", "linkedin-dm")}
    target = load_json(CADENCE, {}).get("scoreboard", {}).get("target_qualified_calls_per_week", 15)
    L = [f"Week of {week[0]} (ISO {week[0].isocalendar()[1]})", "",
         f"  touches   calls {by['call']} · emails {by['email']} · LinkedIn requests {by['linkedin']} · DMs {by['linkedin-dm']}",
         "  calls by what the note says (Kenneth's dated notes; /dial rows count as calls):",
         "    " + " · ".join(f"{k} {v}" for k, v in buckets.items()),
         f"  replies {len(replies)} · booked (moved to meeting) {len(booked)} · held {held} · qualified {qualified}",
         f"  NORTH STAR  qualified calls this week: {qualified} / {target}", ""]
    if not held:
        L.append("  Held calls come from inbound.jsonl (`inbound.py log ... --held yes`). None logged this week.")
    L += playbook_funnel(index)
    return "\n".join(L)


def playbook_funnel(index: dict) -> list[str]:
    """The real-prospect test (Kenneth 2026-11-21: 'create them where real prospects will say yes to'): every playbook
    sent, all time, by edition -> did that lead reply -> did it book. Logged with `desk.py log <lead> playbook --note <edition>`."""
    rows = load_log()
    sent = {}
    for r in rows:
        if r.get("event") == "playbook-sent":
            lid = index.get(norm(r.get("company", ""))) or norm(r.get("company", ""))
            ed = (re.split(r"\s*·\s*", (r.get("notes") or "").strip()) or ["?"])[0] or "?"
            sent.setdefault(lid, (r.get("date", "")[:10], ed))
    if not sent:
        return ["  PLAYBOOK TEST  none sent yet: when a lead says 'send it', log `desk.py log <lead> playbook --note <edition>`."]
    replied, booked = set(), set()
    for r in rows:
        lid = index.get(norm(r.get("company", ""))) or norm(r.get("company", ""))
        if lid in sent and (r.get("date", "")[:10] >= sent[lid][0]):
            if r.get("event") == "reply":
                replied.add(lid)
            if r.get("to_stage") in ("meeting", "proposal", "won"):
                booked.add(lid)
    eds = {}
    for lid, (_, ed) in sent.items():
        e = eds.setdefault(ed, [0, 0, 0])
        e[0] += 1
        e[1] += lid in replied
        e[2] += lid in booked
    line = " · ".join(f"{ed} {s} sent/{r} replied/{b} booked" for ed, (s, r, b) in sorted(eds.items()))
    return [f"  PLAYBOOK TEST (all time)  {len(sent)} sent · {len(replied)} replied · {len(booked)} booked", f"    {line}"]


# ---------------------------------------------------------------- log
LOG_EVENTS = {"call": "call", "email": "email-sent", "li-invite": "linkedin-invite-sent",
              "li-dm": "linkedin-dm-sent", "reply": "reply", "booked": "stage-change", "note": "note",
              "playbook": "playbook-sent"}


def find_deal(q: str) -> dict:
    deals = load_json(DEALS, {"deals": []})["deals"]
    hits = [d for d in deals if d["id"] == q] or [d for d in deals if q.lower() in (d.get("title") or "").lower()]
    if len(hits) != 1:
        names = ", ".join(f"{d['id']}" for d in hits[:6])
        raise SystemExit(f"'{q}' matches {len(hits)} leads{': ' + names if names else ''}. Use the id.")
    return hits[0]


def log_row(deal: dict, kind: str, outcome: str, note: str, day: dt.date) -> dict:
    event = LOG_EVENTS[kind]
    stage = deal.get("stage") or ""
    frm = to = ""
    if kind in ("call", "email", "li-invite", "li-dm") and stage == "sourced":
        frm, to = "sourced", "contacted"
    if kind == "booked":
        frm, to = stage, "meeting"
    if outcome == "not-interested":
        frm, to = stage, "lost"
    text = " ".join(x for x in ((f"[{outcome}]" if outcome else ""), note.strip()) if x)
    return {"date": day.isoformat(), "company": deal.get("title", ""), "event": event, "from_stage": frm,
            "to_stage": to, "acv": "", "source": deal.get("source", ""), "notes": (text + " · via desk").strip()}


def append_log(row: dict) -> None:
    fields = ["date", "company", "event", "from_stage", "to_stage", "acv", "source", "notes"]
    with LOG.open("a", encoding="utf-8", newline="") as fh:
        csv.DictWriter(fh, fieldnames=fields, lineterminator="\n").writerow(row)


# ---------------------------------------------------------------- main
def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", nargs="?", default="desk", choices=["desk", "score", "log"])
    ap.add_argument("lead", nargs="?")
    ap.add_argument("kind", nargs="?", choices=sorted(LOG_EVENTS))
    ap.add_argument("--date")
    ap.add_argument("--outcome", default="", choices=["", "voicemail", "gatekeeper", "spoke", "callback",
                                                      "not-interested", "bad-number", "booked"])
    ap.add_argument("--note", default="")
    a = ap.parse_args(argv)
    today = dt.date.fromisoformat(a.date) if a.date else et_today()
    if a.cmd == "score":
        print(score(today))
        return 0
    if a.cmd == "log":
        if not (a.lead and a.kind):
            raise SystemExit("usage: desk.py log <lead id or name> <call|email|li-invite|li-dm|reply|booked|note> [--outcome X] [--note TEXT]")
        deal = find_deal(a.lead)
        row = log_row(deal, a.kind, a.outcome, a.note, today)
        append_log(row)
        print(f"logged: {row['date']} {row['company']} {row['event']} {row['from_stage']}->{row['to_stage']} {row['notes']}")
        if a.kind in ("reply", "booked") or a.outcome in ("callback", "spoke"):
            print("lambo owns this lead now: run /front-door. Every channel agent goes quiet on it.")
        return 0
    p = plan(today)
    OUT.mkdir(exist_ok=True)
    (OUT / f"{p['date']}.json").write_text(json.dumps(p, indent=1, ensure_ascii=False), encoding="utf-8")
    (OUT / f"{p['date']}.md").write_text(render(p), encoding="utf-8")
    st = p["stats"]
    print(f"desk {p['date']}: calls {len(p['calls'])} (callbacks {p['callbacks']}) · emails {len(p['emails'])} · "
          f"linkedin {len(p['linkedin'])} · new {len(p['new'])} | running {st['active_sequences']} · "
          f"supply {st['strong_unenrolled']} strong ({p['supply_days']}d) · {st['dated_unchecked']} to signal-check")
    print(f"wrote {OUT / (p['date'] + '.md')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
