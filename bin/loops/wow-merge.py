#!/usr/bin/env python3
"""
WOW Brand engine — merge the per-vertical bmw pulls into the master leads.csv.

leads.csv is BOTH an input and the output -- see the carry-forward block in main().

Consolidates areas/internships/wow-brand/leads-*.csv -> leads.csv:
  - carry forward every prior lead this round did not re-source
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
    """phone-digits -> the WHOLE prior row. leads.csv is INPUT, not just output.

    Every field of a prior lead has to survive a rebuild, not just the slug and the
    work state: wow-nightly.ps1 excludes businesses already in leads.csv from
    re-sourcing, so a prior lead is guaranteed absent from this round's batches and
    a partial carry would silently truncate it (see the carry-forward block in main)."""
    prior = {}
    if os.path.exists(MASTER):
        with open(MASTER, encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                d = digits(row.get("phone"))
                if d:
                    prior[d] = row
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
    prior_rows = load_prior()
    prior = {d: (r.get("outreach_slug", "").strip(), r.get("work", "").strip())
             for d, r in prior_rows.items()}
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

    # CARRY FORWARD every prior lead this round did not re-source.
    #
    # This is not an optimization, it is the difference between a queue that
    # accumulates and one that cannot. wow-nightly.ps1 hands the bmw sourcing agent
    # an EXCLUSION LIST of businesses already in leads.csv -- correct, so it never
    # re-buys work -- which guarantees an already-sourced lead is ABSENT from this
    # round's leads-<vertical>.csv. Rebuilding leads.csv from the batches alone
    # therefore deleted the whole prior queue on every run: the master was pinned at
    # one night's yield forever (36 -> 38 across a night that sourced 38 fresh rows)
    # and every invite cruise had already drafted orphaned on disk -- 251 of them by
    # 2026-08-04, invisible to both the cockpit and the gate.
    #
    # It reported healthy the entire time, because the merge counter and the gate
    # both read the POST-merge file. Identical failure family to the wow-sales queue
    # truncation (wow-sales-merge.py, fixed 2026-08-02) -- that fix is this one.
    #
    # The generalizable rule: any loop that excludes already-done work from its
    # producer MUST treat its output file as an input to the merge.
    #
    # Carried rows are NOT re-filtered on owner/phone the way batch rows are: they
    # cleared that gate when they entered. A lead worked to `dead` is carried too --
    # dropping it would take it off the exclusion list and the agent would re-buy it
    # the very next night, forever.
    carried = 0
    for d, r in prior_rows.items():
        if d in by_phone:
            continue                          # this round re-sourced it; fresher data wins
        deduped.append(r)
        carried += 1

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
    net_new = sum(1 for r in out if digits(r["phone"]) not in prior_rows)
    by_v = {}
    for r in out:
        by_v[r["vertical"]] = by_v.get(r["vertical"], 0) + 1
    # net-new and carried are reported separately on purpose: a run that sources a
    # full batch and nets ~0 is the truncation signature, and a single total hides it.
    print(f"wow-merge: {len(out)} leads -> leads.csv "
          f"(net-new: {net_new}, carried: {carried}, packaged: {packaged}, "
          f"prior: {len(prior_rows)}) | " +
          ", ".join(f"{k}:{v}" for k, v in sorted(by_v.items())))
    return 0

if __name__ == "__main__":
    sys.exit(main())
