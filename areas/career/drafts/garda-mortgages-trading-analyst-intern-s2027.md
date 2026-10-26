---
employer: "Garda Capital Partners"
role: "Trading Analyst Intern, Mortgages"
lane: s-and-t
role_status: open
eligible: yes
score: 78
closes: rolling
days_left: rolling
apply_url: https://job-boards.greenhouse.io/gardacp/jobs/6179468004
cv_variant: "BUYSIDE-SELLSIDE"
cv_file: "C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - BUYSIDE-SELLSIDE.pdf"
source_role_file: areas/career/roles/garda-mortgages-trading-analyst-intern-s2027.md
generated: 2026-10-26
review: pending
reviewed_on: ""
submitted: ""
submitted_on: ""
---

# Garda Capital Partners - Trading Analyst Intern, Mortgages

**Review status: `pending`.** Set `review:` to `approved` / `changes` and `submitted:` to `yes` with the date once you have clicked submit yourself. Text edits belong in the role file (`areas/career/roles/garda-mortgages-trading-analyst-intern-s2027.md`) - this draft is regenerated from it.

## Kenneth's review notes

_(write here - this section is yours and survives every regeneration)_

## Attach this resume

- **BUYSIDE-SELLSIDE** - `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - BUYSIDE-SELLSIDE.pdf`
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

**Garda Capital Partners - Trading Analyst Intern, Mortgages (New York) · rolling, no close stated · ~10 minutes once the letter PDF exists: 10 fields, all answered below.**

**Apply here:** https://job-boards.greenhouse.io/gardacp/jobs/6179468004 (Greenhouse, no account).

**Sequencing:** Garda has three seats on one Greenhouse board, and all three applications land under one candidate
email. Submit Rates and Credit first (packets drafted in their own files) and this one in the same sitting or after.
Three tailored letters to three desks read as interest; three copies of one letter read as spray. This letter is
written for the mortgage desk.

**CV to attach:** `Lionel, Kenneth Resume - BUYSIDE-SELLSIDE.pdf` from `C:\Users\lionelke\Downloads\resume-2026-08\` (the `cv_route` pick).

### Form answers (10 fields, read from the Greenhouse boards API 2026-10-15)

| Field | Answer |
|---|---|
| First / Last name | Kenneth / Lionel |
| Email / Phone | lionelke@shu.edu / 917-703-1115 |
| Resume/CV (required) | BUYSIDE-SELLSIDE PDF above |
| **Cover Letter (required)** | The letter below, saved as a PDF |
| LinkedIn Profile | https://linkedin.com/in/kenneth-lionel73 |
| Website | leave blank |
| Are you authorized to work in the United States? (text) | **Yes** (`profile.yml`) |
| Require sponsorship now or in the future? (text) | **No** (`profile.yml`) |
| Location questions | **New York, NY** |

### Cover letter (required; save as PDF) (~215 words)

> Dear Garda Recruiting Team,
>
> The back test I trust most is the one my model lost. This fall I built a model of the Federal Reserve's reaction function in dependency-free Python: an ordered logit fitted on 36 years of FOMC decisions and scored walk-forward across 233 scheduled meetings, on point-in-time ALFRED vintages so it only sees data as it was released. It reached 84.6% directional accuracy against a 68.7% always-hold baseline. Against the fed funds futures strip, at the same false-alarm rate, the market caught 18.5 percentage points more of the Fed's actual moves. I published that.
>
> The mortgage desk is where that work stops. A Fed model calls the front end. A mortgage position also turns on longer rates, volatility and how fast borrowers prepay, and I haven't modeled any of it. I'd like to learn it from your desk, doing the data collection, back testing and performance monitoring your posting describes, in Python.
>
> I've also had to present a view, not just compute one. I pitch investment ideas to the Hall Street Fund's investment committee, and as a Stillman Exchange staff writer I publish macro analysis that carries an explicit view. At Acquisition Network I screened 300+ lower middle-market targets, working through CIMs and full financial statements, and advanced 100+ to the pre-LOI stage.
>
> I'm a Mathematical Finance sophomore at Seton Hall with a 3.9, graduating in May 2029.
>
> Kenneth Lionel

### Short-answer bank (phone screen)

**Why mortgages, not just rates?**
> My model forecasts the front end, a Fed decision. In a mortgage, the rate path also changes when the cash flows arrive, because borrowers prepay when rates fall. That makes the product a rates view, a volatility view and a borrower-behavior view at once, and the third one is where I'd learn the most.

**Walk me through your back test.**
> To predict meeting *i*, the model sees only meetings before *i* and refits at every step. The inputs come from ALFRED vintages filtered by publication date, so nothing reaches the model before it was actually released. I fixed the baselines before I saw the result. That got 84.6% directional accuracy on 233 meetings against 68.7% for always-hold. Then I compared it to the futures strip, which caught 18.5 percentage points more of the actual moves at the same false-alarm rate. (Source for refitting and fixed baselines: `bin/resume/content.py` FOMC bullet "walk-forward refitting at every step, and baselines fixed before the result". It isn't on the BUYSIDE-SELLSIDE page, so say it on the call, don't write it.)

**SQL?** ⚠ **Answer honestly.** The posting asks for Python and SQL. The resume lists Python and Node/Postgres backends, not SQL. If you write SQL against Postgres yourself, say so on the call. Otherwise say you've used Python and are learning SQL.

### What's missing (you must supply)

1. **The cover letter as a PDF** (required file).
2. **SQL:** answer from what you have actually written. The letter claims Python only.
3. **Order:** Rates and Credit first, or all three in one sitting.
