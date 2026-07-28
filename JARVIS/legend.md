# Legend — vault color system

This vault is `JARVIS/` — the wiki, and the only Obsidian vault. One hue, one lane: the color tells you what a file *is* before you read its name, in the file explorer and in graph view.

Colors come from the `jarvis-color-system` snippet (Settings → Appearance → CSS snippets) and Settings → Graph view → Groups. Both are on.

---

## The rule

| Reads as | Means |
|---|---|
| **Cool cyan** | Finished knowledge — a page in `wiki/pages/` |
| **Grey italic** | Raw, unprocessed input — `wiki/raw/` |
| **Domain hue** | Which lane a brief belongs to — the agent folders inside `wiki/raw/agents/` |
| **Gold** | The way in — `index.md`, `legend.md`, chairman |

---

## Finished pages — `wiki/pages/` · 215 total

<span class="jc-sw jc-c-sources"></span> **Sky — `sources/` · 87.** What was said, with a citation.
<span class="jc-sw jc-c-concepts"></span> **Cyan — `concepts/` · 88.** Ideas, frameworks, mental models.
<span class="jc-sw jc-c-entities"></span> **Pale cyan — `entities/` · 34.** Companies, products, institutions.
<span class="jc-sw jc-c-people"></span> **Indigo — `people/` · 6.** Humans. Deliberately off the cyan ramp so a person never reads as a company.
<span class="jc-sw jc-c-syntheses"></span> **Near-white, bold — `syntheses/` · 0.** The rarest and highest-value page type, so it gets the brightest color. An empty syntheses folder against 215 pages means nothing has been resolved into a thesis yet. That gap is now visible every time you open the vault. `/synthesize` closes it.

---

## Raw input — `wiki/raw/` · 517 total

<span class="jc-sw jc-c-raw"></span> Everything here renders **grey and italic**. It's input, not output — it should look unfinished, because it is. `wiki/raw/web/` (198 clips), `manual/`, `chats/`.

Agent brief folders under `raw/agents/` (316 briefs) break the grey and carry their domain color, so the biggest folder in the vault stays navigable:

<span class="jc-sw jc-c-command"></span> **Gold — chairman.** The daily executive read.
<span class="jc-sw jc-c-auctus"></span> **Teal — Auctus.** mercedes, bmw, aston, rolls, cruise, dyno, spotter.
<span class="jc-sw jc-c-altego"></span> **Violet — Alt. Ego.** bugatti, ferrari, midas, pagani, maybach.
<span class="jc-sw jc-c-self"></span> **Lime — personal.** berkshire, bolt, ford, kenny (105 briefs, the largest), structuro, ultron, vision.
<span class="jc-sw jc-c-network"></span> **Pink — extro.** Relationships.
<span class="jc-sw jc-c-infra"></span> **Slate — hermes-mail.** Plumbing.

---

## Unfiled

Loose `.md` files sitting at the vault root — currently `AI Therapy App.md`, `Chaos Tracker.md`, `today-workout.md` — render **rose with a dashed underline**. They have no home yet. Either ingest them into `wiki/pages/` or move them into `wiki/raw/manual/`. The dashed underline disappears once they're filed.

## Tags

Rendered tags are outlined in their lane color: `#auctus` / `#real-estate` / `#lead-gen` teal, `#alt-ego` violet, `#training` / `#nutrition` lime, `#network` / `#extro` pink, `#philosophy` / `#psychology` cyan, `#compass` gold, `#jarvis` / `#security` / `#infrastructure` slate. `#superseded` renders grey with a strike-through.

## Headings

H1 gold, H2 sky, H3 cyan — the same hierarchy in every note, so structure is readable without reading words.

---

## Notes

- **One vault.** The vault root is `JARVIS/`, which holds `wiki/` and this file. The rest of the repo — `areas/`, `journal/`, `goals/`, `decisions/` — is JARVIS attention state, read and written by Claude Code, not browsed in Obsidian. That split is by design: the wiki owns long-lived knowledge, JARVIS owns short-lived attention.
- **If a `.obsidian/` folder appears at the repo root**, the whole repo got opened as a second vault by accident. It's gitignored; delete it.
- **Changing colors:** every value is a CSS variable at the top of `.obsidian/snippets/jarvis-color-system.css`. Change one variable and every rule using it follows. Graph groups live in Settings → Graph view → Groups.
