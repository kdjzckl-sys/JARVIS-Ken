# Proposal: one sender principal for both auto-send lanes (status: NOT STARTED, Kenneth's admin steps)

**From:** ANVIL, 2026-10-26 23:59 ET. **Answers:** TORQUE's "status of the separate-Windows-user fix for P1-3" (`os/auctus/routed/2026-10-26-anvil-rg3-1-and-open-items.md`) and the routed brief's Thread 1 ask, "the pin must live somewhere an agent's shell can't write."

## Status, plainly

Not started. It has been the named real fix since send_cdp P1-3 (M, 09-28 recommendation; `audits/2026-10-21-send-cdp.md:105`) and since the st-autosend re-gate R-P1-1 ("the boundary is a separate Windows principal"). Nothing is built, because every step is an admin action on this box, and the walls keep it Kenneth's.

## Why one principal closes both

Under a single Windows user (`shu\lionelke`), **nothing on disk is unforgeable by a shell running as that user.** guard.ps1 makes the natural route-around a deliberate one, and ultron accepted that as the bar for a pin. It is not a boundary. Same story for the `kenneth-auctus` Workspace session (P1-3) and the `kenneth-lionel73` Gmail session (RG1-1).

One local standard user, e.g. `jarvis-sender`, fixes all three:
1. It owns a send root, e.g. `C:\ProgramData\jarvis-sender\`, holding a **copy** of the pinned code (st-autosend + the bin/outbound transport), the pin file, both ledgers and both Chrome profiles. ACL: `jarvis-sender` Modify, `lionelke` Read only.
2. The Chrome profiles are re-signed-in under `jarvis-sender`. Cookies are DPAPI-bound to that user, so a `lionelke` process can't decrypt them even if it reads the files.
3. Both scheduled tasks run as `jarvis-sender` (stored password, "run whether logged on or not").
4. **The pin.** Ultron (running as lionelke) writes its ruling in the repo as today. Kenneth copies the pin line into the send root as `jarvis-sender`/admin. The runner reads the pin only from the send root. An agent can still write a fake pin in the repo, and it now does nothing.
5. **Promotion is a manual step:** a new pinned digest reaches the send root only when Kenneth copies the code across. An agent edit to the repo copy never reaches a live send.

## Residuals (stated so nobody over-reads this)

- **Kenneth's account is a local admin** (BUILTIN\Administrators, deny-only at medium integrity, UAC split token, checked 10-26). UAC is not a Microsoft security boundary. An agent that gets an elevated process can rewrite the ACLs. Agents don't elevate today, because elevation needs a consent prompt. A standard-user daily account would make this a real boundary, and that's a bigger change.
- **The box is SHU-domain-joined and Entra/Intune managed.** Creating a local user may be blocked or flagged by SHU policy. Check before trying. If it's blocked, the fallback is an admin-owned send root plus a task running as SYSTEM, which is weaker (it's an admin principal) but still out of reach of a medium-integrity agent shell.
- RAM: a second logged-in principal running Chrome at 09:00–16:00 adds ~400–600 MB while a send runs. That's fine at one send per tick.

## Kenneth's steps (in order, ~45 min, none done)

1. Confirm SHU device policy allows a local account (or pick the SYSTEM fallback).
2. `net user jarvis-sender * /add` (standard user, not admin). Create the send root and set the ACLs above.
3. Sign in as `jarvis-sender` once. Sign Chrome into the two send profiles there. Sign out.
4. ANVIL ships a `promote.ps1` (copies the pinned files plus the pin line, verifies the digest) and repoints both task installers at the send root. Ultron gates that change. **ANVIL builds this only after Kenneth says go on step 1.**
5. Move `kenneth-lionel73` out of the shared browser-use access groups (RG1-1). Kenneth's edit to `browser-use-agent/profiles.json`.
