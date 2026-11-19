---
agent: ultron
mode: audit
surface: jarvis
date: 2026-11-18
scope: Fourth re-gate of os/forge/st-autosend/ at digest d51d334e. (1) The 5-file delta since the last SHIP pin 177bd151 (regate3, MANIFEST at de4e045c) - agent-loop.ps1 (the reported drift), plus the never-pinned RG3 fix batch in guard.ps1, policy.py, run.py and transport.py. (2) The new upstream from decisions/2026-11-18-career-autopilot-autonomous.md, treated as untrusted input. The queue was renamed mid-audit to areas/network/outbox/career-autopilot/autopilot-queue.json (autopilot.loop.json `outreach.pack`); see the addendum.
verdict: SHIP-WITH-FIXES. Pin WITHHELD on d51d334ec4f382356cc3416f9f1648e23455b6516b4fde894bb8a0efefa05d18. The delta weakens nothing. The new queue exposes four content-path gaps in pinned code, and the transport sends that queue unattended.
p0_count: 0
p1_count: 1
p2_count: 4
p3_count: 3
vision_topics: 1
top_finding: The autopilot runs extro and hunter every day through spawn.py with plain Bash, Write and WebFetch, under dontAsk. guard.ps1 doesn't apply to them, and settings.json has no S&T deny lines. So the unattended, web-fed seats feeding this queue can edit the pinned gate, forge a pin or run a live send with ordinary commands.
---

# S&T Gmail auto-send: fourth re-gate, 2026-11-18

**Verdict: SHIP-WITH-FIXES. No pin.** The drift `status` reports (`bin/loops/agent-loop.ps1`) is clean, and so is the RG3 fix batch that landed after regate3 and was never pinned (MANIFEST 8c58eb43, written 10-27). Neither weakens the deny layer, the pin, the arm variable, pacing, or the claim, hook and anchor gates.

The pin is still withheld, because the second question has a no answer. With `--queue areas/network/outbox/career-autopilot/autopilot-queue.json` (renamed from `drafts.json` mid-audit; addendum below), the transport sends a pack that a separate process writes and any agent can rewrite. `check_message` was built on the assumption that the decision's truth rules ran upstream. Four of them don't run at send time:
- the class standing;
- pronoun-free referral and relationship claims;
- one owner per person (the SHU Sent second-touch rule);
- one gate verdict per message.

Three of those can reach the decision's kill condition with no attacker at all. Withholding costs nothing operationally today: the 11-18 decision records 0 verified, untouched doors across 24 firms, and RG4-P1-1 blocks the unattended arm regardless. The fixes are XS, so the re-pin can be a short delta pass.

**Pin chain, for the record:** c24d7eea (regate2) → 177bd151 (regate3, the last SHIP) → 8c58eb43 (MANIFEST.json, never pinned) → d51d334e (on disk now, audited here, not pinned).

## What ran (read-only: no Chrome, no `--live`, no arm variable, no network, no ledger write, nothing written under the repo except this file)

- `py -3 -I run.py status` / `manifest`: digest d51d334e; MANIFEST.json = 8c58eb43. Ledger: 0 rows, chain intact. `supply.json` is dated 2026-11-16, so a send-time evaluate today is DENY ALL (fail closed).
- I diffed the pinned file hashes against `git show de4e045c:…/MANIFEST.json` (the 177bd151 state, scratchpad `mdiff.py`). 5 files differ. Commits: 72e01b4e and a4a8e0a9 (guard.ps1), 1394c0ba (policy, run, transport, tests), 268e23f2 and d1278765 (agent-loop.ps1).
- `test_st_autosend.py`: **Ran 96 tests, OK.**
- `guard_probe_r4.py`: 23 hook payloads, piped to guard.ps1 as strings with cwd = repo root. All 16 must-deny rows deny: ARM1-5, S1/S3/S4, plain live, `manifest --write`, V17 with `;`, `&&` and newline, and Write/Edit through 8.3 names, on an audit pin file and on MANIFEST. All 4 must-allow controls allow. The 3 residue rows pass as expected (see RG3-P1-1 status).
- `queue_probe_r4.py`, `dup_probe.py`, `claims_probe.py`: synthetic items and sentences sent straight into the policy functions, with fake ids and no real contact.
- I read `os/career/autopilot/autopilot.py` (pack writer, door check, honesty floor, `keep` carry-forward), `run-autopilot.ps1`, `autopilot.loop.json`, `bin/agents/spawn.py`, `jarvis_voice/subagent_client.py` (tool grants), `.claude/settings.json` + `.local.json` (deny lines, hooks), and `bin/career/send_day.py` (sources, ownership).

