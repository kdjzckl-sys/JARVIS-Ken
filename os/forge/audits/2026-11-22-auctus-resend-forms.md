---
agent: ultron
mode: audit
surface: auctus-site
date: 2026-11-22
scope: Auctus site Resend mail surfaces (api/_mail.js, contact.js, subscribe.js @ b9b03e5, unchanged since c0ff56a) + JARVIS bin/newsletter send_issue.py, ship-tuesday.ps1, build.py ISSUES/hold/publish logic, the JARVIS-Newsletter-Ship task, and the laptop key at rest
verdict: PASS-WITH-FIXES
p0_count: 1
p1_count: 3
p2_count: 5
p3_count: 5
vision_topics: 3
top_finding: a Resend key whose full value was printed into a session transcript is still undeleted (prefix re_QQPHDLai); delete it in the Resend dashboard today
---

# Auctus site + newsletter: Resend mail surfaces, security gate (2026-11-22)

## Verdict

**PASS-WITH-FIXES. P0 1 · P1 3 · P2 5 · P3 5.**

The code is sound where it counts. Keys stay server-side, the inbound mail is plain text, recipients are fixed or validated, the origin check is exact-match, and the dry run makes no network call (I verified that under a socket tripwire). What fails is the abuse model on the public endpoints, one invariant the send path skips (`hold`), a key sitting in the inherited User environment, and an at-least-once ledger on an irreversible broadcast.

**It turns into PASS when every item under "Fixes that turn this into a PASS" is done.** That means P0-1, P1-1, P1-2, P1-3, P2-1 through P2-5, and the decision record. The P3s are this-month hygiene and are not part of the PASS bar.

## Premise correction (read this first)

- **The keys are already set and the lane is live.** The setup doc records it: live at ~00:45 ET 11-22, Vercel Production redeployed as b9b03e5, and the review "skipped on Kenneth's go". The laptop User env holds `RESEND_API_KEY` (36 chars, `re_`), `RESEND_SEGMENT_ID` = dfd2beeb-88d5-4cc1-87d6-a5aa5ddb420a and `NEWSLETTER_FROM` = `Kenneth Lionel <kenneth@auctussystemsops.com>` (checked by name and length, not by value). "Kenneth sets keys only on a PASS" can't hold any more. This verdict names what has to change on the live system.
- **The ship task fires Tuesdays at 05:45 ET plus a random delay, not 06:45.** The next run is 11-24 05:47. It is Interactive (runs only while Kenneth is logged on), MultipleInstances=IgnoreNew, StartWhenAvailable=False, and LastTaskResult on 11-17 was 1.
- **Tuesday 11-24 broadcasts issue 13 with no human in the loop.** The dry run of the real script confirms issue 13 (the-59-percent), an unsubscribe link present and the postal address present.
- **The leaked key.** I found no copy of `re_QQPHDLai` in any transcript under `~/.claude/projects` or in TORQUE's scratch, and I could not locate TORQUE's session transcript. So I can't say where the value sits now. I can say it hasn't been deleted: the setup doc lists it as OWED.

### Do before Tuesday 05:45 ET (cannot wait for the full PASS)

1. **Kenneth:** delete the leaked key (P0-1). While in API Keys, delete any key not named for a live caller.
2. **Kenneth:** on Vercel, set `CONFIRM_SUBSCRIBERS=0` and redeploy. This closes the third-party mail path (P1-3) in one step until double opt-in ships.
3. **Kenneth, Monday night:** open the "The Bottleneck" segment in Resend and confirm every contact is a real person who signed up. Since 00:45 anyone could have stuffed it, and every stuffed address gets issue 13.
4. **TORQUE:** the one-line `hold` check in send_issue.py (P1-1).

Tuesday's broadcast itself can run once 1-4 are done. The other open items don't make issue 13's send unsafe.

## Scope

