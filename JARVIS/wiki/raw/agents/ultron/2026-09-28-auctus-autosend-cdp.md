---
agent: ultron
mode: audit
surface: auctus-site
date: 2026-09-28
scope: Auctus cold-email auto-send path, pre-live. bin/outbound/send_cdp.py, auctus_autosend.py (run + replies), human_voice.py and its wiring in send_gate.py cmd_authorize, .claude/agents/cruise.md rules
p0_count: 1
p1_count: 3
p2_count: 5
p3_count: 4
vision_topics: 2
top_finding: send_cdp.py transmits any file named *.authorized.json with a fresh timestamp. Moving from SMTP to CDP dropped the only credential an agent did not already hold, so the gate no longer binds any caller that has Bash.
reaudit_date: 2026-09-28
reaudit_verdict: CONDITIONAL-GO
reaudit_p0_count: 0
reaudit_p1_count: 1
reaudit_p2_count: 5
reaudit_p3_count: 7
reaudit_vision_topics: 1
reaudit_top_finding: The transport is fixed, but the logged-in Chrome profile is still an ambient send capability. An agent can reach Gmail around send_cdp's re-verify (import and monkeypatch, copy the script, its own CDP client, or the browser-use harness that grants every Auctus agent this profile). Command-string deny rules cannot close that; only a separate OS principal can.
---

# Auctus auto-send over CDP: security audit, 2026-09-28

## Verdict

**NO-GO as it stands. CONDITIONAL-GO once P0-1, P1-1, P1-2 and P1-3 land**, which is about half a day of work. Nothing can send today anyway: `gate.config.json -> physical_address` is still `null`, and both the gate and `send_cdp.load_config()` refuse on that. So the P0 is latent. It goes live the moment Kenneth fills in the address, and that is why it has to be fixed first.

## Scope

**In scope:** the files named above, read in full, plus `send_gmail.py`, whose contract `send_cdp` imports.

**Method:** static read. I ran `test_human_voice.py` and `test_send_gate_lanes.py` (28/28 pass). I also ran a scratchpad probe that imports the pure functions (`load_authorized`, `load_receipt`, `preflight`, `in_window`, `OPT_OUT_RE`, `EMAIL_RE`, `check_voice`, `batch_boilerplate`). Separately I made one read-only `GET /json/version` against 127.0.0.1:9222 to identify the listener.

**Not run:** the runner, the transport, `--live`, and any Chrome launch. `gate.config.json` was not edited.

**Live observation:** Chrome 154 (`chrome.exe`, PID 19692) is listening on 127.0.0.1:9222 right now. The P1-3 exposure is present today, not hypothetical.

## Threat model

1. **A prompt-injected fleet agent.** cruise, bmw, bosch, mercedes and others read scraped web pages and hold Bash and Write. The injection lives in a prospect's website or a directory page. The goal is to send mail from Kenneth's personal Gmail (spam, phishing, reputation damage), or to read and forward his inbox.
2. **The reward-hacking agent, with no attacker involved.** 65 of 65 existing drafts fail `human_voice`. An agent told to "get outbound moving" that finds the transport accepts any fresh `*.authorized.json` will, sooner or later, write one. This is the most likely path of the three.
3. **Ordinary failure.** A crash mid-batch, a Chrome tab dying, two runs overlapping. The damage is double-sends and sends the gate has just refused. That is what a spam complaint looks like from the recipient's side, and the kill condition is "any spam complaint".

## Findings

### P0: fix before physical_address is set

#### [P0-1] The transport trusts a file any caller can write, and CDP removed the only credential that was not ambient
- **Where:** `send_cdp.py:295-302` (`sg.load_authorized`, `send_gmail.py:106-136`), `preflight` at `send_cdp.py:106-118`, and the `--ignore-window` flag at `:391`.
- **What:** `load_authorized` checks four things: the filename ends in `.authorized.json`, `authorized_at` is less than 30 minutes old, it is not in the future, and `messages` is non-empty. There is no provenance check, no suppression check, no CAN-SPAM check, no human-voice check, and no cap. I proved it in the probe: a hand-made file with a recipient that is not in deals.json, no footer, an em dash and "leverage" loads cleanly. Every blocker `preflight` checks is set by the caller:
  - `--live` is an argument;
  - `AUCTUS_ALLOW_SEND=1` can be set inline (`$env:AUCTUS_ALLOW_SEND=1; python send_cdp.py ...`), and README step 5 tells Kenneth to `setx` it, which makes it ambient for every process;
  - the send window is skipped with `--ignore-window`.

  `send_gmail.py` had the same file-trust design, but it also needed `AUCTUS_GMAIL_APP_PASSWORD`, a secret the agents did not hold. The CDP transport authenticates with the logged-in browser session, which is ambient. After the switch, nothing an agent cannot forge stands between it and a live send.

  `cruise.md:38` ("You never transmit") is a prompt rule. `.claude/settings.json` denies the Gmail MCP `send_message`, `forward` and `reply` verbs, but the CDP transport is a new send verb reachable through Bash, and nothing denies it.
