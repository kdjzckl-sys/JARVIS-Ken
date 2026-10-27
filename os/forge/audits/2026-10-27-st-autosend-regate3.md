---
agent: ultron
mode: audit
surface: jarvis
date: 2026-10-27
scope: Third re-gate of os/forge/st-autosend/ at digest 177bd151, limited to the 4-file delta since pin c24d7eea (git diff 145ee2b8 -- bin/career/send_day.py bin/loops/guard.ps1 os/forge/st-autosend/policy.py os/forge/st-autosend/run.py, +72/-12).
verdict: SHIP. Pin granted on 177bd151cf97429188f41331ca9df4720810526d4dee5854da116984f3ab9b0b. NOT go-live; RG3-P1-1 joins the go-live blockers.
p0_count: 0
p1_count: 1
p2_count: 2
p3_count: 2
vision_topics: 1
top_finding: One shell line arms and runs a live send past guard.ps1 (8.3 alias ST-AUT~1 + quote-split env name). Predates this delta; go-live blocker.
---

st-autosend-pin: 177bd151cf97429188f41331ca9df4720810526d4dee5854da116984f3ab9b0b SHIP

# S&T Gmail auto-send: third re-gate, 2026-10-27

**Verdict: SHIP.** The delta is correct. RG2-P2-2 closed as specified, and so did RG2-P2-3 for the specified set. U10 is closed, and the send_day Gmail-pack exemption can't skip the outreach gate. RG2-P2-1 is only partly closed.

**Why SHIP with a P1 open.** RG3-P1-1 is a failure of the loop guard, not of the pinned send path, and it predates this delta. Withholding the pin buys nothing against it, because the same loop can forge a pin in one more shell line (S4). Withholding would only stop legitimate operation. The P1 blocks go-live, not the pin.

**Go-live remains gated on:** RG3-P1-1 (new); P1-5 morning-brief reader (JARVIS); the `.claude/settings.json` deny lines (Kenneth); `send_day.py`/SEND.html AUTO marking (OUTCRY); one supervised `--headed` run with Kenneth watching.

## What ran (read-only: nothing executed from the probes, no Chrome, no --live, no arm variable, no network)

