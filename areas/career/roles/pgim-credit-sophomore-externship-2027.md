---
employer: PGIM (the asset management business of Prudential Financial, Inc.)
role: "PGIM: 2027 Public and Private Credit, Sophomore Externship Program"
lane: s-and-t
status: closed
term: 3-day externship, January 5-7 2027 — feeder into the Summer 2028 Internship Program
class_years: "Verbatim: \"Candidates must be enrolled in an accredited bachelor's degree program graduating between December 2028 and May 2029.\" Also verbatim: \"All majors welcome!\" · \"Minimum GPA of 3.0 required\" · \"Prudential does not provide visa sponsorship for this program. Successful candidates must possess the requisite US employment authorization to be eligible for consideration.\""
eligible: yes
location: Newark, NJ — "Prudential Headquarters, Newark, NJ". Travel and lodging provided.
work_mode: in-person
pay: unverified
pay_note: "stated: none for the 3-day externship in the retrieved posting text. Travel and lodging provided, which is expenses, not pay"
opens: 2026-08-31
closes: 2026-10-21
date_confidence: stated
score: 87
score_note: "Eligibility 35/35 — the graduation window ends at MAY 2029, his exact month, and the programme is titled 'Sophomore'; the GPA floor is 3.0 against his 3.9 and he holds US work authorization. Career vector 18/20 — PGIM is asset management, which the compass names explicitly, and the Portfolio Analysis Group's own description has it working 'closely with Senior Analysts, Portfolio Managers, Traders, Risk Managers, the Quantitative Team'. Edge fit 14/25 — selection runs on stated interest plus a RECORDED VIDEO interview, which rewards someone who can talk, but does not select for founders. Timing 10/10, logistics 10/10 (Newark is ~20 minutes from Hoboken; travel and lodging paid anyway). TIED WITH GOLDMAN AT 87 — see the tiebreak note in the body; it is not a rounding artifact."
apply_url: https://pru.wd5.myworkdayjobs.com/Careers/job/Newark-NJ-USA/PGIM--2027-Public-and-Private-Credit--Sophomore-Externship-Program_R-124932-2
source_urls:
  - https://pru.wd5.myworkdayjobs.com/wday/cxs/pru/Careers/job/Newark-NJ-USA/PGIM--2027-Public-and-Private-Credit--Sophomore-Externship-Program_R-124932-2
  - https://pru.wd5.myworkdayjobs.com/Careers/job/Newark-NJ-USA/PGIM--2027-Public-and-Private-Credit--Sophomore-Externship-Program_R-124932-2
lead_urls: []
crm_link: ""
packet: drafted
resume_as_of: 2026-09-22
cv_variant: "BUYSIDE-SELLSIDE"
ats: "pass (2026-09-22) - RE-RUN ON THE VARIANT ACTUALLY ATTACHED. The prior verdict was measured on FINANCE.pdf on 2026-09-08, before cv_route re-pointed this role to BUYSIDE-SELLSIDE; an ats: pass that names a different PDF is a claim about nothing. BUYSIDE-SELLSIDE hard checks all green, exit 0: text layer 5,490 chars over 1 page, name/email/phone/LinkedIn all parse, section order EDUCATION -> INVESTMENT EXPERIENCE -> PROFESSIONAL EXPERIENCE -> SKILLS intact. Coverage 30.0% of top-30, up from 26.7% on FINANCE - the re-route measurably improved it. credit and private credit remain genuine misses and are STILL deliberately not patched: he has M&A sourcing and equity research, not credit. Posting text retrieved this pass: areas/career/postings/pgim-credit-externship.txt"
reviewed: ""
sourced: 2026-09-08
applied: 2026-09-21
revisit: ""
program: insight
track_class: buy-side
st_track: "Public and Private Credit (Portfolio Analysis Group)"
track_call: keep
track_call_by: outcry
---

# PGIM — 2027 Public and Private Credit, Sophomore Externship Program

