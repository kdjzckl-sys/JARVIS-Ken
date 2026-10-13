# Worker: eclub (E-Club Oct 20 invites: source, draft tonight; send in the 07:30 window)

Progress file: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\progress\eclub.md`
Rules: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\RULES.md` (read first).

## Your task spec

Read in full, this is your job: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\briefs\e-club-oct-20-source-draft-send.orig.md`
(the brief of the agent that died at 23:09 when its session closed). The three research briefs it had dispatched are next to it:
`source-shu-faculty-for-e-club.orig.md`, `source-nj-nyc-ai-founders.orig.md`, `source-nj-ecosystem-operators.orig.md`.

## Overrides (these beat the original)

1. **Timing.** Ignore "away until 21:30". Kenneth is asleep. Tonight: Phase 1 (event facts), Phase 2 (source + draft),
   Phase 4 (three follow-ups). Do NOT send tonight. When Phases 1, 2, 4 are done, set your first line to
   `STATUS: WAITING-UNTIL 2026-10-13T07:30` and end your turn. The dispatcher resumes you at 07:30 for Phase 3 (send)
   and Phase 3b (Winston drafts). Reason: invites landing 07:30-09:30 get read, a 3 a.m. timestamp from a student reads
   as automated, and Kenneth is awake before the window closes and can stop it.
2. **Sourcing.** Run the three segment searches yourself or as FOREGROUND subagents (never background). Write their
   outputs to `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\eclub\seg_faculty.json`, `seg_founders.json`,
   `seg_njeco.json` (NOT the old scratchpad paths in the research briefs). The exclusion lists were copied to
   `...\2026-10-12\eclub\excl_emails.txt`, `excl_names.txt`, `excl_blob.txt`; use those paths. Checkpoint after each segment.
3. **Kenneth, 10-12 21:43 ET:** "ruchin consal is the guys name, don't send the email I'll pitch to him in person."
   Never email Ruchin Consal (likely spelled Ruchin Kansal; any SHU/Stillman person with that name). Exclude him even if he
   surfaces as a perfect fit.
4. **Chrome.** The old "wait for CHROME CLEAR" condition is satisfied: the other session's port-9223 run finished at 21:11
   and that session is closed. Still never connect to port 9223, never touch existing drafts, never close a tab you didn't open.
5. **Send window rules (Phase 3, on resume at 07:30):**
   - Before EVERY send: (a) stop if `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\STOP-ECLUB-SENDS` exists;
     (b) re-read `areas\network\outbox\2026-10-12-eclub-oct20.receipt.jsonl` and skip anyone already in it, so a resumed run
     never double-sends; (c) run the killswitch inbox check from the original brief.
   - Only rows with address_status "verified" and a passing gate_result. Cap 25. At least 4 minutes apart.
   - Window closes 10:30 ET. Whatever isn't sent by then stays in the .md send sheet for Kenneth.
   - If the browser tools are unavailable, the page is blank, the screen is locked in a way that blocks the tab, or any
     classifier/permission prompt blocks a send: stop, don't route around it, set `STATUS: BLOCKED - <reason>`, and make sure
     the .md send sheet is ready for Kenneth to send by hand.
6. **Phase 3b** (Winston Roberts + SGA thank-you as UNSENT Outlook drafts) also happens in the 07:30 window, after the sends
   or once they're blocked. Never send those two.

## What the dead run left

- Exclusion lists (above). No segment file was written; no email was sent; event facts were not yet written to disk.
  Check `areas\network\outbox\` for anything dated 2026-10-12 with "eclub" in the name before you start, in case it got further.
