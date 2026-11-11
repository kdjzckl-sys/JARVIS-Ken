---
agent: vision
query: Agent-runtime data at rest - where headless LLM CLIs persist transcripts, request bodies and caches outside the cwd; why cleaning the temp cwd is not ephemeral; how to run one ephemerally and prove it
date: 2026-11-11
mode: dossier
domain: llm-security
top_finding: On this box (Claude Code 2.1.322), a default `claude -p` from a temp cwd that is then deleted still leaves the full prompt in plaintext at ~/.claude/projects/<cwd-slug>/<uuid>.jsonl. That was proven with a canary in 2 of 2 runs, and docs give it 30-day retention. `--no-session-persistence` dropped the canary from every changed file (0 hits) but still created an empty project dir. Of the repo's code files, 7 production files carry the flag. The fleet's heaviest Class A spawners (mail_triage_dispatch.py, subagent_client.py, _runner.ps1) do not.
applies_to: [jarvis]
connects_to: [llm-agent-isolation-taxonomy, claude-code, jarvis, 2026-11-06-os-sandboxing-agent-tool-execution-windows, 2026-10-15-jarvis-friday-warm-lane]
---

VERIFY: (1) `--no-session-persistence` leaves an empty `projects/<slug>/` directory. This was seen in 3 of 3 flagged runs here, and Ultron's a021f9a5 teardown note says the same, but it is one CLI version. (2) `history.jsonl` sits outside the 30-day sweep: the oldest entry seen is 199 days old, from one box and one observation. (3) The spawn-site census comes from grep only and was not opened file by file.

# Agent-runtime data at rest: why a temp cwd is not an ephemeral run

## Mode
Dossier. The topic is one concrete tool's persistence behavior, the `claude` CLI that the whole fleet shells out to. It is settled by reading the installed binary's `--help`, the vendor data-usage doc and an executed probe on this box, not by a survey.

## Answer
A headless agent CLI keeps its state keyed to the working directory but stores it in the user profile, so deleting the cwd deletes nothing. For Claude Code that store is `~/.claude/projects/<cwd-slug>/<session-uuid>.jsonl`. It holds every user turn, every answer and request metadata, in plaintext, and the docs keep it for 30 days unless `cleanupPeriodDays` says otherwise [1]. On this box a default `claude -p` from a temp dir that was then `rm -rf`'d left the canary prompt in a new `projects/C--Users-lionelke-AppData-Local-Temp-vprobe-default-*/<uuid>.jsonl` (canary found, 1 of 1 measured run). With `--no-session-persistence` ("only works with --print" [2]) the canary appeared in 0 changed files, 0 times in `~/.claude.json` and 0 times in `history.jsonl`. The flag is what makes a print-mode run ephemeral on disk. The proof is a canary plus a before/after file diff, not the absence of an error. It is still not ephemeral end to end: the request went to the API, and the standard API retention there is 30 days [1].

## How it works

**The stores (measured 2026-11-11, CLI 2.1.322, this box):**

| Store | What lands there | Size now | Retention observed |
|---|---|---|---|
| `~/.claude/projects/<slug>/*.jsonl` | full session transcript per run, slug derived from cwd | 3,627 files, 5.0 GB, 12 slug dirs | oldest file mtime 2026-10-12 = exactly 30 days, so the default sweep is running (`.last-cleanup` 2026-11-11T22:16Z) |
| `~/.claude/history.jsonl` | prompt history | 5,468 lines, 1.5 MB | first entry 2026-04-26, i.e. **199 days**, outside the 30-day window (observed once, unverified as design) |
| `~/.claude/file-history/` | pre-edit snapshots of files the agent edited | 3,679 files, 99 MB, 189 session dirs | session dirs dated 2026-10 (137) and 2026-11 (52), so it looks swept. File mtimes reach back to 07-13 because snapshots appear to keep the source file's mtime (inference) |
| `~/.claude/shell-snapshots/` | shell env snapshot per run | 350 files, 1.7 MB | one appeared on the default probe run even with `--tools ""` |
| `~/.claude/sessions/<pid>.json` + `.key` | live-session registry | 18 files | written on **both** probe runs, flagged or not (whether removed at exit: unverified) |

**Why the temp-cwd pattern fails.** The slug is derived from the cwd path, so every fresh `mkdtemp` makes a fresh project dir under `~/.claude/projects`. The cleanup step (`rm -rf "$cwd"`, `_cleanup()` in FRIDAY) only touches the cwd. The transcript lives in the profile, outside the temp dir [3]. The result is one orphan dir per spawn, readable by any process running as Kenneth, kept for 30 days. Six temp-slug dirs exist today (`ep1run` 3.2 MB, `ep02run` 2.4 MB, `ep03run`/`ep04run` empty, a `scratchpad` 324 KB, a bare `Temp` empty). Their writer is unidentified. `ajs run_ai.py` uses the prefix `ajs-t01-` and has carried the flag since c6e74876 on 2026-11-06, so it is not the `ep*run` writer.

