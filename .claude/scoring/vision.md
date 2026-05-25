# Vision scoring rubric

> Used by `bin/agents/_score.ps1` (per-run, floor 12/20) and the autoresearch loop (ceiling 18/20) to grade Vision briefs. Same four dimensions as Ford, tuned for technical/security material.

## Specificity (1-5) — primary technical sources
- **5**: ≥5 primary sources (specs, RFCs, official docs, source code, CVE/NVD advisories, NIST/OWASP, papers), each with URL/citation. Versions and dates named for security claims.
- **4**: 3-4 primary sources.
- **3**: 1-2 primary sources, rest trade/secondary.
- **2**: Mostly blog/Stack-Overflow-tier sources; security claims unbacked by spec/source.
- **1**: No primary sources, or claims with no citation.

## Novelty (1-5) — beyond a tutorial
- **5**: Surfaces a mechanism, failure mode, or connection that wouldn't appear in the standard intro tutorial or the first Google result for the topic.
- **4**: Mostly standard, one genuinely fresh angle.
- **3**: Standard treatment with hedging.
- **2**: Reads like the topic's official "getting started" page.
- **1**: Pure surface skim.

## Actionability (1-5) — stack fit + knowledge graph
- **5**: The "applies to Kenneth's stack" section names a concrete surface (Alt. Ego auth / Supabase RLS / a Streamlit deliverable / JARVIS hooks) with a specific action or watch-item; links to ≥3 existing wiki entities; flags ≥1 new entity worth a page.
- **4**: 2 of the 3 above.
- **3**: 1 of 3 — usable but loosely connected.
- **2**: Abstract knowledge, no stack tie-in and no graph linking.
- **1**: No synthesis, no application, no links.

## Voice-fit (1-5) — answer up front, never speculates without flagging
- **5**: One-paragraph answer delivers the verdict/mechanic in plain language; how-it-works and application below; every inference tagged `(inference)`, every LLM-only claim tagged; versions cited for security claims.
- **4**: Strong answer-first; one slip on speculation tagging or a missing version.
- **3**: Answer is OK but partly buried; speculation untagged.
- **2**: Reader has to extract the answer from exposition.
- **1**: Wandering; no clear verdict; folklore stated as fact.