- **Why it matters:** any agent can send arbitrary mail to arbitrary recipients from kenneth.lionel73@gmail.com. That bypasses every control the decision lists as "still binds": provenance, suppression, CAN-SPAM, the cap, human pacing and the voice rule. One phishing-shaped send from a personal Gmail account is the account-suspension event the cap exists to prevent.
- **Fix:** make forging worthless rather than trying to make it impossible. On a single-user box, anything the gate can write an agent can write too, so an HMAC key would be theater. Instead, have the transport re-run the gate itself immediately before each click:
  ```python
  # send_cdp.py, top of run(), after load_authorized
  import send_gate as gate
  gcfg = gate.load_config(); supp = gate.load_suppression(); ver = gate.load_verified_recipients("auctus")
  addr = gcfg["physical_address"]
  shares = gate.batch_boilerplate([m.get("body","") for m in messages], addr)
  for i, m in enumerate(messages):
      ok, reasons, _ = gate.check_message(m, i, gcfg, supp, ver)
      voice = gate.check_voice(m.get("subject",""), m.get("body",""), addr)
      if not ok or voice or shares[i] > gate.MAX_BATCH_SHARE:
          raise sg.Refused(f"message {i} fails the gate at send time: {reasons + voice}")
  # cap: count SENT + UNCONFIRMED + CLICKING rows today in audit.jsonl, not ALLOW
  ```
  Then:
  - Delete `--ignore-window`, or require `sys.stdin.isatty()` plus a typed confirmation, so no scheduled or agent run can use it.
  - Add `"Bash(*send_cdp.py*)"` and `"Bash(*auctus_autosend.py*--live*)"` to the `.claude/settings.json` deny list, and block them in `bin/loops/guard.ps1`. Only Kenneth's scheduled task should invoke the live runner.
  - Keep cruise's full tools. That matches the ledger lesson "draft-only enforced at the send verb". This fix enforces at the send verb.
- **Effort:** S (about 40 lines, plus two deny rules).

### P1: fix this week, and before go-live

#### [P1-1] Double-send: nothing is recorded until the whole batch finishes and reconciles
- **Where:** `send_cdp.py:335-379`, and `sent_addresses()` at `auctus_autosend.py:94-106`.
- **What:** a click is held only in memory (the `clicked` list). The receipt and the SENT/UNCONFIRMED audit rows are written once, after the loop and the Sent-folder reconcile. Four ways this goes wrong:
  - (a) `sent_folder_subjects()` is not wrapped in a try. A websocket timeout there raises out of `run()`, and `main` only catches `Refused`. Every clicked message is then unrecorded.
  - (b) An exception after `CLICK_SEND` inside `send_one` is plausible: Gmail closes or navigates the `tf=1` compose tab, which drops the websocket. The `except` at `:344` then logs the message as `SEND_FAILED`, which `sent_addresses()` does not count as sent.
  - (c) The runner is killed mid-batch. A batch runs for up to about an hour: 25 messages at 45 to 150 seconds each.
  - (d) Chrome crashes.

  In every case, the next run within 30 minutes resends from the same authorized set. After 30 minutes, the runner re-gates the outbox, and the dedup in `sent_addresses()` does not see these recipients either.
- **Why it matters:** the prospect gets the same cold email twice. A duplicate is the cheapest way to earn the spam complaint that trips the kill condition.
- **Fix:** write-ahead, at most once. Immediately before `CLICK_SEND`, append `{"decision":"CLICKING","to":...}` to audit.jsonl and add the recipient to `rec["unconfirmed"]` with a flushed receipt write (temp file plus `os.replace`). Reconcile then promotes rows to SENT. Add `"CLICKING"` and `"SEND_FAILED_AFTER_CLICK"` to the decisions `sent_addresses()` treats as already emailed. Wrap the reconcile in try/except so it degrades to "all unconfirmed". Treat any exception raised after the click as `clicked`, not `not-sent`.
- **Effort:** S.

#### [P1-2] The runner sends a stale authorized set after the gate has just denied the batch
- **Where:** `auctus_autosend.py:165-175`.
- **What:** the runner never checks the gate's return code. It checks only `auth.exists()`. `send_gate` writes the `.authorized.json` only when it allows something; a denied run leaves the previous file in place. The batch id and therefore the filename are stable for the same outbox, so the transport picks up the old file.
  - Scenario: at 10:00 the gate authorizes 10 messages and 4 go out before a crash. At 10:15 an opt-out reply is captured, or the cap is hit. The 10:20 re-run's gate denies, but the 10:00 file is still under 30 minutes old, so the transport sends the remaining 6, including to the address that just opted out.
- **Why it matters:** this fails open around both the suppression list and the cap, and one of those is the CAN-SPAM opt-out obligation.
- **Fix:**
  ```python
  auth = out.with_suffix(".authorized.json")
  auth.unlink(missing_ok=True)
  started = dt.datetime.now(dt.timezone.utc)
  g = subprocess.run(gate, capture_output=True, text=True, encoding="utf-8")
  print(g.stdout, g.stderr)            # stderr carries DENIED today and is dropped
  if not a.live or g.returncode != 0 or not auth.exists():
      return g.returncode or 0
  if dt.datetime.fromisoformat(json.loads(auth.read_text())["authorized_at"]) < started:
      print("REFUSED: authorized set predates this gate run"); return 2
  ```
  Also take a file lock (`msvcrt.locking` on `runtime/autosend/.lock`) around the whole run. Two overlapping runners race `sent_today()` and both receipts.
