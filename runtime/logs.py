# -*- coding: utf-8 -*-
"""Append today's first-party verification log lines to the role files. Mechanical."""
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
R = pathlib.Path("areas/career/roles")

E = {
"quadrillion-labs-swe-intern-s2027": """- 2026-09-22 - **RE-VERIFIED FIRST-PARTY, HELD - and it was checked because the new undated surface
  flagged it.** `api.ashbyhq.com/posting-api/job-board/quadrillion-labs` returned **HTTP 200, 8 jobs**;
  posting ID `a4acc44c-31ce-41a0-ab44-2500487b4d05` resolves with **`isListed: true`**, title
  *"Software Engineering Intern (Summer 2027)"*, New York City. No close date published; unchanged.
  > **This is the board's top-scoring role at 91 and it had gone 16 days with nobody opening the file.**
  > That is the exact profile of Houlihan Lokey (87) and Optiver (80), both of which died unsurfaced in
  > the prior week. It is fine. It was fine by luck, not by process, and `bin/career/undated.py` is the
  > process.""",

"auctor-swe-intern": """- 2026-09-22 - **RE-VERIFIED, HELD.** Ashby board 200 / 12 jobs; ID
  `9d67c881-3ca7-4616-a059-e94c03e19607` **`isListed: true`**, *"Software Engineering Intern"*, New York.
  **22 days since the last touch** - joint-stalest row on the undated surface, and clean.""",

"junior-swe-intern-fall-2026": """- 2026-09-22 - **RE-VERIFIED, HELD.** Ashby board 200 / 21 jobs; ID
  `23ee686b-d305-4ac9-860d-16c99ddb4891` **`isListed: true`**, *"Software Engineering Intern - Fall 2026"*,
  New York City. 22 days stale before this check.""",

"simular-gtm-intern-growth-ops": """- 2026-09-22 - **RE-VERIFIED, HELD.** Ashby board 200 / 22 jobs; ID
  `0597dd82-d5e7-4d3d-b434-7396a81c91d4` **`isListed: true`**, *"GTM Intern, Growth Operations"*, Palo Alto.
  **Matched by ID, not by title, and that mattered:** the same board also lists a *"GTM Intern, Strategy &
  ..."* seat. Two near-identical intern titles on one board is precisely the shape of `les-00008`, where a
  lookalike requisition silently absorbs another's filing.""",

"revise-robotics-bd-intern": """- 2026-09-22 - **RE-VERIFIED, HELD.** Ashby board 200 / 2 jobs; ID
  `406e99a2-51df-4229-adb9-451755691e77` **`isListed: true`**,
  *"Business Development Intern - Summer/Fall 2026"*, New York City.""",

"garda-rates-trading-analyst-intern-s2027": """- 2026-09-22 - **RE-VERIFIED, HELD.** Greenhouse board API
  `boards-api.greenhouse.io/v1/boards/gardacp/jobs/4934006004` **HTTP 200**, title
  *"Trading Analyst Intern, Rates"*, `updated_at 2026-09-14`. Rolling, no close date. 19 days stale
  before this check.""",

"garda-credit-trading-analyst-intern-s2027": """- 2026-09-22 - **RE-VERIFIED, HELD.** Greenhouse
  `.../gardacp/jobs/6163540004` **HTTP 200**, *"Trading Analyst Intern, Credit"*, `updated_at 2026-09-14`.
  Rolling. 19 days stale before this check.""",

"verition-investment-internship-2027": """- 2026-09-22 - **FALSE ALARM, CAUGHT BY A CONTROL. HELD, and the
  source list is corrected so this is never re-litigated.**
  The first probe of `boards-api.greenhouse.io/v1/boards/veritionfundmanagement/jobs/5214825007` returned
  **`{"status":404,"error":"Job not found"}`** - the Optiver shape exactly. **It was wrong.**
  `verition.com/open-positions` embeds a Greenhouse board whose real token is **`veritiongroupllc`**, and on
  that board the **index returns HTTP 200 with 29 live jobs** and **jid 5214825007 resolves**:
  *"2027 Investment Internship (US)"*, `updated_at 2026-09-02`, seven US locations including New York and
  Norwalk.
  > **Four tokens were tried before the right one** - `verition`, `veritionfundmanagement`, `veritionfund`,
  > `verition-fund` - **and all four 404'd on the BOARD INDEX, not just on the job.** That is the tell. A 404
  > on a job under a token whose board index also 404s proves nothing whatsoever. **The control has to
  > return 200 before the failure means anything** - the same discipline that cleared Amex and condemned
  > Houlihan Lokey, applied to a board token rather than a requisition.
  **`source_urls` now carries the correct board token** so no future pass repeats the probe.""",

"t-rowe-price-equity-research-intern": """- 2026-09-22 - **RE-VERIFIED FIRST-PARTY WITH A THREE-WAY CONTROL, HELD.**
  `troweprice.gr8people.com/jobs/21665/...` **HTTP 200**, server-rendered JobPosting JSON-LD,
  `datePosted 2026-03-11`, `identifier 80630`, Baltimore MD. **Controls: `/jobs/99999/...` and
  `/jobs/21666/...` both 404; `/jobs/21664/...` returned 200** carrying a different live title. The endpoint
  discriminates, so the 200 is real.
  **Eligibility re-read verbatim and it still clears:** *"Full time student pursing a bachelor's degree with
  an expected graduation date of December 2027 - May/June 2029."* and *"Minimum GPA: 3.5 Overall"* - the 3.8
  on the shipped resume clears it. Also stated: *"Rising juniors will be eligible for return internship
  offers for the following summer pending strong performance."*
  **No close date is published anywhere on the page and there is no `validThrough` field** - so `closes: ""`
  is a first-party ABSENCE, not an omission. **22 days stale before this check; joint-stalest on the board,
  and the second-highest scorer among them.**""",

"sig-discovery-program": """- 2026-09-22 - **RE-VERIFIED LIVE VIA SIG'S OWN API, AND THE iCIMS 405 IS AN
  ARTIFACT (`les-00003`).** `careers-sig.icims.com` returns **HTTP 405 behind an AWS WAF human-verification
  page on EVERY path** - the target, a known-good sibling (11258) and the board index all returned
  **byte-identical 2,115-byte CAPTCHA responses**. That is a bot wall, not a closure, and it was not treated
  as one.
  **First-party confirmation came from SIG's own careers site instead:** `careers.sig.com/api/jobs`
  **HTTP 200, 263 records**; req **11259** present as *"Discovery Program: Capital Markets (On-site)"*,
  New York, `employment_type INTERN`, `searchable true`, `applyable true`, `posted_date 2026-08-06`,
  `jps_is_public true`, tagged `Discovery Program 2027` - and its own `apply_url` is exactly the iCIMS link
  already on file. **`source_urls` now carries the API**, because it is the surface that actually answers.
  **Eligibility verbatim:** *"This opportunity is open to students who are planning to graduate in the
  winter of 2028 or the spring of 2029."* He is spring 2029. Clears.
  > **The 2026-11-16 date stays OFF the `closes:` field, and this check is why.** The string *"Applications
  > will close November 16, 2026."* appears **three times in the entire 263-job payload - on reqs 11148,
  > 11150 and 11491 only.** 11259 states no close date, and neither do siblings 11191 and 11264.
  > **Copying a sibling's deadline onto this requisition would have been a fabricated date.** `revisit:
  > 2026-11-09` stands as a hedge and is labelled as one.""",

"emergent-ventures": """- 2026-09-22 - **RE-VERIFIED, HELD.** `mercatus.tfaforms.net/5099527` **HTTP 200**,
  title *"Emergent Ventures Grant Application"*, live POST form to the FormAssembly workflow processor with
  an enabled submit button. **Control: `mercatus.tfaforms.net/9999999` returned 404**, so the host
  discriminates. `mercatus.org/emergent-ventures` also 200 with an "Apply Now" CTA.
  **Eligibility verbatim:** *"To be eligible for an EV grant, all applicants must be 13 years of age or
  older."* and *"We encourage applications from all ages and all parts of the world."* **No class-year,
  enrolment or student-status requirement is stated anywhere** - which is the entire reason this scores 81
  for a sophomore.
  **No deadline is stated - and, recorded precisely, the page does not say "rolling" either.** `closes: ""`
  with nothing inferred in either direction. 22 days stale before this check.""",

"hof-capital-vc-investment-intern": """- 2026-09-22 - **RE-VERIFIED WITH TWO CONTROLS, HELD - and it pays,
  which was not previously on this file.** The Workstream posting returns **HTTP 200** with the embedded
  position object reading **`"status":"published"`, `"access":"public"`, and
  `"rate_of_pay":"$1000.00 - $6000.00 per month"`**; the full application form renders (resume upload,
  essay questions, academic history, submit).
  **Controls, in both directions:** the same URL with a corrupted digest key returns a 10,131-byte page
  reading *"This position is no longer available"* - so **the site HAS explicit closure copy and this
  posting is not showing it**; and the HOF careers index `workstream.us/j/b3ae1199/hof-capital` **HTTP 200
  lists this exact role** alongside "Venture Capital Analyst".
  **One honest caveat, unresolved:** the title says **Fall 2026** and it is 2026-09-22, so the term is
  already underway. **The page states no deadline and shows no closure state, so nothing is inferred** - but
  "published" is not the same as "still recruiting for this term". That is his risk to take on a rolling
  form. **Worth the fifteen minutes; not worth a queue slot.**
  *(A token scan found the strings "expired." and "position is closed" in the raw HTML. Both are inert
  entries in Workstream's i18n translation dictionary, not live page state. Recorded so a future pass does
  not rediscover them and mis-read them as a closure.)*""",

"kpmg-advisory-talent-program-2027": """- 2026-09-22 - **RE-VERIFIED, HELD, AND RE-LABELLED FOR WHAT IT
  ACTUALLY IS.** `kpmgcampus.avature.net/advisorytalentprogram` **HTTP 200** (control:
  `/thisdoesnotexist12345` -> **404**, so the host discriminates). The interest form is live and functional:
  School Email `@.edu`, Personal Email, School State, Current School, Major, Graduation Date, Submit.
  **KPMG's own words:** *"The 2026 Advisory Talent Program application is now closed."* ·
  *"The application closed on March 9, 2026."* · *"To be notified when the 2027 program application
  launches, please complete the form below."*
  > **Submitting this produces an email notification, not a candidacy.** That is already in the role title
  > and it is restated here so the 71 is never mistaken for an open application.
  **No 2027 open or close date is published**, so there is nothing to put in `closes:`.
  **One gap recorded rather than guessed:** the page says *"Please review the program qualifications to
  ensure you are eligible to apply"* - **and there is no link behind that sentence.** The page's only
  outbound hrefs are KPMG legal and privacy. Eligibility for the 2027 cycle is therefore **unstated**, which
  makes `eligible: unclear` correct rather than lazy.""",
}

for slug, entry in E.items():
    p = R / (slug + ".md")
    if not p.exists():
        print("MISSING", slug)
        continue
    t = p.read_text(encoding="utf-8").rstrip("\n")
    p.write_text(t + "\n" + entry + "\n", encoding="utf-8")
    print("logged", slug)
