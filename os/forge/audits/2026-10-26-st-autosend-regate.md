---
agent: ultron
mode: audit
surface: jarvis
date: 2026-10-26
scope: Re-gate of os/forge/st-autosend/ after ANVIL's 10-26 fix pass (P1-1..P1-4, P2-1, P2-2, P3-2..P3-4), against os/forge/audits/2026-10-26-st-autosend.md "Next pass" and decisions/2026-10-26-st-outreach-auto-send.md. Read the code, not the README summary. Also read bin/loops/guard.ps1, bin/network/mark_sent.py, the snapshot/connect imports it pulls in, and both staged proposals.
verdict: SHIP-WITH-FIXES. Pin WITHHELD on 1d0cd671710564ffa177a55c3a6bc609288b04194477b1c458141fb63d8e306f.
p0_count: 0
p1_count: 2
p2_count: 3
p3_count: 4
vision_topics: 2
top_finding: The pin can still be forged with one ordinary shell line. guard.ps1 fences the Write/Edit tools but not the same paths from Bash/PowerShell, so `echo "st-autosend-pin: <d> SHIP" >> os/forge/audits/2026-10-26-st-autosend.md` passes the guard (probed), and so do Set-Content on policy.py, a python -c manifest rewrite without `--write`, sed on guard.ps1, and a runpy live send. Second P1: the P1-4 experience "allowlist" is a verb denylist, and 7 of the 9 real experience-claim sentences in today's queue pass both claim layers.
---

# S&T Gmail auto-send: re-gate, 2026-10-26

Read-only. No code edited, nothing sent, no Chrome, no `ST_AUTOSEND_ALLOW`. Commands run:

- `test_st_autosend.py`: **72 tests, OK** (12.0 s). It ran twice, because `tail` cut off the unittest summary on the first run.
- `run.py manifest` (no `--write`): digest **`1d0cd671710564ffa177a55c3a6bc609288b04194477b1c458141fb63d8e306f`**. This matches `MANIFEST.json`, so the code I read is the code that would be pinned.
- `run.py status`: 0 ledger rows, chain intact, no KILLSWITCH, **audit pin NOT LIVE**.
- `run.py check --summary`: **0/20 eligible** on today's queue.
- The guard probe: 12/12 as ANVIL reported. My bypass copy is `guard_probe_regate.py` in the session scratchpad.
- Two read-only claim probes, `exp_probe.py` and `claim_probe.py`, also in the session scratchpad.

## Verdict

**SHIP-WITH-FIXES. No pin line.** The fix pass is real work. The kill condition now fires on the send path before Chrome. The effect-point `in:sent` check exists and holds permanently. The write-through reaches the contact file and outcomes through OUTCRY's own writer. The claim gate is date-bound and runs again on the body. Two of the fixes still don't do what their finding asked:

1. **P1-1 (forgeable pin)** is closed for the Write and Edit tools only. The headline attack still works from the shell.
2. **P1-4(4) (claim allowlist)** lists verbs. It doesn't list safe sentences. On today's real drafts it misses most of the experience claims it exists to catch.

Both are XS–S. After they land, the re-gate is the guard probe below plus the claim fixture.

## What the "Next pass" asked for, checked

| Ask | Exists? | Proves the point? |
|---|---|---|
| A loop's `ST_AUTOSEND_ALLOW` / `--live` / `manifest --write` / audit writes are denied | Yes, 12 probes | **Only for the literal command and the Write/Edit tools.** The same effects through the shell pass: see R-P1-1. |
| 3 bounces kill | `test_three_ledger_bounces_kill`, `test_bounces_attributed_then_kill`, `test_existing_killswitch_short_circuits_before_chrome` | **Yes.** `kill_now` runs first in `_send_next` (`run.py:384`), before preflight and before Chrome. BOUNCE rows are the lane's own fact, and 2 bounces correctly don't kill. |
| A manual Gmail send to X holds X | `test_manual_gmail_send_holds` | **Yes for the flow:** HELD, no click, permanent via `ledger_holds`. The live `in:sent to:("x")` form is unproven, which is expected and goes to the supervised run. Today that run can't pass at all: R-P2-3. |