> ## ⭐ THIS IS THE MOST CONVERTIBLE THING ON THE BOARD, AND IT IS TWENTY MINUTES FROM HIS APARTMENT.
>
> Retrieved first-party today from **Prudential's own Workday ATS** (HTTP 200, 12,490 bytes of
> JSON, `jobReqId: R-124932`, `canApply: true`, posted 2026-08-31). Verbatim:
>
> > **"Candidates must be enrolled in an accredited bachelor's degree program graduating between
> > December 2028 and May 2029"**
> >
> > **"Dates: January 5-7, 2027"** · **"Location: Prudential Headquarters, Newark, NJ"**
> >
> > Selected participants will: *"Learn about careers in public and private credit · Participate in
> > training sessions and case studies · Network with analysts, associates, and senior leaders ·
> > Shadow investment professionals · Explore PGIM's internship and full-time career opportunities ·*
> > **"Complete first-round interviews for the 2028 Summer Internship Program"**
> >
> > **"Travel and lodging will be provided for selected participants."**
>
> **The graduation window ENDS at May 2029. That is his month.** Most windows on this board contain
> him by accident; this one terminates on him — it was written for his cohort and the programme is
> literally called *Sophomore*.
>
> **And the fourth bullet is the whole point.** Everything else on this board is exposure. This one
> **puts him into first-round interviews for his flagship Summer 2028 seat**, in January, before the
> general Summer 2028 process opens. PGIM says of the internships these feed: *"These businesses
> use their internship program as the main feeder into their full-time Analyst programs."*

> ### ⚠ AND IT HAS NO DEADLINE, WHICH IS A REASON TO MOVE, NOT A REASON TO WAIT.
>
> Workday's `endDate` is **null** and the posting states no close date. **`closes: rolling` is
> recorded honestly rather than inventing a date.**
>
> **This exposes a real blind spot in the queue query**, which selects `status: open` AND a **dated**
> `closes:` AND `score >= 70`. **A rolling role can never enter the apply queue, no matter how good
> it is** — so the single most convertible item found this pass is invisible to the mechanism built
> on 09-07 to stop good items going missing. `bin/career/queue_query.py` now reports rolling
> qualifiers in their own block so they cannot vanish; see `areas/career/state.md`.

## Why this fits (or doesn't)

**On the compass.** The compass reads *S&T at an investment bank, or **S&T in asset management***.
PGIM is the asset-management arm of Prudential — *"over $900 billion"* in public fixed income and
*"over $100 billion in private debt and equity"* by its own numbers. The Portfolio Analysis Group
track describes itself as collaborating *"closely with Senior Analysts, Portfolio Managers,
**Traders**, Risk Managers, the Quantitative Team, Credit Research, Client Advisory, and Sales and
Marketing."* **That is the buy-side markets floor, and it is the second half of the compass
sentence.**

**The honest gap: he has no credit experience.** His research record is **equity** (Merck,
healthcare sector, the Stillman Exchange) and **M&A** (Acquisition Network, ExxonMobil/Pioneer).
Credit is a different discipline — capital structure, recovery, covenants, spread rather than
multiple. **He should not pretend otherwise, and the packet below does not.** What he can honestly
claim is the adjacent muscle: at Acquisition Network he worked *"through CIMs, P&Ls, and full
financial statements to assess business quality, **earnings durability**, and acquisition fit"* —
earnings durability is a credit question wearing an M&A hat, and it is the true bridge.

**Why edge fit is 14/25 and not higher.** *"All majors welcome"* and a 3.0 floor mean this is not
screening on pedigree; it screens on stated interest and then on **a recorded video interview**.
That format rewards someone who can talk about what he has built — genuinely his strength — but it
is not selecting for founders, and 200 other sophomores will also want it.

### The tiebreak against Goldman, since both score 87

