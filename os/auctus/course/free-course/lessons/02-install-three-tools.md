# 02 · Install all three tools

**Module 1. Set up once** · 10 min · Build: one or more CLIs answering in the course folder · Metric: none

## Cold open
"You don't need all three of these. You need one that works. But they cost the same to learn, so I'll show you all three and you keep whichever your company already pays for."

## Talk track
- These are command-line tools. You type in a terminal, and the AI reads and writes files in the folder you're in. That's the difference from a chat window: it works on your files, not on what you paste.
- What each one needs (as of the day I recorded this; I'll keep the notes under the video current):
  - **Claude Code** needs a paid Claude plan (Pro or above) or an API account. The free plan doesn't include it.
  - **Codex** signs in with your ChatGPT account or an API key. Check OpenAI's pricing page for which plans include it.
  - **Gemini**: Google changed this in June 2026. Free Google accounts now use the **Antigravity CLI**. The **Gemini CLI** still works with a paid plan or a Gemini API key.

## On screen

| Step | Claude Code | Codex | Gemini |
|---|---|---|---|
| Install (Windows PowerShell) | `irm https://claude.ai/install.ps1 \| iex` | `npm install -g @openai/codex` (needs Node.js), or the installer on OpenAI's Codex page | Free account: `winget install Google.AntigravityCLI`. Paid or API key: `npm install -g @google/gemini-cli` |
| Install (Mac/Linux) | `curl -fsSL https://claude.ai/install.sh \| bash` | `curl -fsSL https://chatgpt.com/codex/install.sh \| sh` | Antigravity: see Google's install page. Gemini CLI: `npm install -g @google/gemini-cli` |
| Check it installed | `claude --version` | `codex --version` | `agy --version` or `gemini --version` |
| First run | `claude`, then log in when the browser opens | `codex`, then pick "Sign in with ChatGPT" | `agy` or `gemini`, then sign in with Google or set your API key |

1. Open a **new** terminal after installing so it finds the command.
2. `cd` into the course folder.
3. In each tool, type: `Say hello and tell me the name of the folder you're in.`

## The prompt
```
Say hello and tell me the name of the folder you're in.
```

## What you should see
Each tool answers and names the folder. If it names a different folder, you started it in the wrong place: exit, `cd` into the right one and start again.

## When it goes wrong
- **"command not found" / "not recognized"**: close the terminal and open a new one. Still failing? The install folder isn't on your PATH; each tool's docs have a "fix your PATH" page.
- **`irm` not recognized**: you're in Command Prompt, not PowerShell. Open PowerShell.
- **Claude says your plan doesn't include Claude Code**: that's the free plan. Use one of the other two tools for now.

## Close
One tool working is enough to finish the course. Newsletter: The Bottleneck at auctussystemsops.com/newsletter. Free 20-minute call: auctussystemsops.com. Next: the folder that runs your operations.