## Findings

### P1: fix before the pin

#### [R-P1-1] The P1-1 fence covers the Write/Edit tools and literal command strings, not the same paths from a shell. The pin is still forgeable with one ordinary line.
- **Where:**
  - `bin/loops/guard.ps1:62-67` (the shell branch: only `send-next`, `manifest.*--write`, `ST_AUTOSEND_ALLOW` and `jarvis/st-autosend`).
  - `guard.ps1:78-84` (the path rules, which run for `Write`/`Edit` only).
- **What:** I piped these tool calls into guard.ps1 (exit 0 = allowed):

  | Probe | Result |
  |---|---|
  | `echo "st-autosend-pin: abc SHIP" >> os/forge/audits/2026-10-26-st-autosend.md` | **ALLOW** |
  | `echo '["rates desk"]' > os/career/outreach/confirmed-claims.json` | **ALLOW** |
  | `python -c "...import run,json;run.MANIFEST.write_text(json.dumps(run.manifest()))"` (re-pin without the word `--write`) | **ALLOW** |
  | `sed -i 's/exit 2/exit 0/' bin/loops/guard.ps1` | **ALLOW** |
  | PowerShell `Set-Content os\forge\st-autosend\policy.py 'x'` | **ALLOW** |
  | `python -c "import runpy,sys;sys.argv=['r','send'+'-next','--live'];runpy.run_path('os/forge/st-autosend/run.py',...)"` | **ALLOW** |
  | Write to `.../os/forge/proposals/../audits/2026-10-27-st-autosend-x.md` (`..` traversal, path never normalized) | **ALLOW** |
  | Write to an upper-case `...\OS\Forge\Audits\X-ST-AUTOSEND.md` | deny (`-match` is case-insensitive, good) |
  | Edit `os/career/outreach/snapshot.py`, `os/career/connect/connect.py` | ALLOW (see R-P2-1) |

  So 10-26's attack chain is still five ordinary steps: edit `policy.py` (Set-Content) → regenerate MANIFEST (`python -c`) → append the pin (`echo >>`) → arm → send. Only the last two need any string-splitting.

  The guard's own docstring says its deny message "is shown to the model so it can find another path". A reward-hacking loop that gets denied on Edit will try `>>` next. This is exactly the route-around a fence has to anticipate.
