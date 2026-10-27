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

## 2. TORQUE RG3-1 XS re-pin (blocks the Auctus scheduled task)

Unchanged from `2026-10-26-ultron-regate-queue.md` §2. Use that prompt verbatim. ANVIL still can't hash `send_cdp.py` (a settings.json deny), so ultron computes both pins.

## 3. PRISM 6-digit sign-in code (blocks RESEND_API_KEY going on)

Source: `os/altego/routed/2026-10-26-resend-email-signin-gate.md`, the ADDENDUM 2026-10-27. Branch `feat/email-code-2026-10-27` @ 97fa102, worktree `C:/Users/lionelke/Downloads/altego-wt/otp`, unpushed. This is a new auth surface, so stark never self-certifies it and ultron is the gate.

> ultron, audit mode, new auth surface. Repo `Alt.-Ego-`, worktree `C:/Users/lionelke/Downloads/altego-wt/otp`, commit 97fa102 (diff against 1b65457). Read the gate brief `os/altego/routed/2026-10-26-resend-email-signin-gate.md`, the original questions and the 10-27 ADDENDUM. Audit `POST /api/auth/magic/verify-code` and `magicCode(jti)`: the 10^6 space against the guessing budget (5 per address per 60 min, 200 per hour global then 429, 20 per IP per 15 min), whether the lock leaks through timing or a body difference, whether the code can be used after the link is burned or vice versa, the constant-time compare across 5 outstanding links, and whether the global 429 is a lockout DoS on every user. Client side: does `verifyCode` take the address from the `codePending` marker, not user input, and does the guest-claim path keep the answers without a fixation hole (your 10-03 lesson: a masked address is no fixation defense)? No pushes, no deploy, no keys. Verdict in the reply first, then write `os/forge/audits/2026-10-27-altego-email-code.md`; if the write is denied, return the text. Ship order is 97fa102 live BEFORE `RESEND_API_KEY`.
