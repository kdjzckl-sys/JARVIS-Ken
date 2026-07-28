# Legend — vault color system

One hue, one lane. The color tells you what a file *is* before you read its name — in the file explorer, in graph view, and on tags.

Rendered colors come from the `jarvis-color-system` CSS snippet (Settings → Appearance → CSS snippets). Graph colors come from Settings → Graph view → Groups. Both are already on.

---

## The four families

| Family | Reads as | Why |
|---|---|---|
| **Gold** | Command deck | The files that steer everything else. Sacred. |
| **Warm + saturated** | Work you own | Areas, goals, decisions — things with your name on them. |
| **Cool cyan** | Knowledge | The wiki. Claims about the world, not tasks. |
| **Slate / dim** | Infrastructure + raw | Present, but should never pull your eye. |

---

## Full key

### Command deck — gold
<span class="jc-sw jc-command"></span> `compass.md` · `memory.md` · `today.md` · `inbox.md` · `legend.md` · `areas/_chairman/`
Compass carries a ◆ marker. It is never edited directly — only `/compass refresh` touches it.

<span class="jc-sw jc-money"></span> `areas/finances/` — pale gold. The money lane, sibling of command.

### Time and intake — blue
<span class="jc-sw jc-journal"></span> `journal/` — daily notes, weekly reviews, the learned ledger. **19 notes.**
<span class="jc-sw jc-queue"></span> `queue/` — clippings waiting on `/ingest`. **197 pending.** If this stays blue and large, ingest is behind.

### Commitment — red
<span class="jc-sw jc-goals"></span> `goals/` — active goals. **19.** Retired goals in `goals/done/` fade to 45% opacity automatically.
<span class="jc-sw jc-decisions"></span> `decisions/` — append-only. Never edited retroactively; a new decision supersedes.

### The two bets
<span class="jc-sw jc-auctus"></span> **Teal — `areas/auctus/`.** Cashflow business. **188 notes** across apex, aston, bmw, cruise, dyno, lambo, mercedes, paddock, rolls, spark, spotter.
<span class="jc-sw jc-altego"></span> **Violet — `areas/alt-ego/`.** The big bet. **42 notes** across bugatti, ferrari, maybach, midas, pagani, reels.
<span class="jc-sw jc-contentc"></span> **Light violet — `areas/content/`, `areas/reels/`.** The output arm serving both.

### Career and people
<span class="jc-sw jc-career"></span> **Orange — `areas/internships/`.** **269 notes** (wow-brand is the bulk).
<span class="jc-sw jc-network"></span> **Pink — `areas/network/`.** Relationship CRM, Extro's surface.

### Self
<span class="jc-sw jc-self"></span> **Lime — `areas/health/`, `areas/training/`, `areas/nutrition/`, `areas/personal/`, `areas/family/`.** Body and the personal agent lane (berkshire, bolt, ford, kenny, nissan, structuro, ultron, vision).
<span class="jc-sw jc-learning"></span> **Green — `areas/learning/`, `areas/school/`, `areas/clubs/`, `lessons/`.** Knowledge coming in.

### Knowledge layer — `JARVIS/wiki/` — cool cyan
<span class="jc-sw jc-sources"></span> `pages/sources/` — **87.** What was said, with a citation.
<span class="jc-sw jc-concepts"></span> `pages/concepts/` — **88.** Ideas, frameworks, mental models.
<span class="jc-sw jc-entities"></span> `pages/entities/` — **34.** Companies, products, institutions.
<span class="jc-sw jc-people"></span> `pages/people/` — **6.** Indigo, deliberately distinct from entities.
<span class="jc-sw jc-syntheses"></span> `pages/syntheses/` — **0.** Near-white and bold: rarest, highest value. An empty syntheses folder means 215 pages have gone in and nothing has been resolved into a thesis yet. That's the visible gap.
<span class="jc-sw jc-raw"></span> `raw/` — **517.** Grey *and italic*. Unprocessed input: agent briefs, web clips, chats. It should look unfinished, because it is.

### System
<span class="jc-sw jc-infra"></span> **Slate** — `bin/`, `docs/`, `runtime/`, `projects/`, `research/`, `compass_archive/`, `areas/jarvis-*`, `.claude/`. Also dimmed to 50% via Excluded Files so they stay out of search and graph.
<span class="jc-sw jc-misfile"></span> **Rose — root-level `wiki/`.** This is the known mis-file bug: dispatch briefs landing in the repo-root `wiki/` instead of the vault at `JARVIS/wiki/`, where Obsidian can't see them. The folder is labeled *"mis-filed, move to JARVIS/wiki/"* in the explorer. Anything appearing here should be relocated.

---

## Tags

Rendered tags are outlined in their lane color: `#auctus` teal, `#alt-ego` violet, `#training`/`#nutrition` lime, `#network`/`#extro` pink, `#philosophy`/`#psychology` green, `#security` red, `#jarvis` slate, `#compass` gold. `#superseded` renders grey with a strike-through.

## Headings

H1 gold, H2 sky, H3 cyan — the same hierarchy in every note, so structure is readable at a glance without reading words.

---

## Changing it

- Colors: edit `.obsidian/snippets/jarvis-color-system.css`. All values are CSS variables at the top of the file; change one variable and every rule that uses it follows.
- Graph groups: Settings → Graph view → Groups, or `.obsidian/graph.json`.
- Un-hide an infra folder: Settings → Files and links → Excluded files.
- The wiki-only vault at `JARVIS/` carries a matching snippet, so the wiki looks the same from either vault.
