---
agent: ultron
mode: audit
surface: jarvis
date: 2026-11-10
scope: os/forge/crosstalk/ (Muse <-> ChatGPT relay MCP server, OAuth AS, OpenAI API lane) at server.py ff64443b, gate 1 under CLAUDE.md 6
p0_count: 0
p1_count: 0
p2_count: 0
p3_count: 7
vision_topics: 3
top_finding: C-1 (P3, measured) the G5-3 drain is bounded per recv, not in total; an anonymous trickler holds a slot for the 30 s connection deadline, not the 0.5 s DRAIN_S
---

# crosstalk relay: ultron gate 1 — 2026-11-10

## What I could not resolve

1. **Behaviour behind Tailscale Funnel.** Three things decide how much C-1 and C-2 matter on the public URL, and all
   three need `serve` and a live tunnel, which this gate does not open:
   - whether tailscaled buffers a request body before forwarding it (if it does, a trickler never reaches the relay);
   - whether it passes a per-caller address the relay could key limits on;
   - the WinError 10053 abort rate on that path.
   None of them can turn a refusal into an accept. They only move availability.
2. **Vendor facts.** I made no network calls, so I did not re-check RESEARCH.md. Every unchecked fact fails closed or
   is one of Kenneth's go-live checks:
   - ChatGPT's callback URI shapes: a different shape fails to connect; it doesn't open anything.
   - Whether ChatGPT sends `Origin`: a foreign Origin gets 403 until `CROSSTALK_ALLOWED_ORIGINS` is set.
   - Whether Plus runs write tools.
   - Whether `gpt-6.1-terra` is a live id: `probe-openai` is his step.
   - What OpenAI retains for abuse monitoring even with `store: false`. That is part of the decision's accepted
     residual, "nothing that reaches OpenAI can be recalled".
3. **ANVIL's 66-mutant run on these bytes is still running, and I have not seen its result.** I read every mutant and
   checked each against the code and tests. My one test run passed 80/80. **If ANVIL's run reports a FAIL control, a
   survivor or a harness error, treat this SHIP as void and re-gate before `serve`.** The gate code can't express that
   condition, so it is stated here.
4. **Modules that `denylist.mjs` imports are not pinned.** This is the bridge's recorded residual (re-gate N-3) and is
   unchanged here.
5. **Client agreements.** Whether any Auctus client agreement forbids sharing with a third-party AI provider is the
   decision's own open item 3. It is not a code question.

## Scope

**In scope:**
- `os/forge/crosstalk/server.py`, read in full: the relay, the OAuth 2.1 AS, the pages, the gateway, the CLI and the
  API lane.
- The pieces of `os/forge/muse-mcp/server.py` the relay imports: `egress_filter` and its rules, `clean_text`,
  `_StateLock`, `_atomic_write`, `_plain_path`, `CappedServer`, `killed`, `ratification`, `build_identity_terms`.
- `test_server.py` (read in full and run once), `mutants.py` (read, not run), README, RESEARCH, the proposal, and
  `decisions/2026-11-10-crosstalk-muse-chatgpt.md`.

**Out of scope:**
- the bridge's own surface beyond those imports, which gate 5 covered;
- `denylist.mjs` internals;
- Funnel;
- live vendors.

**Access:** local files only. One test-suite run. Two loopback-only probes against an in-process server, with state in
a temp dir and no outbound call.

**Ledgers:**
- Security ledger read (Wire 3). No open risk on this surface. The pattern behind C-1 is already in it twice: the
  teams front door, 10-21 ("5 s per-read" plus a 15 s whole-request deadline), and bridge gate 1 A-2.
- No `bin/loops/lessons/ultron*.md` files exist.

## Threat model

- **A scanner that finds the hostname.** Funnel's `*.ts.net` certificates sit in public CT logs, so treat the URL as
  public from day one. The scanner probes `/.well-known/*`, `/oauth/*` and `/mcp/*` looking for an open endpoint or a
  credential. What it gets is public metadata, 401s and, at most, an availability nuisance (C-1, C-2).