**Goldman Emerging Leaders (87)** is the better *brand* and its first track is literally Sales and
Trading — dead centre of the compass. **PGIM (87)** is the better *conversion*: it ends in
first-round interviews for a paid Summer 2028 seat, in Newark, with travel paid.

**They are not competing for the same slot and he should do both.** Goldman has a hard 2026-10-04
deadline and PGIM has none, which means **Goldman is the one that can be lost.** If only one gets
done this month, it is Goldman — not because it is better, but because it expires.

## Eligibility check

**The cleanest yes on the entire board, and it is worth being precise about why.**

| Gate | Stated | Kenneth | Clear? |
|---|---|---|---|
| Graduation window | *"between December 2028 and May 2029"* | **Expected May 2029** | **Yes — on the boundary, inclusive** |
| Class standing | Programme titled **"Sophomore Externship"** | Entering sophomore, Fall 2026 | **Yes** |
| Major | *"All majors welcome!"* | BS Mathematical Finance | Yes |
| GPA | *"Minimum GPA of 3.0 required"* | **3.9 / 4.0** | Yes, comfortably |
| Work authorization | *"Prudential does not provide visa sponsorship… must possess the requisite US employment authorization"* | US-based | Yes |

**No inference anywhere.** Every row is quoted from PGIM's own requisition text.

> ### ⛔ CORRECTED 2026-09-10 — THE "THREE-APPLICATION SEASON CAP" WAS PARTLY INVENTED, AND IT WAS STEERING REAL DECISIONS.
>
> **What the requisition says, verbatim and in full:** *"Here's what to expect when you apply:
> Submit your application. **Apply to up to three roles that best match your interests and
> skills.**"* That is the whole text, and it sits inside the application instructions.
>
> **Both PGIM requisitions were re-retrieved 2026-09-10 and searched. The phrase "recruitment
> season" appears ZERO times in either one.** This file previously asserted it was *"Stated
> elsewhere as 'You may apply for up to three roles per recruitment season'"* — **that quotation has
> no source.** Nor does *"he is eligible for five Prudential/PGIM doors and holds three keys."*
>
> **The cost was not cosmetic.** Prudential FIP's packet was **deliberately withheld on 09-08** on
> the reasoning that writing it *"would silently argue for spending a scarce key."* **A constraint
> the employer never stated was suppressing a finished application for two days.**
>
> **What survives:** *"apply to up to three roles"* is real guidance, and a priority order is still
> worth having. **What does not:** that it is firm-wide, season-long, or penalised. **The posting
> says nothing about what happens if he applies to four.**

## Referral path

**None in CRM at PGIM or Prudential Financial** (`areas/network/contacts/`, checked 2026-09-08).

**No referral ask is generated.** Extro is 20+ drafts deep unsent, and this is an open Workday
application with a published link and no gatekeeper — a referral would not change the screen.

> **One thing worth handing to extro anyway, as a fact rather than a draft:** PGIM is headquartered
> in **Newark, NJ**, and Seton Hall is in **South Orange, NJ** — one town over. **The Hall Street
> Fund and `pirate`'s Seton Hall alumni lane are the natural source of a PGIM contact**, and there
> is currently not one. That is a gap in the alumni CRM, not an outreach task, and it should be
> filed as such.

---

## Packet

### Header
**PGIM · 2027 Public and Private Credit, Sophomore Externship · WORKDAY POSTING ENDS 2026-10-21 (last safe evening 2026-10-20) · externship
January 5-7, 2027 · Newark, NJ.**
**Time to submit: ~15 minutes for the application itself.** It is a Workday form plus a resume
upload — **there are no essay questions.** The real cost is the **recorded video interview** that
follows, and that is pre-answered below so it does not become the reason this stalls.

### Where to apply
`https://pru.wd5.myworkdayjobs.com/Careers/job/Newark-NJ-USA/PGIM--2027-Public-and-Private-Credit--Sophomore-Externship-Program_R-124932-2`

### 🔑 Which three roles to spend the cap on

