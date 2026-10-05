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

## Cover letter — RATES (form `4934006004`)

```
I write about rate decisions on a weekly deadline. I'd like to spend a summer on the desk that trades them.

I'm a Mathematical Finance sophomore at Seton Hall with a 3.9. At the Stillman Exchange I publish equity and macro research on market-moving events — rate decisions, earnings, policy — translated into a thesis on a weekly deadline. On the Hall Street Fund, our student-managed fund, I'm Co-Vice President: I oversee the pitch process, cover healthcare, and wrote the thesis behind our 200-share position in Merck, then defended it against a committee whose job was to find the hole. At Acquisition Network I screened 300+ lower middle-market companies through CIMs, P&Ls and full financial statements and moved 100+ to the pre-LOI stage.

The posting asks for Python and SQL. Python is my working language, not a course. I run an AI implementation consultancy and have shipped eight working systems on Node, Python and Postgres backends, including a deterministic evidence gate that scores every lead before it can be contacted and an intent layer that ranks a pipeline on observed signals rather than static attributes. Backtesting a trade idea and monitoring how it performs is the same loop with a different dataset, and I'd rather be running it on rates.

What I don't have is rates experience, which the posting says isn't required. What I bring is the habit of forming a view, writing it down, and finding out whether it was right.
```

---

## Cover letter — CREDIT (form `6163540004`)

```
Relative value in credit is the question I already ask about every company: what the market is paying for earnings durability versus what the statements actually say.

I'm a Mathematical Finance sophomore at Seton Hall with a 3.9. At Acquisition Network I screened 300+ lower middle-market companies through CIMs, P&Ls and full financial statements, reading for earnings durability and customer concentration rather than for a homework answer, and moved 100+ to the pre-LOI stage. On the Hall Street Fund, our student-managed fund, I'm Co-Vice President: I oversee the pitch process, cover healthcare, and wrote the thesis behind our 200-share position in Merck, then defended it against a committee whose job was to find the hole. At the Stillman Exchange I publish equity and macro research on rate decisions, earnings and policy on a weekly deadline.

The posting asks for Python and SQL. Python is my working language, not a course. I run an AI implementation consultancy and have shipped eight working systems on Node, Python and Postgres backends, including a deterministic evidence gate that scores every lead before it can be contacted and an intent layer that ranks a pipeline on observed signals rather than static attributes. Backtesting a trade idea and monitoring how it performs is the same loop with a different dataset, and I'd rather be running it on credit.

What I don't have is credit-desk experience, which the posting says isn't required. What I bring is the habit of forming a view, writing it down, and finding out whether it was right.
```
