# The Operator's Stack

A free course from Auctus Systems & Ops. Kenneth records it; this folder holds the scripts, the curriculum and a starter repo the viewer downloads.

## Name

Three candidates:

1. **The Operator's Stack.** It says who it's for and what they leave with. **Picked.**
2. **Hours Back.** Strong as a hook, weak on the revenue half.
3. **Write Your Day Down.** It names the core method but sounds like a journaling course.

## Who it's for

Owners and operators at firms of roughly 5 to 200 people, in any industry, who run the business and are drowning in the admin around it. It is not for people who want to start an "AI agency" over a weekend. Nothing here teaches reselling.

## The promise

By the end, the viewer has one folder on their computer that three different AI tools can work in:
- a written handbook of how their business runs;
- three workflows that draft (never send) their lead replies, quote follow-ups and weekly numbers;
- one small internal tool.

Each of the three is tied to a number they measured themselves: hours a week, dollars a month, or response minutes.

## Prerequisites

- A computer with a terminal (Windows, macOS or Linux) and about 1 GB of free disk.
- An account on at least one of the three tools below. The course works with any one of them; it shows all three side by side.
- An export of something real from your business (leads, invoices, quotes) as CSV. If you don't want to use real data yet, the starter repo ships fake sample files.
- No coding. You will paste commands and read what comes back.

## The three tools (verified 2026-10-16)

| | Claude Code | OpenAI Codex CLI | Gemini CLI / Antigravity CLI |
|---|---|---|---|
| **Install** | Windows PowerShell: `irm https://claude.ai/install.ps1 \| iex`. macOS/Linux: `curl -fsSL https://claude.ai/install.sh \| bash`. Also WinGet, Homebrew, npm. [1] | macOS/Linux: `curl -fsSL https://chatgpt.com/codex/install.sh \| sh` [2]. npm: `npm install -g @openai/codex` [3, third-party] | Gemini CLI: `npm install -g @google/gemini-cli` [6, third-party]. Antigravity CLI: Windows `winget install Google.AntigravityCLI`, then run `agy` [7, secondary] |
| **Account** | Pro, Max, Team, Enterprise or Console (API). The free claude.ai plan does **not** include it. [1] | "Sign in with ChatGPT" on first run, or an API key [2]. Which ChatGPT plans include it: check OpenAI's pricing page. We could not confirm the list from an official page. | **Change on 2026-06-18:** unpaid and Google One users were moved from Gemini CLI to Antigravity CLI. Gemini CLI still runs with paid plans or a Gemini API key (free key: 250 requests/day, Flash model only). [4] |
| **Reads instructions from** | `CLAUDE.md`. Since v2.1.277 it also reads `AGENTS.md` when no `CLAUDE.md` exists. A `CLAUDE.md` containing `@AGENTS.md` imports it on every version. [5] | `AGENTS.md` (and `AGENTS.override.md`), walking from the repo root down to the current folder. 32 KiB cap by default (`project_doc_max_bytes`). [3] | `GEMINI.md` by default. It supports `@file.md` imports, and `context.fileName` in `settings.json` can be set to `AGENTS.md` [6]. Antigravity reportedly reads `AGENTS.md` and legacy `GEMINI.md` [7, secondary, unverified]. |
| **Connect tools (MCP)** | Yes: `claude mcp add <name> -- <command>` | Yes: `codex mcp add <name> -- <command>`, stored in `~/.codex/config.toml` [8] | Yes: `gemini mcp add <name> <command> [args]`, or `mcpServers` in `settings.json` [9] |
| **Run without chatting** | `claude -p "<task>"`. `--output-format json` includes `total_cost_usd` [10] | `codex exec "<task>"` [3] | `gemini -p "<task>"` [11] |

**The design choice:** `AGENTS.md` is the single source of truth. `CLAUDE.md` and `GEMINI.md` each contain one import line pointing at it. Write the handbook once and all three tools read the same thing.

## What's in this folder

- `CURRICULUM.md`: 8 modules, 22 lessons, with the goal, build, metric and length of each.
- `lessons/NN-slug.md`: one recording script per lesson. It includes the cold open, the talk track, the steps for each tool, the exact prompt, the expected result, the usual failure and its fix, and the close.
- `starter/`: the repo the viewer downloads. It contains `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `prompts/`, fake sample data and a `.gitignore` that keeps `.env` and real data out of git.

## Rules for recording

- Never claim Auctus client results. Auctus has none yet. Every number on screen is either sourced or labeled as the viewer's own.
- Never show a key, token or real customer row on screen. Use the sample files.
- Every workflow in this course writes drafts to a folder. The viewer sends anything outgoing themselves.

## Sources (fetched 2026-10-16)

1. Claude Code, "Advanced setup": https://code.claude.com/docs/en/getting-started
2. OpenAI Codex CLI docs: https://learn.chatgpt.com/docs/codex/cli
3. OpenAI, "AGENTS.md" (Codex): https://learn.chatgpt.com/docs/agent-configuration/agents-md (redirected from developers.openai.com/codex/guides/agents-md). npm package name from third-party install guides; OpenAI's install page tabs weren't captured.
4. Gemini CLI, "Quotas and pricing": https://geminicli.com/docs/resources/quota-and-pricing/ (page updated 2026-06-18)
5. Claude Code, "How Claude remembers your project": https://code.claude.com/docs/en/memory
6. Gemini CLI, "Provide context with GEMINI.md files": https://geminicli.com/docs/cli/gemini-md. npm package name from third-party guides (inventivehq.com, learn.arm.com).
7. Antigravity CLI install and context files: docs.flutter.dev / learn.arm.com install guides (secondary; Google's own Antigravity docs not fetched).
8. OpenAI, "Model Context Protocol" (Codex): https://developers.openai.com/codex/mcp
9. Gemini CLI, "MCP servers": https://geminicli.com/docs/tools/mcp-server/
10. Claude Code, "Run Claude Code programmatically": https://code.claude.com/docs/en/headless
11. Gemini CLI, "Headless mode": https://geminicli.com/docs/cli/headless

Re-check rows 2, 3 and 4 before recording. Codex plan inclusion and the Gemini/Antigravity split are the facts most likely to move.
