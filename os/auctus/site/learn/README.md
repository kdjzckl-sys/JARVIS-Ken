# Landing page learning layer (TORQUE, Class C)

This layer answers one question: which version of the auctussystemsops.com homepage gets more owners to book and hold the free call? It runs deterministic Python only. There is no model call and no key, and nothing in it sends or publishes anything.

It has two halves, because no traffic data exists yet.

| Half | Script | What it decides | Available |
|---|---|---|---|
| Structural | `score.py`, `compare.py` | Whether a version is built better for the job: time to the ask, copy, contrast, weight | Now |
| Outcome | `learn.py` | Whether a version actually converts: booked and held calls per visit | Once visits are logged |

**There is no conversion data for any version today.** The old homepage (`18aa6d4`) shipped without an analytics tag, so its visits were never recorded and there were no bookings to attribute. Every comparison made before the outcome half fills in is structural, and the report says so at the top.

## Run it

```
py -3.14 os/auctus/site/learn/score.py <git-ref | file.html> --label LABEL   # adds a row to versions.jsonl
py -3.14 os/auctus/site/learn/compare.py old new-v1 new-v2                  # table + 2026-10-16-old-vs-new.md
py -3.14 os/auctus/site/learn/learn.py log-visits 5187b81-new-v1 312 2026-10-17 2026-10-31
py -3.14 os/auctus/site/learn/learn.py import-inbound                       # booked/held rows from inbound.jsonl
py -3.14 os/auctus/site/learn/learn.py learn                                # reports/<date>-outcomes.md
py -3.14 os/auctus/site/learn/learn.py check                                # exit 1 = capture layer dark
py -3.14 os/auctus/site/learn/test_learn.py
```

`py -3.14` is the interpreter on this box that has Playwright. If Playwright is missing, `score.py` falls back to static mode: browser fields come back null and the row records why.

- **Git refs.** A ref is exported whole with `git archive`. The exported tree's own `serve.py` then serves it in a child process, so vercel.json routes behave as they do live.
- **Port.** The server picks a free port and never uses 4100, 4101 or 8765.

## What score.py measures

- **Structural** (deterministic from the HTML):
  - Copy: total words, reading grade (Flesch-Kincaid per block), headline length, sections.
  - Calls to action: count and distinct destinations.
  - Offer framing: outcome words (time, cost, revenue, margin…) against deliverable words (automation, software, tool…).
  - Forbidden terms: "website" in visible copy, any gmail address, $2,500, and implied-client phrases.
  - The `bin/slop` score of the visible copy. bin/slop is called, never edited.
- **Browser** (Playwright, 1440x900 and 375x812, reduced motion on, after `document.fonts.ready`):
  - Words above the fold.
  - Whether a body call to action is above the fold, and its pixel offset. "Body" means not in the nav bar.
  - Call-to-action targets under 44px.
  - WCAG contrast of every text color pair actually rendered.
  - Horizontal overflow and page height.
- **Perf** (network-dependent, so treat as a hint): LCP, CLS, and bytes split into first-party, third-party, fonts and CSS. Calendly dominates the third-party bytes.

## Decision rule

1. Each version gets a visits window: Kenneth copies the count from Vercel Analytics into `log-visits`.
2. Booked, held and bought events come from `import-inbound` (Calendly bookings logged through `bin/auctus/inbound.py`) or are entered by hand with `outcome`.
3. **Decide when each live version has at least 200 visits, or on 2026-12-01, whichever comes first.** Keep the version with more **held** calls per visit. Booked counts only as a tiebreak: a booking that no-shows isn't a conversion.
4. Until then, `learn` reports INSUFFICIENT and the structural comparison is the only signal. A structural "better" is a reason to ship. It is not proof that the version converts.

Rules: a number nobody logged is unmeasured, never 0. A booking whose date falls outside every visits window is skipped and counted, never assigned to a guessed version. Firm names stay in `inbound.jsonl`; this layer keys them by hash.

## Files

- `versions.jsonl`: one scored row per version. Upserted by version id, so re-scoring replaces the row.
- `visits.jsonl` and `outcomes.jsonl`: append-only. Both are empty until traffic exists.
- `2026-10-16-old-vs-new.md`: the latest comparison report.
- `reports/`: outcome reports.
