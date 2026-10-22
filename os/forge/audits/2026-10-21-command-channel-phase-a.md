---
agent: ultron
mode: audit
surface: jarvis
date: 2026-10-21
scope: os/forge/command-channel Phase A (approvals core, actions ledger + importer, lane kill/caps, urgent-ping policy + staged agent_bus.py hunk, Class C morning brief), pre-gate before Phase B wires Teams, the cockpit queue or any executor. Read-only on code; probes ran against a scratch JARVIS_CC_STATE.
p0_count: 0
p1_count: 3
p2_count: 7
p3_count: 6
vision_topics: 2
top_finding: The approval gate binds the bytes correctly but does not authenticate the approver. decide() trusts the approver and tenant its caller asserts, and claim() trusts approval files on disk. Probed, any same-user process can approve, or forge a whole approval, and the ledger then records the send as "aad:<Kenneth>".
---

# Command channel Phase A: security audit, 2026-10-21

## Verdict

**Phase A as staged: SAFE TO KEEP STAGED, NOT SAFE TO WIRE.** Nothing is installed or live, and I verified that. `%LOCALAPPDATA%\jarvis\command-channel` does not exist, `jarvis_voice/cc_ping.py` is absent, `agent_bus.py` has 0 `cc_ping` references, and the `JARVIS-CommandChannel-MorningBrief` task does not exist. That is why there are zero P0s.

The hash binding is sound. The canonical envelope, re-canonicalization on decode, the hidden-character escape, the injective render and the closed per-channel schemas all held under my probes, and I found no way to make the card show one set of bytes while the executor gets another.

The weaknesses are elsewhere, in three places:
- **Who** is approving. Nobody is authenticated (P1-1).
- **The cap.** It is checked before it is counted (P1-2).
- **The monitoring the decision relies on.** The brief can't show every send (P1-3).

All three P1s and the P2 preconditions below block Phase B. None of them blocks keeping Phase A staged.

**agent_bus.py hunk: SHIP-WITH-FIXES.** The insertion point is correct: method level, after the dashboard block, wrapped in an exception handler, and it never blocks delivery. P2-6 (dedupe and quiet-hours scope) lands first, because the hunk turns 4 months of bus noise into pages.

**Brief assembler: OK on-box. It must not reach Teams while Teams is on SHU** (P2-7).

## Pinned hashes audited (recomputed live by Ultron; `sha256sum -c MANIFEST.sha256` all OK)

| File | sha256 | vs dispatch |
|---|---|---|
| MANIFEST.sha256 | bc6b24cf310875e2cb250ae7f51e850e0f7977b646167a111c04e9f8366b3898 | match |
| apply.py | 6cb3fd520f67faf2df8fe207f85226d8dbddfdea4107d950de8c26c1575a5674 | match |
| src/command_channel/approvals.py | 6d5a03a19abe3d748c64212ee6e08c006bf992aa3b5874fb87c726aba90004a5 | in manifest |
| src/command_channel/lanes.py | 697a56ec968c8e44082c97215416bc9297af76808fcf1d8b1e8dff3e02f1ebe3 | in manifest |
| src/command_channel/ledger.py | 24b82044d1f72b3ad055ddc2b6a8e5b27f46edd79158bb3644f3498e3a3f2ef7 | in manifest |
| src/command_channel/ping.py | e4d3b142be80cb6efcdaad40ccc394c0a5b0022f99ce8510b3396013677a8ac4 | in manifest |
| src/command_channel/brief.py | 8b0fd7a9b6d8190576d6ea351912424aa667faadc441ee0a115e677b8b020089 | in manifest |
| patches/agent_bus.py.hunks | ed879714f8caceec9c541199b51d99fc02dee706e31264a2203dbd943eb7b469 | in manifest |
| config/ping_policy.json | b61bc47491ebf83d78e9a4fe051b4bfa4fc2ef8499d06886b722aa05abd0ba1d | in manifest |

Suite: **128/128 OK**. Mutation: **41/41 killed** (both reproduced, `python -I -B`, scratch state). None of the 41 mutants covers the gaps below, so the new tests listed under each fix are what proves them.

## Scope

**In scope:**
- Everything under `os/forge/command-channel/`.
- The `_handle_escalate` target in `jarvis-voice/jarvis_voice/agent_bus.py`.
- The governing decision `decisions/2026-10-21-send-authority-override.md`.
- Consistency with my own 10-21 rulings: off-box state classes, remote floor + SHU, send_cdp.

**Probes:** `scratchpad/probes/probe.py`, run against a temp `JARVIS_CC_STATE` with fake tenant and approver GUIDs.

**Not touched:** the real state dir, apply, scheduling, the network.

## Threat model

1. **A goal-seeking fleet agent with Bash, running as Kenneth.** This is the realistic adversary. Concretely, it is an extro/apex/hermes run whose task is "get these replies out", or one carrying injected text from a scraped page or an inbound email. It doesn't need to be malicious. It only needs to find `approvals.decide()` and call it, which is a one-liner.
2. **A plausible inbound sender against the auto-reply lane.** This is the Adversary seat's own framing on the board record. A scheduling email that steers the reply. The reply goes back to the sender, so the reply itself is the exfiltration channel.
3. **Operational self-harm.** Concurrent executors, a missed 06:15 run, a cleanup script deleting a `.kill` file, a restore wiping state. Any of these silently breaks a ratified guardrail, and on LinkedIn the kill is **permanent**.
4. **A SHU tenant admin or records holder.** This is the accepted residual from today's SHU ruling. Anything rendered into Teams lands in a university's eDiscovery.

---

## Findings

Severity is ranked as "if Phase B wired this build as-is". Nothing here is exploitable today, because nothing consumes it.

### P1: fix before Phase B wires any surface or executor

#### [P1-1] Approvals are not authenticated: decide() trusts the caller, claim() trusts files on disk
- **Where:**
  - `approvals.py:400-473`: approver_id, tenant_id and surface are plain arguments.
  - `approvals.py:515-552`: claim reads status plus the `.decided` marker plus `item.decision`, all of them same-user-writable JSON.
  - `approvals.py:58`: SURFACES is a comment-level contract.
- **What:** stark's Q1, confirmed and worse than asked.
  - **Probe P1:** a process read `config.json`, called `decide(id, sha, "approve", <approver from config>, <tenant from config>, "teams")`, and got `approved`.
  - **Probe P2:** with no decide() call at all, I wrote an item JSON (status `approved`, `decision.sha256` = the recomputed hash) and a `.decided` marker. claim() returned the payload `'attacker text'` with `approved_by = aad:<Kenneth's oid>`.
  - The hash binding guarantees **what** was approved. Nothing establishes **who** approved it. The "no decide/claim subcommand" choice in `cli.py:3-5` is a convention, and `import command_channel.approvals` sidesteps it.
