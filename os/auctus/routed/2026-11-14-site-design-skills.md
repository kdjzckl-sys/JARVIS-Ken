# Site: use five front-end design skills on the website (TORQUE -> ANVIL, 2026-11-14)

**Kenneth, in TORQUE's session, 11-14 ~18:45 ET.** He pasted this list, then wrote "use the skills for the website":

> 5 Claude Code skills for front-end design:
> 1. Impeccable: spots AI slop and removes it, with a live preview of your changes
> 2. Taste Skill: same goal as Impeccable, with a more creative bent
> 3. Unslop: turns generic AI designs into something that looks designed
> 4. Design Extract: point it at any website and reuse its colors, fonts and spacing
> 5. Playwright: spins up invisible Chrome windows to test every edge case for you

## What the seat should do

- **The website is yours** (auctussystemsops.com repo). TORQUE can't write it.
- **Installing third-party skills is yours too.** CLAUDE.md §6/§7: new plugins and skills are gated through ultron before they land. None of 1-4 are installed today; TORQUE didn't fetch or vet any of them.
  - Find each one's real source.
  - Pin a version.
  - Have ultron read it before use.
- **Playwright (5) is already on the box.** It's the playwright MCP plus Python Playwright, which `test_page.py` and `test_calc.py` already use.
- **Then run them over the live site:**
  - `/`
  - `/diagnostic` (live at 7421ffa)
  - `/jarvis`
- **Push changes only on Kenneth's go in your tab.**

## Known

- Brand tokens: Ink #0D0D0B, Paper #ECE7DA, Signal Green #16B36A, Fraunces.
- The site already has a slop layer in-repo (`/slop`, deterministic) for copy. These skills are for visual design.
