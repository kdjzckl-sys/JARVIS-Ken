# Outbound send gate — runbook

The single sanctioned path from a drafted Auctus message to an actual send.
Everything here is **fail-closed**: when a check cannot be *proven* to pass, the
batch is denied.

Built 2026-08-23 as the technical backstop that must exist before any send gate
is opened. It replaces a prompt-only guarantee ("never auto-send", written in
markdown) with one that holds even if an agent ignores its instructions, is
prompt-injected by lead data, or is driven by a confused overnight loop.

## The two layers

**Layer 1 — the send verb is denied.** `.claude/settings.json` `permissions.deny`
blocks the live-capable email send verbs (`Gmail send_message / forward / reply`,
`Outlook send_mail / send_draft / forward_mail`) project-wide. This applies to
every agent, subagent, and headless `claude -p` loop regardless of prompt.
Drafting, reading, and labeling stay open — a draft is the deliverable.

Per the standing rule in `feedback_outbound_agents_need_full_tools`: **do not**
strip Bash/Write/Read from outbound agents. They need the filesystem and shell to
write vault briefs and read routing records. The send/dispatch verb is the only
correct least-privilege target, and it is now the only thing closed.

**Layer 2 — the gate authorizes.** `send_gate.py` is the audited chokepoint. It
does not transmit; it returns an authorized set, and a transport adapter may
only transmit what the gate allowed.

## What the gate enforces

| Check | Behavior on failure |
|---|---|
| Killswitch file present (`bin/outbound/KILLSWITCH`) | forces dry-run |
| `AUCTUS_ALLOW_SEND=1` unset | forces dry-run |
| `--live` not passed | forces dry-run |
| Config missing / `sender_identity` or `physical_address` unset | **denies the whole batch** |
| Suppression list file missing | **denies the whole batch** (cannot prove no opt-out) |
| Lead store missing or malformed | **denies the whole batch** |
| Recipient on suppression list | denies that message |
| Recipient absent from the verified lead store | denies that message (no provenance — agents cannot send to an address they typed) |
| Recipient is a guessed enrichment pattern | denies that message |
| Body has no opt-out mechanism | denies that message (CAN-SPAM) |
| Body lacks the configured physical postal address | denies that message (CAN-SPAM) |
| Daily cap reached | denies the overflow, not the batch |
| Generic role mailbox (`info@`, `sales@`, …) | **warns**, still authorized |

All three dry-run conditions are independent and any one of them is sufficient.
Every decision — allow, deny, and batch-level hard stop — appends to
`audit.jsonl`.

### Why the guessed-pattern check exists

The lead store holds enrichment **patterns** (`firstname.lastname@acme.com`)
alongside real mailboxes. On 2026-08-23 that was **69 of 245 addresses (28%)**.
Sending to one is a guaranteed hard bounce. A first automated batch across the
store would have produced roughly a 28% bounce rate against cruise's own
`>3% = at-risk` threshold — the sending domain would be dead on day one, before a
single reply. This is precisely the class of failure a prompt-level rule does not
catch, because nothing about the draft looks wrong.

## Commands

```bash
python bin/outbound/send_gate.py status                 # gate state, cap usage
python bin/outbound/send_gate.py check <email>          # suppression + provenance
python bin/outbound/send_gate.py suppress <email> --reason "unsubscribed"
python bin/outbound/send_gate.py authorize --outbox <file.json> [--live]
```

Outbox shape:

```json
{ "batch_id": "2026-08-23-brokerage-first-touch",
  "messages": [
    { "lead_slug": "acme-realty", "to": "jane@acmerealty.com",
      "subject": "...", "body": "... Unsubscribe any time. <physical address>" }
  ] }
```

**Kill a run in progress:** `touch bin/outbound/KILLSWITCH`. Every subsequent
authorization drops to dry-run immediately; no restart needed.

## The four pieces

```
AUCTUS LANE (cruise — commercial email to a verified lead store)

agent drafts  ->  send_gate.py  ->  send_gmail.py     (email, automated)
                  (authorizes)     (transmits)
                       |
                       +--------->  render_linkedin.py  (LinkedIn, paste queue)


NETWORK LANE (extro + pirate — 1:1 relationship outreach)

agent drafts  ->  cockpit /network  ->  draft-queue.jsonl  ->  render_queue.py
                  (Kenneth: Y/N/H)      (append-only)          (per-channel sheets)
                                                                     |
                                                                     +-> render_linkedin.py
```

