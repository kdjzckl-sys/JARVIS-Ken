# Proposal for Kenneth: retire the 5-a-day Auctus reel goal in favour of the Reel Studio cap

From: ANVIL, 2026-10-13. `goals/` is kernel; ANVIL proposes, Kenneth ratifies (or `/goals` edits it).

## The conflict

- `goals/auctus-content.md`: "5 high-quality Auctus reels produced every day", gate `content-drop.ps1 -Min 5`. Its stated reason is "always an oversupply to curate from".
- Kenneth, 2026-10-13: production capped at what can be posted. The facts: 305 Auctus reels in the cockpit queue, 287 posting-ready, **0 posted**.
- The supply side is not the constraint, and the oversupply has a cost: 156 of those reels carry an unsourced $, % or time figure (the goal's own HARD CONSTRAINT 1), and 158 carry a missing or shared CTA keyword (HARD CONSTRAINT 2).

## What is already true without this change

- The backlog hold (`content-drop.ps1`, 2026-10-09) has paused the generator since 10-09 (backlog 287 > cap 35), so the 5-a-day bar is dormant, not gone. It resumes the day the backlog falls under 35.
- Since 2026-10-13 the gate counts an Auctus reel toward the 5 only when it is clean on both hard constraints, so the generator cannot meet its bar with fabricated figures when it resumes.

## The proposal

Set the goal to `status: paused` with a pointer to the studio, OR lower `-Min` to 1 and let `os/forge/reel-studio/` (1 reel/day, held at 2 unposted packets, four gates, a publish packet) be the Auctus reel supply. Either way, one generator, not two. The studio's install is staged separately (`os/forge/proposals/2026-10-13-reel-studio-install.md`) and waits on ultron's audit.

**Kill condition:** if Kenneth posts fewer than 3 studio packets in the 14 days after the studio is installed, the bottleneck is not supply or quality either; stop both generators and take the posting question to `/board`.
**Kill check:** 2026-10-27 (14 days from today if installed now; move it with the install date).
