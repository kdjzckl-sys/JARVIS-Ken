# raw/agents/

Subagent research output lands here. One subfolder per agent.

- `mercedes/` — Auctus research agent (real estate, IB, construction, energy)
- `aston/` — Auctus marketing agent (LinkedIn + social content)
- `bugatti/` — Alt. Ego research agent (startup + VC landscape)
- `ferrari/` — Alt. Ego marketing agent (Instagram, GTM theory)
- `deep/` — output from the `/deep` researcher skill (structured briefs with citations)
- `researcher/` — generic web-search briefs not tied to a venture

Filename: `YYYY-MM-DD-<short-slug>.md`. Each file is a normal markdown brief — frontmatter optional but encouraged (`agent`, `query`, `date`).

After a brief lands here, tell JARVIS "ingest `raw/agents/<agent>/<file>`" and the standard ingest workflow runs. The brief becomes a source page in `pages/sources/` and the entities/concepts it touches get updated.
