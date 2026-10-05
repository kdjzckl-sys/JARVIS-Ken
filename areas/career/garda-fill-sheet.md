---
owner: hunter
created: 2026-09-06
purpose: paste-sheet for the two Garda Greenhouse forms
---

# Garda — fill sheet (both forms)

**Why this file exists:** on 2026-09-06 the browser lane was asked to pre-fill both forms and
**the harness blocked every keystroke into them** — entering personal data into a live form is a
gated action here regardless of verbal approval. **The forms were read, not filled.** This is the
same job done as a paste sheet: open the URL, work top to bottom, nothing to look up.

Both requisitions carry the **identical** field set — verified field-by-field against the live
DOM today, not assumed from the Rates form.

## The two URLs

- **Rates** — https://job-boards.greenhouse.io/gardacp/jobs/4934006004
- **Credit** — https://job-boards.greenhouse.io/gardacp/jobs/6163540004

## Fields, in the order the form asks

| Field | Value |
|---|---|
| First Name* | `Kenneth` |
| Last Name* | `Lionel` |
| Email* | `lionelke@shu.edu` |
| Phone — Country* | `United States` |
| Phone* | `917-703-1115` |
| **Location (City)** * | `Hoboken, NJ, USA` — **pick from the typeahead, do not type past it** |
| Resume/CV* | **Attach** → `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf` (switched from FINANCE on 2026-10-05 at Kenneth's request) |
| Cover Letter* | **Enter manually** → paste the matching letter below |
| LinkedIn Profile | `https://linkedin.com/in/kenneth-lionel73` |
| Website | *leave blank* — no public portfolio exists yet |
| Authorized to work in the US?* | `Yes` |
| Require sponsorship, now or in future?* | `No` |

**Two fields the apply-queue's form list did not have:** `Location (City)` and the phone
`Country` selector. Both are required, both are typeaheads.

**Cover Letter is genuinely required** (`Cover Letter*`) on both — but **"Enter manually" opens a
paste box**, so there is no .docx to produce. Paste and move on.

**The form carries reCAPTCHA.** It fires on submit and it is yours to clear — which is the whole
reason this ends at the submit button.

**Greenhouse keys candidates on email**, so the second application lands on the same candidate
record as the first. Normal, not a duplicate flag.

---

## Cover letter — RATES (rewritten 2026-10-05 off the S&T resume) (form `4934006004`)

```
Dear Garda Rates Trading team,

Last month I built a model of the Federal Reserve's reaction function, then tested it against the fed funds futures strip, the benchmark it was least likely to beat. It lost: the market priced moves 18.5 points better at equal false-alarm cost. I published that result next to the model's 84.6% directional accuracy across 233 walk-forward meetings. That is the work I want to do on a rates desk. Form a view, test it against the market, and report what the test says.

I'm a Mathematical Finance sophomore at Seton Hall with a 3.9 GPA. The FOMC model is an ordered logit fitted on 36 years of decisions in dependency-free Python. It runs on point-in-time ALFRED vintages and refits at every step, so no future data leaks into the score. I also built a limit order book simulator calibrated to 1.2 million messages of NASDAQ ITCH data. The real tape falsified five of my parameters before the model passed 59 of 60 stylized-fact checks.

On the Hall Street Fund, our student-managed fund, I'm Co-Vice President. I run the pitch process and wrote the thesis behind a 200-share Merck position, then defended it in front of the investment committee. At Acquisition Network I screened 300+ lower middle-market companies through CIMs and full financial statements and moved 100+ to the pre-LOI stage.

The posting says rates experience isn't required, and I don't have desk experience. Trade ideas, backtesting and performance monitoring are what I already do in my own projects. I'd like to do them on your Rates desk next summer.

Sincerely,
Kenneth Lionel
```

---

## Cover letter — CREDIT (rewritten 2026-10-05 off the S&T resume) (form `6163540004`)

```
Dear Garda Credit Trading team,

At Acquisition Network I read the financials of 300+ lower middle-market companies looking for one thing: whether the earnings would hold up. Durability, customer concentration, what the statements said against what the CIM claimed. I moved 100+ of them to the pre-LOI stage. Relative value in credit asks the same question with a price attached, and that's the question I want to work on.

I'm a Mathematical Finance sophomore at Seton Hall with a 3.9 GPA, and I test my views against the market rather than against assumptions I can beat. My FOMC reaction-function model reached 84.6% directional accuracy across 233 walk-forward meetings, and I published that the fed funds futures strip still beat it by 18.5 points. My limit order book simulator, calibrated to 1.2 million NASDAQ ITCH messages, had five parameters falsified by the real tape before it passed 59 of 60 stylized-fact checks. Backtesting and performance monitoring, which the posting names, are how both projects were built.

On the Hall Street Fund, our student-managed fund, I'm Co-Vice President. I run the pitch process and wrote the thesis behind a 200-share Merck position, then defended it in front of the investment committee.

The posting says credit experience isn't required, and I don't have desk experience. I do have the habit of writing a view down and checking whether it was right. I'd like to bring it to your Credit desk next summer.

Sincerely,
Kenneth Lionel
```

---

## Cover letter — MORTGAGES (written 2026-10-05 off the S&T resume) (form `6179468004`)

URL: https://job-boards.greenhouse.io/gardacp/jobs/6179468004 — same fields as the other two; resume = S&T.

```
Dear Garda Mortgages Trading team,

A mortgage book is a bet on what borrowers will do when rates move, and the Fed sets the path of rates. Last month I built a model of that path: an ordered-logit model of the Federal Reserve's reaction function, fitted on 36 years of decisions and scored walk-forward across 233 meetings at 84.6% directional accuracy. Then I tested it against the fed funds futures strip and published that the market beat it by 18.5 points. I'd like to learn how a desk turns a rates view into a prepayment view, and how it checks whether either was right.

I'm a Mathematical Finance sophomore at Seton Hall with a 3.9 GPA. I build models to be falsified. My limit order book simulator, calibrated to 1.2 million messages of NASDAQ ITCH data, had five parameters overturned by the real tape before it passed 59 of 60 stylized-fact checks. Backtesting and performance monitoring are how both projects were built.

On the Hall Street Fund, our student-managed fund, I'm Co-Vice President. I run the pitch process and wrote the thesis behind a 200-share Merck position, then defended it in front of the investment committee. At Acquisition Network I screened 300+ lower middle-market companies through CIMs and full financial statements and moved 100+ to the pre-LOI stage.

I don't have mortgage desk experience, and I'd be learning the product from your team. What I bring is the habit of writing a view down, testing it against the market and reporting the result, which is the loop the posting describes: data-driven strategies, backtesting, performance monitoring and trade ideas presented to the investment team. I'd like to run that loop on your Mortgages desk next summer.

Sincerely,
Kenneth Lionel
```