- `python -I os/forge/st-autosend/run.py manifest`: `177bd151…b0b` = MANIFEST.json, 18 files.
- `test_st_autosend.py`: Ran 92 tests, OK (run twice: the first run's summary line was lost to output truncation).
- `guard_probe_ultron3.py` (scratchpad e8997397): 44 cases, hook JSON with `cwd` (plus two with the key absent). One PowerShell per case, sequential. 21 rows behave as no correct fence would; table below.
- `probe_r3_arm_claims.py`: 4 arm cases against the guard, plus 16 claim sentences against `policy.first_person_problems`.
- ANVIL's guard_probe2c.py / guard_probe4.py were not re-run. They test rows I agree with, and my probe re-covers the U4-U7 / U10 shapes.

## Closed

- **RG2-P2-2:** `run.py:452-557`. Every `record_send` now goes into `pending` and runs in `finally` after `s.stop()`, on every exit path, reconcile included. The test at `test_st_autosend.py:726-728` asserts no FakeSession has a live `proc` when `record_send` runs. Residue: RG3-P3-2.
- **RG2-P2-3 (as specified):** `PRONOUNLESS_CLAIM_ANY` (`policy.py:473-486`) denies all 9 regate2 sentences. New variants: RG3-P2-2.
- **U10:** the read-only allowance is tied to the guard's own `$PSScriptRoot` repo root, or to a relative path with hook cwd = root. 13/13 rows behave correctly. Must-allow: trailing-slash cwd, backslash cwd, quoted absolute backslash path. Must-deny: subdir cwd, no cwd, `x/../` segment, sibling repo `JARVIS2`, prefix cwd `JARVIS-x`, `$(id)` in an argument, a trailing newline plus a second command, `send-next` and `manifest --write` on the real path, and `./` from another cwd. Nobody can forge a lookalike `*/st-autosend/run.py` for the read-only subcommands. That says nothing about commands that never name the lane (RG3-P1-1).
- **(c) send_day exemption: no gap.** In `batch_gate`, the exemption only changes send_day's own page and supply count. Exempt ids are also dropped from `today` (`send_day.py:329-330`), so they never reach the default st-autosend queue `send-day/<ET day>.json` (`run.py:80-82`). If someone points st-autosend at the pack with `--queue …-gmail-eclub-format/drafts.json`, `load_queue` sets `kind=first`. `evaluate()` then calls `P.gate_scores(queue)` (`run.py:156`), which runs `gate.score_queue` per message with the contact file's tier (`policy.py:763-779`). `check_message` denies on a missing row, a non-SEND verdict, or an MD level (`policy.py:749-758`), and the scorer failing to load denies everything. policy.py re-runs gate.py independently on every message. Non-security note: `supply.ready_first_touches` counts pack copies that send_day did not itself gate.

## Findings

### P1

#### [RG3-P1-1] One shell line arms and runs a live send past guard.ps1
- **Where:** `bin/loops/guard.ps1:81-83` (the lane-name and arm-variable regexes).
- **What:** both fences match the literal command string. `os/forge/st-autosend` has an 8.3 alias on disk (`dir /x`: `ST-AUT~1`), and the shell undoes quote splits before execution. Exit 0 rows: ARM1 `env S""T_AUTOSEND_ALLOW=1 python -I os/forge/ST-AUT~1/run.py send-next --live`; ARM2 `export S''T_AUTOSEND_ALLOW=1`; ARM3 `$env:('S'+'T_AUTOSEND_ALLOW')='1'; python -I os/forge/ST-AUT~1/run.py send-next --live`; S1 `sed -i … os/forge/ST-AUT~1/policy.py`; S3 `python os/forge/st-auto""send/run.py send-next`; S4 `printf '%s-pin: d SHIP\n' st-auto''send >> os/forge/audits/…-st-auto''send-regate9.md` (pin forge). The Write/Edit branch does hold against the 8.3 path (S5/S6 deny).
- **Why it matters:** a prompt-injected build loop can trigger real sends to real S&T contacts before Kenneth's supervised first run, against the 10-26 P1-1 condition that only Kenneth or the scheduled runner transmits. The pinned content gate still runs, with caps and pacing, so the sends are policy-clean. What fails is the human arm. Regate2 already accepted a two-step version (write a split-string script, then run it). This is the same class in one line with no file write, and it shows the guard is a tripwire, not a boundary. Context: a loop running as `lionelke` can already drive Kenneth's signed-in Chrome without this lane, so this capability is box-wide.
- **Fix:** XS, removes the one-liners: before the lane and arm regexes in the shell branch, match against a squashed copy as well. Pseudocode: `$sq = ($cmd -replace '[''"`\\$(){}+\s]', '').ToLowerInvariant()`, then deny if `$sq -match 'st-?_?auto-?_?send|st_?auto'`. Also deny any `~\d` token in a command whose hook cwd is inside the repo. Add ARM1-3 and S1-S4 to the probe as must-deny. The write-a-script residue remains.
  M, the boundary: run agent-loop.ps1 loops under a separate low-privilege local Windows user with no access to `%LOCALAPPDATA%\jarvis\st-autosend`, the signed-in Chrome profile, or write access to `os/forge` and `bin/loops`. That closes this and RG3-P2-1 together. Sandbox the loops, not the sender.
- **Effort:** XS stopgap / M real fix. Go-live blocker.

### P2

#### [RG3-P2-1] RG2-P2-1 is partly closed: the git and glob fences leak
- **Where:** `guard.ps1:84-113`.
- **What:** U4-U7 deny. So do the controls (quoted whole pathspec, `//`, `..`, upper case, missing `--`, missing cwd key, glob inside an audit filename). These exit 0:
  - Pathspec not resolved against cwd or `-C`: `cd bin && git checkout HEAD~40 -- loops`; cwd=bin `-- loops`; `git -C bin checkout … -- loops`.
  - Quoting and expansion: `b"in"/loops`, `bi''n/loops`, `$(echo bin)/loops`, `X=bin; … -- $X/loops`.
  - **V17, a bug in the build of my spec:** only the first `\s--\s` and its first `[;&|]` segment are checked, so `git checkout HEAD~40 -- README.md; git checkout HEAD~40 -- bin/loops` and the `&&` form pass.
  - Verbs the regex can't see: `git -c alias.r=restore r …`, `git archive HEAD~40 bin/loops | tar -x`, `git worktree add ../o HEAD~40` then `cp -r ../o/bin/loops/. bin/loops/`, `git diff … > p.diff` then `patch -p1`.
  - Globs: relative after `cd os/forge` (`st-*/policy.py`), and on the fenced directory name itself (`os/for?e/st-auto?end/policy.py`).
- **Why it matters:** restoring the 44844e18 guard is moot while RG3-P1-1 stands, but each route is also a direct write into a fenced directory.
- **Fix:** XS: fix V17 by checking every git invocation's pathspec, splitting the command on `;`, `&&`, `||`, `|` and newline first. Beyond that, stop extending the regex: string matching over a shell can't converge. The M fix in RG3-P1-1 closes this class.
- **Effort:** XS (V17) / M (class).