`send_gate.py` decides. `send_gmail.py` transmits and decides nothing — it only
accepts a `*.authorized.json` the gate wrote, and re-verifies the killswitch
before every single message, because the gate may have authorized ten minutes
ago. `render_linkedin.py` never transmits at all; there is no API to transmit
through.

### Email transport (`send_gmail.py`)

Sends as `kenneth.lionel73@gmail.com` over Gmail SMTP with an App Password held
in `AUCTUS_GMAIL_APP_PASSWORD` — env var only, never a file, never an argument
(argv is visible in `ps`).

| Refusal | Why |
|---|---|
| Input is not `*.authorized.json` | the gate must have run; a raw outbox is not authorization |
| Authorized set older than 30 min | suppression list and cap may have moved since |
| `authorized_at` in the future | clock skew or tampering |
| Receipt file unreadable | cannot prove nothing was sent -> refuses rather than risk a double-send |
| Killswitch appears mid-batch | aborts the remainder, not just the next batch |

Re-running is safe: a `.sent.json` receipt records what actually went out and a
second run skips those. 20-second spacing between sends — a burst is what
consumer Gmail flags.

### Reply guard (`send_cdp.py`, Ultron 2026-10-21 P1-2)

The live Auctus transport is `send_cdp.py` (Gmail over CDP), not SMTP. Before
any message, it now runs two checks, and both fail toward no-send:

1. **The ledger.** `reply_state_problem()` binds the address to its lead
   (RG2-3). The owners of `to` come from deals.json `channels.email` plus
   bosch's sidecar, which is where second contacts live. It denies the
   message if any of these hold:
   - no lead owns the address;
   - `lead_slug` isn't one of the owners;
   - any owner's stage is not `sourced`/`contacted`, or log.csv shows any owner
     has ever moved to another stage (a reply on a duplicate deal record is
     still a reply);
   - the message is a `followup` and the named lead isn't `contacted`, has no
     dated touch, or its newest touch on ANY owner is less than
     `followup_min_business_days` (default 3, set in gate.config.json) business
     days old. That's the callback window (RG2-2/RG2-6).

   log.csv titles are matched on letters and digits only. "Engel & Volkers
   Hoboken Jersey City" and "... / Jersey City" used to count as different
   leads, and that turned the skip off. `auctus_autosend.py run` uses the same
   function when it builds the batch.
2. **The mailbox.** Before the first message of each batch, a **positive
   control** must hit (RG2-1). One probe is a random `zz-control-…@<sender
   domain>`, which can match only through the `OR @domain` term. The other is
   the sender's own address on its own, quoted. If either probe misses, the
   batch is refused: a clean result from a search that can't see a known hit
   means nothing. Then, right before each compose, it runs one Gmail search per
   message: `in:anywhere from:("<addr>" OR @<domain>)`, with the address quoted
   (RG2-4) and the address only for free-mail domains. A clean result needs two
   consecutive empty reads (RG2-5). A hit, an unreadable result or a search
   error is written as `INBOUND_HOLD` and the message is not sent. The runner
   then adds a `note` row to lambo's log.csv, so a person reads the mail. The
   stage is left alone because the mail may be an auto-reply.

**Risk (RG2-2), stated so nobody assumes otherwise.** Every w43 follow-up comes
after a phone-only first touch: a call, voicemail or gatekeeper. The likeliest
reply is a **callback**, or an email to whatever address Kenneth gave on the
call. Neither shows up in this mailbox search. For those, the only guard is
a log.csv stage-change. **Kenneth/lambo log every callback the same day.**
A missed log means an automated touch after a reply. The 3-business-day window
narrows that, but doesn't close it. Replies to kenneth.lionel73@ or
auctussystemsandops@ are also invisible here.

A click whose tab Gmail closed is logged `CLICKED_DISCONNECTED`, not
`SEND_FAILED` (P3-2). Tests: `python -m pytest bin/outbound -q` (this collects
again; the old `sys.exit` in `test_send_gate_fact.py` is gone).

### LinkedIn (`render_linkedin.py`)

No API exists for connection requests, DMs, or people search, so LinkedIn is
drafted and pasted, not sent. Give an outbox message `"channel": "linkedin"` and
this renders a checkbox queue with the profile URL and a character count against
LinkedIn's real limits (300 for a connection note — it truncates silently rather
than erroring). Drafting was the slow part and that is automated; the paste is
about eight seconds.

