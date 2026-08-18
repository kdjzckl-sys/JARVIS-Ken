# jarvis-mcp-framer — setup

Self-hosted MCP server over Framer's **Server API**, so Stark can read, build in,
and publish a Framer site without opening the editor.

Framer shipped the Server API in Feb 2026 (open beta, free). It authenticates
with a long-lived project API key over a WebSocket and exposes the same surface
as the Plugin API — canvas, code files, CMS, publish. No OAuth, no browser, so
unlike the hosted Vercel MCP this works headless from a scheduled dispatch.

## 1. Create the API key

Open the Framer project → `Cmd+K` → "open settings" → **General → API Keys** →
create and copy.

The key is **project-scoped**. Mint one per site; do not reuse a key across
Auctus and Alt. Ego.

## 2. Set the env vars

```powershell
setx FRAMER_API_KEY "ap_..."
setx FRAMER_PROJECT_URL "https://framer.com/projects/Website--aabbccdd1122"
```

`setx` writes a user-level variable, so scheduled tasks inherit it. Open a new
shell afterwards — `setx` does not touch the current session.

Leave the two gates unset for now. They default closed.

## 3. Install

```powershell
cd C:\Users\lionelke\Downloads\JARVIS\jarvis-mcp-framer
npm install
npm run selftest
```

The selftest needs no API key and touches no Framer project. It exercises the
gates, the project-ref validator, and redaction, then boots the real server over
stdio and proves a blocked write comes back as a dry run.

## 4. Wire it — *after* the ultron audit

`CLAUDE.md` §6 gates every new MCP server through **ultron** before it lands in
`.mcp.json`, same as a deploy. So this is deliberately **not** wired yet. Run
`/audit jarvis-mcp-framer`, then add this block to the repo-root `.mcp.json`
under `mcpServers` and restart Claude Code:

```json
"framer": {
  "command": "node",
  "args": ["C:/Users/lionelke/Downloads/JARVIS/jarvis-mcp-framer/index.mjs"],
  "env": {
    "FRAMER_API_KEY": "${FRAMER_API_KEY}",
    "FRAMER_PROJECT_URL": "${FRAMER_PROJECT_URL}",
    "FRAMER_ALLOW_WRITE": "${FRAMER_ALLOW_WRITE}",
    "FRAMER_ALLOW_PUBLISH": "${FRAMER_ALLOW_PUBLISH}"
  }
}
```

## The gates

| Variable | Default | Effect |
|---|---|---|
| `FRAMER_ALLOW_WRITE` | closed | `1` lets writes actually execute. Anything else — including `"1 "`, `"true"`, `1` as a number — stays closed. |
| `FRAMER_ALLOW_PUBLISH` | closed | `1` **plus** `FRAMER_ALLOW_WRITE=1` lets `framer_publish` / `framer_deploy` execute. |

Blocked writes are not errors. They return the exact payload the call would have
sent, so a run is reviewable without reading the server source:

```json
{
  "dry_run": true,
  "would": "create code file",
  "payload": { "name": "PricingTable.tsx", "sourceBytes": 2841 },
  "to_execute": "set FRAMER_ALLOW_WRITE=1 and restart the MCP server"
}
```

**Publish is separately gated on purpose.** On the main branch with staging
disabled, `framer.publish()` goes straight to the live domain — it is not a
staging step. Run `framer_publish_status` first to see whether this project has
staging enabled before you flip `FRAMER_ALLOW_PUBLISH`.

## What is deliberately missing

No delete tools. `removeNode`, `removeNodes`, `removeItems`, `removeFields`, and
`removeRedirects` all exist in the Server API and none are exposed. Deletion
stays a human action in the editor, where it is undoable. If a build genuinely
needs to remove something, do it by hand.

## Tools

**Read** (always live)

| Tool | What it gives you |
|---|---|
| `framer_project_info` | project, account, active branch, staging/production targets, current gate state |
| `framer_list_pages` | web + design pages on the canvas |
| `framer_get_node` | one node, its size, and its immediate children |
| `framer_list_code_files` | code files and their exports (metadata only) |
| `framer_get_code_file` | full source of one code file |
| `framer_list_collections` | CMS collections, field ids, item counts |
| `framer_get_collection_items` | items in one collection (capped) |
| `framer_publish_status` | what is live, what is staged, what is unpublished |
| `framer_screenshot` | render a node to PNG/JPEG — the visual verification step |
| `framer_typecheck` | typecheck source **without writing it** |

**Write** (dry-run unless `FRAMER_ALLOW_WRITE=1`)

| Tool | What it does |
|---|---|
| `framer_write_code_file` | create a React code component / override |
| `framer_create_page` | create a web page at a path |
| `framer_set_text` | set the text of a text node |
| `framer_create_collection` | create a CMS collection + fields |
| `framer_add_collection_items` | add or update CMS items |
| `framer_add_redirects` | add redirects |
| `framer_agent` | hand a design instruction to Framer's own in-project agent |

**Publish** (dry-run unless both flags are `1`)

| Tool | What it does |
|---|---|
| `framer_publish` | publish — staging if enabled, otherwise **straight to live** |
| `framer_deploy` | promote a deployment to production domains |

## The build loop this is shaped for

1. `framer_project_info` — confirm which site.
2. `framer_list_pages` / `framer_list_code_files` — map what exists.
3. Write the component in TS/TSX.
4. `framer_typecheck` — a code file that does not compile breaks the site build.
5. `framer_write_code_file`.
6. `framer_agent` if the page needs visual composition, not just a component.
7. `framer_screenshot` — look at it. Do not assume the change landed.
8. `framer_publish_status`, then Kenneth decides on publishing.

## Notes and caveats

- **`framer_agent` rides an internal API.** Framer marks the agent methods
  `@internal` in the package types — they can change without a major version.
  Everything else in this server is on the documented surface.
- **`framer-api` is pinned to `0.1.29`.** A `0.x` package on an open beta will
  move. Do not float it; bump deliberately and re-run the selftest.
- **The connection is cached for 90s of idle**, then disposed. A burst of calls
  reuses one socket; an overnight gap gets a fresh one. Any call that fails
  reconnects and retries exactly once — never a loop.
- **Only `framer.com` project URLs are accepted.** `connect()` opens a socket to
  whatever it is handed, and `project_url` is a model-supplied argument, so it is
  validated against the host and path before it gets there.

## Before this goes live

Per `CLAUDE.md` §6, a new MCP server is a supply-chain surface and gets an
**ultron audit** before it is trusted — same gate as a deploy. Run `/audit
jarvis-mcp-framer`. The specific things worth pointing at: the two gates, the
project-ref validator, the redaction path, and the fact that a Framer API key
can publish to a live domain.
