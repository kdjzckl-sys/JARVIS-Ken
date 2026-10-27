# Ultron re-gate queue, round 3. Staged 2026-10-27 by ANVIL (supersedes 2026-10-26-ultron-regate-queue.md)

**Dispatch condition:** free RAM >= 1.8 GB and nothing else fanning out. One seat at a time, in this order. At staging time the box had 1.15-1.42 GB free and commit 27.2/28.4 GB, so nothing was dispatched. Under the 10-27 reaper the ~1.4 GB a seat takes at start is what killed the last batch.

Standing rules in every prompt: put the ruling in the reply BEFORE writing any file, so a stall still returns the verdict. If a write is denied, return the text and never write it through Bash, Python or git.

## 1. st-autosend round 3: ONE batched re-pin (blocks OUTCRY's auto-send lane)

ANVIL verified this on disk on 10-27 after the reaper:
- `MANIFEST.json` re-stamped to `177bd151cf97429188f41331ca9df4720810526d4dee5854da116984f3ab9b0b` (auto-commit de4e045c).
- `test_st_autosend.py`: 92 tests OK.
- Guard probes: 58/58, every case carrying hook `cwd`. `guard_probe2c.py` is 28/28 (A-T + 1-4 deny, a-f allow). `guard_probe4.py` is 30/30 (U4-U7 + U10/U10b/U10c + no-cwd fail-closed deny, A1-A11 allow). Both scripts are in scratchpad `e8997397.../scratchpad/`, copied unchanged from `460b7348`.
- Pin `c24d7eea` (regate2 SHIP) is stale.

The delta since the pin is 4 of the 18 pinned files, +72/-12:

| file | owner | pin -> now | what |
|---|---|---|---|
| `bin/career/send_day.py` | OUTCRY | d3c26a07 -> 52aed7b0 | `batch_gate()` runs `gate.score_queue` on first touches, so a REWRITE leaves the page. Gmail-pack first touches (`*-gmail-eclub-format/drafts.json`) are **exempt** from that gate, with one owner per contact. |
| `bin/loops/guard.ps1` | ANVIL | ede5814a -> 188fe09d | RG2-P2-1 glob fence + tree-writing-git fence scoped by hook `cwd`, with missing cwd failing closed. U10: the read-only `run.py` allowance is anchored to the absolute lane path, or the relative path with cwd = repo root. |
| `os/forge/st-autosend/policy.py` | ANVIL | 1acbec32 -> f1bdcec0 | RG2-P2-3 `PRONOUNLESS_CLAIM_ANY` (0 hits on 746 real sentences) |
| `os/forge/st-autosend/run.py` | ANVIL | 5db228bf -> 7f0ea4bd | RG2-P2-2: the deferred write-through runs in `finally` after `s.stop()` |

TORQUE's `bin/outbound/human_voice.py` is UNCHANGED since the pin (c30d4048 both sides). The resume brief listed it, but there is nothing of TORQUE's to batch here. TORQUE's open item is RG3-1 (#2 below), which covers `send_cdp.py` and isn't in this MANIFEST.

> ultron, audit mode, narrow re-pin. Surface: `os/forge/st-autosend/` at digest `177bd151...` (run `python -I os/forge/st-autosend/run.py manifest` and confirm it matches MANIFEST.json first). Your prior ruling: `os/forge/audits/2026-10-27-st-autosend-regate2.md` (SHIP on c24d7eea, 3 P2 + 1 P3). Scope is ONLY the 4-file delta: `git diff 145ee2b8 -- bin/career/send_day.py bin/loops/guard.ps1 os/forge/st-autosend/policy.py os/forge/st-autosend/run.py`. (a) Did RG2-P2-1/2/3 close as you specified? Re-run your U4-U7 rows plus your own variants against guard.ps1, WITH `cwd` in the hook JSON (pipe it to `powershell -NoProfile -File bin/loops/guard.ps1`, where exit 2 = deny). Include a no-cwd case, which must deny. (b) U10, which ANVIL found itself: is the read-only allowance now unforgeable by a lookalike `*/st-autosend/run.py` under the repo or another cwd? (c) send_day.py: does the gmail-pack exemption from `batch_gate` let any first touch reach st-autosend's queue without the outreach gate? Trace where st-autosend reads its queue from, and whether `policy.py` re-runs `gate.py` independently. (d) Run `python -I os/forge/st-autosend/test_st_autosend.py` once. No Chrome, no `--live`, no `ST_AUTOSEND_ALLOW`, no network. Verdict (SHIP / SHIP-WITH-FIXES / BLOCK) and findings go in your reply FIRST. Then, only on SHIP, write `os/forge/audits/2026-10-27-st-autosend-regate3.md` with the line `st-autosend-pin: <digest> SHIP`. If the write is denied, return the full file text.

