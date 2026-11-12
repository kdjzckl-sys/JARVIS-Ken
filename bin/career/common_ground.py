# -*- coding: utf-8 -*-
"""Common-ground leads: one JSON store for every person who shares an interest with Kenneth. Class C, no model.

    py bin/career/common_ground.py seed      # parse os/career/*-common-ground.md tables into the store (idempotent)
    py bin/career/common_ground.py upsert <rows.json>   # merge rows an agent returns (list of dicts)
    py bin/career/common_ground.py pending [--max N]    # JSON list of leads still needing a current seat
    py bin/career/common_ground.py stats

Store: os/career/common-ground/leads.json. Read by os/career/st-workbook/build.py ("Common Ground" tab).
Statuses: filed (CRM contact written by the workflow) | in_crm (contact existed already) |
          confirmed (current firm + seat type confirmed on BrokerCheck by bin/career/brokercheck_confirm.py; extro files it) |
          confirm_seat (interest + firm sourced, current seat not yet confirmed) | held (seat found but fails the S&T gate) |
          moved (left the firm) | dropped.
A person with a contact file in areas/network/contacts reads filed/in_crm, unless a gate verdict (held/moved/dropped)
says otherwise: then the contact file is stale and extro closes it (os/career/common-ground/extro-fixes.md).
"""
import datetime as dt
import glob
import io
import json
import os
import re
import sys

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
STORE = os.path.join(REPO, "os", "career", "common-ground", "leads.json")
CONTACTS = os.path.join(REPO, "areas", "network", "contacts")
TITLE_RE = re.compile(r"^(GM|IM|FM|NM|WIM|WGM|CM)\s+")
URL_RE = re.compile(r"https?://[^\s)\]|]+")
FIELDS = ["name", "title", "firm", "seat", "interest", "evidence", "source_url", "status", "contact_slug", "note"]


def today():
    return dt.date.today().isoformat()


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def key(name, firm):
    f = re.sub(r"\(.*?\)|\*", "", firm or "").lower()
    f = re.sub(r"[^a-z0-9 ]+", " ", f).split()
    n = re.sub(r"[^a-z ]+", " ", (name or "").lower()).split()
    return " ".join(n) + "|" + (f[0] if f else "")


def load():
    if os.path.exists(STORE):
        return json.load(io.open(STORE, encoding="utf-8"))
    return []


def save(rows):
    os.makedirs(os.path.dirname(STORE), exist_ok=True)
    rows.sort(key=lambda r: (r.get("interest", ""), r.get("firm", ""), r.get("name", "")))
    tmp = STORE + ".tmp"
    io.open(tmp, "w", encoding="utf-8").write(json.dumps(rows, ensure_ascii=False, indent=1))
    os.replace(tmp, STORE)


def crm_status(row):
    s = slug(row["name"])
    if os.path.exists(os.path.join(CONTACTS, s + ".md")):
        row["contact_slug"] = s
        # a gate verdict (held/moved/dropped) outranks "a contact file exists": the file may predate the verdict
        if row.get("status") not in ("filed", "held", "moved", "dropped"):
            row["status"] = "in_crm"
    return row


def merge(rows, new):
    idx = {key(r["name"], r["firm"]): r for r in rows}
    added = updated = 0
    for n in new:
        if not n.get("name") or not n.get("firm"):
            continue
        k = key(n["name"], n["firm"])
        cur = idx.get(k)
        if cur is None:
            cur = {f: "" for f in FIELDS}
            cur["first_seen"] = n.get("first_seen") or today()
            idx[k] = cur
            rows.append(cur)
            added += 1
        else:
            updated += 1
        for f in FIELDS:
            v = n.get(f)
            if v not in (None, ""):
                cur[f] = v
        cur["last_checked"] = today()
        crm_status(cur)
    return added, updated


