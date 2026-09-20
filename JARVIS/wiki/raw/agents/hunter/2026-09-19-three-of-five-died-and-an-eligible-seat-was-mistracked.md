---
agent: hunter
date: 2026-09-19
mode: scan
area: career
queue_live: 5
submitted_to_date: 0
---

# Hunter — 2026-09-19 — three of five queue items died, and an eligible seat had been mis-tracked for six weeks

Full board state: `areas/career/state.md`. Action file: `areas/career/apply-queue.md`.

## The headline

**The 09-18 pass did not run, and three of the five queue items died in the gap.**

- **Dorm Room Fund (89) expired unactioned** on 09-17 — item 1 for four consecutive passes. Second
  85+ role to die this way after Pear VC (2026-08-09). Both blocked on the same missing artifact:
  one investment pick.
- **JPMorganChase edYOU (84) closed** — its page now reads *"Registration is closed."* It publishes
  no date and never did, so the 09-18 estimate can now never be confirmed or refuted.
- **Prudential FIP (75) was pulled from Prudential's own index six days before its published date.**

## The find

**American Express runs two near-identical requisitions.** 26011907 (grad Dec 2027–Jun 2028) is
class of 2028. **26011904 — "2027 *Sophomore* Finance" — requires Dec 2028–Jun 2029, which is his.**
The board has tracked the first since 2026-08-03 as `eligible: no`, correctly scored, **wrong
requisition**, under a filename naming the second.

An eligible 81-scoring NY seat sat unscored for six weeks and surfaced with **11 days left**. It is
now in the queue with a reviewed packet and ATS PASS at 40.0% coverage — the highest on the board.

> **The class-year check was performed correctly, against the wrong requisition.** When an employer
> runs a sophomore track and a junior track of one programme, enumerate both by requisition ID.

## Method notes worth keeping

- **A 403 proves nothing without a control.** Prudential was called closed only because two sibling
  requisitions on the same endpoint returned 200 in the same run, and the search index returned 11
  controls while returning 0 for that req.
- **Verisk and Amex are Oracle Recruiting, not Workday.** Their end-dates are stored UTC and land
  ~03:55 the next day — do not "correct" Amex to 10-01.
- **`futurefounders.com` 403s identically at `/fellowship/` and its own homepage** — a domain-wide
  bot wall, not URL drift.
- **Underscore VC's "Apply by 9/25" carries no year** and sits on a page self-describing as the
  2025-2026 cycle. The board's estimate matching it is coincidence, not corroboration.

## The reviewer pass caught real defects — and produced four false ones

All three reviewed packets came back blocked on genuine findings (an unsupported sales claim, a
differentiator premised on choosing a company the posting *assigns*, an invented causal attribution,
and an omitted "publicly available sources only" rule).

**But four findings were false, and all four trace to one cause:** hunter hands the reviewer a
hand-summarised fact list, so a resume line missing from the summary looks fabricated. All four
flagged claims are verbatim in `bin/resume/content.py`. **Fix: ship the content.py block verbatim.**

## The number

**37 packets drafted · 0 submitted · 11 passes.** Nothing is blocked on hunter. All five queue items
are blocked on one click each. Churchill closes in four days.