- **A hostile message author.** That is anyone whose text reaches Muse or ChatGPT: an email Muse summarizes, a page
  ChatGPT reads, or a thread steering OpenAI's API model. They try to forge a fence, steer the other assistant, or carry
  a third party's data across. What they get is nonce-fenced data, and nothing in the relay executes. The residual is
  the receiving assistant's other tools (decision condition 4).
- **A consent phisher.** They try to get Kenneth to type a pairing code into a sign-in they started. To redeem the
  resulting code they need the client secret (256 bits) as well as their own PKCE verifier. So the phish only works
  after the secret has already leaked, which makes the README's "Consent phishing" residual smaller than written.
- **Out of scope as an adversary: a same-user process on the box.** It can read `%LOCALAPPDATA%\jarvis\crosstalk`
  directly: tokens, client.json, openai.key and messages.json. As in bridge gate 1 G-1, the gates here protect against
  drift and accident, not against a same-user writer.

## Pins (recomputed 2026-11-10, sha256; all five match the brief)

| File | sha256 |
|---|---|
| `os/forge/crosstalk/server.py` | `ff64443b72e2585079656c04b277ac5ab816083480afed6bfd26252cc2107877` |
| `os/forge/muse-mcp/server.py` | `8a11a104ac9ca2335095e5a3c778b162678467dc39e4c7e1991da8548cc0be05` |
| `bin/revolver/lib/denylist.mjs` | `c17a1ecf81020d938c86c923d872a4f824e5e3016c02a69009fbad205b500c32` |
| `os/forge/crosstalk/test_server.py` | `62b515cabf10b235674ff0f7f3d3855963443b3745b6684066d47b33b2dd291c` |
| `os/forge/crosstalk/mutants.py` | `d55178f03134a45fc7544a7566ef719cf2cb9fb32f160bd26f93f5d22d82a62b` |

**Any fix below changes `server.py`, and so ends this SHIP's coverage.** Land them as one batch, then ask for gate 2.

## Attack areas: rulings

The brief numbers its areas 1 to 5, then 7 and 8. It has no area 6, and I kept its numbering.

### 1. OAuth: can anyone but the holder of a fresh pairing code get an access token? **No.**

**What a token takes.**
- A consent id. That needs a GET authorize request carrying:
  - the exact client id (`crosstalk-chatgpt-` plus 32 random bits, published by no endpoint);
  - an allowlisted redirect;
  - an S256 challenge;
  - a valid `state`.
- The live pairing code: TTY-minted, 10 minutes, 5 tries, single use.
- Then, within 60 s:
  - the client secret, by Basic or post;
  - the verifier of whoever started the flow;
  - the same `redirect_uri`.
- A refresh needs the refresh token plus the client secret.

**The specific questions.**

| Question | Ruling |
|---|---|
| Redirect allowlist | An exact constant or one anchored shape (x15, x16, test). **One gap:** a single trailing `\n` passes. See C-7. It has no exfiltration path. |
| PKCE downgrade | None. The method is required and must be S256, and `plain` is refused (x17). The verifier is checked at the token endpoint (x18). |
| Code replay | `pop` plus `used_codes`. A replay revokes the family the code opened (x23, test). A wrong verifier spends the code without revoking. That is acceptable: it is only a DoS on a code the attacker already holds. |
| Refresh replay | Rotation. Reuse revokes the family (x24, test). |
| Consent fixation and CSRF | The consent id is 24 random bytes, bound server-side to the redirect, `state` and challenge. The POST is refused for a foreign Origin (x32). CSP `form-action 'self' https://chatgpt.com`, `frame-ancestors 'none'` and XFO DENY are set (x43). Fixation still needs the secret to redeem. |
| `state` | Required: printable ASCII, at most 512. Returned urlencoded, with `iss` (RFC 9207). |
| Resource and audience | Checked when present at both endpoints (x29, x53). Tokens are opaque and valid only on this server, for one resource. |
| Two consent POSTs racing | The pairing check runs under the shared file lock, and the consent pop under the thread lock. One code is issued (x22, test). |
| Basic auth | Strict base64, split on the first `:`, `unquote` per RFC 6749 2.3.1. Using `unquote` rather than `unquote_plus` is a nit with no effect, because `token_urlsafe` never emits `+`. A form `client_id` that conflicts is refused. |
| Timing | `compare_digest` on both values. Short-circuiting reveals only whether the client id matched, and the id is not the secret. |
| Storage and revoke | Hashed at rest (x27, test). Latest wins: every token exchange revokes every earlier family (x25, test). |

