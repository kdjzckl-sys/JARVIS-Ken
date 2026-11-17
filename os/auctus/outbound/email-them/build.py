"""Kenneth 2026-11-12: "when it says email them, her, him whoever with the emails there, figure out which
is the best and draft an email".

Scans the Auctus pipeline (areas/auctus/lambo/deals.json) for call notes that say to email the lead
("email her", "Email them, the email is on their website", "steve@x.com email him"), picks the best
address, and writes one draft per lead to drafts.json. outlook_drafts.ps1 saves them into SHU Outlook
Drafts (never sends). Re-run any time: a lead is drafted once per instruction (drafted.json ledger).

Picking the address, best first:
  1. an address written in the same note as the instruction (what the person on the phone gave)
  2. the decision-maker's own address (local part carries their first or last name)
  3. the deal's channels.email
  generic inboxes (info@, contact@, office@ ...) rank below a named one unless the call named them.
  NEVER a template (firstname@, first.last@) or a status word ("verified"). When only a template exists,
  the firm's own site is read (bin/enrich/crawlee/profile_hunt.py, robots-respecting) for the
  decision-maker's real address; if that finds nothing the lead is reported, not guessed.

Class C, deterministic, no send. USAGE  python os/auctus/outbound/email-them/build.py [--no-web]
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R = HERE.parents[3]
sys.path.insert(0, str(R / "bin" / "outbound"))
sys.path.insert(0, str(R / "bin" / "enrich" / "crawlee"))
from human_voice import check_voice  # noqa: E402

DEALS = R / "areas" / "auctus" / "lambo" / "deals.json"
LEDGER = HERE / "drafted.json"
TODAY = dt.date(2026, 11, 12) if "--today-fixed" in sys.argv else dt.date.today()
NL = "\n"

# ONE pattern, shared with the cockpit's save hook: EMAIL_INSTR_SOURCE in
# jarvis-ui/apps/web/lib/noteActions.mjs. noteActions.test.mjs reads this line and fails if the two drift.
# Widened 2026-11-16: "send an email", "Call back tomorrow or send an email" and "Send email to x@y.com"
# never matched the old "email them/her/him"-only form, so six instructions sat undrafted.
INSTR = re.compile(r"\b(?:e-?mail\s+(?:them|her|him|the\s+(?:owner|broker|contact|office|team))|(?:send|draft|write)\s+(?:(?:them|her|him)\s+)?(?:an?\s+)?(?:follow[- ]?up\s+)?e-?mail|e-?mail\s+draft|(?:shoot|drop)\s+(?:them|her|him)\s+an?\s+e-?mail|e-?mail\s+(?:is|was)\s+(?:the\s+)?(?:best|preferred)|(?:follow[- ]?up|reach\s+out)\s+(?:by|via|over|through)\s+e-?mail|prefers?\s+e-?mail)\b", re.I)
# "don't email him", "already emailed" ... a negated instruction is not an instruction.
NEG = re.compile(r"(?:don'?t|do not|no need to|already|never|didn'?t)\s+(?:\w+\s+){0,2}$", re.I)
# An instruction older than this is reported, not drafted: a follow-up that says "I called" two months
# after the call reads wrong, and Kenneth has usually moved on. Undated notes use last_contacted/updated.
STALE_DAYS = 21
EMAIL = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9\-]+(?:\.[A-Za-z0-9\-]+)*\.[A-Za-z]{2,24}")
TEMPLATE_LOCAL = {"firstname", "first.last", "first_last", "firstlast", "first", "last", "flast", "f.last",
                  "firstinitiallastname", "name", "yourname", "email", "lastname", "last.first", "lastfirst",
                  "last_first", "firstname.lastname", "firstnamelastname", "first.lastname", "flastname",
                  "firstinitial.lastname", "firstl", "lastf", "lastnamefirstinitial", "firstname_lastname"}
# A PATTERN given on the call ("email him lastname@windrose.com") is the firm telling you its address
# format, so it is resolved against the decision-maker's name. It is never taken literally (the 11-16
# WindRose draft went to lastname@windrose.com and would have bounced), and a template that was NOT
# given on the call (an enrichment guess) is still never used.
PATTERN = {
    "firstname": "{f}", "first": "{f}", "lastname": "{l}", "last": "{l}",
    "first.last": "{f}.{l}", "firstname.lastname": "{f}.{l}", "first.lastname": "{f}.{l}",
    "first_last": "{f}_{l}", "firstname_lastname": "{f}_{l}",
    "firstlast": "{f}{l}", "firstnamelastname": "{f}{l}",
    "flast": "{fi}{l}", "flastname": "{fi}{l}", "firstinitiallastname": "{fi}{l}", "f.last": "{fi}.{l}",
    "firstinitial.lastname": "{fi}.{l}", "firstl": "{f}{li}",
    "last.first": "{l}.{f}", "lastfirst": "{l}{f}", "last_first": "{l}_{f}", "lastf": "{l}{fi}",
    "lastnamefirstinitial": "{l}{fi}",
}
STATUS_WORDS = {"guessed", "verified", "pattern-matched"}
GENERIC = re.compile(r"^(info|contact|office|admin|hello|sales|inquiries|inquiry|team|mail|frontdesk|reception|support)\b", re.I)
NICK = {"richard": ["dick", "rick", "rich"], "robert": ["bob", "rob"], "william": ["bill", "will"],
        "james": ["jim", "jimmy"], "steven": ["steve"], "stephen": ["steve"], "michael": ["mike"],
        "thomas": ["tom"], "joseph": ["joe"], "elizabeth": ["liz", "beth"], "katherine": ["kate", "kathy"]}
CAL = "https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=outlook&utm_content=followup"
SIG = NL.join(["--", "Kenneth Lionel", "Founder, Auctus Systems & Ops", "AI consultancy for mid-market companies",
               "auctussystemsops.com", "923 Garden St, Apt 2, Hoboken, NJ 07030",
               "If you'd rather not hear from me, reply and I won't email again."])

# One value line per lead, written from the deal's own signal (no invented stats). A new lead without a
# line here gets the fallback for its vertical (VERTICAL below) and is flagged for a human read.
LINE = {
    "monarch-title-agency-inc": "Title shops spend a lot of the day on order entry, search follow-ups and closing paperwork, and that's the work we set AI up to handle.",
    "team-francesco-christies-international-real-estate-group-hob": "Teams your size spend a lot of time on listing paperwork, transaction files and client follow-ups, and that's the kind of work we set AI up to take off the staff.",
    "the-agency-rutherford": "A new office is the easiest time to set up how listings, transaction files and agent questions get handled, and AI can run a lot of that from day one.",
    "tarvin-realtors": "With Passaic's rent control rules covering the rentals you manage, there are a lot of notices and dates to track, and we set up AI that tracks them and drafts the paperwork.",
    "christina-gibbons-group": "With $240M in sales last year from one team, there's a lot of transaction paperwork and client follow-up, and that's the kind of work we set AI up to take off the staff.",
    "henry-j-austin-health-center": "I saw you were hiring call center patient service reps this year, and appointment scheduling is one of the first things we set AI up to handle so the team can focus on patients.",
    "zona-properties": "With buildings from 1 to 100 units, a lot of leasing calls come in after hours, and we set up AI that answers them and books showings so none go to voicemail.",
    "all-island-property-options": "Every missed call from an owner or tenant costs a management company, and we set up AI that answers, logs and routes those calls when the office is busy.",
    "atl-partners": "Congrats on the COO role. At a 14-person firm the ops seat carries a lot of reporting and back and forth, and I can show you two or three pieces AI could take over first.",
    "librett-real-estate-group": "New Rochelle's lead certificate rule means a lot of inspection dates and re-certifications to track across your rentals, and we set up AI that tracks them and drafts the paperwork.",
    "windrose-health-investors-llc": "A recap, an exit and the Gradient launch inside five months is a lot of reporting and back and forth for a 22-person team, and I can show you two or three pieces of that AI could take off the finance side first.",
    "sydor-optics-inc": "With the second plant coming online next fall while the Jetview line keeps shipping, there's a lot of scheduling and job tracking to keep straight across two buildings, and I can show you two or three pieces of that AI could take off the team first.",
    "rainforest-distribution": "With Cartersville and Fort Pierce opening this year and 4,000+ retailers ordering, there's a lot of order entry and back and forth, and that's the kind of work we set AI up to take off the team.",
}
SUBJECT = {
    "monarch-title-agency-inc": "Order entry at Monarch Title",
    "team-francesco-christies-international-real-estate-group-hob": "Following up on today's call",
    "the-agency-rutherford": "After speaking with Maria",
    "tarvin-realtors": "Passaic rent control and your rentals",
    "christina-gibbons-group": "$240M last year from one team",
    "henry-j-austin-health-center": "Scheduling at the call center",
    "zona-properties": "After-hours leasing calls",
    "all-island-property-options": "After speaking with Mya",
    "young-america-capital-llc": "Your intern program",
    "atl-partners": "Your first year as COO",
    "librett-real-estate-group": "New Rochelle's lead certificate rule",
}
# Order matters: first match wins. Investment firms sit ABOVE health, because a healthcare PE firm
# ("WindRose Health Investors") is a fund, not a clinic, and got the front-desk line on 2026-11-16.
VERTICAL = [
    (re.compile(r"title|settlement|abstract", re.I), "Title shops spend a lot of the day on order entry, search follow-ups and closing paperwork, and that's the work we set AI up to handle."),
    (re.compile(r"-pm-|property management|propert(y|ies)", re.I), "Every missed call from an owner or tenant costs a management company, and we set up AI that answers, logs and routes those calls when the office is busy."),
    (re.compile(r"ib-pe|capital|partners|advis|investors|investment", re.I), "Firms your size carry a lot of reporting and back and forth on a small team, and I can show you two or three pieces AI could take over first."),
    (re.compile(r"health|medical|clinic|dental", re.I), "Scheduling, reminders and intake take up a lot of the front desk's day, and that's the kind of work we set AI up to handle."),
    (re.compile(r"re-|real[- ]estate|realt|brokerage|homes", re.I), "Teams your size spend a lot of time on listing paperwork, transaction files and client follow-ups, and that's the kind of work we set AI up to take off the staff."),
    (re.compile(r"distribut|wholesale|logistics|food|beverage", re.I), "Distributors your size handle a lot of order entry and back and forth with customers, and that's the kind of work we set AI up to take off the team."),
    (re.compile(r"manufactur|optics|industrial|fabricat|machin|plant", re.I), "Plants your size carry a lot of scheduling, order tracking and paperwork on a small office team, and I can show you two or three pieces AI could take over first."),
]
# No vertical matched. Until 2026-11-17 this fell through to the LAST entry (real estate), so an optics
# maker and a food distributor were pitched "listing paperwork". The fallback names no industry.
FALLBACK = "Teams your size carry a lot of repeat admin work, and I can show you two or three pieces AI could take over first."


def segments(notes: str) -> list[str]:
    return [s.strip() for s in re.split(r"\s+/\s+|\s+·\s+|\n+", notes or "") if s.strip()]


def valid(addr: str) -> bool:
    a = addr.strip().lower()
    if a in STATUS_WORDS or "@" not in a:
        return False
    return a.split("@")[0] not in TEMPLATE_LOCAL


def dm_names(subtitle: str) -> tuple[str, list[str]]:
    name = re.split(r"\s*[·|,]\s*", subtitle or "")[0].strip()
    parts = [p for p in re.split(r"[^A-Za-z]+", name) if len(p) >= 2]
    first = parts[0] if parts else ""
    toks = [p.lower() for p in parts if len(p) >= 3]
    for p in list(toks):
        toks += NICK.get(p, [])
    return first, toks


def instructs(seg: str) -> bool:
    """The segment tells us to email the lead, and isn't negated ("don't email him")."""
    m = INSTR.search(seg or "")
    return bool(m) and not NEG.search(seg[:m.start()][-30:])