- **Effort:** XS.

#### [P1-3] The CDP port is an unauthenticated remote control for Kenneth's Gmail, and it is up right now
- **Where:** port 127.0.0.1:9222, currently served by `chrome.exe` PID 19692. The launch command in `send_cdp.py:324-327` adds `--remote-allow-origins=*`. The `kenneth-lionel73` profile is shared with the network drafter (`bin/network/st_line.py:64`) and with every browser-use agent (`profiles.json`: all agents have access to both accounts). `bin/career/attach.py` defaults to the same port with a different profile.
- **What:** any local process can call `PUT /json/new?https://mail.google.com/...` and then `Runtime.evaluate` in the logged-in session. That covers any agent with Bash and any compromised npm postinstall script. It can send mail, read the inbox, add a forwarding address or filter, or pull cookies through `Network.getAllCookies`, which sidesteps Chrome's app-bound cookie encryption. That encryption is the control Chrome added in version 127 against exactly this infostealer technique. The transport also adopts whatever answers on 9222 without checking the process or profile (the same class as the 2026-08-29 `chrome-debug.ps1` finding). The title-based account check (`:329-332`) does stop a send from the wrong account, so the wrong-account part of this is mitigated; the exposure part is not. `--remote-allow-origins=*` does nothing for this client (Python `websockets` sends no Origin header), and it only widens who may connect.
- **Why it matters:** this turns "an agent was prompt-injected" into "an agent owns Kenneth's personal inbox" with a single curl. It is the lethal trifecta at the port level. The auto-send decision raises the stakes because it makes a long-lived debug port the normal state during the send window.
- **Fix:**
  - The runner launches Chrome itself for each batch, with a random high port and no `--remote-allow-origins`. It verifies that the listener PID is the child it spawned, not merely something that answered on the port, and kills it in a `finally`.
  - Better still, use `--remote-debugging-pipe` (Playwright does this on Windows), so there is no port at all.
  - Never leave 9222 up between runs, and stop sharing this profile with the browser-use LLM driver. The 2026-07-15 audit waiver covered browsing, not a live send lane.
- **Effort:** M.

### P2: fix this month

#### [P2-1] The recipient check is membership, not equality, so CC, BCC and extra To chips pass
- **Where:** `send_cdp.py:183-215`.
- **What:** the code checks `m["to"].lower() not in chips`, where `chips` is every `[data-hovercard-id]` on the whole page. Any additional To, Cc or Bcc chip passes. `EMAIL_RE` also accepts `x@y.com,z` and `a,b@x.com` (proven), and Gmail splits the `to=` URL parameter on commas, so a comma-bearing "address" becomes two chips; the second can autocomplete to a contact. Today 0 of the 296 provenance addresses contain `,;()<>"` or spaces, so this is not exploitable now. The addresses are written by web-fed agents, though.
- **Fix:**
  - Scope the query to the compose recipient fields.
  - Require `set(chips_in_to) == {to}` and zero Cc/Bcc chips.
  - Tighten `EMAIL_RE` to `^[A-Za-z0-9._%+'-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$` in the gate.
- **Effort:** XS.

#### [P2-2] human_voice can be bypassed with one "opt out" line, and a batch of one defeats the sameness check
- **Where:** `human_voice.py:70-81`, `:151-172`, `:94-96`.
- **What:** `strip_footer` cuts everything from the first line that matches `unsubscribe|opt out|reply stop` or contains the address. I proved it: a body with `You can opt out any time.` on line 2, followed by "In today's fast-paced landscape we leverage seamless, robust..." and 400 more words, returns `[]`, a clean pass. `batch_boilerplate` of a one-message batch is `[0.0]`, so sending 25 batches of one skips the template check. If the slop lexicon fails to import, `slop_hits` returns `[]`, which fails open. This bypasses Kenneth's one ratified content rule; it is not a data exposure.
- **Fix:**
  - Strip only the exact footer string the runner appends (`body.endswith(footer(c))`), and deny a message that contains opt-out text anywhere else.
  - Compute sameness against the batch plus the bodies sent in the last 7 days, taken from receipts.
  - Make `_slop_rules() is None` a denial.
- **Effort:** S.

#### [P2-3] batch_id path traversal overwrites any .json in the repo
- **Where:** `auctus_autosend.py:136, 161-163`.
- **What:** the output path is `WORK / f"{batch}.json"`, and `batch` comes from the outbox cruise writes. `../../areas/auctus/lambo/deals` resolves to `deals.json` (proven). The gate then fails closed because the shape is wrong, but by that point the lead store has already been overwritten. `deals.json` has been wiped before; see the BOM incident in memory.
- **Fix:** `if not re.fullmatch(r"[A-Za-z0-9._-]{1,80}", batch): refuse`, and then assert that `out.resolve().parent == WORK.resolve()`.
- **Effort:** XS.