### 2. Pairing gate

| Question | Ruling |
|---|---|
| Unreachable from a seat? | **No, and it doesn't need to be.** A process that can run code can wrap `pair` in a pseudo-console, so both ends are TTYs. It can also read client.json and messages.json directly. The check stops pipes, scheduled dispatch and fixed-command tools. It is not a boundary. The README overclaims (C-6). |
| 5 tries x 49.5 bits x 10 min | 31^10 ≈ 8.2e14. The chance per minted code is about 6e-15, and a guessed code is useless without the client secret. **Enough, by about 10 orders of magnitude.** |
| Racing the failed-attempt write | **Ruled out.** The read-modify-write runs inside `_StateLock`: a process-wide RLock plus an `O_EXCL` lock file that the CLI shares (x20, x21, tests). |

### 3. Egress

| Question | Ruling |
|---|---|
| Filter imported and pinned | Yes: by path, sha-pinned by `audit_gate` (x39, test). |
| Class B sound against real coverage | Yes, relative to the detector. B refuses on any REDACT hit (filed names, email, SSN, card, phone, street address, host paths, any 32+ character token) and on every BLOCK rule. Its blind spots pass in both modes: names nobody filed, names in a non-Latin script, obfuscated emails, phones spelled out, a client described without a name. That is the decision's accepted residual. |
| `include_sent` | Adds only the caller's own sent messages. ChatGPT's own sent messages include the `via=openai-api` answers, which came from OpenAI and were redacted toward Muse. **Ruled out.** |
| A placeholder "un-redacted" | Only `allow_literals` restores text, and the relay never passes it. **Ruled out.** |
| Class change between send and read | The class is fixed at serve start. A messages sent while redaction toward ChatGPT was allowed are withheld under B, in both `read` (x14) and `_context` (x63). **Ruled out.** |
| The output re-filter | The read output is re-filtered: a credential blocks the whole read, and names filed since the send are redacted (x41, test). A BLOCK pattern can't span two stored messages, because the END fence always sits between them. **The API lane has no equivalent re-filter: C-3.** |

### 4. Injection between the assistants

- **The fence.** The nonce is 48 bits, minted per read after the message was stored, so the writer can't know it.
  - The forgery strip runs after NFKC and invisible-character stripping, and removes `CROSSTALK_MESSAGE` tokens
    (x08, x09, test).
  - Near variants such as `CROSSTALK_MESSAGES` or a Cyrillic `О` survive the strip, but none can carry the nonce. So
    no message can close its own fence or open another's.
  - Header fields come only from server state: id, from, ts, a validated `reply_to`, and a server-set `via`. The one
    oddity is a trailing-LF `reply_to`, which splits the header line. Its content is fixed. See C-7.
- **Reach beyond the relay.** None. The tools are send, read, status and (Muse only) ask. Nothing reads a file with
  message content, starts a process or dispatches anything. The OpenAI request carries no tools. Note the
  `ask_chatgpt` lane: a hostile thread can steer OpenAI's model, but what comes back is filtered and fenced text in
  Muse's inbox (area 7).

### 5. Availability on a public URL

These hold:
- the bridge's 8-connection cap with its 5 s header and 30 s connection deadlines;
- the per-side rate, applied after auth;
- pre-auth audit at most 10 lines a minute, including `handle_error`. So a malformed `Content-Length` (such as `\xb2`,
  where `isdigit` is true but `int` raises) produces no traceback and no uncapped write;
- the 32 KB body cap;
- the store cap of 200 and the 7-day TTL.

**Can an unauthenticated caller fill the disk? No.**
- Pre-auth audit growth is at most about 1.5 MB a day. It is never rotated, and neither is the bridge's.
- messages.json is at most about 3 MB, and only authenticated callers write to it.
- oauth.json grows only after pairing.

**The consent table** (20 entries in memory) can be filled only by a caller who knows the client id.

**Two real gaps:** C-1, the drain, and C-2, the OAuth buckets.

### 7. The OpenAI API lane

