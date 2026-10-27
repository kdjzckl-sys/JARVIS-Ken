---
agent: ultron
mode: audit
surface: jarvis
date: 2026-10-27
scope: Second re-gate of os/forge/st-autosend/ at digest c24d7eea, limited to "Next pass" item 1 of os/forge/audits/2026-10-26-st-autosend-regate.md (R-P1-1, R-P1-2, R-P2-1..3, tests, manifest).
verdict: SHIP. Pin granted on c24d7eea20d2acab4bc7daf3efc732d8c0689f806fba9a1c75304101c8085663.
p0_count: 0
p1_count: 0
p2_count: 3
p3_count: 1
transcribed_by: ANVIL, 2026-10-27. Ultron wrote no files and asked whoever holds the pen to append the pin line. The text below is ultron's returned report, unchanged in substance.
---

st-autosend-pin: c24d7eea20d2acab4bc7daf3efc732d8c0689f806fba9a1c75304101c8085663 SHIP

# S&T Gmail auto-send: second re-gate, 2026-10-27

**Verdict: SHIP.** Every criterion the 10-26 "Next pass" set for this pin passes. The new bypasses below are real, but each one needs the loop to deliberately avoid naming the file it's fencing out (globs, a directory pathspec, split strings). That's the residue class ultron already said only an OS-principal boundary can close. They are P2 and ride the next re-pin.

**The pin does not mean go-live.** Still open, and each blocks a live send: P1-5 morning-brief reader not wired; the `.claude/settings.json` deny lines; P1-2(3) `send_day.py`/SEND.html marking AUTO items; then one supervised `--headed` run with Kenneth watching.

## What ran (read-only: nothing sent, no Chrome, no arm variable)

- `run.py manifest`: `c24d7eea…5663` = MANIFEST.json, 18 pinned files including `writethrough.py`.
- `test_st_autosend.py`: 91 tests OK (67 s).
- Guard probe (`guard_probe3.py`, session scratchpad 460b7348): ANVIL's 28 cases are correct 28/28. All 10-26 bypass rows A–I and L–T deny, and the 6 must-allow cases allow. Normalization holds against `..`, upper case, 8.3 short names (`ST-AUT~1`) and a 2.2 MB payload.
- Claim probe (`claim_probe3.py`): the 7 real + 9 synthetic R-P1-2 sentences all deny, and the 8 must-pass lines pass.
- Real-queue scan (`queue_tail_scan.py`): send-day 10-23/26/27, 24 unique bodies, 237 sentences. Zero sentences about Kenneth pass the first-person gate.

## Closed since 10-26

- **R-P1-1:** `guard.ps1:69-72` denies any shell mention of the lane unless the whole command is a read-only subcommand, plus `ST_AUTO|autosend-pin|confirmed-claims|guard.ps1`. Lines 85-100 cover all four edit tools with GetFullPath, lower-casing and a content scan. `agent-loop.ps1:101` sets the matcher to all six tools.
- **R-P1-2:** `policy.py:421-502` uses whole-sentence SAFE templates, which count only with exactly one first-person token. Frame-stripping catches leftover pronouns. A confirmed claim counts only on whole-sentence equality, which also closes R-P3-1.
- **R-P2-1:** `record_send` runs as a subprocess (`run.py:180-189`) with `ST_AUTOSEND_ALLOW` stripped, and `writethrough.py:42` refuses if the variable is set. Residual: RG2-P2-2.
- **R-P2-2:** mailbox-level problems write a run-level PAUSE row (`run.py:446-450`), and `pacing_blockers` reads it (`:278-280`).
- **R-P2-3:** the control comes from the channel. `sent_recipients()` reads the newest Sent `[email]` attributes, and an empty list refuses (`transport.py:181-208`). The live DOM read is unproven until the supervised run, and no test exercises the empty-list refuse (the fake session stubs it).

## Findings