SUFFIX = {"jr", "sr", "ii", "iii", "iv", "cpa", "esq", "md", "phd", "cfa", "mba", "pe", "jd"}


def dm_first_last(subtitle: str) -> tuple[str, str]:
    """("michael", "spiciarich") from "Michael J. Spiciarich · CFO / CCO". Lowercase letters only, so
    O'Brien -> obrien. Empty when the subtitle doesn't carry a first AND last name."""
    head = re.split(r"\s*[·|,;]\s*", subtitle or "")[0]
    toks = [re.sub(r"[^a-z]", "", t.lower()) for t in head.split()]
    toks = [t for t in toks if t and t not in SUFFIX]
    if len(toks) < 2 or len(toks[0]) < 2 or len(toks[-1]) < 2:
        return "", ""
    return toks[0], toks[-1]


def resolve_pattern(addr: str, subtitle: str) -> str:
    """lastname@windrose.com + "Michael J. Spiciarich" -> spiciarich@windrose.com. "" when the local
    part isn't a known pattern or the decision-maker's name isn't on file (then nothing is guessed)."""
    local, _, dom = addr.strip().rstrip(".,;:").partition("@")
    tmpl = PATTERN.get(local.lower())
    if not tmpl or not dom:
        return ""
    f, last = dm_first_last(subtitle)
    if not f or not last:
        return ""
    return tmpl.format(f=f, l=last, fi=f[0], li=last[0]) + "@" + dom.lower()


