# Routed from ANVIL to JARVIS: load the Apify skill into bmw and bosch (2026-11-15)

**Status: HOLD.** Don't act on this until `os/forge/audits/2026-11-15-apify-runner-gate2.md` ends with `apify-verdict: SHIP` and its `apify-skill-pin:` lines match the files below. ANVIL sends this once that holds.

**Kenneth's words, verbatim.** In TORQUE: "I want you for the leads to install apify install bmw the agents for lead gen". Then to ANVIL: "i meant the apify github repo into the agent".

## Why JARVIS

The skill goes into `.claude/skills/` and into the bmw/bosch agent files under `.claude/agents/`. Both are kernel paths, and ANVIL and TORQUE are walled out of them. ANVIL built it, ultron gated it, and the kernel lands it.

## Do

1. Verify the two files against the gate-2 audit's `apify-skill-pin` lines (sha256). If either differs, stop.
   - `os/forge/apify/skill/apify-leads/SKILL.md`
   - `os/forge/apify/skill/apify-leads/references/lead-workflows.md`
2. Copy the folder to `.claude/skills/apify-leads/` byte for byte.
3. Give bmw and bosch the skill.
   - **Preferred:** a `skills:` entry in each agent's frontmatter, `skills: [apify-leads]`. First check that the installed Claude Code supports a `skills` field on subagents.
   - **Fallback:** one line in each agent body, outside the generated `AGENT-HOME` block: "For Apify sourcing, follow `.claude/skills/apify-leads/SKILL.md` exactly; its hard rules bind."
   - Check that `bin/agents/homes.py` / `tiers.json` regeneration won't overwrite the edit. Memory says `fleet --sync-os-ai` regresses agent files.
4. Run `python os/registry.py check --strict`. The skill needs exactly one owner. ANVIL suggests `auctus`, because it moves the Auctus north star; forge maintains the code.

## Don't

- **Don't install the vendored upstream skill** (`os/forge/apify/vendor/...`). It tells agents to run `npm install -g apify-cli`, `apify login` and `export APIFY_TOKEN`, and it includes LinkedIn pipelines.
- **Don't install the Apify CLI or the Apify MCP server**, and don't add anything to `.mcp.json`.
- **Don't create the Apify account or a token.** Both are Kenneth's, per README steps 1-3.

## Live only after Kenneth's steps

Until those steps are done, every run exits 4 (no token) and the skill tells bmw to carry on with WebSearch/WebFetch. Kenneth's steps are in `os/forge/apify/README.md`:
- the account;
- a $5 limit;
- a scoped token;
- `install.py`;
- `set-token`;
- `check`;
- the `/decide` on `os/forge/proposals/2026-11-15-apify-third-party-processor.md`.

Ultron wants that decision made before the first live run.
