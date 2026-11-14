---
area: career
owner: hunter
generated: "2026-11-13 ~21:45 ET (hunter daily). Same five, clock moved. Evercore x2 and SIG re-read first-party 11-13 21:35 ET; Dow Jones, Citi (Workday 521) and Standard Chartered (site maintenance) could not be re-read and carry their 11-12 reads."
method: packets extracted VERBATIM from the ## Packet section of each role file by the 2026-11-12 hunter pass. Order = close date. SIG 11259 carries an ESTIMATED close, labelled.
cap: 5
---
# Apply queue

**Five live items. Packets inline and complete. All five close by 11-16; Dow Jones closes at the end of 11-13. Ordered by close date.**
Kenneth submits every one of these himself. Nothing here has been or will be auto-submitted.

```queue-manifest
dow-jones-b2b-sales-intern-s2027
evercore-isi-equities-sales-trading-2028
evercore-isi-equity-research-2028
standard-chartered-insight-program
sig-discovery-program
```

---
# THE COUNTDOWN - 2026-11-13 (Friday, 21:45 ET)

Days are counted from **Friday 11-13**. Where a packet's own wording differs, this table wins. Re-read 11-13 21:35 ET: Evercore ISI x2 on Oleeo ("close November 15, 2026", HTTP 200) and SIG via careers.sig.com/api (siblings still "Applications will close November 16, 2026"). **Not re-readable at 11-13 21:35 ET:** every Workday tenant (Dow Jones, Citi and four others) returns HTTP 521 with Workday's maintenance page, and jobs.standardchartered.com serves "Site Maintenance" on every path. Those are platform outages, not closures, so their 11-12 first-party reads stand.

| # | Role | Close | Last safe evening | Days | Mode | Pay | Attach | Time |
|---|---|---|---|---|---|---|---|---|
| 1 | Dow Jones & Company - Summer 2027 Internship Program – B2B Sales Intern | 2026-11-13 (stated, rolling review) | Fri 11-13 by midnight ET, if Workday returns | **0** | hybrid | paid ($28.00/hr stated) | SALES | ~20 min |
| 2 | Evercore Group L.L.C. (Evercore ISI) - 2028 Equities: Sales & Trading Summer Intern Program - New York | 2026-11-15 (stated) | Sat 11-14 | **2** | in-person | paid (stated) | S&T | see packet |
| 3 | Evercore Group L.L.C. (Evercore ISI) - 2028 Equities: Equity Research Summer Intern Program - New York | 2026-11-15 (stated) | Sat 11-14 | **2** | in-person | paid ($115,000 base stated) | BUYSIDE-SELLSIDE | see packet |
| 4 | Standard Chartered Bank - Spring Insight Programme 2027 - US | 2026-11-15 (stated, "Posting End Date: 15/11/2026") | Sat 11-14 | **2** | in-person | unpaid insight (exempt) | S&T | ~15 min |
| 5 | Susquehanna International Group (SIG) - Discovery Program: Capital Markets (On-site) | 2026-11-16 (ESTIMATED: 11259 states none; siblings 11148 + 11491 state 11-16) | Sun 11-15 | **3** | on-site | insight | S&T | ~15 min |

**Friday 11-13, 21:45 ET.** Dow Jones closes at the end of 11-13, and its Workday is down for maintenance (HTTP 521 at 21:35 ET). If it comes back before midnight, req 55863 takes ~20 min with the packet below. If it doesn't, don't count on the rolling req still being up tomorrow; hunter will re-read it on the next pass. **Saturday is the real deadline for three items:** Evercore ISI S&T + ER (close Sun 11-15) and Standard Chartered (Posting End 15/11). Do SC first thing: if its req page still 404s once the site is back, it was pulled. **SIG** is Sunday, estimated.

**Resume changed 11-12. Read this before attaching anything.** Kenneth set every variant to "GPA: 3.9 / 4.0" this morning (bin/resume/content.py) and dropped "Expected May 2029" from the page. Forms that ask for the grad date still get May 2029. Only MASTER had been rebuilt. Hunter regenerated all seven base PDFs with `fit.py` at 14:23; each prints "GPA: 3.9 / 4.0", one page. Every open packet's GPA line now reads 3.9. **Attach the base variant named in the table.** These tailored PDFs still print 3.8, so don't attach them until they're regenerated: Lionel, Kenneth Resume - BBVA GTB.pdf; Lionel, Kenneth Resume - BUYSIDE-SELLSIDE (PE).pdf; Lionel, Kenneth Resume - CAPITAL MARKETS (BNP Paribas).pdf; Lionel, Kenneth Resume - DATA & AI (BBVA GTB).pdf; Lionel, Kenneth Resume - IB (Scotiabank).pdf; Lionel, Kenneth Resume - MARKETS (Bank of China).pdf; Lionel, Kenneth Resume - S&T (Evercore ISI).pdf; Lionel, Kenneth Resume - S&T (RBC Conduit).pdf; Lionel, Kenneth Resume - S&T (RBC GM 2028).pdf; Lionel, Kenneth Resume - S&T (Trillium).pdf; Lionel, Kenneth Resume - STRATEGY.pdf.

**Outside the cap, closes first: Citi Markets Sales & Trading Summer Analyst 2027** (score 46, class-year miss, packet drafted). Last read first-party 11-12: *"Anticipated Posting Close Date: Nov 13, 2026"*, canApply true. That date is 11-13, and Workday was in maintenance at 21:35 ET. Role file: `areas/career/roles/citi-markets-sales-trading-summer-analyst-2027.md`.

**Added 11-12, and the most important item on the board after these five: RBC Capital Markets, 2028 Capital Markets, Global Markets Sales & Trading Summer Analyst, New York (88).** Eligibility, verbatim: *"entering the final year upon completion of the program"*. That is Summer 2028, class of 2029: **his own flagship cycle, not a rehearsal**. "Application Deadline: 2027-01-01" (stated), $110,000 stated. The packet is drafted, ATS passed, and the reviewer ran. It takes slot 1 once these five close (all by 11-16). Built from the RBC packet he submitted on 11-02. Role file: `areas/career/roles/rbc-2028-capital-markets-global-markets-sales-trading-summer-analyst.md`.

**Deferred above the cap, dated, all packeted:** Traders at Berkeley Trading Competition (76, "Apply by December 6, 2026 at 11:59 PM PST", individual entry, in person at Berkeley Feb 27-28, 2027; reviewed). Thrive Capital Summer Fellowship (84, "Application Deadline December 11, 2026"). New York Life Business Strategy & Operations 2027 (70, "accepted through December 31st, 2026"; reviewer not yet run). RBC 2028 S&T (88, 2027-01-01). Fox Ad Sales (73, "General Application Deadline: Sunday, January 10, 2027").

