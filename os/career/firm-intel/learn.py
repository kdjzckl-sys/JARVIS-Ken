"""Firm intel: the per-firm data learning layer for S&T recruiting.

Owner: career OS (OUTCRY). Class C: deterministic, offline, no model, no keys.
The harvest is web research written as cited JSONL; this script only compiles it.

    py learn.py ubs              # corpus -> facts.json + DOSSIER.md for one firm
    py learn.py --all            # every firm under firms/
    py test_learn.py             # offline tests

A row survives only if it carries an http(s) source URL. Volatile categories
(numbers, leadership, capital, rankings, recruiting) go STALE after the firm's
stale_days and print a VERIFY tag: a number you quote in a superday has to be
the latest one, not the one that was true when this was harvested.
"""
import argparse
import datetime as dt
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CONTACTS = os.path.join(ROOT, "areas", "network", "contacts")
sys.path.insert(0, os.path.join(ROOT, "bin", "network"))

VOLATILE = {"financials", "leadership", "capital", "rankings", "recruiting"}
# "2Q26", "FY25", "9M25", "1H26": a number pinned to a closed period never changes, so it
# can't go stale. The risk it carries is being quoted as the latest print; the dossier
# prints the period next to the value for exactly that reason.
SNAPSHOT = re.compile(r"^\s*(\d[QH]\d{2}|FY\d{2}|9M\d{2})\s*$", re.I)
CONF = {"high": 0, "medium": 1, "low": 2}
# Dossier order. Anything else lands under "other" at the end.
SECTIONS = [
    ("structure", "How the business is built"),
    ("financials", "The numbers"),
    ("rankings", "Where it ranks"),
    ("desks", "Desks and what they're known for"),
    ("wealth-link", "The wealth-management engine underneath"),
    ("technology", "Technology and electronic trading"),
    ("integration", "Credit Suisse integration"),
    ("capital", "Swiss capital fight"),
    ("leadership", "Who runs it"),
    ("history", "History worth knowing"),
    ("culture", "Culture and pay"),
    ("recruiting", "Recruiting: programs, timeline, interviews"),
    ("smart-question", "Questions that show you did the work"),
]


def norm(s):
    return re.sub(r"[^a-z0-9 ]", "", (s or "").lower()).strip()


def parse_date(s):
    try:
        return dt.date.fromisoformat((s or "")[:10])
    except ValueError:
        return None


def load_corpus(firm_dir):
    rows, rejects = [], {"no url": 0, "bad json": 0, "duplicate claim": 0}
    seen = set()
    for path in sorted(glob.glob(os.path.join(firm_dir, "corpus", "*.jsonl"))):
        lane = os.path.basename(path)[:-6]
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    r = json.loads(line)
                except json.JSONDecodeError:
                    rejects["bad json"] += 1
                    continue
                if not str(r.get("source_url", "")).startswith("http"):
                    rejects["no url"] += 1
                    continue
                key = norm(r.get("claim"))
                if key in seen:
                    rejects["duplicate claim"] += 1
                    continue
                seen.add(key)
                r["lane"] = lane
                rows.append(r)
    return rows, rejects


def score(rows, today, stale_days):
    for r in rows:
        d = parse_date(r.get("as_of"))
        r["age_days"] = (today - d).days if d else None
        r["stale"] = (r.get("category") in VOLATILE
                      and not SNAPSHOT.match(r.get("period") or "")
                      and (r["age_days"] is None or r["age_days"] > stale_days))
    rows.sort(key=lambda r: (CONF.get(r.get("confidence"), 3),
                             r["age_days"] if r["age_days"] is not None else 10**6))
    return rows


def network(match, exclude=()):
    """Who Kenneth can actually reach. CRM firm: line = current; body mention = alumni.

    Case-sensitive word match on purpose: a lowercase 'ubs' matched 'sUBSidiary' once
    and put a Regions Bank VP on a UBS email pattern (reid-malley, 2026-09-28).
    """
    rx = re.compile(match)
    crm_now, crm_alumni = [], []
    for p in sorted(glob.glob(os.path.join(CONTACTS, "*.md"))):
        with open(p, encoding="utf-8", errors="replace") as f:
            text = f.read()
        m = rx.search(text)
        if not m or os.path.basename(p)[:-3] in exclude:
            continue
        firm = re.search(r"^firm:\s*(.+)$", text, re.M)
        role = re.search(r"^role:\s*(.+)$", text, re.M)
        status = re.search(r"^status:\s*(.+)$", text, re.M)
        rec = {"slug": os.path.basename(p)[:-3],
               "role": (role.group(1).strip().strip('"')[:110] if role else ""),
               "status": status.group(1).strip() if status else "?",
               "why": re.sub(r"\s+", " ", text[max(0, m.start() - 60):m.end() + 60]).strip()}
        (crm_now if firm and rx.search(firm.group(1)) else crm_alumni).append(rec)
    li = []
    try:
        import linkedin_graph as lg
        li = [{"name": r["name"], "company": r["company"], "position": r["position"][:80],
               "state": r["state"], "markets": r["markets"]}
              for r in lg.build(lg.find_export())
              if rx.search(r["company"])]
        li.sort(key=lambda r: (r["state"] != "REPLIED", not r["markets"], r["name"]))
    except (ImportError, SystemExit, OSError) as e:
        li = [{"error": "LinkedIn export unreadable: %s" % e}]
    return {"crm_current": crm_now, "crm_alumni": crm_alumni, "linkedin": li}


