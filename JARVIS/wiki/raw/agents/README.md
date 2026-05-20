# raw/agents/

Subagent research output lands here. One subfolder per agent.

- `mercedes/` — Auctus research agent (industry-agnostic; three-bucket gap framework: make-more / save-time / tooling)
- `bmw/` — Auctus lead-gen agent (target lists, named DMs, buying signals; brief + sibling CSV)
- `aston/` — Auctus marketing agent (LinkedIn + social, persuasion psychology, mechanism-not-category framing)
- `bugatti/` — Alt. Ego research agent (consumer AI + persona + adjacent VC landscape; three-bucket findings: threat / fundraising / product)
- `ferrari/` — Alt. Ego marketing agent (cross-platform: IG / TikTok / YT Shorts / X / Reddit; live-ingests competitor presence and decodes)
- `ford/` — Kenneth's personal researcher (four modes: pulse / litreview / dossier / concept; wiki-first lookup; designed to build the knowledge graph). Called by `/deep`.
- `kenny/` — Kenneth's quantitative finance agent (inline by default; saves durable models — DCF, comps, LBO, credit, etc. Stays current via live news for market-sensitive questions). Folder populates conditionally.
- `nissan/` — writer (inline by default; folder populates conditionally only for load-bearing pieces — founder essays, reusable pitch sections).
- `ultron/` — security + secure-coding agent (two modes: audit / build). Audit mode saves pre-deploy security reviews of Auctus, Alt. Ego, JARVIS, and personal infra; build mode is inline pair coding. Folder populates only in audit mode.
- `extro/` — LinkedIn networking agent (1:1 layer between aston's posts and bmw's lists). Maintains a relationship CRM in `areas/network/contacts/`. Folder here populates only for campaigns and weekly review recaps.

## Two webs — hard ingest rule (see `../../CLAUDE.md` §7a)

Briefs split into two webs by the venture the agent serves. **Enforced on every ingest, not a guideline.**

| Agent folder | First link in the source page's Connections |
|---|---|
| `mercedes`, `bmw`, `aston` | `[[auctus-systems-and-ops]]` |
| `bugatti`, `ferrari` | `[[alt-ego]]` |
| `deep`, `researcher` | normal routing — link only what the content touches |

Don't reason about whether the content "really" fits the venture — the agent already decided that by being the one Kenneth ran. New entities or concepts spun out from a brief also link back to the venture entity so the web stays connected through every node, not just the source page.

## Filename and frontmatter

Filename: `YYYY-MM-DD-<short-slug>.md`. Each file is a normal markdown brief — frontmatter optional but encouraged (`agent`, `query`, `date`, plus any agent-specific fields like `industry` or `sub_segment`).

## Ingest

After a brief lands here, tell JARVIS "ingest `raw/agents/<agent>/<file>`" and the standard ingest workflow runs. The brief becomes a source page in `pages/sources/`; the venture entity gets the source-id added to its `sources` frontmatter and to its `## Agent research feeds` section.
