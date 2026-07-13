#!/usr/bin/env python3
"""
WOW Brand engine — merge the per-vertical bmw pulls into the master leads.csv.

Consolidates areas/internships/wow-brand/leads-*.csv -> leads.csv:
  - dedupe by phone digits (keep the higher-confidence / first-seen row)
  - assign a stable outreach_slug (vertical + business, kebab, unique)
  - assign rank (high-confidence first, then by vertical)
  - status derived from filesystem truth: packaged if outreach/<slug>.md exists and is
    real (>=200 bytes), else sourced. The slug is carried from a prior leads.csv so
    re-runs never orphan a file cruise/spark already wrote.

Atomic, BOM-free UTF-8 write (Import-Csv + the PS gate read it; a BOM would corrupt
the first header field). Safe to re-run.

Usage:  python bin/loops/wow-merge.py
"""
import csv, os, re, sys, glob, tempfile

AREA = os.path.join(os.path.dirname(__file__), "..", "..", "areas", "internships", "wow-brand")
AREA = os.path.abspath(AREA)
MASTER = os.path.join(AREA, "leads.csv")

FIELDS = ["rank", "business", "owner", "title", "phone", "email", "ig_handle",
          "ig_followers", "city", "vertical", "hook", "confidence", "status",
          "work", "outreach_slug", "source"]

# work state (cockpit-owned, separate from the gate's pipeline `status`):
#   new | contacted | booked | dead
WORKLOG = os.path.join(os.path.dirname(__file__), "..", "..",
                       "areas", "internships", "wow-brand", "worklog.csv")
WORKLOG = os.path.abspath(WORKLOG)

def digits(s):
    return re.sub(r"[^0-9]", "", s or "")

def slugify(s):
    s = (s or "").lower()
    s = re.sub(r"&", " and ", s)
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:60] or "lead"

def load_prior():
    """phone-digits -> (slug, work) from an existing master, so re-runs keep the slug
    cruise/spark wrote a file against and don't reset the cockpit's call progress."""
    prior = {}
    if os.path.exists(MASTER):
        with open(MASTER, encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                d = digits(row.get("phone"))
                if d:
                    prior[d] = (row.get("outreach_slug", "").strip(),
                                row.get("work", "").strip())
    return prior

def load_worklog():
    """phone-digits -> latest work state from the append-only worklog. This is the
    durable source of truth for call progress — it survives a full leads.csv rebuild
    (same durability pattern as the Auctus lambo log)."""
    latest = {}
    if os.path.exists(WORKLOG):
        with open(WORKLOG, encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                d = digits(row.get("phone"))
                w = (row.get("work") or "").strip()
                if d and w:
                    latest[d] = w      # file is chronological; last write wins
    return latest

def packaged_on_disk(slug):
    """True if the drafted outreach file exists and is real (mirrors the gate's threshold)."""
    f = os.path.join(AREA, "outreach", slug + ".md")
    return os.path.exists(f) and os.path.getsize(f) >= 200

def conf_rank(c):
    return {"high": 0, "med": 1, "medium": 1, "low": 2}.get((c or "").strip().lower(), 3)

def main():
    prior = load_prior()
    worklog = load_worklog()
    clusters = sorted(glob.glob(os.path.join(AREA, "leads-*.csv")))
    if not clusters:
        print("wow-merge: no leads-*.csv cluster files found in", AREA)
        return 1

    rows = []
    for path in clusters:
        with open(path, encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                if not (row.get("owner") or "").strip():
                    continue
                if not digits(row.get("phone")):
                    continue
                rows.append(row)

    # dedupe by phone, keep higher confidence
    by_phone = {}
    for r in rows:
        d = digits(r["phone"])
        if d not in by_phone or conf_rank(r.get("confidence")) < conf_rank(by_phone[d].get("confidence")):
            by_phone[d] = r
    deduped = list(by_phone.values())

    # order: high-confidence first, then vertical, then business
    deduped.sort(key=lambda r: (conf_rank(r.get("confidence")),
                                r.get("vertical", ""), r.get("business", "")))

    used_slugs = set()
    out = []
    for i, r in enumerate(deduped, 1):
        d = digits(r["phone"])
        prior_slug, prior_work = prior.get(d, ("", ""))
        slug = prior_slug
        if not slug:
            base = slugify((r.get("vertical", "") + "-" + r.get("business", "")))
            slug = base
            n = 2
            while slug in used_slugs:
                slug = f"{base}-{n}"; n += 1
        used_slugs.add(slug)
        status = "packaged" if packaged_on_disk(slug) else "sourced"
        # work state: worklog (durable) wins, else prior master, else new
        work = worklog.get(d) or prior_work or "new"
        out.append({
            "rank": i,
            "business": r.get("business", ""),
            "owner": r.get("owner", ""),
            "title": r.get("title", ""),
            "phone": r.get("phone", ""),
            "email": r.get("email", ""),
            "ig_handle": r.get("ig_handle", ""),
            "ig_followers": r.get("ig_followers", ""),
            "city": r.get("city", ""),
            "vertical": r.get("vertical", ""),
            "hook": r.get("hook", ""),
            "confidence": r.get("confidence", ""),
            "status": status,
            "work": work,
            "outreach_slug": slug,
            "source": r.get("source", ""),
        })

    # atomic BOM-free write
    fd, tmp = tempfile.mkstemp(dir=AREA, suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(out)
    os.replace(tmp, MASTER)

    packaged = sum(1 for r in out if r["status"] == "packaged")
    by_v = {}
    for r in out:
        by_v[r["vertical"]] = by_v.get(r["vertical"], 0) + 1
    print(f"wow-merge: {len(out)} leads -> leads.csv (packaged carried: {packaged}) | " +
          ", ".join(f"{k}:{v}" for k, v in sorted(by_v.items())))
    return 0

if __name__ == "__main__":
    sys.exit(main())