**Undated, packeted 70+, placed behind the dated items:** packets built 11-12 for BBVA GTB Advisory Data & AI (82), BBVA Structured Trade Finance (70), Bridgewater Investment Associate Intern 2028 (78, ~45 min: transcript and test bands are his to supply), and Brownstone (70, rebuilt from scratch). BBVA states no limit on applications, and the 11-11 Global Markets submission doesn't block these. Both BBVA packets name the PDF to swap in on the Review page he left open on 11-11. The rest of the undated board is unchanged: Quadrillion 91, Graham 89, Loop Taxable 87, BNP Summit 83, Tudor 82, Lazard AM 82. **New 11-13, packeted, reviewer not yet run:** Ramp Risk Strategy Intern (78, NYC, "$8K per month", rolling, AI FOUNDER, ~20 min; role file `areas/career/roles/ramp-risk-strategy-intern.md`) and Robinhood Corporate Finance Intern (Summer 2027) (71, NYC, "$33 - $33 USD" hourly, rolling, FINANCE, ~15 min; the posting states no class year, but Robinhood's sibling Summer 2027 seats screen for 2028, and the form's outside-activity disclosure is yours to confirm; role file `areas/career/roles/robinhood-corporate-finance-intern-s2027.md`).

---

## 1. Dow Jones & Company - Summer 2027 Internship Program – B2B Sales Intern

**Closes 2026-11-13 (stated). Attach: SALES. Apply: https://dowjones.wd1.myworkdayjobs.com/Dow_Jones_Career/job/NYC---1211-Ave-of-the-Americas/Summer-2027-Internship-Program---B2B-Sales-Intern_Job_Req_55863**


### Availability line (Kenneth 2026-10-20 rule: every in-person packet states it)
The posting fixes the summer: *"You must be available to work full-time, in-office during this period"* (June 7 – August 13, 2027). Last line of the cover letter: *"I'm available full time and in office June 7 to August 13, 2027."*

**Dow Jones & Company — Summer 2027 Internship Program – B2B Sales Intern, New York (hybrid). Closes: November 13, 2026, "reviewed on a rolling basis."** Read first-party 2026-11-05 on Dow Jones's own Workday (`dowjones.wd1.myworkdayjobs.com`, CXS API HTTP 200). Pay: *"Base Pay Range: $28.00 - $28.00."*
**Time to submit: ~20 minutes.** That covers Workday account creation (his click, not automation), contact and education fields, the resume upload, and the cover letter saved as a PDF if the form takes one.

**Where to apply:** https://dowjones.wd1.myworkdayjobs.com/Dow_Jones_Career/job/NYC---1211-Ave-of-the-Americas/Summer-2027-Internship-Program---B2B-Sales-Intern_Job_Req_55863
**Pick one requisition.** Five identical-titled reqs went up on 2026-11-02. 55863 and 55864 read *"Business Area: Dow Jones - Risk Sales"*, and 55865, 55866 and 55867 read *"Business Area: Dow Jones - Risk"*. Apply to **55863** (Risk Sales). The posting doesn't say whether Dow Jones penalizes multiple applications, so don't file five.

**Form answers (profile.yml / the SALES PDF):** Kenneth · Lionel · lionelke@shu.edu · 917-703-1115 · Hoboken, NJ · https://linkedin.com/in/kenneth-lionel73 · Seton Hall University, Stillman School of Business · Bachelor of Science, Mathematical Finance · Expected graduation **May 2029** · GPA **3.9 / 4.0 (expected, as printed on the PDF)**, but type what your transcript says if the field asks for cumulative · Sponsorship now or future: **No** · How did you hear: Dow Jones careers site · EEO self-identification: **his to enter**.

### Resume bullets — all on the SALES PDF, in the read order a sales screener wants

- **Financial Services Representative – Life Insurance Pre-Licensing, Primerica** (Aug 2026 – Present). Generates his own appointment flow at **100+ outbound contacts per week** and runs **10–15 appointments per week**, while completing state life insurance pre-licensing.
- **Business Development Intern – Outbound, WOW Brand** (May – Aug 2026). Rebuilt guest acquisition from manual prospecting into a systematic sourcing process, growing the verified pool of NY small-business owners from **61 to 1,100+**. Built the process behind **1,100+** individually researched outreach packets (an invite email plus a call script for each), replacing the generic-template motion the team ran by hand.
- **Founder, Auctus Systems & Ops** (Jan 2026 – Present). Built the outbound engine end to end, producing **970+ verified NJ/NY targets** and advancing **210+** into active outreach. Owns every stage of the sale: positioning, pricing, cold email sequences and call scripts, discovery calls, and proposals. Has carried self-sourced leads through to proposal.
- **Investment Banking Intern – Deal Sourcing, Acquisition Network** (Oct 2025 – Mar 2026). Screened **300+** lower middle-market targets through CIMs, P&Ls and full financial statements, and advanced **100+** to the pre-LOI stage.

### Cover letter — paste, or save as PDF and upload (283 words; rebuilt 2026-11-11 to `os/career/cover-letters/PLAYBOOK.md`)

*Before you paste: the third paragraph says Dow Jones publishes the Wall Street Journal and Barron's, which is public fact. The posting never says what Risk Sales sells, so the letter doesn't claim to know. If you've looked at the Risk & Compliance product pages, one line about what you saw there would strengthen it.*

> Dear Dow Jones Recruiting Team,
>
> Most of my week is outbound: finding the right person, earning the first conversation, and following up until something moves. I'm a Mathematical Finance sophomore at Seton Hall, and I'm applying for the Summer 2027 B2B Sales internship on the Risk Sales team (req 55863).
>
> Since August I've worked as a financial services representative at Primerica, where I generate my own appointment flow at 100+ outbound contacts a week and run 10–15 appointments. This past summer, as a business development intern at WOW Brand, I rebuilt guest acquisition from manual prospecting into a sourcing process and grew the verified pool of New York small-business owners from 61 to 1,100+. Every record had a named owner, a direct line and a reason to call.
>
> I also founded Auctus Systems & Ops, an AI implementation consultancy, and built its outbound engine myself, with 970+ verified NJ/NY targets and 210+ in active outreach. I own every stage of the sale after that, from pricing to proposal. Running it alongside Primerica and my seat as Co-Vice President of the Hall Street Fund, I'm used to managing several projects without someone setting my week.
>
> Dow Jones would be a different sale from anything I've done. You publish the Wall Street Journal and Barron's, so the name is trusted before the call starts, and the job is turning that trust into a meeting. The posting puts interns right alongside your sales reps on live campaigns. That's what I want: to learn how a team selling to sophisticated buyers runs its pipeline, and to bring my own prospecting habits to it.
>
> I'm available full time and in office June 7 to August 13, 2027. Thank you for your time. I'm reachable at 917-703-1115 or lionelke@shu.edu.
>
> Kenneth Lionel

### Short-answer bank — for the form's free-text boxes and the first phone screen

**Why Dow Jones / why this internship?**
> Finding future opportunities is the part of this job I've practised most. I built a 970+ target pipeline from scratch for my own consultancy, and I generate my own appointment flow at Primerica. But Primerica sells to households, and my consultancy is a one-person sales team. I want to learn the B2B version of the sale inside an established sales organization, where campaigns are planned and the pipeline is reviewed by people who have run it for years.

**Tell us about a time you handled rejection / sold something hard.**
> At Primerica I make 100+ outbound contacts a week to run 10–15 appointments, so most of my week is people saying no or not picking up. When the ratio slips, I check the list before I touch the script. That habit comes from WOW Brand this summer, before Primerica: the team had been prospecting by hand with generic templates, and I built the process behind 1,100+ individually researched outreach packets, each an invite email plus a call script built on a sourced detail about that owner's business. Every call opens on something specific to that person, and I keep calling.