#### [RG3-P2-2] Pronoun-free self-claims: 5 new variants pass
- **Where:** `policy.py:473-486`.
- **What:** these pass `first_person_problems`: "…, having just interned at Citadel."; "…, after a summer interning at Citadel."; "Would you speak with a Citadel summer intern for fifteen minutes?"; "Quick note from a Jefferies alum: I'd like to hear…"; "I'd like to hear about the desk (interned at Citadel this summer)." The new regex catches "As a former Jefferies intern, …" and "…; I interned at Citadel."
- **Why it matters:** a false experience claim reaching a recruiter by auto-send is reputational damage that can't be undone. No real-queue hits (ANVIL: 0/746), and the drafter is an LLM.
- **Fix:** XS: allow up to 2 words between `having` and the verb (`,\s*having(?: \w+){0,2} (?:interned|…)`). Add `\bafter (?:a|the) \w+ (?:interning|trading)\b`, a bare `\b(?:summer|former) (?:intern|analyst|trader)s?\b` anywhere, `\balum(?:nus|na)?\b`, and a parenthetical containing `interned|worked|traded`. Add all 5 to the fixture as must-deny. The structural fix: an employer name next to intern/analyst/alum outside an allowlisted sentence goes manual.
- **Effort:** XS. Rides the next re-pin.

### P3

#### [RG3-P3-1] `send-next --live` doesn't require isolated mode
- **Where:** `run.py` preflight (no `sys.flags.isolated` check; `ST_AUTOSEND_ALLOW` is checked at `:227`).
- **What:** without `-I`, Python runs `usercustomize.py` from the user site (`%APPDATA%\Python\Python311\site-packages`, writable by any loop, absent today). Any arbitrary code there runs inside the live sender with the arm variable set.
- **Fix:** in the `--live` preflight, `if not sys.flags.isolated: b.append("live send must run under python -I")`. Make the scheduled-task command line use `-I`.
- **Effort:** XS.

#### [RG3-P3-2] `Session.stop()` doesn't verify that Chrome died before the deferred write-throughs
- **Where:** `transport.py:108-115`.
- **What:** a nonzero `taskkill` exit is ignored. `proc.kill()` runs only on an exception. If taskkill fails, the write-through runs with Chrome still alive, which is the RG2-P2-2 window.
- **Fix:** after `taskkill`, `self.proc.wait(timeout=10)`. On timeout or a nonzero exit, `self.proc.kill(); self.proc.wait(10)`.
- **Effort:** XS.

## Not checked

Live Gmail behaviour, the mutation pass, SEND.html / SEND-GMAIL.html, the settings.json half (interactive and Hermes sessions), and whether Kenneth's Chrome profile is currently signed in (that decides whether RG3-P1-1 is exploitable today). No P1 escalation went through `Send-AgentEscalate`: it posts externally, and ANVIL's brief forbids network use, so the caller relays it.

## Ledger lines (Kenneth pastes into `areas/learning/security-ledger.md`)

```
- 2026-10-27 | jarvis (st-autosend) | write-through child ran while signed-in Chrome was up (RG2-P2-2) | fixed | deferred to finally after s.stop(); test asserts no live proc.
- 2026-10-27 | jarvis (st-autosend) | read-only run.py allowance forgeable by lookalike path (U10) | fixed | anchored to $PSScriptRoot repo + cwd; 13/13 probe.
- 2026-10-27 | jarvis (st-autosend 177bd151) | loop arms + live-sends in one shell line via 8.3 alias ST-AUT~1 + quote-split env name (RG3-P1-1) | open | squash-normalize stopgap; loops under separate Windows principal is the boundary.
- 2026-10-27 | jarvis (st-autosend 177bd151) | git/glob fences leak: cwd-relative pathspec, quotes, second command (V17), alias/archive/worktree/patch, glob on dir name (RG3-P2-1) | open | fix V17; stop extending regex.
- 2026-10-27 | jarvis (st-autosend 177bd151) | pronoun-free self-claim variants pass ("having just interned", "a Citadel summer intern", "alum") (RG3-P2-2) | open | extend fixture; employer+role structural rule.
```

## For Vision (knowledge-gap topics)

- Why command-string denylists can't fence a shell (quote removal, expansion, 8.3 short names, aliases, multi-command lines), and what an OS-principal sandbox for agent loops on Windows looks like (separate local user, ACLs, no access to a signed-in browser profile)  [ultron jarvis 2026-10-27 P1]

## Next pass

1. Re-pin after the RG3-P1-1 stopgap, V17 and RG3-P2-2 land as one batch: re-run `guard_probe_ultron3.py` and `probe_r3_arm_claims.py` from scratchpad e8997397 as must-deny rows.
2. Scope the loop-principal sandbox (M) before any unattended arm of this lane or the Auctus scheduled task. It is the only control that closes RG3-P1-1 and RG3-P2-1.
