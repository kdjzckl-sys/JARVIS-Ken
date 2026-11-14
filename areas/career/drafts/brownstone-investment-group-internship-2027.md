---
employer: "Brownstone Investment Group, LLC"
role: "Internships (rolling; resume and cover letter to interns@brownstone.com)"
lane: s-and-t
role_status: open
eligible: yes
score: 70
closes: rolling
days_left: rolling
apply_url: mailto:interns@brownstone.com
cv_variant: "S&T"
cv_file: "C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf"
source_role_file: areas/career/roles/brownstone-investment-group-internship-2027.md
generated: 2026-11-14
review: pending
reviewed_on: ""
submitted: ""
submitted_on: ""
---

# Brownstone Investment Group, LLC - Internships (rolling; resume and cover letter to interns@brownstone.com)

**Review status: `pending`.** Set `review:` to `approved` / `changes` and `submitted:` to `yes` with the date once you have clicked submit yourself. Text edits belong in the role file (`areas/career/roles/brownstone-investment-group-internship-2027.md`) - this draft is regenerated from it.

## Kenneth's review notes

_(write here - this section is yours and survives every regeneration)_

## Attach this resume

- **S&T** - `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf`
- Routed by `bin/career/cv_route.py` from `areas/career/profile.yml`; exists on disk.

## Form answers (from profile.yml)

| Field | Answer |
|---|---|
| Name | Kenneth Lionel |
| Email | lionelke@shu.edu |
| Phone | 917-703-1115 |
| Location | Hoboken, NJ |
| LinkedIn | https://linkedin.com/in/kenneth-lionel73 |
| Website | ASK_KENNETH |
| School / degree | Seton Hall University - Bachelor of Science, Mathematical Finance (GPA 3.9/4.0, expected May 2029) |
| Authorized to work in the US | Yes |
| Requires sponsorship (now / future) | No / No |
| Hours available per week | 10-15 |
| Transcript | ASK_KENNETH |

`ASK_KENNETH` / `kenneth_only` = only you answer it. Never guessed onto a form.

## Packet (verbatim from the role file)

## Packet

### Availability line (Kenneth 2026-10-20 rule: every in-person packet states it)
Paste as the last line of the cover letter or the "anything else" box. Summer seat: *"The summer is full time and in person; during the academic semester I can work hybrid or remote only."* In-semester seat: *"During the academic semester I can work hybrid or remote only."* Insight day or one-week program: skip it unless the form asks about availability.

### Header
**Brownstone Investment Group, LLC · "Internships" (careers page: "Please send a resume and cover letter to: Internships: interns@brownstone.com") · closes: rolling. No date, program, class year or pay is stated (re-read first-party 2026-11-12) · 505 Fifth Avenue, 10th Floor, New York.**
**Time to submit: ~15 min.** One email from your SHU inbox with two PDFs attached. The cover letter PDF is already built (see Log).

> **Rebuilt from scratch 2026-11-12**, not patched. The old letter opened its evidence on a WOW Brand framing ("1,100+ individually researched outreach packets") that the S&T page never printed. This version leads with the order-book simulator. It cites WOW Brand only in the words the 2026-11-12 S&T build prints, and every number traces to that PDF.

### Where to apply
**Email** interns@brownstone.com. The address is stated on https://www.brownstone.com/join-us (HTTP 200, re-read 2026-11-12). Send it yourself from lionelke@shu.edu. There is no form or portal. The philosophy page describes the program: "Our internship program offers students a unique opportunity to learn about Brownstone and gain hands-on experience on our trading desk."

