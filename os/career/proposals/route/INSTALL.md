# Install: JARVIS routes work to an OS on plain request

**Built by:** OUTCRY, 2026-10-01. Kenneth: "when I say jarvis should route this or that to a specific os it should
be able to when there is no window open". No slash command. It's standing behavior, triggered by plain English.

**Why it's staged here:** both destinations are outside the career OS's walls (`bin/agents/` is forge's, and
`CLAUDE.md` is the kernel's). OUTCRY built it; Kenneth or forge installs it.

## Two steps

1. Copy the engine:
   ```
   copy os\career\proposals\route\route.py  bin\agents\route.py
   ```
2. Paste the rule in `CLAUDE.md-snippet.md` into `CLAUDE.md` §1a, right after the "Don't invent a sixth OS" bullet.
   That's what makes JARVIS act on "route this to torque" without a command.

## Check it (dry run, opens nothing)

```
python bin/agents/route.py anvil os/career/proposals/2026-10-01-walls-anchor-bug.md --dry-run
```

It should print `would open ANVIL with: claude --agent anvil --settings ...\os\forge\walls.settings.json ...`.

## First real use

In JARVIS, say: "route the walls bug brief to anvil, and the Auctus sender brief to torque".

## How it behaves

| Situation | What happens |
|---|---|
| The seat is running | JARVIS messages it the brief (SendMessage) |
| No window open for that OS | `route.py` opens the seat under its own walls (a new tab in the `jarvis` terminal window, also in the Claude app) with the brief as its first instruction |
| Not enough free RAM | refused, Kenneth told how much is free, never forced |
| No brief file yet | JARVIS writes one to `inbox/routed/` first |

## Tested (staged copy, 2026-10-01, dry run)

| Case | Result |
|---|---|
| anvil + walls brief (not running) | would open ANVIL under `os/forge/walls.settings.json` with the brief as the first prompt |
| torque + sender brief, `--local` | would open TORQUE under `os/auctus/walls.settings.json` |
| outcry (already running) | "ALREADY OPEN, use SendMessage" (exit 3) |
| unknown OS | refused (exit 2) |
| brief path outside the repo | refused (exit 2) |

## Limits worth knowing

- **It opens a visible seat. It doesn't run work invisibly.** A headless `claude -p` run would act with nobody
  watching, and the OS hard rules assume Kenneth can see and steer a seat. If headless routing is ever wanted, it should go
  through the existing loop runner with its caps, not this.
- `;` is stripped from the first prompt (Windows Terminal reads it as a new-tab separator).
- It reuses `fleet.py` (roster, `resolve_os`, `open_sessions`, RAM guard, window name), so there's one source of truth.
