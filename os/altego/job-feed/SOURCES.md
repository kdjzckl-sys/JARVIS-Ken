# Job feed v0: sources and run notes

Run: 2026-10-13, bugatti, for PRISM (dispatched by JARVIS after the 16:17 reboot). Deliverables: `postings-v0.json` (37 postings) and this file. Every posting was checked on 2026-10-13 between 16:55 and 18:35 ET.

## Task B: sourcing claims in `02 Features.md`, checked against primary sources

The notebook says: "Public APIs once people click: Greenhouse and Lever company job boards (no key), USAJobs, Adzuna," and "ground the archetype-to-field map in O*NET's RIASEC interest codes (public Dept. of Labor data)."

| # | Source | Endpoint | Auth | Rate limit | Commercial use in a consumer app | Attribution | Primary source read |
|---|---|---|---|---|---|---|---|
| 1 | Greenhouse Job Board API | `GET https://boards-api.greenhouse.io/v1/boards/{board_token}/jobs` and `.../jobs/{job_id}`. `content=true` adds the description; `pay_transparency=true` adds `pay_input_ranges` | None for GET: "Job Board data is publicly available, so authentication is not required for any GET endpoints." The POST application endpoint needs HTTP Basic auth with the employer's API key | NOT STATED in the docs. We made about 200 requests at 0.3 to 0.5 s spacing with no throttling | UNVERIFIED. The docs contain no terms of use. The data is public, but no license is granted | NOT STATED | https://docs.greenhouse.io/job-board.html (developers.greenhouse.io now 301s to it) |
| 2 | Lever Postings API | `GET https://api.lever.co/v0/postings/{SITE}?mode=json` and `.../postings/{SITE}/{POSTING-ID}` | GET: NOT STATED in the README, but our unauthenticated GETs returned data, so no key was needed in practice. POST apply needs a key issued by a Super Admin | GET: NOT STATED. POST: 429 above 2 application POSTs per second | UNVERIFIED. No license file in the repo. The only usage line is "all job postings in the `published` state are publicly viewable. These jobs may be scraped by third parties." | NOT STATED | https://github.com/lever/postings-api |
| 3 | Ashby public job posting API | `GET https://api.ashbyhq.com/posting-api/job-board/{JOB_BOARD_NAME}?includeCompensation=true` | NOT STATED in the docs. Unauthenticated GETs worked | NOT STATED | UNVERIFIED. The docs frame the API around the employer's own site: "If you host your own careers page, you can use this data to populate it." Third-party aggregation is not addressed | NOT STATED | https://developers.ashbyhq.com/docs/public-job-posting-api |
| 4 | USAJobs Search API | `GET https://data.usajobs.gov/api/Search` | Key required. Send `Host: data.usajobs.gov`, `User-Agent: <email used to request the key>` and `Authorization-Key: <key>`. You request a key on a form (name, email, phone, organization, intended use). A request without a key returned HTTP 403 on 2026-10-13 | Max 10,000 rows per query and 500 rows per page. No per-time-window limit is stated. Default scope is "Public" jobs, and "Status" jobs need a separate request | Allowed. The ToS says Public Data may be used "for lawful commercial or noncommercial purposes", with no prior OPM approval. OPM can suspend or revoke a key for ToS violations | Not required. OPM "encourages" naming USAJOBS as the source, linking to the announcement and showing the retrieval date | https://developer.usajobs.gov/api-reference/get-api-search, /guides/authentication, /guides/rate-limiting, /guides/terms-of-service, /apirequest/ |
| 5 | Adzuna API | `http://api.adzuna.com/v1/api/jobs/{country}/search/{page}?app_id=...&app_key=...` (the docs only show `gb`; whether `us` works is NOT STATED on the page) | app_id + app_key from registration | Defaults: 25 hits/min, 250/day, 1,000/week, 2,500/month ("We may vary these"). Higher limits by contacting Adzuna | Restricted. Permitted uses are "Publishing Adzuna ad listings", "Publishing Jobsworth salary estimates" and "Personal research". Other commercial use is allowed only in a 14-day trial, after which "a licence agreement may be required". On termination you must remove all Adzuna data | Required. Every listing must carry an "Adzuna" label of at least 116x23 px that links to Adzuna. Salary estimates need the Jobsworth icon and a link | https://developer.adzuna.com/docs/terms_of_service, https://developer.adzuna.com/docs/search |
| 6a | O*NET database (downloadable) | Files such as Interests (dictionary at /dictionary/30.0/excel/interests.html) | None | n/a | Allowed under CC BY 4.0. The license page states no commercial-use restriction | Required text: "This page includes information from the O*NET 31.0 Database by the U.S. Department of Labor ... Used under the CC BY 4.0 license. O*NET® is a trademark of USDOL/ETA." If you modify the data: "[Your name or company] has modified all or some of this information. USDOL/ETA has not approved, endorsed, or tested these modifications." Trademark rules: show ®, use "O*NET" only as an adjective | https://www.onetcenter.org/license_db.html |
| 6b | O*NET Web Services (API) | services.onetcenter.org. The base URL and version are NOT STATED on the landing page | Registration via a Sign Up form is required. The service is "provided free of charge provided that a URL or link to the O*NET Web Services site is displayed" | May be throttled or suspended above 5 requests/second or 50,000 requests/day | Needs permission for Alt. Ego: "Developers of paid or registration-required applications ... must obtain permission" (exception: the same data is also shown in a free, public area) | A prominent link near the data. The Center "will provide attribution icons and guidelines" | https://services.onetcenter.org/ and https://services.onetcenter.org/terms |