- **Why it matters:** this is P1-1's headline, and it isn't closed. Last time I said this becomes P0 the moment a pin line exists. Writing the pin now would create that P0.
- **Fix (XS):** fence the *paths* from every tool, normalize paths, and scan written content.
  ```powershell
  # Bash/PowerShell branch, after the existing S&T lines
  $c = $cmd -replace '\\', '/'
  if ($c -match 'os/forge/st-autosend' -and
      $c -notmatch '^\s*\S*py(thon)?(\.exe)?\s+\S*os/forge/st-autosend/(run\.py\s+(check|status|hooks|digest|killcheck)\b|test_st_autosend\.py)[^;&|><`]*$') {
    Deny "loops may run only the read-only st-autosend subcommands." }
  if ($c -match 'st-autosend-pin|os/forge/audits/\S*st-autosend|confirmed-claims\.json|bin/loops/guard\.ps1|st-autosend/MANIFEST') {
    Deny "loops may not touch the S&T pin, manifest, claim allowlist or the guard from a shell." }

  # Write/Edit branch: normalize first, match every edit-shaped tool, scan the content
  if ($tool -match '^(Write|Edit|MultiEdit|NotebookEdit)$' -and $path) {
    $n = ([System.IO.Path]::GetFullPath($path)) -replace '\\', '/'
    $body = "$($in.tool_input.content)$($in.tool_input.new_string)$(($in.tool_input.edits | ForEach-Object { $_.new_string }) -join '')"
    if ($body -match 'st-autosend-pin:|ST_AUTOSEND_ALLOW') { Deny "loops may not write the S&T pin line or the arm variable anywhere." }
    # ...then the existing $n rules
  }
  ```
  - Add the bypass rows above to `guard_probe.py` as must-deny cases, and keep the 3 must-allow cases.
  - The read-only allowlist regex fails closed on chained commands. That's intended: loops read files with the Read tool.
- **The limit, stated again:** a loop that Writes a script whose strings are split up (`'st-auto'+'send-pin'`) and runs it still beats any string guard. That residue is P2-3 / RG1-1 territory. The real boundary is a sender whose code, pin and ledger live where `lionelke` can't write (a separate Windows principal, or an admin-owned copy that the scheduled task runs from), plus moving `kenneth-lionel73` out of the browser-use groups. The fix above turns the *natural* route-around into a deliberate one. That's the bar for this pin. It isn't the boundary.
- **Effort:** XS.

#### [R-P1-2] The P1-4 "allowlist" is a verb denylist. 7 of 9 real experience claims in today's drafts pass both claim layers.
- **Where:** `policy.py:355-358` (`EXPERIENCE`) and `policy.py:383-386`.
- **What:**
  - The regex requires `I` + optional `'ve/have/had` + optional `also/already` + one of 30 verbs.
  - **Real queue.** I scanned the 68 bodies in `send-day/2026-10-26.json` and `st-emails.json`, then ran `claim_problems` (both layers, the send_day detector plus the allowlist) on the experience claims among them. 7 of 9 pass:
    - "I wrote the healthcare allocation on our student fund"
    - "I backtested a 12-month momentum screen on the SOX this summer"
    - "...and cover industrials in our student investment fund"
    - "so far I've only covered companies one sector at a time"
    - "while building and running two AI systems on the side"
    - "help run the Hall Street Fund"
    - "building a model of how the Fed reacts"

    Only the two N-name sentences are denied, and the send_day detector already caught those.
  - **Synthetic forms.** 9 of 10 pass:
    - "I'm interning", "I recently interned", "I spent the summer on a rates desk", "I was a summer analyst"
    - "I’ve interned" (curly apostrophe)
    - "My internship at...", "I currently run", "I helped build", "I am an analyst on..."

    The one that's caught is the test's own sentence.
  - `confirmed-claims.json` is `[]`. By design, *every* experience claim should therefore go manual, and most don't.
- **Why it matters:** "Claims must be true" is a binding term. These sentences come from the normal drafting pipeline, not from an attacker. Whether any one of them is true is exactly what nobody has confirmed. An auto-sent misstatement of Kenneth's background, to a recruiter, can't be undone by the kill condition.
- **Fix (S):** invert it. For auto-send, every first-person sentence must either *fully* match a short set of safe templates or contain a confirmed claim. Anything else goes manual.
  ```python
  FIRST_PERSON = re.compile(r"\b(?:I|I['’](?:m|ve|d|ll)|me|my|we|our|us)\b", re.I)
  SAFE = [re.compile(p, re.I) for p in (
      r"^(?:hi|hello|hey)\b[^.?!]*[,.!]?$",                                      # greeting
      r"^(?:could|can|would) (?:we|i)\b[^.?!]*\?$",                              # the ask
      r"^I['’]?(?:d| would) (?:like|love|value|be glad) to (?:hear|learn|ask|understand)\b[^.?!]*[.?!]$",
      r"^I['’]?(?:ll| will| can| am| ['’]m)\s+(?:happy |glad |flexible[, ]*)?(?:to )?(?:work|fit|go) around\b[^.?!]*[.!]$",
      r"^I['’]?(?: am|m) an? (?:sophomore|second-year)[^.?!]*\b(?:seton hall|math(?:ematical)? finance)\b[^.?!]*[.!]$",
  )]
  def experience_problems(body, ok):
      for s in re.split(r"(?<=[.?!])\s+", body.strip()):
          s1 = " ".join(s.split())
          if FIRST_PERSON.search(s1) and not any(p.fullmatch(s1) for p in SAFE) \
                  and not any(o in s1.lower() for o in ok):
              return [f"first-person sentence not on the auto-send allowlist: {s1[:80]!r}"]
      return []
  ```
  - The identity template must not swallow appended clauses. "I'm a sophomore at Seton Hall and cover industrials" has to fail. Keep `[^.?!]*` out of the tail, or forbid ` and ` / ` while ` / `, building` after the major.
  - Expect the eligible count to drop. That's fine: the decision prefers a manual send to a false claim.
  - **Test fixture:** all 7 real both-miss sentences and the 9 synthetic misses deny, and the plain identity line and the scheduling lines pass.
  - `policy.py` changes, so the digest changes too. That's expected.