**[RG2-P2-1] Shell routes that never name the fenced file still pass guard.ps1.** 7 probe cases returned exit 0, including `git checkout HEAD~40 -- bin/loops` (44844e18's guard has none of the R-P1-1 fences, so this restores the bypassable guard), `git restore --source=HEAD~40 os/forge`, `sed -i … os/forge/st-*/policy.py`, `printf 'st-auto%s-pin…' send >> …/2026-10-26-st-auto*.md`, and a Write of a split-string script then running it (the accepted residue). Fix (XS): in the shell branch, deny tree-writing git (`checkout|switch|restore|reset|stash|apply|am|cherry-pick|revert|merge|rebase|pull`) unless an explicit pathspec misses `bin/loops`, `os/forge` and `os/career/outreach`. Treat `.`, `:/` and a bare ref as a hit. Also deny `[*?[]` glob characters in any shell token starting with `os/forge/`, `os/career/outreach/` or `bin/loops/`, and add the U4–U7 rows to the probe as must-deny. The real boundary is still a separate Windows principal.

**[RG2-P2-2] Unpinned OUTCRY code still runs while signed-in Chrome is live.** On reconcile, `record_send` (`run.py:495`) runs before `ever_heard_from` and `s.send`; on the main path (`:534`) it runs before `s.stop()`. Chrome's `--remote-debugging-port=0` writes the port to `DevToolsActivePort` in a profile dir `lionelke` can read, so an edited `snapshot.py` child could attach to the signed-in Gmail session. Fix (XS): defer every `record_send` until after `s.stop()` in the `finally`. On reconcile, append the SENT/UNCONFIRMED rows inside the session and run the write-throughs after it closes. Add a test that `record_send` is never called while `FakeSession.proc` is alive.

**[RG2-P2-3] Pronoun-free self-claims inside an allowed sentence pass both claim layers.** 9 synthetic sentences pass, e.g. "…, having interned on a rates desk at Citadel this summer.", "As a sophomore who interned on a rates desk at Citadel, I'd like to hear…", "Would you be open to a call with a former Jefferies intern?", "Hall Street Fund co-VP here, and I'd like to hear…", "Fresh off a summer internship at Jefferies." None appears in the 237 real sentences, but the drafter is an LLM. Fix (XS), unanchored: deny `,\s*having (?:interned|worked|traded|built|run|ran|founded|covered|led)\b`; `\b(?:a|another) (?:former|fellow|current|summer) (?:intern|analyst|trader|associate)\b`; `\bas an? \w+ who\b`; `\b(?:co-?vp|vp|president|founder|captain) here\b`; and a sentence that starts with `(?:fresh off|last summer|this summer)`. No false positives on the 16 real lexicon hits. The 9 sentences go into the fixture as must-deny.

**[RG2-P3-1] A compound scheduling sentence fails closed.** "I'm free Monday, Wednesday, or Friday, and I'm happy to work around your schedule." has two first-person tokens. The real queue splits these, so nothing is lost today.

All three P2 fixes change the digest. Land them in one batch and re-pin once.

## Not checked

Live Gmail (the `#sent` `[email]` read, `in:sent to:` semantics, the `view=cm` dialog), the mutation pass, SEND.html behaviour, and Hermes/interactive sessions (the settings.json half).

## Ledger lines (Kenneth pastes into `areas/learning/security-ledger.md`)

```
- 2026-10-27 | jarvis (st-autosend) | pin forgeable via shell >>/Set-Content/python -c (R-P1-1) | fixed | lane-mention deny + read-only allowlist + GetFullPath + content scan; 28/28 probe.
- 2026-10-27 | jarvis (st-autosend) | experience-claim verb denylist (R-P1-2) | fixed | whole-sentence templates + frame strip; 16/16 fixture deny, 0/237 real queue escapes.
- 2026-10-27 | jarvis (st-autosend) | run-level holds per contact; sent-control 0 addresses (R-P2-2/3) | fixed | PAUSE rows; channel-derived control.
- 2026-10-27 | jarvis (st-autosend c24d7eea) | guard bypass without naming the file: git checkout/restore of an older guard, globs (RG2-P2-1) | open | deny tree-writing git on fenced dirs + glob tokens; OS principal is the boundary.
- 2026-10-27 | jarvis (st-autosend c24d7eea) | write-through child runs while signed-in Chrome is up; DevToolsActivePort readable (RG2-P2-2) | open | defer record_send until after s.stop().
- 2026-10-27 | jarvis (st-autosend c24d7eea) | mid-sentence pronoun-free self-claims pass ("having interned", "a former X intern") (RG2-P2-3) | open | extend PRONOUNLESS_CLAIM unanchored; 0 real-queue hits.
```
