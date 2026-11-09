"""Desk pulse: the S&T desk board on the /markets terminal (career OS, OUTCRY).

Class C helper: deterministic, offline, no model, no keys, no network. Kenny's
desk pass (bin/agents/prompts/kenny-desks.md) does the research and writes the
cards; this file only picks the rotation, lints the cards and assembles the brief.

  py -3 os/career/desk-pulse/desk_pulse.py next [N]   # the N banks whose cards are oldest (no card = oldest)
  py -3 os/career/desk-pulse/desk_pulse.py check      # lint cards + today.md; exit 1 on any error
  py -3 os/career/desk-pulse/desk_pulse.py build      # today.md + cards/*.md -> areas/personal/kenny/desk-brief.md
  py -3 os/career/desk-pulse/desk_pulse.py status     # one line per bank: card age

Why a rotation: 22 banks x 10 desks is too much research for one pass. Five
cards refresh per night, oldest first, so every bank turns over about once a
week, and the board always shows all 22 with each card's own as-of date.
"""
from __future__ import annotations

import json
import re
import runpy
import sys
from datetime import date, datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]  # os/career/desk-pulse -> repo root
CARDS = HERE / "cards"
TODAY = HERE / "today.md"
ARCHIVE = HERE / "archive"
OUT = REPO / "areas" / "personal" / "kenny" / "desk-brief.md"
WORKBOOK = REPO / "os" / "career" / "st-workbook" / "banks_content.py"
FIRM_INTEL = REPO / "os" / "career" / "firm-intel" / "firms"

STALE_DAYS = 8      # a card older than this prints VERIFY on the board
MOVE_DAYS = 90      # desk-move bullets older than this should be dropped
DEFAULT_N = 5
SECTIONS = ["Markets revenue", "Known for", "Desk moves (90 days)", "Live angle", "Say it", "Ask it", "Sources"]
URL = re.compile(r"https?://[^\s)>\]]+")
ISO = re.compile(r"\d{4}-\d{2}-\d{2}")


def today_et() -> date:
    try:
        from zoneinfo import ZoneInfo
        return datetime.now(ZoneInfo("America/New_York")).date()
    except Exception:
        return date.today()  # the box runs on ET; this is the same day in practice


def load_banks() -> list[dict]:
    return json.loads((HERE / "banks.json").read_text(encoding="utf-8"))["banks"]


