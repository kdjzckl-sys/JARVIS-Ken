# Higgsfield ban enforcement + commercial-safe stills (2026-10-09)

Routed by JARVIS (items 3 and 4 of the content-models fixes). ANVIL applied what sits inside its walls and stages the rest here. Nothing in this folder has been applied to a walled file.

## Applied (inside ANVIL's walls)

**Higgsfield deny at every headless dispatch choke point.** One source of truth, `bin/lib/fleet-deny.json`, read by `bin/lib/fleet-deny.ps1` (PowerShell) and `fleet_denied_tools()` in `jarvis-voice/jarvis_voice/subagent_client.py` (Python bus). Both fail closed to a built-in floor (`mcp__claude_ai_Higgsfield`, `mcp__claude_ai_Higgsfield__*`).

| choke point | how |
|---|---|
| `bin/agents/_runner.ps1` (every JARVIS-Agent-* task) | merged into the existing `--disallowedTools Agent($Agent)` argument |
| `bin/lib/usage-ledger.ps1` `Invoke-ClaudeLedgered` (loop judges, reflectors, clipper, reel-nightly's pagani lane) | `--disallowedTools` on every call |
| `bin/loops/agent-loop.ps1` (every goal loop) | `permissions.deny` in the loop-scoped `--settings` guard file |
| `bin/agents/_autoresearch.ps1`, `_score.ps1`, `wow-nightly.ps1`, `reel-nightly.ps1` fallback | `--disallowedTools` on the raw `claude -p` call |
| `jarvis-voice/jarvis_voice/subagent_client.py` (bus claude engine) | `--disallowedTools`; takes effect at the next JarvisVoice restart |

Proof: one ledgered Haiku probe through `Invoke-ClaudeLedgered` (agent=anvil-probe, $0.047, 2026-10-09T10:57). ToolSearch returned three `mcp__claude_ai_Canva__*` tools and NONE for Higgsfield. So the claude.ai connectors do load in a headless run, and the deny removes Higgsfield from that pool.

**Stills default.** `jarvis-reels/stills.mjs` (the render pipeline's still generator for BOTH brands) now uses Cloudflare Workers AI `@cf/black-forest-labs/flux-1-schnell`. FLUX.1-schnell is Apache-2.0. The same model id and licence are recorded in `areas/learning/altego-ui/generate-portraits-cf.py`, which was verified against the live API on 2026-08-23. Pollinations is gone, including as a fallback. Credentials come from `CF_ACCOUNT_ID`/`CF_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`/`CLOUDFLARE_API_TOKEN`, or `~/.cf_account` and `~/.cf_token`, and they are never logged. Stills are cached by prompt hash in `%LOCALAPPDATA%\jarvis\reels-stills`, because the API accepts no seed. `jarvis-reels/still-cli.mjs` is the one-command path agents use. Live test: 1 call, 2.1 s, JPEG, and a second identical request was a cache hit with the same bytes.

## Staged: walled files (Kenneth or JARVIS applies)

`walled-files.diff` holds the exact unified diff. `git apply --check` passed on 2026-10-09. To apply it, run `git apply os/forge/proposals/2026-10-09-higgsfield-stills/walled-files.diff`.

- `.claude/agents/pagani.md`: the `higgsfield_jobs:` frontmatter field becomes `generated_assets:`. Every Pollinations instruction (the endpoint, the "no key, unlimited" pitch, the `.tmp/altego-reel/gen.py` pointer) becomes `node jarvis-reels/still-cli.mjs`.
- `.claude/agents/midas.md`, `.claude/agents/ferrari.md`: the start frame is Cloudflare FLUX.1-schnell, and the `gen: pollinations→LTX` tag becomes `gen: flux→LTX`. No code parses that tag (grep verified).
- `.claude/workflows/altego-content-pipeline.js`, `.claude/commands/reel.md`: the same swap.

## Staged: one line, Kenneth's call

To make the ban bind interactive sessions too, add `"mcp__claude_ai_Higgsfield"` to `permissions.deny` in `.claude/settings.json`. Not applied, because it would also stop Kenneth using Higgsfield by hand. The headless fleet is already covered without it.

## Out of ANVIL's walls: route, don't touch

- **PRISM (altego).** `areas/alt-ego/reels/gen_frames.py` is a Pollinations start-frame generator. Swap it to `node jarvis-reels/still-cli.mjs`.
- **Kernel.** The prose in `goals/altego-content.md:35` ("Pollinations/Cloudflare stills") and `goals/auctus-content.md:87` ("free (Pollinations FLUX, baked at render)") is now wrong.
- **Already-rendered reels carry Pollinations imagery.** 246 of 287 rendered Auctus reels and all 41 Alt. Ego drafts have an `imagePrompt`. Each was baked by the old `stills.mjs`, which means Pollinations unless that call failed and fell back to the gradient. They are not publish-clean under the 08-22 licence call, and TORQUE's shortlist is drawn from that pile. Re-rendering a spec now regenerates its stills on FLUX.1-schnell. Whether to re-render before posting is TORQUE's and PRISM's call.
