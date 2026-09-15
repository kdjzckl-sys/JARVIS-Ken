#!/usr/bin/env python3
"""Two-way bridge between Kenneth's S&T Networking workbook and the CRM.

The workbook is Kenneth's interface. The CRM (`areas/network/contacts/*.md`) is
the system of record. This module keeps them in agreement without either one
silently overwriting the other.

    xlsx --import-->  CRM      names Kenneth added by hand become contact files
    CRM  --export-->  xlsx     pipeline state appears next to his own columns

INTERPRETER: openpyxl is not installed in the hermes venv that owns bare
`python` on this box. Run this with the py launcher:

    py -3 bin/network/sheet_sync.py --status

WHY A THIRD ENTRY TYPE. `areas/network/contacts/README.md` defines two paths in
and explains exactly what the five-field gate is for: it stops *extro* inventing
a person it found on the internet. A name Kenneth typed into his own sheet
carries no fabrication risk at all -- the source is Kenneth, same as
`entry: known` -- but he has not met these people, so `how_kenneth_knows` would
be a lie and the relationship is still cold. Hence `entry: directed`.

WHAT THIS REFUSES TO DO:
  * Never writes an `email:` value. That field means "retrieved from a
    first-party page". Constructed addresses go to `email_pattern:` via
    email_patterns.py, which is a separate, labelled, Kenneth-ratified tier.
  * Never overwrites a CRM field that already holds a value, except the
    pipeline columns it owns. Extro's daily pass writes these files too; a
    sync that clobbers is a sync that loses work.
  * Never invents a tier. A Position it cannot map is left blank and reported.
  * Never touches `compass.md`, `memory.md`, or `decisions/`.

Usage:
  py -3 bin/network/sheet_sync.py --status
  py -3 bin/network/sheet_sync.py --import          # sheet rows -> new CRM files
  py -3 bin/network/sheet_sync.py --export          # CRM s-and-t -> sheet
  py -3 bin/network/sheet_sync.py --import --export # full round trip
  py -3 bin/network/sheet_sync.py --sheet "C:\\path\\other.xlsx" --status
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import shutil
import sys
import unicodedata
from pathlib import Path

try:
    import openpyxl
except ModuleNotFoundError:  # pragma: no cover - environment guard
    sys.exit(
        "openpyxl missing. This script must run under the py launcher:\n"
        "    py -3 bin/network/sheet_sync.py ...\n"
        "(bare `python` on this box is the hermes venv, which has no pip)"
    )

REPO = Path(__file__).resolve().parents[2]
CONTACTS = REPO / "areas" / "network" / "contacts"
DEFAULT_SHEET = Path(r"C:\Users\lionelke\Downloads\S&T Networking.xlsx")
TODAY = dt.date.today().isoformat()
BOM = "\ufeff"

# Kenneth's own columns, in his order. Matched case-insensitively with
# surrounding whitespace stripped -- his headers carry trailing spaces.
HIS_COLUMNS = ["Name", "Firm", "Position", "Group", "Talking point", "Purpose of call"]

# Columns this tool owns. Appended to the RIGHT of his, never interleaved, so
# the sheet still reads the way he built it.
OUR_COLUMNS = [
    "Tier",          # analyst | associate | vp | md | recruiter
    "Email",         # verified address, or blank
    "Email status",  # verified | pattern | none
    "Headline",      # the subject line that will be used
    "Stage",         # sourced -> drafted -> queued -> in-gmail -> sent -> replied
    "Next touch",    # ISO date
    "Slug",          # CRM filename stem -- the join key
]

# Position string -> tier. Order matters: the first pattern that matches wins,
# so the more specific senior titles are tested before the generic ones.
TIER_RULES = [
    # Firm principals and desk leadership. "Head," with a comma is as much a
    # desk head as "Head of" — the punctuation was silently costing matches.
    # No trailing \b: "Head, U.S. Rates Strategy" ends the alternative on a
    # comma, and \b between "," and " " never matches.
    (r"\b(global head|co-?head|head of|head\s*,)", "md"),
    (r"\b(chief|cio|managing director|senior managing director|partner)\b", "md"),
    (r"\b(president|ceo|chief executive|chairman|founder|co-?founder)\b", "md"),
    (r"^\s*md\s*$", "md"),
    (r"\b(executive director|managing vice|senior vice[- ]president)\b", "vp"),
    (r"\b(director|deputy comptroller|vice[- ]president|principal)\b", "vp"),
    (r"^\s*(ed|vp|svp)\s*$", "vp"),
    (r"\b(campus|recruit|talent|early career|human resources)\b", "recruiter"),
    (r"\b(senior associate|associate)\b", "associate"),
    (r"\b(analyst|trader|strategist|intern)\b", "analyst"),
]

# Titles that name a SEAT rather than a RANK, and so cannot be tiered from the
# string alone. A "Portfolio Manager" may be two years out or may run the desk;
# an "Economist" or "Registered representative" carries no seniority at all.
# These are reported, never guessed — see contacts/README.md.
UNRANKABLE = re.compile(
    r"\b(portfolio manager|economist|quantitative researcher|researcher"
    r"|registered representative|professor|executive-in-residence)\b",
    re.I,
)


def slugify(name: str) -> str:
    """Contact filename stem. Must match what extro already produces."""
    s = unicodedata.normalize("NFKD", name)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.lower().strip()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def tier_for(position: str, group: str = "") -> str:
    """Map a written title to a tier, or '' when it does not map cleanly.

    A blank return is a real answer: README says a title that does not map is a
    title that is not verified enough to enter. Never guess one.
    """
    # The anchored rules (^md$, ^ed$, ^vp$) describe the POSITION cell on its
    # own. Concatenating the group first silently defeats them: Kenneth's sheet
    # has Position="MD", Group="Equities & MAS Technology", and the combined
    # string never matches ^md$ — so a row that says MD in plain text came back
    # untiered. Test the bare position first, then the combined string.
    pos = (position or "").strip().lower()
    for pattern, tier in TIER_RULES:
        if pattern.startswith("^") and re.search(pattern, pos):
            return tier
    hay = f"{position} {group}".lower()
    for pattern, tier in TIER_RULES:
        if re.search(pattern, hay):
            return tier
    return ""


def unrankable(position: str) -> bool:
    """True when the title names a seat, not a rank — an honest 'cannot tell'."""
    return bool(UNRANKABLE.search(position or ""))


# ---------------------------------------------------------------- sheet I/O


def header_map(ws) -> dict:
    """Map normalised header text -> 1-based column index."""
    out = {}
    for col in range(1, ws.max_column + 1):
        v = ws.cell(row=1, column=col).value
        if v is None:
            continue
        out[str(v).strip().lower()] = col
    return out


def read_rows(ws) -> list[dict]:
    hm = header_map(ws)
    rows = []
    for r in range(2, ws.max_row + 1):
        rec = {}
        for label, col in hm.items():
            v = ws.cell(row=r, column=col).value
            rec[label] = ("" if v is None else str(v)).strip()
        if not rec.get("name"):
            continue
        rec["_row"] = r
        rows.append(rec)
    return rows


def ensure_our_columns(ws) -> dict:
    """Append our columns if absent. Returns normalised header -> column index."""
    hm = header_map(ws)
    nxt = ws.max_column + 1
    for label in OUR_COLUMNS:
        if label.lower() not in hm:
            ws.cell(row=1, column=nxt, value=label)
            hm[label.lower()] = nxt
            nxt += 1
    return hm


# ---------------------------------------------------------------- CRM I/O


def read_contact(path: Path) -> tuple[dict, str, bool]:
    """Return (frontmatter dict, full text, had_bom). Flat parse, values as written."""
    raw = path.read_text(encoding="utf-8-sig", errors="replace")
    had_bom = path.read_bytes().startswith(b"\xef\xbb\xbf")
    fm = {}
    if raw.startswith("---"):
        end = raw.find("\n---", 3)
        if end != -1:
            for line in raw[3:end].splitlines():
                m = re.match(r"^([a-z_]+):\s*(.*)$", line)
                if m:
                    val = m.group(2).strip()
                    val = re.sub(r"\s+#.*$", "", val).strip()
                    fm[m.group(1)] = val.strip('"')
    return fm, raw, had_bom


def crm_contacts(lane: str = "s-and-t") -> dict:
    """slug -> frontmatter, for one lane."""
    out = {}
    for p in sorted(CONTACTS.glob("*.md")):
        if p.name == "README.md":
            continue
        fm, _, _ = read_contact(p)
        if lane and fm.get("network") != lane:
            continue
        out[p.stem] = fm
    return out


def stage_of(fm: dict) -> str:
    """Derive the pipeline stage from what the file actually records.

    Deliberately derived, never stored twice. A stored stage and a stored
    first_touch disagree the moment one of them is updated alone.
    """
    if fm.get("replied_at"):
        return "replied"
    if fm.get("first_touch"):
        return "sent"
    if fm.get("gmail_draft_at"):
        return "in-gmail"
    if fm.get("queued_at"):
        return "queued"
    if fm.get("headline"):
        return "drafted"
    return "sourced"


def email_status(fm: dict) -> tuple[str, str]:
    """(address_to_show, status) -- never promotes a pattern into Email."""
    if fm.get("email"):
        return fm["email"], "verified"
    if fm.get("email_pattern"):
        return fm["email_pattern"], "pattern"
    return "", "none"


CONTACT_TEMPLATE = """---
name: {name}
network: s-and-t
entry: directed
tier: {tier}
role: {position}
firm: {firm}
group: {group}
how_kenneth_knows: ""
how_met: cold
status: cold
source: kenneth-sheet
sourced: {today}
first_touch: ""
planned_first_touch: ""
last_touch: ""
next_touch: ""
priority: high
pirate_overlap: false
email: ""
email_pattern: ""
email_pattern_basis: ""
linkedin: ""
channel: ""
channel_verified: none
headline: ""
---

