# 11 · MCP in plain English

**Module 4. Connect your data** · 11 min · Build: one MCP server added to your tool, scoped narrow · Metric: pass/fail

## Cold open
"MCP is how you give one of these agents a new tool: your calendar, your CRM, a folder outside this one. All three tools speak it. The trick is giving it exactly one tool and as little access as possible."

## Talk track
- MCP is a standard plug. A "server" is a small program that offers the agent a few actions, like "list files in this folder" or "read this calendar". Your CLI connects to it and can then use those actions.
- Today's example is the simplest one there is: the reference filesystem server, pointed at the folder where your downloads land, so the agent can pick up new exports without you moving files.
- For real business systems, use the vendor's own official MCP server where one exists, and give it a **read-only** key. If the vendor only offers full access, wait. Exports still work.
- Every server you add shows its tools to the agent on every request, so add only what you use.

## On screen
Replace the path with a real folder. Use forward slashes even on Windows.

| | Add the server |
|---|---|
| Claude Code | `claude mcp add exports -- npx -y @modelcontextprotocol/server-filesystem C:/Users/you/Downloads/exports` |
| Codex | `codex mcp add exports -- npx -y @modelcontextprotocol/server-filesystem C:/Users/you/Downloads/exports` |
| Gemini CLI | add to `.gemini/settings.json`: `{"mcpServers": {"exports": {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-filesystem", "C:/Users/you/Downloads/exports"]}}}` |

1. Add it in your tool.
2. Start a session and run the prompt.
3. Show the list. Point out that it only sees that one folder.

## The prompt
```
Using the exports tool, list the CSV files in the exports folder with their modified dates. Don't open them.
```

## What you should see
A file list with dates. Ask it to list your Desktop and it should say it can't. That's the scoping working.

## When it goes wrong
- **"npx not found"**: install Node.js (LTS) and open a new terminal.
- **The server shows as failed.** Run the `npx …` command on its own in a terminal to see the real error, usually a wrong path.
- **Gemini doesn't see it.** Check that `settings.json` is valid JSON (one missing comma breaks it), then restart Gemini. Antigravity has its own config; its import command can copy your Gemini settings.

## Close
One server, one folder, read what you need. Newsletter: The Bottleneck at auctussystemsops.com/newsletter. Free 20-minute call: auctussystemsops.com. Next: keys.