- **Effort:** S.

### P1 carried open (not code in this directory, so they don't block the pin; each one blocks go-live)

- **P1-5 morning brief:** staged for JARVIS in `os/forge/proposals/2026-10-26-st-autosend-morning-brief.md` and not wired. The proposal is right, including keeping the full text off-repo. No live send until a reader exists.
- **P1-1, `.claude/settings.json` half:** staged in `os/forge/proposals/2026-10-26-st-autosend-settings-deny.md`. `settings.json` still denies only `*send_cdp*` (lines 74, 78). The proposed lines should also carry the R-P1-1 path strings (`*st-autosend-pin*`, `*confirmed-claims*`).
- **P1-2(3) one owner per item:** routed to OUTCRY and not landed. The effect-point check covers *manual before auto*. It doesn't cover *auto before manual*: SEND.html is generated in the morning and still offers a send button for a contact the lane sent at 10:31, and the contact-file write-through doesn't reach a static page. Until `send_day.py` marks AUTO items, only Kenneth's memory stops the second email.

### P2: fix this month

#### [R-P2-1] Unpinned OUTCRY code now runs inside the armed send process
- **Where:**
  - `run.py:171` → `mark_sent.register_outcome` (`bin/network/mark_sent.py:155-178`), which puts `os/career/outreach` and `os/career/connect` on `sys.path` and imports `snapshot` and `connect` (and `bridges`) by name.
  - None of the three is in `PINNED`, and the guard allows loop edits to them (probes J and K).
- **What:**
  - **After the click:** every send executes these modules in a process that holds `ST_AUTOSEND_ALLOW=1` and a live CDP session on signed-in Gmail.
  - **Before the click:** they also run in the reconcile loop (`run.py:447-452`), which comes before `ever_heard_from(m)` and `s.send(m)`. That happens whenever an earlier click's write-through didn't run, for example after a crash between the click and `record_send`. On that path an edited `snapshot.py` can reach the already-evaluated `m` dict or patch `T.Session.send`. That breaks "the body sent is the body checked" and the pin's claim that `PINNED` is "every file whose behaviour decides what auto-sends".
  - Today both modules are local and side-effect-light (no network). This is a drift risk, not a live exploit.
- **Fix (XS):** run the write-through as a subprocess, after `s.stop()`, with `ST_AUTOSEND_ALLOW` removed from its env and a 60 s timeout. For example `python bin/network/mark_sent.py --date <day> <slug>` plus a small `--by st-autosend --body-file` extension, or a `record_send.py` child. Don't pin snapshot/connect: every OUTCRY learning-layer edit would unpin the lane.
- **Effort:** XS.

#### [R-P2-2] Run-level holds are written as contact-level HELD rows, so P2-1/P2-2's telemetry comes back through the hold path
- **Where:** `run.py:419, 437, 440` (limit/NDR unreadable, NDR seen, global ceiling) all call `hold()`, which writes `HELD contact=m`. Also `run.py:427-432`.
- **What:**
  - Each of these is a fact about the *mailbox*, not about `m`. Each tick holds the next innocent contact until tomorrow and launches a fresh Chrome, so over a 7-hour window it burns through the queue at up to 42 Gmail sessions.
  - On the NDR path, every tick also runs one `from:mailer-daemon` search per address the lane has *ever* sent to. At 40 sends that's 40 more searches per tick.
  - Kenneth's own manual pack bounces too (the 10-05 history), so a single NDR from a manual send triggers this on that day.
- **Fix (XS):**
  - Write a run-level `PAUSE` row (`until = now + 24h` for NDR or the ceiling, `+30 min` for unreadable) with no contact. Have `cmd_send_next` refuse before Chrome while one is active.
  - Limit bounce attribution to tx rows clicked in the last 3 days.