- **Read:** `Auctus Website New/api/_mail.js`, `contact.js`, `subscribe.js`; `contact/index.html` and `subscribe/index.html` (response handling); `vercel.json`; site git log (no commit touches `api/` after c0ff56a, tree clean at b9b03e5). JARVIS `bin/newsletter/send_issue.py`, `ship-tuesday.ps1`, `build.py` (imports, ISSUES, hold, main), `bin/auctus/booking.py` and `figures.py` (import-time behavior only), `bin/outbound/gate.config.json` (physical_address value), the `JARVIS-Newsletter-Ship` task definition, `runtime/newsletter/ship.log` tail, and the jarvis-voice email channel config and allowlist logic.
- **Docs read today:** Resend create-api-key, create-contact, create-broadcast and idempotency-keys; the Resend broadcasts intro; Vercel request headers.
- **No** Resend API call, **no** Vercel call, **no** send, **no** ship run. Both repos untouched. Tests ran only on copies in my scratch.

## Threat model

1. **A subscription-bombing botnet.** It signs a victim's address up to hundreds of sites' newsletters to bury a fraud alert. Today `/api/subscribe` is a target: it mails any typed address from `hello@auctussystemsops.com` (DKIM-signed, DMARC-pass) with 60 characters of attacker text at the top.
2. **A spammer or phisher who wants a reputable sender.** Same endpoint: the attacker picks the recipient and a link, and the mail rides Kenneth's verified domain. The cost lands on auctussystemsops.com's reputation and on the Resend account, which also carries the contact form and the newsletter.
3. **A local process or agent that dumps env.** It reads a Full-access key from the User environment that every child process inherits, including headless lanes on third-party model providers.
4. **Kenneth or an agent under time pressure.** They rerun a "send FAILED: timed out" broadcast, or ship with `-Date` to test, and mail the whole list twice or early.

## Answers: TORQUE's five

