subagent_type: stark
description: FRIDAY copilot zero-error test

# RESUME RUN -- read this block first

This task was started earlier on 2026-10-13 by an in-session agent. The machine REBOOTED at 16:17 ET and killed it mid-task.
JARVIS (session jarvis-1e) is restarting it at ~16:40 ET on Kenneth's instruction: "continue the thread of the overnight threads,
the threads we were working on today, the prism thread today, etc in parallel. You have permission to work on your own."
That instruction covers resuming this task. It grants nothing the original brief below did not already grant.

## Resume rules
1. FIRST inventory the partial work listed under "What survived" below. Continue from it. Do not redo finished steps.
   Do not delete or overwrite a partial file before reading it.
2. Keep a progress file at `runtime/resume-2026-10-13/progress/friday.md`. Line 1 is `STATUS: RUNNING`, `STATUS: DONE`
   or `STATUS: BLOCKED - <reason>`. Below it, append one line per finished step (time, what, file). Create it before
   any other work and update it as you go, so a second restart can pick up from it.
3. Box state now: C: has ~11 GB free (the reboot reclaimed space; any "1.4 GB" figure in the brief below is stale,
   but still check before writes over 500 MB). RAM is the tight resource: about 2.5 GB free with up to 7 sibling
   agents running. Before any heavy process (Remotion render, faster-whisper, a browser, proxy.py, large pandas,
   parallel downloads), check free RAM with
   `powershell -NoProfile -Command "(Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1KB"` and run it
   only at 1200 MB or more. If lower, wait 2 minutes and re-check, up to 3 times, then do the light work
   and note what was skipped. One heavy process at a time, and never leave one running when you finish.
4. Heavy siblings running right now: anvil reel-studio (Remotion renders), stark FRIDAY (faster-whisper),
   berkshire (price pulls), two ferrari lanes (yt-dlp, keep to one process each). Do not touch their files.
5. When finished, set line 1 of the progress file to `STATUS: DONE` (or BLOCKED with the reason), then report back
   to JARVIS as the brief below asks.

## What survived
- Uncommitted partial fixes from the first run in `jarvis-friday/`: README.md, friday/fastbrain.py, friday/session.py, selftest.py (+36/-7 lines). Run `git diff jarvis-friday/` first. Keep what is correct, finish or fix what isn't, and record each in your report.
- The reboot killed any test processes, but check anyway: port 8360 and any python process whose command line contains `jarvis-friday`. Kill only those.
- No progress notes survived, so re-run selftest.py first to get the true 'before' count against the partially fixed tree. Also report the clean-tree baseline with `git stash` NOT used: read the diff instead.

---

# ORIGINAL BRIEF (verbatim from the run that died)

Fix mode. Kenneth's instruction, verbatim (2026-10-13): "make sure the cluely open source project we did is fully functional with zero errors, test it out until it doesn't break." The project is FRIDAY, the Cluely-style live meeting copilot HUD in `jarvis-friday/` (in the JARVIS repo). It's the only Cluely-style project on disk. If you find evidence of a different Cluely project, stop and report its path instead of guessing.

## What FRIDAY is (from memory notes, 2026-08-04; verify against the code)
- Launch `run-friday.ps1`. `selftest.py` has 84 credential-free checks. It reuses `jarvis-voice/.venv` (faster-whisper base.en, sounddevice, scipy, httpx), so nothing should need installing.
- Two answer lanes. **fast** (`Ctrl+Alt+Space`) is an OpenAI-compatible chat against free keys in `jarvis-voice/.env` (cerebras, groq, mistral). **deep** (`Ctrl+Alt+D`, and the recap) runs `claude -p` with a TRIMMED MCP config, run from a dir OUTSIDE the repo with `--add-dir`, so the repo's auto-commit Stop hook doesn't fire per question.
- A tkinter overlay with `SetWindowDisplayAffinity(WDA_EXCLUDEFROMCAPTURE)`. Audio capture is callback-mode, with WASAPI > DirectSound > MME > WDM-KS fallback, a 48k loopback downmixed to 16k, and mic-only mode that announces itself.
- It arms by spoken phrase, `Ctrl+Alt+M`, a calendar event, or `POST 127.0.0.1:8360/arm`. `/status` mirrors the last answer.

## Task
1. Run `selftest.py` and record the exact pass/fail counts and the exit code.
2. Run a real end-to-end session without a live meeting. Feed synthetic audio (generate a WAV with a spoken-style question, or use any test fixture in the repo) through the transcription path, then arm via `POST /arm`, hit `/status`, and exercise both lanes: fast with a harmless synthetic question, and deep once, timed. Then disarm and produce the recap. Cover startup, shutdown, restart, and the no-loopback-device path.
3. Stress it: repeated arm/disarm, overlapping questions, a provider key missing or returning 429 (simulate it, don't burn real quota), the port already in use, the calendar connector unavailable, and an empty transcript.
4. Fix every error at its root cause, re-run everything, and repeat until a full pass is clean twice in a row. Add a selftest check for each bug you fix, so it can't regress silently.
5. Leave nothing running. Afterwards, verify by command-line match that no python, ffmpeg or claude process from your tests survives, and that port 8360 is closed. Close the overlay window.

## Rules
- Use only synthetic, non-sensitive test content. The fast lane sends text to third-party providers, so no real meeting text, names or calendar content goes to them.
- Never record the room mic to disk. If a test needs the live mic, keep it in memory and under 3 seconds, or skip it and say so.
- Install nothing new. C: has only about 1.4 GB free, so check free disk before writing any audio fixtures, and keep them under 20 MB total in your scratch dir. Don't write fixtures into the repo unless they're tiny and needed by the selftest.
- Never `cd` in shell commands. Use `py` (not `python`), with `-I` where it reads downloaded data. Judge every check by its exit code, never by empty output.
- FRIDAY was never Ultron-gated: it shells out to a CLI, opens a local port, and reads untrusted event text into model context. If you change any of those surfaces, list them for an ultron audit. Don't self-certify security.

## Report back (under 250 words)
Selftest counts before and after, every bug found (symptom → root cause → fix → the regression check added), the deep and fast lane latencies you measured, what you couldn't test on this box and why, and confirmation that nothing is left running.