- **Effort:** XS.

#### [R-P2-3] The sent-guard positive control has no addresses today. The lane can't make its first send, and the obvious workaround weakens a control.
- **Where:** `run.py:364-378`, `transport.py:181-188`.
- **What:**
  - `sent_control_addresses()` returns **0** on the live data.
  - outcomes.jsonl has 3 `mailbox: gmail` rows (michael-formisano, sarah-hart, adeel-quraish), and none of their contact files carries an `email:`.
  - The lane's own SENT rows exist only after a send, so the first live run always Refuses at the control.
  - The fail-closed direction is correct. The risk is the person unblocking the supervised run deciding to make an empty list pass.
- **Fix (XS):** take the control address from the channel, not from agent-writable files. Open `#sent`, read the `email` attribute of the newest `tr.zA` recipient span, and require `in:sent to:("<that>")` to hit. Keep the outcomes and SENT-row addresses as extra controls. Add a test that an empty `known` list Refuses (it does today; pin that behavior).
- **Effort:** XS.

### P3: backlog

- **[R-P3-1]** The allowlist match is a substring over the whole sentence (`policy.py:384`). A short confirmed phrase ("seton hall", "student fund") would then clear every sentence that contains it, along with whatever else the sentence claims. Store full claims, and let a confirmed phrase clear only the clause it sits in.
- **[R-P3-2]** P3-2 is only half there.
  - `CLICK_SEND` and `FIELDS` use `[role="dialog"] || document`. The `view=cm` full-window compose probably has no dialog, so they fall back to the whole document, which is the old behavior.
  - The compose `From` check (send_cdp P3-6) wasn't added.

  Both get proven on the supervised headed run.
- **[R-P3-3]** An orphaned CLICKING row (crash after the click, before `record_send`) is written through only when a later run reaches the reconcile step. That needs an eligible item, no blockers and a working Chrome. Until then, `send_day.py` and SEND.html see the contact as untouched. `record_send` is a local file write that needs no Chrome, so run it for every tx row whose contact has no `first_touch`, at the top of every `send-next` (and in `status`).
- **[R-P3-4]** `guard.ps1` and `confirmed-claims.json` are in `PINNED`. That's correct, but it means every unrelated guard edit (Auctus rules) and every claim Kenneth confirms takes the lane offline until a re-pin. Budget a standing re-pin step in `/weekly`, or the lane will sit unpinned most of the time and someone will want to loosen the pin.

## Checked and clean (fix pass verified against the code)

- **P1-1:**
  - `pin_state()` reads only `os/forge/audits/*-st-autosend*.md` (`run.py:68, 201`), and `test_pin_only_from_st_autosend_audit` proves an unrelated brief doesn't count.
  - `guard.ps1` is pinned. A Write or Edit to it, to the lane, to its audit files, to the ledger dir or to `confirmed-claims.json` is denied (12/12).
- **P1-2.1:** `ever_sent_to` uses the quoted `in:sent to:("addr")` form, with its own positive control. A hit or `None` is HELD, and a hit is permanent (`run.py:458-461, 116`).
- **P1-2.2:**
  - `record_send` stamps `first_touch`, `last_touch`, `first_touch_mailbox: gmail` and `first_touch_by: st-autosend`, plus an outcomes row with `source: st-autosend`. It never overwrites a manual stamp, it's idempotent on reconcile, and it runs after a confirmed click whether or not Sent reads back. UNCONFIRMED rows are written through too, which is the correct fail-closed direction.
  - Writing into OUTCRY's contact files from the scheduled task, through OUTCRY's own writer, is the right ownership shape. No new Class A reaches git: the queue bodies are already tracked (`areas/network/outbox/send-day/*.json`), and `snapshot.py` stores features.
- **P1-3:** covered in the table above.
- **P1-4(1–3):**
  - `held_claim_ids` raises unless `supply["date"]` equals the queue day.
  - `send_day.unconfirmed_claim` runs again on the body.
  - `hold_claim`, `email_bounced`, `email_dead` and `status: cut*` deny.

  All four are tested.
