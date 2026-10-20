---
agent: hunter
date: 2026-10-20
mode: scan
triggered_by: chairman-2026-10-20-executive-brief
---

# Hunter — 2026-10-20 Submission Brief

Three tasks from the chairman's brief: Citi EI submission steps (closes 10-23, 3 days),
TD Securities packet confirmation + submission steps (closes 10-28, 8 days), Bracebridge +
NEA status close-out.

---

## Task 1 — Citi EI: SUBMIT TODAY. 3 days. ~20 minutes.

**Status: packet complete, ATS pass, reviewed, NOT submitted. `applied:` is empty.**

Everything below is extracted verbatim from `areas/career/apply-queue.md` and
`areas/career/roles/citi-early-identification.md`. Nothing has been changed.

### Deadline
"Applications close on October 23rd at 11:59 PM ET" — re-verified first-party 2026-10-19,
Workday CXS 261000166, `canApply: true`. **3 days from today (10-20). Last safe evening: 10-23.**

### Apply link (direct — no navigation needed)
```
https://citi.wd5.myworkdayjobs.com/Citi_Early_Careers_Events_Site/job/New-York-New-York-United-States/Early-ID-Program---Markets--Sales---Trading---Fall-2026---New-York-City_261000166
```

### CV to attach
`C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf`
ATS 2026-10-12: **PASS** — text layer 5,692 chars; name, email, phone, LinkedIn all parse.

### Step-by-step submission

1. **Open the apply link above in a browser.**
2. **Create or log into a Citi Workday account.** (Hunter never creates accounts — this is
   your ~3-minute step.)
3. **Upload `Lionel, Kenneth Resume - S&T.pdf`** from the path above.
4. **Confirm you have not already used a second Early ID slot this cycle.** The posting
   states: *"Students may submit applications to a maximum of two (2) Early ID opportunities.
   Only the first two completed applications submitted by a candidate will be considered."*
   Submit Markets only — the other seven live Early ID reqs are all Banking track and are
   excluded under the 2026-10-11 S&T-only rule.
5. **Answer the Workday prompts.** The four likely questions and paste-ready answers are
   below. If the form asks something not covered, answer from the closest question.
6. **Fill EEO fields and work-authorization fields** (Yes to authorized, No to sponsorship).
7. **Enter GPA if asked:** 3.9 / 4.0.
8. **Submit.** Then set `applied: 2026-10-20` (or the actual date) in
   `areas/career/roles/citi-early-identification.md`.

### Short-answer bank — paste ready

**Why are you interested in the Early ID Program and the Markets track?**
> I spent this fall building markets tools to find out whether I understand markets or can
> only describe them. I fitted an ordered-logit model of the Fed's reaction function on 36
> years of decisions, and the result that taught me most was the one where I lost: the fed
> funds futures strip prices moves 18.5 points better than my model at equal false-alarm cost.
> Then I built a limit order book simulator where a market-making seat and an execution seat
> trade one shared book, and checked it against real NASDAQ data instead of its own
> assumptions. Both projects pointed at the same gap: the futures strip knew something my
> model didn't, and the only way to learn what is from people who price that risk for a
> living. Citi's Markets rotations run across Equities, Spread Products, FX, Rates,
> Commodities and Markets Treasury. Three weeks of mentorship is how I find out which of
> those my work actually points at, before I apply for Summer 2028.

**Why Citi?**
> Rates and AI. Citi's analyst rotations include Rates and Markets Treasury, and the Fed is
> the macro question I've put the most work into. Citi also lists knowledge of AI concepts
> and applications as a required Markets skill. I run an AI implementation consultancy that
> has shipped eight working systems, so the part of my background most programs treat as a
> side note is one Citi asks for. I've completed Citi's Markets & Securities Services program
> and its Markets Quantitative Analysis virtual program; those were simulations of the desk.
> Early ID is three weeks with the people on it.

**Tell us about a time you solved a problem creatively.**
> The order book simulator I built looked right against its own assumptions and was still
> wrong, twice. Its market-impact rule was superadditive under order splitting: 100 child
> orders cost ten times one block, which inverts the square-root law and taught the execution
> seat to do exactly the wrong thing. After finding it, I rescored the seat against
> Almgren-Chriss implementation-shortfall benchmarks. Separately, the model had only ever
> been checked against its own assumptions, so I calibrated it against 1.2 million messages
> of real NASDAQ order-book data across three names. The tape falsified five parameters and
> one missing mechanism, and the corrected model passes 59 of 60 stylized-fact checks across
> six names.

