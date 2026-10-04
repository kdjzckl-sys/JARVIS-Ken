# Firm intel: the per-firm data learning layer

**Owner:** `career` OS (OUTCRY). **Class C** for the learner (deterministic, offline, no model, no keys).
The harvest is web research written as cited JSONL. Only public material goes in the corpus.

```
py learn.py ubs        # firms/ubs/corpus/*.jsonl -> facts.json + DOSSIER.md
py learn.py --all
py test_learn.py
```

## Layout

```
firms/<slug>/firm.json        name, match regex, stale_days, exclude_contacts, thesis
firms/<slug>/corpus/*.jsonl   one cited claim per line, one file per harvest lane
firms/<slug>/facts.json       compiled: rows + network + meta  (generated)
firms/<slug>/DOSSIER.md       the read                         (generated, don't hand-edit)
```

Corpus row: `{id, category, claim, value, unit, period, as_of, source_url, source_type, confidence, interview_use}`.

## Rules the learner enforces

- **No URL, no row.** Bad JSON and duplicate claims are counted and dropped, not silently kept.
- **Volatile goes stale.** Rows tagged `financials`, `leadership`, `capital`, `rankings` or `recruiting` older than
  `stale_days` (or undated) print **VERIFY**. A row pinned to a closed period (`2Q26`, `FY25`, `9M25`) is exempt: that
  number never changes. Its risk is being quoted as the latest print, so the period prints beside the value.
  History and integration milestones don't go stale.
- **Sort:** confidence first, then recency. Forum and Glassdoor claims come in as `low` unless corroborated.
- **Your way in** is computed, not written: CRM contacts whose `firm:` line matches (current), CRM files that mention
  the firm anywhere (alumni, incoming hires, with the matching snippet), and 1st-degree LinkedIn connections from the
  newest export via `bin/network/linkedin_graph.py`. The match is a case-sensitive word regex on purpose. Lowercase
  `ubs` once matched "s**ubs**idiary" and put a Regions Bank VP on a UBS email pattern.

## Adding a firm

Copy `firms/ubs/firm.json`, change `name` and `match`, have a research agent write `corpus/*.jsonl` in the row shape
above, and run `py learn.py <slug>`. `st-workbook/banks_content.py` stays the one-row summary per bank. This layer is
the deep version for the firms worth a superday.
