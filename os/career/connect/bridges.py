#!/usr/bin/env python3
"""The bridge engine: for every person, the warmest honest path to them.

    import bridges; rows = bridges.scan()      # CRM + LinkedIn graph, ranked

A PATH is how a conversation with this person can start without being mass
mail. The ladder, warmest first:

    0 known        a real exchange on record: met, spoke, or replied to Kenneth
    1 intro        someone Kenneth KNOWS sits at the same firm, or a named
                   referral path is on file -> ask for the intro
    2 connected    already a LinkedIn 1st-degree connection; never messaged or
                   no reply yet. Kenneth-opened LinkedIn threads replied 89/213
                   (42%) against 4/67 delivered cold emails -- the channel he
                   already owns is the one that works
    3 institution  a shared institution in THEIR record (Seton Hall alum or
                   faculty, the Hall Street Fund, Acquisition Network)
    4 affinity     a shared thing in THEIR record that is also in Kenneth's
                   profile (lacrosse, Tamil heritage, chess, a student fund ...)
    5 substance    no bridge, but one of Kenneth's real artifacts fits their seat
                   (FOMC engine -> rates desk, HSF pitch -> ER/PM, Tempo -> RE)
    6 cold         none of the above. Do not send: enrich, or park.

WHY A LADDER AND NOT A SCORE BLEND
  On the tape (sent-history-2026-09-30 + the LinkedIn export), every call and
  meeting came from rungs 0-2 and cold email produced 0 calls from 67 delivered.
  A blended score lets a pretty cold message outrank an ugly warm one. The rung
  decides the order; the other factors only sort within a rung.

WHAT IT READS - AND WHAT IT REFUSES TO READ
  Bridges come only from text that DESCRIBES THE CONTACT: frontmatter seat
  fields, the Gate-fields table, Kenneth's own talking point, source URLs, notes.
  It never reads `## Draft` or `## Touchpoints`, drops every sentence that
  mentions Kenneth, and drops a match inside a negation ("No Seton Hall tie
  found"). Without those rules "Seton Hall" matches 234 of 293 files.

Class C: deterministic, offline, no model, no keys, no egress. The LinkedIn
graph is Kenneth's own export on disk, read through bin/network/linkedin_graph.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
CONTACTS = REPO / "areas" / "network" / "contacts"
PROFILE = HERE / "profile.json"

RUNGS = ["known", "intro", "connected", "institution", "affinity", "substance", "cold"]

FACT_SECTIONS = ("gate fields", "talking point", "why them", "why-them", "notes",
                 "tier", "verification note", "contact information")
FM = re.compile(r"\A﻿?---\n(.*?)\n---", re.S)
KV = re.compile(r"^([A-Za-z_]+):\s*(.*)$")
# A real exchange. `connected-no-reply` / `connected-never-messaged` are NOT here:
# a clicked Accept is a connection, not a relationship.
EXCHANGED = {"met-in-person", "spoke", "warm-lapsed", "warm-dormant", "replied"}
NEGATION = re.compile(r"\b(no|not|none|never|without|nothing|isn't|wasn't|do not|don't)\b[^.|\n]{0,40}$", re.I)

TRAIL_NEG = re.compile(r"^[^.|\n]{0,15}\b(none|not|no)\b", re.I)
# Kenneth's own school/class appears in extro's headlines and subjects about him.
SELF_REF = re.compile(r"(from a|as a|i'm a|i am a)\s+(Seton Hall|SHU|Stillman)|['\u2019]29\b|class of 2029", re.I)
# "the nearest quant shop to Seton Hall", "forty minutes from Seton Hall": geography, not a tie.
NEARBY = re.compile(r"(nearest\b.{0,30}\bto|minutes from|miles from|close to|near|drive from)\s*$", re.I)
# A Seton Hall employee rather than an alum. Office hours, not email.
STAFF = re.compile(r"(\bP?rofessor\b|rofessor of|\badjunct\b|\blecturer\b|\binstructor\b|\bdean\b|department of \w+[^.\n]{0,40}Seton Hall|"
                   r"Seton Hall[^.\n]{0,20}department of|University Advancement;|program advis|career center|career services)", re.I)
# One known person at a 200,000-person bank is not an intro path to the rest of it.
MEGA = re.compile(r"^(jpmorgan|j p morgan|goldman sachs|morgan stanley|citi|citigroup|citibank|"
                  r"bank of america|bofa|merrill|merrill lynch|wells fargo|barclays|ubs|deutsche|hsbc|bnp paribas|"
                  r"blackrock|fidelity|vanguard|state street|pgim|prudential|td|rbc|mizuho|nomura|jpmorganchase|"
                  r"jp morgan|jpmorgan chase|bank of america|citizens|pnc|us bank|capital one|santander bank)\b")

TIER_REACH = {"analyst": 1.0, "associate": 0.9, "career_services": 1.0,
              "recruiter": 1.0, "faculty": 1.0, "alumni": 1.0, "vp": 0.7,
              "ed": 0.7, "director": 0.6, "md": 0.4}
CHANNEL_REACH = {"verified": 1.0, "linkedin": 1.0, "routed": 0.6, "pattern": 0.4, "none": 0.2}
TIER_FROM_TITLE = [("md", r"managing director|\bMD\b|partner|head of|chief"),
                   ("director", r"\bdirector\b|executive director|\bED\b"),
                   ("vp", r"vice president|\bVP\b|\bSVP\b|\bAVP\b"),
                   ("associate", r"associate"),
                   ("analyst", r"analyst|intern|trader|sales")]


def load_profile(path: Path = PROFILE) -> dict:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def parse(text: str) -> tuple[dict, str]:
    fm, body = {}, text
    m = FM.match(text)
    if m:
        body = text[m.end():]
        lst = None
        for line in m.group(1).splitlines():
            kv = KV.match(line)
            if kv:
                key, val = kv.group(1), kv.group(2).split("  #")[0].strip()
                fm[key] = val.strip('"').strip("'")
                lst = key if val == "" else None
                if lst:
                    fm[key] = []
            elif lst and line.strip().startswith("- "):
                fm[lst].append(line.strip()[2:].strip().strip('"'))
    return fm, body


def sections(body: str) -> dict[str, str]:
    out, cur = {}, "_pre"
    for line in body.splitlines():
        if line.startswith("## "):
            cur = line[3:].strip().lower()
            out.setdefault(cur, "")
            continue
        out[cur] = out.get(cur, "") + line + "\n"
    return out


def fact_text(fm: dict, body: str) -> str:
    """Only what describes the contact; every sentence naming Kenneth removed."""
    # Not `headline`: extro writes it as Kenneth's framing ("a Seton Hall question").
    parts = [fm.get(k, "") for k in ("role", "firm", "group", "title")]
    urls = fm.get("source_urls") or []
    parts += [urls] if isinstance(urls, str) else urls
    for head, txt in sections(body).items():
        if head.startswith(FACT_SECTIONS):
            parts.append(txt)
    # Research that extro files INSIDE a draft section as a labelled line is a fact
    # about the contact, not draft prose ("**Personal hook:** Played boys lacrosse
    # for Liberty HS ... Kenneth plays lacrosse." -- the Kenneth sentence drops below).
    parts += [m.group(2) for m in re.finditer(r"\*\*(Personal hook|Anchor|Hook source):\*\*\s*([^\n]+)", body)]
    raw = re.sub(r"[*`>_]", "", "\n".join(p for p in parts if p))
    frags = re.split(r"(?<=[.!?])\s+|\n|\|", raw)
    return "\n".join(f for f in frags if f.strip() and not re.search(r"\bKenneth", f))


def _snip(text: str, m: re.Match, pad: int = 50) -> str:
    a, b = max(0, m.start() - pad), min(len(text), m.end() + pad)
    return re.sub(r"\s+", " ", text[a:b]).strip()


def _negated(text: str, m: re.Match) -> bool:
    """A match inside a negation ("No Seton Hall tie found", "Seton Hall tie: none")
    or inside a phrase about Kenneth himself ("from a Seton Hall '29")."""
    line_start = max(text.rfind("\n", 0, m.start()), 0)
    line_end = text.find("\n", m.end())
    before = text[line_start:m.start()]
    after = text[m.end(): line_end if line_end != -1 else len(text)][:25]
    around = before[-12:] + m.group(0) + after
    return bool(NEGATION.search(before) or TRAIL_NEG.search(after) or SELF_REF.search(around)
                or NEARBY.search(before[-40:]))


def find(pattern: str, text: str):
    """First NON-negated match, or None."""
    for m in re.finditer(pattern, text, re.I):
        if not _negated(text, m):
            return m
    return None


def firm_key(firm: str) -> str:
    f = re.sub(r"\(.*?\)|—.*$|-- .*$", "", (firm or "").lower())
    f = re.sub(r"[^a-z0-9 ]", " ", f)
    f = re.sub(r"\b(llc|inc|lp|l p|co|corp|group|the|plc|na|n a|us|usa|securities|"
               r"capital markets|asset management|am|bank|chase)\b", " ", f)
    f = " ".join(f.split())
    for pat, canon in FIRM_ALIASES:
        if re.fullmatch(pat, f):
            return canon
    return f


# One firm, many spellings in the LinkedIn export and the CRM.
FIRM_ALIASES = [(r"jpmorganchase|jpmorgan|j p morgan|jp morgan|jpmorgan chase", "jpmorgan"),
                (r"of america|bofa|bofa securities|merrill|merrill lynch", "bank of america"),
                (r"citi|citigroup|citibank", "citi"),
                (r"goldman sachs|goldman", "goldman sachs")]


def tier_from_title(title: str) -> str:
    for tier, pat in TIER_FROM_TITLE:
        if re.search(pat, title or "", re.I):
            return tier
    return ""


def detect(fm: dict, body: str, profile: dict, known_firms: dict) -> dict:
    facts = fact_text(fm, body)
    ev: dict[str, list] = {r: [] for r in RUNGS}
    hooks = []

    status = fm.get("status") or "cold"
    if status in EXCHANGED or fm.get("_graph_state") == "REPLIED":
        why = fm.get("how_kenneth_knows") or fm.get("_graph_note") or "status: %s" % status
        ev["known"].append({"id": "exchanged", "evidence": why})

    fk = firm_key(fm.get("firm", ""))
    if fk and fk in known_firms and not ev["known"]:
        who = ", ".join(sorted(known_firms[fk] - {fm.get("_slug")})[:3])
        if who and not MEGA.search(re.sub(r"[^a-z ]", "", fm.get("firm", "").lower())):
            ev["intro"].append({"id": "same_firm_as_known", "evidence": "knows: " + who})
        elif who:
            hooks.append({"id": "inside_contact", "evidence": "knows someone at %s (%s) - a question to them, not an intro" % (fm.get("firm", "")[:40], who)})
    m = find(r"(intro_path|referral path|mutual connection|introduced by)", facts)
    if m:
        ev["intro"].append({"id": "referral", "evidence": _snip(facts, m)})

    if status.startswith("connected") or fm.get("_graph_state") in ("NEVER-MESSAGED", "SENT-NO-REPLY"):
        ev["connected"].append({"id": "linkedin_1st",
                                "evidence": fm.get("_graph_note") or "status: %s" % status})

    for inst in profile["institutions"]:
        for mm in re.finditer(inst["match"], facts, re.I):
            if _negated(facts, mm):
                continue
            ctx = inst.get("alum_context") or inst.get("role_context")
            window = facts[max(0, mm.start() - 70): mm.end() + 70]
            if ctx and not re.search(ctx, window, re.I):
                continue
            e = {"id": inst["id"], "evidence": _snip(facts, mm)}
            # Staff/faculty are walked into, not emailed. Judged on the whole record,
            # minus URLs (alumni pages live under advancement.shu.edu too).
            seat_rows = " ".join(re.findall(r"Current (?:seat|firm)\s+([^\n]+)", facts))
            own_seat = re.sub(r"https?://\S+", " ", " ".join(
                [fm.get("role", ""), fm.get("firm", ""), fm.get("group", ""), fm.get("title", ""), seat_rows]))
            if inst["id"] == "shu" and STAFF.search(own_seat):
                e["staff"] = True
            ev["institution"].append(e)
            break
    if fm.get("network") == "faculty" and re.search(r"Seton Hall|shu\.edu", facts, re.I) \
            and not any(e["id"] == "shu" for e in ev["institution"]):
        ev["institution"].append({"id": "shu_faculty", "evidence": "network: faculty, Seton Hall"})

    for aff in profile["affinities"]:
        m = find(aff["match"], facts)
        # "Siena is a MAAC basketball school": a school's programme is never the
        # person's interest (memory/project_st_personal_hook_yield).
        if m and re.search(r"(MAAC|NCAA|Division I|Big East|conference|school's|university's)\W+(\w+\W+){0,2}$",
                           facts[max(0, m.start() - 40):m.start()], re.I):
            m = None
        if m:
            ev["affinity"].append({"id": aff["id"], "evidence": _snip(facts, m)})

    m = find(profile["improbable_path"], facts)
    if m:
        hooks.append({"id": "improbable_path", "evidence": _snip(facts, m)})

    seat = " ".join([fm.get("role", ""), fm.get("firm", ""), fm.get("group", ""), facts[:1500]])
    gives = [g["id"] for g in profile["gives"] if g.get("fits") and re.search(g["fits"], seat, re.I)]
    if gives:
        ev["substance"].append({"id": gives[0], "evidence": "seat fits: " + ", ".join(gives)})

    rung = next((r for r in RUNGS[:-1] if ev[r]), "cold")
    return {"rung": rung, "rank": RUNGS.index(rung),
            "evidence": {k: v for k, v in ev.items() if v}, "hooks": hooks, "gives": gives}


def choose_move(row: dict, profile: dict) -> dict:
    """The one move for this person, from the rung + tier + what fits."""
    g = {x["id"]: x for x in profile["gives"]}
    rung, tier = row["rung"], (row["tier"] or "").lower()
    inst = {e["id"] for e in row["evidence"].get("institution", [])}
    give = next((x for x in row["gives"] if x in ("fomc", "hsf_pitch", "tempo", "auctus_build")), None)
    if rung == "known":
        return {"move": "report_back", "text": g["report_back"]["move"]}
    if rung == "intro":
        return {"move": "ask_for_intro",
                "text": "Ask the person you know there for a named, double-opt-in intro. Nothing cold."}
    if tier == "md":
        return {"move": "hsf_invite", "text": g["hsf_invite"]["move"]}
    if rung == "connected":
        tail = (" Lead with the %s." % g[give]["label"]) if give else ""
        return {"move": "linkedin_note",
                "text": "Hand-sent LinkedIn message, under 60 words, one question about their seat." + tail}
    if rung == "institution":
        staff = any(e.get("staff") for e in row["evidence"].get("institution", []))
        if "shu_faculty" in inst or tier in ("faculty", "career_services") or staff:
            return {"move": "office_hours",
                    "text": "Walk in. Office hours or after class, one question about their path. No cold email."}
        if inst & {"shu", "hsf"}:
            return {"move": "exchange_feature", "text": g["exchange_feature"]["move"]}
        return {"move": "institution_open",
                "text": "Open on the shared institution, then one question only they can answer."}
    if rung == "affinity":
        a = row["evidence"]["affinity"][0]["id"]
        return {"move": "affinity_open",
                "text": "Open on %s (verify it against the source first), then one question only they can answer." % a}
    if rung == "substance" and give:
        return {"move": give, "text": g[give]["move"]}
    return {"move": "park", "text": "No path and nothing to give. Enrich (bosch/extro) or park. Do not send cold."}


def graph_people() -> list[dict]:
    """Finance-firm LinkedIn connections NOT already in the CRM, as pseudo-contacts.
    Returns [] when no export is on disk - the CRM still ranks on its own."""
    sys.path.insert(0, str(REPO / "bin" / "network"))
    try:
        import linkedin_graph as lg  # noqa: PLC0415
        rows = lg.build(lg.find_export())
    except (SystemExit, Exception):  # noqa: BLE001
        return []
    out = []
    for r in rows:
        if r["in_crm"]:
            continue
        note = "LinkedIn 1st-degree since %s; %s%s" % (
            r["connected"], r["state"], (" (%d msgs)" % r["msgs"]) if r["msgs"] else "")
        out.append({"_slug": "li:" + lg.slug(*((r["name"].split(" ", 1) + [""])[:2])),
                    "name": r["name"], "firm": r["company"], "role": r["position"],
                    "network": "s-and-t" if r["markets"] else "finance",
                    "tier": tier_from_title(r["position"]), "channel_verified": "linkedin",
                    "status": "", "_graph_state": r["state"], "_graph_note": note,
                    "linkedin": r["url"]})
    return out


def scan(contacts: Path = CONTACTS, profile: dict | None = None, graph: bool = True) -> list[dict]:
    profile = profile or load_profile()
    people = []
    for p in sorted(contacts.glob("*.md")):
        fm, body = parse(p.read_text(encoding="utf-8", errors="replace"))
        fm["_slug"] = p.stem
        people.append((fm, body, "crm"))
    if graph:
        people += [(fm, "", "linkedin") for fm in graph_people()]

    known_firms: dict[str, set] = {}
    for fm, _, _ in people:
        if (fm.get("status") or "") in EXCHANGED or fm.get("_graph_state") == "REPLIED":
            k = firm_key(fm.get("firm", ""))
            if k:
                known_firms.setdefault(k, set()).add(fm.get("_slug"))

    lanes = profile["lane_weight"]
    rows = []
    for fm, body, src in people:
        d = detect(fm, body, profile, known_firms)
        tier = (fm.get("tier") or "").split()[0] if fm.get("tier") else ""
        lane = fm.get("network", "")
        row = {"id": fm["_slug"], "name": fm.get("name", fm["_slug"]), "source": src,
               "lane": lane, "tier": tier, "firm": fm.get("firm", ""), "role": fm.get("role", ""),
               "channel": fm.get("channel_verified", "none") or "none",
               "last_touch": fm.get("last_touch", ""), **d}
        row.update(choose_move(row, profile))
        within = (lanes.get(lane, lanes.get("", 0.3))
                  * TIER_REACH.get(tier, 0.6)
                  * CHANNEL_REACH.get(row["channel"], 0.2)
                  * (1.15 if d["hooks"] else 1.0)
                  * (1.1 if len(d["evidence"]) >= 3 else 1.0))
        row["within"] = round(within, 3)
        rows.append(row)
    rows.sort(key=lambda r: (r["rank"], -r["within"], r["id"]))
    return rows


if __name__ == "__main__":
    for r in scan()[:25]:
        print("%-11s %-28s %-8s %-10s %s" % (r["rung"], r["id"][:28], r["lane"], r["tier"], r["move"]))
