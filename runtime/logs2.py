# -*- coding: utf-8 -*-
"""Queue-item deadline re-verification logs, 2026-09-22."""
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
R = pathlib.Path("areas/career/roles")

E = {
"churchill-portfolio-analytics-intern-2027": """- 2026-09-22 - **STILL SUBMITTABLE TODAY. The countdown reads `"12 hours left to apply"` and
  `canApply: true`.** Retrieved this morning from the TIAA Workday CXS record, the same field read on 09-19
  (*"3 days left"*) and 09-21 (*"1 day left"*). `endDate` is unchanged at **2026-09-23**.
  > ### The one-day offset is no longer a rule of thumb. It has a mechanism, and the mechanism is midnight.
  > The 09-21 pass adopted *"where Workday publishes both, the countdown is the deadline and `endDate` is
  > the ceiling"* from two same-direction observations on two tenants. **Today's reading explains why.**
  > A countdown of **12 hours** against an `endDate` of **2026-09-23** means the requisition expires
  > around **23:00-24:00 ET on 2026-09-22** - i.e. `endDate` is the MIDNIGHT BOUNDARY that opens 09-23,
  > so the last day on which a human can actually submit is the day before it.
  >
  > **That converts an empirical offset into a derivation**, and a derived rule survives a tenant that
  > publishes only `endDate`: read it as midnight-opening, and the operative last day is `endDate - 1`.
  > The board had been carrying this as a caution, then as a date. **It is now a reason.**
  **Third convergent reading, three separate days, on a control that decrements.** Nothing moved.
  **This is the eighth-day-of-life item and it is blocked on one click.** ~20 minutes, most of which is
  creating the TIAA Workday account.""",

"ny-fed-sophomore-career-exploration": """- 2026-09-22 - **RE-VERIFIED, HELD at 2026-09-28 - and one thing on this file needs saying out loud.**
  The Corporate Group requisition (`R-0000033121`) returns **`endDate: 2026-09-29`** with
  **`timeLeftToApply: "6 days left to apply"`**. On 09-21 the same field read *"7 days left."* Both resolve
  to **2026-09-28**, which is a fourth and fifth convergent reading and holds the date.
  > ### The requisition `apply_url` actually points at publishes NO deadline at all.
  > The Executive Office / Process Simplification & Automation seat (`R-0000033100`) - **the one with the
  > strongest edge fit on this file, and the one the apply link opens** - returns
  > **`endDate: None` and `timeLeftToApply: None`**, with `startDate 2026-09-01` and `canApply: true`.
  >
  > **So the 09-28 on this board is a SIBLING's date being applied to his requisition.** That is very
  > probably right - the twelve reqs are one cohort programme with one stated window - but it is an
  > inference, and this board has a standing rule against carrying an inferred date as a stated one.
  > **It is recorded as such rather than quietly corrected**, because the inference is almost certainly
  > correct and the alternative (blanking the date) would drop a live 86 out of the deadline sort entirely.
  > **Work to 09-28 and do not treat the extra day as real.**""",

"amex-sophomore-finance-nyc-2027": """- 2026-09-22 - **HELD, verified against the Oracle CXS record per the standing rule, NOT against the
  apply URL.** `ExternalPostedEndDate: 2026-10-01T03:55:00+00:00` - **byte-identical to the 09-21 reading**,
  `RequisitionId 300001695601551`, title unchanged, `PrimaryLocation "New York, NY, United States"`,
  **HTTP 200**. Stored UTC; lands **2026-09-30 11:55PM ET**. Do not "correct" it to 10-01.
  **Today's sweep flagged the eightfold apply URL as a 404 again, and it is again a non-event.** The 09-21
  pass proved with four controls that `aexp.eightfold.ai` 404s to every non-browser fetch including pages
  that unquestionably exist. **The drift line was confirmed and not re-litigated**, which is the whole point
  of having written it down.""",

"point72-national-case-competition": """- 2026-09-22 - **HELD. Re-verified first-party from Point72's own Greenhouse record**
  (`boards-api.greenhouse.io/v1/boards/point72/jobs/8726366002`, **HTTP 200**, `updated_at 2026-09-15`).
  Verbatim: *"The deadline for registration is **October 1, 2026**."*
  **Eligibility re-read, and it is doubly explicit:** *"All team members must be in their first or second
  year of university (no third-year or higher students are eligible)."* and *"Students graduating outside
  the December 2028-July 2030 eligibility window are not eligible."* He is a second-year graduating May
  2029. Clears both.
  **Also re-confirmed, and it is the part that actually costs time:** *"Teams must submit their presentation
  by **October 12, 2026**."* **Registration is the 10-01 deadline; the work is the 10-12 one**, and the real
  lead time on this item is recruiting two to four Seton Hall teammates, not filling in the form.""",

"goldman-sachs-emerging-leaders-series": """- 2026-09-22 - **HELD. Re-verified first-party on the Avature project page (HTTP 200, 16,837 bytes,
  2,771 characters of rendered text).** Verbatim: *"Applications are open now and will close on **Sunday,
  October 4 at 11:59pm ET**."*
  **Eligibility verbatim:** *"Undergraduate and master's students graduating between **December 2028 - June
  2029**"*, corroborated by the record's own `Event Audience Grad Year: 2028, 2029`. May 2029 sits inside it.
  **Track list re-confirmed and it still opens with *"FICC and Equities (Sales and Trading)"***, which is the
  compass. `Event Location - City: Virtual and potential in-person component`. `Venue Dress Code: Business
  Formal`.
  **Note on the fetch:** `goldmansachs.com/careers/...` returned **403 to WebFetch and a 14-byte body to a
  browser-UA curl** - a client-rendered shell. **Not treated as evidence of anything** (`les-00003`); the
  Avature project page is the first-party surface that renders, and it is what the date comes from.""",
}

for slug, entry in E.items():
    p = R / (slug + ".md")
    if not p.exists():
        print("MISSING", slug)
        continue
    t = p.read_text(encoding="utf-8").rstrip("\n")
    p.write_text(t + "\n" + entry + "\n", encoding="utf-8")
    print("logged", slug)