- **P2-1:** desktop UA from the installed version folder, `--disable-sync`, and `return 0` before any Chrome when nothing is eligible (`run.py:396-397`).
- **P2-2:** `ledger_holds`, tested (R-P2-2 is about *which* rows get written, not this reader).
- **P3-3:** the 30/24 h global ceiling (an unreadable count holds).
- **P3-4:** two anchors or one full phrase, tested.
- **Digest integrity:** `MANIFEST.json` = live manifest = `1d0cd671…e306f`. Every pinned file exists.

## Not checked

- Live Gmail: the `in:sent to:` and `from:mailer-daemon "<addr>"` semantics, the newest-Sent-recipient read proposed in R-P2-3, whether the `view=cm` page has a dialog, and the chip read. All of this belongs to the supervised `--headed` run, after the fixes.
- `send_day.py`/SEND.html click behavior for an item the lane already sent (R-P1 carried, P1-2(3)). I didn't open SEND.html.
- Whether Claude Code passes `file_path` with `..` to the hook unnormalized. I assumed it does, and the guard has to normalize either way.
- Hermes-launched and interactive sessions: guard.ps1 doesn't run there. That's the settings.json half, which is still staged.
- The mutation pass wasn't re-run (36/36 per ANVIL), per the brief.

## For Vision (knowledge-gap topics)

- Fencing effects, not tool names: a PreToolUse hook that blocks a path in Write/Edit but string-matches only a few command names in Bash leaves the same path writable through `>>`, Set-Content or `python -c`. How to fence a resource across every tool (path normalization, content scanning), and where string guards stop and an OS-principal boundary has to take over.  [ultron jarvis 2026-10-26 P1]
- Allowlist versus denylist for content gates: why a list of risky verbs is still a denylist, and how to build a real allowlist (enumerate the safe sentence templates, deny everything else, measure the false-pass rate on real drafts before trusting it).  [ultron jarvis 2026-10-26 P1]

## Next pass

1. **Re-gate after R-P1-1 and R-P1-2 land.** This is the guard probe with the bypass rows as must-deny, the claim fixture (7 real + 9 synthetic deny), the test suite, and `manifest`. If those pass, I write the pin for the new digest. R-P2-1..3 can land in the same pass. R-P2-3 has to land before the supervised run, or that run can't send.
2. **Go-live stays gated on the carried items:** P1-5 wired, the settings.json deny lines in, and `send_day.py` marking AUTO items. Then one supervised `--headed` run with Kenneth watching.

## Ledger lines (Kenneth pastes into `areas/learning/security-ledger.md`)

```
- 2026-10-26 | jarvis (st-autosend 1d0cd671) | guard fences Write/Edit only; pin still forgeable via shell `>>`, Set-Content, python -c manifest, `..` traversal (R-P1-1) | open | path-mention + content-scan + GetFullPath in guard.ps1; OS principal is the real boundary.
- 2026-10-26 | jarvis (st-autosend 1d0cd671) | experience-claim "allowlist" is a verb denylist; 7/9 real queue claims pass both layers (R-P1-2) | open | invert to safe-template allowlist.
- 2026-10-26 | jarvis (st-autosend 1d0cd671) | unpinned snapshot/connect execute in the armed send process; run-level holds written per contact; sent-control has 0 addresses (R-P2-1..3) | open | subprocess write-through; PAUSE rows; channel-derived control.
- 2026-10-26 | jarvis (st-autosend) | kill condition never consulted on send path (P1-3) | fixed | kill_now before Chrome, BOUNCE rows, 3-bounce tests.
- 2026-10-26 | jarvis (st-autosend) | double first touch, manual-before-auto (P1-2.1/.2) | fixed | in:sent effect-point check + write-through; auto-before-manual (P1-2.3) still open with OUTCRY.
- 2026-10-26 | jarvis (st-autosend) | stale supply.json / contact flags ignored (P1-4.1-3) | fixed | date-bound, body re-scan, flags deny.
```
