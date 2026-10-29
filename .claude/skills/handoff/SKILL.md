---
name: handoff
description: Continue a Claude thread in another window, either before the current one dies or after it already has. Use when Kenneth says a shell, thread, PowerShell or window "died", "timed out", "crashed" or "got killed" and wants it continued with its memory and context; when he asks to move, hand off, or continue this chat in a new window or tab; when a "[handoff pulse]" warning reports memory pressure; or before a long step on a box with under ~1.5 GB free. Writes a brief from the transcript, reopens the thread with `claude --resume` (or a fresh session that reads the brief) in a new tab, and can arm a lifeboat that reopens this thread if it crashes. Keywords: handoff, hand off, new window, continue in another window, thread died, powershell died, session died, crashed, killed, timed out, resume thread, lifeboat, before it crashes, low memory.
---

# handoff: keep a thread alive across windows

Owner: forge (ANVIL). Code: `os/forge/keeper/handoff.py`. Briefs, relay flags and the log are in `runtime/handoff/`, which is gitignored because briefs quote the conversation.

A thread is the transcript, not the window. `~/.claude/projects/<proj>/<sid>.jsonl` survives a killed process, so the job is to reopen it in a new tab without losing the turn that was in flight and without two windows working the same thread.

## Pick the case

**1. Threads already died** ("continue the shells that died", "the powershells timed out"):

1. `py -3 os/forge/keeper/handoff.py list` shows Kenneth's terminal threads from the last 12 h, LIVE or dead, with each one's last ask. Dead + recent = the ones he means. If it's ambiguous which threads he means, ask in one line (memory: feedback_one_window_per_thread). Every thread reopens in its OWN tab. Never continue another thread's work in this window.
2. For each dead thread, write a `--next` note with anything this window already learned or did for it (for example "the PDF it was looking for is X, already opened"). That way the reopened thread doesn't redo it:
   `py -3 os/forge/keeper/handoff.py brief <sid8> --next "..."`
3. `py -3 os/forge/keeper/handoff.py open <sid8> --wait 60` opens it now if free RAM is at or above the floor (`bin/agents/ram-floor.json`, 1,500 MB). Otherwise it queues a relay that opens it once RAM frees. Relays wait 120 s between opens, so several queued threads never launch together. The tab opens idle on the resumed conversation, and Kenneth types "continue" there: a prompt passed with `--resume` never lands.
4. `--fresh` instead of resume: a new session told to read the brief. Use it when the thread was near its context limit, or when resume fails.

**2. This thread is at risk, or Kenneth wants it moved** ("move this to a new window", a `[handoff pulse]` DANGER line, or a long step to run at under ~1 GB free):

- Lifeboat, keep working here: `py -3 os/forge/keeper/handoff.py arm self`. If this claude dies while its shell survives (reaper, OOM, crash), the thread reopens in a new tab. If Kenneth closes the tab, it does nothing. `disarm self` turns it off.
- Move it now: first write the next step into the brief, `py -3 os/forge/keeper/handoff.py brief self --next "<what you were about to do, what's half-done, what not to redo>"`. Then run `py -3 os/forge/keeper/handoff.py open self`. That arms a relay, and the moment Kenneth types `/exit` here the thread reopens in a new tab under the same session id, with the full context. Tell him exactly that in one line, then **stop working in this window**.
- Fork, both windows up: `open self --now` (`--resume --fork-session`), only when RAM is clearly above the floor and Kenneth wants the old window kept open. The old window must not keep working the same thread.

## Rules

- Never pass `--force`-style workarounds and never kill processes to make room. Under the floor, queue with `--wait` and tell Kenneth what's using the RAM (Chrome, Spotify, Comet are the usual ones) so he can close it.
- Exit codes: 0 done, 2 unknown session, 3 that session is still running in its own window (route there, don't open a second copy), 4 RAM guard.
- Read the brief before you claim what a dead thread finished. "In flight" tool calls never got a result. "Background work" may have finished after the death, so check its output before re-running anything (memory: project_session_death_workflow_recovery).
- Kenneth's standing rules carry into every reopened thread: nothing sends or posts unless he ratified it, drafts only.
- The `[handoff pulse]` line comes from the UserPromptSubmit hook (`handoff.py pulse`). It only speaks under pressure and at most once an hour per level. Mention it to Kenneth once, in one line, and don't nag.

## Why this exists

On 2026-10-28 four of Kenneth's threads died, two at 17:29 and two at 19:22. All four were killed by `bin/loops/agent-reaper.ps1`, which reaped any `claude` older than 4 h under commit pressure, interactive tabs included. The reaper now spares `kind: interactive` sessions. Threads can still die from commit exhaustion, sleep on battery, or a reboot, and each recovery used to be a by-hand transcript dig.
