# bmw nightly worker brief — 2026-10-28 — Accounting (NJ/NY)

## Lane spec (verbatim from bin/loops/nightly-vertical.py)

```
NIGHTLY VERTICAL: Accounting
slug           : accounting
weekday        : Wednesday
sub-segments   : regional CPA / tax / audit / advisory firms
size band      : $5M-$250M revenue, 25-600 headcount   (Kenneth's 2026-08-27 override - see header)
geo            : NEW JERSEY / NEW YORK ONLY - hard gate, non-negotiable
DM title family: Managing Partner, Managing Member, CEO, COO, Firm Administrator, Director of Operations, Controller

PRIMARY SOURCES (sweep in this order):
  1. Accounting Today M&A coverage (accountingtoday.com) - dated, named, weekly
  2. CPA Practice Advisor mergers-acquisitions section
  3. ROI-NJ and NJBIZ finance sections
  4. NJCPA member and classified directories (njcpa.org)
  5. NJBIZ annual Top NJ Accounting Firms ranking table

LANE NOTE:
  Highest-yield lane in the whole rotation and the reason the rotation exists. The NJ/NY accounting M&A wave publishes a dated, named integration signal almost weekly. A merger IS the buying signal: two workpaper conventions, two client-file systems, two staffs. Screen hard for a PE sponsor - a sponsor-backed firm usually has a transformation function, which is a no-in-house-AI-team disqualifier.

DEDUPE CORPUS: 66 BMW CSVs, 1356 unique companies + 1424 deals.json
```

## Your instruction

Build a verified NJ/NY target list for the vertical above. Sweep the listed primary sources in order. Find the decision-maker by title family, get a real phone, cite a dated buying signal per lead. Ship what clears the gate — do not pad to a count.

## Context: this lane is nearly mined out. Read this before searching.

This is the 9th sweep since 2026-08-27. ~60 firms have shipped and ~125 are settled cuts. Last two passes: 1 lead (10-14), 1 lead (10-21). The May–Oct 20 2026 window of Accounting Today + CPA Practice Advisor M&A coverage has ALREADY been swept end to end. **Do not re-sweep it.** Tonight's yield comes only from (a) what's new since 2026-10-20, and (b) specific re-check items below. Zero is an acceptable, useful answer. Stop early when your slice is exhausted. Keep tool calls lean; budget is tight.

## Hard disqualifiers (check FIRST, before any DM hunt; they're cheap)

- **PE / platform membership.** Check each firm for: Crete Professionals Alliance / Current, Cobepa (Sax), Rallyday (Insero), Summit (UHY), H.I.G. (HBK), Audax, Ascend, Investcorp (PKF O'Connor Davies), Further Global / Armanino, TowerBrook (EisnerAmper), Blackstone (Citrin Cooperman), Apax/Grant Thornton, Hellman & Friedman (Baker Tilly), Parthenon (Cherry Bekaert), Lightyear (Aprio), New Mountain (Citrin earlier / Andersen), Bregal, Alpine (Springline, Prosperity), Doeren Mayhew platform, Windsor Path, Prosperity/FHHP, Unity Advisory. Any sponsor-backed parent = CUT.
- **Absorbed / acquiree** (the selling firm no longer runs its own ops) = CUT. The ACQUIRER is the lead, only if independent and in band.
- **Out of band**: <25 or >600 headcount; Top-25 nationals (Withum, Marcum/CBIZ, Baker Tilly, CohnReznick, Bonadio, Mazars/Forvis, EisnerAmper, Citrin, Grassi, PKF OD, Sax) = CUT.
- **Sells AI services as a core line or has an in-house AI/transformation team** = CUT.
- **Footprint**: HQ (not a branch) must be NJ or NY.

## Settled cuts and already-shipped (do not return these)

Shipped/corpus: Wiss & Co, RLN US, Presti & Naegele, Smolin Lupin, Botwinick, DeSantis Kiefer Shall & Sarcone, BKC CPAs, EOS Accountants, Schultheis & Panettieri, WatsonRice, Mitchell & Titus, hfco, Holman Frenia Allison, WilkinGuttenplan, Mercadien, KRS, Grassi, BST/Gallagher Flynn, Curchin, FustCharles, Firley Moran, Nisivoccia, Goldstein Lieberman, Alloy Silverstein, CTBK.
Settled cuts: Donohue Gironda, Dorfman Abrams Music, Ford Scott, Anchin, Raich Ende Malter, Janover, Albrecht Viggiano, Loeb & Troper, Fazio Mannuzza, Leaf Saltzman, Gettry Marcus, Nussbaum Yates, Buchbinder Tunick, Schulman Lobel, Margolin Winer, Rosen Seymour, WMKG, EFPR, Marvin & Co, Cusack, West & Co, Tronconi Segarra (Ascend), Pattison Koskey (UHY), CMJ/Cruden (UHY), Bailey Carr, Bahgat (Doeren Mayhew), WFFA (Windsor Path), Barb (Crete), Bowers, RRBB (Crete), AVZ, Sternbach & Rose (absorbed into RLN), Insero, Bonadio, Prosperity, FHHP, Tronconi.

**Dedupe tool (MANDATORY before returning any company):** from `C:/Users/lionelke/Downloads/JARVIS` run
`python runtime/bmw-1028/dd.py "<Company Name>"` — `DUP?:` means likely corpus hit; read the matched names and cut if it's the same firm (false positives on generic words like "Heritage" are possible; say which).

## Gate (every returned lead clears ALL)

1. HQ in NJ or NY (firm site / NJCPA / state registration), not a branch.
2. Alive, independent, not absorbed; PE screen done (say what you checked).
3. 25–600 headcount (state number + source; firm team page counts are fine).
4. Named DM in the title family, seniority confirmed, ≥2 independent sources (firm leadership page + press/NJCPA/LinkedIn snippet/state board). Otherwise mark `single-source`.
5. Phone: a real number seen on a real page. DM direct = `verified`; firm main line = `main-line`. NEVER construct or pattern-guess. No number → don't return the lead.
6. Signal: dated and sourced (merger/acquisition as acquirer, new MP/COO/firm administrator, ops/IT/innovation job posting with date, office move/expansion, new practice line). None → return only if otherwise strong, marked `name-only (no signal)`.
7. Email / LinkedIn: only if actually seen on a page. LinkedIn = DM's personal `/in/` URL seen in a real result, never constructed. Otherwise blank.
8. Ran dd.py — clean.

Do not write any files into the JARVIS repo. Return results as text only.

## Return format (text only)

For each lead that clears, one block:

```
COMPANY: <legal name>
CSV: company|industry|hq_city|hq_state|revenue_band|headcount|decision_maker_name|title|phone|phone_confidence|linkedin_url|email_pattern|email_confidence|signal|signal_source|signal_date|fit|signal_score|reachability|notes
EVIDENCE: <URLs proving HQ + independence, DM (2 sources), phone source, signal source>
```
industry = `Accounting`. fit/signal_score/reachability are 1–5.

Then a FUNNEL line (sourced → cleared → returned) and one line per cut with reason (dup / PE / absorbed / out of band / footprint / no DM / no phone / no signal / sells AI).