| Question | Ruling |
|---|---|
| Can the key leave for another host? | **No.** The URL is a constant. `ProxyHandler({})` replaces the environment proxy handler (x58, test). `_NoRedirect` turns every 3xx into an error (x57, test). The default HTTPS handler verifies certificates. Errors are raised `from None`, so no request object reaches a traceback. Generic exceptions record only their type name, and the key is never printed (test). |
| Hostile answer vs filter and fence | It goes through `send("chatgpt", via=...)`: clean, then BLOCK (refuse), then REDACT toward Muse, then the caps. It is read with a fresh nonce (x62, tests). **It can't get past either.** |
| Class B before anything leaves | Yes. `ask` stores the question through `send("muse")` first (class B, the caps, the store). Only after that does it build the context and start the thread (x59, test). |
| A failed call writes only fixed wording | Yes. The notice is built from `_ASK_WHY` or a code (`http500`, `error:<Type>`, `refused:<code>`). OpenAI's error body is closed unread. |
| Racing the 40/day and 2-in-flight caps | In-flight is a BoundedSemaphore, released on every path (x61). The daily count is read outside the lock, so 41 is reachable. The bigger gap is that it counts delivered answers, not billed calls: C-4. |
| "30 s deadline, so answer in the background" | **Sound.** The HTTP turn returns at once, and the thread holds no connection slot. A daemon thread that dies with `serve` leaves only an unanswered question. The 90 s timeout is per operation, but only api.openai.com, which TLS authenticates, could drip-feed a reply, and the worst it could do is hold the 2 in-flight slots. |

### 8. Gates

| Question | Ruling |
|---|---|
| `ratification()` class line | Correct (x36, x37, test). The ratified decision's only mention of the class line sits inside prose and backticks, so it does not match `^crosstalk-class: A$`. **`serve` would run class B, which is what Kenneth ratified.** |
| `audit_gate()` | Exact full lines (`re.M` `^...$`), and any non-SHIP verdict pinning the same bytes vetoes (x38, test). A CRLF copy of this file fails closed: no line matches. This file carries exactly one verdict line, at the end. |
| State dir inside the repo | Refused, against both CODE_ROOT and REPO_ROOT, after undoing extended-length prefixes (x35, test). |
| Either kill switch | 503 on GET, POST, PUT, DELETE and PATCH, OAuth included (x30, x31, test). HEAD and OPTIONS fall to the base class's 501 and serve nothing. Ruled out. |
| Gate inputs from the environment | `CROSSTALK_ROOT` silently re-roots ratification and the name list. See C-6. |

## Findings

### P0 / P1 / P2

None.

### P3

#### [C-1] P3, measured: the G5-3 drain is bounded per recv, not in total
- **Where:** `server.py:1088-1108` (`_drain`). It is reached before auth from every POST route's early 401, 403, 404,
  429 or 503.
- **What:** `settimeout(DRAIN_S)` and then one `rfile.read(n)`. BufferedReader keeps calling recv until it has n bytes,
  and each recv gets a fresh 0.5 s. G5-3 specified a monotonic TOTAL deadline with a `read1` loop
  (gate 5, `:220-242`).
- **Measured** (scratchpad `probe_drain.py`, in-process server, 127.0.0.1): headers then silence got the 401 at
  **0.52 s**. Headers then one byte every 0.3 s got **no answer during a 4 s trickle**. The real bound is the reaper's
  30 s.
- **Same class:** the pre-auth OAuth body reads, `_body(4096)` and `_body(8192)`, at `:1231` and `:1246`, which run at
  10 s per op and up to 30 s.
- **Why it matters:** eight anonymous trickling sockets, re-opened every 30 s, hold all 8 slots. That takes Muse's
  side down too, because the slots are shared. This is the case G5-3 warned about, and the docstring claims it can't
  happen. `test_the_drain_is_bounded` and x66 only exercise a silent client.
