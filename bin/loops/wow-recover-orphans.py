#!/usr/bin/env python3
"""
WOW Brand engine -- one-time recovery of leads orphaned by the merge truncation.

Until 2026-08-04 wow-merge.py rebuilt leads.csv from the nightly's leads-*.csv
batches alone (see the carry-forward block in wow-merge.py). Because the nightly
excludes already-sourced businesses from the agent, every run silently deleted the
prior queue. The drafted invites survived on disk -- 289 of them, against a
leads.csv holding 38 rows -- but the CSV rows behind 251 of them were gone, so the
cockpit, the gate and the exclusion list could not see them.

The carry-forward fix stops the bleeding. It cannot recover what was already
dropped. This script does, from two sources, in order of trust:

  1. GIT HISTORY of leads.csv. Every committed revision is replayed oldest-first
     and unioned by phone digits. This is real prior output -- fully trusted.
  2. THE INVITE PACKETS THEMSELVES. Each outreach/<slug>.md opens with a
     pipe-delimited metadata line (business | owner | city | phone | contact |
     confidence) that cruise wrote from the sourced row. Parsed only for packets
     no revision of leads.csv accounts for.

It never invents a field. A packet that does not yield business + owner + a
10-digit phone is REPORTED AND SKIPPED, not guessed at -- a fabricated owner name
on a cold call is worse than a missing row. Recovered rows carry
`source=recovered-<origin>` so their provenance is never mistaken for fresh
sourcing.

Merges into leads.csv rather than replacing it; existing rows always win. Atomic,
BOM-free write (Import-Csv and the PS gate read this file; a BOM corrupts the
first header field). Idempotent -- safe to re-run.

    python bin/loops/wow-recover-orphans.py [--dry-run]
"""
import csv, io, os, re, subprocess, sys, tempfile

AREA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..",
                                    "areas", "internships", "wow-brand"))
MASTER = os.path.join(AREA, "leads.csv")
OUTREACH = os.path.join(AREA, "outreach")
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TRACKED = "areas/internships/wow-brand/leads.csv"

FIELDS = ["rank", "business", "owner", "title", "phone", "email", "ig_handle",
          "ig_followers", "city", "vertical", "hook", "confidence", "status",
          "work", "outreach_slug", "source"]

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
IG_RE = re.compile(r"@([A-Za-z0-9._]{2,30})")
FOLLOWERS_RE = re.compile(r"\(([\d,.]+\s*[KkMm]?)\s*(?:followers)?\)")
CONF_RE = re.compile(r"\b(high|med|medium|low)\b", re.I)
PHONE_RE = re.compile(r"(?:\+?1[\s.-]*)?\(?\d{3}\)?[\s.-]*\d{3}[\s.-]*\d{4}")
TITLE_RE = re.compile(r"\(([^)]{2,60})\)\s*$")


def digits(s):
    return re.sub(r"[^0-9]", "", s or "")


