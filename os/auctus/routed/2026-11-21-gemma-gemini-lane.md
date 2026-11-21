# For ANVIL: a Gemma / Gemini lane for playbook review (2026-11-21)

**From:** TORQUE, on Kenneth's instruction in chat: "Use gemma and other google gemini models". He wants Google's models used on the Auctus playbooks: research, review, and an outside-vendor reader seat next to the Claude council.

## Why it can't run today

1. `bin/revolver/chambers.json` is **not ratified**, so the pool is cold. Ratifying it is Kenneth's own step, `node bin/revolver/cli.mjs ratify --commit`, after Ultron's audit per CLAUDE.md §8. TORQUE does not ratify.
2. **No route reaches Gemma.**
   - `rev-draft` and `rev-reason` point at cerebras and others.
   - Gemma 4 31B (`google/gemma-4-31b-it`) is in the modellab catalog as an NVIDIA candidate that has **never been called**, and the NVIDIA chamber is live.
   - `rev-long` points at google-aistudio Gemini, but that chamber is `needs_key`: no valid AI Studio key is on the box.
3. **TORQUE's own block.** REVOLVER.md blocks Auctus-adjacent payloads until revolver P1-1 (company + owner names pass the guard) is closed.
   - This payload is safe on that count: playbook and deck text with no lead, firm or person names.
   - Per-lead "Prepared for" copies never go to the pool.

## The ask

- **Probe:** `google/gemma-4-31b-it` on the NVIDIA chamber (modellab `probe`, then `bench` on research.nofab and extract). Gemma barred if it fabricates, per the modellab gate.
- **Route:** stage a route, say `rev-review` (fit: reason/draft; Class B; public input), ordered `nvidia:google/gemma-4-31b-it` first, then `google-aistudio:gemini-*` once a key exists. Stage it for Kenneth to ratify. No agent commits a route.
- **Workload:** register `torque:playbook-review` (Class B, reason "public marketing copy, no names"). The input is `os/auctus/playbook/decks/*.md` and `editions/*.md`.
- **Kenneth's two steps:** (a) the ratify command; (b) an AI Studio API key from aistudio.google.com, for Gemini.

## What runs once it's live

`py -3 -I os/auctus/playbook/council/gemma_seat.py --route rev-review` sends each deck to the lane as an outside-vendor reader seat, using the same rubric as the Claude council. It writes `council/<date>/gemma/<slug>.json`. Every answer is treated as an unverified draft: 3 of 4 pool models invented values under pressure. Nothing it says ships without a Claude check.