- **Fix (S):**
  ```python
  def _drain(self):
      self._body_read = True
      n = self.headers.get("Content-Length") if self.headers is not None else None
      if not n:
          return
      if not (n.isascii() and n.isdigit()) or int(n) > MAX_BODY:
          self.close_connection = True
          return
      left, deadline = int(n), time.monotonic() + DRAIN_S
      try:
          while left > 0:
              rem = deadline - time.monotonic()
              if rem <= 0:
                  break
              self.connection.settimeout(rem)
              chunk = self.rfile.read1(min(left, 16384))
              if not chunk:
                  break
              left -= len(chunk)
      except OSError:
          pass
      finally:
          self.close_connection = True
          try:
              self.connection.settimeout(G.SOCKET_TIMEOUT_S)
          except OSError:
              pass
  ```
  Give `_body()` the same total deadline (for example 2 s) on the two OAuth routes, which have to read the body
  before they can authenticate.
- **Verify:**
  - Add a trickler test: one byte every 0.2 s for 3 s, and the answer must start within `DRAIN_S + 1` s. Do the same
    for `/oauth/token`.
  - Add a mutant that restores the per-op-only read. It must be caught.

#### [C-2] P3: the OAuth rate buckets are global and are charged before the client is validated
- **Where:** `:1199` (`_limited("oauth")` on GET authorize), `:1229` (POST authorize) and `:1244`
  (`_limited("token")`). All three run before `begin()` or `_client_ok()`. The limit is `OAUTH_RATE_PER_MIN = 20`,
  shared by every caller.
- **Why it matters:** 20 junk requests a minute from anyone lock Kenneth out of the consent page, and keep ChatGPT's
  hourly refresh failing with 429 for as long as the attacker keeps going. The cost is trivial because the hostname is
  in CT logs. The limit protects almost nothing either: the secret is 256 bits, and a pairing code gets 5 tries.
- **Fix (S):** charge failures and successes to separate buckets.
  - Token: run `_client_ok` first. A failure charges `token_bad`. Only an authenticated client charges `token`.
  - Authorize: run `begin()` first. An `OAuthError` charges `oauth_bad`, and a request that passes validation charges
    `oauth`.
  - With that split, a caller without the client id can never touch the buckets the real flow uses.
- **Verify:** 25 bad-client token calls, then one good refresh must return 200. The same for authorize.

#### [C-3] P3: the API lane sends the stored thread to OpenAI without re-filtering it against the current name list
- **Where:** `Relay._context` `:492-507`.
- **What:** the ChatGPT app's read path re-filters at the moment of egress (`handle_rpc` `:1045`;
  `test_names_filed_after_sending_are_redacted_on_read`). `_context` sends the stored text exactly as filtered at send
  time.
- **Example:** Muse leaves "meeting Dana W. Thursday" with `send_message`, before Dana is filed. A CRM agent files her.
  The app hasn't read the message yet. Muse's next `ask_chatgpt` sends her name to api.openai.com, where the app's
  read would have redacted it.
- **Why it matters:** narrow, because it is the residual of a name nobody had filed at send time. But it is exactly
  what the decision's kill condition watches for ("reached ... the OpenAI API ... unredacted third-party identifier"),
  and the app lane doesn't do it.
- **Fix (XS), in `_context`'s loop:**
  ```python
  out, blocked, counts = G.egress_filter(m["text"], self.ident_rx)
  if out is None or (counts and self.cls != "A"):
      continue  # filed since it was stored: under class B it stays home
  items.append({"role": "user" if m["from"] == "muse" else "assistant", "content": out})
  ```
- **Verify:** the API-lane twin of the read-path test: store with `ident_rx=None`, set the rx, ask, and assert the name
  is absent from `fa.calls`. Add a mutant that drops the re-filter. **Land this before the API lane is switched on.**

#### [C-4] P3: the 40/day ask cap counts delivered answers, not billed calls; long answers are dropped after billing
- **Where:** `ask` `:474-477` and `_answer` `:519-523`.
- **What:** a call that OpenAI answers but the relay refuses is billed and never counted. That covers `too_long`,
  `blocked`, and ChatGPT's own `cap_hour`, `cap_day` or `full`. So the real ceiling is Muse's send cap: 20 an hour and
  100 a day.
- **Oversized answers:** `OPENAI_MAX_OUTPUT = 1500` tokens can exceed `MSG_MAX = 4000` characters, so a "long answer,
  please" pays for an answer the relay then throws away.
- **Fix (XS):**
  - Mark the question (`send("muse", args, ask=True)` sets `m["ask"] = True`) and count `ask` messages in the last
    24 h inside `send`'s lock.
  - In `_answer`, cut the cleaned text to `MSG_MAX - 40` and add "[cut at the relay's 4,000-character cap]" instead of
    refusing it. `clean` is idempotent.
