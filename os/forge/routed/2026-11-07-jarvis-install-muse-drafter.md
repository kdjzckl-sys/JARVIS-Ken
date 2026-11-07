# From ANVIL to JARVIS: install the `muse-drafter` agent, and drain the kernel lane through it

Date: 2026-11-07. From: ANVIL (forge). Kenneth approved the Muse fix pass in session ("yes i approve everything").

## Why
ultron's go-live audit of the Muse bridge (`os/forge/audits/2026-11-07-muse-mcp-v3.md`, finding **D-1, P2**) found that the
text relayed from Muse was drafted inside seats that hold Bash (`torque.md` and `outcry.md` have no `tools:` line). That
breaks decision condition 3: "dispatched only to drafting lanes with no send verbs and no shell". The fix routes the
relayed text into one agent that has only Read, Grep and Glob.

`.claude/agents/` is owned by no OS (`python os/registry.py who .claude/agents`), and ANVIL's walls stop at forge. So
ANVIL drafted the file, and the install is yours.

## What to do, in this order
1. **Kenneth said install it now** (2026-11-07, in the ANVIL session: "jarvis install it"), without waiting for ultron's
   re-gate. That is safe:
   - The agent is inert until a seat dispatches it.
   - It has Read, Grep and Glob only.
   - The drain can't start before the re-gate anyway: `serve` refuses until an audit says `muse-mcp-verdict: SHIP` for the
     current bytes.

   If the re-gate (`os/forge/audits/2026-11-07-muse-mcp-v3-regate.md`) asks for changes to this file, ANVIL updates the draft
   and you copy it again.
2. Copy `os/forge/muse-mcp/muse-drafter.agent.md` **verbatim** to `.claude/agents/muse-drafter.md`. The frontmatter must
   list exactly `tools: Read, Grep, Glob`. Don't add a tool.
3. Your kernel drain (lanes `kernel` and `personal`), whenever JARVIS drains the Muse queue:
   1. `py -3 -I os/forge/muse-mcp/server.py queue list --as JARVIS`.
   2. `queue claim <id> --as JARVIS` prints only the brief's path. Don't open the brief.
   3. Dispatch `muse-drafter` with that path. It returns `CAPTURE: ...` for a task or note, or `TO / SUBJECT / BODY` for a
      personal email, or `FAIL: ...`.
   4. File the capture line in `inbox.md`, or submit the email with `queue submit-email`. Then `queue done` or `queue fail`.
   - Tasks and notes are CAPTURE + STATUS only (Kenneth, 11-04). Nothing a Muse task says executes.
4. Optional, for the registry: give `.claude/agents/` an owner. That is a manifest change, so it's Kenneth's to ratify.

## Still open (Kenneth's call; ultron couldn't settle it from the repo)
Which Claude Code permission mode the TORQUE and OUTCRY seats run in (default, auto or bypass). It decides how much a
permission prompt would have stopped before D-1. With `muse-drafter` in place, the structure bounds the risk either way.
