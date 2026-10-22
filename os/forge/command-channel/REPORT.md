# Command channel, Phase A: build report

**Build:** stark, 2026-10-21. **Written by:** ANVIL from stark's hand-back (the harness blocks subagent report files). Hashes re-checked by ANVIL.
**State:** STAGED.
- jarvis-voice is unmodified; apply.py has only been dry-run.
- Nothing is scheduled; install_brief_task.py has only been dry-run.
- Nothing sent, posted, opened Chrome, or touched the network.
- Real-repo runs used a scratchpad state dir.

**Tests:** `python -I -B -m unittest discover -s tests` gives 128 OK. **Mutation:** `python -I -B tests/mutants.py` gives 41/41 killed. M06 first survived: the empty-allowlist refusal was masked by the membership refusal. It is fixed by asserting the "is empty" message.

## Pins
| File | sha256 |
|---|---|
| MANIFEST.sha256 | bc6b24cf310875e2cb250ae7f51e850e0f7977b646167a111c04e9f8366b3898 |
| apply.py (not in manifest) | 6cb3fd520f67faf2df8fe207f85226d8dbddfdea4107d950de8c26c1575a5674 |
| cc.py | 526718608fdd62b4397722a0d1f1fc3b8b076bb4b1e3af888c23d941cad0c76f |
| install_brief_task.py | 262274744c1ac7514b8a72bcc5bce6587d4b1aa195a75d54305deee73d33d5a5 |
| config/ping_policy.json | b61bc47491ebf83d78e9a4fe051b4bfa4fc2ef8499d06886b722aa05abd0ba1d |
| patches/agent_bus.py.hunks | ed879714f8caceec9c541199b51d99fc02dee706e31264a2203dbd943eb7b469 |
| src/command_channel/approvals.py | 6d5a03a19abe3d748c64212ee6e08c006bf992aa3b5874fb87c726aba90004a5 |
| src/command_channel/brief.py | 8b0fd7a9b6d8190576d6ea351912424aa667faadc441ee0a115e677b8b020089 |
| src/command_channel/cli.py | 16d4cd92fb57bbb9b5799dbee9b74dd356bd6b033598d3d36433ec4968c95879 |
| src/command_channel/common.py | 784ac64e6ddccc752d517ea0f28661f6ed76024b5af4f88f96708952bd875758 |
| src/command_channel/importers.py | 66c6d4de91961be353b41bfefd802ca57d36663e7ea7e4b285a2a156e04daa2c |
| src/command_channel/lanes.py | 697a56ec968c8e44082c97215416bc9297af76808fcf1d8b1e8dff3e02f1ebe3 |
| src/command_channel/ledger.py | 24b82044d1f72b3ad055ddc2b6a8e5b27f46edd79158bb3644f3498e3a3f2ef7 |
| src/command_channel/ping.py (installed as jarvis_voice/cc_ping.py) | e4d3b142be80cb6efcdaad40ccc394c0a5b0022f99ce8510b3396013677a8ac4 |
| tests/mutants.py | 90c6ff36739709581cebe61c2f2f9323aa497fcabcfade734f98bb1e6685d0bd |

## What was built
- **A1 approvals.**
  - The hash is sha256 of the canonical envelope `{"v":1,lane,action_type,payload}`, so the verb and the lane are covered too.
  - Schemas are closed per channel. Email/Teams/LinkedIn fields are strict, and LinkedIn URLs are restricted to https www.linkedin.com /in/ /company/ /posts/ /feed/update/.
  - Adaptive Card 1.5 puts payload text only in TextRun; action data is exactly {id, sha256, decision}. A field over 4,000 rendered characters disables Approve.
  - Invisible, bidi, tag and default-ignorable characters render as `<U+XXXX>` (kept in the bytes). The render is injective.
  - decide() refuses, and logs the reason, on: an unknown decision or surface; a refused or mismatched tenant; an empty or non-matching allowlist; a hash mismatch; expiry; already decided (O_EXCL marker); a killed lane; or an unrenderable approve.
  - Edit stages a NEW item.
  - claim() re-verifies everything, re-runs lanes.check(), takes an O_EXCL claim marker, and durably writes `executing` before returning.
  - execute() writes CLICKING before the side effect, and a raise ends as UNCONFIRMED, never retried.