1. **Abuse: not enough.** The Origin header is a browser-only signal: any script sets it, and A10 passed with curl-style headers. The throttle is per IP and per warm instance. In A7, 50 IPs sent 50 confirmations to third parties, and in A8 a 5,001-IP flood clears the map and resets every IP's budget. The honeypot only stops naive bots. The fix is **Cloudflare Turnstile verified server-side** on both endpoints (the DNS is already on Cloudflare). A shared store (KV or Upstash) is optional afterwards (P3-2). Vercel does overwrite a client-sent X-Forwarded-For on non-Enterprise plans, so the per-IP key is a real IP. That part holds.
2. **Key scope: split the keys, but scope can't narrow.** Resend has exactly two scopes. `full_access` "can create, delete, get, and update any resource". `sending_access` "can only send emails" and can be restricted to one domain. `POST /contacts` and `POST /broadcasts` both need Full. So the Vercel key is Full because of `/contacts` (contact.js alone could run on sending_access, but it shares the project env with subscribe.js, so splitting inside Vercel gains nothing). The laptop key is Full because of `/broadcasts`. **Use two different Full keys**, one per caller, named for the caller. That buys independent revocation and attribution, not less power. By the docs' wording a Full key can also create keys (the create-key page doesn't say which scope it needs), so a rotation means listing every key and deleting the unknown ones.
3. **Header injection: the cleaner isn't sufficient as written.** `clean()` keeps `\t \n \r`. In A1 the subject came out `Website message from Bob\r\nBcc: victim@example.net\r\nX: y`. Bidi and zero-width characters survive too (A2). Resend builds the MIME from JSON, so a working header injection is unlikely, but I can't verify it without a live call. The fix is one regex (P2-4). The email regex is fine: `reply_to` can't carry whitespace or separators.
4. **Subscription abuse: double opt-in is required before broadcasts.** Single opt-in plus a confirmation email is the worst combination. The confirmation is the abuse vector, and the opt-in is never actually confirmed. At list sizes in the tens, one stuffed address that complains is a multi-percent complaint rate on a domain the business depends on. The design and fix are in P1-3.
5. **Framer: more than an ALLOWED_ORIGINS entry.** If auctussystemsops.com points at Framer, `/api/*` stops reaching Vercel. The API then needs its own origin (for example `api.auctussystemsops.com`) and real CORS. Today OPTIONS answers 405 with no `Access-Control-Allow-Origin` (A9), so a cross-origin JSON post is blocked by the preflight. Allow exact origins only, never a `*.framer.website` / `*.framer.app` pattern, because every Framer customer's site would then pass. A Framer native form that posts to a webhook goes server to server with no browser Origin, so it needs a shared secret or a signature check instead of the origin check. Verify whether Framer signs those posts before relying on it.

## Answers: ANVIL's 6-10

6. **Rules in code.**
   - *Segment:* enforced in code. The only audience in the payload is `RESEND_SEGMENT_ID`. The key itself can reach any segment, so this is a code-level control, not a credential-level one.
   - *Unsubscribe:* present (`{{{RESEND_UNSUBSCRIBE_URL}}}`, the documented variable) but never asserted. Whether Resend adds List-Unsubscribe headers automatically is not stated on the pages I read.
   - *Postal address:* set. `physical_address` is 61 characters and real, but the code **fails open**: with an empty value it sends without one (L2). That's P2-1, the same class as the 09-28 send_cdp P2-5.
7. **The headless path.**
   - *Ledger:* at-least-once. A 200 with a non-JSON body raises an uncaught JSONDecodeError after the broadcast went out, and the rerun sends again (L3: 2 POSTs). A timeout after acceptance exits 1, and the rerun sends again (L4: 2 POSTs). Two concurrent runs send twice (L5). The ship task itself doesn't retry: a rerun finds "no change" and returns before the send. So the double send comes from a manual rerun or a manual run overlapping the task. P2-2. This is the class fixed on 09-28 (send_cdp P1-1), back again.
   - *ET vs UTC:* no boundary problem. The box is Eastern, and build.py, ship-tuesday and send_issue all use the local date, with the task firing at 05:45 ET.
   - *Re-dated issue:* same slug is not re-sent (L7). A renamed slug is re-sent. Any of the 12 back-catalog issues re-dated into the window would be sent, because the ledger is empty for all of them.
   - *Preview builds:* `--preview-links` and `--all-published` can't trigger a send. send_issue reads ISSUES dates, never build output, and ship-tuesday re-renders without flags before `git add`.
   - *Future-dated issues:* blocked by `date <= today`, but "today" is the caller's `--date`. `ship-tuesday.ps1 -Date 2026-12-01` without `-DryRun` publishes and mails a future issue (L6). P2-3.
   - *Held issues:* **not checked by send_issue (L1).** A hold changes the rendered page (an "On hold, failed source audit" banner), which dirties the tree, so the ship pushes and the send fires. P1-1.
8. **Key at rest.** Covered with Q2 under P1-2. `setx` puts a Full key into every process started since 00:45, including headless loops and any lane running on a third-party model. One env dump in a prompt is Class A credential egress.
9. **Abuse of others.** Covered with Q1/Q4 under P1-3. A3 shows a confirmation going to `victim@example.net`, from `hello@auctussystemsops.com`, opening `Hi verify now at https://evil.example/x`. A cold start resets the per-instance throttle, and IP rotation never hits it (A7).
10. **Inbound.**
    - *What holds:* the mail is plain text, no visitor HTML is rendered, recipients are fixed, and hermes-mail fences every field as untrusted. The jarvis-voice email *command* channel is `enabled: false` with `allowed_senders: []`.
    - *Residual:* the subject and the body's `From:` line are visitor-typed. Gmail auto-links URLs in plain text. The mail arrives from Kenneth's own domain with DMARC passing, because Resend signs for it.
    - *Standing constraint:* never put the `MAIL_FROM` address or domain in `email.allowed_senders`, or in any filter or triage rule that trusts own-domain mail. Doing that would make the public form a command path (P3-3).

## Findings

### P0: fix today

#### [P0-1] A Resend key with its full value exposed is still undeleted
- **Where:** the Resend dashboard, key "Auctus Website (contact + newsletter)", prefix `re_QQPHDLai`. Its value was printed into TORQUE's session transcript by a DOM check (`os/auctus/site/2026-11-22-resend-setup.md`, "OWED by Kenneth").
- **What:** a credential with no legitimate caller left, exposed in plaintext, not revoked. Its scope is unknown; the name suggests it was made for contacts, which would make it Full.
- **Why it matters:** if it is Full, anyone holding it can send as auctussystemsops.com, read every contact, broadcast to the segment, change domains, and by the docs' wording mint new keys that survive its deletion. Transcripts get copied (handoff briefs, observation logs, exports).
- **Fix:** Resend, API Keys: delete it. In the same visit, delete every key not named for a live caller. The agent was refused the deletion, so this is Kenneth's.
- **Effort:** XS (30 seconds).

### P1: fix this week (P1-1 before Tuesday)

#### [P1-1] send_issue.py broadcasts held issues
- **Where:** `bin/newsletter/send_issue.py:97-100`. build.py:651-656 declares "A held issue NEVER publishes, whatever its date says and whatever flags are passed... must not be overridable from a scheduled job."
- **What:** the `due` filter checks date, window and ledger, never `hold`. A hold changes the page, so the headless ship pushes and then mails the held issue (L1: `SENT issue 13` with `hold` set). A manual `send_issue.py --slug` skips the check too.
- **Why it matters:** an issue that failed its source audit lands in every subscriber's inbox, and email can't be recalled. That's the one control the newsletter's "every figure cited" positioning rests on.
- **Fix:**
  ```python
  due = [i for i in due if not i.get("hold") and i["slug"] not in done
         and dt.date.fromisoformat(i["date"]) <= today]
  ```
  Plus a test: a held issue in the window yields "nothing due".
- **Effort:** XS.

#### [P1-2] A Full-access key lives in the User environment, inherited by every process
- **Where:** `HKCU\Environment\RESEND_API_KEY`, set by setup step 5 (`setx`). It is the same key as Vercel's, "Auctus Website v2".
- **What:** every process started since 00:45 holds it: headless loops, `claude -p` dispatches, and any third-party-model lane, unless its launcher scrubs env, which I didn't verify. One key serves both the public site and the laptop, so rotating one breaks the other.
- **Why it matters:** a single `env` / `Get-ChildItem env:` / debug print inside an agent puts a Full key into a prompt. On a non-Anthropic lane that is Class A credential egress. The blast radius is the whole Resend account.
- **Fix (Kenneth then TORQUE):**
  1. In Resend, create `auctus-site-vercel` (Full) and `auctus-newsletter-laptop` (Full). Put the first on Vercel (sensitive) and redeploy, then delete "Auctus Website v2". It has been inherited for a day and serves two callers, so rotate it rather than keep it.
  2. Run `[Environment]::SetEnvironmentVariable('RESEND_API_KEY', $null, 'User')`.
  3. Run `Read-Host -AsSecureString 'Resend laptop key' | Export-Clixml "$env:LOCALAPPDATA\jarvis\resend-newsletter.xml"`. DPAPI, current user.
  4. ship-tuesday.ps1 loads the key only around the mail call:
     ```powershell
     $k = Import-Clixml "$env:LOCALAPPDATA\jarvis\resend-newsletter.xml"
     $env:RESEND_API_KEY = [Runtime.InteropServices.Marshal]::PtrToStringBSTR([Runtime.InteropServices.Marshal]::SecureStringToBSTR($k))
     try { $mail = & python (Join-Path $PSScriptRoot 'send_issue.py') --date $Date 2>&1 } finally { Remove-Item Env:RESEND_API_KEY -ErrorAction SilentlyContinue }
     ```
  `RESEND_SEGMENT_ID` and `NEWSLETTER_FROM` aren't secrets and can stay in the User env. Be clear about the limit: DPAPI stops inheritance and env dumps, not malicious code running as the same user.
- **Effort:** S.

#### [P1-3] /api/subscribe mails attacker text to any address and single-opts it into the broadcast list
- **Where:** `api/subscribe.js:17-53`, `api/_mail.js:39-54`.
- **What:** in A3, a confirmation went to an arbitrary address from Kenneth's verified domain with `first_name` (60 characters, including newlines and URLs) as its first line. In A7, 50 IPs produced 50 third-party confirmations and 150 Resend calls in one window. Each address goes straight into the segment with `unsubscribed:false`, so it also gets every Tuesday broadcast. The contact form has the same missing challenge; it only floods Kenneth's inbox and quota.
- **Why it matters:** subscription bombing and spam on auctussystemsops.com, and complaints and bounces on the Resend account that carries all three mail flows. Typos and stuffed addresses bounce on every broadcast.
- **Fix (TORQUE, plus Kenneth for the Turnstile site and env):**
  - **(a) Turnstile on both forms, verified server-side before any Resend call.** In `_mail.js`, run this after the honeypot inside `gate()`, and fail closed:
    ```js
    async function humanOk(req, body) {
      if (!process.env.TURNSTILE_SECRET) return false;
      const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim();
      const r = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', {
        method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: new URLSearchParams({ secret: process.env.TURNSTILE_SECRET, response: clean(body['cf-turnstile-response'], 2048), remoteip: ip }) });
      const j = await r.json().catch(() => ({}));
      return j.success === true && ['auctussystemsops.com', 'www.auctussystemsops.com'].includes(j.hostname);
    }
    // in gate():  if (!(await humanOk(req, body))) { send(res, 403, { ok: false, reason: 'challenge' }); return null; }
    ```
    Check the field names against Cloudflare's current siteverify docs.
  - **(b) Double opt-in.** `/api/subscribe` creates **no** contact. It mails a signed link and nothing else, and the mail carries **no visitor-typed text**:
    ```js
    const exp = Date.now() + 48 * 3600e3;
    const sig = crypto.createHmac('sha256', process.env.CONFIRM_SECRET).update(`${email}|${exp}`).digest('base64url');
    const link = `https://auctussystemsops.com/confirm?e=${encodeURIComponent(email)}&x=${exp}&s=${sig}`;
    text: `Someone asked to subscribe this address to The Bottleneck at auctussystemsops.com.\n\nConfirm: ${link}\n\nIf it wasn't you, ignore this and nothing happens.`
    ```
    `/confirm` is a static page with a **Confirm button that POSTs** to `/api/confirm`. It must not be a GET that subscribes, because mail-security link scanners prefetch GETs and would confirm everyone. `/api/confirm` checks `exp > now` and the HMAC with `crypto.timingSafeEqual`, then calls `POST /contacts` and notifies Kenneth. If you want `first_name`, carry it inside the signed payload; never echo it into an outbound mail.
  - **(c) Interim, today:** set `CONFIRM_SUBSCRIBERS=0` on Vercel until (a) and (b) ship.
- **Effort:** M (about 2 hours with tests).

### P2: fix with the PASS batch (each is a few lines)

#### [P2-1] The CAN-SPAM postal address and unsubscribe link fail open
- **Where:** `send_issue.py:75,84,108-116`.
- **What:** an empty `physical_address` renders the footer without an address and sends anyway (L2). The unsubscribe variable is never asserted.
- **Fix:** add this before the POST, and run it in the dry run too:
  ```python
  if not postal().strip() or "{{{RESEND_UNSUBSCRIBE_URL}}}" not in html:
      print("REFUSED: postal address or unsubscribe link missing"); return 5
  ```
- **Effort:** XS.

#### [P2-2] At-least-once ledger on an irreversible broadcast
- **Where:** `send_issue.py:96-131`.
- **What:** the ledger row is written only after a parsed 200. A non-JSON 200 raises an uncaught error after the send (L3). A timeout after acceptance exits 1 (L4). There's no lock (L5). Each case mails the whole list twice on a rerun.
- **Fix:** at-most-once, the 09-28 CLICKING pattern.
  1. Take `os.open(LOCK, O_CREAT|O_EXCL|O_WRONLY)` on `sent.lock`; if it exists, exit 3 and name the path.
  2. Re-read the ledger under the lock, and treat any row for a slug (pending or sent) as done.
  3. Append and fsync `{"slug", "state": "pending"}` before the POST.
  4. Catch `ValueError` with the network errors as an *ambiguous* outcome.
  5. Append `state: "sent"` with the broadcast id on success.
  6. Unlock in `finally`.
  An ambiguous outcome leaves the slug blocked and prints "check the Resend dashboard". A resend then takes a deliberate `--slug X --force-resend` by hand. Resend's Idempotency-Key covers `POST /emails` and `/emails/batch` only, not `/broadcasts`, so the guard has to be local.
- **Effort:** S.

#### [P2-3] `--date` is trusted on a live send
- **Where:** `send_issue.py:91-100`, `ship-tuesday.ps1:31,96`.
- **What:** `-Date` without `-DryRun` publishes and mails a future issue (L6).
- **Fix:**
  - In send_issue: `if not a.dry_run and today != dt.date.today(): print("REFUSED: --date is for --dry-run only"); return 2`.
  - In ship-tuesday: `if ($PSBoundParameters.ContainsKey('Date') -and -not $DryRun) { throw '-Date is for -DryRun only' }`.
- **Effort:** XS.

#### [P2-4] CR/LF, tab and Unicode format characters reach the subject
- **Where:** `_mail.js:31-33`, `contact.js:29`, `subscribe.js:31-32`.
- **What:** A1 and A2. Whether Resend strips them is unverified.
- **Fix:** add a single-line cleaner for anything that reaches a subject or a first line. Keep `clean()` for the message body.
  ```js
  function line(v, max) { return clean(v, max).replace(/[\r\n\t\u0085\u2028\u2029]+/g, ' ').replace(/\p{Cf}/gu, '').trim(); }
  ```
  Use it for `name`, `first_name` and `company`.
- **Effort:** XS.

#### [P2-5] `POST /contacts` always asserts `unsubscribed: false`
- **Where:** `subscribe.js:20` (A4).
- **What:** Resend's create-contact docs don't say what happens to an existing contact. `unsubscribed` is global ("unsubscribed from all Broadcasts"). If the call upserts, a stranger can re-subscribe someone who opted out, which breaks CAN-SPAM's opt-out duty.
- **Fix:** drop the field from the payload. A new contact defaults to subscribed. Don't test the upsert live on a real address.
- **Effort:** XS.

### P3: backlog (not in the PASS bar)

- **[P3-1] Subscribe leaks contact existence and misreads errors.** The response returns `already` (A6: an enumeration oracle). A non-409 error whose text contains "exist" (for example a wrong segment id) is answered as success and notifies Kenneth (A5). **Fix:** return `{ ok: true }` only; treat only `c.status === 409` as already; return 502 otherwise.
- **[P3-2] The throttle is per instance, and clearing the map resets everyone (A8).** **Fix:** after Turnstile, evict the oldest keys instead of `hits.clear()`; add a shared daily cap (KV/Upstash) if abuse shows.
- **[P3-3] Inbound hygiene.**
  - Fix the subject prefix to `[auctussystemsops.com form] …`.
  - Label the body line `Visitor-typed: <name> <email>`.
  - Send form mail from a dedicated `forms@` address, so own-domain trust can never extend to stranger text.
  - Keep the standing rule: never allowlist `MAIL_FROM` in jarvis-voice `email.allowed_senders`.
- **[P3-4] The headless ship commits the whole index.** `ship-tuesday.ps1:84` runs `git commit -m $msg`, which commits anything already staged in the site repo. An unreviewed staged `api/` change would then deploy on a Tuesday with no human present, which is the opposite of what the comment intends. **Fix:** `git commit -m $msg -- newsletter sitemap.xml`.
- **[P3-5] A residential address goes in every broadcast.** `physical_address` reads as a residential unit and will reach every address on the list, stuffed ones included. CAN-SPAM (16 CFR 316.2) accepts a USPS-registered PO box or a CMRA private mailbox. Kenneth's call.

**Not security, noted:**
- A missed Tuesday is never mailed. StartWhenAvailable is off, the window is 3 days, and a ship rerun returns before the send.
- Two issues due at once mails only the latest (L8).
- In PS 5.1, `2>&1` with `$ErrorActionPreference='Stop'` makes any Python stderr a terminating error, so the mail's stdout is lost from ship.log on failure.

## Fixes that turn this into a PASS

| # | Fix | Owner | Effort |
|---|---|---|---|
| P0-1 | Delete key `re_QQPHDLai…`; delete every key not named for a live caller | Kenneth | XS |
| P1-1 | `not i.get("hold")` in send_issue's due filter, plus a test | TORQUE | XS |
| P1-2 | Two fresh Full keys (site / laptop), delete "Auctus Website v2", remove the User env var, store in DPAPI | Kenneth | S |
| P1-2 | ship-tuesday loads the key process-scoped around the mail call only | TORQUE | XS |
| P1-3 | Turnstile site + `TURNSTILE_SECRET` and `CONFIRM_SECRET` on Vercel; `CONFIRM_SUBSCRIBERS=0` until double opt-in ships | Kenneth | S |
| P1-3 | Server-side Turnstile on both endpoints; double opt-in (POST-confirm page, HMAC link, no visitor text in outbound mail), plus tests | TORQUE | M |
| P2-1 | Refuse the send without a postal address or the unsubscribe variable | TORQUE | XS |
| P2-2 | At-most-once ledger: O_EXCL lock, pending row before the POST, ambiguous outcome blocks | TORQUE | S |
| P2-3 | `--date` / `-Date` refused on live sends | TORQUE | XS |
| P2-4 | Single-line cleaner (CR/LF/tab/Cf) on subject fields | TORQUE | XS |
| P2-5 | Drop `unsubscribed: false` from `POST /contacts` | TORQUE | XS |
| Record | File the standing "consented newsletter subscribers only" auto-send exception as a decision, with a kill condition (e.g. any mail to a non-subscriber, or complaint rate above 0.1%) and a kill-check date (`os/auctus/2026-11-21-asks-for-jarvis.md` item 4) | JARVIS | XS |

PASS needs every row done, TORQUE's 16 tests still green, and new tests for L1, L2, L3/L4/L5, L6, A1, A3 and A4 (the cases in this audit's scratch). Send the delta back for a re-gate. It's a diff read, not a re-audit.

## Tests run

All runs were at 1,550 MB free or more. Scratch: `C:\Users\lionelke\AppData\Local\Temp\claude\32982e8f934734f9\4738f4c0-e1af-4cad-bc4b-4c8e7cf8819d\scratchpad\resend\`.

- **TORQUE's 16** (`test_api_copy.js`, a copy): 16/16 green.
- **Ultron attack cases** (`attack_api.js`; loads the real api files read-only, fetch mocked): all 10 reproduced.
  - A1: CR/LF kept in the subject.
  - A2: bidi and zero-width characters kept.
  - A3: a third-party confirmation from hello@ with attacker text.
  - A4: `unsubscribed:false` sent.
  - A5: a 404 "Segment does not exist" answered 200 `{ok:true, already:true}`.
  - A6: `already` returned to the visitor.
  - A7: [50 passed, 50 third-party mails, 150 calls].
  - A8: same IP 429 before a flood and 200 after it.
  - A9: OPTIONS 405 with no ACAO.
  - A10: a scripted client with a spoofed Origin gets 200 and the mail is sent.
- **Ledger and date suite** (`ledger_tests.py`; a copy of send_issue.py in a fake tree, fake build.py, mocked urlopen, socket audit-hook tripwire):
  - L1: held issue SENT.
  - L2: sent with no postal address.
  - L3: JSONDecodeError, then 2 POSTs.
  - L4: rc 1, then 2 POSTs.
  - L5: 2 POSTs from 2 concurrent runs.
  - L6: future issue sent.
  - L7: same slug not re-sent; renamed slug sent.
  - L8: only the latest of two due.
- **Real `send_issue.py --date 2026-11-24 --dry-run`** (`tripwire_dryrun.py`; `py -3 -I -B`, the key popped, audit hook on socket, urllib, subprocess and file writes): no trip, exit 0. Output: "would email issue 13 (the-59-percent)", 9,320 chars of html, unsubscribe True, postal True. Segment and from showed `<unset>` only because my process predates the setx.

## Not checked

- **Live Resend behavior:**
  - whether `POST /contacts` upserts or re-subscribes an existing or unsubscribed contact (the docs are silent);
  - whether Resend strips CR/LF from a subject;
  - whether broadcasts add List-Unsubscribe headers automatically (the pages I read are silent);
  - the leaked key's scope;
  - current segment membership;
  - plan quotas and suspension thresholds.
- **Vercel's deployed state.** I made no Vercel call and relied on a clean tree at b9b03e5 with no `api/` change since c0ff56a.
- **Hermes profiles and headless launchers.** I didn't check whether any of them scrub inherited env before reaching a third-party model.
- **TORQUE's transcript.** I couldn't locate it, so I can't confirm where the leaked value sits.
- **Framer's webhook signing.**
- **`bodies/*.html`.** Who wrote it, and its regex script strip. It is first-party content and mail clients don't run script, so it's low priority.

## Security ledger entries (for the parent: this run is walled out of `areas/learning/security-ledger.md`)

- 2026-11-22 | auctus-site (Resend) | exposed Resend key undeleted (re_QQPHDLai) | open | P0; delete in dashboard
- 2026-11-22 | auctus (bin/newsletter send_issue.py) | send path ignores build.py `hold` invariant | open | P1; one-line filter
- 2026-11-22 | auctus (laptop) | Full Resend key in User env inherited by every process | open | P1; DPAPI + process-scoped + split keys
- 2026-11-22 | auctus-site (/api/subscribe) | third-party mail relay + single opt-in list stuffing | open | P1; Turnstile + double opt-in; interim CONFIRM_SUBSCRIBERS=0
- 2026-11-22 | auctus (send_issue.py) | at-least-once double broadcast (recurrence of 09-28 send_cdp P1-1) | open | P2
- 2026-11-22 | auctus (send_issue.py) | CAN-SPAM footer fail-open (recurrence of 09-28 P2-5) | open | P2
- 2026-11-22 | auctus-site (_mail.js throttle) | X-Forwarded-For spoofing | false-positive | Vercel overwrites client XFF on non-Enterprise (docs read 11-22)
- 2026-11-22 | jarvis-voice email command channel | own-domain form mail as command | false-positive today | channel disabled, allowlist empty; standing rule: never allowlist MAIL_FROM

## For Vision

- Public form-to-email endpoints as abuse relays: subscription bombing, why an Origin header and a per-instance throttle are not anti-abuse controls, server-verified challenges (Turnstile), and double opt-in with links that are safe from scanner prefetch  [ultron auctus-site 2026-11-22 P1]
- Secrets at rest on a Windows dev box: User-scope env inheritance into every child process and agent, DPAPI/Credential Manager, process-scoped injection, and what each one does not protect against  [ultron auctus-site 2026-11-22 P1]
- At-most-once delivery for irreversible sends: ledger-before-send, exclusive locks, ambiguous-failure handling, and provider idempotency keys and where they don't exist (Resend broadcasts). Second occurrence after 09-28 send_cdp  [ultron auctus-site 2026-11-22 P2]

## Next pass

- **Re-gate the delta** once TORQUE's batch lands: a diff read plus the new tests. Pin the base by hash; the auto-commit hook moves HEAD.
- **With Kenneth at the dashboard:** confirm the leaked key is gone, the key list holds only named callers, and the segment holds only real people.
- **Next surface:** the headless launchers' env scrub, i.e. which third-party-model lanes inherit the User environment. It decides how bad P1-2-class findings are box-wide.