| Field | Answer |
|---|---|
| To | interns@brownstone.com |
| From | lionelke@shu.edu |
| Subject | Summer 2027 internship: Kenneth Lionel, Seton Hall Mathematical Finance |
| Body | The short email below |
| Attachments | `Lionel, Kenneth Resume - S&T.pdf` + `Lionel, Kenneth Cover Letter - Brownstone.pdf` (both in `C:\Users\lionelke\Downloads\resume-2026-08\`) |

### Email body (paste)

> Hello,
>
> I'd like to be considered for a Summer 2027 internship on your trading desk, in fixed income or equities. I'm a Mathematical Finance sophomore at Seton Hall's Stillman School of Business, based in Hoboken. My resume and cover letter are attached.
>
> Thank you,
> Kenneth Lionel
> 917-703-1115 · lionelke@shu.edu

### CV variant + ATS result
`C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf` (the 2026-11-12 11:05 build). `cv_route.py check` returns OK (profile.yml `s-and-t`).
ATS 2026-11-12: **hard checks pass.** The text layer reads (5,216 chars, 1 page), name, email, phone and LinkedIn all parse, the contact block reads first, and the section order is EDUCATION → PROFESSIONAL EXPERIENCE → EXTRACURRICULAR ACTIVITIES & PROJECTS → SKILLS. Keyword coverage is 13.3%, which is expected: the "posting" is five firm pages (join-us, philosophy, our-firm, trading, technology), so the misses are page chrome, the address, FINRA boilerplate and bio words ("high yield", "trading desk"). There's nothing to add. He has never traded high yield.

### Tailored resume bullets: for a reply, a call, or any form they send back (all on the attached page)
- Built a two-sided limit order book in TypeScript where a market-making seat and an execution seat trade one shared price-time-priority book. Execution is scored against Almgren-Chriss implementation-shortfall benchmarks.
- Calibrated it against 1.2 million messages of real NASDAQ order-book data across three names instead of against its own assumptions. The tape falsified 5 parameters and 1 missing mechanism, and the corrected model passes 59 of 60 stylized-fact checks across six names.
- Business Development Intern, Outbound, WOW Brand (May–Aug 2026): closed $3M+ in payment processing by identifying merchants, presenting WOW Brand's payment solutions, and assessing each business's needs.
- Built an ordered-logit model of the Federal Reserve's reaction function, scored walk-forward across 233 scheduled meetings: 84.6% directional accuracy against a 68.7% always-hold baseline. Benchmarked it against the fed funds futures strip and published the loss (18.5 points).
- Investment Banking Intern, Deal Sourcing, Acquisition Network: screened 300+ lower middle-market targets through CIMs, P&Ls and full financial statements, and advanced 100+ to the pre-LOI stage.

### Cover letter (save as PDF, attach) (305 words; rebuilt 2026-11-12 to `os/career/cover-letters/PLAYBOOK.md`, revised once after review)

*"Sophomore" is Kenneth-stated (the brief, and every house letter). The S&T page prints school and degree, no year. "$3M+" is printed on the attached page, but its source is Kenneth's own statement (`bin/resume/content.py` WOW_B note, 2026-11-02), not a repo file.*

> Dear Brownstone Internship Team,
>
> I built a limit order book simulator where a market-making seat and an execution seat trade the same book, then calibrated it against 1.2 million messages of real NASDAQ order-book data to find out where it was wrong. I'm a Mathematical Finance sophomore at Seton Hall's Stillman School of Business, and I'd like to spend next summer on your trading desk, in fixed income or equities.
>
> The tape falsified five of my parameters and one mechanism I hadn't modeled at all. Corrected against the data, the model passes 59 of 60 stylized-fact checks across six names. Execution is scored against an Almgren-Chriss implementation-shortfall benchmark, so a trade is judged by what it cost, not just whether it filled. On the rates side, I built a model of Federal Reserve decisions, scored it across 233 meetings, and published that the fed funds futures strip beat it.
>
> The simulator has no client in it. This past summer, as a business development intern at WOW Brand, I closed $3M+ in payment processing by finding merchants and matching WOW Brand's payment solutions to each business's needs.
>
> Your technology page says modeling and automation handle the low-touch electronic flow so your traders can focus on deeper high-touch analysis and interactions, and that many of your AI capabilities are built with the trading desk. I founded Auctus Systems & Ops, an AI implementation consultancy that builds automations and agent systems, so I want to learn where that line sits on a real desk. With senior leadership sitting on the desk beside trading and technology, Brownstone is where I could work on both sides of it.
>
> The summer is full time and in person; during the academic semester I can work hybrid or remote only. Thank you for your time. I'm reachable at 917-703-1115 or lionelke@shu.edu.
>
> Kenneth Lionel

### PLAYBOOK §8 pre-ship result
1. Firm name: "Brownstone" only. "WOW Brand" is his employer, not another firm he's applying to. PASS.
2. Word count: 305 (`wc -w`), under 320. The page sets no cap. PASS.
3. The hook is sentence 1 (the simulator and the test against real data). Identity is sentence 2. PASS.
4. Swap test: P4 rests on Brownstone's own low-touch/high-touch split, AI capabilities "built and refined in close collaboration with the trading desk", and leadership sitting on the desk, all from its technology and philosophy pages. PASS.
5. Numbers: 1.2 million, five, one, 59 of 60, six, 233 and $3M+ are all printed on the S&T PDF. "$3M+" is marked as Kenneth-stated at source, and "sophomore" is Kenneth-stated. PASS.
6. Every claim is on the attached page (Trading Floor Sep 2026; FOMC engine "published the loss"; WOW Brand May–Aug 2026; Auctus "automations, and agent systems"). PASS.
7. Slop: `bin/slop/score.py` scores 0.0, clean. A first draft flagged a tricolon, which was cut. PASS.
8. The close has thanks, availability and contact. PASS.
9. One page in Garamond: see the build line in the Log.
10. An outside read by someone who knows Kenneth: not done. His call.

### Short-answer bank: there is no form, so these are for a reply or a first call
**Why Brownstone?** Your site says modeling and automation handle the low-touch electronic flow so traders can focus on high-touch analysis and interactions, and that your AI tools get built with the desk. My order-book simulator is the automated side of that. Selling at WOW Brand was the other side. Senior leadership sits on your desk with trading and technology, so the line between the two is something I'd see up close, not read about.

**Fixed income or equities?** Either. My simulator is an equities book, calibrated to NASDAQ data. My Fed model is a rates question. I'd rather learn where the desk needs a pair of hands than pick before I've seen both.

**Walk me through the simulator.** Two seats trade one price-time-priority book: a market maker and an execution seat. Arrivals follow a Hawkes process, there's self-trade prevention, and the day ends in a Nasdaq-style closing auction. Execution is scored against Almgren-Chriss implementation shortfall. I calibrated it to 1.2 million real NASDAQ messages across three names. The tape falsified five parameters and one mechanism I'd left out, and after correcting them it passes 59 of 60 stylized-fact checks across six names.

**Have you traded bonds? What do you know about high yield?** I haven't traded a bond, and I won't pretend to know high yield from a desk's side. The closest I've come is reading companies from their financial statements. At Acquisition Network I screened 300+ lower middle-market targets through CIMs, P&Ls and full financial statements for business quality, earnings durability and acquisition fit. That was an M&A mandate, not credit. *(Prep note, not a line to recite: per the firm's own bios, the CEO created and ran the high-yield dealer trading desk at Bear Stearns before founding Brownstone in 1998, and the head of trading risk has run high-yield desks since 1985. Expect the question.)*

**Tell me about something you sold.** At WOW Brand this past summer, in outbound business development, I closed $3M+ in payment processing by identifying merchants, presenting WOW Brand's payment solutions, and assessing each business's needs.

**Your questions for them, before you commit:** pay, dates, and whether the seat is in person every day.

### Referral path
CRM: `areas/network/contacts/tony-mcdevitt.md`, Partner, Sales. Per the firm's own bio, he joined in 2015 on the Structured Products and Institutional Sales desk. **Status: cold. Nothing has ever been sent.** The 10-15 LinkedIn note is HELD by the outreach gate (REWRITE, md call ask). His bio also says he's "a former collegiate and professional lacrosse player". That hook belongs to extro, not to this letter. **Hand to extro.** Don't name him in the email or the letter unless a conversation actually happens. If he replies before you email the inbox, name the conversation in the email's first line.

### What's missing: Kenneth must supply
- **Send it yourself** from lionelke@shu.edu, with both PDFs attached. Hunter never sends.
- **Look at the cover letter preview once** (`resume-2026-08\previews\`) before attaching.
- **Pay, dates and work mode are all unstated.** If they reply, ask about all three before you commit.
- **Resume regeneration is pending.** The S&T PDF was built at 11:05 on 11-12, five minutes before `content.py` changed every variant to "GPA: 3.9 / 4.0". The attached page still prints "GPA: 3.9 / 4.0". This packet cites no GPA, so a regeneration doesn't stale it. But the letter and the bullets cite the WOW Brand line: if a regeneration drops WOW from the S&T page, rebuild this packet. Either way, re-run the ATS check after any rebuild.
- **Text-layer defect on the attached page:** pdftotext reads the WOW Brand bullet as "assessing each business's nee ds" (a split word). The ATS hard checks still pass, and pypdf reads 5,216 chars cleanly. A regeneration usually clears it. Check it if you regenerate.
- **If they ask your class year:** May 2029 is the true answer (`content.py` keeps the year off the page "for now", per your 11-11 instruction, and says forms still get it).
