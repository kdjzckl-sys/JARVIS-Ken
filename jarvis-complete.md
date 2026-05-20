# JARVIS — system spec (living doc)

> This is the current spec for JARVIS as it exists today. It is NOT a day-1 bootstrap prompt — the system has been built. This file is living documentation: update it when conventions change, when a new agent or pipeline is added, or when reality drifts from what's written here.
>
> Last refreshed: 2026-05-20
>
> For who Kenneth is, the voice, and the standing operating rules, see `CLAUDE.md`. This document covers the architecture and conventions.

---

## 0. What JARVIS is

JARVIS is Kenneth's personal Life OS, operated through Claude Code. It runs as a markdown filesystem cohabited by Obsidian, with three thin layers on top:

1. **Attention layer (JARVIS proper)** — compass, daily notes, focus contracts, parking, area state, decisions. Short-lived state. Owns "what am I paying attention to today."
2. **Knowledge layer (wiki)** — sources, entities, people, concepts, syntheses. Long-lived claims. Owns "what is true about the world and about Kenneth."
3. **Agent layer** — 10 specialized subagents that produce output into one of the two layers above.

The split test: if removing the item in 30 days would be a relief, it goes in JARVIS; if removing it would be a loss, it goes in the wiki.

---

## 1. Folder structure (current state)

```
.
├── CLAUDE.md                    # system prompt (who Kenneth is, voice, operating rules)
├── jarvis-complete.md           # this doc — living spec
├── README.md                    # human-readable intro
├── compass.md                   # purpose layer, refreshed quarterly
├── today.md                     # current focus contract
├── inbox.md                     # throw-anything-here dump
├── memory.md                    # long-term continuity
│
├── .claude/
│   ├── commands/                # 19 slash commands (see §5)
│   └── agents/                  # 10 subagents (see §6)
│
├── areas/                       # JARVIS attention space
│   ├── cadence.md
│   ├── alt-ego/{state,parked}.md + agent state logs
│   ├── auctus/{state,parked}.md + agent state logs
│   ├── school/{state,parked}.md
│   ├── training/{state,parked}.md
│   ├── nutrition/{state,parked}.md
│   ├── finances/{state,parked}.md
│   ├── network/{state,parked}.md
│   ├── clubs/{state,parked}.md
│   ├── internships/{state,parked}.md
│   ├── family/{state,parked}.md
│   └── learning/{state,parked}.md
│
├── JARVIS/                      # Obsidian vault root (subfolder, not the repo root)
│   ├── Clippings/               # Obsidian Web Clipper drops here
│   └── wiki/                    # the second brain (see §3)
│       ├── CLAUDE.md            # wiki's own spec
│       ├── Home.md
│       ├── index.md             # content catalog
│       ├── log.md               # append-only ingest log
│       ├── raw/                 # immutable sources
│       │   ├── web/             # web clippings
│       │   ├── agents/          # subagent briefs by agent
│       │   ├── manual/          # hand-saved notes
│       │   ├── chats/           # LLM chat exports
│       │   └── assets/          # images, binaries
│       ├── pages/               # LLM-maintained wiki
│       │   ├── sources/         # one page per ingested source
│       │   ├── entities/        # companies, products, ventures
│       │   ├── people/          # humans incl. Kenneth
│       │   ├── concepts/        # ideas, frameworks
│       │   └── syntheses/       # cross-source pages
│       └── SETUP.md
│
├── queue/
│   └── clippings/               # watcher-monitored intake (see §4)
│
├── bin/
│   ├── clipping-watcher.ps1     # PS watcher script
│   ├── install-clipping-watcher.ps1
│   └── start-clipping-watcher.cmd
│
├── journal/
│   ├── daily/                   # YYYY-MM-DD.md
│   │   └── contracts/           # archived focus contracts
│   └── weekly/                  # YYYY-Www.md
│
├── decisions/                   # append-only decision log
├── research/                    # (legacy researcher output — see §6)
└── compass_archive/             # old compass snapshots
```

---

## 2. The attention layer (JARVIS proper)

**Sacred files:**
- `compass.md` — never edit directly; only `/compass refresh` modifies it.
- `decisions/` — never modify retroactively; append a new decision that supersedes.

**Append-only files:**
- `memory.md` — long-term continuity. `/wrap` appends when something is worth remembering long-term.
- `journal/daily/YYYY-MM-DD.md` — daily notes, sections: `## Top 3`, `## Blocks`, `## Log`, `## Wins`, `## Open loops`, `## Compass-serve`.
- `journal/weekly/YYYY-Www.md` — weekly reviews.

