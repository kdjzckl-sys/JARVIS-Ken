# -*- coding: utf-8 -*-
"""PGIM externship revisits actioned 2026-09-22 + revisit dates rolled forward."""
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
R = pathlib.Path("areas/career/roles")

CREDIT = """- 2026-09-22 - **REVISIT DUE TODAY, ACTIONED - AND THE REQUISITION WAS RE-POSTED YESTERDAY.**
  Workday CXS record **HTTP 200**, `jobReqId R-124932`, `canApply: true`, `endDate: None`,
  `timeLeftToApply: None` - **no close date published, confirming `closes: rolling` first-party.**
  > ### `startDate` moved from 2026-08-31 to **2026-09-21**, and the board reads *"Posted Yesterday."*
  > Same requisition ID, new start date. **A re-post three weeks into a window usually means the
  > first round did not fill** - which is good news for a rolling application and is the single most
  > actionable fact on this file. It also means the role is fresher, not staler, than its 12-day
  > staleness reading suggested.
  **Eligibility unchanged and still his**; this is the *Sophomore Externship* track, not the
  *Internship Program* track that closes next week for the class of 2028 - see
  `roles/pgim-prudential-2027-internship-cohort.md`, where five sibling requisitions were killed
  today on a graduation window one year off his.
  `revisit: 2026-10-13`."""

RE = """- 2026-09-22 - **REVISIT DUE TODAY, ACTIONED. HELD.** Workday CXS record **HTTP 200**,
  `jobReqId R-124904`, `canApply: true`, `endDate: None`, `timeLeftToApply: None` - **no close date
  published, confirming `closes: rolling` first-party.** `startDate 2026-08-31`, board reads
  *"Posted 22 Days Ago"* - unchanged, and **not** re-posted, unlike its Credit sibling.
  **Eligibility unchanged.** A tenant-wide `searchText` probe for *"Externship"* returns **total = 2**:
  this seat and the Credit seat. **There is no third PGIM sophomore externship**, which closes the
  PGIM half of the `les-00008` pair-enumeration task.
  **And the probe found the real hazard:** five *"PGIM/Prudential: 2027 ... Internship Program"*
  requisitions, four posted in the last 48 hours, all stating **"graduating between December 2027 and
  May 2028"**. All five killed - `roles/pgim-prudential-2027-internship-cohort.md`.
  **One word in the title separates his track from theirs.**
  `revisit: 2026-10-13`."""

for slug, entry in (("pgim-credit-sophomore-externship-2027", CREDIT),
                    ("pgim-real-estate-sophomore-externship-2027", RE)):
    p = R / (slug + ".md")
    t = p.read_text(encoding="utf-8")
    t = t.replace("revisit: 2026-09-22", "revisit: 2026-10-13", 1)
    t = t.replace('revisit: "2026-09-22"', 'revisit: "2026-10-13"', 1)
    t = t.rstrip("\n") + "\n" + entry + "\n"
    p.write_text(t, encoding="utf-8")
    print("updated", slug)
