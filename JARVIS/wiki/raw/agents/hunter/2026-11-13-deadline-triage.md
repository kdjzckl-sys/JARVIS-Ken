---
agent: hunter
date: 2026-11-13
mode: scan (deadline triage)
slug: deadline-triage
---

# Hunter daily, 2026-11-13 (deadline triage)

**Bottom line.** Dow Jones closes today. The URL, requisition, and submission checklist are surfaced. All five queue items are submittable tonight using base variants — none are hard-blocked by the 11 stale tailored PDFs. For Evercore ISI S&T (#2) specifically, attach the base `S&T.pdf` (3.9, clean) rather than the tailored `S&T (Evercore ISI).pdf` (3.8, stale).

## (A) Deadline re-verify

Dow Jones req 55863 was last re-verified on 11-12 via Workday CXS: `canApply: true`, "Application Deadline: November 13, 2026" verbatim. That is today. The last safe evening was 11-12; submitting today still counts while the portal accepts.

No new first-party re-reads this pass — the full board was verified on 11-12 and nothing was due for a re-read today except to confirm DJ is still live before submitting.

## (B) Dow Jones — submission packet extracted

**Apply:** https://dowjones.wd1.myworkdayjobs.com/Dow_Jones_Career/job/NYC---1211-Ave-of-the-Americas/Summer-2027-Internship-Program---B2B-Sales-Intern_Job_Req_55863

**Requisition: 55863** (Risk Sales, not 55865-55867 which are Risk only). Do not file all five.

**Attach:** `Lionel, Kenneth Resume - SALES.pdf` — base variant, rebuilt 3.9 on 11-12.

**Time: ~20 min.** Full packet inline in `areas/career/apply-queue.md`, item 1.

**Two gaps only Kenneth can close:**
- Form asks Excel + Word + PowerPoint; SALES PDF prints Excel only. Answer from what he actually uses.
- No closed sale on the page (Auctus stops at proposal). Add one if real; leave it out if not.

## (C) PDF block audit — 11 stale tailored PDFs

Tailored PDFs still at GPA 3.8 (need `bin/resume/make_all.py` re-run to fix):
- S&T (Evercore ISI).pdf
- S&T (RBC GM 2028).pdf
- S&T (RBC Conduit).pdf
- S&T (Trillium).pdf
- BUYSIDE-SELLSIDE (PE).pdf
- CAPITAL MARKETS (BNP Paribas).pdf
- DATA & AI (BBVA GTB).pdf
- BBVA GTB.pdf
- IB (Scotiabank).pdf
- MARKETS (Bank of China).pdf
- STRATEGY.pdf

**Tonight's queue — zero items blocked:**
1. Dow Jones (11-13): SALES base — ✅ clean
2. Evercore ISI S&T (11-15): tailored `S&T (Evercore ISI).pdf` stale — **use base `S&T.pdf`** ✅
3. Evercore ISI ER (11-15): BUYSIDE-SELLSIDE base — ✅ clean (the stale one is `BUYSIDE-SELLSIDE (PE).pdf`, the tailored PE variant, not the base)
4. Standard Chartered (11-15): S&T base — ✅ clean
5. SIG (11-16 est.): S&T base — ✅ clean

**Packets above the cap with open deadlines:**
- RBC 2028 GM S&T (2027-01-01): `S&T (RBC GM 2028).pdf` stale → use base `S&T.pdf` ✅
- BNP Paribas (undated): `CAPITAL MARKETS (BNP Paribas).pdf` stale → use base `S&T.pdf` ✅
- BBVA GTB Data & AI (undated): `DATA & AI (BBVA GTB).pdf` + `BBVA GTB.pdf` both stale → use base `AI FOUNDER.pdf` ✅
- Trillium (undated): `S&T (Trillium).pdf` stale → use base `S&T.pdf` ✅
- Scotiabank (undated): `IB (Scotiabank).pdf` stale → use base `IB.pdf` ✅
- All others (Berkeley 12-06, Thrive 12-11, NYL 12-31, Fox 2027-01-10, BBVA Trade Finance, Brownstone, Bridgewater): clean base variants, no issue.

**`STRATEGY.pdf` unmatched** — no open-deadline role file identified as using this tailored variant this pass. Flag before attaching.

## (D) Gates

No new sourcing, no new packets. This was a targeted triage pass: deadline confirmation + PDF block audit only. Board state unchanged from 11-12.

After submission tonight, set `applied: 2026-11-13` on `dow-jones-b2b-sales-intern-s2027.md` and log it in `areas/career/hunter/state.md`.