**Describe a time you worked on a team, or with clients.**
> Four of us took Li Auto through the Point72 equity research case at Seton Hall. We built a
> three-statement model, a DCF and comparable company analysis, and then had to turn three
> models into one recommendation: a Buy, backed by sensitivity analysis and an explicit
> risk/reward case. At the Hall Street Fund, our student-managed fund, I'm Co-Vice President.
> I help the Presidents interview incoming analysts, set the agenda for general meetings, and
> wrote the thesis behind our 200-share Merck allocation, which I defended in front of an
> investment committee whose job is to find the hole in it.

### One optional add — your call, not a fix
The posting lists "Sales" first and asks for someone "confident and comfortable with clients."
You carry a D2D field-sales seat with WOW. One honest sentence in the team answer — something
like "I've also done door-to-door field sales with a real quota at WOW" — is fair and makes
the application stronger. Hunter will not write it because hunter doesn't have the specifics
of that role. If you add it, cut the same number of words elsewhere.

### Referral path
`areas/network/contacts/dirk-willer.md` — Dirk Willer, MD, Global Head of Macro Strategy
and Asset Allocation, Citi. Cold, never touched. Extro's queue is saturated; if one warm
touch goes out this month, this is it. Hand it to extro after you submit — not before. A note
that says "I just submitted to Early ID" is a better first touch than a cold ask on thin air.

### What you supply (not in the packet)
1. Citi Workday account (create it yourself)
2. The decision on the optional sales sentence
3. Confirmation this is not your second Early ID slot
4. EEO and work-authorization responses
5. Actual Workday question text (the four above are the likely set — if a prompt differs,
   answer from the closest one)

---

## Task 2 — TD Securities: SUBMIT BY THURSDAY. 8 days. ~12 minutes.

**Status: packet complete, ATS pass, reviewed. Essay PDF already built. NOT submitted.**
`applied:` is empty on `areas/career/roles/td-securities-first-look-invest-in-success.md`.

### Deadline
"Application deadline: Wednesday, October 28, 2026 11:59 PM ET" — re-verified first-party
2026-10-19, Workday CXS R_1515362, `canApply: true`. **8 days from today (10-20).
Last safe evening: 10-27.** Chairman brief says "submit by Thursday" (10-22); that is
achievable and eliminates any last-minute risk.

### Apply link (direct)
```
https://td.wd3.myworkdayjobs.com/TD_Bank_Careers/job/New-York-New-York/XMLNAME-2027-Invest-in-Success-Program--New-York-_R_1515362
```

### CV to attach
`C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf`
ATS 2026-10-14: **PASS** — hard checks green; keyword coverage 46.7% (real gap: `sales` and
`fixed income` — he has never worked a desk, and neither was stuffed).

### Essay PDF — already built
`C:\Users\lionelke\Downloads\applications-2026-10\Lionel, Kenneth - TD Invest in Success Essay.pdf`
287 words, text layer verified, slop score 0.0 (clean). `.docx` beside it if you edit.
**Do not retype it as a text box.** The posting is explicit: *"please attach as secondary
document under 'Resume/CV' to application."* Save it and attach it as a second file in the
Resume/CV slot.

### Step-by-step submission

1. **Open the apply link above in a browser.**
2. **Create or log into a TD Workday account.** (~5 min first time.)
3. **Upload `Lionel, Kenneth Resume - S&T.pdf`** as the primary CV.
4. **Upload the essay PDF** (`Lionel, Kenneth - TD Invest in Success Essay.pdf`) as the
   **secondary document under the Resume/CV slot.** This is not optional — the posting
   requires it. If you changed any word, edit the `.docx`, re-export to PDF, and keep it
   under 300 words.
5. **Answer the standard Workday questions** from the bank below.
6. **For Area of Interest:** select Global Markets (Sales & Trading). If it asks for a second,
   pick Fixed Income or U.S. Equities — not Investment Banking (S&T-only rule).
7. **Submit.** Then set `applied: 2026-10-XX` in the role file.

### Short-answer bank

- **Are you legally authorized to work in the U.S.?** Yes.
- **Will you now or in the future require sponsorship?** No.
- **School / degree / graduation:** Seton Hall University, Stillman School of Business —
  B.S. Mathematical Finance — expected May 2029.