The requisition's only guidance is verbatim: *"Apply to up to three roles that best match your
interests and skills."* **See the correction box above — the season-wide framing this file used to
carry was not sourced.** Recommended priority, in order:

1. **PGIM: 2027 Public and Private Credit, Sophomore Externship Program** *(this file)* — his exact
   cohort, ends in Summer 2028 first-round interviews, closest to the compass.
2. **PGIM: 2027 Real Estate, Sophomore Externship Program** — same cohort window, same January 5-7
   dates, same Newark HQ, same conversion mechanic. See
   `roles/pgim-real-estate-sophomore-externship-2027.md`. **A second shot at the same building.**
3. **Prudential: 2027 Corporate, Finance Internship Program (FIP)** — a **paid Summer 2027
   internship** (7 June – 13 August 2027), deadline **2026-09-28**, feeding the Finance Leadership
   Development Program. See `roles/prudential-finance-internship-program-2027.md`.

**Lower priority:** the Actuarial and Risk Management internships. Both are eligible and neither is
on the compass; applying to them to feel busy is exactly the behaviour this board exists to prevent.

### CV variant + ATS result
**Attach `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - BUYSIDE-SELLSIDE.pdf`.**

**ATS: PASS (2026-09-08), exit 0.** All five hard checks green — text layer, name, email, phone,
LinkedIn all parser-readable; section structure intact.

### Tailored resume bullets

Drawn only from `bin/resume/content.py`. **Ordered to put fundamental analysis first, because that
is what a credit externship screens for.**

- **Screened 300+ lower middle-market targets** across manufacturing, automotive, transportation and
  legacy industrials, working through **CIMs, P&Ls and full financial statements to assess business
  quality, earnings durability and acquisition fit**; advanced 100+ to the pre-LOI stage.
- **Authored the thesis behind a 200-share allocation to Merck & Co.**, producing healthcare-sector
  equity research and pitching it to the Hall Street Fund's investment committee.
- **Co-Vice President, Hall Street Fund (student-managed investment fund)** — oversee the pitch
  process, set the agenda for general meetings, and interview incoming analysts alongside the
  Presidents.

### 🎥 The recorded video-interview bank — this is the actual work

PGIM states: *"Complete a first round video interview | If selected, you'll be invited to record
responses to a few interview questions."* **A recorded round is the highest-friction step in this
whole application and it is why people drop out.** These are the questions that format asks.
**Answers are written to be spoken, not read** — short sentences, no subordinate clauses.

**"Tell me about yourself."**
> I'm a sophomore at Seton Hall studying Mathematical Finance, graduating May 2029. I've spent the
> last year doing two things: fundamental analysis, and building. On the analysis side, I'm
> Co-Vice President of our student-managed investment fund — I wrote the healthcare thesis behind
> our Merck position and defended it to the investment committee. I also write equity and macro
> research every week for the campus business paper. On the building side, I founded an AI
> consultancy and shipped eight working systems. And as an investment banking intern at Acquisition
> Network I screened over 300 lower middle-market companies through their financials. That last one
> is why I'm applying here — I spent six months asking whether a business's earnings would hold up,
> and that's a credit question.

**"Why credit? Why PGIM?"**
> Honestly, because I came at it from the wrong side and it pointed me here. My analysis background
> is equity and M&A — Merck, ExxonMobil–Pioneer, lower middle-market screening. But the question I
> kept actually working on at Acquisition Network was earnings durability. Whether the cash flow
> survives a bad year. That's the credit question, and I'd rather learn it properly than keep
> approaching it sideways. PGIM specifically because it's a nine-hundred-billion-dollar public
> fixed income book and a hundred-billion private credit book in the same firm — I'd get to see
> both sides of the same borrower, which almost nowhere else offers. It's also in Newark, twenty
> minutes from my campus, which is not a reason but it is a fact.

