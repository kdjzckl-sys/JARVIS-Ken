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
