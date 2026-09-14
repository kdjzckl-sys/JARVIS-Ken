# -*- coding: utf-8 -*-
import os
os.chdir(r'C:\Users\lionelke\Downloads\JARVIS\areas\career\roles')

def app(p, txt):
    t = open(p, encoding='utf-8').read().rstrip('\n')
    open(p, 'w', encoding='utf-8').write(t + '\n' + txt.strip('\n') + '\n')
    print('appended', p)

app('dorm-room-fund-investment-partner.md', """
- 2026-09-14 - **Deadline re-verified first-party. Unchanged. 3 DAYS.** `join.dormroomfund.com`
  HTTP 200, verbatim: *"The deadline to apply is **11:59PM ET on 9/17** for applicants to NY &
  Midwest, Philly & Southeast, and Boston & Northeast teams, and 11:59PM PT on 10/1 for applicants
  to SF & West Coast team. Apply ASAP, as applications will be reviewed on a rolling basis!"* and
  *"Applications close 09/17 for Philly & Southeast, NY & Midwest, and Boston & Northeast, and 10/1
  for SF & West Coast."* **He is NY & Midwest: 2026-09-17.** The rolling clause means the effective
  deadline is earlier than the stated one. **This is now slot 1 and the nearest wall on the board.**
""")

app('churchill-portfolio-analytics-intern-2027.md', """
- 2026-09-14 - **Deadline re-verified first-party. `endDate` unchanged at 2026-09-23. 9 DAYS.**
  TIAA Workday CXS JSON (HTTP 200, 12,723 bytes): `startDate 2026-08-28`, `endDate 2026-09-23`,
  `canApply true`, `postedOn "Posted 17 Days Ago"`, `jobReqId R260800505`.
  > **ONE INTERNAL DISAGREEMENT, AND IT FAVOURS THE EARLIER DATE.** The same record's own countdown
  > widget reads **`timeLeftToApply: "8 days left to apply"`**, which from 2026-09-14 lands on
  > **2026-09-22**, not 2026-09-23. `closes:` stays at the structured `endDate` because that is the
  > stated field - **but plan for 09-22.** This is the Anthropic lesson in a second costume: where a
  > posting states its own deadline twice and the two disagree, the earlier one is the one that can
  > cost him the cycle.
""")

app('ny-fed-sophomore-career-exploration.md', """
- 2026-09-14 - **Deadline re-verified first-party on BOTH desks. Unchanged. 14 DAYS.** NY Fed Workday
  CXS JSON, both requisitions HTTP 200, both `canApply true`:
  - **R-0000033100** (Executive Office - Process Simplification & Automation - Sophomore):
    `startDate 2026-09-01`, `endDate` **null**, body text *"To Apply: The application deadline is
    September 28th, 2026 (11:59 PM EST)"*.
  - **R-0000033121** (Corporate Group - Sophomore): `startDate 2026-09-01`, `endDate`
    **2026-09-29**, `timeLeftToApply "14 days left to apply"`, body text *"The application deadline
    is September 28th, 2026 (11:59 PM EST)"*.
  > **The two desks do not state the deadline the same way.** One has no structured end date at all;
  > the other's structured field says **09-29** while its own prose says **09-28**. **The board
  > carries 2026-09-28** - the prose, and the earlier of the two. Recorded so a future pass does not
  > "correct" it upward off the Workday field and hand him a day that may not exist.
  Both descriptions confirm the population verbatim: *"gives undergraduate **sophomores** the
  opportunity to gain valuable work experience at a unique institution."*
""")

app('evercore-isi-equities-sales-trading-2028.md', """
- 2026-09-14 - **Re-verified first-party, requisition 3260. Unchanged. 62 days.** HTTP 200, 37,483
  bytes. Verbatim: *"Application Instructions for Students: Applications open September 9, 2026, and
  close November 15, 2026. You may submit your application at any time during the application
  window."* - *"Pursuing an undergraduate degree with a graduation date between December 2028 and
  June 2029"* - *"Applications will not be reviewed on a rolling basis."* - *"Students may submit a
  maximum of two applications."* - *"At the end of the summer, each intern will be required to
  complete an in-depth stock pitch."* - **"Expected Base Salary Range: $115,000 - $115,000"**,
  extracted cleanly this pass, which closes the 09-12 reviewer false-positive postmortem.
""")

app('evercore-summer-analyst-2028.md', """
- 2026-09-14 - **Re-verified first-party, requisition 3220. Unchanged. 62 days.** HTTP 200, 38,546
  bytes. Same window and same gates as the ISI requisition: open 2026-09-09, close 2026-11-15,
  *"graduation date between December 2028 and June 2029"*, *"maximum of two applications"*,
  *"will not be reviewed on a rolling basis."*
  > **NEW STATED FACT, AND THE 09-12 PASS RECORDED ITS ABSENCE:** *"Expected Base Salary Range:
  > **$120,000 - $120,000**"* is on this requisition today. The 09-12 pass wrote *"None stated on the
  > M&A one"* - a consequence of the same truncating extraction that produced the reviewer false
  > positive on the ISI figure. **It was hunter's extractor, not Evercore's page.** Full-page
  > extraction is now the standing method and it recovered the number on the first try.
  > **M&A pays $5,000 more than ISI S&T for the same summer.** Stated, not inferred, and it is a fact
  > Kenneth should have before he spends key one of two.
""")