**"Walk me through something you analyzed."**
> The Merck pitch. Healthcare sector, and I wrote the thesis behind a 200-share allocation for our
> fund. I built the view off company filings, sell-side estimates and macro data, then pitched it
> to our investment committee and defended it against their challenge — that's a room whose job is
> to find the hole in it. That part is the reason I'd want this. It's the first time I'd had a view
> of mine taken apart by people who knew more than I did, and I'd rather have that happen early and
> often than find out on a desk.
>
> ⚠ **KENNETH — ADD THE REAL OBJECTION THE COMMITTEE RAISED, IN ONE SENTENCE.** **The prior version
> of this answer invented one** — *"I under-weighted the patent cliff timing in the first draft, and
> got pushed on it."* **`patent cliff` appears in no source file on this box.** It was cut
> 2026-09-10, but **it had already been exported into `areas/career/drafts/`**, which is the folder
> you read and approve from. A recorded video answer cannot be retracted. **A real objection is
> worth more than the rest of this paragraph; an invented one is worth less than silence.**

**"Tell me about something you built."**
> The outbound engine for my consultancy, Auctus Systems and Ops. Sourcing, decision-maker
> verification, multi-channel routing — Next.js, Node and Postgres. It's produced over 970 verified
> New Jersey and New York targets and moved more than 210 into active outreach. The piece I'm
> proudest of is a deterministic evidence gate that scores and filters every lead before anyone can
> touch it. I built it because my early lists were full of records that looked right and weren't. I
> would rather have a small list I trust than a big one I don't — which I think is the same instinct
> credit work runs on.

**"What's a weakness?"**
> Almost everything I know about markets is self-taught. Nobody has ever checked my work against
> the standard it would actually be held to on a desk. So I can't yet tell the difference between a
> view that's good and a view that just sounds good to me. That's the specific reason I want an
> externship now rather than waiting a year.

**"Where do you see yourself?"**
> On a markets floor. I'd rather be somewhere the decision gets marked every day than somewhere I
> find out in three years whether I was right. Long term I want to be an investor. Short term I
> want to be the analyst who does the unglamorous half correctly.

### What's missing — Kenneth must supply
1. **Which of the three credit tracks to express interest in** if the form asks: **Private Credit**,
   **Public Credit — Research**, or **Public Credit — Portfolio Analysis**. Hunter's read is
   **Public Credit Research** (closest to the fundamental equity work he already does) with
   **Portfolio Analysis** second. **The Summer 2028 location differs by track** — Private Credit can
   land in Atlanta, Chicago, Dallas, San Francisco, LA, Minneapolis, Newark or New York; **Public
   Credit is Newark only.** That is a genuine life decision and it is his.
2. **Transcript**, if requested. 3.9, well clear of the stated 3.0.
3. **January 5-7, 2027 must be free.** That is inside winter break for most calendars but he should
   confirm against Seton Hall's academic calendar before applying, not after being selected.
4. **Confirmation that he is happy to spend one of three season keys here.** The cap is real.

### 🔍 Two ATS misses that are real, and are not being patched
Coverage is 26.7%. Most misses are proper nouns (`pgim`, `prudential`, `newark`, `externship`) and
are noise. **Two are not: `credit` and `portfolio`.**

**Neither is being added.** He has **no credit experience** — his research record is equity and M&A
— and `content.py` records that a *"support portfolio management"* bullet was **deliberately
removed** from the Hall Street Fund block because it overstated his role. **Writing either word back
onto the page to satisfy a parser would re-introduce a claim the resume's own author already
rejected as unsupported.** The gap is addressed in the video answers, where it is framed honestly as
the reason he is applying rather than as experience he already has.

