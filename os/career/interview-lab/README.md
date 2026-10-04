# Interview lab: the S&T interview-question learning layer

**Owner:** `career` OS (OUTCRY). **Class C** for the learner (deterministic, offline, no model, no keys).
The harvest is web research run by belfort and kenny, writing only public material.

```
py learn.py --top 30        # corpus -> bank.json + evidence.md, print the top 30
py test_learn.py            # offline tests
py ../st-workbook/build.py  # rebuild the workbook; the Question Intel tab reads bank.json
```

## How it works

1. **Harvest** (`corpus/raw/*.jsonl`): one record per question *per public source*, with the exact URL.
   The same question appearing on three sites makes three records, because that repetition is the signal.
   Four lanes: real-interview reports (`belfort-reports`), prep guides and bank pages (`belfort-guides`),
   equities desks (`kenny-equities`) and rates/commodities (`kenny-rates-commods`).
2. **Learn** (`learn.py`): drops rows with no URL. Collapses the same URL + same question to one row.
   Clusters near-duplicate questions (token overlap, plus a lower bar when two questions share a concept
   such as DV01 or contango), then scores each cluster:
   - weight by source type: first-hand forum/review reports and bank pages 1.0, university 0.8, guides and books 0.6, blogs and videos 0.5
   - search-snippet-only ×0.8; older than 2021 ×0.8
   - one site is capped at 1.5, so a site repeating itself can't outvote three independent sites
   - desks outside Kenneth's picks (fx, credit) ×0.6. They stay in the bank, just ranked lower.
3. **Use**: the workbook's **Question Intel** tab, plus `evidence.md`. The gap list is what the public record
   asks that the hand-written Question Bank doesn't cover.

## The honest frame

Frequency in public sources is **not** the probability an interviewer asks a question. Forum posters
over-report the odd questions, and guides copy each other. The rank says *keeps showing up in independent
places*. It doesn't say a low-ranked question is safe to skip. Nothing here is fitted to Kenneth's own
interview outcomes. Once he has real interviews, log the questions he was actually asked, and that becomes
the first evidence that's actually his.

Desk picks (2026-10-01): cash equities, equity derivatives, delta one / program trading, rates, commodities.