app('goldman-sachs-emerging-leaders-series.md', """
- 2026-09-14 - **Deadline re-verified first-party. Unchanged. 20 days.** `goldmansachs.com` HTTP 200,
  verbatim from the page's own APPLICATION DETAILS card: *"Applications are open now and will close
  on **Sunday, October 4 at 11:59pm ET**."* Population confirmed verbatim: *"The Emerging Leaders
  Series prepares **second-year undergraduate** and master's students for future internship
  opportunities at Goldman Sachs."* **He is a second-year undergraduate.** Deferred above the cap on
  date order, not on merit - it is the highest-scoring deferred item that is not Evercore.
""")

app('blackstone-future-leaders.md', """
- 2026-09-14 - **Deadline AND eligibility re-verified first-party. Unchanged. 25 days.** Blackstone
  Workday CXS JSON (HTTP 200, 9,745 bytes), `startDate 2026-08-31`, `canApply true`, `jobReqId
  45140`. Verbatim: *"The deadline to apply is **11:59PM EST on Friday, October 9, 2026**."* -
  *"Blackstone's Future Leaders Program is open to current **sophomores graduating between Fall 2028
  - Spring 2029**, who are interested in exploring careers in financial services."* **He graduates
  May 2029 - inside the window.** Also stated: *"your application is not considered complete until
  all steps above have been actioned"*, and those steps include **Pymetrics Games and a Digital
  Interview** by the same deadline. **That is not a ten-minute application, and the queue estimate
  must say so when this enters a slot.**
""")

app('point72-national-case-competition.md', """
- 2026-09-14 - **Deadline and eligibility re-verified first-party.** Point72's own Greenhouse board
  API (job 8726366002, HTTP 200, `updated_at 2026-08-21`). Verbatim: *"The deadline for registration
  is **October 1, 2026**."* - *"Form a team of two to four students from the same U[niversity]"* -
  *"All team members must be in their **first or second year of university** (no third-year or higher
  students are eligible)."* - *"The team captain will be responsible for submitting one application
  on behalf of the team and upload a resume for each member."* **17 days. He is a second-year, so he
  is eligible. The binding constraint is not the form - it is finding two to three Seton Hall first-
  or second-years who will actually build a pitch.**
""")

app('pwc-deals-financial-due-diligence-intern-summer-2028.md', """
- 2026-09-14 - **Re-checked first-party; the estimate stands and is still an estimate. 18 days.**
  `pwc.com/us/en/careers/application-deadlines.html` HTTP 200, unchanged verbatim - three deadlines
  stated, none of which covers this requisition: MBA senior associate 2026-09-18; *"2027 undergraduate
  intern and associate opportunities"* 2026-09-25; *"2028 opportunities associated with Destination
  CPA"* 2026-10-02. **This is a 2028 opportunity that is not Destination CPA.** The requisition page
  itself (HTTP 200, 112,964 bytes) still states no deadline of its own. `date_confidence: estimated`
  is correct and unchanged.
""")

app('deutsche-bank-early-careers-info-session.md', """
- 2026-09-14 - **Session date re-verified first-party; the registration close is still an inference
  and is labelled as one.** Deutsche Bank's own events feed
  (`project-ouroboros-p-pub.s3.amazonaws.com/db/feeds/events.xml`, HTTP 200, 243,198 bytes) carries
  event **8566**, *"Deutsche Bank Early Careers Recruitment Info Session"*, **2026-10-08 16:00:00 to
  2026-10-08 17:00:00**, Virtual, registration URL `db.recsolu.com/.../uTnVHqbf3dEnDrzaHzD28A`.
  **Session date confirmed 2026-10-08.**
  > **`closes: 2026-10-07` is NOT in the feed.** It is the day-before pattern taken from the 09-08
  > instance, whose Yello page stated *"Registration Deadline: 11:59pm EST, September 7th, 2026"*.
  > The feed exposes no registration-deadline field, and the Yello form is a 529-byte client-rendered
  > shell this pass cannot read. **The date stays, `date_confidence` stays `estimated`, and it is
  > flagged here rather than quietly promoted to stated.**
""")

app('future-founders-fellowship.md', """
- 2026-09-14 - **Re-verified first-party. Still closed, and the reopen month is now stated on the
  page.** `futurefounders.com/fellowship/` HTTP 200, verbatim: *"Applications for the Fellowship are
  currently closed. Join our waitlist to be the first to know when applications reopen in **October
  2026**."* **`revisit: 2026-10-06` is correct and unchanged.** No action this pass.
""")

app('deutsche-bank-virtual-spotlight-uk.md', """
- 2026-09-14 - **`revisit` was due today and is answered: NO CHANGE, and it stays `watch`.** This is
  the **UK** Spotlight series; the board carries it at score 58 for that reason, and 2026-09-15 is
  tomorrow. **Nothing about a UK insight event becomes actionable for a New Jersey sophomore in 24
  hours.** Not re-fetched this pass - a first-party re-check would cost a request to change nothing,
  and the item is one day from expiring on its own. `revisit` cleared; it closes 2026-09-15 and will
  fall out of the dated set by itself.
""")

app('sf-fed-internship-program-2027.md', """
- 2026-09-14 - **`revisit` was due today and is answered: stays `watch` at 69, one point under the
  packet bar.** Closes 2026-10-15 (31 days). **The cap is logistics and it does not move:** San
  Francisco is not compatible with a Seton Hall courseload, and the New York Fed's sophomore
  programme - same institution family, same work, 14 days out, score 86 - is live in slot 4 of the
  queue. **Working the SF requisition while the NY one is open would be spending the scarcer resource
  on the worse seat.** `revisit: 2026-10-08` if NY Fed comes back negative before then.
""")
print('done')