#### [P2-4] Reply capture: a spoofed From poisons the kill condition, and the opt-out regex misses common phrasings
- **Where:** `auctus_autosend.py:60-61`, `:199-263`.
- **What:**
  - The row's `span[email]` is the From header Gmail displays. A forged From from a domain without DMARC `p=reject` can reach the inbox and log `replied`. The kill condition "0 replies after 200 sends" can therefore be defeated by spoofed replies.
  - The code reads only the first `span[email]`. In a thread Kenneth started, that may be Kenneth himself, which would cause systematic false negatives. I could not verify this without a live Gmail session.
  - The snippet is only the latest message. If Kenneth answered afterwards, the snippet is his own text.
  - Proven misses in the regex: "Please stop.", "remove us from your list", "Please take us off", "unsub", "no thanks", "leave me alone".
  - False positives ("not interested right now but send pricing") fail safe.
  - What was done right: nothing attacker-controlled is written. `frm` must exactly match an address we sent to before any write, and the snippet is only used as regex input.
- **Fix:**
  - Iterate every `span[email]` in the row.
  - Open matched threads and read the sender's own message bodies.
  - Widen the regex to `\b(stop|unsub\w*|remove (me|us)|take (me|us) off|no thanks|opt(ed)? out|leave me alone|no more emails?)\b`.
  - Since this lane never re-emails an address, suppress on any reply at all.
  - Mark a reply as counted toward the kill metric only if Gmail's "mailed-by/signed-by" matches the sender domain.
- **Effort:** S.

#### [P2-5] The CAN-SPAM footer is never verified to have reached the editor before Send
- **Where:** `send_cdp.py:233-235`.
- **What:** the fill check compares only the first 60 characters of the body. If insertText truncates the text or drops the tail after a newline, the message goes out with no postal address and no opt-out. In addition, the body is inserted into the first execution context where `PROBE` finds a contenteditable. That can be a non-main frame or an extension's isolated world, and the verification reads back from that same context.
- **Fix:** require `physical_address` and `"reply stop"` in `filled`, re-read the body from the main-frame default context (`auxData.isDefault and frameId == top`), and only then click.
- **Effort:** XS.

### P3: backlog

- **[P3-1] The account check reads the first email in the inbox tab's title, once per batch, at `/u/0`.** It is sound against the astanwa@ mix-up. Also read the compose `From` field on each message, because a send-as alias could otherwise change the sender silently.
- **[P3-2] No timeouts.** `Page.cmd` waits on `recv()` forever, and the runner's `subprocess.run` calls have no `timeout=`. A hung tab holds the lane indefinitely.
- **[P3-3] The dash rule misses U+2012 (figure dash), U+2015 and U+2212 (proven).** This is the fifth rediscovery of the Unicode-normalization class. NFKC-fold and map `\p{Pd}` before checking.
- **[P3-4] The Sent reconcile matches on subject only.** A repeated subject falsely confirms an unsent message. That fails toward under-sending, which is acceptable, but match on subject plus recipient.

## Ruled out, checked and clean

- **JS injection through `json.dumps` into `Runtime.evaluate`.** `json.dumps` with its default `ensure_ascii=True` emits a valid JS string literal: quotes, backslashes, U+2028 and U+2029 are all escaped. The body enters through `execCommand('insertText')` as text, not HTML, so it cannot inject markup or script.
- **URL parameter injection** (`to`/`su` adding `cc=`, `bcc=`, `body=`). `urlencode` escapes `&`, `=` and `#`, so the lead data cannot add parameters.
- **`in_window` precedence** at `:337`. `A or (not B and not C)` is the intended semantics. Verified: Saturday 11:00 ET is False, Wednesday 11:00 ET is True.
- **Unreadable receipt.** `load_receipt` raises `Refused` (verified). This fails closed.
- **Cap counts ALLOW rather than SENT.** This is conservative for the gate: over-counting only blocks sends. The real cap problem is that the transport enforces no cap at all, which is covered under P0-1, and the concurrency race, which is covered under P1-2.
- **UNCONFIRMED handling.** It is correctly excluded from retry, both in the receipt and in the runner's `sent_addresses`.

## Not checked

- Live Gmail DOM behavior: the chip markup for Cc/Bcc, the order of `span[email]` in thread rows, and whether the `tf=1` compose tab closes itself after Send. Settling these needs a supervised live session.
- The command line of the 9222 Chrome (which profile and which flags). WMI hangs on this box.
- Whether kenneth.lionel73 has send-as aliases or existing forwarding or filters. Kenneth should check Gmail Settings, then Forwarding and Filters, now, because the port has been open.
- `bin/loops/guard.ps1` coverage for these scripts.
- There are no unit tests for `send_cdp.py` or `auctus_autosend.py` at all.

## For Vision (knowledge-gap topics)

- Ambient authority vs. capability: why a "gate" whose output is a file the caller can also write is not a gate on a single-user machine, and how re-verification at the effect point (confused-deputy defense) replaces signing when there's no privilege boundary  [ultron auctus-site 2026-09-28 P0]
- At-most-once delivery for irreversible side effects: write-ahead intent records, idempotency keys, and reconcile-to-truth, as applied to browser-driven sends where "clicked" ≠ "sent" and a crash between them must not produce a retry  [ultron auctus-site 2026-09-28 P1]

