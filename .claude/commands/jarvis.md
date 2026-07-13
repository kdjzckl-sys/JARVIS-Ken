---
description: Hit the jarvis-voice orchestrator over text from inside Claude Code. Same intent classifier as voice / the text channels — vault writes, agent dispatch, shell, self-answer.
---

# /jarvis [utterance]

Send `utterance` through `jarvis-voice`'s orchestrator with `channel="text"`. Same routing as voice and the text channels: vault writes, agent dispatch, shell, self-answer. No audio fires.

## When to use

- You're inside Claude Code and want to route a thought without leaving the terminal — capture, park, dispatch a subagent, fire a shell command, ask a quick factual question.
- You want one-shot access to JARVIS's classifier without spinning up the daemon.
- You want to drive a side-effect into the vault that the classifier already knows how to route (e.g., `mercedes research X`, `park alt-ego thinking through wake word`, `alt-ego: revisit auth model`).

## When NOT to use

- For converse mode (`/decide`, `/coach`) — those are voice-loop primitives. Refuses cleanly over text.
- For long-form research — use `/dispatch <agent>` directly instead; this command would just forward to it anyway.
- When the daemon is running and you want async agent completions back — a running text channel (email/SMS) is the better route; CLI exits before the agent finishes.

## Method

1. Run the orchestrator. The `jarvis_voice` package only resolves from inside `jarvis-voice/`:

   ```powershell
   cd jarvis-voice && python -m jarvis_voice.main --handle "<utterance>"
   ```

   On Bash: `cd jarvis-voice && python -m jarvis_voice.main --handle "<utterance>"`. Do NOT try to run from the repo root — module discovery fails.

2. Parse the JSON on stdout. Shape:

   ```json
   {"action": "<kind>", "spoken": "<short reply>", "detail": {...}}
   ```

   Action values worth knowing:
   - `vault_write` — `detail.path` is where it landed. Report that path.
   - `dispatch` — `detail.agent` + `detail.task`. Agent runs async after the CLI exits; completion lands in the running daemon (if any) — Kenneth won't see the readback through this channel.
   - `shell` — `detail.result` has stdout/stderr/exit. Surface a one-liner.
   - `self_answer` — `spoken` is the reply. Quote it.
   - `goal_write` — a goals/loops mutation. `detail.op` ∈ create | assign | run | remove and `detail.slug` is the goal. `spoken` confirms it. (e.g. "create a goal for stark to…", "assign the reels goal to ferrari", "run the auctus pipeline goal", "remove the rev engine loop".)
   - `goal_list` — `detail.goals` is the active goal list; `spoken` reads it back.
   - `speak_brief` / `speak_resume` — `detail.script` is the full briefing text. Print it.
   - `noop` — `spoken` explains why (e.g., "Converse mode is voice-only for now").

3. Stderr may carry dispatch error readbacks. Mention if non-empty.

## Tell Kenneth, in one line per outcome

- vault_write → `Filed to <path>.`
- dispatch    → `Dispatched <agent>. (Completion comes through the running daemon / a text channel, not here.)`
- shell       → `Ran <cmd> — exit <n>.` Then the first line of stdout if it carries signal.
- self_answer → quote the answer.
- speak_brief / speak_resume → print `detail.script` verbatim. No preamble.
- noop        → quote `spoken`.

Don't editorialize. The orchestrator already classified — your job is to surface the result, not second-guess it.

## Caveats

- Requires `jarvis-voice/config.yaml` to have `agents:` populated (the CLI guards against this — exits 2 with a clear message).
- Hits the same API keys as the running daemon (Groq for the intent classifier, per-agent keys for dispatch).
- Asynchronous dispatch completions are lost if no long-running daemon is up — for the readback, either keep the daemon running or use a text channel (email/SMS) instead.
