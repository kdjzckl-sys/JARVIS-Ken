#!/usr/bin/env python3
"""Merge every already-contacted source into ONE exclusion sheet.

Class C. Stdlib only, no model, no keys, no network. Reads .csv and .xlsx.

WHY THIS FILE EXISTS
--------------------
`import_warm_list.py --already-contacted` takes a single path, and the prior-
contact record is not in a single place:

  * `messages.csv` from the LinkedIn export -- every conversation on the platform
  * "Kenneth's Digital Business Center" -- the Primerica tracking sheet, .xlsx,
    which is where the August run was logged

Neither is a superset of the other, and picking one silently drops the people
only the other knows about. Sending touch one to someone already mid-thread is
the single fastest way to look automated to a person who knows you, so this
merges rather than choosing.

The output is an EXCLUSION list. Over-including is safe here; under-including is
the failure. Nothing this file emits is ever contactable.

NAME EXTRACTION
---------------
When a sheet has real `First Name` / `Last Name` columns, ONLY those columns are
read. The generic cell-scavenging path is the fallback, and it is deliberately
not used on a sheet with a proper header -- the Business Center's Notes column is
full of prose like "Contact via LinkedIn", and prose harvested as names is how an
exclusion list quietly stops meaning anything.

USAGE
  python bin/sop/prior_merge.py <a.xlsx> <b.csv> --out areas/primerica/prior-contact.csv
  python bin/sop/prior_merge.py <a.xlsx> --dry-run
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
ENC = "utf-8-sig"
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
DEFAULT_OUT = REPO / "areas" / "primerica" / "prior-contact.csv"

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
PERSON_RE = re.compile(r"^[A-Za-z][A-Za-z.'\-]*(?: [A-Za-z][A-Za-z.'\-]*){1,3}$")

FIRST_HEADERS = {"first name", "first", "given name", "firstname"}
LAST_HEADERS = {"last name", "last", "family name", "surname", "lastname"}
NAME_HEADERS = {"name", "full name", "contact", "contact name"}
URL_HEADERS = {"url", "profile url", "linkedin", "linkedin url", "profile"}
EMAIL_HEADERS = {"email", "email address", "e-mail", "e-mail address"}

csv.field_size_limit(10 ** 7)


def name_key(s: str) -> str:
    return re.sub(r"[^a-z]", "", (s or "").lower())


def slug_of(url: str) -> str:
    m = re.search(r"linkedin\.com/in/([^/?\s]+)", url or "", re.I)
    return m.group(1).strip("/") if m else ""


# ---------------------------------------------------------------- readers


def read_xlsx(path: Path) -> list[list[str]]:
    """Every sheet's rows, as lists of cell strings. No third-party library."""
    z = zipfile.ZipFile(path)
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        shared = ["".join(t.text or "" for t in si.iter(NS + "t"))
                  for si in ET.fromstring(z.read("xl/sharedStrings.xml"))]

    out: list[list[str]] = []
    sheets = sorted(n for n in z.namelist()
                    if n.startswith("xl/worksheets/sheet") and n.endswith(".xml"))
    for sheet in sheets:
        for r in ET.fromstring(z.read(sheet)).iter(NS + "row"):
            cells: dict[int, str] = {}
            for c in r.iter(NS + "c"):
                ref = re.match(r"([A-Z]+)", c.get("r") or "")
                if not ref:
                    continue
                idx = 0
                for ch in ref.group(1):
                    idx = idx * 26 + (ord(ch) - 64)
                v = c.find(NS + "v")
                inline = c.find(NS + "is")
                if c.get("t") == "s" and v is not None and v.text is not None:
                    try:
                        val = shared[int(v.text)]
                    except (ValueError, IndexError):
                        val = ""
                elif inline is not None:
                    val = "".join(t.text or "" for t in inline.iter(NS + "t"))
                else:
                    val = (v.text or "") if v is not None else ""
                if val.strip():
                    cells[idx - 1] = val.strip()
            if cells:
                width = max(cells) + 1
                out.append([cells.get(i, "") for i in range(width)])
    return out


def read_csv(path: Path) -> list[list[str]]:
    text = path.read_text(encoding=ENC, errors="replace").splitlines()
    return [r for r in csv.reader(text) if any(c.strip() for c in r)]