Go-live stays gated after the pin on the same four items as before: P1-5 morning brief (JARVIS), the settings.json deny lines (Kenneth), `send_day.py` AUTO marking (OUTCRY), and one supervised `--headed` run with Kenneth watching.

## 2 → DONE 17:00: BLOCK (3 P1, 5 P2), `os/forge/audits/2026-10-27-auctus-autosend-golive.md`. TORQUE had already put the lane ON HOLD at 16:40 (5/7 hard bounces, KILLSWITCH down). ANVIL closed P1-1's loop side in guard.ps1; the rest is in `os/forge/routed/2026-10-27-torque-golive-block.md`. The re-gate waits on TORQUE's fixes plus a mailbox-verified queue.

## 2 (original prompt, kept for the record). Auctus unattended email go-live (REPLACES the RG3-1 XS re-pin and the 10-27 editor-wait add-on)

Source: `os/auctus/routed/2026-10-27-anvil-autosend-golive.md` (TORQUE, ~16:30, on Kenneth's "fully autonomous ... send by itself"). It folds in `os/auctus/routed/2026-10-27-anvil-send-one-editor-wait.md`. Email only; LinkedIn and SMS stay manual. This is TORQUE's north-star blocker: one missed day = 10 sends.

**Order:** #1 (st-autosend) was already running when this arrived at ~16:35 and can't be pre-empted mid-audit. This runs NEXT, ahead of PRISM's #3. ANVIL checked: the CAN-SPAM `physical_address` gate is in `auctus_autosend.py:140` and is set (the 10-20 live sends went out).

> ultron, audit mode, Auctus unattended email lane. Repo root C:/Users/lionelke/Downloads/JARVIS. Read the full brief first: `os/auctus/routed/2026-10-27-anvil-autosend-golive.md`, plus `os/auctus/routed/2026-10-27-anvil-send-one-editor-wait.md` for the send_one change. Your prior pins on this lane: `os/forge/routed/2026-10-22-torque-rg2-regate-result.md`. Surface: `bin/outbound/`: `autosend_daily.py` (new), `auctus_mail_triage.py` (new), `install-autosend-task.ps1` (new), `send_cdp.py` (RG3-1 `TOUCH_EVENTS`/`lead_history()` + the `send_one` body-inject block: editor wait, no document.body fallback, single empty-editor retry), and `auctus_autosend.py` (unchanged since your last pin; re-hash only). Questions:
> (a) Can anything reach `--live` with AUCTUS_ALLOW_SEND set, other than the scheduled task or Kenneth's own shell? autosend_daily sets it only in the child env.
> (b) Does the triage's own-Chrome launch reopen the P1-3 / N-1 / N-2 surface you closed for the transport?
> (c) Is the kill-condition math sound (bounce >3%, 0 replies after 200, per decisions/2026-09-28)? Bounces = `suppression.txt` lines tagged "bounce", intersected with sent addresses.
> (d) Can the triage classification cause a wrong stage change? Only lead_reply / lead_meeting / opt_out move a lead to `replied`; the opt-out regex is the recall-tuned one from autosend.
> (e) The installer's gates: hash pinning of all four Python files, decisions/ path containment, Interactive principal, no KILLSWITCH.
> (f) Does watch-vs-hand-send need a fix before go-live? `watch` KILLSWITCHes on hand-sent lead mail that has no CLICKING row. Kenneth sends by hand every day until this lands.
> (g) ANVIL's addition: both scheduled jobs launch Chrome unattended (triage at 17:45, the send at 09:20). On 10-27 the box sat at 217-500 MB free for long stretches. Does either job check free RAM before launching Chrome? If not, rate it and recommend reading `bin/agents/ram-floor.json` (floor_mb), as `_runner.ps1` does.
> Run `python -m pytest bin/outbound -q` once (TORQUE reports 166 passed). Compute every hash yourself. TORQUE and ANVIL are both denied any shell command naming the sender, so if the deny blocks you too, say so and stop. No `--live`, never set AUCTUS_ALLOW_SEND, no Chrome launch, do NOT run the installer with `-Install`, no network. Verdict (SHIP / SHIP-WITH-FIXES / BLOCK) and P0-P3 findings go in your reply FIRST. Then write `os/forge/audits/2026-10-27-auctus-autosend-golive.md` with the verdict, findings and the sha256 of all four Python files. **ONLY on SHIP**, also add one line per file in exactly the form `auctus-autosend-pin: <sha256> SHIP`. On any other verdict, write NO pin lines. For (e), ANVIL verified a P1 in the installer's Gate 2 at 16:45 (`$at -notmatch "ship"` is a substring match, so a BLOCK audit that mentions "relationship" passes) and routed the fix to TORQUE (`os/forge/routed/2026-10-27-torque-installer-ship-gate.md`). Audit whichever installer is on disk, and say whether that fix is in. If the write is denied, return the full file text; never write it via Bash, Python or git.

**After a SHIP:**
- JARVIS files the decision; the draft is `os/auctus/2026-10-27-autosend-schedule-decision-draft.md`, and decisions/ is the kernel's.
- Then the install: `powershell -NoProfile -File bin/outbound/install-autosend-task.ps1 -Decision decisions/<filed>.md -UltronAudit os/forge/audits/2026-10-27-auctus-autosend-golive.md -Install`.
- If the task-install classifier blocks ANVIL, as it did on 10-26, Kenneth runs that exact line.

## 1 → DONE 16:20: SHIP on 177bd151 (`os/forge/audits/2026-10-27-st-autosend-regate3.md`), 1 P1 + 2 P2 + 2 P3. ANVIL fixed the batch the same hour, so the pin is stale again ON PURPOSE (see #4).

## 4. st-autosend round 4 re-pin (queued AFTER #2 and #3; not urgent, since go-live is also blocked on the M fix below)

ANVIL landed ultron's "Next pass" item 1 as one batch at ~17:00, then the go-live P1-1 loop fence in guard.ps1 at ~17:05. MANIFEST is re-stamped to **`8c58eb43bc1b227692d7784d4f7e1ab2282bb44c609870d3f3dabed3161282f5`** (supersedes bc551e62); the 4 files changed are guard.ps1, policy.py, run.py and transport.py. The round-4 prompt below must use 8c58eb43 and also re-run `guard_probe_golive.py` (15/15 deny).
- **RG3-P1-1 stopgap:** fenced names are also matched on a squashed copy (quotes, `` ` ``, `^`, `\`, `$(){}+` and whitespace removed), covering the transport/AUCTUS names too. 8.3-shaped path segments are denied; a git revision passes only as a slash-free token inside a git segment. ARM1-4 now deny.
- **V17:** the git fence checks every `;`/`&`/`|`/newline segment.
- **RG3-P2-2:** ultron's five extensions, plus a lookahead that exempts "Summer Intern posting/program/role…". FP scan: 0 of 940 real sentences (2 before the lookahead, both a job posting). The 5 variants are must-deny fixtures, and the posting line is a must-pass fixture.
- **RG3-P3-1:** `--live` refuses unless `sys.flags.isolated`.
- **RG3-P3-2:** `Session.stop()` checks the taskkill exit, waits up to 10 s, and kill()+wait()s on failure.
- **Tests:** 96 OK (+4).
- **Probes:** guard_probe2c 28/28, guard_probe4 30/30, ultron's guard_probe_ultron3 29/44. The 15 that still leak are exactly RG3-P2-1's class (cwd-relative pathspec, quote/expansion inside a pathspec, invisible git verbs, relative or name globs); ultron said to stop extending the regex for those. probe_r3_arm_claims: 0 claim PASS rows, ARM1-4 deny.

> ultron, audit mode, narrow re-pin. Surface `os/forge/st-autosend/` at digest `bc551e62...` (confirm with `python -I os/forge/st-autosend/run.py manifest`). Your ruling: `os/forge/audits/2026-10-27-st-autosend-regate3.md`. Scope = your "Next pass" item 1 only: `git diff de4e045c -- bin/loops/guard.ps1 os/forge/st-autosend/policy.py os/forge/st-autosend/run.py os/forge/st-autosend/transport.py`. Re-run `guard_probe_ultron3.py` and `probe_r3_arm_claims.py` (scratchpad e8997397) and bring new variants against the squashed match and the 8.3 rule, including over-blocking of ordinary loop git (`git log HEAD~3`, `git diff main~2 -- src/`). Run `python -I os/forge/st-autosend/test_st_autosend.py` once (96). The same hard limits as round 3. Verdict first, then `os/forge/audits/2026-10-2X-st-autosend-regate4.md` with `st-autosend-pin: <digest> SHIP` only on SHIP.

**Not fixed, and the real boundary:** RG3-P1-1/RG3-P2-1's M fix, which runs agent loops as a separate low-privilege Windows user with no access to the st-autosend ledger, the signed-in Chrome profile, `os/forge` or `bin/loops`. It overlaps `proposals/2026-10-26-sender-principal.md` (not started; SHU policy may block a local account). It needs Kenneth's call; ultron rates it a go-live blocker for this lane AND for the Auctus scheduled task.

## 3 → NOT CLEARED 18:00. Ultron ruled 97fa102 needs fixes + a re-gate, but a safety classifier blocked the audit write twice, so no ruling file exists. Status: `os/forge/audits/2026-10-27-altego-email-code-status.md`. Hardening ask to PRISM: `os/forge/routed/2026-10-27-prism-email-code-not-cleared.md`. The re-gate runs on PRISM's fix commit, with a concurrency test.

## 3 (original prompt). PRISM 6-digit sign-in code (blocks RESEND_API_KEY going on)

Source: `os/altego/routed/2026-10-26-resend-email-signin-gate.md`, the ADDENDUM 2026-10-27. Branch `feat/email-code-2026-10-27` @ 97fa102, worktree `C:/Users/lionelke/Downloads/altego-wt/otp`, unpushed. This is a new auth surface, so stark never self-certifies it and ultron is the gate.

> ultron, audit mode, new auth surface. Repo `Alt.-Ego-`, worktree `C:/Users/lionelke/Downloads/altego-wt/otp`, commit 97fa102 (diff against 1b65457). Read the gate brief `os/altego/routed/2026-10-26-resend-email-signin-gate.md`, the original questions and the 10-27 ADDENDUM. Audit `POST /api/auth/magic/verify-code` and `magicCode(jti)`: the 10^6 space against the guessing budget (5 per address per 60 min, 200 per hour global then 429, 20 per IP per 15 min), whether the lock leaks through timing or a body difference, whether the code can be used after the link is burned or vice versa, the constant-time compare across 5 outstanding links, and whether the global 429 is a lockout DoS on every user. Client side: does `verifyCode` take the address from the `codePending` marker, not user input, and does the guest-claim path keep the answers without a fixation hole (your 10-03 lesson: a masked address is no fixation defense)? No pushes, no deploy, no keys. Verdict in the reply first, then write `os/forge/audits/2026-10-27-altego-email-code.md`; if the write is denied, return the text. Ship order is 97fa102 live BEFORE `RESEND_API_KEY`.