**The posting asks for "a high level of initiative and ability to work in a team." Give an example of each.**
> Initiative: I founded Auctus Systems & Ops and built its outbound engine myself, from sourcing 970+ verified NJ/NY targets to running discovery calls and writing proposals. I run it alongside a Primerica role and an officer seat at the student-managed fund, without a manager setting my week. Team: as Co-Vice President of the Hall Street Fund, Seton Hall's student-managed fund, I interview incoming analysts alongside the Presidents, and I run the fund's pitch process, general meetings, speaker events, office visits and networking nights.

**Previous relevant internship or part-time work** *(the posting's own requirement)*
> Business Development Intern – Outbound, WOW Brand (May – Aug 2026); Financial Services Representative, Primerica (Aug 2026 – present); Investment Banking Intern – Deal Sourcing, Acquisition Network (Oct 2025 – Mar 2026).

**Walk me through how you'd prospect a new account.** *(phone screen)*
> I start with the record rather than the pitch: a named decision-maker, a direct line, and one specific fact about their business. That rule is what took WOW Brand's pool from 61 to 1,100+ owners. Then comes one message built on that fact, plus a call script that opens with it. Then I count. At Primerica, 100+ contacts turn into 10–15 appointments a week, and that ratio tells me whether the list or the message is the problem.

### CV variant + ATS verdict
**Attach:** `Lionel, Kenneth Resume - SALES.pdf` from `C:\Users\lionelke\Downloads\resume-2026-08\` (`cv_variant: SALES`). Every bullet and number above is printed on that page.
**ATS 2026-11-05: exit 0, hard checks PASS** (SALES PDF vs the live 55863 text). Keyword coverage is 20.0% of the top 30 terms. That number is a report, not an instruction: add nothing that is not on the page.

### What's missing — you must supply
0. **Two gaps the reviewer found that only you can close.** (a) The posting asks for *"Competency with the Microsoft Suite (Excel, Word, and PowerPoint)"*, and the SALES PDF prints Excel only. If the form asks, answer from what you actually use. (b) It asks for *"motivated by results"* and *"sell to customers"*, and the page has no closed sale. Auctus stops at "through to proposal". If you have a real booked meeting or close you can name, it's the strongest line you could add to the rejection answer. If you don't, leave it out.
1. **The Workday account** (email and password). Creating it is your click, by rule.
2. **The requisition choice.** 55863 is recommended (Risk Sales). Don't file all five.
3. **Transcript GPA.** If the form asks for cumulative GPA, type what the transcript says. The PDF prints "GPA: 3.9 / 4.0".
4. **Any form question beyond the bank above.** The Workday application flow sits behind the account wall, so its questions were not read.
5. **The pay unit.** The posting prints "$28.00 - $28.00" with no unit beside it. Hourly is the likely reading, but it is unconfirmed.

---

## 2. Evercore Group L.L.C. (Evercore ISI) - 2028 Equities: Sales & Trading Summer Intern Program - New York

**Closes 2026-11-15 (stated). Attach: S&T. Apply: https://evercore.tal.net/vx/lang-en-GB/mobile-0/appcentre-1/brand-6/candidate/so/pm/1/pl/2/opp/3260-2028-Equities-Sales-Trading-Summer-Intern-Program-New-York/en-GB**


> **TAILORED RESUME (OUTCRY 2026-11-02, Kenneth: "apply to evercore tailor it to them"). Attach `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T (Evercore ISI).pdf`, not the generic S&T page.** It leads with WOW Brand ("Closed $3M+ in payment processing", Kenneth's own statement, 11-02), then Acquisition Network. The research block follows: Hall Street Fund, Point72, the Trading Floor sim, and the FOMC engine. Built by make_all.evercore_isi at 9.75pt. The words "sales" and "trading" are now on the page.

### Availability line (Kenneth 2026-10-20 rule: every in-person packet states it)
Paste as the last line of the cover letter or the "anything else" box. Summer seat: *"The summer is full time and in person; during the academic semester I can work hybrid or remote only."* In-semester seat: *"During the academic semester I can work hybrid or remote only."* Insight day or one-week program: skip it unless the form asks about availability.

> **v2 PASTE TEXT (OUTCRY re-review 2026-10-27). Use this one-liner and cover letter, not the 09-12 ones below.**
> The 09-12 text predates the resume's Fed-model and order-book-simulator entries (Sep 2026), so it leaves out the two
> strongest S&T lines on the page. It also leans on the Stillman Exchange column, which is **not on the S&T PDF** you
> attach (that variant drops it), so the letter claimed something the resume doesn't show. Every line below was checked
> against the text of `Lionel, Kenneth Resume - S&T.pdf` (09-22). The 09-12 short-answer bank still holds, except: leave
> out the "column every week" phrase there too.
>
> **One-liner:** Class of 2029, BS Mathematical Finance, 3.9 GPA. I build models, then test them against what the market
> actually priced: my Fed reaction-function model lost to the fed funds futures strip by 18.5 points, and I published
> that. What I have never done is say a view to someone who can trade against it.
>
> **Cover letter (~220 words):**
> I built a model of the Fed's reaction function that called direction on 84.6% of 233 meetings, walk-forward. Then I
> benchmarked it against the fed funds futures strip instead of a baseline it could beat, and the market priced moves
> 18.5 points better. I published the loss. That result is why I want a Sales and Trading seat: the useful question was
> never whether my view was clever, but whether it beat what was already priced.
>
> I am a Mathematical Finance sophomore at Seton Hall, 3.9 GPA, graduating May 2029. I also built a two-sided limit order
> book with a market-making seat and an execution seat, then calibrated it against 1.2 million messages of real Nasdaq
> data. The tape falsified five of my parameters before the corrected model passed 59 of 60 stylized-fact checks. As
> Co-Vice President of the Hall Street Fund I oversee the pitch process and authored the thesis behind our 200-share
> Merck position, so defending a view to people allowed to disagree is something I do every week.
>
> I have never traded, but I have sold: as a business development intern at WOW Brand from May to August 2026, I closed $3M+ in payment processing. What I can offer a desk is that, plus the habit of checking my work against the market and saying so when I lose.
>
> Evercore ISI sells the view itself. That is the standard I want to learn.
>
> *(Kept out on purpose: the Institutional Investor #1 ranking. The 09-12 letter quoted it from the posting; re-read it
> on the live page before you add it back.)*

**Score 90 - closes 2026-11-15 - time to submit ~35 min** (Oleeo account creation the
first time, then a short form; every long answer is written below).
**Reviewed 2026-09-12 - one cold-reviewer pass, revised once. This is the revised text; do not read
any earlier version.**

**Apply at:**
https://evercore.tal.net/vx/lang-en-GB/mobile-0/appcentre-1/brand-6/xf-99abffff1473/candidate/so/pm/1/pl/2/opp/3260-2028-Equities-Sales-Trading-Summer-Intern-Program-New-York/en-GB

**CV to attach: `Lionel, Kenneth Resume - S&T.pdf`** from `C:\Users\lionelke\Downloads\resume-2026-08\`.
**ATS: PASS (2026-09-12)** - hard checks all green, text layer 4,815 chars, name/email/phone/LinkedIn
all parse, section order intact. Keyword coverage reads 26.7%, and **the misses are the employer's
own name and page furniture** - `evercore`, `evercore isi`, `isi`, `trading york`, `applications`,
`submit`, `premier`. Nothing was added to the resume to chase them.

> **/!\ THE ONE GENUINE KEYWORD GAP, AND ITS FALLBACK.** The words **"sales" and "trading" appear
> nowhere on the FINANCE variant.** On a posting titled *Equities: Sales & Trading* that is a real
> parsing risk, not page furniture. **The mitigation is the cover letter - which only works if the
> form has a free-text field, and that is not visible without an account.**
>
> **If the form has no cover-letter field, do not submit blind and do not stuff the resume.** The
> plan B is the "Additional Information" or notes box most Oleeo forms carry: paste the letter's
> first paragraph there. If there is no box at all, that is a finding worth bringing back - the
> resume would then be carrying the whole application against a title it does not lexically match.

> **Base salary, verbatim from the LIVE 2028 requisition** (re-retrieved 2026-09-12, and note the
> provenance: the identical figure also appears on the closed 2027 requisition, so the two must not
> be confused): *"Expected Base Salary Range: $115,000 - $115,000."*

> **/!\ Evercore's Oleeo/tal.net portal requires an account. Hunter never creates one.** You register,
> you upload the PDF, you click submit.

#### The one-liner to lead with

> Class of 2029, BS Mathematical Finance, 3.9 GPA. I write the research and I run the room it gets
> presented in - Co-VP of Seton Hall's student-managed fund, covering healthcare.
> What I have never done is say a view to someone who can trade against it.

#### Tailored resume bullets - every line traces to `Lionel, Kenneth Resume - S&T.pdf`

- **Co-Vice President, Hall Street Fund** (Seton Hall's student-managed investment fund) - **oversee
  the fund's pitch process and set the agenda for general meetings; interview incoming analysts
  alongside the Presidents; run its external programming - speaker events, office visits and
  networking nights.** Produce healthcare-sector equity research and **pitch investment ideas to the
  investment committee**; authored the thesis behind a **200-share allocation to Merck & Co.**;
  develop sector views from company filings, sell-side estimates and macro data and **defend them
  against committee challenge.** *(The leadership half leads deliberately. The posting's stated
  qualification is "strong interpersonal skills and ability to articulate ideas" - this is the only
  evidence on the page for it, and the first draft of this packet cut it.)*
- **Point72 Equity Research Case Study (Oct 2025) - Li Auto Inc. (NASDAQ: LI)** - built a
  three-statement model, DCF and comparable company analysis; **owned the valuation build and the
  sensitivity case, stress-testing the price target against delivery volume and gross-margin
  assumptions** before the team committed to the rating.
- **Investment Banking Intern - Deal Sourcing, Acquisition Network** (Oct 2025-Mar 2026) - screened
  **300+** lower middle-market targets through CIMs, P&Ls and full financial statements, assessing
  business quality, earnings durability, customer concentration and acquisition fit; **advanced 100+
  to the pre-LOI stage.** *(The posting prefers "relevant internship experience." This is it.)*
- **Python and Excel**, on the technical skills line - used to build and run production systems on
  Postgres backends. *(Named deliberately and narrowly. The trading rotation covers **Cash,
  Electronic, Options and Program** - two of those four are systematic, and this is the only line on
  the page that reads on them. **He has never traded. Do not let this bullet imply he has.**)*
- **BS Mathematical Finance, Seton Hall University** (Stillman School of Business), **GPA: 3.9 / 4.0**,
  expected **May 2029.**

> **CUT from the first draft and staying cut: the High Finance Club Exxon/Pioneer bullet.** It is the
> strongest line he owns and it belongs on the **M&A** application, not this one - an M&A
> retrospective on a closed 2023 deal, pointed at a desk that trades cash, electronic, options and
> program, spends a slot it does not earn. It is still on the attached PDF, so nothing is hidden.

#### Cover letter / statement of interest - paste (rebuilt 2026-11-11 to `os/career/cover-letters/PLAYBOOK.md`)

> Dear Evercore ISI Recruiting Team,
>
> I've written a pitch and defended it to a committee that could vote it down, but I've never said a view out loud to someone who can trade against it in the next minute. I'm a Mathematical Finance sophomore at Seton Hall, 3.9 GPA, graduating May 2029, and that gap is why I'm applying for the 2028 Equities Sales & Trading program.
>
> As Co-Vice President of the Hall Street Fund, our student-managed fund, I cover healthcare and wrote the thesis behind our 200-share Merck position. I build those views from filings, sell-side estimates and macro data, then have to hold them when the committee pushes back. I also oversee the fund's pitch process and organize its speaker events, office visits and networking nights, so the half of this desk that is talking to people is the half I already do every week. On a four-person Point72 equity research case, I worked on the three-statement model, DCF and comps behind a Buy-rated pitch on Li Auto.
>
> To be straight about the gap: two real pitches, not dozens, and no trading experience. What I bring is the research half done carefully and a year of having to defend it in a room. That's also why I want to learn this at Evercore ISI rather than at a bank. Your product is the view itself, and your posting notes that Institutional Investor ranked the firm #1 in US equity research. I'd rather learn the selling where the research is the business, not an input to something else.
>
> The summer is full time and in person; during the academic semester I can work hybrid or remote only. Thank you for your time. I'd welcome the chance to talk about the Merck thesis and how I'd pitch it to a client today. I'm reachable at 917-703-1115 or lionelke@shu.edu.
>
> Kenneth Lionel

*(About 300 words. Point72 now uses the resume's own wording, "three-statement model, DCF and comps... in a four-person team", in place of the old "owned the valuation build", which no file backs. "Run the pitch process" is now "oversee", which matches the HSF officer scope. The II ranking is quoted from Evercore's own posting. Check every line against the tailored `S&T (Evercore ISI).pdf` named at the top of this packet before you paste.)*

#### Short-answer bank

**Why sales and trading rather than banking?**
> Because I have already seen what a slow feedback loop does to judgement. In the deal-sourcing seat
> I held I would screen a company and find out months later, or never, whether the read was any good.
> I want the version where the market marks you. And the specific thing I am short of is not analysis
> - it is having a view priced.

**Why Evercore ISI specifically?**
> Because independence is not a slogan here, it is the business model, and it changes what the
> research is for. At a bank, research sits next to things the bank is trying to sell. At ISI the
> view is the product - which is why Institutional Investor ranks it #1 on a weighted basis in US
> equity research and why I would rather learn the standard here. The narrower reason: healthcare is
> the sector I actually cover for our fund, and macro and policy is what I write on every week, and
> both of those are named coverage areas rather than things I am hoping map across.

**Sales or trading - which one, and commit.**
> Sales. The thing I can already evidence is holding a view and defending it to someone who is
> allowed to disagree - that is a fund committee twice a semester, and it is
> the sales job in miniature, and at WOW Brand this past summer I closed $3M+ in payment processing. Trading I would be starting from zero, and I would rather say that than
> claim a preference I cannot support. If the rotation shows me I am wrong about myself, that is a
> good outcome and cheap to find out.

**Walk me through your Merck thesis.** **YOURS - prepare it, do not improvise.**
> You wrote it; this board will not reconstruct it from a resume line. Before you submit, write the
> two-minute version: the thesis, the number that mattered, the main risk, and what would make you
> wrong. **Expect the follow-up "how big is the fund?"** - the 200-share figure is on your resume and
> invites it. Have the answer ready rather than discovering the question live.

**Pitch me a stock.** **YOURS, and it is the highest-value hour in this application.**
> This is the literal deliverable the internship ends with, so it is the question most likely to
> decide the interview. One name, one number you would want to see, one thing that would make you
> wrong. **Hunter will not invent an investment view you would have to defend.** Route it to
> `belfort` the moment this converts.

**What is a market view you hold right now?** **YOURS - and it has a shelf life.**
> Anything written here would be stale by the interview. Build it off the healthcare coverage you
> already pitch to the Hall Street Fund committee, because it is defensible that you actually follow it.
> Refresh it the week of any conversation.

**Why should we take a sophomore?**
> Because the objection to a sophomore is markets knowledge, and I would rather answer that than talk
> about work ethic. I do not have markets knowledge yet - I have a
> healthcare sector I cover properly, the BofA Global Markets S&T and Citi Markets Quantitative
> Analysis Forage programmes, which are exercises and not experience, and no tape time. What I do
> have is two full years of runway to fix that before a full-time seat, which is more than a junior
> applying to the same desk has.

**What do you read?** **YOURS - answer truthfully, do not perform it.**

#### Referral path

**None in CRM at Evercore or Evercore ISI** - 212 contact files re-grepped 2026-09-12. The three
files that mention the name do so incidentally and none is a path: `matthew-raskin.md` is Deutsche
Bank, `paul-duffy.md` lists Evercore only as a *prior* firm in a news article whose ordering the file
itself flags as imprecise, and `nayeem-azan.md` mentions it about a **different person.**

> **ONE GENUINE ADJACENT LEAD, HANDED TO EXTRO, NOT ACTIONED HERE.** `nayeem-azan.md` records
> **James Demchuk**, a Co-Chief Development Officer at Baruch's Investment Management Group, named on
> `baruchimg.com/about` with an **upcoming Evercore Restructuring internship.** One degree from a
> contact already in the CRM, a student rather than a gatekeeper, and a peer about to work there is a
> better read on the process than a cold MD note.
>
> **No outreach is drafted here - extro owns messages to humans, and its queue is saturated** (212
> contacts, 0 sends on record). **If extro works exactly one new name this month, this is the one.**

#### What's missing - you must supply

1. **The stock pitch and the Merck two-minute version.** Not submission blockers; they are the
   interview, and the internship's own final deliverable.
2. **An Evercore/Oleeo candidate account.** Hunter never creates accounts.
3. **Whether the form takes a cover letter** - and if not, where the letter goes. See the fallback
   box above; this is the one open risk in the packet.
4. **Your transcript**, if the portal asks.
5. **Two-application cap: settled 10-28.** Evercore M&A SA 2028 was killed 10-27 ("M&A is not a target
   for me"), so this application is your one Evercore slot and the second stays free. Nothing to decide
   before you submit. A submitted application still can't be withdrawn to free its slot.

---

## 3. Evercore Group L.L.C. (Evercore ISI) - 2028 Equities: Equity Research Summer Intern Program - New York

**Closes 2026-11-15 (None). Attach: BUYSIDE-SELLSIDE. Apply: https://evercore.tal.net/vx/lang-en-GB/mobile-0/appcentre-1/brand-6/candidate/so/pm/1/pl/2/opp/3262-2028-Equities-Equity-Research-Summer-Intern-Program-New-York/en-GB**


**Attach:** `Lionel, Kenneth Resume - BUYSIDE-SELLSIDE.pdf`. It leads with "Investment Experience": the Merck thesis, then Li Auto, so the research is the first thing an ER reader sees. The S&T (Evercore ISI) page leads with sales, which is right for the S&T application and wrong for this one.

### Cover letter / statement of interest (paste; rebuilt 2026-11-11 to `os/career/cover-letters/PLAYBOOK.md`)
> Dear Evercore ISI Recruiting Team,
>
> I cover healthcare for the Hall Street Fund, Seton Hall's student-managed investment fund, and I wrote the thesis behind its 200-share Merck & Co. position. I'm a Mathematical Finance sophomore at Seton Hall with a 3.9 GPA, graduating May 2029, and I'm applying for the 2028 Equity Research Summer Intern Program.
>
> I build my views from company filings, sell-side estimates and macro data, then defend them to an investment committee that can vote them down. On a four-person Point72 equity research case, I worked on the three-statement model, DCF and comps behind a Buy-rated pitch on Li Auto. As a deal-sourcing intern at Acquisition Network, I read CIMs, P&Ls and full financial statements on more than 300 lower middle-market companies, so reading a business from its statements is routine for me.
>
> I also hold my own work to the market. I built a model of the Federal Reserve's reaction function, benchmarked it against the fed funds futures strip, and published that the market beat it. A research view is only worth something if it says what consensus is missing, and I'd rather find out early when mine doesn't.
>
> Evercore ISI is where I want to learn that standard, because the research is the product, not an input to something else being sold. Your coverage includes healthcare, the sector I already follow, and the summer ends in a stock pitch, which is the work I want to be measured on.
>
> The summer is full time and in person; during the academic semester I can work hybrid or remote only. Thank you for your time. I'd welcome the chance to walk through the Merck thesis and what I'd change in it now. I'm reachable at 917-703-1115 or lionelke@shu.edu.
>
> Kenneth Lionel

*(About 285 words. Point72 uses the resume's "four-person team" wording, not the old "I built". Every figure is on the attached BUYSIDE-SELLSIDE page, which carries Hall Street Fund, Point72, the FOMC engine, Acquisition Network and the 3.8 per bullet_check 2026-11-02. You're applying to both Evercore programs. The two letters share the Merck story and argue different seats, which is fine, but don't paste the S&T letter here.)*

### Short-answer bank
**Why equity research?**
> Because the part of the fund work I'd do for free is the research: taking a company apart from its filings and deciding what the market has wrong. A summer assigned to one senior analyst and one sector is the fastest way to learn what that looks like when clients pay for it.

**Why Evercore ISI?**
> Independence. At ISI the research is the product, not an input to something else being sold, and ISI's coverage includes healthcare, the sector I already cover for our fund.

**Which sector?** Healthcare first: it's the sector you cover and the Merck thesis is real. If they ask for a second, say it only if you can defend it.

**Pitch me a stock.** **YOURS.** The internship ends in one, so prepare it before the interview, not at it. Route it to `belfort` the moment this converts.

### What's missing: you must supply
1. The Evercore account login (shared with the S&T application).
2. The final click. Remember the two-application rule: submitting this plus S&T uses both Evercore slots for this cycle.
3. Transcript, if the form asks.
- 2026-11-04 hunter-daily: seat-gate FAIL fixed. Location already reads New York, so seat set to nyc. No other change.
- 2026-11-05 08:20 hunter daily: GPA rebuilt 3.9 -> 3.8 (3 packet lines) to match every regenerated PDF ("GPA: 3.9 / 4.0", bin/resume/content.py line 17). packet -> drafted, resume_as_of 2026-11-04. cv_route claims clean for this file.
- 2026-11-05 08:30 hunter daily: Re-check: Oleeo "Quick Check Needed" (bot wall). 11-15 close carried from the last first-party read. closes 2026-11-15.
- 2026-11-05 08:40 hunter daily: packet field was empty on an open 85 role whose ## Packet section is complete in-file; set packet: drafted (GPA already rebuilt to 3.8).
- 2026-11-06 - Re-verified first-party (Oleeo page rendered): 'Applications open September 9, 2026, and close November 15, 2026'. 9 days.
- 2026-11-06 - GPA wording aligned to the PDF ('GPA: 3.9 / 4.0'): every packet '3.8' now reads 'expected'. No other text changed.
- 2026-11-08 hunter scan: re-verified first-party, tal.net opp 3262 rendered (no bot wall). Verbatim: 'Applications open September 9, 2026, and close November 15, 2026'; 'Pursuing an undergraduate degree with a graduation date between December 2028 and June 2029'; 'Minimum overall GPA of 3.5'; 'Expected Base Salary Range: $115,000 - $115,000'; 'Students may submit a maximum of two applications'. Deadline unchanged, eligible yes, gate pass. 7 days. Packet text untouched. Reminder: this is the second Evercore key; S&T (opp 3260) is the first.
- 2026-11-12 — 13:45 deadline re-verify: apply_url (tal.net opp 3262, https://evercore.tal.net/vx/lang-en-GB/mobile-0/appcentre-1/brand-6/candidate/so/pm/1/pl/2/opp/3262-2028-Equities-Equity-Research-Summer-Intern-Program-New-York/en-GB) HTTP 200, no redirect, rendered first try, no bot wall, Apply form present (opp/3262/apply). Verbatim: 'Applications open September 9, 2026, and close November 15, 2026'; 'graduation date between December 2028 and June 2029'; 'Minimum overall GPA of 3.5'. Close unchanged.

---

## 4. Standard Chartered Bank - Spring Insight Programme 2027 - US

**Closes 2026-11-15 (stated). Attach: S&T. Apply: https://jobs.standardchartered.com/job/Spring-Insight-Programme-2027-US/63952-en_GB**


### Availability line (Kenneth 2026-10-20 rule: every in-person packet states it)
Paste as the last line of the cover letter or the "anything else" box. Summer seat: *"The summer is full time and in person; during the academic semester I can work hybrid or remote only."* In-semester seat: *"During the academic semester I can work hybrid or remote only."* Insight day or one-week program: skip it unless the form asks about availability.

### Header
**Standard Chartered Bank · Spring Insight Programme 2027 - US (req 63952) · closes 2026-11-15 (Posting End Date 15/11/2026) · in person at the New York headquarters, February 1-3, 2027.**
Stated unpaid ("an unpaid educational workshop"). Insight programs are exempt from the paid rule (Kenneth, 10-16).
**Time to submit: ~15 min.** Create the candidate account, upload the S&T PDF and paste from below. If you're selected, an online assessment follows.

> **Track: Markets only.** This is a Corporate & Investment Banking program. Markets is one of four exposure teams (Markets, Global Banking, Coverage Banking, Transaction Banking), not a separate application. Under the 2026-10-11 S&T-only rule, every answer below is written for Markets. If the form asks for a business area or a preference, choose **Markets**.

### Where to apply
https://jobs.standardchartered.com/job/Spring-Insight-Programme-2027-US/63952-en_GB, then "Apply now". The req's only location is **New York, USA**, so there is no office to select.

### CV variant + ATS result
`C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf`. ATS 2026-10-16: **hard checks pass**. The text layer, name, email, phone and LinkedIn all read, the contact block reads first, and the sections are intact. Keyword coverage is 23%, but the misses are page chrome (cookie banner, language menu) and program words like "CIB" and "commercial awareness". Nothing to add.

> **Hunter has not read the application form.** Hunter does not open application portals. The answers below cover what insight-program forms usually ask. Paste the ones this form actually asks and skip the rest.

### Tailored resume bullets: for any free-text "experience" box (all four are on the attached page)
- Built an ordered-logit model of Federal Reserve policy decisions, fitted on 36 years of decisions and scored walk-forward across 233 scheduled meetings: 84.6% directional accuracy against a 68.7% always-hold baseline. Benchmarked it against the fed funds futures strip and published the loss.
- Built a two-sided limit order book simulator in TypeScript, calibrated against 1.2 million messages of NASDAQ order-book data. The real tape falsified 5 parameters, and the corrected model passes 59 of 60 stylized-fact checks across six names.
- Investment Banking Intern (Deal Sourcing), Acquisition Network: screened 300+ lower middle-market targets and advanced 100+ to the pre-LOI stage.
- Co-Vice President, Hall Street Fund (student-managed investment fund): oversee the pitch process and interview incoming analysts. Authored the healthcare thesis behind the fund's 200-share Merck & Co. allocation.

### Statement: "Why are you interested in this program?" / "Why Standard Chartered?" (~150 words)
I want to see how a Markets desk prices what I have only been able to model from the outside. This fall I built a model of Federal Reserve decisions from 36 years of FOMC history, then benchmarked it against the fed funds futures strip instead of a baseline it could beat. The strip won, and I published the loss. What the market knew that my model didn't is the question I want to take onto a floor.

Standard Chartered makes that question harder in the way I want. My model sees one central bank and one currency. A bank financing trade and capital flows across more than 50 markets has to price how a single Fed decision reaches every currency and rate its clients carry. I want to see how Markets prices that risk for clients whose trade runs through the rest of CIB.

### Short-answer bank
**Which area of CIB interests you most?** Markets. Both of my independent projects are markets questions: how the Fed sets rates, and how an order book behaves. *(If the form makes you rank all four, put Markets first. The rest is ordering only: under the S&T-only rule nothing else is applied for.)*

**Why Standard Chartered? (≤100 words)** Everything I have built so far is US-only: a Fed model and a NASDAQ order book. Standard Chartered's clients move trade and capital across more than 50 markets, so the rates and currency questions I have only asked about one economy are everyday questions there. The program also puts Markets next to Transaction Banking, the side of the bank that sees those trade flows, and I want to understand that link before the 2028 summer cycle.

**Tell us about a time you were wrong, or had to adapt (≤150 words).** I built a two-sided limit order book simulator in TypeScript, then tested it against 1.2 million messages of real NASDAQ order-book data. The real tape falsified five of my parameters and exposed a mechanism the model was missing. I corrected each one against the data, and the corrected model passes 59 of 60 stylized-fact checks across six names. The habit I kept is to test against the hardest comparison available. My Fed model is benchmarked against the futures strip for the same reason, and I published that it lost.

**Tell us about working in a team / communicating (≤150 words).** In October 2025 I worked in a four-person team on a Point72 equity research case study on Li Auto. Between us we built a three-statement model, a DCF and a comparable company analysis, and delivered a Buy-rated pitch with a sensitivity and an explicit risk/reward case. At the Hall Street Fund, Seton Hall's student-managed investment fund, I now sit on the other side. As Co-Vice President I oversee the pitch process, interview incoming analysts alongside the Presidents, and run the fund's speaker events, office visits and networking nights. My own sector views, including the thesis behind the fund's 200-share Merck & Co. allocation, get defended against committee challenge before the fund acts.

**Describe a market or economic topic you have been following (≤100 words).** What a rules-based model of the Fed can and cannot see. I fitted one to 36 years of FOMC decisions. Scored walk-forward across 233 meetings, it gets 84.6% of directional calls right, against 68.7% for always predicting a hold. The fed funds futures strip still beats it by 18.5 points at equal false-alarm cost. I don't yet know what the market is pricing that the model misses. That is the first thing I would ask a rates trader.

**Expected graduation:** May 2029. **Major:** BS Mathematical Finance, Stillman School of Business, Seton Hall University. **Expected GPA:** 3.9 / 4.0.

**How did you hear about the program?** Answer this one yourself, honestly. Hunter can't know it.

**Anything else you'd like us to know? (only if asked)** I founded Auctus Systems & Ops, an AI implementation consultancy, and have shipped eight working systems for it, including deal origination and distress scoring.

### Referral path
None in the CRM. A grep of `areas/network/contacts/` and `areas/network/alumni/` for "Standard Chartered" returned 0 matches. Extro is not asked to draft anything.

### What's missing: Kenneth must supply
- **Human-only:** the candidate account, "how did you hear", the EEO fields and work authorization (`profile.yml`: authorized Yes, sponsorship No). Then click submit.
- **Before you submit:** February 1-3, 2027 is a Monday to Wednesday in the spring semester. Confirm you can miss three days of classes.
- **Travel reimbursement** is "for students outside of the immediate New York area". Claim it only if that's true for you.
- **If invited:** the online assessment. Hunter doesn't know its format. Note it in this file when it arrives.
- **Possibly requested:** an unofficial transcript.

---

## 5. Susquehanna International Group (SIG) - Discovery Program: Capital Markets (On-site)

**Closes 2026-11-16 (estimated). Attach: S&T. Apply: https://careers-sig.icims.com/jobs/11259/login**


### Availability line (Kenneth 2026-10-20 rule: every in-person packet states it)
Paste as the last line of the cover letter or the "anything else" box. Summer seat: *"The summer is full time and in person; during the academic semester I can work hybrid or remote only."* In-semester seat: *"During the academic semester I can work hybrid or remote only."* Insight day or one-week program: skip it unless the form asks about availability.

**Susquehanna International Group — Discovery Program: Capital Markets (On-site), New York (req 11259).
Closes: undated.** Re-verified live 2026-10-14 (API HTTP 200, `applyable true`); text first read in full 2026-10-01 first-party (`careers.sig.com/api/jobs`, HTTP 200; public page HTTP 200): the requisition states no application deadline. JSON-LD `validThrough` 2027-08-06 is an ATS expiry, not a close. Siblings 11148, 11150 and 11491 state *"Applications will close November 16, 2026"* — that date is not this requisition's, but it is the working bar. Programme: Spring 2027, New York — panels, meet and greets, and interactive gaming sessions with the Sell Side Research, Derivatives Sales and ETF Sales teams. Duration not stated.
**Time to submit: ~15 minutes** — iCIMS account creation (his click, not automation), contact and education fields, resume upload. The posting's only stated requirement: *"Please submit your resume in order to be considered for the program."* Add ~10 minutes if the form has a free-text field and he pastes from the bank below.

**Where to apply:** https://careers-sig.icims.com/jobs/11259/login (the posting's own `apply_url`; public page https://careers.sig.com/jobs/11259?lang=en-us → Apply). The iCIMS host sits behind an AWS WAF human-verification wall plus an account wall, so the form fields were not read. Anything the live form asks beyond the answers below is answered at the keyboard.

**Eligibility, verbatim, re-read 2026-10-01:** *"This opportunity is open to students who are planning to graduate in the winter of 2028 or the spring of 2029."* He graduates May 2029. Clears. Field list: *"Finance Economics Math/Applied Math Statistics Computer Science Engineering"* — Mathematical Finance sits inside it.

**Form answers (from `profile.yml`):** Kenneth · Lionel · lionelke@shu.edu · 917-703-1115 · Hoboken, NJ, United States · https://linkedin.com/in/kenneth-lionel73 · Seton Hall University, Stillman School of Business · Bachelor of Science, Mathematical Finance · GPA 3.9 / 4.0 · Expected graduation **May 2029** · Authorized to work in the US: **Yes** · Sponsorship now or future: **No** · EEO self-identification, date of birth: **his to enter** (`kenneth_only`).

### Resume bullets — already on the S&T PDF, listed so he can see what the reader sees

- Screened 300+ lower middle-market targets through CIMs, P&Ls, and full financial statements; advanced 100+ opportunities to the pre-LOI stage. *(Acquisition Network, Investment Banking Intern — Deal Sourcing)*
- Produce healthcare-sector equity research and pitch investment ideas to the investment committee; authored the thesis behind a 200-share allocation to Merck & Co., and defend sector views against committee challenge. *(Hall Street Fund, Co-Vice President)*
- Built an ordered-logit model of the Federal Reserve's reaction function in Python, scored walk-forward across 233 scheduled meetings — 84.6% directional accuracy against a 68.7% always-hold baseline — then benchmarked it against the fed funds futures strip and published the loss: the market prices moves 18.5 points better. *(FOMC Reaction-Function Engine)*
- Built a two-sided limit order book in TypeScript with a market-making seat and an execution seat, calibrated against 1.2 million messages of real NASDAQ order-book data; the corrected model passes 59 of 60 stylized-fact checks across six names. *(Trading Floor)*
- Founded an AI implementation consultancy; shipped 8 working systems and built a 970+ target outbound pipeline in-house. *(Auctus Systems & Ops, Founder)*

### Statement of interest — for a "why SIG / additional information" field if the form has one; otherwise it is the cover note (about 215 words; rebuilt 2026-11-11 to `os/career/cover-letters/PLAYBOOK.md`)

*If you're pasting into a short field, drop the greeting and the contact line. The body runs about 190 words.*

> Dear SIG Recruiting Team,
>
> This fall I built a limit order book with a market-making seat in it and calibrated it against 1.2 million real NASDAQ messages, and the tape falsified five of my parameters. I'm a Mathematical Finance sophomore at Seton Hall, 3.9 GPA, graduating May 2029, and I'm applying for the Discovery Program in Capital Markets.
>
> Most of what I build points at markets. I also wrote an ordered-logit model of the Fed's reaction function and scored it walk-forward across 233 meetings: 84.6% directional accuracy against a 68.7% always-hold baseline. Then I benchmarked it against the fed funds futures strip and published the loss. The market priced moves 18.5 points better at equal false-alarm cost. As Co-Vice President of the Hall Street Fund, I cover healthcare and wrote the thesis behind our 200-share Merck allocation.
>
> I want to see how Susquehanna's Sell Side Research, Derivatives Sales and ETF Sales teams think about the same market from the client side, before the Summer 2028 cycle asks me to pick one. So far I've studied markets from the outside, as a model-builder and a fund analyst. I'd like to learn what changes when a market maker is the one selling the research.
>
> Thank you for your time. I'm reachable at 917-703-1115 or lionelke@shu.edu.
>
> Kenneth Lionel

*(Acquisition Network and Auctus come off the statement and stay on the S&T PDF, so the statement goes deep on two markets builds instead of listing five things.)*

### Short-answer bank — pre-written for the prompts a program form of this kind asks

**Why this program?**
> Because it puts Sell Side Research, Derivatives Sales and ETF Sales in one room, and I've only seen each from the outside. The research half I do as a student: Co-Vice President of the Hall Street Fund, healthcare coverage, and the thesis behind a 200-share Merck allocation that I had to defend against committee challenge. The sales half I know only from the prospecting end, building a 970+ target outbound pipeline for my AI consultancy. What I want to see is how a firm that trades its own capital decides what research to publish and what to say to a client about a price it also makes.

**Why markets / why trading?**
> At Acquisition Network I screened 300+ companies and moved 100+ to pre-LOI, and whether I was right showed up months later, if ever. When I built a model of the Fed's reaction function, I could score it walk-forward against every one of 233 meetings, and against the fed funds futures strip, which beat it by 18.5 points at equal false-alarm cost. I published that loss instead of picking a baseline I could beat. That difference in feedback speed is the reason: a price tells you whether your view was any good while you can still act on it. I built a limit order book simulator with a market-making seat for the same reason, to find out where my assumptions broke against 1.2 million real NASDAQ messages. The tape falsified five parameters and one missing mechanism.

**Why derivatives / ETF sales?** *(if asked)*
> The closest thing I've built is an order book where a market-making seat quotes on the same book an execution seat trades against. Its stylized-fact checks run across six names. The execution seat only started behaving once I fixed a market-impact rule that made 100 child orders cost ten times one block, and then scored it against Almgren-Chriss implementation shortfall. An ETF salesperson is selling that same thing to a client, the cost of getting size done. I have no derivatives or ETF desk experience. I want to hear how SIG's teams explain a price to a client who has to trade on it.

**A decision you made under uncertainty.**
> Choosing the benchmark for my Fed model before I knew the result. The easy comparison was a 68.7% always-hold baseline, which the model beat with 84.6% directional accuracy across 233 meetings. The honest comparison was the fed funds futures strip, the market's own forecast, and I didn't know whether I'd beat it. I fixed the baselines before running the result, used point-in-time ALFRED vintages filtered on publication date, and refit walk-forward at every step — closing the three leaks that inflate published Fed-prediction accuracy. The market priced moves 18.5 points better at equal false-alarm cost. I published that. The decision cost me the headline number and bought me a result I can defend to anyone who checks it.

**What are you building right now?**
> Two companies and two research projects. Auctus Systems & Ops is an AI implementation consultancy: custom software, automations and agent systems for operators across M&A, real estate, capital markets and consumer products. I've shipped 8 working systems — deal origination, distress scoring, a client portal with Stripe billing — on Node and Postgres backends, and built a 970+ target outbound pipeline in-house. Alt. Ego is a consumer identity-intelligence platform — self-assessment, structured development and community — heading toward a 2026 beta; I architected the Node and Postgres stack behind the V1 web app. This fall I also built the Fed reaction-function model and a NASDAQ-calibrated limit order book simulator.

**How have you demonstrated interest in finance?** *(the posting's phrase)*
> Hall Street Fund Co-Vice President and healthcare analyst, with the thesis behind a 200-share Merck & Co. allocation; High Finance Club M&A Analyst, Oil & Gas, where I produced the M&A analysis of ExxonMobil's $59.5 billion all-stock acquisition of Pioneer Natural Resources; Point72 Equity Research Case Study — three-statement model, DCF and comps on Li Auto in a four-person team, Buy-rated pitch; two independent research projects (an ordered-logit Fed reaction-function model and a NASDAQ-calibrated order-book simulator); Forage virtual programs in Bank of America Global Markets S&T and Citi Markets Quantitative Analysis; Citi Markets & Securities Services training.

**Anything else?** *(if the form has a free field and the statement above is already used)*
> Two-time high school chess champion. I'll take the gaming sessions seriously.

### Referral angle

**One SIG employee is now in the CRM** (verified 2026-10-01): `areas/network/contacts/devang-patel.md` — Equity Options Trader, Susquehanna International Group (LinkedIn-stated, seat current as of 2026-09-06, not FINRA-checked). LinkedIn 1st-degree since 2026-03-26, **never messaged**, `status: cold`; a connect-queue draft is staged for **2026-10-12** in `areas/network/connect/drafts/2026-10-01.md`. His seat is options trading, not Capital Markets, and a cold first message is not a referral. The honest ask is a conversation about the firm. Do not ask for a referral in a first touch, and do not hold the application for him: the program asks only for a resume.

Still on file, all cold and not SIG employees: `joseph-sellitto.md` (Global Execution Brokers, an SIG affiliate — do not describe him as at SIG; blocked by `kimberly-unger.md`, planned 2026-10-13), `david-silber.md` (Citadel Securities, ex-Susquehanna per SIFMA bio; blocked by `dean-curnutt.md`), `shelly-brown.md` (MIAX, ex-Susquehanna; blocked by `kimberly-unger.md`). No outreach drafted here.

### CV variant + ATS verdict

**Attach:** `Lionel, Kenneth Resume - S&T.pdf` from `C:\Users\lionelke\Downloads\resume-2026-08\` (`cv_variant: "S&T"`). Every bullet and number above is on that page.
**ATS 2026-10-01: exit 0, hard checks PASS** — text layer 5,692 chars on 1 page, name / email / phone / LinkedIn all parse, contact block first, section order EDUCATION → PROFESSIONAL EXPERIENCE → EXTRACURRICULAR ACTIVITIES & PROJECTS → SKILLS. Keyword coverage **36.7% of the top 30 terms** (covered: investment finance, finance, investment, markets, research, quantitative, trading, strategies, order, global, advanced). Misses are the posting's own nouns and boilerplate — susquehanna, sales, spring, students, culture, recruiting, agency, york, "math" (his page says Mathematical Finance) — not claims to add.

### What's missing

- **The iCIMS account** (email + password) — creation is his by rule. EEO self-identification and date of birth if the flow asks.
- **The live form was not read** (WAF + account wall). Any field beyond the standard set is answered at the keyboard from the bank above.
- **No stated deadline.** Submit before `revisit: 2026-11-09`; the sibling close is 2026-11-16.
- **Do NOT add 11150 (Equity + Macro Research).** Earlier passes suggested it; under your 2026-10-11 S&T-only insight rule, equity-research programs are out.
- **Optional second S&T track, same sitting: 11148, Discovery Program: Quantitative Trading and Quantitative Strategy Development (On-site), New York** — re-read 2026-10-14 first-party: *"Applications will close November 16, 2026."* · *"We will be in touch in October regarding next steps for attendance"* (so earlier beats later) · *"This invitation-only event"* · *"a direct pathway to our Summer 2028 internship opportunities"* · it covers *"low latency C++ trading system development"*, which you don't have. Same eligibility sentence, same S&T PDF, same answers (use the order-book answers, not the sales ones). Apply: https://careers-sig.icims.com/jobs/11148/login. Whether SIG penalizes two Discovery applications is not stated. ~5 extra minutes once the iCIMS account exists.
- **Ignore 11203** (QT & QSD Discovery *Programme*): it is the Dublin edition, not New York.
- **Spring 2027 on-site attendance in New York** is assumed; no date is published. Confirm you can travel in before you apply.
- **A correction to carry:** the 11259 text read 2026-10-01 does not mention Summer 2028 internships. The packet does not claim the program is a pipeline into one, and no answer should.

---