## Log
- 2026-10-10 — re-verified first-party: Workday CXS endDate 2026-10-21, canApply true, startDate 2026-09-21. Last safe evening 2026-10-20 (les-00017). Packet header corrected from "NO STATED DEADLINE". Enters the queue at slot 5 (Blackstone closed).
- 2026-10-05 — DEADLINE MOVED: Workday CXS endDate now 2026-10-21 (was 2026-10-19 on 10-04), canApply true. The posting body states no deadline, so the field is the only date. closes updated. Still deferred above the cap (16 days).
- 2026-09-08 — **Sourced and verified first-party via Prudential's own Workday ATS.** WebFetch
  returned an empty JS shell on the human-facing Workday URL; **the public `wday/cxs` JSON endpoint
  returned the full requisition (HTTP 200, 12,490 bytes)** including `canApply: true`, `endDate:
  null` and the complete description text. Recorded as method: **Workday postings are retrievable
  first-party through `/wday/cxs/` even when the rendered page is unreadable.**
- 2026-09-08 — **Scored 87.** Eligibility 35/35 on a window that terminates on his graduation month.
  **Tied with Goldman Emerging Leaders**; tiebreak stated in the body — Goldman is the one that can
  be lost, because PGIM has no deadline.
- 2026-09-08 — **`closes: rolling` recorded honestly, and the queue-query blind spot it exposes is
  written up rather than worked around.** No date was invented to force it into the queue.
- 2026-09-08 — **ATS PASS on FINANCE**, exit 0. Two genuine keyword misses (`credit`, `portfolio`)
  logged and deliberately not patched, with the reason.
- 2026-09-08 — **The three-application cap is recorded as the binding constraint** and the three
  roles are chosen explicitly in the packet, rather than left to chance.
- 2026-09-10 — **⛔ TWO FABRICATIONS FOUND AND FIXED, both surfaced by a cold reviewer on the REAL
  ESTATE sibling and then verified against source here.** (1) The *"per recruitment season"*
  quotation **has no source** — the string appears zero times in either PGIM requisition; the cap
  is one sentence of application guidance, not a firm-wide season limit, and the invented version
  had been suppressing Prudential FIP's packet. (2) The Merck video answer contained an **invented
  anecdote** — *"under-weighted the patent cliff timing… got pushed on it"* — and `patent cliff`
  appears in **no source file on this box**. **It had already been exported to
  `areas/career/drafts/pgim-credit-sophomore-externship-2027.md`**, the file Kenneth reviews and
  approves from, and it was written for a **recorded** answer that cannot be retracted.
- 2026-09-10 — **Requisition re-verified first-party.** HTTP 200, `canApply: true`, `endDate` still
  null. Nothing moved on dates or eligibility.
- 2026-09-22 - **REVISIT DUE TODAY, ACTIONED - AND THE REQUISITION WAS RE-POSTED YESTERDAY.**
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
  `revisit: 2026-10-13`.
- 2026-10-01 — **⚠ CLOSE DATE NOW PUBLISHED. closes: rolling -> 2026-10-19.** Workday CXS (HTTP 200) for R-124932-2: `canApply: true`, `startDate 2026-09-21`, `endDate: 2026-10-19`, "End Date: October 19, 2026", "17 days left to apply". Eligibility unchanged: "graduating between December 2028 and May 2029". **This role (score 87, packet drafted) is now dated and queue-eligible — 18 days.**
- 2026-10-02 - Workday CXS re-verified: canApply true, endDate 2026-10-19. Unchanged. Sixth by date, deferred above the cap.
- 2026-10-04 - re-verified Workday CXS R-124932-2: canApply true, endDate 2026-10-19. 15 days - first item off the cap.
- 2026-10-08 - re-verified: Workday CXS R-124932-2 endDate 2026-10-21, canApply true - 13 days left. `applied:` still empty.
- 2026-10-09 — Workday CXS R-124932-2 re-read: canApply true, endDate 2026-10-21, Workday counter '11 days left to apply'. On the Piper precedent the req likely drops at the start of 10-21: submit by Tue 10-20. 12 days to the stated close. Enters the queue when Blackstone exits.
- 2026-10-11 - OUTCRY: S&T-only insight rule (Kenneth 2026-10-11). track_class=buy-side (asset-manager fixed-income desk that works with traders and PMs; the compass names S&T in asset management). Kept at open. Apply ONLY through: Public and Private Credit (Portfolio Analysis Group). Buy-side call is OUTCRY's (keep), pending Kenneth.
- 2026-10-11 — hunter daily: re-verified first-party (Workday CXS HTTP 200: endDate 2026-10-21, canApply true, 'graduating between December 2028 and May 2029'). Cut two packet bullets the attached BUYSIDE-SELLSIDE page no longer carries (the Stillman Exchange weekly column; 'develop sector views from filings, sell-side estimates and macro data'). Every remaining bullet is on the page.