# {name}

**Firm:** {firm}
**Seat:** {position}
**Group/desk:** {group}
**Tier:** {tier_label}

## Why them

{purpose}

## Talking point (Kenneth's own note, verbatim from the sheet)

{talking}

> Entered from `S&T Networking.xlsx` on {today} via `bin/network/sheet_sync.py`.
> `entry: directed` — Kenneth named this target himself, so there is no
> fabrication risk, but he has not met them: the relationship is cold and
> `how_kenneth_knows` stays empty. The talking point above is his research,
> not a retrieved first-party claim. **Anything in it that would go into an
> outgoing email must be verified against a public source first** — a detail
> that is wrong in a cold email to an MD is unrecoverable.

## Channel

No address retrieved yet. Run:

    py -3 bin/network/sheet_sync.py --status
    python bin/network/email_patterns.py "{name}" "{firm}"

A constructed address goes in `email_pattern:`, never in `email:`.

## Draft

_Not written yet._
"""


def write_contact(slug: str, row: dict) -> Path:
    name = row.get("name", "").strip()
    firm = row.get("firm", "").strip()
    position = row.get("position", "").strip()
    group = row.get("group", "").strip()
    tier = tier_for(position, group)
    path = CONTACTS / f"{slug}.md"
    body = CONTACT_TEMPLATE.format(
        name=name,
        firm=firm,
        position=position,
        group=group,
        tier=tier,
        tier_label=tier or "UNMAPPED — title did not map cleanly; do not guess one",
        purpose=row.get("purpose of call", "").strip() or "_Not stated in the sheet._",
        talking=row.get("talking point", "").strip() or "_None given._",
        today=TODAY,
    )
    path.write_text(body, encoding="utf-8", newline="\n")
    return path


# ---------------------------------------------------------------- commands


def cmd_import(sheet: Path, dry: bool) -> list[str]:
    wb = openpyxl.load_workbook(sheet)
    ws = wb.worksheets[0]
    rows = read_rows(ws)
    created = []
    for row in rows:
        slug = slugify(row["name"])
        if not slug:
            continue
        path = CONTACTS / f"{slug}.md"
        if path.exists():
            continue
        created.append(slug)
        if not dry:
            write_contact(slug, row)
    return created


def cmd_export(sheet: Path, dry: bool) -> tuple[int, int]:
    """Write CRM state into the sheet. Adds missing S&T contacts as new rows."""
    wb = openpyxl.load_workbook(sheet)
    ws = wb.worksheets[0]
    hm = ensure_our_columns(ws)
    rows = read_rows(ws)
    by_slug = {slugify(r["name"]): r for r in rows if r.get("name")}
    crm = crm_contacts("s-and-t")

    def put(r: int, label: str, value: str) -> None:
        ws.cell(row=r, column=hm[label.lower()], value=value)

    updated = 0
    for slug, fm in crm.items():
        addr, status = email_status(fm)
        existing = by_slug.get(slug)
        if existing:
            r = existing["_row"]
        else:
            r = ws.max_row + 1
            put(r, "Name", fm.get("name", slug))
            put(r, "Firm", fm.get("firm", ""))
            put(r, "Position", fm.get("role", ""))
            put(r, "Group", fm.get("group", ""))
        put(r, "Tier", fm.get("tier", ""))
        put(r, "Email", addr)
        put(r, "Email status", status)
        put(r, "Headline", fm.get("headline", ""))
        put(r, "Stage", stage_of(fm))
        put(r, "Next touch", fm.get("next_touch", ""))
        put(r, "Slug", slug)
        updated += 1

    if not dry:
        backup = sheet.with_suffix(f".backup-{TODAY}.xlsx")
        if sheet.exists() and not backup.exists():
            shutil.copy2(sheet, backup)
        wb.save(sheet)
    return updated, len(crm)


def cmd_backfill_tiers(dry: bool) -> tuple[list, list]:
    """Insert `tier:` on existing s-and-t files, derived from the verified role.

    Idempotent and additive: a file that already carries `tier:` is skipped, and
    a role that does not map cleanly is left ALONE and reported rather than
    given a guessed tier. These files are extro-owned; this only ever inserts a
    field that is absent, never rewrites one that exists. BOM state preserved --
    PowerShell tooling downstream is picky about it (see .ps1 BOM edit trap).
    """
    done, unmapped = [], []
    for p in sorted(CONTACTS.glob("*.md")):
        if p.name == "README.md":
            continue
        fm, raw, had_bom = read_contact(p)
        if fm.get("network") != "s-and-t" or fm.get("tier"):
            continue
        tier = tier_for(fm.get("role", ""), fm.get("firm", ""))
        if not tier:
            unmapped.append((p.stem, fm.get("role", "")[:70]))
            continue
        # An EMPTY `tier:` line already present is the common case for files
        # written by --import, and blindly inserting produced a second `tier:`
        # line whose blank value then won the flat frontmatter parse — the
        # field looked set in the file and read as unset everywhere else.
        # Substitute when the key exists; only insert when it genuinely does not.
        if re.search(r"(?m)^tier:", raw):
            new, n = re.subn(r"(?m)^tier:[ \t]*.*$", "tier: " + tier, raw, count=1)
        else:
            new, n = re.subn(
                r"(?m)^(network:[ \t]*s-and-t[^\n]*)$",
                r"\1\ntier: " + tier,
                raw,
                count=1,
            )
        if n != 1:
            unmapped.append((p.stem, "COULD NOT ANCHOR tier:/network: line"))
            continue
        done.append((p.stem, tier))
        if not dry:
            p.write_text((BOM if had_bom else "") + new.lstrip("﻿"),
                         encoding="utf-8", newline="\n")
    return done, unmapped


def cmd_status(sheet: Path) -> None:
    crm = crm_contacts("s-and-t")
    stages, tiers, emails = {}, {}, {}
    for fm in crm.values():
        stages[stage_of(fm)] = stages.get(stage_of(fm), 0) + 1
        t = fm.get("tier") or "(untiered)"
        tiers[t] = tiers.get(t, 0) + 1
        _, st = email_status(fm)
        emails[st] = emails.get(st, 0) + 1

    print(f"CRM s-and-t contacts: {len(crm)}")
    print("\nSTAGE           (the line; every contact sits at exactly one)")
    for s in ["sourced", "drafted", "queued", "in-gmail", "sent", "replied"]:
        print(f"  {s:<10} {stages.get(s, 0):>4}")
    print("\nTIER")
    for t in ["analyst", "associate", "vp", "md", "recruiter", "(untiered)"]:
        if t in tiers:
            print(f"  {t:<12} {tiers[t]:>4}")
    print("\nREACHABLE BY EMAIL")
    for e in ["verified", "pattern", "none"]:
        print(f"  {e:<10} {emails.get(e, 0):>4}")

    if sheet.exists():
        wb = openpyxl.load_workbook(sheet)
        rows = read_rows(wb.worksheets[0])
        known = set(crm)
        missing = [r["name"] for r in rows if slugify(r["name"]) not in known]
        print(f"\nSHEET: {sheet}")
        print(f"  rows: {len(rows)}")
        if missing:
            print(f"  IN SHEET BUT NOT IN CRM ({len(missing)}) -- run --import:")
            for n in missing:
                print(f"    - {n}")
    else:
        print(f"\nSHEET NOT FOUND: {sheet}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--sheet", default=str(DEFAULT_SHEET))
    ap.add_argument("--import", dest="do_import", action="store_true")
    ap.add_argument("--export", dest="do_export", action="store_true")
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--backfill-tiers", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    sheet = Path(a.sheet)
    if not (a.do_import or a.do_export or a.status or a.backfill_tiers):
        a.status = True

    if a.backfill_tiers:
        done, unmapped = cmd_backfill_tiers(a.dry_run)
        verb = "would tier" if a.dry_run else "tiered"
        print(f"BACKFILL: {verb} {len(done)} file(s); {len(unmapped)} unmapped")
        counts = {}
        for _, t in done:
            counts[t] = counts.get(t, 0) + 1
        for t, n in sorted(counts.items(), key=lambda kv: -kv[1]):
            print(f"  {t:<12} {n:>4}")
        if unmapped:
            print("  UNMAPPED (left blank on purpose — do not guess these):")
            for slug, role in unmapped:
                print(f"    - {slug}: {role}")

    if a.do_import:
        created = cmd_import(sheet, a.dry_run)
        verb = "would create" if a.dry_run else "created"
        print(f"IMPORT: {verb} {len(created)} contact file(s)")
        for s in created:
            print(f"  + {s}")

    if a.do_export:
        updated, total = cmd_export(sheet, a.dry_run)
        verb = "would write" if a.dry_run else "wrote"
        print(f"EXPORT: {verb} {updated} row(s) covering {total} s-and-t contact(s)")

    if a.status:
        cmd_status(sheet)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