def instruction_age(deal: dict, seg: str) -> int | None:
    """Days since the instruction was written: the note's own date, else the lead's last contact."""
    day = note_date(seg)
    if not day:
        for k in ("last_contacted", "updated"):
            try:
                day = dt.date.fromisoformat(str(deal.get(k) or "")[:10])
                break
            except ValueError:
                continue
    return (TODAY - day).days if day else None


# Site domains only: the lookbehind skips the domain inside an email address, so the typo itself,
# written into the note, never counts as "the firm's own".
DOMAIN = re.compile(r"(?<![@\w.-])(?:https?://)?(?:www\.)?([a-z0-9-]+(?:\.[a-z0-9-]+)*\.[a-z]{2,24})\b", re.I)


def fix_domain(addr: str, deal: dict) -> tuple[str, str]:
    """A typo'd domain typed from the call ("orders@rainforestdistrubtion.com", 2026-11-17) bounces.
    When the domain doesn't resolve and the firm's own domain on file (its site / source URLs) is a
    near-identical spelling, use the firm's. Anything else is left exactly as typed."""
    import difflib
    import socket
    local, _, dom = addr.partition("@")
    dom = dom.lower()
    known = {m.lower() for m in DOMAIN.findall(deal.get("notes", "") + " " + str((deal.get("channels") or {}).get("email") or ""))}
    if not dom or dom in known or "--no-web" in sys.argv:
        return addr, ""
    close = [k for k in known if abs(len(k) - len(dom)) <= 2 and difflib.SequenceMatcher(None, k, dom).ratio() >= 0.9]
    if not close:
        return addr, ""
    try:
        socket.getaddrinfo(dom, None)
        return addr, ""  # it resolves: a real domain, not ours to second-guess
    except OSError:
        return f"{local}@{close[0]}", f"domain corrected from {dom} (doesn't exist) to the firm's own {close[0]}"