- **A2 ledger.** `<state>/ledger/actions.jsonl`, hash-chained, fsynced under an OS file lock, fields validated, and `verify` reports the first break.
  - Importers are read-only and idempotent. FOUND and imported: `bin/outbound/audit.jsonl` (24 transport records: 7 CLICKING, 7 SENT, 10 SEND_FAILED).
  - Deliberately not imported, as duplicates or non-sends: runtime/autosend/*.sent.json, areas/network/learning/outcomes.jsonl, outbox receipts.
  - NOT FOUND: the S&T Outlook backup auto-send log (the lane was never built), a LinkedIn send log, a hermes-mail send log.
- **A3 lanes.** Kill-switch file per lane; unreadable state counts as killed.
  - Every lane is OFF until `cc.py lane enable <lane> --audit <file under os/forge/audits/ or the ultron wiki raw>`.
  - Caps are counted from the verified ledger on the ET day. Auto-reply is 10/day combined. LinkedIn is ≤5/day for 30 days and ≤ `manual_baseline_per_day`, which needs a `baseline_source`; a missing baseline refuses.
  - trip() drops the switch, writes KILL_TRIP, and queues a PING.
  - Clearing linkedin-exec needs a `decisions/YYYY-MM-DD-*.md` dated after the trip that mentions LinkedIn. Clearing auto-reply needs Kenneth's confirmation plus a reason.
- **A4 ping.**
  - Rules: P0, tape (default, unratified), calendar <24h, priority contact, kill trips (always), quiet hours 23-07 ET, an evaluator error PINGs, and a flood cap of 6/h (kill trips exempt).
  - Outbox lives in the state dir.
  - The bus hook is a staged hunk at the end of `_handle_escalate`, installed with apply.py.
- **A5 brief.** Class C (a test asserts no socket). Sections: NEEDS KENNETH, send lanes (read live from gate.config.json / KILLSWITCH / audit.jsonl / runtime/autosend / lanes.status()), SENT AS YOU, five OS recaps, markets, calendar, loops, KPIs.
  - Every section carries its sources and mtimes. STALE past 26h (weekly rollups past 8 days); MISSING where there's no source.
  - The real-repo build: 111 lines, 12 sections. KPI is STALE (performance.jsonl 08-17) and Calendar is MISSING.
  - install_brief_task.py (06:15 ET) refuses without `--install`.
- **CLI** `cc.py`: stage, card, list, ledger, lane, ping, brief. **There is no decide or claim subcommand, on purpose.**

## Brief sources NOT FOUND (rendered "no source")
Machine-readable SPX/VIX/10y, a local calendar artifact, the email-in count, LinkedIn KPIs, and IG reach.

## Open questions for ultron (stark)
1. decide() trusts the surface-asserted approver_id. The real boundary is the Teams JWT. Should decide() demand a surface-signed proof? Relates to ultron's SHU ruling: approvals on SHU need `approve <hash8> <totp>`.
2. The TTY check in `lane clear` is a speed bump, not authentication.
3. Same-user writes to the state dir can rewrite the whole chain. Should the chain head be anchored off-box or in the daily brief?
4. Teams TextRun rendering and `isEnabled:false` on mobile are unverified live.
5. Homoglyphs and combining marks (Mn) are not escaped in body text.
6. decisions.jsonl/history.jsonl are appended without a lock.
7. Any agent can bus a P0 that pages Kenneth; the only limit is the flood cap. Should P0 be restricted by sender?
8. `as_identity` is not checked against the signed-in account at claim; Phase B executors must check it.
9. The send_cdp audit is done now (os/forge/audits/2026-10-21-send-cdp.md). linkedin-exec stays OFF.

## Left for Phase B
Teams invoke/proactive send, the cockpit queue, the executors, tape ratification, `<state>/config.json` (tenant, approvers), `<state>/lanes/config.json` (baseline + source), and pushing the brief to Teams.

## Fix pass (2026-10-21, stark, finish-only run)

Spec: `os/forge/audits/2026-10-21-command-channel-phase-a.md`. The first fix-pass run died on the 600 s stream watchdog (C: full). Its source edits were already auto-committed. This run diffed `src/` against every finding, finished the tests, the mutants and the staged artifacts, and re-froze. This section is written incrementally. **Status: DONE.**
- Tests: 246 OK.
- Mutants: 134/134 killed. One more, M20, is equivalent and retired with its reason.
- Re-frozen; MANIFEST.sha256 = `538f3dc879ae03d9ba5dc8559bc72ed986685ce9cd391d063a67b9e9b6399cfe`.
- Still STAGED. Nothing installed, scheduled, enabled or sent. No lane has a `cc-enable` line.

### Checklist: code vs the audit (state at the start of this run)
| Item | Code | Tests at start | This run |
|---|---|---|---|
| P1-1 step-up on approve/edit/SHU, evidence HMAC, step bound to item, claim re-verifies | DONE (`stepup.py`, `approvals.decide/_verify_evidence`) | DONE (TestStepUp, TestForgery) | mutants added |
| P1-1 shared single-use counter with teams `TotpGate` (same seed env, same state file + keys) | DONE (`stepup.py`) | none against the real TotpGate | cross-compat tests added |
| P1-1 guard deny on state dir + seed | NOT DONE (guard / `.claude/` are out of bounds) | n/a | staged proposal file |
| P1-2 private `_claim`, check + CLICKING under the lane-group lock | DONE | DONE (threads at cap-1) | mutants updated |
| P1-3 SENT AS YOU since last brief, uncapped, one line per action, UNCONFIRMED?, stuck executing; catch-up schedule | DONE (`brief.py`, installer `StartWhenAvailable`) | MISSING | tests added |
| P2-1 kill from ledger KILL_TRIP/KILL_CLEAR, clear needs step-up evidence | DONE | DONE | mutants added |
| P2-2 off-box anchor, verify vs anchors, brief prints head/lines | DONE | DONE (TestAnchor) | mutants added |
| P2-3 `cc-enable` line + manifest binding | DONE | DONE | mutants added |
| P2-4 Gate 1 trip/clear both channels | DONE | DONE | mutant added |
| P2-5 measured baseline, board-run + ratified validation, CAP_RAISE | DONE | DONE | mutants added |
| P2-6 ping breakthrough only ultron P0 + kill trip, bus-id + (from, surface) dedupe, 2/h per sender | DONE (`ping.py`, policy) | 2 STALE tests failing, no new ones | tests fixed and added |
| P2-7 SHU: skeleton brief card, pointer approval card, no ping headline | DONE | approvals only | brief + ping tests added |
| P3-1 escape Me + Mn runs > 2, mixed-script warning | DONE | DONE | mutants added |
| P3-2 locked appends (decisions, history, batch) | DONE | none | test added |
| P3-3 reject caller ts_utc > 5 min off unless importer | DONE | MISSING | test added |
| P3-4 ping state dir refuses inside the repo | DONE | MISSING | test added |
| P3-5 PARTIAL / NO RECAP labels, markdown images and links inert | DONE | MISSING | tests added |
| P3-6 decided-marker card, apply docstring, self-reported label, dot segments, identity allowlist | DONE | DONE | - |
| Five-OS auto-reply context + taint rule as data | DONE (`autoreply_context.py`) | MISSING | tests added |

### Tests (this run)
- **Start:** 186 tests, 2 failures. Both were in `test_ping`, and both were stale tests asserting pre-P2-6 semantics, so the code was right and the tests were wrong:
  - `test_quiet_hours_demote_everything_but_p0_and_kill` expected any sender's P0 to page at 02:30 ET. Under P2-6 only `ultron` P0s (`p0-security`) and kill trips break quiet hours. It is rewritten to assert both halves: ultron pages, chairman batches as `quiet-hours(p0-escalation)`, and step-up lockouts always page.
  - `test_rate_cap_demotes_flood` sent 8 P0s from one sender and expected 6 pings. The 2/h per-sender cap now bites at 2. It is rewritten with 8 distinct senders, so the global 6/h cap is what's under test. The per-sender cap got its own test.
- **Added:** 57 tests.
  - `test_ping`: per-sender cap, (from, surface) 24h dedupe that demotes and never drops, bus-id once-ever, a replayed old escalation batched, kill trips never capped, locked batch appends (4 threads × 10 lines, nothing torn), the ping state dir refusing the repo (P3-4), and `teams_text` restricted carrying no headline, with a forged `from`/severity normalized.
  - `test_importers_brief`, P1-3: 15 actions shown as 15 lines with full 640-char text; a missed brief (30h gap) still shows all 10 sends; the window is never shorter than 24h; 7 days with no previous brief; CLICKING-only flagged `UNCONFIRMED?`; stuck `executing` over 15 min listed and under 15 min not; KILL_TRIP rows on both Gate 1 lanes; the ledger head/lines line.
  - `test_importers_brief`, P2-7: an SHU or missing tenant gets a skeleton card with no recipient, text, flag, question or recap text; an owned tenant gets text clipped at 200 with a pointer.
  - `test_importers_brief`, P3-5: NO RECAP, PARTIAL, and markdown images and links made inert.
  - `test_ledger`: backdating refused unless an importer (P3-3); KILL_CLEAR and CAP_RAISE notes must carry evidence; locked appends whole (P3-2).
  - `test_autoreply_context` (new, 15): only the assembler builds a NarrowContext; busy rows are slots only (title, attendees and location refused); the 10-business-day horizon; the fence nonce plus a marker-injection refusal; the classifier sees only the fenced inbound; taint; the gate only moves toward DRAFT; every egress rule fires individually; NFKC/casefold name match; the verdict module imports neither approvals nor ledger.
  - `test_stepup` (new, 16): spend-once, skew, no-seed, corrupt state, unknown keys, 8-thread single winner, evidence binding. **Plus 6 tests against the real `teams-front-door/src/teams_channel.py` TotpGate**, imported read-only under a private package name: the same constants, seed env and default path; the same seed decode, HOTP and ET day across both DST edges; a code that unlocked Teams can't approve; a code spent on an approval can't unlock Teams; the Locked tally is shared (10 stepup refusals hard-lock TotpGate); each side reads the other's state file.
- **End:** `(cd os/forge/command-channel && JARVIS_CC_STATE="$(mktemp -d)" timeout 240 python -I -B -m unittest discover -s tests)` gives **243 tests, OK** (53 s). Then +3 tests so specific mutants have a deterministic killer: item attribution vs marker (M46), brief build anchors (M76), route waits on the outbox lock (M100). The stepup and `append_line_locked` concurrency tests were made deterministic by widening the race window with a patched slow read/write (M55, M110). That gives 246 OK.

### Staged, not applied
- `proposals/guard-deny.txt` holds the P1-1 step 3 proposal: a `bin/loops/guard.ps1` hunk plus `.claude/settings.json` deny entries for the command-channel state dir, the Teams step-up dir (the counter), `JARVIS_TEAMS_TOTP_SEED`, in-process `command_channel` imports, and the anchors.
  - It deliberately does NOT deny the env name `JARVIS_CC_STATE`, because the forge test command sets it to a temp dir.
  - It includes the seed-location ask: no User-scope env var; DPAPI blob per process; rotate after.
  - It ends with the ceiling: string rules are speed bumps, and the real fix is principal separation.
  - Nothing in `.claude/` or `bin/loops/` was edited.

### Mutants (chunks of 18-23 at 9-12 jobs, each chunk time-boxed to 240 s)
- `tests/mutants.py` was rewritten:
  - The 41 originals are kept. Seven had stale FIND text after the P1/P2 edits (M05, M06, M07, M22, M31, M37, M39) and are re-pointed. M06's FIND now matched twice, so it was narrowed.
  - **94 new mutants** (M42-M140), one per new check.
  - New flags: `--check`, `--ids/--slice`, `--jobs`, `--no-baseline`/`--baseline-only`. Results are flushed per line.
  - **TIMEOUT is no longer counted as killed.**
- `--check`: 135/135 FINDs apply exactly once. Baseline against a copy: PASS (55 s).
- M01-M59 (58 run): 57 killed, 1 survived. **M20 SURVIVED, and it is an equivalent mutant now.**
  - P2-1 made `is_killed()` read the ledger, so a broken chain already returns killed before `_check()` reaches its own `if not v.ok`. That refusal is unreachable: it is kept as defense in depth and retired from the score with this reason recorded.
  - It now sits in `EQUIVALENT` in `mutants.py`: skipped by default, runnable with `--include-equivalent`.
- M60-M140, in four chunks: 18/18, 18/18, 18/18, 23/23 killed. 0 survived, 0 timeouts, 0 broken.
- **Final score: 134/134 non-equivalent mutants killed (135 defined; M20 equivalent).**
  - Per-mutant suite time was 68-130 s under 9-12 parallel jobs.
  - A few kills came from a test *error* rather than an assertion: M75 and M76 (anchor file missing, then KeyError), and M79 (`reasons[0]` on an allowed check). In each case the asserting test would also fail on the wrong state, so these are real kills, not crash noise.

### Re-freeze
`python -I -B os/forge/command-channel/apply.py --freeze` was run from the repo root and wrote 15 entries. `sha256sum -c MANIFEST.sha256`: all OK.

| File | sha256 |
|---|---|
| **MANIFEST.sha256** (the hash the next audit pins) | **538f3dc879ae03d9ba5dc8559bc72ed986685ce9cd391d063a67b9e9b6399cfe** |
| src/command_channel/approvals.py | 4498255fedd53a3f0ffa5eed1f63dd2c1c67ba424119714e973b6907e7cb81b1 |
| src/command_channel/lanes.py | c65dbcd5defac2c9e124fa39554f863f0a11aa2d5d05a5afa59dacaf52dcbcf9 |
| src/command_channel/ledger.py | ab20ac606e6211c65b189904896371b3d93a45a76566a410faa9b9abcc26461b |
| src/command_channel/ping.py (installs as jarvis_voice/cc_ping.py) | 1bd9fd3e8ef70be811294777ce3ffe6ed2ada9c00ef0545edffd74ee4a015310 |
| src/command_channel/brief.py | eee2a73197e92e47d085a6e6ce392e8386a432104b97ef3940b36073e1e7c36b |
| src/command_channel/stepup.py | 0c34298684c97d14cca0cfda95d34768b548ce39a3959fa11c5b358886e1d98b |
| src/command_channel/autoreply_context.py | 5cf03e41cf31e4cc7fb3e6ff989fd08b5b97814cde946169bf089fcf9a3c5cad |
| src/command_channel/common.py | 49a37918f00a23fd8eca897e05f0b6c181bf7c02d5d7916b6b3f4a5b0434de43 |
| src/command_channel/cli.py | 99c5c95ee8fc60f39c8560990992222a9340bb83b7e972b8fd11dc0195110144 |
| src/command_channel/importers.py | 66c6d4de91961be353b41bfefd802ca57d36663e7ea7e4b285a2a156e04daa2c |
| src/command_channel/__init__.py | 7ffe6d510f9f043e73b537314421b1023dab41ce6cb353c7cbec0722e17b2f15 |
| config/ping_policy.json | 0ceea4eedac7096c8207720a79f7969f16e6fde515c2c77e659e7b06802ee244 |
| patches/agent_bus.py.hunks (unchanged) | ed879714f8caceec9c541199b51d99fc02dee706e31264a2203dbd943eb7b469 |
| cc.py (unchanged) | 526718608fdd62b4397722a0d1f1fc3b8b076bb4b1e3af888c23d941cad0c76f |
| install_brief_task.py | 50df6ad07fd0f6618d763d6cd1b9986c41f139cd0a5d2c108553eef56bf02806 |
| apply.py (not in manifest) | cbb1e488fa0e417b8b7b98b39e5904e131806aff18b30b8fb8143b55a1aefb9d |
| tests/mutants.py (not in manifest) | e07502ce307d317d88551a3da8cf909ebc670983214de0649cd80ce6312ec088 |
| proposals/guard-deny.txt (not in manifest) | b7ae1df0f49b38e749fadc4593d5b8a42cf806c28db0ec5df08d8e4b69167804 |

The old Pins table at the top of this file is the pre-fix build (`bc6b24cf`) and is kept as history. Every pinned src file except importers.py has changed since then. That is expected: any lane enabled against `bc6b24cf` would now refuse at check(), which is P2-3 working.

### Not done, and why (for ANVIL / ultron)
1. **Guard deny (P1-1 step 3):** staged only, in `proposals/guard-deny.txt`. Applying it touches `.claude/` and `bin/loops/guard.ps1`, which this run may not edit.
2. **Seed location (P1-1 step 2):** a decision for Kenneth. The proposal file gives the ask: no User-scope env var, a per-process DPAPI blob, then rotate.
3. **Teams side of the shared counter.** The data format and semantics are proven compatible by 6 live tests against the real `TotpGate`. One gap is on the Teams side and can't be closed from here: `TotpGate` holds only a `threading.Lock` and writes a fixed `<state>.tmp`. `stepup.py` takes an OS file lock on `<state>.lock` and uses unique temp names.
   - So a Teams unlock and an approval spend landing in the same few milliseconds, in two processes, could both read the same `last_counter`. One code could then open the window AND approve.
   - The fix is about 6 lines in `teams_channel.TotpGate.check`: take the same `<state>.lock` file lock around load/save, and use mkstemp for the temp file.
   - teams-front-door is pinned SHIP, so this needs its own small diff plus an ultron re-gate. It is a precondition before any surface calls `decide()`.
4. **Two codes per SHU approval.** `TotpGate` treats a message that doesn't start with 6 digits as `no_code` (Locked) while the window is closed. So `approve <hash16> <code>` only works inside an unlocked window, and the window's own code is already spent.
   - Flow: unlock with code A, wait for the next 30 s step, then approve with code B.
   - The Phase B Teams wiring has to say this in the reply text. Otherwise Kenneth burns Locked counts.
5. **Principal separation (P1-1 M fix)** is not started. Ultron: before day 30 or any cap raise.
6. **Phase B preconditions 10-13** are untouched by design: the live TextRun screenshot fixture, the executor identity assert plus editor-bytes check, the adversarial corpus, and the ultron re-gate on `538f3dc8…` that carries the `cc-enable` lines.
7. **apply.py `--apply` of the bus hunk**: not run. P2-6 has landed, so per ultron it is now SHIP-WITH-FIXES-satisfied, pending the re-gate.

### For Vision (one line)
- Cross-process vs in-process locking on a shared state file. A `threading.Lock` serializes threads, not processes, and a fixed temp name collides across writers. `msvcrt.locking` / `fcntl.flock` plus unique temp + `os.replace` is the pattern. TotpGate vs stepup is the live example.
