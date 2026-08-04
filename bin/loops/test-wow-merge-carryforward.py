#!/usr/bin/env python3
"""
Tests that the WOW podcast merge ACCUMULATES a queue instead of replacing it.
Run after any change to wow-merge.py:

    python bin/loops/test-wow-merge-carryforward.py

Why this test exists. wow-nightly.ps1 hands the bmw sourcing agent an exclusion
list of businesses already in leads.csv, so a lead that has already been sourced
is GUARANTEED to be missing from the next round's leads-<vertical>.csv. The merge
used to rebuild leads.csv from those batches alone, which meant every run silently
deleted everything the previous run produced -- the master was pinned at one
night's yield forever (36 -> 38 across a night that sourced 38 fresh rows) and the
drafted invites orphaned on disk (251 of them by 2026-08-04).

It looked healthy the whole time, because the merge counter and the gate both read
the POST-merge file. That failure is invisible in production, so it gets asserted
here. Everything runs against a synthetic data dir; the real leads.csv is never
touched.
"""
import csv, importlib.util, os, shutil, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

BATCH_COLS = ["business", "owner", "title", "phone", "email", "ig_handle",
              "ig_followers", "city", "vertical", "hook", "confidence", "source"]


def load_merge(area):
    """Fresh module instance pointed at a throwaway data dir."""
    spec = importlib.util.spec_from_file_location("wm", os.path.join(HERE, "wow-merge.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.AREA = area
    m.MASTER = os.path.join(area, "leads.csv")
    m.WORKLOG = os.path.join(area, "worklog.csv")
    return m


def batch_row(business, phone, vertical="services", **over):
    r = dict(business=business, owner="A. Owner", title="Owner", phone=phone,
             email="", ig_handle="", ig_followers="", city="Queens, NY",
             vertical=vertical, hook="h", confidence="high", source="test")
    r.update(over)
    return r


def write_batch(area, vertical, rows):
    with open(os.path.join(area, f"leads-{vertical}.csv"), "w",
              encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=BATCH_COLS)
        w.writeheader()
        w.writerows(rows)


def read_leads(area):
    with open(os.path.join(area, "leads.csv"), encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def run_round(area, batches):
    """Replace the leads-*.csv set (the nightly overwrites them) and merge."""
    for f in os.listdir(area):
        if f.startswith("leads-") and f.endswith(".csv"):
            os.remove(os.path.join(area, f))
    for vertical, rows in batches.items():
        write_batch(area, vertical, rows)
    m = load_merge(area)
    rc = m.main()
    assert rc == 0, f"merge returned {rc}"
    return read_leads(area)


def check(name, cond, detail=""):
    print(f"{name:58s} {'ok' if cond else '** FAIL **'}"
          f"{'  ' + detail if detail and not cond else ''}")
    return 0 if cond else 1


def main():
    area = tempfile.mkdtemp(prefix="wow-merge-test-")
    os.makedirs(os.path.join(area, "outreach"))
    fails = 0
    try:
        # --- Round 1: two leads sourced from scratch. ------------------------
        leads = run_round(area, {"services": [batch_row("Alpha Corp", "5551110001"),
                                              batch_row("Beta Corp", "5551110002")]})
        fails += check("round 1 produces both leads", len(leads) == 2, f"got {len(leads)}")

        # Alpha gets an invite drafted and a call logged -- real work, must survive.
        slug = next(r["outreach_slug"] for r in leads if r["business"] == "Alpha Corp")
        with open(os.path.join(area, "outreach", slug + ".md"), "w", encoding="utf-8") as f:
            f.write("x" * 500)
        with open(os.path.join(area, "worklog.csv"), "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["phone", "work"])
            w.writeheader()
            w.writerow({"phone": "5551110001", "work": "contacted"})

        # --- Round 2: THE REGRESSION. The nightly excludes both businesses ---
        # from sourcing because they are already in leads.csv, so the batch holds
        # only the new one. Nothing may be dropped.
        leads = run_round(area, {"retail": [batch_row("Gamma Corp", "5551110003",
                                                      vertical="retail")]})
        by = {r["business"]: r for r in leads}
        fails += check("round 2 CARRIES prior leads (the bug)", len(leads) == 3,
                       f"got {len(leads)}")
        fails += check("  Alpha survived", "Alpha Corp" in by)
        fails += check("  Beta survived", "Beta Corp" in by)
        fails += check("  Gamma added", "Gamma Corp" in by)
        if "Alpha Corp" in by:
            fails += check("  invite on disk keeps status=packaged",
                           by["Alpha Corp"]["status"] == "packaged",
                           by["Alpha Corp"]["status"])
            fails += check("  outreach_slug is stable (invite never orphans)",
                           by["Alpha Corp"]["outreach_slug"] == slug)
            fails += check("  worklog state survives the rebuild",
                           by["Alpha Corp"]["work"] == "contacted",
                           by["Alpha Corp"]["work"])
            fails += check("  carried row keeps every field, not just slug/work",
                           by["Alpha Corp"]["city"] == "Queens, NY"
                           and by["Alpha Corp"]["hook"] == "h"
                           and by["Alpha Corp"]["owner"] == "A. Owner")
        fails += check("  no duplicate phones",
                       len({r["phone"] for r in leads}) == len(leads))
        fails += check("  rank is contiguous 1..n",
                       [r["rank"] for r in leads] == [str(i) for i in range(1, len(leads) + 1)],
                       str([r["rank"] for r in leads]))

        # --- Round 3: a re-sourced lead takes the FRESH data, not a dupe. ----
        leads = run_round(area, {"services": [batch_row("Alpha Corp", "5551110001",
                                                        owner="B. NewOwner")]})
        by = {r["business"]: r for r in leads}
        fails += check("round 3 still 3 leads, no dupe on re-source",
                       len(leads) == 3, f"got {len(leads)}")
        fails += check("  re-sourced row wins over the carried copy",
                       by.get("Alpha Corp", {}).get("owner") == "B. NewOwner",
                       by.get("Alpha Corp", {}).get("owner", "?"))
        fails += check("  re-sourced row still keeps its slug and work state",
                       by.get("Alpha Corp", {}).get("outreach_slug") == slug
                       and by.get("Alpha Corp", {}).get("work") == "contacted")

        # --- Round 4: a lead worked to `dead` is still carried. --------------
        # Dropping it would take it off the nightly's exclusion list and the agent
        # would re-buy the same business every night, forever.
        with open(os.path.join(area, "worklog.csv"), "a", encoding="utf-8", newline="") as f:
            csv.DictWriter(f, fieldnames=["phone", "work"]).writerow(
                {"phone": "5551110002", "work": "dead"})
        leads = run_round(area, {"retail": [batch_row("Delta Corp", "5551110004",
                                                      vertical="retail")]})
        by = {r["business"]: r for r in leads}
        fails += check("round 4 carries a dead lead (stays on exclusion list)",
                       "Beta Corp" in by, str(sorted(by)))
        fails += check("  dead state preserved",
                       by.get("Beta Corp", {}).get("work") == "dead",
                       by.get("Beta Corp", {}).get("work", "?"))
        fails += check("  queue accumulated across 4 rounds", len(leads) == 4,
                       f"got {len(leads)}")

        # --- Round 5: an empty night must not wipe the queue. ----------------
        leads = run_round(area, {"services": []})
        fails += check("round 5 empty batch keeps the whole queue", len(leads) == 4,
                       f"got {len(leads)}")
    finally:
        shutil.rmtree(area, ignore_errors=True)

    print("-" * 78)
    print("ALL PASS" if fails == 0 else f"{fails} FAILURE(S)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
