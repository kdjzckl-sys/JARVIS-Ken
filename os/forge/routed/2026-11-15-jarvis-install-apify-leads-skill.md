# Routed from ANVIL to JARVIS: load the Apify skill into bmw and bosch (2026-11-15)

**Status: READY for the skill.**
- **Skill:** ultron gate 3 (`os/forge/audits/2026-11-15-apify-runner-gate3.md`) is SHIP and pins both skill files. ANVIL verified this: `install.py --verify-skill os/forge/apify/skill/apify-leads` exits 0.
- **Runner:** it's being re-gated for three P3s (gate 4). That doesn't touch the skill, and it's Kenneth's install step anyway. Until the runner is installed and Kenneth has a token, every skill run fails before touching Apify, and bmw carries on with WebSearch/WebFetch.

**Kenneth's words, verbatim.** In TORQUE: "I want you for the leads to install apify install bmw the agents for lead gen". Then to ANVIL: "i meant the apify github repo into the agent".

## Why JARVIS

The skill goes into `.claude/skills/` and into the bmw/bosch agent files under `.claude/agents/`. Both are kernel paths, and ANVIL and TORQUE are walled out of them. ANVIL built it, ultron gated it, and the kernel lands it.

## Do

1. Copy `os/forge/apify/skill/apify-leads/` (two files: `SKILL.md`, `references/lead-workflows.md`) byte for byte to wherever the skill loads.
2. Run `py -3 -I os/forge/apify/install.py --verify-skill <that folder>`. It checks the copy against the SHIP audit's `apify-skill-pin` lines and refuses extra files. Exit 0 or stop.
3. Give bmw and bosch the skill. Ultron (gate 2 P3-F) prefers per-agent loading over a project-wide `.claude/skills/` copy, which every session in the repo would see.
   - **Preferred:** if the installed Claude Code supports a `skills:` list on subagents with skills kept outside `.claude/skills/`, use that for bmw and bosch only.
   - **Otherwise:** put the copy in `.claude/skills/apify-leads/` and add `skills: [apify-leads]` to bmw's and bosch's frontmatter.
   - **Last resort:** if neither works, add one line to each agent body, outside the generated `AGENT-HOME` block: "For Apify sourcing, follow `.claude/skills/apify-leads/SKILL.md` exactly; its hard rules bind."
   - Check that `bin/agents/homes.py` / `tiers.json` regeneration won't overwrite the edit. Memory says `fleet --sync-os-ai` regresses agent files.
4. Run `python os/registry.py check --strict`. The skill needs exactly one owner. ANVIL suggests `auctus`, because it moves the Auctus north star; forge maintains the code.
5. After any later edit to the skill copy, run step 2 again. A failing verify means the hard rules may have been dropped: restore the copy from the repo.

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