def read_any(path: Path) -> list[list[str]]:
    if path.suffix.lower() in (".xlsx", ".xlsm"):
        return read_xlsx(path)
    return read_csv(path)


# ---------------------------------------------------------------- extraction


def find_header(rows: list[list[str]]) -> tuple[int, dict[str, int]] | tuple[None, None]:
    """Locate a header row and map the roles we care about to column indexes."""
    for i, row in enumerate(rows[:15]):
        cells = [c.strip().lower() for c in row]
        roles: dict[str, int] = {}
        for j, c in enumerate(cells):
            if c in FIRST_HEADERS and "first" not in roles:
                roles["first"] = j
            elif c in LAST_HEADERS and "last" not in roles:
                roles["last"] = j
            elif c in NAME_HEADERS and "name" not in roles:
                roles["name"] = j
            elif c in URL_HEADERS and "url" not in roles:
                roles["url"] = j
            elif c in EMAIL_HEADERS and "email" not in roles:
                roles["email"] = j
        if ("first" in roles and "last" in roles) or "name" in roles or len(roles) >= 2:
            return i, roles
    return None, None


def harvest(rows, roles, start) -> dict[str, tuple[str, str]]:
    """Structured path: read only the columns the header identified."""
    people: dict[str, tuple[str, str]] = {}
    for row in rows[start + 1:]:
        def cell(role):
            j = roles.get(role)
            return row[j].strip() if j is not None and j < len(row) else ""

        name = (f"{cell('first')} {cell('last')}".strip() or cell("name")).strip()
        url = cell("url")
        email = cell("email")
        key = name_key(name) or name_key(slug_of(url)) or (email.lower() if EMAIL_RE.match(email) else "")
        if not key:
            continue
        prev = people.get(key)
        if prev is None or (not prev[1] and url):
            people[key] = (name or slug_of(url) or email, url or email)
    return people


def scavenge(rows) -> dict[str, tuple[str, str]]:
    """Fallback for a sheet with no usable header. Every cell is a candidate."""
    people: dict[str, tuple[str, str]] = {}
    for row in rows:
        for cell in row:
            v = (cell or "").strip()
            if not v:
                continue
            if EMAIL_RE.match(v.lower()):
                people.setdefault(v.lower(), (v, ""))
            elif "linkedin.com/in/" in v.lower():
                s = slug_of(v)
                if s:
                    people.setdefault(name_key(s), (s, v))
            elif PERSON_RE.match(v) and " " in v and len(v) <= 60:
                people.setdefault(name_key(v), (v, ""))
    return people


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Merge already-contacted sources into one exclusion sheet. Never sends.")
    ap.add_argument("sources", nargs="+", help=".csv or .xlsx files")
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)

    merged: dict[str, tuple[str, str]] = {}
    for src in a.sources:
        path = Path(src)
        if not path.exists():
            print(f"not found: {path}", file=sys.stderr)
            return 1
        try:
            rows = read_any(path)
        except Exception as exc:
            print(f"cannot read {path}: {exc}", file=sys.stderr)
            return 1

        start, roles = find_header(rows)
        if roles:
            found = harvest(rows, roles, start)
            how = "header: " + ", ".join(sorted(roles))
        else:
            found = scavenge(rows)
            how = "scavenged (no usable header)"

        new = sum(1 for k in found if k not in merged)
        print(f"{path.name}")
        print(f"    rows {len(rows):>5}   people {len(found):>5}   new {new:>5}   [{how}]")
        for k, v in found.items():
            prev = merged.get(k)
            if prev is None or (not prev[1] and v[1]):
                merged[k] = v

    print(f"\nmerged exclusion set: {len(merged)} people")

    if a.dry_run:
        print("dry run -- nothing written.")
        return 0

    out_path = Path(a.out)
    if not out_path.is_absolute():
        out_path = REPO / out_path
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["Name", "URL"])
        for name, url in sorted(merged.values(), key=lambda t: t[0].lower()):
            w.writerow([name, url])
    print(f"wrote {out_path}")
    print("Class A -- areas/primerica/*.csv is gitignored.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
