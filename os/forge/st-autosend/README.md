# S&T Gmail auto-send (built by ANVIL for OUTCRY, 2026-10-26)

Authority: `decisions/2026-10-26-st-outreach-auto-send.md` (Kenneth: *"I want you to be able to send emails by yourself they can't be ai and not-personalized"*). OUTCRY owns the lane. ANVIL built the send path and its gate checks. **Ultron audits before the first live send. Until then nothing sends**, and the manual pack (`areas/network/outbox/send-day/SEND.html`) stays the path.

## What it does

`run.py send-next` sends **at most one** first-touch email per run from kenneth.lionel73@gmail.com, and only when every check below passes **at send time**. The queue is today's `areas/network/outbox/send-day/<ET date>.json`. Nothing in that file is trusted: every rule is re-derived from the contact file, the outcomes ledger and this lane's own ledger.

| Rule (decision) | Where | Check |
|---|---|---|
| Can't read as AI | `policy.check_message` | `bin/outbound/human_voice.check_voice` empty; batch sameness ≤ 30% vs live drafts and auto-sent history; **full** slop lexicon (ai_tell **and** clarity) has 0 hits |
| Can't be generic | `policy.personal_anchors`, `hook_reuse` | opening paragraph names a distinctive anchor from **this** contact's file (firm field excluded, anchors shared with another live recipient excluded); the opening hook is not identical to, doesn't share its first 7 words with, and doesn't share >25% of its 4-grams with any other live draft or any auto-sent email |
| Verified addresses only | policy | `to` == the contact file's `email:`, file marks it verified, it isn't the pattern guess, `blocked_by` empty |
| Claims must be true | policy | id not in `send-day/supply.json` `held_claims` (unreadable file = deny all) |
| gate.py on every send | policy | `os/career/outreach/gate.score_queue` verdict SEND **on today's batch**. It fails **closed** here; gate.py itself fails open by design for manual sends |
| No double first touch | policy + ledger | no `first_touch` / `first_touch_mailbox` in the contact file, no outcomes row (either mailbox), no ledger row |
| Replies go to Kenneth | policy + transport | status must be `cold`; any `replied_at` denies; live Gmail search for any mail ever received from the address = HOLD (positive control first) |
| 10/day | ledger | counted from CLICKING/SENT/UNCONFIRMED rows. **Stays 10 after day 14**: a raise is Kenneth's next call |
| Human pacing | policy + ledger | weekdays 09:00–16:00 ET; ≥ 20 min since the last click; next slot = +20 + U(4,41) min, never on a :x0/:x5 minute |
| One ledger | ledger | hash-chained JSONL in `%LOCALAPPDATA%\jarvis\st-autosend\` (outside the auto-pushed repo); CLICKING is written **before** the click; Sent is the fact afterwards; an OS lock allows one run at a time |
| Morning brief lists every send | `run.py digest` | recipient, subject, full text; also written as `digest-<day>.md` in the state dir after each send |
| Kill condition | `run.py killcheck` + transport | a sending-limit notice in 24 h → KILLSWITCH; > 2 bounces in the first 40 (> 5%), then > 5%; 0 replies after 60. A mailer-daemon notice in 24 h holds the run |

## Ultron 10-26 fix pass (audit `os/forge/audits/2026-10-26-st-autosend.md`, SHIP-WITH-FIXES, pin withheld)

| Finding | Fix |
|---|---|
| P1-1 no deny layer, pin forgeable | `bin/loops/guard.ps1` denies loops `send-next`, `manifest --write`, `ST_AUTOSEND_ALLOW`, the ledger dir, and writes to this dir, to `*st-autosend*` audit files, to guard.ps1 and to `confirmed-claims.json` (12/12 probes). The pin is read **only** from `os/forge/audits/*-st-autosend*.md`. guard.ps1 is pinned. The `.claude/settings.json` deny lines are Kenneth's, staged in `os/forge/proposals/2026-10-26-st-autosend-settings-deny.md` |
| P1-2 double first touch | effect-point `in:sent to:"<addr>"` before the click (HOLD on hit or unreadable), with its own positive control on known-sent addresses. Write-through at click time via OUTCRY's `bin/network/mark_sent.py`: `first_touch`, `last_touch`, `first_touch_mailbox: gmail`, `first_touch_by: st-autosend`, plus an outcomes row `source: st-autosend`. One owner per item (`send_day.py` marks AUTO items in SEND.html) is OUTCRY's change, routed |
| P1-3 kill never consulted | `kill_now()` runs first on every `send-next`; a mailer-daemon notice is attributed per auto-sent address into `BOUNCE` ledger rows, then the kill re-runs |
| P1-4 stale claim gate | `supply.json` must be for the queue's date, or deny all. `send_day.unconfirmed_claim` is re-run on the body. **Auto-send allowlist**: a first-person experience sentence ("I interned/built/ran/covered...") must contain a phrase from `confirmed-claims.json` (today `[]`, so any such claim goes manual). Contact-file `hold_claim`, `email_bounced`, `email_dead` and `status: cut*` deny |
| P1-5 morning brief | staged for JARVIS: `os/forge/proposals/2026-10-26-st-autosend-morning-brief.md` (count + slugs in the note, full text stays off-repo) |
| P2-1 headless telemetry | `--disable-sync`, the installed Chrome's desktop UA, no Chrome without an eligible item |
| P2-2 head-of-line hold | a reply or prior send holds a contact permanently; any other HELD/FAILED holds it until tomorrow |
| P3-2 / P3-3 / P3-4 | Send click scoped to the compose dialog; HOLD if all Gmail sending in 24 h is ≥ 30 (manual included); two anchors or one full phrase |
| Open | P2-3 (provenance is agent-writable; RG1-1 leaves `kenneth-lionel73` in every browser-use access group, so this lane is the well-behaved path, not the boundary). P3-1 (reconcile is subject-only) |

## Ultron re-gate 2 (10-27, `os/forge/audits/2026-10-27-st-autosend-regate2.md`): SHIP on c24d7eea, then the P2 batch

The pin on c24d7eea went stale the same night: OUTCRY edited `bin/career/send_day.py` (batch gate + Gmail-pack ownership), which is pinned. ANVIL then landed ultron's three P2s in one batch, so the lane needs ONE re-pin covering both.

| Item | Fix |
|---|---|
| RG2-P2-1 shell routes that never name the file | guard.ps1: a glob in any token that reaches `bin/loops`, `os/forge` or `os/career/outreach` is denied. Tree-writing git (`checkout/switch/restore/reset/stash/apply/am/cherry-pick/revert/merge/rebase/pull/read-tree/checkout-index/update-index`) inside the JARVIS repo needs an explicit `--` pathspec that misses every fenced dir (`.`, `:/`, a bare ref and globs count as hits). It's scoped to the repo (hook `cwd`, or the command naming JARVIS / `-C` / `--git-dir`), so loops on target repos keep a bare `git checkout main`. Probe: scratchpad `guard_probe4.py` |
| RG2-P2-2 write-through while Chrome is alive | every `record_send` is queued and runs in `finally`, after `s.stop()` (taskkill /T), on reconcile and main paths. Test: the fake `record_send` asserts no FakeSession is alive, plus a reconcile-then-hold test |
| RG2-P2-3 pronoun-free self-claims mid-sentence | `PRONOUNLESS_CLAIM_ANY` (unanchored): `, having <verb>`, `a/another former/fellow/current/summer (<=3 words) intern/analyst/trader/associate`, `as a X who`, `<title> here`, a sentence that starts with `fresh off/last summer/this summer`, `given a summer/semester/year`, `after interning/trading`. 11/11 of ultron's shapes deny. 0 hits across 746 real sentences (8 files, 82 bodies). RG2-P3-1 (a compound scheduling sentence fails closed) is left as is |

## Ultron re-gate (10-26, `os/forge/audits/2026-10-26-st-autosend-regate.md`, SHIP-WITH-FIXES, pin withheld) and the OUTCRY gate spec

| Item | Fix |
|---|---|
| R-P1-1 pin still forgeable from the shell | guard.ps1: any shell mention of st-autosend is denied unless the **whole** command is `run.py check/hooks/status/digest`; any mention of `ST_AUTO`, `autosend-pin`, `confirmed-claims` or `guard.ps1` is denied; Write/Edit/**MultiEdit/NotebookEdit** paths are normalized (`GetFullPath`, lowercase) and their **content** is scanned for the pin and the arm variable. `agent-loop.ps1`'s matcher now includes MultiEdit and NotebookEdit. 28/28 probe cases pass (ultron's 14 bypasses included). Both .ps1 files are pinned. A script that splits strings still beats any string guard, so the boundary remains a separate Windows principal plus closing RG1-1 |
| R-P1-2 claim "allowlist" was a verb denylist | Every first-person token must sit inside an allowed **frame** (want/curiosity/not-yet-knowing, coursework gap, scheduling), or the sentence must fully match a template **with exactly one first-person token**, or it must equal a confirmed sentence **whole**. Pronoun-less claims at the start of a sentence ("As a former intern...", "Having traded...") go manual. Ultron's 16 sentences deny; the safe lines pass |
| R-P2-1 unpinned OUTCRY code inside the armed process | write-through runs as `writethrough.py` in a child process with `ST_AUTOSEND_ALLOW` stripped (and it refuses if the variable is set) |
| R-P2-2 mailbox-level holds | NDR, the 30/24h ceiling and unreadable reads write a run-level `PAUSE` row; pacing blocks before Chrome |
| R-P2-3 sent-control had 0 addresses | the control reads the newest recipients from Gmail Sent first, then the file-derived list; an empty list refuses |
| OUTCRY spec: the personal paragraph | The intro and the ask repeat by design. The **personal paragraph** (most recipient anchors) must carry two anchors, a full desk phrase, or a 5-word run quoted from the contact file's **fact sections** (gate table, why-them; never a stored draft), not shared with another live recipient. Reuse compares it against every paragraph of every live draft in all outbox sources (21 days) and every auto-sent paragraph. Personal paragraph ≤ 30% shared; **whole body ≤ 60% shared** (the 10-26 pack measures 41–50%). Kenneth's ruling point: this is how "can't be non-personalized" is read for the lane's format |
| OUTCRY spec: other rules | `email_status: verified` decides when present; the outreach gate is scored **per message** with the contact's tier (batch scoring flagged the designed intro); a resolved bank MD is HELD; `send_day.lint` ask rule; ≤ 100 words; a "do not contact about positions" note plus any position word = manual; the signature must put Kenneth's name in the composed email exactly once; no Chrome under 1 GB free on C: |

**E-Club packs, dry, 10-26 evening:** 0/11 (10-26 pack) and 0/12 (10-28 pack) eligible. **Every** draft fails on the unconfirmed intro claim "co-VP of our student investment fund / of the Hall Street Fund". With the intro confirmed, roughly 5/11 and 8/12 clear everything else (later sentences are reported only after the first failing one, so treat those as upper bounds). The rest: subject over 7 words (3), a single anchor (5), no anchored paragraph (3), "I built a model" / "I've started two companies" / "I've read about" (claims Kenneth hasn't confirmed), and 2 slop clarity hits.

## Scope cuts in v1 (deliberate)

- **Follow-ups stay manual.** The transport composes a new thread, and a `RE:` subject on a new thread fakes a reply, which is itself a spam tell. On 10-26 all 9 follow-ups in the queue carried `RE:`. Enabling them needs an in-thread reply transport and a re-audit (`FOLLOWUPS_ENABLED = False`).
- **No SHU failover from this path.** The 10-05 SHU backup is OUTCRY's lane (`bin/network/mailbox_cdp.py`), which drafts only and has never been verified live. A limit notice here kills the lane. It never moves the batch to SHU (mailroute rule 4).
- **The reply guard is address-only.** A domain-wide search would hold every Morgan Stanley send because of recruiting auto-mail. "One door per firm" is enforced upstream by `blocked_by`.

## Measured on the real queue, 2026-10-26 (dry, no browser)

**After the fix pass: 0/20.** The one draft that passed before (connor-gobble) had a single anchor, "Corporate", which is the P3-4 case. Before the fix pass: **1/20 eligible.** All 9 follow-ups fail (the v1 cut, plus `RE:` colon and subject length). 9 of the 11 first touches score REWRITE in the outreach gate *when today's batch is scored together*: 26–38% of each body is a shared credential paragraph, and two have no recipient-specific fact. The send-day page labels them SEND. That label comes from an earlier batch and disagrees with gate.py today (OUTCRY finding). 5 more fail "address not marked verified", 2 are pattern guesses, 2 are MD-gate, and 2 reuse a 7-word opener.

## Going live (in order, none of it done)

1. Ultron audits this directory plus the gates it imports (`MANIFEST.json` lists them) and writes, in `os/forge/audits/`, the line `st-autosend-pin: <digest> SHIP`. Any later edit to any pinned file, **including TORQUE's human_voice.py or OUTCRY's gate.py/score.py**, changes the digest and stops live sends until re-pinned.
2. Kenneth adds one permission allow-rule naming this one script, and sets `ST_AUTOSEND_ALLOW=1` for the task only.
3. A scheduled task (weekdays, every 10 min, 09:00–16:00 ET) runs `<browser-use venv python> os/forge/st-autosend/run.py send-next --live`. The pacing lives in the ledger, not the task.
4. The kenneth-lionel73 Chrome profile must be **closed**: the transport launches its own Chrome on it and refuses if it's open (the 9222 drafter). OUTCRY has to sequence the drafter and the sender.

## Commands

```
python os/forge/st-autosend/run.py check [--summary]   # eligibility, per message, with reasons
python os/forge/st-autosend/run.py hooks               # reused-hook check alone (usable on the manual pack today)
python os/forge/st-autosend/run.py status
python os/forge/st-autosend/run.py digest [--day D]
python os/forge/st-autosend/run.py killcheck
python os/forge/st-autosend/run.py manifest [--write]
python os/forge/st-autosend/test_st_autosend.py        # 62 tests; 36/36 mutants killed (session scratchpad mutate_st.py)
```