def pick(deal: dict, seg: str) -> tuple[str, str, list]:
    """-> (address, why, ranked candidates)"""
    first, toks = dm_names(deal.get("subtitle", ""))
    cands: dict[str, list] = {}

    def add(a: str, pts: int, why: str):
        a = a.strip().rstrip(".,;:")
        if not valid(a):
            return
        k = a.lower()
        c = cands.setdefault(k, [a, 0, []])
        c[1] += pts
        c[2].append(why)

    for a in EMAIL.findall(seg):
        resolved = resolve_pattern(a, deal.get("subtitle", ""))
        if resolved:
            add(resolved, 100, f"address format given on the call ({a.split('@')[0]}@), filled in with the decision-maker's name")
        else:
            fixed, note = fix_domain(a, deal)
            add(fixed, 100, "given on the call" + (f"; {note}" if note else ""))
    for a in EMAIL.findall(deal.get("notes", "")):
        add(a, 5, "in the deal notes")
    ch = str((deal.get("channels") or {}).get("email") or "")
    if "@" in ch:
        add(ch, 10, "deal's channels.email")
    for k, c in cands.items():
        local = k.split("@")[0]
        if any(t in local for t in toks):
            c[1] += 40
            c[2].append("decision-maker's own address")
        if GENERIC.match(local):
            c[1] -= 30
            c[2].append("shared inbox")
    ranked = sorted(cands.values(), key=lambda c: -c[1])
    if ranked:
        return ranked[0][0], "; ".join(dict.fromkeys(ranked[0][2])), ranked
    return "", "", []


SITE_PATHS = ["", "/contact", "/contact-us", "/about", "/about-us", "/team", "/our-team", "/staff", "/leadership"]