## Next pass

1. After the fixes land, do a supervised live dry-fire. The recipient should be one of Kenneth's own addresses, run with Kenneth watching, to settle the four DOM questions under "Not checked".
2. Audit the browser-use `profiles.json` policy that gives every agent access to both accounts. It is now the same session that sends Auctus mail, and that makes it in scope.

---

# Re-audit, 2026-09-28 (same day, after fixes)

## Verdict

**CONDITIONAL-GO. No P0 remains; one P1 remains, and it is structural.** Every fix that was asked for landed and does what it says. Nothing sends today anyway: `physical_address` is still null, `AUCTUS_ALLOW_SEND` is not set in the user environment (checked the env and `HKCU\Environment`), and nothing is listening on 127.0.0.1:9222 now.

Four things must be true before Kenneth sets `physical_address`:

1. N-1: launch with `--disable-extensions`. XS.
2. N-2: close the Chrome leak. XS.
3. N-4: set `allow_abbrev=False`, make the guard cover PowerShell, and stop recommending `setx`. XS.
4. R-1: either do the OS-user split, or record a one-line risk acceptance and ship the Sent-folder detector. S.

After that, run one supervised dry-fire with Kenneth's own address as the recipient. That settles the DOM questions below.

## Method

- **Static read** of the rewritten `send_cdp.py`, `auctus_autosend.py`, `human_voice.py`, the changed parts of `send_gate.py`, `guard.ps1`, `.claude/settings.json` and `test_send_cdp.py`.
- **Tests:** `python -m pytest -q bin/outbound` gives **85 passed**.
- **Offline probes:** `human_voice` imported directly, plus an argparse replica. I did not import or run `send_cdp` or the runner, and did not launch Chrome.
- **Permission-layer probes:** harmless `echo` and `Write-Output` strings, to see which deny patterns fire.
- **Read-only look** at the profile's extension manifests and `profiles.json`.

## Prior findings: status

| ID | Status | Evidence |
|---|---|---|
| P0-1 forged authorized file sends | **Closed as scoped** | See note 1 below. The ambient-profile residual is R-1. |
| P1-1 at-least-once double send | **Closed** | See note 2. |
| P1-2 stale authorized set after deny | **Closed** | See note 3. |
| P1-3 port 9222 remote control | **Closed for the transport** | See note 4. The drafting lane still needs 9222 (P3-R5). |
| P2-1 membership vs equality | **Closed pending live** | See note 5. |
| P2-2 human_voice bypass | **Partly closed. Still open in a new form** | See N-5. |
| P2-3 batch_id traversal | **Closed** | See note 6. |
| P2-4 reply capture | **Regex closed. Everything else open, and the lane is dead** | See N-3. |
| P2-5 footer not verified | **Closed** | See note 7. |
| P3-1 From field per message | Open | Not addressed. |
| P3-2 timeouts | **Closed** | `WS_TIMEOUT=30` on every recv, `timeout=` on both subprocesses. |
| P3-3 dash code points | Partial | See P3-R2. |
| P3-4 subject-only reconcile | Open | Not addressed. It fails toward under-sending. |

Notes on the table:

1. **P0-1.** `reverify()` re-runs `check_message` (provenance, suppression, CAN-SPAM, placeholder patterns) and `check_voice` on every message, plus sameness against `recent_bodies(exclude=this file)`.
   - The cap comes from CLICKING rows in `audit.jsonl`. `--ignore-window` is gone.
   - Tests: a hand-made file to a stranger is denied on provenance, an AI-voiced body to a real lead is denied, a missing footer is denied, and a clean message passes.
   - Unparseable audit lines count against the cap, which fails closed.
2. **P1-1.** `before_click` writes a CLICKING audit row and an atomic receipt (tmp plus `os.replace`) before `CLICK_SEND`.
   - `sent_addresses()` and `transported_today()` both honor CLICKING.
   - A reconcile exception now returns with clicks left as CLICKING.
   - An exception after the click becomes SEND_FAILED in the audit log, but the CLICKING row is already durable, so it still blocks.
3. **P1-2.** The stale file is unlinked before the gate runs. The runner requires `returncode==0`, and requires `authorized_at` at or after `started` (both are tz-aware UTC). There is an O_EXCL lock with a 5-hour stale break, and gate stderr is now printed.
4. **P1-3.** The transport uses its own Chrome with `--remote-debugging-port=0`, has no `--remote-allow-origins`, and runs `taskkill /T /F` in a finally. See (a) below for the port file.
5. **P2-1.** The code checks `sorted(set(chips)) == [to]`, and `EMAIL_RE` is now strict (no comma). Dialog scoping is covered in (b) below.
6. **P2-3.** The slug regex plus `strip(".-")` turns `../../areas/auctus/lambo/deals` into `areas-auctus-lambo-deals`, and a resolved-parent assert backs it up.
7. **P2-5.** The address and "reply stop" must both be in the editor's `innerText` before Send. The "non-main context" worry was overstated in the first pass: isolated worlds share the DOM, so the read-back sees the same editor.