RIASEC interest profiles are CONFIRMED in the database. The Interests file holds "general occupational interest (RIASEC) high-point codes and numeric profile data for each O*NET-SOC occupation". It has two scales: OI (the level of each RIASEC interest) and IH (high-point codes 1-6 for R, I, A, S, E, C). The columns are O*NET-SOC Code, Title, Element ID, Element Name, Scale ID, Scale Name, Data Value, Date and Domain Source. Whether the Web Services API exposes interests is UNVERIFIED: the landing page says only "access to the entire O*NET Database".

### Where the notebook's claims are right, and where they are wrong or incomplete

1. **"Greenhouse and Lever company job boards (no key)": right for reading.** Wrong if read as a way to find jobs. Neither API searches across companies. Each reads one employer's board, and you need its token first. In this run, 51 of 109 token guesses returned 404. Some of those employers use another ATS, others use a different token. The real cost is curating a list of employer tokens. The commercial-use terms are UNVERIFIED for both.
2. **Ashby** isn't in the notebook. It should be: 6 of the 37 kept postings came from it, and it is the only one of the three that returns pay in structured form (`includeCompensation=true`). Third-party use is UNVERIFIED.
3. **"USAJobs" is usable but needs a key.** It is not keyless, which is how the line reads next to "(no key)". Commercial use is explicitly allowed. The fee isn't stated anywhere we read, so "free" is UNVERIFIED, although the form asks for no payment details. No USAJobs postings made v0, because we had no key and the website search needs a CSRF token.
4. **"Adzuna" conflicts with the feature spec.** The spec says every card "links to the employer's own posting". Adzuna's terms require an Adzuna-branded link on every listing, and the docs' example `redirect_url` points at an Adzuna domain (adzuna.co.uk/jobs/land/ad/...). Use beyond "publishing Adzuna ad listings" needs a licence after the 14-day trial. (inference) Adzuna aggregates third-party boards, so it would also bring in the staffing-agency and LinkedIn-style listings the v0 rules exclude. Pricing is UNVERIFIED.
5. **"O*NET RIASEC (public Dept. of Labor data)": right for the downloadable database, incomplete for the API.** The database is CC BY 4.0 with required attribution text. The Web Services API requires permission for registration-required apps, and Alt. Ego requires sign-in. The cheapest compliant path is to load the Interests file from the database and display the CC BY attribution.

## Task A run notes