def parse_card(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    meta: dict[str, str] = {}
    body = text
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            for line in text[3:end].splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip()
            body = text[end + 4:]
    sections: dict[str, list[str]] = {}
    cur = None
    for line in body.splitlines():
        if line.startswith("## "):
            cur = line[3:].strip()
            sections[cur] = []
        elif cur is not None and line.strip():
            sections[cur].append(line.rstrip())
    return {"meta": meta, "sections": sections, "text": text}


def first(card: dict, name: str) -> str:
    lines = card["sections"].get(name) or []
    if not lines:
        return ""
    return lines[0].strip().lstrip("-*").strip()


def as_of(card: dict) -> date | None:
    v = card["meta"].get("as_of", "")
    try:
        return date.fromisoformat(v) if ISO.fullmatch(v) else None
    except ValueError:
        return None


def workbook_rows() -> dict[str, tuple]:
    try:
        ns = runpy.run_path(str(WORKBOOK))
        return {row[0]: row for row in ns.get("BANKS", [])}
    except Exception:
        return {}


def card_path(slug: str) -> Path:
    return CARDS / f"{slug}.md"


def rotation(banks: list[dict]) -> list[tuple[date | None, int, dict]]:
    rows = []
    for i, b in enumerate(banks):
        p = card_path(b["slug"])
        d = as_of(parse_card(p)) if p.exists() else None
        rows.append((d, i, b))
    rows.sort(key=lambda r: (r[0] or date.min, r[1]))
    return rows


def cmd_next(n: int) -> int:
    banks = load_banks()
    wb = workbook_rows()
    for d, _, b in rotation(banks)[:n]:
        print("%s\t%s\t%s\tcard: os/career/desk-pulse/cards/%s.md" % (b["slug"], b["name"], d.isoformat() if d else "NO CARD", b["slug"]))
        print("    IR: %s | fiscal: %s" % (b["ir"], b["fiscal"]))
        row = wb.get(b.get("workbook", ""))
        if row:
            print("    known for (workbook, durable): %s" % row[3])
            print("    Kenneth's angle (workbook): %s" % row[7])
            print("    smart question (workbook): %s" % row[8])
        dossier = FIRM_INTEL / b["slug"] / "DOSSIER.md"
        if dossier.exists():
            print("    deep dossier: %s" % dossier.relative_to(REPO).as_posix())
    return 0


def lint_card(p: Path, slugs: set[str], today: date) -> list[str]:
    errs = []
    c = parse_card(p)
    m = c["meta"]
    tag = p.name
    if p.stem not in slugs:
        errs.append("%s: file name is not a slug in banks.json" % tag)
    for k in ("bank", "slug", "as_of", "period"):
        if not m.get(k):
            errs.append("%s: frontmatter missing `%s`" % (tag, k))
    d = as_of(c)
    if m.get("as_of") and d is None:
        errs.append("%s: as_of `%s` is not YYYY-MM-DD" % (tag, m.get("as_of")))
    if d and d > today:
        errs.append("%s: as_of %s is in the future" % (tag, d))
    for s in SECTIONS:
        if s not in c["sections"]:
            errs.append("%s: missing section `## %s`" % (tag, s))
    if not URL.search(c["text"]):
        errs.append("%s: no source URL anywhere (no URL, no card)" % tag)
    rev = first(c, "Markets revenue")
    if rev and not URL.search(rev) and "private" not in rev.lower() and "not reported" not in rev.lower():
        errs.append("%s: Markets revenue line has no source link" % tag)
    for line in c["sections"].get("Desk moves (90 days)", []):
        s = line.strip()
        if not s.startswith("-") or s.lower().startswith("- none"):
            continue
        md = ISO.search(s[:14])
        if not md:
            errs.append("%s: desk move without a leading YYYY-MM-DD date: %s" % (tag, s[:70]))
        elif (today - date.fromisoformat(md.group(0))).days > MOVE_DAYS:
            errs.append("%s: desk move older than %d days, drop it: %s" % (tag, MOVE_DAYS, s[:70]))
        if not URL.search(s):
            errs.append("%s: desk move without a source link: %s" % (tag, s[:70]))
    return errs


def cmd_check() -> int:
    banks = load_banks()
    slugs = {b["slug"] for b in banks}
    today = today_et()
    errs: list[str] = []
    cards = sorted(CARDS.glob("*.md")) if CARDS.exists() else []
    for p in cards:
        errs += lint_card(p, slugs, today)
    if TODAY.exists():
        head = TODAY.read_text(encoding="utf-8").strip().splitlines()[:1]
        if not head or not ISO.search(head[0]):
            errs.append("today.md: first line must be `# S&T desk pulse - YYYY-MM-DD`")
        if "http" not in TODAY.read_text(encoding="utf-8"):
            errs.append("today.md: no source links at all")
    else:
        errs.append("today.md: missing")
    for e in errs:
        print("ERROR " + e)
    print("check: %d cards, %d errors" % (len(cards), len(errs)))
    return 1 if errs else 0


def cell(s: str) -> str:
    return s.replace("|", "/").strip()


def cmd_build() -> int:
    banks = load_banks()
    today = today_et()
    parts: list[str] = []
    fresh = False
    if TODAY.exists() and TODAY.read_text(encoding="utf-8").strip():
        read = TODAY.read_text(encoding="utf-8").strip()
        md = ISO.search(read.splitlines()[0])
        fresh = bool(md) and md.group(0) == today.isoformat()
        if not fresh:
            parts.append("_Desk read below is from %s. Tonight's pass did not write a new one._" % (md.group(0) if md else "an unknown date"))
        parts.append(read)
    else:
        parts.append("# S&T desk pulse - %s\n\n_No desk read yet. Kenny writes it Sun-Thu around 19:00 ET._" % today.isoformat())

    groups: list[str] = []
    for b in banks:
        if b["group"] not in groups:
            groups.append(b["group"])
    carded = verify = 0
    board = ["## Bank board", ""]
    body: list[str] = []
    for g in groups:
        body += ["### " + g, ""]
        for b in [x for x in banks if x["group"] == g]:
            p = card_path(b["slug"])
            if not p.exists():
                body += ["**%s** · _no card yet, it's in the rotation_" % b["name"], ""]
                continue
            c = parse_card(p)
            carded += 1
            d = as_of(c)
            age = (today - d).days if d else None
            stale = age is None or age > STALE_DAYS
            verify += 1 if stale else 0
            stamp = "card %s%s" % (d.isoformat() if d else "undated", " · **VERIFY**" if stale else "")
            body.append("**%s** · %s" % (b["name"], stamp))
            fields = [
                ("Markets", first(c, "Markets revenue") or "revenue not carded"),
                ("Known for", first(c, "Known for")),
                ("Latest move", first(c, "Desk moves (90 days)") or "none found in the last sweep"),
                ("Live", first(c, "Live angle")),
                ("Say", first(c, "Say it")),
                ("Ask", first(c, "Ask it")),
            ]
            for label, val in fields:
                if val:
                    body.append("- **%s:** %s" % (label, cell(val)))
            body.append("")
    board.append("_%d of %d banks carded. Five cards refresh each night, oldest first, so every bank turns over about once a week. **VERIFY** = card older than %d days; check the bank's latest release before you quote it._" % (carded, len(banks), STALE_DAYS))
    board.append("")
    out = "\n\n".join(parts).rstrip() + "\n\n" + "\n".join(board + body).rstrip() + "\n"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(out, encoding="utf-8")
    ARCHIVE.mkdir(exist_ok=True)
    (ARCHIVE / ("%s.md" % today.isoformat())).write_text(out, encoding="utf-8")
    print("desk-brief.md written: %d/%d banks carded, %d VERIFY, desk read %s" % (carded, len(banks), verify, "fresh" if fresh else "STALE"))
    return 0


def cmd_status() -> int:
    today = today_et()
    for d, _, b in rotation(load_banks()):
        age = "NO CARD" if d is None else "%dd" % (today - d).days
        print("%-10s %-22s %s" % (b["slug"], b["name"], age))
    return 0


def main(argv: list[str]) -> int:
    cmd = argv[1] if len(argv) > 1 else "status"
    if cmd == "next":
        return cmd_next(int(argv[2]) if len(argv) > 2 else DEFAULT_N)
    if cmd == "check":
        return cmd_check()
    if cmd == "build":
        return cmd_build()
    if cmd == "status":
        return cmd_status()
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