**What the flag does and does not stop (probe, 2 cases, canary in the prompt, synthetic content):**
- Default: the canary was in `projects/...vprobe-default-AmFF/<uuid>.jsonl`. It was not in `history.jsonl`, so print-mode prompts do not go to prompt history (0/2). There was no `~/.claude.json` project entry for the temp cwd (0/2). A shell snapshot was written.
- `--no-session-persistence`: the canary was in 0 of the changed files. **A project directory for the temp slug was still created, empty.** That matches Ultron's a021f9a5 note "empty scaffold removed on teardown only if fileless." The `sessions/<pid>` registry was still written. So the flag stops the transcript, not every profile write.
- Entry points executed: `claude -p` with `--tools ""`, model `claude-haiku-5-5`, cwd under `%TEMP%`, stdin `/dev/null`. Not executed: MCP-enabled runs, `--output-format stream-json`, `--resume`, Agent SDK spawns, `--bare`. Each could add stores this probe never saw.

**How to prove a run is ephemeral (the method that worked, and three traps hit on the way):**
1. Put a unique canary in the prompt, touch a marker file, run, then `find ~/.claude ~/.claude.json -newer marker -type f` and grep only those files for the canary. Also check `ls -d ~/.claude/projects/*<slug>*` for scaffold dirs. The canary is the discriminator, because the live fleet writes into `~/.claude` concurrently (two other sessions' subagent transcripts showed up in the mtime diff).
2. Trap: `--tools <tools...>` is variadic. `claude -p --tools "" "prompt"` eats the prompt as a tool name, then blocks on stdin forever (hung 4 minutes here). Put the prompt before variadic flags, or feed it on stdin.
3. Trap: a whole-tree `grep -r` over the 5 GB `projects/` timed out twice. Scope the grep to files newer than the marker.
4. Trap: killed probe runs leave their own scaffold dirs, and a glob that matches several breaks naive cleanup. This probe left 5 synthetic dirs that had to be removed by name.

**Beyond the local disk.** "Ephemeral" has three layers: (a) local profile stores (above); (b) user hooks, which get a `transcript_path` (ledger 2026-10-15: 0 user hooks today, latent); (c) provider-side retention. The data-usage doc gives a standard 30-day retention [1]. Zero-data-retention is an org-level API arrangement, not a CLI flag. (inference) The same cwd-keyed-profile pattern is what to look for in any other agent CLI the fleet runs, such as Hermes profiles and the Codex lane. Where those stores live was not checked this run.

## How this applies to Kenneth's stack

Ultron's FRIDAY P2-1 (2026-10-15) was the real instance. Warm and deep lanes wrote meeting transcripts plus calendar titles to `~/.claude/projects` past the temp-dir cleanup. a021f9a5 fixed both lanes. The census shows the fix stayed local:

- **Flag present (grep): 9 code files, 7 of them production.** These are `jarvis-friday/friday/warmbrain.py`, `brain.py`, `os/forge/muse-mcp/server.py`, `ajs .../run_ai.py`, `write_ai_run.py`, `ai-baby-reels/build/gate/gate.mjs` and `remote-floor/probe_live.py`. The other 2 are tests: `selftest.py` and `muse-mcp/test_server.py`.
- **Flag absent: 53 files match a `claude -p` spawn regex.** That count includes 8 backup copies, tests and comment-only mentions. It is a regex count, and the files were not opened. The Class A spawners in that set are:
  - `jarvis_voice/mail_triage_dispatch.py` (7 hits). Untrusted inbound email bodies end up in a 30-day plaintext transcript, a second copy that the mail sanitizer's design never accounted for.
  - `jarvis_voice/subagent_client.py` (10)
  - `app_bridge.py` (6)
  - `agent_bus.py`
  - `bin/agents/_runner.ps1`, the fleet runner
  - `jarvis-ui/.../goals/[slug]/run/route.ts`
  - `bin/loops/reflect*.ps1`
- **Don't flip it fleet-wide.** tokenlab, `usage-ledger`, `rtk discover` and task-observer read these transcripts, and the "86% is cache" measurement is computed from them. Turning persistence off everywhere blinds the cost layer. The rule:
  - A content lane that needs neither resume nor measurement gets `--no-session-persistence` plus an assertion that no new non-empty `projects/*<slug>*` dir appears. That covers FRIDAY, mail triage, anything carrying client PII or meeting content.
  - Every other lane relies on `cleanupPeriodDays`. Set it explicitly in `~/.claude/settings.json`, where it is unset today, so the 30 days is a decision and not an inherited default. Lower it only after confirming tokenlab's lookback window, which is unknown here.
- **history.jsonl is the long tail.** It holds 199 days of interactive prompts, and the 30-day transcript sweep does not cover it. If Kenneth ever pastes a key or client detail into an interactive prompt, it lives there with no retention.
- **Empty scaffold dirs** from flagged runs are harmless but accumulate. The FRIDAY teardown's "remove if fileless" step is the right pattern to copy into any other flagged spawner.

## How this connects to the wiki
- Strengthens: `[[llm-agent-isolation-taxonomy]]`. This is the system-environment boundary in practice: the agent's state escapes its sandboxed cwd into the shared profile.
- Strengthens: `[[2026-11-06-os-sandboxing-agent-tool-execution-windows]]`. That brief named this as its write-side twin. A sandbox `allowWrite` that excludes `~/.claude/projects` either breaks a default run or forces the flag.
- Strengthens: `[[2026-10-15-jarvis-friday-warm-lane]]` (Ultron P2-1). The finding generalizes past FRIDAY.
- Entities: `[[claude-code]]`, `[[jarvis]]`.
- New page worth writing: `[[agent-run-ephemerality-proof]]`, covering the canary plus `-newer` diff method and the three traps, as a reusable check.

## Where we're uncertain
- All behavior is CLI 2.1.322 on Windows. Persistence layout has changed across versions, so re-probe after upgrades.
- `history.jsonl` exclusion from the sweep rests on one observation (oldest entry 199 days). The docs' application-data page [3] was linked but not read this run.
- Whether `sessions/<pid>.json` is removed at process exit was not checked.
- The shell-snapshot write was seen once, on the default run only. Not established as flag-dependent.
- Spawn-site status is grep-level. A file can match the regex without spawning, and a spawn can pass the flag through a variable that the grep misses.
- MCP-enabled, stream-json and Agent SDK runs were not probed and may write more, such as MCP logs and debug files.

## If Kenneth wants to push further
- Add a Class C selftest that runs the canary probe against every lane marked Class A in `routing/policy.json`. It fails if a non-empty `projects/*<slug>*` appears, which turns this brief into a gate.
- Re-run the probe for an MCP-enabled `claude -p` and for a Hermes profile run, to map the stores this probe never touched.

## Sources

Accessed 2026-11-11. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade**, **scraped**.

1. **Anthropic, Claude Code "Data usage" doc.** https://code.claude.com/docs/en/data-usage.md - "Claude Code clients store session transcripts locally in plaintext under `~/.claude/projects/` for 30 days by default ... Adjust the period with `cleanupPeriodDays`", plus standard 30-day retention. Tier: primary.
2. **`claude --help`, Claude Code 2.1.322 (installed binary).** `--no-session-persistence`: "Disable session persistence - sessions [will not be saved to disk and cannot be] resumed (only works with --print)" (help text wrapped in capture). Tier: primary.
3. **Anthropic, Claude Code "application data" doc.** https://code.claude.com/docs/en/claude-directory.md#application-data - what is stored and how to clear it. Linked from [1], not read this run. Tier: primary (unread).
4. **Executed probe, this box, 2026-11-11.** Canary plus `-newer` marker diff, 2 cases (default / flag), synthetic prompt, Haiku 5.5. Script at `%TEMP%/vision-probe/probe2.sh`. Tier: primary (own measurement).
5. **Ultron, `2026-10-15-jarvis-friday-warm-lane.md` P2-1, and security ledger 2026-10-15 rows (fixed a021f9a5; P3 user-hook transcript_path, false-positive today).** Tier: primary (internal audit).

### Triangulation notes
- **Transcripts persist outside the cwd for 30 days by default:** the vendor doc [1], the probe [4] (canary in the projects jsonl after the cwd was deleted) and Ultron's FRIDAY finding [5] converge. The oldest-file-equals-30-days measurement agrees with the default sweep.
- **The flag prevents the transcript but leaves a scaffold:** the probe [4] (3 of 3 flagged runs left a dir, 0 canary hits) and Ultron's teardown note [5] converge. The help text [2] does not mention the dir.

Save to: JARVIS/wiki/raw/agents/vision/2026-11-11-agent-runtime-data-at-rest-ephemeral-runs.md - ready to /ingest after save.