def fmt_val(r):
    v = r.get("value")
    if v is None:
        return ""
    unit = r.get("unit") or ""
    per = (" " + r["period"]) if r.get("period") else ""
    return " **[%s %s%s]**" % (v, unit, per)


def render(firm, rows, rejects, net, today):
    by = {}
    for r in rows:
        by.setdefault(r.get("category", "other"), []).append(r)
    stale = sum(1 for r in rows if r["stale"])
    out = [
        "# %s: firm intel" % firm["name"],
        "",
        "Generated %s by `os/career/firm-intel/learn.py` from %d cited rows. Do not hand-edit:"
        " fix the corpus and rebuild." % (today, len(rows)),
        "",
        "%d rows are in a volatile category and older than %d days (**VERIFY**). Re-pull them"
        " the week of an interview. Rejected: %s." % (
            stale, firm["stale_days"], ", ".join("%s %d" % kv for kv in rejects.items() if kv[1]) or "none"),
        "",
    ]
    if firm.get("thesis"):
        out += ["## The read", "", firm["thesis"].strip(), ""]

    out += ["## Your way in", ""]
    if net["crm_current"]:
        out.append("CRM contacts currently at the firm:")
        out += ["- `%s`: %s (%s)" % (c["slug"], c["role"], c["status"]) for c in net["crm_current"]]
    else:
        out.append("No CRM contact is currently at the firm.")
    if net["crm_alumni"]:
        out += ["", "CRM contacts who mention the firm (alumni, incoming hires, adjacent):"]
        out += ["- `%s`: %s (%s). Matched on: \"...%s...\"" % (c["slug"], c["role"], c["status"], c["why"])
                for c in net["crm_alumni"]]
    out += ["", "LinkedIn 1st-degree at the firm (from the latest export):"]
    if not net["linkedin"]:
        out.append("- none")
    for c in net["linkedin"]:
        if "error" in c:
            out.append("- %s" % c["error"])
        else:
            out.append("- %s: %s, %s. %s%s" % (c["name"], c["company"], c["position"], c["state"],
                                              " (markets seat)" if c["markets"] else ""))
    out.append("")

    names = dict(SECTIONS)
    order = [k for k, _ in SECTIONS] + sorted(k for k in by if k not in names)
    for cat in order:
        if cat not in by:
            continue
        out += ["## %s" % names.get(cat, cat.title()), ""]
        for r in by[cat]:
            tags = []
            if r["stale"]:
                tags.append("VERIFY")
            if r.get("confidence") == "low":
                tags.append("low-confidence")
            tag = (" `%s`" % " ".join(tags)) if tags else ""
            out.append("- %s%s%s ([%s](%s), %s)" % (
                r["claim"].strip(), fmt_val(r), tag, r.get("source_type", "source"),
                r["source_url"], r.get("as_of") or "undated"))
            if r.get("interview_use"):
                out.append("  - *Use:* %s" % r["interview_use"].strip())
        out.append("")
    return "\n".join(out)


def build(slug, today=None):
    today = today or dt.date.today()
    firm_dir = os.path.join(HERE, "firms", slug)
    with open(os.path.join(firm_dir, "firm.json"), encoding="utf-8") as f:
        firm = json.load(f)
    rows, rejects = load_corpus(firm_dir)
    rows = score(rows, today, firm.get("stale_days", 120))
    net = network(firm["match"], firm.get("exclude_contacts", {}))
    cats = {}
    for r in rows:
        cats[r.get("category", "other")] = cats.get(r.get("category", "other"), 0) + 1
    facts = {"meta": {"firm": firm["name"], "built": str(today), "rows": len(rows),
                      "stale": sum(1 for r in rows if r["stale"]), "by_category": cats,
                      "rejects": rejects},
             "network": net, "facts": rows}
    with open(os.path.join(firm_dir, "facts.json"), "w", encoding="utf-8") as f:
        json.dump(facts, f, indent=1, ensure_ascii=False)
    with open(os.path.join(firm_dir, "DOSSIER.md"), "w", encoding="utf-8") as f:
        f.write(render(firm, rows, rejects, net, today))
    return facts["meta"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("firm", nargs="?")
    ap.add_argument("--all", action="store_true")
    a = ap.parse_args()
    slugs = ([os.path.basename(d) for d in glob.glob(os.path.join(HERE, "firms", "*"))]
             if a.all else [a.firm])
    if not slugs or slugs == [None]:
        ap.error("name a firm or pass --all")
    for s in slugs:
        m = build(s)
        print("%-8s %3d rows, %d VERIFY, rejects %s" % (s, m["rows"], m["stale"], m["rejects"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