### The network lane (`render_queue.py`)

Different lane, different rules, and it shares only the LinkedIn renderer.

The cockpit's `/network` desk (`:3001/network`) parses every draft out of
extro's `contacts/*.md` and pirate's `alumni/pipeline.md` and takes Kenneth's
**Yes / No / Hold** per draft. A `yes` appends one line to
`areas/network/draft-queue.jsonl`. **Until 2026-08-24 nothing read that file** —
the approve button fed a queue with no consumer, which is why the queue had
never been created despite the surface existing since July.

`render_queue.py` is that consumer. It reads the queue, resolves each slug to a
real person (contacts by filename; pirate's fund lane by reverse lookup of
`fund-<slugifyName>` against the pipeline table), and writes one paste sheet per
channel to `areas/network/paste/YYYY-MM-DD-<channel>.md`.

```bash
python bin/outbound/render_queue.py --dry-run   # what would render
python bin/outbound/render_queue.py             # render what is new
python bin/outbound/render_queue.py --all       # ignore receipts, re-render everything
```

Idempotent: every rendered line is recorded by content hash in
`draft-queue.rendered.jsonl`, so re-running renders only new approvals. The
queue itself is never rewritten.

| Channel | Routing |
|---|---|
| `linkedin` | handed to `render_linkedin.py` — the char limits stay in one place |
| `email` | manual sheet stating the address is unknown (see below) |
| `x` / `dm` / `text` / `phone` / `in-person` | manual sheet for that channel |
| `unspecified` | **refused** and listed separately — a guessed channel is a wrong-channel send |

**Why the network lane has no automated email path.** Measured on the live
corpus 2026-08-24: **0 of 122 contacts and 0 alumni rows carry an email
address**, and pirate's own gate says *"Never guess an email."* `send_gate.py`
would deny every one of them on provenance regardless. The bottleneck on this
lane is addresses, not approval tooling — and that is a sourcing decision for
Kenneth, not something to build around.

**Known friction, stated rather than hidden:** only 22 of ~120 contacts have a
LinkedIn profile URL anywhere in their file, and the alumni pipeline has none.
The rest render as `(no profile URL — find manually)`, so the paste is eight
seconds *after* a name search. Capturing `linkedin:` as a real frontmatter field
during sourcing would remove that step.

## Status: sender set, one blocker left

Sending identity is `kenneth.lionel73@gmail.com` (set 2026-08-23). Because that
is a consumer Gmail account, **there is no DNS work and no warmup period** —
SPF/DKIM/DMARC on `gmail.com` are Google's and already correct. That removes
about six weeks from the original plan.

The tradeoff it buys instead: there is no throwaway subdomain absorbing the
reputation risk. A complaint pattern lands on Kenneth's personal mailbox, and a
suspended Google account takes its recovery-email role for everything else with
it. That is what `daily_cap: 25` is defending against — not a quota (Gmail's own
is ~500/day) but a behavioral signature.

Remaining, in order:

1. **Set `physical_address`** in `gate.config.json`. CAN-SPAM requires a real
   postal address in every commercial email; the gate denies every batch until
   it is set. Use a PO box or registered agent — do not publish a dorm address
   to 245 strangers. This is the only hard blocker.
2. **Auctus sends over CDP, not SMTP** (decisions/2026-09-28-auctus-email-auto-send.md):
   `send_cdp.py` via `auctus_autosend.py`, from kenneth.lionel73@gmail.com in the
   browser-use profile. No app password. `send_gmail.py` (SMTP) is now only the
   Primerica lane's transport.
3. **Fix the 69 pattern addresses** — enrich to confirmed mailboxes or drop.
4. **Ultron audits this surface**, per `CLAUDE.md` section 6 (2026-09-28: NO-GO → CONDITIONAL-GO after fixes).
5. **NEVER `setx AUCTUS_ALLOW_SEND`.** A machine-wide value arms every process on
   the box, including every agent (Ultron re-audit N-4). Set it per process, in the
   one shell or scheduled-task action that runs the batch:
   `$env:AUCTUS_ALLOW_SEND=1; python bin/outbound/auctus_autosend.py run --outbox <f> --live`.
