#!/usr/bin/env python3
"""Emit INSERT ... ON CONFLICT SQL to seed wow_leads from the local pipeline.

  python bin/loops/wow-gen-seed-sql.py [vertical]   # vertical optional filter

Uses dollar-quoted string literals ($w$...$w$) so no escaping is needed. Upserts on
outreach_slug and updates every column EXCEPT work/note/id/created_at, so re-seeding is
idempotent and never clobbers cockpit call progress.
"""
import csv, os, sys, glob

AREA = os.path.join(os.path.dirname(__file__), "..", "..", "areas", "internships", "wow-brand")
AREA = os.path.abspath(AREA)
LEADS = os.path.join(AREA, "leads.csv")
TAG = "$w$"

COLS = ["business","owner","title","phone","email","ig_handle","ig_followers","city",
        "region","vertical","hook","confidence","status","outreach_slug","outreach_md","source"]

_ASCII = {"—":"-","–":"-","’":"'","‘":"'","“":'"',"”":'"',
          "…":"...","•":"-"," ":" ","é":"e","è":"e","ï":"i",
          "ñ":"n","ë":"e"}
def lit(v):
    v = "" if v is None else str(v)
    for k, r in _ASCII.items():
        v = v.replace(k, r)
    v = v.encode("ascii", "ignore").decode("ascii")   # guarantee pure ASCII
    if TAG in v:
        raise SystemExit("value contains the dollar-quote tag; pick another tag")
    return TAG + v + TAG

def main():
    args = sys.argv[1:]
    meta = "--meta" in args                 # metadata only (skip bulky outreach_md)
    want = next((a for a in args if not a.startswith("--")), None)
    cols = [c for c in COLS if not (meta and c == "outreach_md")]
    rows = list(csv.DictReader(open(LEADS, encoding="utf-8-sig")))
    out = []
    for r in rows:
        if want and r.get("vertical") != want:
            continue
        slug = r.get("outreach_slug","").strip()
        f = os.path.join(AREA, "outreach", slug + ".md")
        md = open(f, encoding="utf-8").read() if os.path.exists(f) else ""
        vals = {
            "business": r.get("business",""), "owner": r.get("owner",""), "title": r.get("title",""),
            "phone": r.get("phone",""), "email": r.get("email",""), "ig_handle": r.get("ig_handle",""),
            "ig_followers": r.get("ig_followers",""), "city": r.get("city",""), "region": "NY",
            "vertical": r.get("vertical",""), "hook": r.get("hook",""), "confidence": r.get("confidence",""),
            "status": r.get("status","sourced") or "sourced", "outreach_slug": slug,
            "outreach_md": md, "source": r.get("source",""),
        }
        rank = r.get("rank","").strip()
        vallist = [rank if rank else "null"] + [lit(vals[c]) for c in cols]
        out.append("(" + ", ".join(vallist) + ")")

    if not out:
        raise SystemExit("no rows")
    setclause = ", ".join(f"{c}=excluded.{c}" for c in (["rank"]+cols))
    sql = ("insert into public.wow_leads (rank, " + ", ".join(cols) + ")\nvalues\n"
           + ",\n".join(out)
           + f"\non conflict (outreach_slug) do update set {setclause};")
    sys.stdout.buffer.write(sql.encode("utf-8"))   # force UTF-8 regardless of OS locale

if __name__ == "__main__":
    main()