def interest_of(section, evidence):
    e = (evidence or "").lower()
    for word, tag in (("lacrosse", "lacrosse"), ("basketball", "basketball"), ("hoops", "basketball"),
                      ("chess", "chess"), ("tamil", "tamil"), ("philosoph", "philosophy"), ("psycholog", "psychology"),
                      ("behavioral", "psychology"), ("athlete", "sprint_strength"), ("fitness", "sprint_strength"),
                      ("working out", "sprint_strength"), ("track", "sprint_strength")):
        if word in e:
            return tag
    s = section.lower()
    for word, tag in (("chess", "chess"), ("lacrosse", "lacrosse"), ("tamil", "tamil"), ("philosoph", "philosophy"),
                      ("basketball", "basketball")):
        if word in s:
            return tag
    return "other"


def seed():
    rows = load()
    new = []
    for md in sorted(glob.glob(os.path.join(REPO, "os", "career", "*-common-ground.md"))):
        section, hdr, last_source = "", None, ""
        for line in io.open(md, encoding="utf-8"):
            line = line.rstrip("\n")
            if line.startswith("#"):
                section, hdr = line.strip("# "), None
                continue
            if not line.startswith("|"):
                hdr = None
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if hdr is None:
                hdr = [re.sub(r"\(.*?\)", "", c).strip().lower() for c in cells] if "person" in [c.lower() for c in cells] else []
                continue
            if not hdr or set("".join(cells)) <= set("-: "):
                continue
            col = lambda name: next((cells[i] for i, h in enumerate(hdr) if h.startswith(name) and i < len(cells)), "")
            firm = re.sub(r"\*", "", col("firm")).strip()
            people = re.sub(r"\*", "", col("person"))
            if not firm or not people or "group" in people.lower():
                continue
            src_cell = col("source")
            m = URL_RE.search(src_cell)
            source = m.group(0) if m else src_cell
            if src_cell.lower().startswith("same"):
                source = last_source  # "same" = the row above's source; a second link in the cell is extra, not primary
            else:
                last_source = source
            st = col("status").lower()
            status = ("filed" if "filed" in st else "held" if "gate hold" in st else
                      "confirm_seat" if ("keep_old" in st or "confirm" in st or not st) else "confirm_seat")
            if source.startswith("CRM"):
                status = "in_crm"
            seat = col("seat")
            ev = col("evidence")
            for p in [x.strip() for x in people.split(";") if x.strip()]:
                t = TITLE_RE.match(p)
                name = re.sub(r"\(.*?\)|\"", "", TITLE_RE.sub("", p)).strip()
                if len(name.split()) < 2:
                    continue  # first-name-only rows can't be filed or searched
                new.append({"name": name, "title": t.group(1) if t else "", "firm": firm, "seat": seat,
                            "interest": interest_of(section, ev + " " + seat), "evidence": ev, "source_url": source,
                            "status": status, "first_seen": "2026-11-11" if "2026-11-11" in md else today()})
    a, u = merge(rows, new)
    save(rows)
    print("seed: %d added, %d updated, %d total -> %s" % (a, u, len(rows), os.path.relpath(STORE, REPO)))


def upsert(path):
    new = json.load(io.open(path, encoding="utf-8"))
    if isinstance(new, dict):
        new = new.get("rows") or new.get("leads") or []
    rows = load()
    a, u = merge(rows, new)
    save(rows)
    print("upsert: %d added, %d updated, %d total" % (a, u, len(rows)))


def pending(mx):
    rows = [crm_status(r) for r in load()]
    p = [{"name": r["name"], "firm": r["firm"], "interest": r["interest"], "source_url": r["source_url"],
          "seat": r.get("seat", "")} for r in rows if r.get("status") == "confirm_seat"]
    print(json.dumps(p[:mx], ensure_ascii=False))


def stats():
    rows = [crm_status(r) for r in load()]
    by = {}
    for r in rows:
        by.setdefault(r.get("status", ""), 0)
        by[r.get("status", "")] += 1
    ints = {}
    for r in rows:
        ints[r.get("interest", "")] = ints.get(r.get("interest", ""), 0) + 1
    print(json.dumps({"total": len(rows), "by_status": by, "by_interest": ints}))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] == "stats":
        stats()
    elif a[0] == "seed":
        seed()
    elif a[0] == "upsert":
        upsert(a[1])
    elif a[0] == "pending":
        pending(int(a[a.index("--max") + 1]) if "--max" in a else 10 ** 6)
    else:
        sys.exit(__doc__)