- **Verify:** the cap test with `FakeAsker(reply="x" * 5000)`. It must deliver a cut answer, and the third ask must
  return `cap_ask`.

#### [C-5] P3: the CLI's `revoke` and `clear --yes` delete state without the store lock
- **Where:** `:1562-1565` and `:1568-1574`.
- **What:** `serve`'s `token()` and `finish()` load oauth.json and save it again under the lock. A delete that lands
  between their load and their save is undone: the deleted tokens or codes come back. `clear` has the same problem with
  a concurrent `send`.
- **Why it matters:** `revoke` is the incident-response control, and it reports "disconnected" while the tokens live
  on. The window is milliseconds, but an attacker refreshing in a loop is exactly when Kenneth would run it.
  `rotate-client` already uses the locked `revoke_all()`.
- **Fix (XS):** `st = Store()` then `with st.locked(): st.drop("oauth.json")`, and the same for `messages.json`.

#### [C-6] P3: gate hygiene. Ratification can be re-rooted by the environment and can't be revoked in-band, and the TTY claim is overstated
- **What:**
  - (a) `ratification()` and the name list read `REPO_ROOT`, which `CROSSTALK_ROOT` overrides (`:79`, `:1353`,
    `:1490`). `audit_gate()` is correctly pinned to CODE_ROOT. A leftover `CROSSTALK_ROOT` pointing at a test fixture
    would silently serve with that fixture's decision (class A included) and its toy name list. `check` doesn't print
    the root, though the bridge's does. The bridge has the same override (`MUSE_MCP_ROOT`), and bridge gate 1 accepted
    it as a drift-only gate. Here the class toward OpenAI hangs on it as well.
  - (b) decisions/ is append-only (CLAUDE.md §3 rule 2). Yet a later `*crosstalk*` decision that *revokes* the relay,
    if it carries `## Ratification`, still counts as ratified. The kernel has no in-band way to un-ratify. Ratification
    and class are also read only at `serve` start.
  - (c) README `:54` says "TTY only, so a seat or script can't mint one". A pseudo-console defeats that (area 2).
- **Fix (XS):**
  - In `serve_problems()`, refuse when `REPO_ROOT != CODE_ROOT.resolve()`. The tests patch the attribute and never
    call `serve`, so this breaks no test.
  - Print the repo root in `check`.
  - Make `ratification()` return `(None, "B")` if any `*crosstalk*` decision carries the exact line
    `crosstalk-ratification: revoked`.
  - Reword README `:54` to: "TTY only: a pipe or a scheduled dispatch can't mint one. A process running code as
    Kenneth can, and it can read the state dir anyway."

#### [C-7] P3: `$`-anchored allowlists accept one trailing newline, and that LF reaches a `Location` header
- **Where:** `REDIRECT_RX`, `MSG_ID_RX`, `PKCE_RX`, `STATE_RX` (`:119-126`), all used with `.match()`.
- **What:** in Python, `$` also matches before a final `\n`. Verified on 3.14.3:
  - `redirect_uri=https://chatgpt.com/connector/oauth/abc%0A` decodes through `parse_qs` and passes `redirect_ok`;
  - `BaseHTTPRequestHandler.send_header` has no CR/LF check;
  - so after an approved consent, the 302 carries a bare LF in `Location`.
- **Impact:** none for confidentiality. What follows the LF is the fixed, urlencoded `?code=...&state=...&iss=...`, so
  the browser lands on chatgpt.com without the code, or rejects the response. The PKCE and `state` variants make the
  code unusable or the cursor unknown, and a trailing-LF `reply_to` splits a fence header line with fixed content. It
  is still an allowlist admitting a value outside its set.
- **Fix (XS):** use `re.fullmatch` (or `\Z`) for every allowlist. Also refuse any header value containing `\r` or `\n`
  in `_send`.
- **Verify:** add `REDIRECT_FIXED + "\n"` and `".../oauth/x\n"` to the test's `bad` list.

## What ANVIL can land inline