def site_lookup(deal: dict) -> tuple[str, str]:
    """Only templates on file: read the firm's own site (home, contact/about/team pages and the
    links to them) for an address the firm itself publishes. The decision-maker's own address wins;
    else the firm's published office inbox (info@, contact@ ...). Another staffer's address is never
    used, and nothing is ever built from a pattern."""
    import urllib.parse
    import profile_hunt as PH  # stdlib only; robots-respecting; a 403/429 is a no

    tmpl = str((deal.get("channels") or {}).get("email") or "")
    dom = tmpl.split("@")[-1] if "@" in tmpl else ""
    m = re.search(r"src:\s*([a-z0-9.-]+\.[a-z]{2,24})", deal.get("notes", ""), re.I)
    site = "https://" + (dom or (m.group(1) if m else ""))
    if site == "https://":
        return "", "no site on file"
    host = PH.bare(site)
    _, toks = dm_names(deal.get("subtitle", ""))
    home = PH.fetch(site) if PH.allowed(site, site) else ""
    links = []
    for a in re.finditer(r"<a\b[^>]*href=[\"']([^\"'#]+)[\"'][^>]*>(.*?)</a>", home or "", re.I | re.S):
        u = urllib.parse.urljoin(site, a.group(1))
        if PH.bare(u) == host and re.search(r"contact|about|team|staff|leader|people|agents?\b", u + PH.TAG.sub(" ", a.group(2)), re.I):
            links.append(u.split("#")[0])
    found, pages = {}, 0
    for u in list(dict.fromkeys([site + p for p in SITE_PATHS] + links))[:16]:
        if u != site and not PH.allowed(PH.root_of(u), u):
            continue
        pg = home if u == site else PH.fetch(u)
        if not pg:
            continue
        pages += 1
        for e, _via, _ctx in PH.extract(pg):
            d = e.split("@")[-1]
            if (d == host or d.endswith("." + host)) and valid(e):
                found.setdefault(e.lower(), u)
    named = [e for e in found if any(t in e.split("@")[0] for t in toks)]
    if named:
        return named[0], f"decision-maker's address, published on the firm's site ({found[named[0]]})"
    inbox = [e for e in found if GENERIC.match(e.split("@")[0])]
    if inbox:
        return inbox[0], f"firm's office inbox, published on its site ({found[inbox[0]]}); the decision-maker's own isn't listed"
    return "", f"site read, no usable address published ({pages} pages)"


def note_date(seg: str) -> dt.date | None:
    """The date written on the call note ("11/10:", "9/8/2026-"), if any."""
    m = re.search(r"\b(\d{1,2})/(\d{1,2})(?:/(\d{2,4}))?\b", seg)
    if not m:
        return None
    mo, d = int(m.group(1)), int(m.group(2))
    y = int(m.group(3)) if m.group(3) else TODAY.year
    y = y + 2000 if y < 100 else y
    try:
        day = dt.date(y, mo, d)
    except ValueError:
        return None
    return day.replace(year=day.year - 1) if day > TODAY else day


def when(seg: str) -> str:
    day = note_date(seg)
    if not day:
        return ""
    n = (TODAY - day).days
    if n == 0:
        return " earlier today"
    if n == 1:
        return " yesterday"
    if n < 7:
        return " on " + day.strftime("%A")
    return " in " + day.strftime("%B")


VOICEMAIL = re.compile(r"voicemail|left (?:a )?(?:vm|message)|\bl?vm\b", re.I)


def call_line(seg: str) -> str:
    """What happened on the call, claiming only what the note says. "Was told" needs a person in the note."""
    w = when(seg)
    gk = re.search(r"\bspoke (?:to|with) ([A-Z][a-z]+)|\b([A-Z][a-z]+)[- ]gk\b", seg)
    if gk:
        return f"I spoke with {gk.group(1) or gk.group(2)} when I called{w} and was told to reach you by email."
    if VOICEMAIL.search(seg):
        return f"I left you a voicemail{w} and wanted to follow up here."
    if re.search(r"in a meeting", seg, re.I):
        return f"I called{w} while you were in a meeting, so I'm following up here."
    if re.search(r"\bpto\b|out of (the )?office|vacation", seg, re.I):
        return f"I called{w} while you were out of the office, so I'm following up here."
    if re.search(r"\b(said|told|asked)\b", seg, re.I):
        return f"I called{w} and was told email was the best way to reach you."
    return f"I called the office{w} and wanted to follow up by email."