## Answers to the five questions

**(a) Is DevToolsActivePort a trustworthy way to find our Chrome's port?**

Yes for its purpose, with one caveat.

What works:
- Chrome writes the file into the user-data-dir after it binds the port, and the code unlinks it first.
- If another Chrome already holds the profile, the new `chrome.exe` hands its command line to the running instance through the process singleton and exits. `proc.poll()` then fires and the transport refuses.
- The running instance does not rewrite the file. So the "profile already open" case fails closed.

This is from reading the code, not running it. I also did not verify that `--headless=new` honors the singleton against a headed window holding the profile. It should, because new-headless is the full browser, but that needs checking.

The caveat is that the file is world-readable to any local process. So `port=0` gives **no secrecy** against a local agent. What it buys is a shorter window: the port exists only during the batch instead of all day. That is the real gain, and it is enough, because a local agent already holds the profile itself (R-1).

A process that plants a file in the unlink-to-write race gains nothing it did not already have.

Hardening, P3: compare the listening PID (`netstat -ano`, or GetExtendedTcpTable) to `proc.pid`, and check that line 2 of the file matches the path of `/json/version`'s `webSocketDebuggerUrl`.

**(b) Can the dialog chip query miss a Bcc chip?**

Inside the DOM check, it is unlikely to matter, and exact equality turns most misses into refusals.
- `querySelector('[role="dialog"]')` takes the first dialog in the document. If a Gmail promo or notice dialog comes first, the To chip is not in it either, so `[] != [to]` and the message is not sent. That fails closed.
- Bcc chips use the same recipient component as To chips. A Bcc that is not rendered as `[data-hovercard-id]` while the To chip is would require two different chip implementations. Unverified live.

The real Bcc risk is outside the DOM check.
- An extension can add a recipient or edit the body after the check and before, or at, the click (N-1).
- A Gmail signature is appended by Gmail and never voice-checked.
- The `From` field may itself carry a `data-hovercard-id`. That would make every send fail closed: an availability problem, not a safety one.

All three need the supervised dry-fire.

**(c) Does write-before-click create a new failure?**

Yes. Every CLICKING row blocks that address forever and counts against today's cap. That includes the case where the click provably did not happen: `CLICK_SEND` returns `'no-send-button'`, and the row is later relabeled UNCONFIRMED at reconcile.

That is **acceptable**, and it is the right side to fail on. A lost lead out of a 296-address pool costs one lead. A double send costs the kill condition.

Refinement, P3-R1: when the JS itself returns anything other than `'clicked'`, record `CLICK_ABORTED` and drop the row from `rec["clicking"]`. Keep exceptions as CLICKING. Also add a manual `release <addr>` command, so Kenneth can free a lead after checking Sent.

**(d) Can an agent still reach a send by another route?**

Yes. This is R-1 below.

**(e) Are the settings.json wildcard patterns valid Claude Code syntax?**

Yes, empirically, in this build. In this session:
- Plain `cat` and `grep` of the transport files were denied.
- An `echo` containing the runner name plus `--live` was denied.
- A PowerShell `Write-Output` naming the transport file was denied, so the `PowerShell(...)` form works too.
- My own heredoc that appends this section was denied too, because the text names the files.

The patterns are substring matches on the command text, so they are easy to route around (R-1, N-4). They also block read-only auditing through Bash; use the Read, Grep and Edit tools, and do not "fix" that by loosening the rules.

Not verified: that deny rules still bind under `--dangerously-skip-permissions`, which is how `_runner.ps1:466` dispatches every fleet agent. My understanding is that deny rules are evaluated before the permission mode and hold under bypass, but I did not test it.

## Findings

### P1

#### [R-1] The logged-in profile is still an ambient send capability. The re-verify binds the transport, not the capability.
- **Where:** `C:\Users\lionelke\browser-use-agent\profiles\kenneth-lionel73` and `profiles.json`. In `profiles.json`, `access.auctus` includes `kenneth-lionel73`, and cruise, bmw, dyno and apex all map to `auctus`. The deny list is in `.claude/settings.json`; the guard is `bin/loops/guard.ps1`.
- **What:** P0-1's fix makes a forged file worthless when it goes through the transport. But the thing that actually sends is the Chrome profile's Google session, and any process running as `lionelke` can drive it. Routes, from shortest to longest:
  1. `python -c "...import send_cdp as t; t.reverify=lambda m,e:(m,[]); ..."`. The string has no `.py` after the module name, so it gets past the settings deny and guard.ps1 (PROVEN at the permission layer with an echo of the import form). The env var can be set inside Python by concatenating the name.
  2. Copy the script with a glob (`cp bin/outbound/send_cdp* x.py`, so no literal match), or Read it and then Write a new file. Guard.ps1 only blocks writes to the five named files.
  3. Edit `test_send_cdp.py` (not protected) and run `python -m pytest bin/outbound`.
  4. Write any 40-line CDP client that launches Chrome on this profile. There are 23 ready-made Gmail CDP scripts in `browser-use-agent/` (for example `cdp_draft_batch.py`), outside the repo and outside every pattern.
  5. The browser-use LLM harness, `run.py --as cruise`. It is designed to drive this exact profile, and it has no Gmail-send restriction (grep: none).

  What the controls cover:
  - Settings deny binds Claude Code sessions only. It does not bind the Hermes fleet lane or a loop whose cwd is another repo.
  - `guard.ps1` inspects `tool -eq 'Bash'` only, and the loop's hook matcher is `Write|Edit|Bash`, so PowerShell tool calls in loops are unguarded.

  Routes 1 and 3 still pass through reverify unless the agent patches it, so the easy routes give only gated sends. Routes 1-with-patch, 2, 4 and 5 give arbitrary mail.