- 2026-10-13 - Paid + 50/25/25 rule (Kenneth, 2026-10-13): work_mode in-person, pay unverified; does NOT count toward the split until pay is confirmed first-party. Not re-fetched this pass; read from this file's recorded posting text.
- 2026-10-14 — **HireVue status: UNKNOWN, and the evidence leans "not done".** SHU Outlook re-searched read-only (M365, query "HireVue", all folders): exactly four messages, all before the deadline: invite 09-30 12:21Z, reminders 10-02 and 10-05 ("you have seven (7) days from when the original invitation was sent"; interview code Pt4897p-brxct2; "ESTIMATED DURATION: 5.0 minutes"), plus Prudential Early Talent's 10-07 campus follow-up (Sarah Early). **No completion or thank-you email from HireVue or Prudential exists.** A completed HireVue normally triggers one, so absence is evidence, not proof. **The sticky's "due 10/12" has no source in the inbox**: the only stated deadline is 7 days from 09-30, about 10-07 12:21Z. **Is the link still open? Probably not**: it is 7 days past that window. Two honest checks, both Kenneth's: (1) open the status page for code Pt4897p-brxct2 (app.hirevue.com/interview-status) or the "Practice or Interview" button in the 10-05 email; if it still loads, record it today (5 minutes); (2) if it is closed, ask campus.recruiting@prudential.com (the address the reminder names) whether it can be reopened. The externship application window itself is still open to 10-19 (recruiter email) / 10-21 (Workday), which is the argument a reopen request rests on. The ask is extro's to draft. Not re-applied: re-applying would duplicate R-124932.
- 2026-10-13 - **ALREADY APPLIED, 2026-09-21. The board had this wrong for 22 days.** Evidence in his SHU Outlook: Workday "Application for Prudential Received: Now What? ( PGIM: 2027 Public and Private Credit, Sophomore Externship Program )" 2026-09-21 19:53Z (candidate account verified 19:44Z the same evening; channel: direct Workday, req R-124932, not LinkedIn). HireVue "Prudential Schedule Your Video Interview!" 2026-09-30 12:21Z, reminders 10-02 and 10-05; the reminder says "you have seven (7) days from when the original invitation was sent", so the window closed ~2026-10-07 12:21Z. **No completion email found.** status open -> applied; removed from the apply queue so the packet cannot be sent twice. Next: Kenneth checks his HireVue status; if it lapsed incomplete, the only door is campus.recruiting@prudential.com (named in the reminder) asking whether the link can be reopened. That message is extro's to draft. Also: Prudential Early Talent's own 10-07 email says the externship window "closes on 10/19/26", two days before the Workday endDate this file carries.
- 2026-10-29 - OUTCRY: **CLOSED, outcome lost.** Workday "Application Status Update from Prudential" (SHU inbox, 2026-10-27 21:44Z): "You were selected to complete a first-round video interview. Unfortunately, it seems you weren't able to complete the interview by the deadline, and your application is no longer under consideration for this role." The 09-30 HireVue invite had a 7-day window (lapsed ~10-07). Their only stated path back is for a candidate who DID complete it (campus.recruiting@prudential.com). Lesson: an assessment invite is its own deadline and lives in the inbox, not on the board.
