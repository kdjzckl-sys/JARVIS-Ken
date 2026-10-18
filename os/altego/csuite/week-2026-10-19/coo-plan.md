# COO plan: week Mon 2026-10-19 to Sun 10-25

maybach (COO), 2026-10-17. This is a proposal. PRISM saved it and applied the ledger corrections to `LEDGER.md` the same day.

## Seat threads (WIP limit 3)

| Seat | 1 | 2 | 3 | WAITING |
|---|---|---|---|---|
| **PRISM** | R1+R2 landing + entry deploy (Mon). Done = restart → probe `simple-v2` passes → the time claim is set to Kenneth's timed number → Kenneth pushes → live serves v2. | **S1** scoreboard instrument fix (Mon AM) + a 10-19 baseline `latest.json` before ep1 | C2 deck v1 (Fri 10-24), traction slide from scoreboard reads only | R5 D1/D7 queryable (start Thu 10-22, needed for YC 10-30) |
| **ferrari** | R4 close-rate fix list: DONE 10-17 (`cmo-plan.md` §3) | G1 test read daily + 72h read Thu on ep1-ep3. Keep/kill per format by Sun | G3 founder-episode script (Wed) → midas | G4 competitor decodes (serve no week number) |
| **midas** *(hand-dispatch only: autoresearch gate locked out)* | Post packs ep1-ep3 by Sun 10-18, ep4-ep7 by Wed | **R7** direct-invite DM pack (Mon AM), refreshed from `areas/alt-ego/beta-launch/friends-kit.md` | G3 founder pack (Thu) | |
| **pagani** | C3 demo EDL + end card (Wed), final cut (Fri). Renders need the restart. | | | G2 gym-split enlarge (only if format A wins Thu) |
| **bugatti** | C1+C8 playbook: DONE 10-17 (`vc-playbook/PLAYBOOK.md`) | C2 deck outline: DONE inside PLAYBOOK §2 | C5 drafts: SR008 by Fri 10-24 (only on Kenneth's leave GO), YC by Tue 10-27 | C6 tier-A emails; PearX / LAUNCH / Founders Inc after YC |
| **stark** (ANVIL) | R3+R6 fabricated-state removal (Tue): 0 hits for "47 active members", `HOUSE_MEMBERS = [You]` outside demo, "House standing: 3rd of 12" | A2 account deletion (Wed) | A3 native PKCE (Fri) | A1 token/taste pass. Pull it forward if A2 lands early: entry → reveal also lifts close rate. |
| **ultron** (ANVIL) | Gate A2 (Thu) | Gate A3 (Sat/Sun) | A4 privacy vs code vs labels (Fri) | A5 (Kenneth's age call), A6/A7, A8 |
| **vision** (ANVIL) | A1 step 1: guideline text + HIG checklist (Mon) | | | |

## Kenneth's hands-only list (ordered by what each item unblocks)

1. **BLOCKER: restart, then get C: to 5 GB or more free.** C: read **0.11 GB free** at 10-17 PM (PRISM). The pagefile is allocated at **25 GB** with 4.5 GB in use. A restart alone may not free C:.
2. **BLOCKER: confirm @altdotego is a Business/Creator account** (needed for Insights). Status UNKNOWN since 07-30.
3. **BLOCKER: time one full intake on your phone (R2), 25-30 min.** The R1 push waits on this number.
4. **BLOCKER: push `feat/landing-simple` after PRISM's render check (R1), Monday.**
5. **BLOCKER: send direct-invite wave 1 (R7) Monday.** Wave 2 goes Thursday if Wednesday is behind pace. About 45 min each. **This is the critical path.**
6. **Post ep1-ep5 at 12:00 ET, Mon-Fri.** Run the `/posted` line right after each one. Fill `os/altego/attribution/views.json` from Insights at the 72h mark.
7. **SR008 leave-of-absence: GO or NO-GO.** The residency is Feb-Apr 2027 in SF. This has been unanswered since 10-11.
8. **C4: did Z Fellows, DRF or Contrary go out?**
9. **Capture the demo screen recordings off prod (Wed/Thu)**, only after stark's R3/R6 are live.
10. **Film one founder episode for your personal IG (Thu).**
11. **Age floor: 16 or 18+ (A5).** It's a positioning call.
12. **Rotate the secrets pasted on 10-04 (A9).** The order of the rotation versus the paste is UNKNOWN.
13. **Submit SR008 by Sun 10-26, if GO.**

## Critical path to 20 reveals

The target needs 40-50 starts, which means about 110-140 landings. That's roughly 3x the last measured week. Pace: about 2.9 completes a day.

1. Restart.
2. S1 + baseline snapshot (Mon AM).
3. Time the intake → R1 push (Mon).
4. R7 wave 1 + ep1 (Mon).
5. stark R3/R6 live (Tue).
6. Founder script + pace check + demo capture (Wed).
7. Wave 2 if behind + 72h read + founder episode (Thu).
8. ep4-ep7 (Fri-Sun).

**The thread that kills the week if it slips is R7, Kenneth's direct invites.** Reels from a 7-follower account are a lottery ticket. Every "organic" breakout ferrari decoded in this lane (Tomo, Focustown, Erly, PicPet) turned out to be paid or agency distribution. If no wave has gone out by Tue 10-20, 20 reveals can't be reached.

## Daily scoreboard read (23:00 ET)

0. **Box:** flag if RAM is under 2 GB or C: is under 5 GB.
1. **#1 reveals and #2 close rate.**
   - Run `ALTEGO_ADMIN_TOKEN=... node os/altego/dashboard/snapshot.mjs > os/altego/dashboard/latest.json`.
   - Use `d1.intake_complete` and `d1.intake_start`, summed daily from Monday. d7 is a cross-check only.
   - Use `intake_complete`, not `reveal_view`.
   - Pace to flag against: Mon 3 / Tue 6 / Wed 9 / Thu 12 / Fri 15 / Sat 18 / Sun 20. Flag when 3 or more behind. Under 6 by Wednesday means wave 2 goes Thursday.
   - Close rate under 10 starts: print "n too small", not a rate.
   - Flag if birth_abandon / birth_view is over 30%.
   - Call out test sessions explicitly.
2. **#3 reels.** Count altego rows in `areas/content/altego/performance.jsonl`, not snapshot `reels_posted` (until S1 lands). Flag if a weekday has no new row by 14:00 ET.
3. **#4 via taps.** Run `node os/altego/attribution/via-readout.mjs --days 14 --json` with `views.json`.
   - The instrument measures per 1k **views**, not reach.
   - Flag a posted tag with 0 landings at 24h.
   - Flag a missing views.json at 72h.
4. **#5 capital.** Check `ls os/altego/vc-playbook/`. Milestones to flag: outline Wed (done early), deck v1 + demo Fri, SR008 confirmation Sun.
5. **#6 App Store.** Look for stark branch commits and `os/forge/audits/`. Flag if there's no stark commit by Tuesday, or no A2 verdict by Thursday.

## UNKNOWN this run

- The @altdotego follower count
- The IG account type
- stark's branch name
- Whether C4 went out
- The A9 rotation order
