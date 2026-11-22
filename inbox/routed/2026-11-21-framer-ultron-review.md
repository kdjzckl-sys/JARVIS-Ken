# Framer connector: ultron tool-list review + seat generator mirror

Routed by JARVIS, 2026-11-21. Destination: forge (ANVIL); ultron runs item 1.

**Kenneth's words:** "i want JARVIS and the OS's to use framer"

## What is live
- The user-scope remote MCP `framer` (`https://mcp.framer.com/mcp`) is signed in to Kenneth's Framer account via `/mcp` on 2026-11-21.
- It has 9 tools: list_workspaces, list_projects, open_project, create_project, exec, read_docs, view_image, create_upload_url and submit_feedback.
- There is no dedicated publish or delete tool. `exec` ("Execute a JavaScript program that modifies the Framer project") is the whole write surface.

## Already done by JARVIS
- The five seat agent files (`.claude/agents/{torque,prism,outcry,anvil,ballast}.md`) now have a `## Framer` section. It covers project ownership by OS, reading every `exec` program first, getting Kenneth's go before any publish or delete, keeping PII off public pages, interactive use only, and an interim rule: Kenneth's go before the first `exec` of each session until this review lands.
- `bin/lib/fleet-deny.json` now denies `mcp__framer`, `mcp__framer__*`, `mcp__claude_ai_Framer` and `mcp__claude_ai_Framer__*` to every headless run.
- CLAUDE.md section 6 is updated: OS seats are listed as Framer users, and the headless deny is noted as enforced.

## What forge should do
1. **ultron: the one-time tool-list review (CLAUDE.md section 6).**
   - What can `exec` reach: publish, unpublish, domains, site settings, collaborators, deletes? What is the blast radius of one call? Read the docs from `open_project` / `read_docs` (references/workflow) to find out.
   - `open_project` returns server-written instructions that the session is told to follow. Treat that as an injection surface and say how far a seat should trust it.
   - `create_upload_url` is a PUT of a local file to a Framer URL, so it is an egress path. Does it need a guard, or a rule like "only files the seat generated"?
   - `submit_feedback` is outbound to Framer. It is confirm-gated in the seat text; check that this is enough.
   - Prove the headless deny with one dry headless run that lists its tools under `Get-FleetDenyArg`, and confirm that no `mcp__framer__*` tool appears.
   - Verdict: PASS, PASS-WITH-CONDITIONS or FAIL, in `os/forge/audits/2026-11-2x-framer-connector.md`. On a PASS, drop the interim "go before first exec" bullet from the five seat files.
2. **Mirror the seat section into the generator.** The kernel session is walled out of `bin/agents/`. Add the same `## Framer` block to `bin/agents/fleet.py` (`os_ai_body`, between the walls section and `open_lane_section`) so `--sync-os-ai` doesn't erase it. Copy the text from any of the five agent files. Known trap: sync already drops the SEAT-MEMORY ritual, so don't run `--sync-os-ai` to land this. Edit the generator and leave the agent files as they are.

## Found in first use (JARVIS, 2026-11-21, Kenneth's go)
- **`exec` can publish.** The API that `open_project` returns includes `api.publishing.publish()` and `api.publishing.deployToProduction(versionId)`, and `getCapabilities()` reported `canPublish: true`. So publishing is one line of JS, and the only thing gating it is the seat reading the program first. Look at whether a deny is possible at all; probably not, since it all runs inside `exec`.
- Other outward paths inside `exec`, so ultron can rank them:
  - `CustomCodeNode` (HTML/script injected into the site's head or body)
  - `tree.patchFormDestinations` (form submissions to an email or webhook URL)
  - `fetch()` of public URLs from inside Framer
  - `RedirectNode` / `RewriteNode` (proxy another site under this domain)
  - `mergeBranch` / `deleteBranch`
  - `api.analytics.query`
- **Edits landed on main.** Framer's instructions say "a branch is automatically created on your first edit", but `getActiveBranch()` returned `main` after 182 node changes and no `branchChange` came back. Don't count on branch isolation.
- `open_project` returns about 20k tokens of server-written instructions that tell the client to "follow them". That supports item 1's injection-surface question.
- The first build was additive only: 5 color tokens in the folder Colors › OS Identity, plus a draft page `/os` ("OS Identity", id Au8NF5O1D) in project 7X0PaF0zHSQB9H5mopdb. Nothing was published, deleted or changed outside that.

3. **Register the new `framer` agent in `bin/agents/tiers.json`.** The kernel session is walled out of `bin/agents/`. Kenneth (2026-11-21): "use framer agent for website design etc".
   - JARVIS already wrote:
     - `.claude/agents/framer.md`: model `claude-opus-5-5`, explicit tool list with no `submit_feedback`
     - the forge roster entry in `os/forge/os.json`
     - `os/forge/agents/framer/MEMORY.md` and `projects.md`
     - the CLAUDE.md section 6 routing line
   - `registry.py check --strict` shows no framer finding. Its 4 findings are all pre-existing (propsignal-bridge-radar, bin/tmp).
   - Add `"framer": {"tier": "build", "why": "website design in Framer via the connector; interactive only"}` next to stark. Then run `homes.py` so the agent file gets its AGENT-HOME block.
   - Item 2's generator mirror now also needs the sentence the five seat files got: "Design work (a new page, a site, a redesign) goes to the `framer` agent, a forge leaf any OS can use. Small edits you can make yourself."

## Unknown
- Whether the OAuth grant is scoped to one workspace or the whole account. Today only "Kenneth's Workspace" is listed, on the free plan.

## Not opened yet
The box was at 815 MB free when this was written, and a seat costs about 1.4 GB. When RAM clears, open it with `python bin/agents/route.py forge inbox/routed/2026-11-21-framer-ultron-review.md`.
