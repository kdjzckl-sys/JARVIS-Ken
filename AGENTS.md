# JARVIS in Codex

Read [CLAUDE.md](CLAUDE.md) for the JARVIS standing brief and [os/README.md](os/README.md) for OS ownership and routing. For work in TORQUE, PRISM, OUTCRY, ANVIL, or BALLAST, read the relevant OS brief and handoff before changing its files. Keep kernel and OS responsibilities as defined there.

Use the existing repository checkout. For work in a separate application repository, follow that repository's own instructions and use the JARVIS handoff for context.

Treat the permissions in `.claude/settings.json` as requirements for JARVIS. Honor its deny rules and preserve protected paths. Claude Code's technical enforcement does not carry over to Codex. Keep the Codex sandbox and its approval prompts enabled. Avoid external sends, live calendar writes, production changes, and scheduled-task changes unless Kenneth explicitly authorizes that action.

See [Codex setup](docs/codex-setup.md) for the Windows launch command and validated calendar setup.