def greet_name(subtitle: str, to: str) -> str:
    """First name to greet. A subtitle can carry two people ("Nick Timpanaro; Nicole Timpanaro"): greet
    the one whose name is in the address, else the first listed."""
    head = re.split(r"\s*[·|,]\s*", (subtitle or "").replace("Â", " "))[0]
    people = [p.strip() for p in re.split(r";|\s+&\s+|\s+and\s+", head) if p.strip()]
    local = to.split("@")[0].lower()
    # "Dr. Dovid Friedman" greeted "Hi Dr," on 2026-11-17: a doctor is greeted by title + last name,
    # and Mr./Ms./Mrs. are dropped so the first name is the real one.
    for i, p in enumerate(people):
        m = re.match(r"(?i)(dr|mr|mrs|ms|miss)\.?\s+(.+)", p)
        if not m:
            continue
        if m.group(1).lower() == "dr":
            toks = [t for t in re.split(r"[^A-Za-z'-]+", m.group(2)) if t and t.lower().strip(".") not in SUFFIX]
            if len(toks) >= 2 and (len(people) == 1 or toks[-1].lower() in local or toks[0].lower() in local):
                return "Dr. " + toks[-1]
        people[i] = m.group(2)
    for p in people:
        first = (re.split(r"[^A-Za-z]+", p) or [""])[0]
        if first and len(first) >= 3 and any(n in local for n in [first.lower()] + NICK.get(first.lower(), [])):
            return first
    return (re.split(r"[^A-Za-z]+", people[0]) or [""])[0] if people else ""


def compose(deal: dict, seg: str, to: str) -> tuple[str, str, list]:
    _, toks = dm_names(deal.get("subtitle", ""))
    first = greet_name(deal.get("subtitle", ""), to)
    local = to.split("@")[0].lower()
    someone_else = not GENERIC.match(local) and not any(t in local for t in toks)
    hi = "Hi," if someone_else or not first else f"Hi {first},"
    flags = []
    if re.search(r"intern(ship)? program|internship", seg, re.I):
        subj = SUBJECT.get(deal["id"], "Your intern program")
        body = NL.join([hi, "", f"Kenneth Lionel here. When I called{when(seg)} about Auctus it wasn't a fit, but I wanted to ask about your intern program. I'm a mathematical finance student at Seton Hall, class of 2029.",
                        "", "Is there a good way to apply, or someone I should send my resume to?", "", "Best,", "Kenneth"])
        return subj, body, flags
    line = LINE.get(deal["id"])
    if not line:
        hay = f"{deal.get('source', '')} {deal.get('title', '')}"
        line = next((v for rx, v in VERTICAL if rx.search(hay)), FALLBACK)
        flags.append("generic value line (no LINE entry): read before sending")
    subj = SUBJECT.get(deal["id"]) or ("Following up on my voicemail" if VOICEMAIL.search(seg) else "Following up on my call")
    body = NL.join([hi, "", f"Kenneth Lionel here, founder of Auctus Systems & Ops, an AI consultancy in Hoboken. {call_line(seg)} {line}",
                    # Calendly is Mon-Fri 12-5 + Sat 3-5 ET since 2026-11-12 (Fri/Sat-only is superseded):
                    # every bookable slot is an afternoon, so the ask names no day.
                    "", f"Do you have 20 minutes one afternoon this week? Any open time is here: {CAL}",
                    "", "Best,", "Kenneth", "", SIG])
    return subj, body, flags


def read_ledger() -> dict:
    return json.loads(LEDGER.read_text(encoding="utf-8").lstrip("﻿")) if LEDGER.exists() else {}


def write_ledger(ledger: dict) -> None:
    tmp = LEDGER.with_suffix(".tmp")
    tmp.write_text(json.dumps(ledger, indent=1, ensure_ascii=False), encoding="utf-8")
    tmp.replace(LEDGER)