### What was fetched
- **ATS board harvest:** 109 board-token probes (Greenhouse, Lever, Ashby). 58 boards returned 8,017 postings; 51 tokens returned 404. Filtered locally for US, entry-to-mid level, and NYC/NJ/remote first.
- **Program discovery:** the Path Forward US returnship directory (https://pathforward.org/returnships) marks only 6 programs "Apply now" nationwide. We also ran 11 Workday tenant searches for returnship/apprentice/return-to-work (Accenture, Capital One, Citi, CDK, Fidelity, J&J, Mastercard, PayPal, Prudential, Salesforce, Workday). Only CDK had a live US returnship posting. Amazon's jobs search returned 0 hits for "returnship", 171 for "apprenticeship" and 26 for "apprentice". The Microsoft and JPMorgan careers APIs had no live LEAP or ReEntry hit.
- **Individual verification:** 61 candidates were checked one by one. For the 45 ATS candidates we fetched the posting-API detail (open state, pay, full text) and then resolved the posting URL to confirm a 200 on a job-specific page, with no `error=true` redirect and no closed-posting text. For the 16 program candidates we fetched each employer page or API directly: Workday CXS `canApply` for CDK, the job pages for Amazon and Deloitte, and the deadlines page for TFA.
- **Language screen:** two regex passes over every kept posting's full text. Pass 1 caught experience ranges and grad-date windows. Pass 2 caught age-cohort words (millennial, Gen Z, young or younger, energetic, digital native, recent or new grad, early-career, junior, mature, seasoned).

### Kept: 37 of 61 checked. Target was about 40.

| Stage | Count | Notes |
|---|---|---|
| student | 12 | All Summer 2027, except Tower VC (part-time fall/winter, open now) |
| coming-back | 2 | CDK returnship, Deloitte Encore |
| changing-careers | 11 | 4 programs (Point72 Academy, Anthropic Fellows, Amazon Mechatronic Apprentice, TFA 2027 corps) and 7 jobs |
| first-job | 6 | Jobs |
| established | 6 | Jobs |

By brief bucket: internships 12/12, programs 6/8 (short by 2), jobs 19/20 (short by 1). By source: 26 Greenhouse, 6 Ashby, 1 Lever, 1 Workday, 3 employer careers pages (Amazon, Deloitte, TFA), 0 USAJobs. Pay is posted on 32 of 37. Deadlines are posted on 2: HRW Associate closes **2026-10-16**, so refresh before render, and TFA's next deadline is 2026-10-26. 7 of 37 are remote.

### Archetype coverage (every archetype has at least 3)

| Archetype | Postings | Thin spots |
|---|---|---|
| sovereign | 5 | |
| sage | 11 | |
| warrior | 6 | |
| creator | 5 | |
| magician | 13 | |
| lover | 10 | |
| explorer | 4 | Two of the four come from soft tags (Linear "startups", Coinbase user research "field-research") |
| rebel | 4 | All 4 are "activism", from 2 employers (HRW, ACLU). No "founding" or "disruption" posting survived; both founding roles were senior |
| caregiver | 6 | No hands-on care role survived. Maven Care Coach and Talkspace Care Coordinator were dropped. "health" now means ops/BD roles at health companies |
| hero | 7 | Only 2 postings are actually in "sports" (FanDuel, Peloton). The rest come from sales/competitive |
| innocent | 8 | |
| jester | 6 | |

### Dropped after individual checks: 24

| Reason | n | Postings |
|---|---|---|
| Experience range with an upper bound (rule: any "X-Y years" without "+" counts as a maximum cap) | 7 | Datadog GTM Strategy/Operations Associate (2-4), Substack Standards & Enforcement Specialist (2-4), Peloton Copywriter II (2-3), Stripe Comms Strategy & Operations Associate (3-5, also "early-career operator"), Datadog Content Optimization Specialist (3-5 / 1-2 / 2-5), Talkspace Care Coordinator (1-2), NYT Local Investigations Fellow (3 to 5) |
| Closed | 3 | Morgan Stanley Return to Work, every US city (closed 2026-10-09; Path Forward still shows "Apply now"); NYC Teaching Fellows ("Closed / Get Notified"); TechCongress Jan 2027 ("Applications ... are closed"; Jan 2028 opens "summer 2027", no date) |
| Age-coded language | 2 | Maven Clinic Care Coach (the posting cites "Fortune Best Workplaces for Millennials (2024)"); Ramp SDR, SMB ("a foundational sales role for early-career talent"). Ramp is a conservative call, not a clear violation; a lawyer could clear it |
| Graduation-date cap on a non-student role | 2 | Point72 Data Research Fellowship ("degree conferred in 2025 or 2026"); Amazon SDE Apprentice – Military Veterans (conferral "within the last 24 months" or Mar–Sep 2026) |
| Could not fetch | 2 | SeatGeek Client Success Manager (403 from curl and from WebFetch; the API showed it open); Lockheed Martin Chapter Next (eightfold, not fetchable) |
| Senior, not realistic for a career changer | 2 | Notion Brand Designer (10+ yrs); Tower Research Founding Engineer (6+ yrs, $175-250K) |
| Curation (verified open, cut for employer concentration or duplication) | 3 | Coinbase Policy Intern, Coinbase Accelerations Programs Intern, Brex Startup Partnerships Associate (same requirements and pay as the kept Venture Partnerships role) |
| Wrong fit for the program bucket | 2 | Palantir Neurodivergent Fellowship (a full-time hiring track keyed on neurodivergence, not career stage); Deloitte Encore Federal Accounting 370371 (requires an active Secret/TS clearance; its sibling 370373 was kept) |
| Not evaluated to completion | 1 | Brex Rotational Program (Salt Lake City, $58.7K-66K): new-grad shaped; not finished in this run |

The top reasons were experience caps (7), closed programs (3) and age-coded language (2).

### Judgment calls to review
- **Student internships keep their graduation windows**, e.g. Palantir "graduating in 2027" and Flow Traders "Class of 2028, preferred". These are eligibility rules for the student stage, not age signals. The same language on a non-student role was a drop.
- **The "X-Y years" rule is strict.** It removed 7 otherwise-good roles. If counsel says a range is not a cap, those 7 can come back, since every one was verified open.
- **Tower VC Intern's URL** (job-boards.greenhouse.io/...) redirects to `tower-research.com/open-positions/?gh_jid=7368106`. That is a listings page that opens the job from the query string, so it is borderline "generic careers page". It is kept because the Greenhouse API still returns the job. (inference) Greenhouse redirects closed jobs to the board with `error=true`; this run did not test that on a closed job.
- **HRT's posting page** returned 403 to curl but loaded live in WebFetch, and the Greenhouse API showed it open. Kept.
- **CDK is an evergreen talent pool.** Applicants join a returnship pool and are invited when a role opens. It is real and paid ($65K-85.5K, 16 weeks), but it is not a single seat.
- **Pay is null on 5 postings** (Notion x2, Stripe, Linear, TFA) because no figure appeared in the text we read. The Stripe role is in NY and Chicago, where posting pay is normally required, so a figure may sit in a field the API does not expose. Nothing was estimated.

### Process notes
- The resource gate held the batch verification from 17:41 to 18:08: C: was at 1.21-1.30 GB, below the 2 GB gate, for three checks. During that time, local screening and the Task B doc reads (single WebFetches, nothing written to disk) continued. Verification ran once C: reached 2.06 GB. In the end no verification step was skipped.
- Not done this run: Fidelity Summer 2027 internships (live on Workday as multi-location postings; locations and terms not evaluated); Swiss Re career-returnee roles (the page rendered no US postings); USAJobs postings (no key).
- Undocumented endpoints were used for discovery only: the Workday CXS `/wday/cxs/{tenant}/{site}/jobs` search and Amazon's `search.json`. Neither is a supported public API, so neither should go into the production refresh without review.
- The scratch harvest in %TEMP%/bugatti-jobfeed/raw was deleted after the build, per JARVIS's rule.

### Refresh implications for the weekly agent
1. Returnships are seasonal, and October is the wrong month. Morgan Stanley's US window was Sept 15 to Oct 9. Path Forward's national directory lists 6 recruiting programs, and one of them was already closed. Build the "Coming back" stage around evergreen pools (CDK) and rolling programs (Deloitte Encore), and (inference) expect most programs for the next cohort to open in winter or spring rather than now.
2. Aggregators lag. Path Forward still said "Apply now" for Morgan Stanley four days after it closed. Only the employer page counts as proof a posting is open.
3. Experience ranges are the main filter loss, at 7 of 24 drops. Get a ruling on whether "2-4 years" counts as an age signal before scaling the refresh, because it decides roughly a quarter of the inventory.