**Working files:**
- `today.md` — current focus contract (overwritten daily; previous archived to `journal/daily/contracts/`).
- `inbox.md` — capture-then-route. `/morning` and `/inbox-processor` drain it.
- `areas/<area>/state.md` — current state of each life area. Updated by `/wrap` and area-touching commands.
- `areas/<area>/parked.md` — what was in head when stepped away. Overwritten by `/park`; previous content archived to `parked_archive.md`.

**Area state logs (agent-output):**
- `areas/auctus/<agent>/state.md` for mercedes, bmw, aston
- `areas/alt-ego/<agent>/state.md` for bugatti, ferrari
- One-line dated entries per run, append-only.

---

## 3. The knowledge layer (wiki)

The wiki lives at `JARVIS/wiki/` and is also the Obsidian vault root. It has its own operating spec at `JARVIS/wiki/CLAUDE.md` — read that before doing anything inside `wiki/`.

### Three sub-layers

1. **`raw/`** — immutable sources. Read from, never modify.
   - `raw/web/` — Obsidian Web Clipper drops here
   - `raw/agents/<agent>/` — subagent briefs (one file per run, see §7)
   - `raw/chats/` — exported LLM conversations (low-trust by default)
   - `raw/manual/` — hand-saved notes, transcripts, podcast notes
   - `raw/assets/` — images, binaries

2. **`pages/`** — LLM-maintained wiki. Created and updated via `/ingest`.
   - `pages/sources/` — one page per ingested source (summary, key claims, connections)
   - `pages/entities/` — companies, products, organizations, books, software, datasets
   - `pages/people/` — humans
   - `pages/concepts/` — frameworks, theories, mental models
   - `pages/syntheses/` — cross-source pages (comparisons, theses, answers worth keeping)

3. **`CLAUDE.md`** — the schema. Co-evolves with the wiki.

### Meta-files at wiki root

- `Home.md` — front door, hand-curated jump-off points
- `index.md` — content catalog (updated every ingest)
- `log.md` — chronological, append-only ingest record

### Routing (where new sources land)

| Source type | Destination |
|---|---|
| Web Clipper article | `raw/web/` |
| Subagent brief from `/dispatch` | `raw/agents/<agent>/` |
| `/deep` research output | `raw/agents/researcher/` |
| Hand-saved notes, transcripts | `raw/manual/` |
| LLM chat exports | `raw/chats/` |

For full wiki conventions — frontmatter, linking with `[[wiki-links]]`, ingest workflow steps, lint workflow, the LLM-source low-trust rule — see `JARVIS/wiki/CLAUDE.md`.

---

## 4. The clipper pipeline

Web Clipper or manual drops land in `queue/clippings/`. The clipping-watcher PowerShell script (`bin/clipping-watcher.ps1`) monitors that folder and, on each new file:

1. Triggers the `clipper` subagent to draft a 2–5 bullet brief (reads the raw file plus `wiki/index.md` for context).
2. Surfaces the brief to Kenneth for approve/skip.
3. On approval, `/ingest` runs the full wiki §4 ingest workflow on the source — creates the source page, updates touched entities/concepts, appends to `log.md`, updates `index.md`.

Install with `bin/install-clipping-watcher.ps1`. Start with `bin/start-clipping-watcher.cmd`.

---

## 5. Slash commands (19 currently)

Organized by purpose. Each command's source-of-truth is its file at `.claude/commands/<name>.md`.

### Daily ritual
- **`/morning`** — read compass → memory → inbox → today's daily note → last 3 daily notes → every `areas/*/state.md` → `cadence.md`. Output: compass check, today's blocks, top 3, what aged badly, what you're avoiding, one open loop, focus contract.
- **`/wrap`** — end-of-day. Park open loops, update area state, log decisions, ask "did today serve the compass?", append to memory.md if worth long-term recall, draft tomorrow's top 3.
- **`/weekly`** — Sunday review (Sunday-only; warns otherwise). Score each area three ways: output 1–5, compass-serve (hold/drift/advance), intent hit-rate. Surface drift watch signals. Propose next week's themes.
- **`/focus`** — generate today's focus contract. Standalone or as final step of `/morning`. At most 3 ON areas; OFF areas require specific return dates.

### Compass layer (purpose)
- **`/compass`** — default prints current compass + cadence-defends-compass check. `/compass refresh` runs the load-bearing ritual (60–90 min): six questions, push back on platitudes, force concreteness.

