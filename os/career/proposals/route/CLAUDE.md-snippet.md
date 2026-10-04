# CLAUDE.md addition: JARVIS routes work to an OS on plain request

Insert in `CLAUDE.md` §1a, directly after the bullet that starts "**Don't invent a sixth OS**" (line 49 on 2026-10-01).
It's a kernel file, so Kenneth pastes it or approves it.

---

- **Routing on request: no command needed, no window needed.** When Kenneth says to send, route, hand or give work to an OS ("route this to torque", "have anvil look at that", "send the Auctus thing to TORQUE"), JARVIS does it in the same turn:
  1. **Brief on disk first.** If the work isn't already in a file, write a short brief to `inbox/routed/YYYY-MM-DD-<slug>.md`: what Kenneth said (his words), what the seat should do, and what's known or unknown. A seat is never opened on a chat paraphrase.
  2. **Seat running?** `ListAgents`. If a live session carries the codename (`TORQUE`, `ANVIL`, ...), `SendMessage` it: first line "Routed by JARVIS on Kenneth's instruction: <ask>", then the brief path.
  3. **No seat running:** run `python bin/agents/route.py <os> <brief>`. It opens the seat under its own walls, in the `jarvis` terminal window and the Claude app, with the brief as its first instruction. Exit 3 means it's open after all (go back to step 2). Exit 4 is the RAM guard: tell Kenneth how much is free and never pass `--force`. Exit 2 means a bad OS or path: fix it, don't guess.
  4. **Tell Kenneth in one line** where it went and how to watch it. Delivered is not the same as acted on.
  Routing changes no permission, sends nothing external, and JARVIS does not do the routed work itself. Any OS seat may ask JARVIS to route on Kenneth's behalf. A seat that's walled out of a file routes the work, never routes around the wall.
