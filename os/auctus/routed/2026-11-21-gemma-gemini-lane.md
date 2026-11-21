# For ANVIL: an open-source model lane for playbook review (2026-11-21, revised)

**From:** TORQUE, on Kenneth's instructions in chat: first "Use gemma and other google gemini models", then "remove the ai studio key find other open source models". So: **no Google AI Studio key and no hosted Gemini.** Open-weight models only, on chambers that are already live with keys already on the box.

## The models (all open weights, no new keys)

| Model | Who makes it | Chamber | Status on the box |
|---|---|---|---|
| `google/gemma-4-31b-it` | Google (Gemma, open weights) | nvidia (live) | modellab candidate, **never called**: probe first |
| `gpt-oss-120b` | OpenAI (open weights, Apache 2.0) | cerebras (live) | already in the rev-* route orders, 29 OK / 14 fail |
| `nvidia/llama-3.3-nemotron-super-49b-v1` | NVIDIA on Meta Llama (open) | nvidia (live) | in the chamber |
| other NVIDIA open-weight candidates (deepseek-v4-pro, minimax-m3, mistral-nemotron) | various | nvidia | modellab candidates: probe and bench before any use |

Not used: google-aistudio (Gemini, needs a key: dropped per Kenneth), mistral-large (not open weights; its free tier trains on input).

## Why it can't run today

1. `bin/revolver/chambers.json` is **not ratified**. Ratifying is Kenneth's own step, `node bin/revolver/cli.mjs ratify --commit`, after Ultron's audit (CLAUDE.md §8).
2. No route sends work to Gemma 4. modellab must `probe` and `bench` it first; Gemma is barred if it fabricates on research.nofab.
3. TORQUE's pool block (revolver P1-1 identity gap). This payload is deck and playbook text with no lead, firm or person names, so the gap doesn't apply. Per-lead copies never go to the pool.
4. The auto-mode classifier denied TORQUE's one test fire on 11-21 as unsanctioned communication. Once the lane is ratified, Kenneth allows it.

## The ask

- **modellab:** probe and bench `google/gemma-4-31b-it` and the other NVIDIA open-weight candidates.
- **Route:** stage `rev-review` (Class B, public marketing copy), ordered: nvidia Gemma 4 31B, then cerebras gpt-oss-120b, then nvidia Nemotron Super 49B. Kenneth ratifies; no agent commits a route.
- **Workload:** `torque:playbook-review` (Class B; reason: "public playbook and deck copy, no names").

## What runs once it's live

`py -3 -I os/auctus/playbook/council/gemma_seat.py --route rev-review` sends each deck to the lane as an outside-vendor reader seat, with the same rubric as the Claude council. It writes `council/<date>/gemma/<slug>.json`. Every answer is an unverified draft and gets a Claude check before anything changes.