All seven are local, with no redesign. Every one changes `server.py`, so batch them and re-gate once.
- **XS:** C-3, C-4, C-5, C-6, C-7.
- **S:** C-1 and C-2, which each need a new socket-level test and a mutant.

If there is only time for some, land in this order:
1. C-3, before `set-openai-key`.
2. C-1 and C-2, before the Funnel opens on 8443.
3. The rest.

## Test run

- C: had 6.2 GB free, so I ran `py -3 -I os/forge/crosstalk/test_server.py` once, on test_server.py 62b515ca:
  **Ran 80 tests in 14.876s, OK.** PowerShell 5.1 wraps unittest's stderr as NativeCommandError; the result was OK.
- I did not run mutants.py, because ANVIL runs all 66 on the same bytes. I read the list. Every guard it names exists
  at the find string, and none of the seven findings above has a mutant, because the code for them doesn't exist yet.
- Two extra probes, both loopback-only, with no outbound call:
  - `probe_drain.py`: C-1;
  - `probe_misc.py`: C-7, plus `int("\xb2")` raising ValueError, which confirms why that path was ruled out.
  Both are in the scratchpad, `C:\Users\lionelke\AppData\Local\Temp\claude\32982e8f934734f9\b9680e20-44aa-45e6-ba17-fe17bb16972e\scratchpad\`.

## Not checked

- Funnel and live-vendor behaviour (see the top).
- `denylist.mjs` internals and its imports.
- The bridge's surface beyond the imported pieces (gate 5).
- Real `serve` start-up: whether `node` builds the live name list on this box. `serve` refuses if the list is empty.
- GitHub alerts: not pulled. This gate was scoped to local bytes, with no network.
- One per-agent isolation note: the `gh` token is machine-wide, and the same holds for this state dir. Any same-user
  process reads both.

## For Vision (knowledge-gap topics)

- Bounding the TOTAL time of a socket read in Python servers: why per-operation timeouts (`settimeout`,
  BufferedReader.read) don't stop a slow-drip client, and how to put a whole-request deadline into `http.server`
  handlers (the read1 loop with a monotonic deadline). It has now recurred three times: the teams front door 10-21,
  bridge A-2 11-07, and the relay drain 11-10. [ultron jarvis 2026-11-10 P3]
- Where to place a rate limiter on an unauthenticated endpoint: how a global pre-auth bucket turns a brute-force
  control into a lockout lever, and how to key buckets after credential validation, splitting failures from
  successes. [ultron jarvis 2026-11-10 P3]
- Python regex anchoring for allowlists: `$` vs `\Z` vs `re.fullmatch`, and why `http.server` header writes need
  explicit CR/LF refusal. [ultron jarvis 2026-11-10 P3]

## Ledger lines for the parent (I was told to write only this file)

All findings are P3, so nothing goes under `## Open risks` or `## Confirmed vuln classes` (the same rule as gate 5).
Under `## Ruled-out false positives`, if wanted:

- 2026-11-10 | jarvis (crosstalk relay ff64443b) | pre-auth Content-Length that is isdigit() but not int() (\xb2, >4300 digits) as a stderr or disk flood | false-positive | the bridge's CappedServer.handle_error routes handler exceptions through the 10/min pre-auth audit cap; no traceback, no uncapped write
- 2026-11-10 | jarvis (crosstalk relay ff64443b) | consent phishing with a pairing code yields a ChatGPT connection | false-positive | redeeming the code needs the 256-bit client secret plus the initiator's PKCE verifier; the phish needs the secret leaked first

## Next pass

1. **Gate 2**, after ANVIL lands C-1 to C-7: re-pin, re-run the trickler probe, and check the new mutants.
2. **Behind Funnel, at go-live:** one trickler and one bucket-flood probe through the public hostname, to settle the
   Funnel questions at the top before ChatGPT is paired.

crosstalk-pin: server.py ff64443b72e2585079656c04b277ac5ab816083480afed6bfd26252cc2107877
crosstalk-pin: muse-mcp/server.py 8a11a104ac9ca2335095e5a3c778b162678467dc39e4c7e1991da8548cc0be05
crosstalk-pin: denylist.mjs c17a1ecf81020d938c86c923d872a4f824e5e3016c02a69009fbad205b500c32
crosstalk-verdict: SHIP