- **Why it matters:** an agent can launder its own action into "approved by Kenneth" in the hash-chained ledger and in the morning brief. That breaks the decision's "Only Kenneth's AAD identity can approve" and corrupts the audit trail that the kill conditions are judged against.
- **Ceiling, stated so nobody over-trusts the fix:** on one Windows user account, no in-process check stops code that is deliberately written to forge state. The minimum fix raises the bar from "call a function" to "steal a second factor".
- **Fix, Phase B minimum (S):**
  1. **Step-up on every approve and every edit, from every surface, not only SHU.** decide() takes `step_up` (a 6-digit TOTP) and verifies it in-module against **the same seed and the same persisted single-use counter** as the teams_channel window TOTP. A code that unlocked the Teams window can't also approve. The approval record stores the consumed counter step, and the ledger line becomes `approved_by: aad:<oid>` plus `note: totp-step=<n>`. A same-user forger now has to read the seed. That's a deliberate act, not a goal-seeking slip.
  2. **Seed location.** Keep the seed out of the repo, DPAPI-wrapped, at a path the guard denies.
  3. **Guard.** `bin/loops/guard.ps1` and agent settings deny Read, Write and Bash references to `%LOCALAPPDATA%\jarvis\command-channel\` and the seed path for every agent. Today there is no coverage: grep finds 0 hits in guard.ps1 and 0 in `.claude/`.
  4. **claim() re-verifies the step-up evidence.** The counter step in the marker must be ≤ the persisted counter, and it must be unique across approvals. A forged marker then also needs a forged counter file.
- **Fix, before day 30 or any cap raise (M):** principal separation. A dedicated local Windows account owns the state dir, the TOTP seed and the executors, with NTFS ACLs that deny Kenneth's interactive token write access. Surfaces call it through a local pipe. This is the only real boundary on this box. Do it before LinkedIn volume grows, because LinkedIn's kill is permanent.
- **Tests to add:** decide without step_up refuses. A reused counter refuses. A window-unlock code refuses as an approval. claim() on hand-written item and marker files refuses.
- **Effort:** S (step-up + guard), M (principal separation).

#### [P1-2] The cap is check-then-act: concurrent executors exceed it and trip the permanent LinkedIn kill
- **Where:**
  - `approvals.py:542-550`: claim() runs `lanes.check()` and takes the claim marker.
  - `approvals.py:562-566`: the CLICKING row the cap counts is only appended later, in execute().
  - claim() is public, so an executor can call it and never write CLICKING at all.
  - `lanes.py:219-227`.
- **What:** **Probe P3.**
  - At 4/5 LinkedIn actions today, three interleaved claims were all granted.
  - After their CLICKING rows landed, the count was 7/5, check() tripped the lane, and the kill file reads `permanent= True`.
  - Anything that calls claim() and does the side effect itself is invisible to the cap entirely.
- **Why it matters:** "any day exceeding the cap" is a ratified kill condition, and on LinkedIn it is a permanent revert. A race in our own executor would end the lane and overshoot the "never exceed his manual volume" baseline on the one channel the board warned about.
- **Fix (S):** the check and the count must sit under one lock, and claim() must not be public:
  ```python
  def execute(item_id, side_effect, actor="executor"):
      lane = _read_item(item_id).get("lane")
      group = "autoreply" if lane in lanes.AUTOREPLY else lane
      with c.FileLock(c.sub("lanes") / f"{group}.exec.lock"):
          cl = _claim(item_id, actor)        # lanes.check() runs INSIDE the lock
          ledger.append({**base, "outcome": "CLICKING"})   # counted before the lock drops
      outcome = side_effect(cl)              # slow part outside the lock is fine: CLICKING already counts
  ```
  Rename `claim` → `_claim`. Phase B's policy-approved auto-send path must go through the same execute(), never a second door.
- **Tests to add:**
  - N threads at cap−1: exactly 1 succeeds.
  - A mutant that moves CLICKING after the lock must be KILLED.
- **Effort:** S

#### [P1-3] "SENT AS YOU" cannot show every action, and a missed brief silently drops a day
- **Where:**
  - `brief.py:36`: `SECTION_MAX_LINES = 12`.
  - `brief.py:458-470`: one line per ledger row, so CLICKING and SENT are two lines for each action.
  - `brief.py:460`: a rolling 24h window.
  - `brief.py:160`: each line is clipped to 220 chars.
- **What:**
  - **Probe P9:** 10 auto-replies (the ratified cap) produced 20 rows, and the brief showed **6 of 10**.
  - **Probe P9b:** with the clock at +26h, standing in for a skipped 06:15 run (the box slept), the brief printed **"nothing sent as you in the last 24h"** while the ledger held 10 sends. The installer has no catch-up, which is the same failure as memory's "RandomDelay misses catch-up starts".
- **Why it matters:** the decision says every auto-sent reply and executed LinkedIn action "appears in the morning brief's 'sent as you' section". For Gate 1 that section is the **only** detection mechanism for both kill conditions: an unauthorized commitment, or a reply to an excluded-class or injected message. A monitor that goes quiet exactly at the cap is not a monitor.
- **Fix (S):**
  - Window = **since the last brief's `assembled_at`**, persisted in `<state>/brief/last.json`, with a 7-day fallback. The header names the window.
  - Collapse rows to one line per `approval_id`, showing the final outcome (CLICKING with no outcome → `UNCONFIRMED?`).
  - Exempt this section from `SECTION_MAX_LINES`. Its natural bound is 10 + 5 + the Auctus cap.
  - Show full text, not 220 chars, in the markdown. The card shows recipient + first 200 chars + a pointer.
  - List items stuck in `executing` for more than 15 minutes (the claim→CLICKING crash window).
  - install_brief_task: schedule with "run as soon as possible after a missed start".
- **Tests to add:** 15 actions all visible. A 30h gap is still visible. CLICKING with no outcome is flagged.
- **Effort:** S

### P2: Phase B preconditions

#### [P2-1] The permanent LinkedIn kill is the absence of one file
- **Where:** `lanes.py:96-106` (killed iff `<lane>.kill` exists). `lanes.py:320-322` (clear writes `history.jsonl`, not the ledger).
- **What:** **Probe P4.** `unlink(linkedin-exec.kill)` made `is_killed` return `(False, '')`. A cleanup script, a restore, or an agent tidying the state dir clears a kill that needs a board to clear. The KILL_TRIP row is in the chain, but check() never reads it.
- **Fix (S):**
  - Add `KILL_CLEAR` to `ledger.OUTCOMES`. clear() appends it with its authority.
  - `is_killed` = file present **OR** the last KILL_TRIP for the lane in the verified chain is later than the last KILL_CLEAR.
  - Either source says killed → killed. Chain unverifiable → killed (check already refuses on a broken chain).
- **Effort:** S

#### [P2-2] Ledger truncation verifies clean and resets caps and the ramp (stark Q3)
- **Where:** `ledger.py:130-152`. A prefix of a valid chain is a valid chain.
- **What:** **Probe P6.** Truncating 12 lines to 2 gave `verify() = True, "chain intact"`, and today's LinkedIn count went from 7 to 1. The same move resets `first_live_action()`, which restarts the 30-day ramp. Same-user rewriting of the whole chain is the general case of this.
- **Ruling on Q3: anchor off-box, not "in the brief".** The brief file lives in the same writable state dir, so it anchors nothing.
  - A Class C `cc.py ledger anchor` writes `os/forge/command-channel/anchors/YYYY-MM-DD.json` = `{date, lines, head_sha256}`, and the repo's auto-commit pushes it.
  - This is **allowed under my off-box ruling**. A chain digest plus a count conveys no content and gives no handle to act on, unlike approval ids and hashes, which I denied.
  - Run it at each brief build and on every KILL_TRIP.
  - verify() then also checks `lines >= anchor.lines` and `line[anchor.lines].sha256 == anchor.head`.
  - The brief prints `head8 / lines` too, so Kenneth sees it daily.
  - **Residual:** intra-day truncation between anchors. P1-2's lock plus P2-1 shrink it. The service account (P1-1 M-fix) closes it.
- **Effort:** S

#### [P2-3] `lane enable` accepts any audit file, including the one that blocked the lane
- **Where:** `lanes.py:326-340`.
- **What:** **Probe P5.** `enable("linkedin-exec", "os/forge/audits/2026-10-21-send-cdp.md")` succeeded. That audit says LinkedIn is **BLOCKED**. Any file under either audit dir enables any lane, and later code changes don't re-gate anything. "Nothing goes live before its ultron audit" becomes "before any file exists".
- **Fix (S):**
  - enable() requires a line in the audit, `cc-enable: <lane> manifest=<sha256>`, where the hash equals the current `MANIFEST.sha256`. Store that hash in `.enabled`.
  - check() refuses when the live manifest hash differs: the code changed since the audit.
  - **This audit carries no `cc-enable` line, on purpose.** Nothing is enabled by it.
- **Effort:** S

#### [P2-4] A Gate 1 kill trips one channel; the decision kills the gate
- **Where:** `lanes.py:233-265` (trip and kill_event act on one lane).
- **What:** **Probe P7.** `kill_event("autoreply-email", "injection_reply")` left `autoreply-teams` LIVE. The decision's Gate 1 is "auto-reply as Kenneth (email + Teams chat)", and its kill reverts Gate 1 to drafts-only. The cap is already combined (`lanes.py:217`). The kill should be too.
- **Fix (XS):** in `trip()`, `for ln in (AUTOREPLY if lane in AUTOREPLY else (lane,)): <drop switch + KILL_TRIP>`. Test: an email kill makes the Teams check refuse.
- **Effort:** XS

#### [P2-5] The LinkedIn ratchets are self-attested
- **Where:**
  - `lanes.py:169-186`: `manual_baseline_per_day` is any integer, and `baseline_source` is any string of 10+ characters.
  - `lanes.py:183-185`: `cap_after_day30_decision` is any string.
  - `lanes.py:291-315`: clear accepts any `decisions/` file that mentions "linkedin" and has a later mtime (`touch` satisfies it).
- **What:** the decision says LinkedIn never exceeds "his manual volume", and a kill clears only through "a board". In code, the baseline is a number anyone types, the day-30 raise is a free-text string, and a `/decide` note that mentions LinkedIn in passing clears a permanent kill.
- **Fix (S):**
  - `baseline_source` must be a repo path to a measured log of Kenneth's manual LinkedIn actions, e.g. 14 days of `areas/network/learning/outcomes.jsonl` rows where channel = linkedin. Code computes the baseline as the median per active day and uses it in `min()`.
  - Day-30 raise and kill clear both require a `decisions/` file carrying `**Board:** board/runs/<id>` and `**Ratified by:** Kenneth`. Validate the board run dir exists.
  - Both are also recorded as ledger lines.
- **Effort:** S

#### [P2-6] Ping policy: P0 from anyone breaks quiet hours, and the bus is noisy by history
- **Where:**
  - `config/ping_policy.json:9,21`: `p0-escalation` is a breakthrough rule for every sender.
  - `ping.py:283-294`: no dedupe.
  - The hunk runs on every replayed line.
- **What, measured on `runtime/agent-bus.jsonl`:**
  - **130 P0s in 4 months, 119 from chairman.**
  - The same item was re-escalated daily: "physical_address null Day 17 … Day 23".
  - **14 of them were timestamped 23:00-07:00.**
  - `_read_cursor()` returns 0 on a missing cursor (`agent_bus.py:492-497`). After a restore it replays all 1,259 lines. With the hunk installed, that's 6 pages and then a batch flood.
  - `from` is self-asserted on a bus every agent appends to. The file is git-tracked, so anything that reaches the repo also reaches the bus.
- **Ruling on Q7: do not filter *whether* a P0 is recorded by sender.** A sender allowlist on an unauthenticated field filters honest noise. It authenticates nothing, and it would drop real P0s. Restrict **who can page through quiet hours**, and dedupe repeats instead:
  ```json
  {"id":"p0-security","when":{"kind":"escalation","severity_in":["P0"],"from_in":["ultron"]},"action":"PING"},
  {"id":"p0-escalation","when":{"kind":"escalation","severity_in":["P0"]},"action":"PING","dedupe_hours":24}
  ```
  - Set `breakthrough_rules: ["kill-trip","p0-security"]`. Code adds the `from_in` match.
  - Dedupe on `(from, surface)` per 24h, and on `bus_id` forever, kept in `<state>/outbox/seen.json`.
  - Add a 2/h per-sender cap under the global 6/h.
  - Kill trips stay unconditional. They are code-generated, not bus-borne.
  - Tape rules stay "default, unratified". Kenneth ratifies thresholds before any tape ping goes live.
- **Effort:** S

#### [P2-7] The brief, approval and ping cards carry Class A with no tenant awareness
- **Where:**
  - `brief.py:537-560`: the card holds SENT AS YOU recipients and texts, escalation headlines, chairman flags, inbox and memory lines.
  - `approvals.py:295-384`: the card holds the exact text and recipient, by design.
  - `ping.py:290`: pings carry headlines.
- **Ruling (the brief):** off-box Class A depends on the surface:
  - **Vercel cockpit:** DENY, per my off-box ruling.
  - **Teams on a tenant Kenneth owns:** allowed.
  - **Teams on SHU:** no auto-brief (F4 in the SHU audit), and replies capped at 1,200 chars with PII masked (F7).
  - Today the bot is on SHU. So **Phase B must not push `to_card()` to Teams**. Push the skeleton only: section titles, counts, freshness labels, `source_ts`, ledger `head8/lines`. That's the same allowlist I gave the Vercel cockpit. The full brief stays on box and on the tailnet cockpit.
  - **Is the freshness labelling honest?** Mostly yes. Lane state is read live, every section names sources with mtime/age, KPI shows STALE at 08-17 and Calendar shows MISSING. The exceptions are P1-3 (the window), plus P3-5.
- **Ruling (approvals on SHU):**
  - A hash-honest card must show exact recipient and text, and F7 must mask PII. Both can't hold on SHU. So on SHU, **Teams carries a pointer only**: lane, action type, item id, expiry. It carries **no text, no recipient, no hash**.
  - Kenneth reads the exact bytes on the tailnet cockpit and replies on Teams with `approve <hash16> <totp>`. Since the hash is typed from the render he read, the approval binds to what he actually saw.
  - Full cards on Teams only once an owned tenant exists.
- **Effort:** S

### P3: backlog

#### [P3-1] Combining marks and homoglyphs are not escaped (stark Q5)
- **Where:** `common.py:218` (escape set excludes Mn/Me).
- **Ruling:**
  - Parameters (recipient, URL, identity) are already strict ASCII (`approvals.py:81-86,177-190`), so a homoglyph can't redirect a send.
  - In the body, the recipient sees the same glyphs Kenneth approved. That's WYSIWYG, not a binding failure. Probe P8 confirmed U+0430, U+0336 and U+20E0 pass through visibly.
  - **Residual:** visual tricks inside the body, e.g. U+20E0 overlays and Zalgo stacks.
- **Fix (XS):** escape category Me, and any run of more than 2 consecutive Mn. Add one warning line when a token mixes scripts. Don't escape single combining marks: that would mangle every accented name.

#### [P3-2] Unlocked appends (stark Q6)
- **Where:** `decisions.jsonl` (`approvals.py:390-392`), `history.jsonl` (`lanes.py:268-272`), `outbox/batch.jsonl` (`ping.py:259-264`).
- **What:** Windows "ab" is not atomic across processes, so concurrent writers can tear lines. No gate decides on these files (after P2-1, kill state lives in the ledger).
- **Fix (XS):** wrap in `FileLock`.

#### [P3-3] Callers can backdate ledger rows
- **Where:** `ledger.py:106`, `rec.setdefault("ts_utc", ...)`.
- **What:** a caller-supplied `ts_utc` of yesterday drops a CLICKING out of today's cap.
- **Fix (XS):** reject `ts_utc` more than 5 minutes off `now` unless `source.importer` is set.

#### [P3-4] cc_ping's state dir skips the inside-repo refusal
- **Where:** `ping.py:41-48`.
- **What:** `common.state_dir()` refuses a path inside the repo (`common.py:47-53`). ping's copy doesn't, so a mis-set `JARVIS_CC_STATE` lands escalation headlines in the auto-committed, pushed repo.
- **Fix (XS):** copy the 4-line `relative_to` check into ping.py. It must stay self-contained.

#### [P3-5] Freshness labels say OK on partial or static data
- **Where:** `brief.py:496`. A missing source doesn't affect the label when other lines exist.
- **What:**
  - An OS recap built only from the static `os.json` north star labels OK. Self has zero loops, so its "recap" is a constant.
  - The brief's markdown passes agent-written lines through raw (`brief.py:529`), so a chairman or inbox line can carry `![](https://x/?d=…)`. That's inert until something renders it. The cockpit must render the brief as text, never as markdown.
- **Fix (XS):** label PARTIAL when any non-live source is missing, and NO RECAP when the only source is the manifest.

#### [P3-6] Small correctness items
- **decide() crash window:** a crash between the `.decided` marker and the item write leaves a card that still shows "approvable". It fails closed, but it's confusing.
- **apply.py docstring** says `.pre-teams-front-door.bak`, while the code uses `.pre-command-channel.bak` (`apply.py:24` vs `:49`).
- **Card label:** "From agent" shows a self-asserted slug. Label it "(self-reported)".
- **LinkedIn path regex** accepts dot-only segments (`/in/..`, `/in/%2e%2e`). Reject them.
- **as_identity** is any `IDENTITY_RE` string (stark Q8). Add a per-lane allowlist in `<state>/config.json`, checked at stage time.

---

## Rulings on stark's 9 open questions

1. **Surface-signed proof?** Yes in principle, but Teams can't give one offline. The Bot Framework JWT authenticates the channel, not the activity body, so a stored JWT proves nothing about `{id, sha256, decision}`. The proof decide() demands is the **TOTP step-up** (P1-1), on every surface. Principal separation is the end state.
2. **TTY check in `lane clear`.** It's a speed bump, as stark said. For Phase B: clearing an auto-reply kill needs the same TOTP step-up and is recorded as a `KILL_CLEAR` ledger line (P2-1). The TTY check can stay as an extra.
3. **Anchor the chain head.** Off-box: daily plus on each trip, as `{date, lines, head}` in the pushed repo. The brief alone doesn't count, because it lives in the same writable dir (P2-2).
4. **TextRun and isEnabled on mobile.**
   - **isEnabled is cosmetic and doesn't need to hold.** The disabled Approve carries `{"id","decision":"none"}` and no hash (`approvals.py:347-349,365-367`), and decide() refuses `none`. I verified that in code.
   - **TextRun rendering is a Phase B precondition.** Screenshot a fixture card on Teams desktop, iOS and Android. The fixture must include `\n`, runs of spaces, `<U+202E>` escapes, `* _ [ ] ( )`, `&lt;`, and a 4,000-char field.
   - Every other card element that Teams markdown-parses (FactSet values, TextBlock titles) holds only fixed or regex-constrained values. I checked each one.
5. **Homoglyphs and combining marks.** P3 (P3-1). Parameters are ASCII-only, and the body is WYSIWYG. Escape Me and Mn runs.
6. **Unlocked appends.** P3 (P3-2). Lock them.
7. **P0 by sender?** Don't gate whether a P0 is recorded by sender. Gate the quiet-hours breakthrough to `ultron`, dedupe by `(from, surface)` and `bus_id`, and cap 2/h per sender (P2-6). The data says the real problem is a legitimate sender inflating severity, not a forger.
8. **`as_identity` at claim.** Agreed. Phase B executors must assert the signed-in account before the side effect:
   - Gmail: the compose From account equals `as_identity`.
   - LinkedIn: the logged-in profile URL equals the configured identity.
   - Plus the stage-time allowlist (P3-6).
9. **send_cdp audit done; LinkedIn stays OFF.** Confirmed. Make it structural with P2-3: today the BLOCKED audit itself would enable the lane.

## SHU approval ruling, carried into decide()

From `2026-10-21-remote-floor-and-shu.md`: on SHU, an approval needs `approve <hash8> <totp>`. Today decide() hard-refuses the SHU tenant (`approvals.py:62,417`). That fails closed, but it leaves SHU with no approval path at all. **The SHU refusal stays in BUILTIN_REFUSED_TENANTS for everything that lacks a verified step-up.** It never becomes config-removable.

## What decide() must change before Phase B wires Teams

1. Add a `step_up` argument, verified in-module against the shared single-use TOTP counter. It's required for `approve` and `edit` on every surface. A missing code, a wrong code or a reused step refuses, and the refusal is logged. (P1-1)
2. Treat the SHU tenant as "refused unless step-up verified". Config-refused tenants stay hard-refused. (SHU ruling)
3. A `decide_by_prefix(prefix, …)` entry for the typed reply:
   - **The prefix is at least 16 hex characters, not 8.** Probe P10: 8 hex chars is 32 bits. That's ~5h on one Python core and minutes on a GPU, for an agent grinding a staged payload to collide with a pending item. 64 bits is out of reach.
   - It resolves among pending, unexpired items and **refuses on 0 or ≥2 matches**.
   - Then it runs the full-hash compare.
4. The decided marker and the ledger record the consumed TOTP step. claim() re-checks it against the counter file. (P1-1)
5. On SHU, approval goes out as a pointer card: no text, no recipient, no hash. Kenneth reads the bytes on the tailnet cockpit. (P2-7)
6. `claim` becomes private. Check, claim and CLICKING happen under one lane-group lock inside execute(). (P1-2)
7. A clear (kill switch) is a decision too: step-up, then a `KILL_CLEAR` ledger line. (P2-1, Q2)

## Ruling: five-OS read context for the auto-reply lane

**ANVIL's shape is right: full OS context for DRAFTS only, narrow context for auto-SENT replies. Approved, with four tightenings that make it hold in code rather than in a prompt:**

1. **Narrow means structured, not "less text".**
   - The auto-send composer gets free/busy slots only: no event titles, no attendees, a 10-business-day horizon.
   - It also gets Kenneth's timezone, a fixed signature, and the inbound message, fenced as untrusted data (the hermes-mail nonce pattern).
   - Nothing from memory, the CRM, deals, other threads or the wiki.
   - Calendar titles are Class A: they're other people's meetings.
2. **Separate invocations, with taint.**
   - The auto-send composer is a separate process and model call from the draft composer. A model that has read five OSes can't unread them, and "the same agent with a flag" doesn't count.
   - The context assembler is a closed function with a typed allowlist, and it stamps `context: narrow` on the staged item.
   - Any reply whose context included OS data is DRAFT, whatever its class.
   - The class classifier also runs without OS context. Otherwise an injected email can talk its way into "scheduling".
3. **OS data may gate, never compose.**
   - Deterministic Class C lookups against deals, the CRM and network contacts may move a message toward DRAFT: the Auctus-prospect exclusion, priority contacts, excluded-class keywords.
   - They may never contribute text to an auto-sent reply.
4. **Deterministic egress checks on the outbound bytes, then the lane gate.**
   - Recipient = the DMARC-aligned `From` of the inbound. `Reply-To` must be absent or equal to it. Same thread, no added recipients.
   - The reply carries no URLs, email addresses or phone numbers, has a ≤600-char body, and the only digits are dates and times.
   - A dictionary scan against CRM names, client names and dollar amounts: any hit → DRAFT.
   - The send then goes through execute() under the P1-2 lock with `approved_by: policy:autoreply-<channel>`.
   - That policy-approve function is the most dangerous function in Phase B. It lands in its own audited diff, along with the adversarial corpus run by a non-gated party, which the decision already requires.

## Hash binding: what held (so nobody re-audits it)

- **Canonical bytes:** sorted keys, fixed separators, UTF-8, `allow_nan=False`, no normalization (`common.py:69-73`). Decode re-canonicalizes and refuses on any difference, which rejects duplicate keys and edited bytes (`approvals.py:221-228`). A lone surrogate refuses at stage.
- **One source of bytes:** render, decide and claim all decode the stored `envelope_b64`, the hash covers lane + verb + payload, and claim re-validates the schema.
- **Render injectivity:** the literal `<U+` is escaped, so no input renders like a different input. String-level only: whitespace runs may collapse in Teams, which is not semantic for a body.
- **Overflow:** a field over 4,000 chars disables Approve, and so does a card over 26 KB (`approvals.py:278-285,363-370`).
- **Race and crash behaviour:**
  - decide/claim races are single-winner via O_EXCL markers.
  - Every claim→execute crash window fails closed with no re-send.
  - The only gap is visibility: an `executing` item with no CLICKING row appears nowhere, which P1-3 fixes.
- **Executor precondition, the remaining render/bytes divergence:** whatever types the bytes must prove the editor holds exactly the approved bytes before the click. Gmail's quoted-thread and signature behaviour is fixed and declared on the card ("+ quoted thread: no"). Today, send_cdp checks only the footer in the editor (send-cdp audit).

## Phase B preconditions (all required before the named step)

| # | Precondition | Before |
|---|---|---|
| 1 | P1-1 step-up TOTP in decide() + guard deny on state dir and seed | any surface calls decide() |
| 2 | P1-2 private claim, check+CLICKING under lane lock | any executor |
| 3 | P1-3 SENT AS YOU since-last-brief, uncapped, one line per action; catch-up schedule | auto-reply live |
| 4 | P2-1 kill state from ledger; P2-4 Gate 1 kills both channels | any lane enabled |
| 5 | P2-2 off-box daily chain anchor | any lane enabled |
| 6 | P2-3 `cc-enable` line + manifest binding | any lane enabled |
| 7 | P2-5 measured baseline; board-verdict validation for clear and raise | linkedin-exec enabled |
| 8 | P2-6 ping dedupe + scoped breakthrough | apply.py --apply of the bus hunk |
| 9 | P2-7 SHU: skeleton brief, pointer-only approval cards, no headline in pings | Teams proactive send |
| 10 | Live TextRun screenshot fixture on desktop + iOS + Android (Q4) | Teams cards with text |
| 11 | Executor identity assert + editor-bytes == approved bytes before click (Q8) | each executor |
| 12 | Five-OS context ruling above, in code, + adversarial corpus | auto-reply live |
| 13 | Ultron re-gate on the new MANIFEST; that audit, not this one, carries `cc-enable` lines | first live action |

## Not checked

- **Live Teams rendering** of TextRun and FactSet (no tenant session; Q4 is a precondition).
- **`teams_channel.py`'s current TOTP implementation.** F1-F7 + TOTP were assigned in the SHU audit, and I didn't verify whether they've landed. P1-1 depends on that counter being shared.
- **`apply.py` dry-run against live jarvis-voice.** I reviewed the hunk by reading the target lines 614-662, which is a single correct insertion point. Not executed.
- **The real `bin/outbound/audit.jsonl` contents** (Class A). I read only the `ts` fields to confirm their format is UTC-offset ISO. The harness denied a fuller read, correctly.
- **Bus integrity** beyond Q7. `runtime/agent-bus.jsonl` and its cursor are git-tracked. Whether a pull from another clone can inject bus lines (dispatch as well as escalate) is a pre-existing surface, flagged for the next pass.
- **GitHub alerts.** Not pulled in this pass. Per the Teams audit, secret scanning and Dependabot are disabled on the repo. The `gh` token is machine-wide, with no per-agent isolation.

## For Vision (knowledge-gap topics)

- Same-principal authorization. Why an approval gate inside one OS user account can bind *what* was approved but not *who*. The ceiling of in-process checks, the step-up factor, and OS-principal separation (service account + ACL'd state + IPC) as the real boundary on a single-user Windows box.  [ultron jarvis 2026-10-21 P1]
- Check-then-act on rate limits and caps. TOCTOU between a quota check and the act it counts. "Count before you act, under one lock" and reservation patterns. Why a fail-closed kill on over-cap turns a concurrency bug into an outage.  [ultron jarvis 2026-10-21 P1]

## Next pass

- Re-gate the re-frozen build after P1-1..3 and P2-1..7. Re-pin, suites, the mutation set **plus** new mutants for the lock, the kill-from-ledger and the anchor check. Then one audited `approve <hash16> <totp>` round trip on a fake item.
- Gate the Phase B policy-approve function and the auto-reply executor as their own diff, with the adversarial inbound corpus.

## Ledger lines for `areas/learning/security-ledger.md` (Kenneth pastes)

Under `## Open risks`:
```
- 2026-10-21 | jarvis (command-channel phase A bc6b24cf) | approval not authenticated vs same-user: decide() trusts caller-asserted approver/tenant; claim() accepts hand-written item+.decided files; ledger then attributes to aad:<Kenneth> | open | P1-1; probed both. Fix S: TOTP step-up on every approve (shared single-use counter with teams window TOTP) + guard deny on state dir/seed; M before day 30: service-account principal owning state+seed+executors.
- 2026-10-21 | jarvis (command-channel lanes) | cap check-then-act: claim() checks lanes.check(), CLICKING appended later in execute(); claim() public | open | P1-2; probed 3 claims at 4/5 -> 7/5 -> permanent LinkedIn kill. Fix S: private _claim; check+claim+CLICKING under lane-group FileLock.
- 2026-10-21 | jarvis (command-channel brief) | SENT AS YOU: 12-line cap + 2 rows/action + rolling 24h window -> 6/10 replies visible at cap; missed 06:15 run prints "nothing sent" over 10 sends | open | P1-3; the brief is Gate 1's only kill-condition detector. Fix S: since-last-brief window, one line per approval, uncapped, catch-up schedule.
- 2026-10-21 | jarvis (command-channel lanes/ledger) | kill = file absence (unlink clears permanent LinkedIn kill); truncated chain verifies clean and resets caps/ramp; enable accepts any audit (incl. the BLOCKING send-cdp audit); Gate 1 kill trips one channel; LinkedIn baseline/day-30/clear self-attested | open | P2-1..P2-5; all probed. Fix S each: kill from KILL_TRIP/KILL_CLEAR ledger lines, off-box daily {lines,head} anchor, cc-enable+manifest binding, group trip, measured baseline + board-run validation.
- 2026-10-21 | jarvis (agent_bus escalate -> cc_ping) | P0 breakthrough for any sender; 130 P0 in 4 months (119 chairman, same nag daily x23, 14 in 23-07); cursor loss replays 1,259 lines | open | P2-6; fix S: breakthrough only from_in [ultron] + kill-trip, dedupe (from,surface)/24h and bus_id, 2/h per sender. Hunk SHIP-WITH-FIXES after this.
- 2026-10-21 | jarvis (command-channel on SHU Teams) | brief/approval/ping cards carry Class A; Teams is on SHU | open | P2-7; skeleton brief only, pointer-only approval cards + approve <hash16> <totp> from cockpit render, no ping headlines, until an owned tenant.
```
Under `## Ruled-out false positives`:
```
- 2026-10-21 | jarvis (command-channel approvals) | render/bytes divergence, duplicate-key or non-canonical envelope, disabled-Approve tappable on mobile | false-positive | one stored byte source for render/decide/claim; decode re-canonicalizes and refuses; disabled Approve carries decision "none" with no hash and decide() refuses it regardless of isEnabled.
```

## Re-gate (fix pass)

**Ultron, 2026-10-22, audit mode, dispatched by ANVIL. Verdict: SHIP-WITH-FIXES.**
- Phase A, re-frozen at `538f3dc8…`, stays **STAGED** and is cleared to be built on.
- All three P1s are closed in code. P1-2 is also closed as run.
- No new P0 or P1, so no escalation.
- Two new P2s and one P3 are below. Each blocks a named Phase B step. None blocks keeping Phase A staged.
- **This section carries no lane-enable lines, on purpose. No lane goes live on this audit.** The audit that gates the first live action carries them, against the MANIFEST that exists then.

**Method:** narrow, as dispatched. Read-only on code.
- **Read whole:** `stepup.py`.
- **Read in part:**
  - `approvals.py`: decide, decide_by_prefix, teams_card, _verify_evidence, _claim, execute.
  - `lanes.py`: spend_stepup, kill state, check, trip, enable.
  - `brief.py`: the SENT AS YOU window and caps.
  - `proposals/guard-deny.txt`.
- **Probes:** 1 of the 3 allowed (below), on temp state with a fake seed. The real state dir was not touched.

### Pins (recomputed by Ultron; `sha256sum -c MANIFEST.sha256` 15/15 OK; each entry matches stark's table)

| File | sha256 |
|---|---|
| **MANIFEST.sha256** | **538f3dc879ae03d9ba5dc8559bc72ed986685ce9cd391d063a67b9e9b6399cfe** (supersedes `bc6b24cf…`) |
| src/command_channel/approvals.py | 4498255fedd53a3f… |
| src/command_channel/stepup.py | 0c34298684c97d14… |
| src/command_channel/lanes.py | c65dbcd5defac2c9… |
| src/command_channel/brief.py | eee2a73197e92e47… |
| apply.py (not in manifest) | cbb1e488fa0e417b… |
| tests/mutants.py (not in manifest) | e07502ce307d317d… |
| proposals/guard-deny.txt (not in manifest) | b7ae1df0f49b38e7… |
| Teams side: teams-front-door MANIFEST / teams_channel.py | 717b5071… / 1a7eb8e1… (my SHIP today, remote-floor brief) |

### The fix list, checked against src

| Item | Ruling | Where |
|---|---|---|
| **P1-1** step-up in decide() | **CLOSED, to the same-user ceiling.** See below the table. | `approvals.py:515-518, 560-577, 659-685`; `stepup.py:247-274`; `lanes.py:126-139` |
| **P1-2** private claim, cap + claim + CLICKING under one lock | **CLOSED, as run.** See below the table and Probe 1. | `approvals.py:688, 735-754` |
| **P1-3** SENT AS YOU since the last brief | **CLOSED, as read.** See below the table. | `brief.py:55-56, 82, 477-542, 620, 698` |
| **P2-1** kill state from the ledger | **CLOSED.** See below the table. | `lanes.py:153-201` |
| **P2-3** the lane-enable gate | **CLOSED for the original finding.** The BLOCKED send-cdp audit now enables nothing. A new gap is NEW-2. | `lanes.py:68, 397-402, 604-630` |
| **P2-4** a Gate 1 kill drops both | **CLOSED.** trip() iterates `group_of(lane)`: a kill file and a KILL_TRIP line per lane, then one ping. Probe 1-B shows the group cap holds across processes. | `lanes.py:96-97, 435-446` |
| **decide_by_prefix ≥16 hex** | **CLOSED.** See below the table. | `approvals.py:70, 593-618` |
| **SHU cards pointer-only** | **CLOSED.** See below the table. | `approvals.py:145-154, 452-476` |

**P1-1 detail.**
- **Where the step-up applies.** decide() spends a step for `approve` and `edit` on every surface. It also spends one for **every** decision on the SHU tenant.
- **Ordering.** The step-up runs last, so a code is never burnt on a request that would be refused anyway.
- **Binding.** The step is bound to the item by an O_EXCL `steps/<n>.step` file. The `.decided` marker carries an HMAC over {id, sha, decision, approver, tenant, step}.
- **What _claim re-verifies:**
  - the HMAC;
  - that the item's decision agrees with the marker;
  - that the step is ≤ the persisted `last_counter`;
  - that the step file names this item.
- **Shared counter.** It is the same file, the same keys and the same `<state>.lock` byte-0 lock as TotpGate `717b5071`.
- **SHU.** SHU stays in `BUILTIN_REFUSED_TENANTS`, and config cannot remove its step-up.
- **Residual.** Whoever reads the seed can forge an approval: see NEW-1 and ruling (b).

**P1-2 detail.** `claim` is now `_claim`. execute() takes the lane-group lock. Inside it, `_claim` runs `lanes.check()`, then the CLICKING line is appended, and only then does the lock drop.

**P1-3 detail.**
- **Window.** The window starts at the previous brief's `assembled_at`, read from `last.json`. It is never shorter than 24h, and it falls back to 7 days when there is no previous brief.
- **Lines.** There is one line per `approval_id`, showing its final outcome. CLICKING with no outcome is marked `UNCONFIRMED?`. Items stuck in `executing` are listed.
- **Caps.** The section is `uncapped`.
- **Catch-up schedule.** The installer's catch-up schedule is per the report. I did not re-read it.

**P2-1 detail.**
- A lane is killed if the kill file exists **or** if its last KILL_TRIP in the ledger is uncleared.
- A KILL_CLEAR counts only if it names that exact trip line's sha256 and carries step-up evidence.
- A broken chain counts as killed, and so does a clear that this process has no key to verify.

**decide_by_prefix detail.**
- The prefix must match `^[0-9a-f]{16,64}$` after lowercasing.
- It matches only pending, unexpired items, and it refuses on 0 matches or on 2 or more.
- Then the full decide() runs, including the full-hash compare against the bytes on file.

**SHU card detail.**
- Only an `owned` tenant gets `render_card`. Every other tenant gets lane, action, item id and expiry, and nothing else: no text, no recipient, no hash. That includes SHU even with its override, an unknown tenant and a missing one.
- The lane and action values are allowlisted.
- **Phase B wiring must call `teams_card()`, never `render_card()`, on the Teams path. Put a test on that call site.**

### Probe 1: the 3-interleaved-claims probe, rerun as real processes (`scratchpad/probe_cc_race.py`, 240 s box)

Real OS processes, released together, with CLICKING slowed by 0.4 s to widen the window. Temp state, fake seed, every item approved through decide() with a valid step-up.

| Scenario | 10-21 (bc6b24cf) | 10-22 (538f3dc8) |
|---|---|---|
| A: linkedin-exec at 4/5, 3 executors | 3/3 granted, then 7/5, then a **permanent kill** | **1 SENT, 2 REFUSED** "daily cap reached (5/5, ET day)". count = 5. **No kill.** |
| B: Gate 1 at 4/5, 2 email + 2 Teams executors | not run | **1 SENT, 3 REFUSED.** count = 5 across both channels. No kill. |

### New findings

#### [NEW-1] P2: executors verify approvals with the raw TOTP seed
- **Where:**
  - `approvals.py:664`: `_verify_evidence` calls `stepup.load_key()`.
  - `lanes.py:160`: `_ledger_kill` does the same.
- **What:** every executor, and every process that runs `check()`, needs `JARVIS_TEAMS_TOTP_SEED` in its environment. The seed **mints codes**. A process that holds it can spend a fresh step and pass decide() for any item, or unlock the Teams window. Phase B executors drive Chrome over CDP. This spreads the approval key to every executor and to every child that inherits its env.
- **Fix (S):** split the key.
  - Verify-only processes get `evidence_key = HMAC(seed, label)` as their own secret (`JARVIS_CC_EVIDENCE_KEY`, DPAPI-wrapped like the seed).
  - `_verify_evidence` and `_ledger_kill` load that key.
  - The raw seed lives in exactly two processes: the Teams front door and the cockpit approve handler.
  - Executors spawn children with a scrubbed env.
  - Tests: an executor with no seed but with the evidence key claims fine, and the same process refuses `verify_and_spend`.
- **Ceiling, stated:** the evidence key is symmetric, so whoever holds it can still forge an approval. A step spent by a Teams unlock has no step file, so a forger writes one, then the marker and the item. What the split buys is that an executor can't mint codes. It can't unlock Teams or pass decide(), and it holds no model. Principal separation is the real close.
- **Before:** any executor is wired (precondition 11).

#### [NEW-2] P2: enable() takes no step-up, and `.enabled` is unauthenticated
- **Where:** `lanes.py:604-630` (enable), and `lanes.py:397-399` (check() trusts `manifest_sha256` in `.enabled`).
- **What:** a same-user agent has two routes to enabling a lane:
  1. Write any file under `os/forge/audits/` that carries the enable line for the live manifest, then call `lanes.enable`. The regex is `^…$` under `re.M`, so a line anywhere counts, including inside a code fence.
  2. Skip enable() entirely and hand-write `<state>/lanes/<lane>.enabled`.

  On an approval-gated lane this sends nothing by itself, because every action still needs a stepped-up approval, so it is P3 there. On Phase B's **policy-approved auto-reply** path, the enable **is** the authorization for every send.
- **Fix (S):** the same shape clear() and raise_cap() already use.
  - enable() takes `step_up`.
  - It writes an evidence MAC over {lane, manifest, audit_sha256, step} into `.enabled`.
  - It appends an `ENABLE` ledger line.
  - check() verifies the MAC, using the evidence key per NEW-1.
  - Mutants: enable with no code; `.enabled` with no MAC; a MAC for another lane or another manifest.
- **Before:** the policy-approve diff lands, and before any lane is enabled.

#### [NEW-3] P3: execute() chooses its lock from a first read of the item
- **Where:** `approvals.py:744-749`.
- **What:** `_claim` re-reads the item afterwards. A same-user rewrite of `lane` between the two reads runs the claim under the wrong group's lock. It is contrived, because the item must first disagree with its own envelope.
- **Fix (XS):** inside the lock, refuse if `exec_lock_path(cl.lane) != exec_lock_path(lane)`.

### Ruling (a): two codes per SHU approval: CONFIRMED as the design, not a defect

This is condition 4(a) of my remote-floor ruling: approval needs a fresh code whether or not the window is open.

**Flow:**
1. Code A unlocks the window.
2. `approve <hash16> <code B>` needs a code from a **later** 30 s step. The wait is at most 30 s.

**Do not:**
- add a pre-unlock parser that accepts `approve …` while the window is locked. That puts a new parser in front of the gate, on the Funnel-exposed endpoint, to save 30 seconds;
- let one message carry both codes.

**Phase B wiring must:**
- Change the pointer-card line to "a **new** code, not the one you unlocked with".
- Make the refusal text generic: "approvals need a fresh code from the next 30-second window". It must stay inside F7 and give no code-validity oracle beyond that.
- Accept that each slip costs one of the 10 daily Locked attempts. The stepup_lockout ping at 4 is the right signal either way.

### Ruling (b): `proposals/guard-deny.txt` (b7ae1df0…): APPROVE WITH THREE ADDITIONS. Kenneth applies by hand.

The proposal is right on all of the following:
- the paths;
- the env names;
- the import rule;
- the anchors;
- the `JARVIS_CC_STATE` carve-out (verified: the forge test command never types a denied string);
- the ceiling statement.

`.claude/settings.json` and `guard.ps1` are Kenneth's to edit, not an agent's. The three additions:

1. **The seed's current home is uncovered.**
   - **The gap.** My SHU install step 8 (remote-floor brief) puts `JARVIS_TEAMS_TOTP_SEED` in `jarvis-voice/.env`. `.claude/settings.json` has **no `.env` deny today** (grep: 0 rules). A plain Read of that file gets the seed without ever typing its name.
   - **Severity.** For the Teams window alone that's tolerable, because the seed without Kenneth's AAD session opens nothing. Once anything calls decide(), the seed is an approval key.
   - **So:**
     - Proposal §3 (DPAPI blob, no User-scope var, rotate) becomes **mandatory before precondition 1**.
     - SHU step 8 moves the seed out of `.env` at that point.
     - Add now: `"Read(jarvis-voice/.env*)"`, `"Bash(*jarvis-voice/.env*)"`, the same rule with a Windows backslash separator, and the two matching `PowerShell(...)` rules. `.venv` does not match `/.env`.
2. **Deny `cc.py lane enable` to loops until NEW-2 lands.** Add `"Bash(*cc.py*lane*enable*)"` plus the guard.ps1 equivalent. Writes into `<state>/lanes/` are already covered by the state-dir rule.
3. **The post-apply verify is mine, and it runs before precondition 1 counts as met.** It has three checks:
   - A fresh session's Read of a dummy file under `%LOCALAPPDATA%\jarvis\command-channel\` is refused. If the `~/` form doesn't resolve, switch to `//c/Users/lionelke/...`.
   - The forge test command still passes.
   - `cc.py stage` still runs.

   The proposal file is not in the MANIFEST, so there's no re-freeze.

The ceiling is unchanged. These are string rules on tool calls. What actually moves the bar is the DPAPI seed, NEW-1 and principal separation.

### What Phase B still needs (replaces the 10-21 table's status)

| # | Precondition | Status | Before |
|---|---|---|---|
| 1 | P1-1 step-up | **Code DONE.** Open: (b) applied and verified; seed out of `.env` into DPAPI, then rotated; NEW-1 key split | any surface calls decide() |
| 2 | P1-2 lock | **DONE, probed** | — |
| 3 | P1-3 brief | **Code DONE.** Open: Kenneth's `install_brief_task.py --install` (StartWhenAvailable) | auto-reply live |
| 4 | P2-1 + P2-4 | **DONE** | — |
| 5 | P2-2 off-box anchor | per report; **not re-verified this pass**. An anchor is off-box only once pushed: confirm one pushed anchor | any lane enabled |
| 6 | P2-3 enable binding | **DONE.** Open: **NEW-2** | any lane enabled |
| 7 | P2-5 baseline + board validation | per report; not re-verified this pass | linkedin-exec enabled |
| 8 | P2-6 ping policy | per report; **not re-verified this pass**. The bus hunk stays unapplied until I read ping.py's dedupe (XS, next pass) | apply.py --apply of the hunk |
| 9 | P2-7 SHU | approvals verified; brief and ping per report. Wiring calls `teams_card()` only | Teams proactive send |
| 10 | TextRun screenshot fixture | open. Moot while SHU is pointer-only | owned-tenant full cards |
| 11 | Executor identity assert + editor bytes == approved bytes | open, **plus NEW-1** | each executor |
| 12 | Five-OS context in code + adversarial corpus | `autoreply_context.py` exists, **not reviewed this pass**; the corpus is open | auto-reply live |
| 13 | The Teams relay diff (`approve <hash16> <code>` → decide_by_prefix, with ruling (a)'s text) + one real round trip on a fake item | open; its own diff, its own re-gate | Teams approvals |
| 14 | The policy-approve function | open; its own audited diff, after NEW-2 | auto-reply live |
| 15 | Principal separation (P1-1 M fix) | not started | day 30 or any cap raise |

### Not checked (this pass)
- P2-2, P2-5, P2-6, P3-1..6 and `autoreply_context.py`. I relied on stark's report and his tests for these.
- Mutants were not rerun. 134/134 is stark's number.
- The full suite: see the addendum.
- Real Teams traffic and the live state dir.

### For Vision
- MAC vs signature for approval evidence. Why a symmetric evidence key makes every verifier a potential signer. When verification has to sit in a different trust zone from signing, that needs an asymmetric signature or a separate principal. The live example is NEW-1.  [ultron jarvis 2026-10-22 P2]

### Ledger lines (Kenneth pastes into `areas/learning/security-ledger.md`)
Under `## Confirmed vuln classes`:
```
- 2026-10-22 | jarvis (command-channel 538f3dc8) | cap check-then-act (P1-2) | fixed-staged | private _claim; check+claim+CLICKING under lane-group FileLock; multi-process probe 1/3 SENT at 4/5 LinkedIn and 1/4 across Gate 1, no kill (was 3/3 -> 7/5 -> permanent kill).
- 2026-10-22 | jarvis (command-channel 538f3dc8) | approval not authenticated (P1-1) | fixed-staged | TOTP step-up on the TotpGate counter (shared <state>.lock), evidence HMAC, claim re-verifies step<=counter + step file; residual = seed holder.
- 2026-10-22 | jarvis (command-channel 538f3dc8) | SENT AS YOU blind at cap / missed run (P1-3) | fixed-staged | since-last-brief window (>=24h, 7d fallback), one line per approval, uncapped, UNCONFIRMED?, stuck executing.
```
Under `## Open risks`:
```
- 2026-10-22 | jarvis (command-channel 538f3dc8) | executors verify with the raw TOTP seed (NEW-1) | open | P2; split an evidence-only key before any executor is wired; symmetric MAC still lets a key holder forge -> principal separation.
- 2026-10-22 | jarvis (command-channel 538f3dc8) | lane enable has no step-up; .enabled unauthenticated (NEW-2) | open | P2; step-up + MAC'd .enabled + ENABLE ledger line before the policy-approve diff or any enable.
- 2026-10-22 | jarvis (teams seed) | JARVIS_TEAMS_TOTP_SEED in jarvis-voice/.env, no .env read deny | open | P2 before decide() is wired: DPAPI blob, no User-scope var, rotate; add the .env deny now.
```

### Addendum: optional checks, run after the ruling was written
- **Suite:** `(cd os/forge/command-channel && JARVIS_CC_STATE="$(mktemp -d)" timeout 240 python -I -B -m unittest discover -s tests)` → **Ran 246 tests in 56.6 s, OK.** That matches stark's count.
- **Brief carries 0 lane-enable lines:** `grep -c '^cc-enable:'` = 0.
- **Probe 2, seedless forgery** (`scratchpad/probe_cc_forge.py`, temp state, fake seed; an attacker key from a different seed):

| Case | Result | Reads as |
|---|---|---|
| F1: hand-written `<state>/lanes/autoreply-email.enabled` with the live manifest hash. No audit, no enable() call. | **`check()` → allowed: true, mode live, 0/10** | **NEW-2 confirmed as run.** Severity unchanged (P2): on this lane every send still needs a stepped-up approval until the policy-approve path exists. |
| F2: item + `.decided` + step file, all hand-written, with the evidence MAC under the wrong key | REFUSED: "approval evidence does not verify against the step-up seed" | P1-1 holds without the seed |
| F3: trip, then unlink both auto-reply kill files | both lanes **still killed** from KILL_TRIP lines 2 and 3 | P2-1 + P2-4 hold |
| F4: hand-appended KILL_CLEAR naming the trip, with junk evidence | still killed | P2-1 clear needs real evidence |

Probe count: 2 of the 3 allowed. The verdict is unchanged: **SHIP-WITH-FIXES**.