### Cadence layer (structure)
- **`/cadence`** — read `cadence.md` vs `compass.md`. Three checks: bet allocation, non-negotiable protection, total-hours sanity (>70 = optimistic). Surface gaps; Kenneth decides changes.

### Intent layer (blocks)
- **`/intent <block>`** — three questions: outcome, worth-it-condition, what-not-doing. Under 60s when in flow.
- **`/block-end`** — close the most recent block. Did you hit the outcome? Anything mid-thought to park?

### Capture and route
- **`/capture <text>`** — route a thought to the right file with a one-line "why this lives here."

### Knowledge and research
- **`/deep <question>`** — spawn the researcher subagent.
- **`/dispatch <agent>`** — fan to mercedes / aston / bugatti / ferrari / etc. in parallel.
- **`/ingest <path>`** — wiki ingest workflow (creates source page, updates touched pages, log + index).

### State management
- **`/park <area>`** — five-question dump (what about to do / what's worrying / almost forgot / threads / anything else). Archive previous `parked.md`, overwrite with new dump. Close with a direct off-switch.
- **`/resume <area>`** — read `parked.md` + `state.md` + recent daily notes. Output: where you left off, what was on your mind, current area state, first concrete action. Never wall-of-text.

### Decision and coaching
- **`/decide <topic>`** — walk a decision: call, options, costs, gut, choice, what would change our mind. Save to `decisions/`.
- **`/coach`** — Socratic mode. No file output. Push back on weak answers.

### System
- **`/onboard`** — orientation pass over the JARVIS repo (CLAUDE.md, compass, memory, area states).
- **`/new-skill`** — author a new skill or slash command, walks Kenneth through the shape.
- **`/worktree`** — isolated git worktree for risky/parallel work.

Plus Claude Code system-level skills available globally: `/loop`, `/schedule`, `/run`, `/verify`, `/simplify`, `/update-config`, `/init`, `/review`, `/security-review`, `/claude-api`, `/keybindings-help`, `/fewer-permission-prompts`.

---

## 6. Subagents (10 currently)

Dispatch to the specialist whose lane fits the work. Use general-purpose for catch-all. Source-of-truth for each agent's behavior is its file at `.claude/agents/<name>.md`.

### General-purpose

- **`inbox-processor`** — reads `inbox.md`, classifies each item (task / idea / person / decision / link), proposes a destination. Waits for confirm before moving.
- **`ford`** — Kenneth's personal researcher. Four modes (pulse ≤5 sources / litreview 8–15 / dossier deep file / concept for learning-shaped output). Wiki-first lookup, then web. Designed to build the knowledge graph — every brief connects to or proposes wiki pages. Output: `JARVIS/wiki/raw/agents/ford/<slug>.md`. Called by `/deep`.
- **`nissan`** — turns rough notes into Kenneth-voiced output (emails, docs, pitch sections). Three discipline rules: AI-tell blacklist, length discipline (cold outreach <100 words), strategic-variants-when-stakes-are-high (variant A conservative, variant B assertive — not stylistic variants). **Output is inline by default, NOT wiki** — writing output is usually transient and shipped externally.
- **`kenny`** — Kenneth's quantitative finance agent. Walks finance math step-by-step. **Stays current via live news pulls** (Bloomberg, WSJ, Yahoo Finance, Reuters, FT, CNBC, Fed/Treasury/BLS) for any market-sensitive question — does not answer rate-sensitive or earnings-sensitive questions from training data. Coverage: DCF/NPV/IRR, WACC, comps, CAPM, portfolio theory, options, credit analysis, FX, fixed income, real-estate cap rates, M&A accretion-dilution, LBO modeling. **Inline output by default**; on request, writes to `JARVIS/wiki/raw/agents/kenny/<slug>.md` for durable analyses.
- **`clipper`** — drafts 2–5 bullet briefs from new clippings in `queue/clippings/`. Triggered by the clipping-watcher pipeline.

### Auctus (consulting business)

- **`mercedes`** — industry-agnostic research. Three-bucket gap framework: **make-more** (revenue gains) / **save-time** (compress recurring work) / **tooling** (MISSING vs BROKEN). Exactly one bucket per gap, no dual-tag. No pre-filter on Auctus-fit — surfaces every workflow-grade gap; flags fit in a separate callout at the end. Always names a recommended wedge.
- **`bmw`** — lead-gen. Builds account lists from state regulator PDFs / SEC EDGAR / industry associations / Crunchbase. Sorts next-pass lists by tech-stack cohort (EHR/CRM/ERP), not geography. Title-family logic (DM seat is one job whether called COO / Executive Director / Director of Operations / Executive Administrator / Managing Partner). Output: brief + sibling CSV for Hunter/Apollo upload.
- **`aston`** — marketing. Persuasion psychology (Cialdini, Kahneman, status vs avoidance games, JTBD). Platform conventions per channel (LinkedIn / X / Email / Instagram each have distinct norms). Three angles per campaign, mechanism named in why-these-work, pick + alternate-use framing.

### Alt. Ego (gamified persona app)

- **`bugatti`** — research. Consumer AI + persona + adjacent VC landscape (AI companions, social-AI, creator-monetization, wearables). Three-bucket findings framework: **competitive threat** / **fundraising data point** / **product+positioning insight**. Two modes: **default** (findings + Alt. Ego implications) and **neutral** (landscape research only, no strategic framing). Structured JSON in every brief (rounds, investor_moves, ranks, optional category_size / regulatory_state).
- **`ferrari`** — marketing. Cross-platform: Instagram / TikTok / YouTube Shorts / X / Reddit. Two modes: **analyze** (live-ingest competitor presence and decode) and **create** (draft concepts at top/mid/bottom funnel). Live-ingest acknowledges native social URLs wall WebFetch — routes through third-party analytics scrapers (socialpruf, socialblade, viral.app), WebSearch result-snippet leakage, case-study journalism, founder blogs. Falls back to Kenneth's authenticated Web Clipper for caption/visual decode. Maintains a rolling 90-day reference list of breakout startups, refreshed every run.

### Agent lane summary

| Need | Use |
|---|---|
| "What's happening in industry X for Auctus?" | mercedes |
| "Find me named DMs at 15 practices" | bmw |
| "Draft LinkedIn content for this offer" | aston |
| "What's the AI companion VC landscape look like?" | bugatti |
| "How is competitor X doing across social?" | ferrari |
| "Research this general question / build my knowledge of X" | ford (or `/deep`) |
| "Walk me through this DCF / portfolio / LBO question" | kenny |
| "Turn these rough notes into a clean email" | nissan |
| "Process inbox.md" | inbox-processor |
| "Brief this new clipping" | clipper (via watcher) |

### Operational constraints

- **Agent registry is cached at session start.** Adding a new agent file or renaming an existing one (`researcher` → `ford`, `financial-analyst` → `kenny`, etc.) does NOT make the new name invokable in the current Claude Code session. The session must be restarted before the new name shows up in the available-agents list. Confirmed empirically on 2026-05-20 during the `researcher`/`writer`/`financial-analyst` → `ford`/`nissan`/`kenny` rename: deleted files still appeared in the registry; new files didn't.
- **Agent-rename workflow checklist** (so a future rename doesn't leak references):
  1. Write the new `.md` file at `.claude/agents/<new-name>.md`.
  2. Delete the old `.md` file.
  3. Update every command file in `.claude/commands/` that invokes the old name (e.g., `deep.md` calls `ford`).
  4. Update `jarvis-complete.md` §6 (agent list) and §7 (frontmatter table).
  5. Update `JARVIS/wiki/raw/agents/README.md` (folder list).
  6. **Restart the Claude Code session** before testing.
- Slash commands and skills appear to be hot-reloaded each turn (the harness re-scans `.claude/commands/` and the skills list on every prompt). Only the agent registry needs a session restart. If a slash-command change doesn't take effect, that's worth verifying — but in practice, command edits land immediately.

---

## 7. Agent output conventions

Every venture agent (mercedes/bmw/aston/bugatti/ferrari) follows the same contract — they write the file directly. ford follows the same path/frontmatter spec but returns the brief as text in its final message; the parent agent (JARVIS) saves it (the harness denies subagent writes into the wiki). nissan is exempt (output is transient). kenny follows on request.

### Path

`JARVIS/wiki/raw/agents/<agent>/YYYY-MM-DD-<slug>.md`

- Slug: lowercase-kebab, short, topic-led. Examples: `2026-05-19-healthcare`, `2026-05-20-cluely-cross-platform`.
- One file per run. Sources go inline at the bottom in a `## Sources` section — never a separate `sources.md`. BMW is the only agent that writes a sibling file (CSV for outbound tooling), with the same slug.

### Frontmatter (minimum)

```yaml
---
agent: <name>
query: <user's question or campaign topic, one line>
date: YYYY-MM-DD
[agent-specific fields]
---
```

Agent-specific frontmatter fields (current):

| Agent | Required fields |
|---|---|
| mercedes | `industry`, `sub_segment` |
| bmw | `industry`, `sub_segment`, `geo`, `size_band`, `pitch`, `leads_delivered`, `top_signal`, `csv` |
| aston | `platform`, `audience`, `offer`, `cta`, `angle_picked`, `angle_alternates` |
| bugatti | `mode` (default\|neutral), `scope`, `top_finding` |
| ferrari | `mode` (analyze\|create), `platforms`, `subject`, `top_finding`, `ingest_diagnostic` |
| ford | `mode` (pulse\|litreview\|dossier\|concept), `top_finding`, `connects_to` |
| kenny (on request) | `subject`, `output_type` (dcf\|comps\|wacc\|capm\|portfolio\|options\|credit\|fx\|fixed-income\|real-estate\|accretion-dilution\|lbo\|other), `top_number`, `sensitivity_driver`, `data_freshness` |

### State log split

The brief lands in the wiki. The state log appends a one-line dated entry to `areas/<venture>/<agent>/state.md` (JARVIS attention space, NOT wiki). Append-only — never rewrite the file.

### Ingest closing line

Every agent ends its report with:

`Brief landed at wiki/raw/agents/<agent>/<slug>.md — ready to /ingest when you want it processed.`

### PDF fallback rule

If a primary-source PDF can't be parsed by WebFetch (SEC EDGAR Form D, AMA survey, MGMA report, etc.), fall back to a credible secondary citation and mark the claim for next-pass verification in the brief's "Next pass" section. **Don't drop the claim, and don't pretend you read the primary.**

### Never-fabricate rule

If the data source is gated (login wall, 403, archive.org blocked), say so explicitly in the brief. Name what was blocked, what you reached via workaround, and what's missing. A short, honest brief beats a long, hallucinated one. Ferrari's `ingest_diagnostic` frontmatter block is the canonical pattern for documenting this.

### Drift-promotion pattern

When an agent unprompted does something useful that isn't in its spec — Bugatti added `category_size` and `regulatory_state` JSON keys; Ferrari added an `ingest_diagnostic` frontmatter block; BMW caught that tech-stack cohort beats geography on second pass — promote the drift into the spec on the next iteration. Drift that improves output gets codified; drift that defeats the framework's intent gets tightened back.

### Three-bucket framework (when applicable)

Mercedes (make-more / save-time / tooling) and Bugatti (threat / fundraising / product) both use a three-bucket framework: every finding belongs to exactly one bucket, no dual-tagging, drop if it doesn't fit. This is a generalizable pattern — apply when the work has a natural trichotomy that prevents grab-bag output.

---

## 8. The two-webs ingest routing rule

When a brief from a venture agent gets ingested via `/ingest`, the first link in the source page's `## Connections` section is the venture entity:

| Agent folder | First Connections link |
|---|---|
| `mercedes`, `bmw`, `aston` | `[[auctus-systems-and-ops]]` |
| `bugatti`, `ferrari` | `[[alt-ego]]` |
| `deep`, `researcher` | normal routing — link only what the content touches |

**Enforced on every ingest, not a guideline.** The venture entity stays the spine of the wiki even as briefs proliferate. New entities or concepts spun out from a brief also link back to the venture entity, so the web stays connected through every node, not just the source page.

Canonical rule lives at `JARVIS/wiki/raw/agents/README.md`.

---

## 9. Drift watch

Track three signals weekly, surface in `/weekly` as one line each, no editorializing:

1. Days where the top 3 didn't include compass work.
2. Blocks where intent and output diverged.
3. Non-negotiables (from compass) that were violated.

---

## 10. How to maintain this doc

This file is living documentation, not a one-shot prompt. Update when:

- A new agent is added → §6 agent list, §7 conventions if it diverges from the standard
- A new slash command is defined → §5 command list
- An agent convention changes (output path, frontmatter, format) → §7
- A new layer or pipeline is added (like the clipper pipeline was) → §0 architecture + dedicated section
- A convention turns out to be wrong or aspirational → update to match reality, not the other way around

When in doubt about whether something belongs here: if removing it would break someone's ability to reproduce, extend, or operate JARVIS, it belongs. If not, leave it out.

The day-1 bootstrap content (the original "create the folder structure, write CLAUDE.md, write each command file" instructions) is preserved in git history. This file is the spec going forward.