def read_text(path):
    """Packets were written by several agents over several weeks; a few carry
    cp1252 bytes (em-dashes) in an otherwise UTF-8 tree. Try strict UTF-8, then
    cp1252, so a recovered hook reads as prose instead of replacement chars."""
    raw = open(path, "rb").read()
    for enc in ("utf-8-sig", "cp1252"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace")


# ---------------------------------------------------------------- source 1: git

def from_git():
    """Union every committed revision of leads.csv, oldest first so the newest
    revision of a given phone wins."""
    revs = subprocess.run(["git", "log", "--format=%H", "--follow", "--", TRACKED],
                          cwd=REPO, capture_output=True).stdout.decode().split()
    union = {}
    for rev in reversed(revs):
        blob = subprocess.run(["git", "show", f"{rev}:{TRACKED}"],
                              cwd=REPO, capture_output=True)
        if blob.returncode != 0 or not blob.stdout.strip():
            continue
        for row in csv.DictReader(io.StringIO(blob.stdout.decode("utf-8-sig",
                                                                errors="replace"))):
            d = digits(row.get("phone"))
            if d and (row.get("business") or "").strip():
                union[d] = row
    return union, len(revs)


# ------------------------------------------------------------ source 2: packets

def meta_line(text):
    """The metadata line cruise wrote: the first line in the packet's head that is
    pipe-delimited AND carries a phone. Tolerates a markdown heading above it and
    both the bold-label (`**Owner:** X`) and bare (`X | Y | Z`) dialects."""
    for line in text.splitlines()[:10]:
        s = line.strip()
        if s.count("|") >= 3 and PHONE_RE.search(s):
            return s
    return None


def strip_label(cell):
    cell = cell.replace("**", "").strip()
    return re.sub(r"^(business|owner|city|phone|email|ig|confidence)\s*:\s*", "",
                  cell, flags=re.I).strip()


def parse_hook(text):
    """`**Hook:** ...` / `**The hook:** ...` inline, or a `## Hook` section."""
    m = re.search(r"\*\*(?:The )?hook:?\*\*\s*[:\-]?\s*(.+)", text, re.I)
    if m:
        return m.group(1).strip()
    m = re.search(r"^##\s*(?:The )?Hook\s*$\n+(.+?)(?=\n\s*\n|\n##)", text,
                  re.I | re.M | re.S)
    if m:
        return " ".join(m.group(1).split())
    return ""


def from_packets(known_phones, known_slugs):
    """Parse only packets that no revision of leads.csv accounts for."""
    recovered, skipped = {}, []
    if not os.path.isdir(OUTREACH):
        return recovered, skipped
    for fn in sorted(os.listdir(OUTREACH)):
        if not fn.endswith(".md"):
            continue
        slug = fn[:-3]
        if slug in known_slugs:
            continue
        path = os.path.join(OUTREACH, fn)
        if os.path.getsize(path) < 200:          # mirrors the gate's "real packet"
            skipped.append((slug, "stub packet (<200 bytes)"))
            continue
        text = read_text(path)
        line = meta_line(text)
        if not line:
            skipped.append((slug, "no pipe-delimited metadata line with a phone"))
            continue

        cells = [strip_label(c) for c in line.split("|")]
        cells = [c for c in cells if c]
        phone = next((PHONE_RE.search(c).group(0) for c in cells if PHONE_RE.search(c)), "")
        d = digits(phone)
        if len(d) == 11 and d.startswith("1"):
            d = d[1:]
        if len(d) != 10:
            skipped.append((slug, "no 10-digit phone"))
            continue
        if d in known_phones or d in recovered:
            continue                              # already accounted for

        business = cells[0] if cells else ""
        owner_cell = cells[1] if len(cells) > 1 else ""
        tm = TITLE_RE.search(owner_cell)
        title = tm.group(1).strip() if tm else ""
        owner = TITLE_RE.sub("", owner_cell).strip() if tm else owner_cell
        if not business or not owner:
            skipped.append((slug, "missing business or owner"))
            continue
        # An owner cell that is really a city/phone/contact cell means the line
        # was not the dialect we think it is -- refuse rather than write junk.
        if PHONE_RE.search(owner) or "@" in owner:
            skipped.append((slug, f"owner cell not a name: {owner[:40]!r}"))
            continue

        rest = " | ".join(cells[2:])
        em = EMAIL_RE.search(rest)
        ig = IG_RE.search(rest)
        fol = FOLLOWERS_RE.search(rest)
        cm = CONF_RE.search(rest)
        city = ""
        for c in cells[2:]:
            if re.search(r",\s*(NY|New York)\b", c, re.I) and not PHONE_RE.search(c):
                city = c
                break

        recovered[d] = {
            "business": business,
            "owner": owner,
            "title": title,
            "phone": phone,
            "email": em.group(0) if em else "",
            "ig_handle": "@" + ig.group(1) if ig else "",
            "ig_followers": fol.group(1) if fol else "",
            "city": city,
            "vertical": slug.split("-", 1)[0],
            "hook": parse_hook(text),
            # confidence is deliberately left blank when the packet does not state
            # it -- an invented "high" would promote a lead in the call order.
            "confidence": (cm.group(1).lower().replace("medium", "med") if cm else ""),
            "outreach_slug": slug,
            "source": "recovered-packet",
        }
    return recovered, skipped


# ------------------------------------------------------------------------ merge

def main():
    dry = "--dry-run" in sys.argv

    existing = {}
    if os.path.exists(MASTER):
        with open(MASTER, encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                d = digits(row.get("phone"))
                if d:
                    existing[d] = row
    print(f"leads.csv currently holds {len(existing)} leads")

    git_union, n_revs = from_git()
    print(f"git: replayed {n_revs} revisions of leads.csv -> {len(git_union)} unique leads")

    known_phones = set(existing) | set(git_union)
    known_slugs = {(r.get("outreach_slug") or "").strip()
                   for r in list(existing.values()) + list(git_union.values())}
    known_slugs.discard("")
    packet_rows, skipped = from_packets(known_phones, known_slugs)
    print(f"packets: recovered {len(packet_rows)} leads no revision accounted for, "
          f"{len(skipped)} skipped")

    out = {}
    for d, r in git_union.items():
        r = dict(r)
        if not (r.get("source") or "").startswith("recovered"):
            r["source"] = f"recovered-git ({r.get('source', '') or 'unknown'})".strip()
        out[d] = r
    out.update(packet_rows)
    out.update(existing)                      # the live file always wins

    rows = []
    for d, r in out.items():
        row = {k: (r.get(k) or "") for k in FIELDS}
        row["phone"] = r.get("phone") or d
        slug = (row["outreach_slug"] or "").strip()
        f = os.path.join(OUTREACH, slug + ".md")
        row["status"] = ("packaged" if slug and os.path.exists(f)
                         and os.path.getsize(f) >= 200 else "sourced")
        row["work"] = row["work"] or "new"
        rows.append(row)

    rank = {"high": 0, "med": 1, "medium": 1, "low": 2}
    rows.sort(key=lambda r: (rank.get(r["confidence"].strip().lower(), 3),
                             r["vertical"], r["business"]))
    for i, r in enumerate(rows, 1):
        r["rank"] = i

    added = len(rows) - len(existing)
    packaged = sum(1 for r in rows if r["status"] == "packaged")
    print("-" * 70)
    print(f"RESULT: {len(existing)} -> {len(rows)} leads (+{added}), {packaged} packaged")
    if skipped:
        print(f"\nSKIPPED (no row written, nothing guessed) -- {len(skipped)}:")
        for slug, why in skipped[:20]:
            print(f"  {slug:52s} {why}")
        if len(skipped) > 20:
            print(f"  ... and {len(skipped) - 20} more")

    if dry:
        print("\n[dry-run] leads.csv not written")
        return 0

    fd, tmp = tempfile.mkstemp(dir=AREA, suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    os.replace(tmp, MASTER)
    print(f"\nwrote {MASTER}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