- **Class year:** Sophomore, Class of 2029.
- **GPA:** 3.9 / 4.0.
- **How did you hear about the program?** Answer honestly. If it was the Workday link in
  this packet: "TD Securities careers site."
- **Optional adversity sentence:** The posting adds *"Please add, if relevant to you, if you
  have experienced life situations in which opportunities were diminished significantly by
  factors outside of your control..."* Hunter has no facts on this. If it applies to you, two
  honest sentences and cut the same number elsewhere (~6 words of headroom, trim "Both
  projects taught me" paragraph). If it doesn't apply, leave it out — that costs nothing.

### Referral path
`areas/network/contacts/reid-noch.md` — Vice President, Sales & Trading, TD Securities.
Cold, priority high. **One rule: note goes AFTER the application is in.** "I just applied
to Invest in Success" is the opener. Extro drafts it; hunter does not write outreach.

### What you supply
1. TD Workday account
2. Decision on the optional adversity sentence
3. The essay PDF is built — just upload it

---

## Task 3 — Bracebridge + NEA: Status close-out

### Bracebridge Capital — 2027 Sophomore Winternship

**Status: KILLED (deliberate decision, not a missed deadline).**

Role file: `areas/career/roles/bracebridge-capital-sophomore-winternship-2027.md`
Deadline was: 2026-10-16 12:00 PM EST (noon).
`applied:` field: empty.

Kenneth issued a firm-level kill on **2026-10-12** — four days before the deadline — with the
instruction *"no bracebridge."* The role file correctly records:
`drop_reason: "Kenneth 2026-10-12: 'no bracebridge'. Not applying; firm-level call."`

**This is not a missed deadline.** The decision was made before the close. No log update
needed to the role file beyond confirming the existing record is accurate.

Career board entry: `killed`. Revisit date: none. Reason on file. Will not be re-sourced.

---

### NEA Undergraduate Fellowship — 2027 cohort

**Status: CLOSED-NOT-SUBMITTED.**

Role file: `areas/career/roles/nea-undergraduate-fellowship.md`
Deadline was: 2026-10-16 11:59 PM PT (stated first-party).
`applied:` field: empty.
Last confirmed submission status: UNKNOWN as of 10-18 (hunter daily); Kenneth to confirm
was the instruction. No confirmation received by 10-20 (4 days post-close).

**Outcome logged as `closed-not-submitted`.** Log entry added to the role file today:

> 2026-10-20 (hunter 10-20 pass): **closed-not-submitted.** Deadline passed 10-16 11:59pm PT.
> No `applied:` date on file; no Kenneth confirmation received by 10-20 (4 days post-close).
> Logged as `closed-not-submitted`. No revisit — this cohort is gone; the 2028-cohort
> application will open ~Oct 2027.

**If Kenneth submitted and forgot to log it:** set `applied: 2026-10-16` in the role file,
flip `status` from `closed` to `applied`, and note it in the hunter state log. The board
is only as accurate as what gets confirmed.

---

## Board impact of this pass

No new sourcing, no new packets. This pass was entirely submission-pipeline and status
close-out. Board counts unchanged from 10-19.

**The only number that matters this week:**
- Citi EI closes 10-23 with a complete packet. Submit it.
- TD Securities closes 10-28 with a complete packet and a built essay PDF. Submit it.

Both packets are inline in `areas/career/apply-queue.md`. Time to submit both: ~32 minutes
combined. Neither requires opening a second file.

---

## What happens next (in order)

1. **Submit Citi EI today.** Set `applied: 2026-10-XX`. This closes the 10-23 deadline.
2. **Submit TD Securities by Thursday (10-22).** Set `applied: 2026-10-XX`. This eliminates
   all last-minute risk on 10-28.
3. **Confirm NEA.** If you submitted, flip it to `applied:`. If you didn't, the board is
   correct as `closed-not-submitted`.
4. **Morgan Stanley EI by 10-29** — 11 days, ~12 min, packet inline in the queue.
5. **Both Evercore applications before 11-08** — 27 days, ~65 min combined (one Oleeo account,
   do them in the same sitting).

Extro's send calendar opens 10-22. When Citi goes in, hand Dirk Willer to extro — that is the
single best referral ask on the board.