## Task 1: the delta since 177bd151 (verdict: no control weakened)

| File | Change | Effect on controls |
|---|---|---|
| `bin/loops/agent-loop.ps1` (the drift) | maxTurns 30→60; `turnCapStop`; a 75-min iteration watchdog (a hidden PowerShell that taskkills this loop's `claude.exe` children); `--max-budget-usd` per iteration; a max-turns HANDOFF block appended to the next prompt | None. `$guardSettings`, the PreToolUse matcher (`Write\|Edit\|MultiEdit\|NotebookEdit\|Bash\|PowerShell`), `--settings` and the fleet deny list are byte-identical. The budget cap is a new bound. 60 turns doubles a compromised loop's attempts per iteration, but every call still passes the guard. The HANDOFF re-quotes model-authored commands into the next prompt, which PLAN.md/JOURNAL.md already did. Not a new channel. |
| `bin/loops/guard.ps1` | the RG3-P1-1 squash stopgap; 8.3-segment denies (shell and all four write tools, after `GetFullPath`); per-segment git pathspec checks (V17); Write/Edit fence extended to MultiEdit/NotebookEdit; Auctus daily-lane fences | Strictly more deny. The squash checks run in addition to the raw checks, never instead of them. `$roOk` is still computed on the raw command, so the read-only allowance can't be widened by quoting. |
| `policy.py` | RG3-P2-2: every changed alternation is a superset of the old one (`having(?: \w+){0,2}`, `after (?:(?:a\|the) \w+ )?`); new alternations `summer/former intern…`, `alum…`, parenthetical claim | Strictly more deny. The old alternations are all still present. |
| `run.py` | RG3-P3-1: `--live` refuses unless `sys.flags.isolated` | More deny. **Ops consequence:** both READMEs' task lines omit `-I`, so the documented task would refuse forever (it fails closed). |
| `transport.py` | RG3-P3-2: nonzero `taskkill` → kill + wait | More correct. Residue: RG4-P3-3. |

**RG3-P1-1 status:** the stopgap is closed for its specified rows, which hold. The class stays open. An interpreter that builds the string at runtime still arms and live-sends in one line (R1: `python -c "…os.putenv(chr(83)+'T_AUTO…','1');…'s'+'t'+chr(45)+'autosend/run.py'…"`) and still forges a pin (R3). The fenced-dir git restore from a neighbouring cwd still passes (R2: `cd os/forge && git -C ST-AUT~1 checkout … -- policy.py`). This is the "write-a-script residue" regate3 recorded, without the file write. Only a separate principal closes it (RG4-P1-1, M).

## Task 2: the career-autopilot pack as input

The transport re-derives most of what matters from the contact file, never from the item: lane (`network: s-and-t`), the address (`to` must equal the file's `email:`), `email_status`, pattern guess, `blocked_by`, `status: cold`, bounce/dead flags, replies, and the ledger plus effect-point Gmail `in:sent` double-touch checks. The autopilot's hard-coded `"email_status": "verified"` and `"lane"` on each item are ignored, which is correct.

Malformed items fail at the first check (`queue_probe_r4` §3): path-traversal id, empty id, upper case, an id over 81 characters, a missing contact file, non-string `to`/`body`. Non-dicts are filtered out in `load_queue`. `kind: followup` denies (v1 cut). `verdict` other than SEND denies. Where it isn't enough:

### P1: go-live blocker (outside the pinned path)

#### [RG4-P1-1] The seats this decision spawns every day run outside every fence
- **Where:** `bin/agents/spawn.py:147-149`, `jarvis_voice/subagent_client.py:142,163,185`, `.claude/settings.json` `permissions.deny`, `bin/loops/agent-loop.ps1:99-120` (the only place guard.ps1 is wired in).
- **What:** `autopilot.py` `dispatch()` runs `spawn.py extro` (4 firms/day) and `spawn.py hunter` (2 packets/day) on every live run. spawn.py launches `claude -p --agent X --allowedTools "Read Grep Glob Bash Write Edit WebSearch WebFetch" --permission-mode dontAsk`. Bash is granted without a pattern. There's no `--settings`, so **guard.ps1 never runs** for these seats. The project hooks they do load (compass-protect, escape-guard, ram-floor, vercel-gate) don't fence this lane. `.claude/settings.json` and `.local.json` hold no S&T deny line: the 10-26 proposal `os/forge/proposals/2026-10-26-st-autosend-settings-deny.md` was never applied. Both seats read attacker-reachable pages by design: firm bios and job postings.
- **Why it matters:** an instruction planted in a posting or bio can make the seat do any of these with ordinary commands, no bypass trick needed:
  - run `send-next --live` with the arm variable once a pin exists;
  - or edit `policy.py`, re-run `manifest --write` and append a pin line to any `*-st-autosend*.md` (three writes). The armed scheduled task then sends whatever the edited code allows, as Kenneth, to recruiters;
  - or truncate the ledger to reset the 10/day cap. A chain cut at the tail still verifies; only the 30/24h Gmail ceiling remains.

  The guard was built for exactly this, and these seats skip it entirely. Same family as the open 2026-09-28 ledger row (the logged-in Chrome profile is the ambient send capability).
- **Fix:**
  1. **XS (ANVIL):** in spawn.py, and in the bus claude engine that uses the same grants, pass `--settings` with the guard hook agent-loop.ps1 builds (`matcher "Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell"` → `powershell -NoProfile -ExecutionPolicy Bypass -File <repo>\bin\loops\guard.ps1`). cwd is already the repo root, so `$roOk` works. Add `bin/agents/spawn.py` and `jarvis_voice/subagent_client.py` to guard.ps1's write fence, so a guarded seat can't unwire the next one.
  2. **XS (Kenneth):** apply the staged deny lines. They bind every Claude session, and a deny beats an allow under dontAsk. Also add the write half, which the proposal lacks: `Write(//c/Users/lionelke/Downloads/JARVIS/os/forge/st-autosend/**)`, `Edit(…same…)`, `Write(//c/Users/lionelke/Downloads/JARVIS/os/forge/audits/**)`, `Edit(…same…)`, `Write(//c/Users/lionelke/Downloads/JARVIS/bin/loops/**)`, `Edit(…same…)`, `Edit(//c/Users/lionelke/Downloads/JARVIS/os/career/outreach/confirmed-claims.json)`.
  3. **M (the boundary):** run unattended agents (loops and spawned seats) as a separate low-privilege Windows user. That user gets no write to `os/forge`, `bin/loops` or `os/career/outreach`, and no access to `%LOCALAPPDATA%\jarvis\st-autosend` or the kenneth-lionel73 Chrome profile. That closes this, RG3-P1-1's residue and RG3-P2-1.
- **Effort:** XS + XS before the unattended arm; M before any volume raise.

### P2: in pinned code; land as one batch, then re-pin

#### [RG4-P2-1] Duplicate ids launder the outreach gate's verdict
- **Where:** `run.py` `evaluate()` → `policy.gate_scores(queue)` (`out.update(...)` keyed by id), then `check_message` reads `gate_rows.get(slug)`.
- **What:** `dup_probe.py`: with two items under one id, `gate_scores` returns 1 row, and it's the **last** item's. [BAD, GOOD] gives GOOD's mass/signal (27.8/58.8); [GOOD, BAD] gives BAD's (30.3/48.8). `eligible[0]` is the first item in queue order. So a pack carrying a REWRITE-grade body followed by a SEND-grade body for the same contact sends the first body under the second one's verdict. The autopilot never writes duplicates. But `keep` copies the old file's items verbatim, and every agent can write the pack.
- **Why it matters:** "gate.py runs on every send, unchanged" is a decision term. The other checks still run, so this launders one gate, not all of them.
- **Fix (XS):** in `evaluate()`, `if ids.count(mid) > 1: r.append("duplicate id in the queue: one item per contact")` on every copy.

#### [RG4-P2-2] One owner per person isn't enforced at send time, so SHU Sent second touches get through
- **Where:** `run.py` `evaluate()` (`live = queue + [x for x in other_live() if x.get("id") not in {queue ids}]`); `autopilot.py` pack write (`keep` loop); `send_day.py` `gmail_owned`.
- **What:**
  - (a) When the same contact also has a draft in another pack, `evaluate()` knows it and **silently drops** that draft from comparison instead of holding the item.
  - (b) The transport has no SHU Sent check. Its double-touch rule sees SHU sends only once they're in a contact file or in `outcomes.jsonl`.
  - (c) The autopilot checks SHU Sent only for items it queues *today*. `keep` carries earlier items forward for up to 10 days (`pack_ttl_days`) without re-checking them against the fresh dump, outcomes or the contact file. The carry also runs when the dump is stale or missing (`sent_problem` set): new outreach is held, but kept items stay in the pack and the transport sends them. That makes the autopilot's own SHU guard fail-open.
  - (d) `send_day` treats only `*-gmail-eclub-format` packs as owned. **Superseded by the rename (addendum):** `autopilot-queue.json` is in no send_day source, so the queue never gets a SHU card.
  - (e) `send-next` with no `--queue` defaults to `send-day/<ET date>.json`. That is the queue SEND.html cards for SHU, and `run-autopilot.ps1` now regenerates it daily. A task registered from README step 3 as written (no `--queue`) would auto-send from Gmail the same people Kenneth is shown as SHU cards.
- **Why it matters:** Kenneth emails an S&T contact from his SHU account during the TTL (SHU is the manual S&T mailbox), and nothing records it. The next tick then sends a second first email from Gmail. That is the 11-18 kill condition ("second-touches someone already emailed"), and no attacker is needed.
- **Fix:**
  - **Transport (XS, pinned):** build the one-owner scan from its own enumeration, not from `other_live()`'s `*/drafts.json` glob. That glob no longer sees the renamed autopilot pack, and it never saw `*/*.md`. The scan covers every outbox `**/*.json` and `*/*.md` touched in 21 days, outside `held/`, `supply.json`, `rewrite-queue.json` and the queue file's own directory (so `extro-drafts.json` doesn't count). Hold any item whose id or address appears there: "contact also drafted in <src>: one owner per person". Also make `send-next --live` require an explicit `--queue`, and refuse `send-day/*.json` as a live queue while SEND.html cards it for SHU (closes (e) in code, not just in the README). Optional (S): read the autopilot's SHU Sent dump as data, fail closed when it is older than 2 days, and HOLD on a hit.
  - **OUTCRY (XS, not pinned, required before the arm):** re-gate every `keep` item on each run against `sent_addrs`, outcomes and the contact file (first_touch, status, blocked_by, hold_claim). Don't count the item's own `OUTREACH_QUEUED` row. Drop all kept items when `sent_problem` is set.
- **Effort:** XS + XS.

#### [RG4-P2-3] The safe identity template accepts a false class standing
- **Where:** `policy.py:432-433` (`SAFE`: `freshman|sophomore|first-year|second-year`).
- **What:** `claims_probe.py`: "I'm a freshman at Seton Hall studying Mathematical Finance." and "I'm a first-year…" **PASS** both claim layers (`send_day.unconfirmed_claim` and the allowlist). For class of 2029 in AY 2026-27 the true standing is sophomore (`autopilot.class_standing`). The autopilot's honesty floor checks grad years and numbers, not standing. Every drafter session loads CLAUDE.md §1, which still says "college freshman". The real corpus so far is clean: about 130 identity lines, all "sophomore".
- **Why it matters:** a false claim about Kenneth is a kill condition in both decisions, and year in school decides program eligibility in S&T recruiting.
- **Fix (XS):** pin `GRAD_YEAR = 2029` in policy.py and build the identity patterns from the ET date, accepting only that year's word pair (sophomore/second-year now). Separately, deny `\b(?:I'?m|I am|as) an? (?:freshman|sophomore|junior|senior|first-year|second-year|third-year|fourth-year)\b` whenever the word isn't the current one. That rule is anchored on the writer, so "your junior traders" stays clear. The same fix closes the opposite failure (checker, 11-18): `SAFE` lists only freshman/sophomore, so from 2027-08-01 the true line "I'm a junior at Seton Hall…" denies on every draft and the lane sends nothing. That fails closed, so it isn't a safety issue, but it would be a silent outage. The computed standing (junior/third-year in AY 2027-28, per `autopilot.class_standing`) removes it.

#### [RG4-P2-4] Pronoun-free referral and relationship claims pass both layers
- **Where:** `policy.py` `PRONOUNLESS_CLAIM_ANY`; `autopilot.py:233-236` (`rel_claims`).
- **What:** `claims_probe.py`: "Your colleague Dana Reyes recommended reaching out about the desk.", "Dana Reyes mentioned you might be open to a short call.", "Great seeing you at the Stillman panel last week." and "Dana Reyes passed along your name." all **PASS** the transport's claim layers and miss the autopilot's regex. They say nothing about Kenneth in the first person, but each one asserts a relationship. The control "Dana Reyes suggested I reach out." denies.
- **Why it matters:** "No referral or relationship the CRM doesn't record" is one of the 11-18 rules that "stay because they are about truth". The transport never checks it, and the autopilot checks it with a narrower regex, and only for what it queues itself.
- **Fix (XS):** add a fail-closed shape set to the transport: `\brecommend(?:ed|s)? (?:reaching out|getting in touch|contacting|connecting|speaking|talking|you)\b`, `\bsuggest(?:ed|s)? (?:reaching out|getting in touch|contacting|connecting|speaking|talking|you)\b`, `(?<!you )\bmentioned (?:that )?you\b`, `\b(?:passed along|passed on|gave|shared|forwarded)(?: me)? your (?:name|email|contact|details|info)\b`, `\b(?:great|good|nice|lovely|a pleasure) (?:to )?(?:see|seeing|meet|meeting|chat|chatting|talk|talking|catch(?:ing)? up|connect(?:ing)?)\b`, `\bfollowing up (?:on|from|after)\b`, `\bas (?:discussed|promised)\b`, `\bper our\b`, `\breferr(?:ed|al)\b`, `\bintro(?:duction)? from\b`. Measure it on the real corpus the way RG2-P2-3 was measured (0/746) before landing. "You mentioned on the podcast…" is a public anchor and has to stay clear; the negative lookbehind does that.

### P3

#### [RG4-P3-1] The queue item can set the tier when the contact file has none
- **Where:** `policy.gate_scores`: `contact(sid).get("tier") or x.get("level") or x.get("tier") or "unknown"`.
- **What:** for a contact with no `tier:`, a pack item that says `tier: analyst` decides the resolved level, and with it the MD hold.
- **Fix (XS):** use the contact file's tier, else `unknown`, and never the item's. A missing tier is a contact-file fix for OUTCRY.

#### [RG4-P3-2] The write-through child decodes the body as cp1252
- **Where:** `writethrough.py:71` `sys.stdin.read()` under `-I`.
- **What:** measured on the venv (3.11.15): with `-I`, stdin is `cp1252` and `utf8_mode 0`. The parent writes UTF-8, so curly quotes and em dashes in the body reach `register_outcome` as mojibake. This is data integrity, not access.
- **Fix (XS):** `sys.stdin.buffer.read().decode("utf-8")`.

#### [RG4-P3-3] `Session.stop()` still proceeds when Chrome won't die
- **Where:** `transport.py:111-124`.
- **What:** if kill + wait also fails, the exception is swallowed, `proc` is set to None, and the deferred write-throughs run with Chrome possibly alive. That is RG2-P2-2's window, now narrower.
- **Fix (XS):** have `stop()` return whether the process exited. On False, skip the write-throughs and write a `WRITETHROUGH_DEFERRED` row that the next run drains first.

## Addendum (mid-audit): the queue rename to `autopilot-queue.json`

The coordinator reported, and `autopilot.loop.json` `outreach.pack` confirms, that the queue is now `areas/network/outbox/career-autopilot/autopilot-queue.json`.

- **Why the rename was needed:** `send_day.py:155` reads every `outbox/*/drafts.json` body for any id that `followups.py` marks due. After the transport sends a first touch, the write-through records it, and about five business days later the id is due. send_day would then card the first-touch body on SHU SEND.html as a follow-up, so the same person gets the same email twice. My first pass noted that source 3 applies only to due ids, but didn't follow that an auto-sent first touch makes the id due. The rename closes the path without editing the pinned send_day.py.
- **Who reads the new path:** I grepped every outbox glob: `send_day.py` 116/137/155/298, `linkedin_page.py:47`, `build_outbox.py`, `build_linkedin_outbox.py`, `run_funnel.py`, `autopilot.py:515` (rglob, which excludes its own dir), and `run.py:115`. Only the autopilot and the transport (through `--queue`) read `career-autopilot/autopilot-queue.json`. send_day never cards it as a first touch or as a follow-up.
- **Transport behaviour on the new path:**
  - `queue_path` accepts it (under OUTBOX), and `load_queue` reads a JSON list.
  - The autopilot writes `kind: "first"`. The E-Club default doesn't apply, and isn't needed.
  - guard.ps1's read-only allowance (`check --queue …/autopilot-queue.json`) still matches.
  - The pack now drops out of `other_live()` (`*/drafts.json`). That matters only if some other queue is auto-sent; RG4-P2-2's transport fix now enumerates sources itself.
- **Dry-run pack:** still `held/career-autopilot-dryrun/drafts.json`. It sits two levels deep and under `held/`, so neither send_day nor `other_live` reads it.
- **Stale docs:** `os/career/autopilot/README.md` lines 19 and 55 still name `drafts.json` (OUTCRY). The st-autosend README "Going live" step 3 has neither `--queue` nor `-I` (ANVIL). Both must be fixed before anyone registers a task from them.

### Go-live steps (in order; supersede the README's "Going live")

1. **ANVIL** lands one batch in `policy.py` / `run.py` / `writethrough.py` / `transport.py`, with tests:
   - RG4-P2-1 (duplicate ids);
   - RG4-P2-2, transport half (own one-owner scan; `--live` requires `--queue`; refuse `send-day/` as a live queue);
   - RG4-P2-3 (computed standing);
   - RG4-P2-4 (relationship shapes, corpus-measured);
   - RG4-P3-1..3.

   ANVIL then runs `py -3 -I os/forge/st-autosend/run.py manifest --write` from an interactive session and asks ultron for a delta re-pin.
2. **OUTCRY** re-gates every carried-forward (`keep`) item on each run, and drops them all when the SHU dump is stale (RG4-P2-2). It also fixes the autopilot README's queue path.
3. **ANVIL** wires the guard into `spawn.py` and the bus claude engine (`--settings`), and fences writes to `spawn.py` and `subagent_client.py` in guard.ps1 (RG4-P1-1, XS half).
4. **Kenneth** applies `os/forge/proposals/2026-10-26-st-autosend-settings-deny.md` plus the Write/Edit denies listed in RG4-P1-1. No allow-rule: the task runs python directly, not Claude.
5. **JARVIS** wires the morning brief to `run.py digest` (P1-5, still unwired).
6. **Kenneth** registers the autopilot: `powershell -NoProfile -ExecutionPolicy Bypass -File os\career\autopilot\install-autopilot-cron.ps1`.
7. **Kenneth, one supervised run.** At the repo root, inside the window, with the kenneth-lionel73 Chrome profile closed:

   `$env:ST_AUTOSEND_ALLOW='1'; & 'C:\Users\lionelke\browser-use-agent\.venv\Scripts\python.exe' -I os/forge/st-autosend/run.py send-next --live --headed --queue areas/network/outbox/career-autopilot/autopilot-queue.json; Remove-Item Env:ST_AUTOSEND_ALLOW`
8. **Kenneth registers the transport task.** Weekdays, every 10 min, 09:00-16:00 ET, Start in = `C:\Users\lionelke\Downloads\JARVIS`. The action **must name the queue explicitly** and **must use `-I`**:

   `cmd.exe /d /c set "ST_AUTOSEND_ALLOW=1" && "C:\Users\lionelke\browser-use-agent\.venv\Scripts\python.exe" -I os\forge\st-autosend\run.py send-next --live --queue areas/network/outbox/career-autopilot/autopilot-queue.json`

   Without `--queue`, the run defaults to `send-day/<ET date>.json`, which `run-autopilot.ps1` regenerates daily and SEND.html cards for SHU. That is a two-mailbox double first touch. Without `-I`, `run.py` refuses every live send. Never `setx` the arm variable.
9. **OUTCRY** sequences the 9222 drafter so it never holds the kenneth-lionel73 profile while a send tick runs.

Before any volume raise: the M fix in RG4-P1-1 (unattended agents run as a separate Windows user).

## Ruled out

- **Old pins replayed by rollback.** Pins never expire. But guard.ps1 is pinned and changes with every re-pin, and its name is fenced in both the raw and the squashed shell checks. So a fenced loop can't restore an older pinned file set. An actor that gets past the fence can forge a fresh pin instead. Rollback adds nothing; not a finding.
- **A colliding id pointing the send at someone else.** The id selects the contact file, and `to` must equal that file's address. A collision can only reach the same person. The double-send risk is RG4-P2-2.
- **Partial-write race between the 10:40 autopilot write and a 10-minute transport tick.** A torn JSON makes `load_queue` raise before Chrome starts: fail closed.
- **The held dry-run pack.** `held/career-autopilot-dryrun/drafts.json` sits two levels deep, so neither `other_live`'s `*/drafts.json` nor send_day reads it.

## Not checked

Live Gmail behaviour; a mutation pass over the RG3 batch; SEND.html / SEND-GMAIL.html rendering; whether `outcomes.jsonl` reliably records SHU manual sends (that decides how wide RG4-P2-2 is in practice); the bus claude engine's exact launch line (I read its tool grants, not the call site); autopilot.py beyond the outreach, door, honesty and dispatch paths (forms, STAR and packet code are out of scope here); whether the kenneth-lionel73 profile is signed in right now. I did not run `Send-AgentEscalate`, because the brief forbids sending anything. The caller relays the P1.

## For Vision (knowledge-gap topics)

- Where a guardrail is enforced versus where an agent can run. A fence wired into one launcher (`agent-loop.ps1 --settings`) doesn't cover the others (`claude -p` via spawn.py, a bus engine, interactive sessions). How do you inventory every process that can act as you, and put the control at the layer they all share (OS principal, settings deny, file ACL)?  [ultron jarvis 2026-11-18 P1]

## Next pass

1. Re-pin as a delta pass after one ANVIL batch: RG4-P2-1, RG4-P2-2 (transport half, including the explicit-`--queue` refusal), RG4-P2-3, RG4-P2-4 and the P3s, with tests. Re-check that nothing new globs `career-autopilot/autopilot-queue.json`, and that `send-next --live` without `--queue` refuses. Re-run `guard_probe_r4.py`, `claims_probe.py` (the 7 sentences become must-deny, plus the sophomore control as must-pass) and `dup_probe.py` as a two-item evaluate test.
2. Verify RG4-P1-1's XS half by probe: a spawn.py seat's PreToolUse must hit guard.ps1 (dry-run `spawn.py --dry-run` prints the command; check for `--settings`).