def main() -> int:
    only = sys.argv[sys.argv.index("--id") + 1] if "--id" in sys.argv else ""
    raw = DEALS.read_text(encoding="utf-8").lstrip("﻿")
    deals = [d for d in json.loads(raw)["deals"] if not only or d["id"] == only]
    done = read_ledger()
    out, report = [], []
    for d in deals:
        if (d.get("qual") or {}).get("disqualified") or d.get("stage") in ("won", "lost"):
            continue
        segs = [s for s in segments(d.get("notes", "")) if instructs(s)]
        if not segs:
            continue
        seg = segs[-1]  # the latest instruction
        # The key covers the instruction AND every usable address on the deal, so typing the real address
        # into the note later (after a NO ADDRESS) re-runs the lead, while re-saving the same note doesn't.
        # A pattern given on the call counts in its RESOLVED form, so fixing the DM's name re-runs it too.
        found = EMAIL.findall(d.get("notes", "") + " " + str((d.get("channels") or {}).get("email") or ""))
        addrs = sorted({a.lower() for a in found if valid(a)} | {r for a in EMAIL.findall(seg) if (r := resolve_pattern(a, d.get("subtitle", "")))})
        key = d["id"] + ":" + hashlib.sha1((seg + "|" + ",".join(addrs)).encode()).hexdigest()[:10]
        if key in done:
            continue
        age = instruction_age(d, seg)
        if age is not None and age > STALE_DAYS:
            # Recorded so it is evaluated once, and listed in report.json, never drafted.
            done[key] = {"status": "stale", "age_days": age, "at": dt.datetime.now().isoformat(timespec="seconds")}
            report.append({"id": d["id"], "title": d["title"], "instruction": seg[-220:], "key": key,
                           "status": f"STALE: written {age} days ago (> {STALE_DAYS}); not drafted"})
            continue
        to, why, ranked = pick(d, seg)
        if not to and "--no-web" not in sys.argv:
            to, why = site_lookup(d)
        row = {"id": d["id"], "title": d["title"], "instruction": seg[-220:], "key": key,
               "considered": [c[0] for c in ranked] or [str((d.get("channels") or {}).get("email") or "")]}
        if not to:
            row["status"] = "NO ADDRESS: " + (why or "only a template on file") + ". Not guessed."
            report.append(row)
            if "--no-web" in sys.argv:
                continue  # the site was never read: not a verdict, so nothing is recorded or sent to the inbox
            # Tell Kenneth once per instruction, in the inbox /morning reads. Add the address to the note
            # and save again: the key changes and the lead drafts.
            done[key] = {"status": "no-address", "at": dt.datetime.now().isoformat(timespec="seconds")}
            with open(R / "inbox.md", "a", encoding="utf-8") as fh:
                fh.write(f"\n- {TODAY.isoformat()} email-them: {d['title']}: the note says to email them, but there's no real "
                         f"address on file ({', '.join(row['considered']) or 'none'} is a template). Put the address in the "
                         f"deal note and save; the draft writes itself.\n")
            continue
        subj, body, flags = compose(d, seg, to)
        bad = check_voice(subj, body.split(NL + "--" + NL)[0])
        row.update(to=to, why=why, subject=subj, voice=bad or "ok", flags=flags, status="DRAFT")
        report.append(row)
        dm = re.split(r"\s*[·|,]\s*", d.get("subtitle", ""))[0].strip()
        # Sent Items after this date = already followed up. Undated note: the last 14 days.
        since = note_date(seg) or (TODAY - dt.timedelta(days=14))
        out.append({"id": d["id"], "title": d["title"], "dm": dm, "key": key, "to": to, "since": since.isoformat(),
                    "subject": subj, "body": body})
    write_ledger(done)
    payload = json.dumps({"built": TODAY.isoformat(), "drafts": out}, indent=1, ensure_ascii=False)
    if only:
        # one file per lead, so two saves a second apart can't overwrite each other's draft
        pend = HERE / "pending" / f"{only}.json"
        pend.parent.mkdir(exist_ok=True)
        if out:
            pend.write_text(payload, encoding="utf-8")
        elif pend.exists():
            pend.unlink()
    else:
        (HERE / "drafts.json").write_text(payload, encoding="utf-8")
        (HERE / "report.json").write_text(json.dumps(report, indent=1, ensure_ascii=False), encoding="utf-8")
    for r in report:
        print(f"{r['status'][:9]:9} {r['title'][:44]:44} -> {r.get('to', '-'):38} | {r.get('why', r['status'])[:90]}"
              + (f" | VOICE {r['voice']}" if r.get("voice") not in (None, "ok") else ""))
    no_addr = sum(1 for r in report if r["status"].startswith("NO ADDRESS"))
    stale = sum(1 for r in report if r["status"].startswith("STALE"))
    print(f"{len(out)} drafts staged, {no_addr} without a usable address, {stale} stale (> {STALE_DAYS} days, reported not drafted)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
