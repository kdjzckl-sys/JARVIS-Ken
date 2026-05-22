# BMW scoring rubric

> Used by `bin/agents/_score.ps1` to grade BMW briefs after each autonomous run. Floor: 12/20.

## Specificity (1-5) — target list quality
- **5**: 25 named companies with HQ city, employee count, and a one-line "why this account fits the gap." Decision-maker named (full name + LinkedIn URL) for ≥20 of them.
- **4**: 25 companies named, decision-makers identified for 10-19.
- **3**: 15-25 companies, decision-makers spotty.
- **2**: Generic company list; no decision-makers.
- **1**: Companies named in category only ("mid-market manufacturers in NJ").

## Novelty (1-5) — beyond a Crunchbase scrape
- **5**: Surfaces accounts that wouldn't appear in a default Crunchbase / Apollo filter — e.g., picked up from a recent acquisition announcement, regulatory filing, hiring spike.
- **4**: 5+ accounts non-obvious; rest are standard.
- **3**: Mostly the standard list.
- **2**: Standard list with weak novelty.
- **1**: Pure default Crunchbase filter output.

## Actionability (1-5) — buying signals
- **5**: At least 10 of the 25 accounts have a named buying signal (recent funding, new hire in target role, public RFP, technology migration).
- **4**: 5-9 signals named.
- **3**: 2-4 signals.
- **2**: One signal mentioned.
- **1**: No buying signals at all.

## Voice-fit (1-5) — CSV cleanliness
- **5**: Sibling CSV is well-formed: headers consistent, no encoding artifacts, fields populated. Importable to a CRM without manual cleanup.
- **4**: CSV mostly clean; minor field gaps.
- **3**: CSV needs ≤30 min cleanup.
- **2**: CSV needs significant cleanup.
- **1**: No CSV, or unreadable CSV.
