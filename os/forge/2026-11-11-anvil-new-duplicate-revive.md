# ANVIL-NEW duplicate revive, 2026-11-11: what happened and the two forge fixes owed

**Bottom line.** The /greenlight thread (session 3937bf30) never stayed dead. handoff.py reopened it at 16:56 as a plain tab. The keeper then revived the ANVIL-NEW seat at 17:09 as a fresh session (164cbf03), which made a duplicate of the same thread. The duplicate was stood down at ~17:17: `keeper.py release ANVIL-NEW` (undo with `keep ANVIL-NEW`). The live thread is still kept, as tab 3937bf30 (pid 28360). Nothing in the council run was touched.

## Timeline (runtime/keeper.log, runtime/handoff/handoff.log)

| time (ET) | event |
|---|---|
| 14:59:33 | keeper TRACK seat ANVIL-NEW pid=27460 (the /greenlight thread, session 3937bf30) |
| ~16:09 | that process died |
| 16:43-17:03 | keeper RAM-WAIT ANVIL-NEW (362-1,367 MB free, floor 1,500) |
| 16:51:12 | handoff ARM always 3937bf30 |
| 16:56:36 | handoff OPEN resume 3937bf30 (ANVIL-new): `claude --resume 3937bf30`, no `--agent`/`--settings` |
| 16:58:48 | keeper TRACK **tab** 3937bf30 pid=28360 |
| 17:00-17:13 | Kenneth works the live thread ("ok continue", "clear up ram"). Seats for ai-skills-college reach 6/7 |
| 17:09:18 | keeper REVIVE seat ANVIL-NEW (fresh session 164cbf03): the duplicate |

## Defect 1: handoff resume drops the seat's walls (os/forge/keeper/handoff.py `launch`, ~line 435)

`resume` builds `["--resume", sid]` only. A seat thread reopened this way loses `--agent anvil --settings os/forge/walls.settings.json --name <X>`, so it runs the conversation **without ANVIL's write walls or agent prompt**. Live now: pid 28360's command line is `claude.EXE --resume 3937bf30-...` and nothing else.

Fix: in `arm()`, read the armed process's command line (keeper.processes() already reads it from ntdll) and store `--agent`, `--settings` and `--name` in the relay flag. Have `launch()` re-pass them ahead of `--resume`. Test: arm a fake seat command line, then assert that the launch argv carries all three flags, and that a plain tab stays bare.

## Defect 2: the keeper revives a seat whose session is already alive in another process (os/forge/keeper/keeper.py `tick`)

`handoff_owner()` covers a reopen only for REVIVE_GRACE_MIN (6 min) after handoff opens it. Here the keeper sat in RAM-WAIT through that window. By 17:09 the grace had expired, so it revived the seat even though it had itself TRACKed the same sessionId as a live tab 11 minutes earlier.

Fix: before reviving a seat entry, skip it when any live process carries the seat's `sessionId` (a live tab entry with that sid, or a `--resume <sid>` command line). Log `SAME-THREAD <codename> alive as tab <sid8> pid=<n>`. Test: a seat entry with dead pid P and sid S, plus a live tab with sid S, must give no revive and must log SAME-THREAD.

Cost of not fixing: each duplicate is a full seat (~400 MB) on a box that sits at the RAM floor. Both fixes are forge-owned and small. They are NOT applied yet: keeper.py runs every tick from a scheduled task, and this seat stood down to give its RAM back to the council.

## For Kenneth

- The live greenlight tab runs unwalled. Let it finish the council, then reopen it walled: `claude --agent anvil --settings os/forge/walls.settings.json --name ANVIL-NEW --resume 3937bf30-fb4e-4e70-8e35-2f74764f8f35`.
- The ANVIL-NEW tab opened at 17:09 (session 164cbf03) is the duplicate and is safe to close. The keeper won't reopen it.