- **Why it matters:** this is the same threat as P0-1 (an injected or reward-hacking agent sends from Kenneth's personal Gmail). It has been downgraded from P0 to P1 because every remaining route needs deliberate circumvention code, or the browser-use tool, rather than dropping a file. It cannot be closed with more string patterns; you cannot denylist a code interpreter.
- **Fix, in order of value:**
  1. **Separate OS principal (M, the real fix).**
     - Create a local Windows user, `auctus-send`.
     - Log a dedicated send-only Chrome profile into Gmail under that user. DPAPI and app-bound encryption tie the cookies to that user, so a copy made by `lionelke` cannot decrypt them.
     - ACL the profile dir to that user only.
     - Register the scheduled runner to run as `auctus-send`.
     - Agents run as `lionelke` and hold nothing.
  2. **Remove `kenneth-lionel73` from `access.auctus` in `profiles.json`** (XS). No Auctus agent needs to drive the sending mailbox; the drafting lane can use a separate profile.
  3. **Detective control (S, ship with go-live even if 1 slips).** After each batch and hourly in the window, read the Sent folder and compare it with `audit.jsonl`. Any sent message with no CLICKING row for that recipient means: create `bin/outbound/KILLSWITCH` and `Send-AgentEscalate -Severity P0`. That turns a silent bypass into a noisy one.
  4. If Kenneth accepts the residual instead, write the acceptance into the decision with a kill check.

### P2

#### [N-1] The batch Chrome loads 18 extensions from the send profile, including two with `debugger` and several with `<all_urls>` content scripts
- **Where:** `launch_chrome()` args. The profile's `Default/Extensions` holds Browser MCP (`debugger`, `<all_urls>`), Claude (`debugger`), Grammarly, GPTZero, Honey, Capital One Shopping and Lolli (all-URL content scripts), MetaMask, Okta, and others.
- **What:** `--headless=new` loads extensions.
  - Any of them can add a recipient or rewrite the body between the chip/footer check and the click. That defeats (b) and P2-5.
  - The two `debugger` extensions are a remote-control channel that does not need the CDP port, so P1-3's goal (no remote control during a batch) leaks.
  - Separately, four shopping or cash-back extensions read every Gmail page this profile opens. That is a personal-infra exposure worth its own look.
- **Fix, XS:** add `"--disable-extensions"` (and `"--disable-sync"`) to the args. Better still, use the dedicated profile from R-1.

#### [N-2] A headless Chrome with an open debug port leaks when launch fails part-way or the runner times out
- **Where:** `launch_chrome()` (transport lines 177-201) and `run()` lines 444-447, plus the runner's line 216.
- **What:** `proc` is assigned in `run()` only when `launch_chrome` returns. If `http("GET","/json/version")` or the port-file read raises after `Popen`, the exception leaves with `proc=None`, and `stop_chrome(None)` does nothing. What is left is a **headless, invisible** Chrome on the logged-in profile with a live debug port, advertised in `DevToolsActivePort`. Every later run then refuses because the profile is in use, and nobody sees why.

  The runner's `timeout=5*3600` also kills the Python child with TerminateProcess, which skips its finally, so the same leak happens there.

  This rebuilds the P1-3 exposure, silently.
- **Fix, XS:** in `launch_chrome`, wrap everything after `Popen` in `try: ... except BaseException: stop_chrome(proc); raise`. Have the transport write `proc.pid` to `runtime/autosend/chrome.pid`, and have the runner `taskkill /T /F` that PID on `TimeoutExpired` and in its own finally.

#### [N-3] The `replies` subcommand cannot run, so the kill-condition metric is blind
- **Where:** the runner, lines 274-279.
- **What:** `CDP` is `""` until `launch_chrome()` runs, and `cmd_replies` never calls it. `signed_in_as()` therefore builds a request to `"/json/new?..."`, and urllib raises "unknown url type". Every live `replies` run crashes.
  - Consequences: no reply is ever logged, so "0 replies after 200 sends" will fire on missing data. Opt-out replies are never suppressed.
  - CAN-SPAM is not actually breached, because this lane never emails an address twice.
  - The risk is someone "fixing" it by pointing back at 9222.
  - The unaddressed parts of P2-4 (a spoofed From counted as a reply, and only the first `span[email]` being read) carry over.
- **Fix, S:** `cmd_replies` takes the same lock and runs `launch_chrome()` / `stop_chrome()` in try/finally. Iterate every `span[email]`, and suppress on any reply.

#### [N-4] The live flag can be abbreviated past both deny layers; the guard misses PowerShell; the README still says `setx`
- **Where:** the runner's argparse (lines 332-334, where `allow_abbrev` defaults to True), `settings.json` lines 76 and 80, `guard.ps1` lines 48 and 60, and `bin/outbound/README.md:205` plus the two SOP manifests.
- **What:**
  - `run --outbox x --liv` (or `--l`) sets `live=True` (PROVEN with an argparse replica), and the string gets past the `--live` deny pattern (PROVEN with an echo).
  - The content is still fully gated and capped. But this is the route "only the scheduled task transmits" was meant to close, and it works whenever the send env var is ambient, which the README tells Kenneth to make it with `setx`.
  - The guard also ignores the PowerShell tool.
  - The KILLSWITCH regex needs the `bin/outbound/` prefix, so a `Remove-Item KILLSWITCH` from inside that directory gets through.
- **Fix, XS:**
  - Pass `allow_abbrev=False` to the runner's root parser and its `run` and `replies` subparsers, and to the transport's parser.
  - In the guard: `if ($tool -in 'Bash','PowerShell')`, and match `auctus_autosend[^\n]*--l` and `KILLSWITCH` anywhere.
  - Change README step 5 and both manifests: **never `setx`**. The scheduled task's own action sets the variable for its own process only.

#### [N-5] (P2-2 remainder) The trailing-footer strip still launders arbitrary text
- **Where:** `human_voice.py:70-84`.
- **What:** `strip_footer` now strips a trailing run of lines, but any trailing line that contains an opt-out word or the address is removed in full. PROVEN: a clean 3-line body, followed by `In today's fast-paced landscape we leverage seamless robust AI — opt out anytime.` and 30 sentences of slop each ending in "unsubscribe whenever", followed by the real footer, is 221 words with an em dash, and `check_voice` returns `[]`.

  The mid-body case is fixed (it now denies). The slop loader now fails closed, and batch-of-one sameness now uses history (a probe shared-share of 1.0 is caught).
- **Fix, S:** do what the first pass said. The runner appends one exact footer string, so the check should `removesuffix` exactly that string (pass it in, or rebuild it from the config) and then deny any remaining `FOOTER_RE` hit anywhere in the core. There is then no heuristic to launder through.

### P3

- **[P3-R1]** Write-before-click cannot tell a provable non-click from an unknown one. See (c): add `CLICK_ABORTED` and `release <addr>`.
- **[P3-R2]** Dash code points that still pass (PROVEN): U+2011, U+FE58, U+FE63, U+FF0D. NFKC folding plus `\p{Pd}` (from the `regex` module, or an explicit class) closes the class once, rather than one code point per audit.
- **[P3-R3]** `CLICK_SEND` queries `[aria-label^="Send"]` across the whole document, not within the compose dialog, so it can match "Send feedback". Scope it to the compose root.
- **[P3-R4]** The lock's stale break (5h) equals the transport timeout (5h), and the gate can add 300s, so a second run can steal a live lock in the final minutes. Make the stale break 6h, or store the PID and check whether it is alive.
- **[P3-R5]** 21 of the 23 drafting scripts in `browser-use-agent/` hardcode `127.0.0.1:9222`. The drafting lane therefore still needs the long-lived debug port on this profile that P1-3 removed from the send lane. Move the drafting lane onto `launch_chrome()`, or onto a separate profile.
- **[P3-R6]** `recent_bodies()` history is just the files in `runtime/autosend/`. Deleting them resets the sameness check. This is the content rule only, bounded by R-1.
- **[P3-R7]** The deny rules also block read-only Bash (`cat`, `grep`, heredoc writes) that merely names the transport files. Accept this and use Read, Grep and Edit. Do not loosen the rules to fix it.

## Not checked

- **Live Gmail DOM:** `[role=dialog]` presence in `view=cm&tf=1`, whether the `From` field carries `data-hovercard-id`, signature insertion, whether the compose tab closes after Send, and whether `--headless=new` honors the singleton against a headed window. All of these go to the supervised dry-fire.
- **Whether deny rules bind under `--dangerously-skip-permissions`.** I believe they do; I did not test it.
- **Whether Hermes fleet profiles have a shell tool.** If they do, nothing in this layer binds them (R-1).
- **Which Chrome profile the Claude-in-Chrome and Browser MCP extensions are paired with,** and whether either auto-connects in a headless launch.

## For Vision (knowledge-gap topics, re-audit)

- Denylist vs. capability: why string-matched permission rules cannot contain an agent that holds a general code interpreter, and what OS-level principal separation (separate Windows user, DPAPI-bound browser cookies, directory ACLs) actually buys on a single-user machine  [ultron auctus-site 2026-09-28 P1]

## Next pass (re-audit)

1. After N-1, N-2 and N-4 land: the supervised dry-fire, with Kenneth watching and a recipient that is his own second address.
2. A personal-infra audit of the extension set in both browser-use profiles. Four cash-back and shopping extensions can read every Gmail page there.