6. Run `python bin/outbound/auctus_autosend.py watch` after every batch (and on a
   schedule). It drops the KILLSWITCH if the Sent folder shows mail to a lead with no
   transport record, meaning something sent outside the gate.

Run order once live:

```bash
python bin/outbound/send_gate.py  authorize --outbox <f.json> --live
python bin/outbound/send_gmail.py --authorized <f.authorized.json> --live
```

## What this gate does not cover

- **LinkedIn / social.** No API exists for connection requests, DMs, or people
  search. The compliant `jarvis-mcp-linkedin` server posts to Kenneth's own feed
  only and has its own `LINKEDIN_ALLOW_POST` fail-safe; it is deliberately left
  untouched here. Automating LinkedIn *outreach* would require driving a
  logged-in session — the thing `CLAUDE.md` §6 forbids on account-ban risk.
- **SMS (spark).** Not built. TCPA exposure is statutory per-message damages;
  consent provenance would need to be externally auditable, not self-generated.
- **Application submit (hunter).** No candidate-submit API exists for
  Workday/Greenhouse; it would be portal automation against bot detection.

## Unattended lane: `autosend_daily.py` + `install-autosend-task.ps1` (TORQUE 2026-10-27)

Kenneth asked for full autonomy on 10-27. This covers email only; LinkedIn and SMS stay manual. One day, in order:
1. Stop on a kill condition (bounce rate above 3% of sent addresses, or 0 replies after 200 sends) and write `KILLSWITCH`.
2. Skip if KILLSWITCH is present, outside Mon-Thu 08:30-17:30 ET, or the cap is spent.
3. Triage the inbox with `--apply`. If triage fails, nothing sends.
4. Send from the first outbox in `autosend-queue.json` with an eligible message, skipping folders that hold `DO-NOT-SEND.md`.

AUCTUS_ALLOW_SEND is set in the child env only. Every run logs to `runtime/autosend/daily.jsonl`.

The installer is dry by default. It registers `TORQUE-Auctus-Autosend` (Mon-Thu 09:20) and `TORQUE-Auctus-Triage` (Mon-Sat 17:45), and it REFUSES unless:
- a decision under decisions/ ratifies the schedule;
- an Ultron audit holds the current sha256 of send_cdp.py, auctus_autosend.py, autosend_daily.py and auctus_mail_triage.py, plus a SHIP verdict;
- no KILLSWITCH is present.

Editing any of those four files after the audit blocks a reinstall until Ultron re-pins. Stop anytime: create `bin/outbound/KILLSWITCH`, or run `-Uninstall`.

## Inbox triage: `auctus_mail_triage.py` (TORQUE 2026-10-27)

The Auctus twin of `bin/network/mail_sync.py`, which reads kenneth.lionel73@gmail.com for the S&T lane. It reads `kenneth@auctussystemsops.com` READ-ONLY:
- Its own headless Chrome on `sender_profile`, on a random port with extensions off, killed afterwards. It refuses if the profile is already open, so it can't run during a live send.
- It fetches every inbox, spam and sent thread in the window through Gmail's print view.
- Each inbound thread goes in one bucket: booking / lead_meeting / lead_reply / opt_out / bounce / unknown_human / auto_reply / system.

Run with the browser-use venv python (it has `websockets`):

    C:/Users/lionelke/browser-use-agent/.venv/Scripts/python.exe bin/outbound/auctus_mail_triage.py          # sheet only
    C:/Users/lionelke/browser-use-agent/.venv/Scripts/python.exe bin/outbound/auctus_mail_triage.py --apply  # + log.csv + suppression

- Writes `areas/auctus/lambo/inbox-triage/<date>.md` (the sheet) and `triage.jsonl` (no bodies).
- `--apply`:
  - Only a human lead reply, meeting or opt-out moves a stage (contacted to replied, once per company).
  - Auto-replies, bounces and Calendly bookings are `note` rows.
  - Bounces and opt-outs go to `suppression.txt`.
  - Hand-sent lead mail found in Sent becomes an `email-sent` row (source `kenneth:manual`).
  - Every row is idempotent on `th=<thread id>`.
- It supersedes `auctus_autosend.py replies` for triage. That command reads list snippets only and would log an out-of-office as `replied`.
- Run it AFTER the day's send, never during one. `watch` flags hand-sent lead mail as a rogue send, so don't run `watch` within 3 days of hand sends.
