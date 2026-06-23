---
description: Explain a concept wiki-first, then land a mature concept page in the second brain — philosophy/psychology/finance and how they connect.
---

# /explain [concept]

Kenneth wants to understand something — mimetic theory, RLS, convexity, ego development — and wants the explanation to compound, not evaporate. This runs the wiki query workflow: read the second brain first, explain it straight, and if it's worth keeping, promote it to a clean concept page. The cross-domain wiring is the whole point — Kenneth's thesis is that philosophy, psychology, and finance connect, so the page should name the bridge, not just define the term in isolation.

## Read

1. `JARVIS/wiki/index.md` first — find candidate concept/source pages. Do not fall back to grep until the index is used (wiki §5.1).
2. Read the candidate pages **fully**, not chunks (wiki §5.2).
3. `compass.md` and `memory.md` only to anchor the concept to Kenneth's actual ventures/goals when relevant.

## Steps

1. Resolve `[concept]`. If empty, ask once: "Which concept?"
2. Check `index.md` Concepts + Sources. If a `pages/concepts/<slug>.md` already exists, read it fully and explain from it, citing the source-ids backing it. Flag if it's a `stub` worth maturing.
3. If the wiki covers it, answer in-thread with inline citations `claim (source-id)`. Surface contradictions explicitly ("Source A says X; B says Y") — don't average them.
4. If the wiki does NOT cover it (a real knowledge gap), say so plainly. Offer to escalate: run `/deep` (Ford) to research it properly rather than bluffing from model memory. Do not invent citations to fill the gap.
5. In the explanation, name at least one cross-domain bridge where it exists (e.g. mimetic desire ↔ ego development ↔ Alt. Ego positioning; convexity ↔ optionality ↔ S&T). State it as a bridge, mark speculation as speculation.
6. Offer once: "File this as a concept page?" On yes, write/update `pages/concepts/<slug>.md` per §2 frontmatter, set `status` honestly (`mature` only if backed by a non-LLM source, else `draft`/`stub`), link its domain entity first per §4a, add source-ids, update `index.md` and `log.md`.

## Rules

- Wiki-first, always. The index is the first stop; web/Ford is the fallback, not the default.
- No fabrication. If the wiki is silent and you haven't researched it, say "the wiki doesn't cover this — want Ford on it?" rather than producing confident uncited claims (wiki §11, CLAUDE.md rule 10).
- A concept page reaches `status: mature` only when a non-LLM source backs it. LLM-only explanation = `draft` at most, claims marked unverified (§10).
- Never create an orphan concept page — every concept links to at least one entity in one hop (§4a).
- Don't auto-file. Explain first; promote only on Kenneth's yes.
- This is teaching, not coursework. Explain, quiz, build understanding — never produce a submittable assignment (CLAUDE.md rule 9).

After writing, return {name:'explain', ok:true}. Only if the content does NOT begin with a '---' frontmatter line, wrap it minimally so it does, set ok:true, and explain in 'note'.
