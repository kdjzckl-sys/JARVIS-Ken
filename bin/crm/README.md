# bin/crm — mail activity linker

Turns real Gmail traffic in **kenneth.lionel73@gmail.com** into Lambo touchpoints,
so `touchpoints` / `last_contacted` on the `/pipeline` board stop being a function
of what got manually logged.

Spec: `docs/crm-depth-spec.md` §"Spec 2". Built 2026-08-17.

| file | what it is |
|---|---|
| `mail_activity.py` | the linker (stdlib only — `imaplib`, `email`, `csv`) |
| `test_mail_activity.py` | 26-case offline gate, no network/mailbox/keys |
| `mail-activity.ps1` | cron wrapper so it joins the scheduled-task fleet |

## What it does

Reads message **headers only** from `INBOX` and `[Gmail]/Sent Mail`, matches the
counterparty address against `channels.email` in `areas/auctus/lambo/deals.json`,
and appends one row per new message to `areas/auctus/lambo/log.csv`:

```
2026-08-17,Rosa Agency,reply,,,,gmail:<CAF...@mail.gmail.com>,auto: mail-activity in
```

Inbound writes `reply`, outbound writes `email-sent`. Both are already in
`OUTREACH_EVENTS` (`jarvis-ui/apps/web/lib/deals.ts:269`), so `rowIsTouch()`
counts them and the board picks them up with **no code change on the read path**.

## What it will not do

- **Never reads a body or a subject.** The IMAP FETCH names its fields —
  `BODY.PEEK[HEADER.FIELDS (FROM TO CC DATE MESSAGE-ID)]`. The body never crosses
  the wire. Subject is excluded because it is attacker-controlled.
- **Never mutates Gmail.** The mailbox is opened `readonly=True`.
- **Never writes free text.** Every `notes` value is a fixed literal.
- **Never emits `stage-change`.** That event feeds `reconcileStagesFromLog()` and
  would move cards. Stage movement is Kenneth's or Spec 3's, never a matcher's.
- **Never touches `deals.json`.** Append-only to a CSV, which sidesteps the
  rename-drop and BOM-wipe failure modes on that file.
- **Uses no LLM.** Class C. Zero model spend.

hermes-mail is deliberately not involved: granting it any write outside its own
wiki subtree escalates its standing injection finding P1 → P0. See the hard-gate
comment at the top of `.claude/agents/hermes-mail.md`.

## Setup — one credential

The claude.ai Gmail connector is bound to `astanwa@` and cannot switch accounts;
the self-hosted Option-B MCP is still blocked on Google Cloud OAuth. IMAP with an
app password needs neither.

1. `kenneth.lionel73@gmail.com` must have 2-Step Verification on (app passwords
   are unavailable without it).
2. Google Account → Security → 2-Step Verification → **App passwords**. Create one
   named `jarvis-mail-activity`. Copy the 16 characters.
3. Set it for the session, or permanently for scheduled runs:

```powershell
$env:JARVIS_MAIL_ACTIVITY_PASSWORD = "xxxxxxxxxxxxxxxx"
# permanent (user scope, survives reboot — what Task Scheduler needs):
[Environment]::SetEnvironmentVariable("JARVIS_MAIL_ACTIVITY_PASSWORD","xxxxxxxxxxxxxxxx","User")
```

The password is never written to the repo. Revoking it in Google kills this
job and nothing else — it grants IMAP read to one mailbox.

If IMAP is disabled on the account, enable it in Gmail → Settings → Forwarding
and POP/IMAP.

## Running it

```powershell
python bin/crm/mail_activity.py                      # dry run — prints rows, writes nothing
python bin/crm/mail_activity.py --verbose            # + list the bad-shape deals
python bin/crm/mail_activity.py --since-days 90      # widen the first backfill
python bin/crm/mail_activity.py --commit             # actually append

.\bin\crm\mail-activity.ps1 -Commit                  # same, via the wrapper
python bin/crm/test_mail_activity.py                 # the gate — run after any edit
```

**Ship it in dry run for a week.** Read the rows, confirm the companies are right,
then flip to `--commit`.

## Reading the summary

```
deals indexed: 178 exact address(es), 202 unambiguous domain(s)
  skipped_bad_shape: 15  placeholder_pattern: 67
```

- **skipped_bad_shape** — `channels.email` held something that is not an address.
  15 live cases today: `'verified'`, `'guessed'`, `'pattern-matched'`. These are a
  data defect upstream in BMW/dyno, not a linker bug. `--verbose` names them.
- **placeholder_pattern** — a guessed format like `firstname@eliteabstract.com`.
  Address-shaped but no mailbox behind it, so it is excluded from exact matching.
  The **domain** is real and still attributes, so a genuine human at that firm
  still lands on the right deal.
- **Ambiguous domains match nothing.** If two deals share a domain, that domain
  resolves to neither. 14 such domains today.
- **Free-mail domains** (gmail, aol, yahoo…) are excluded from the *domain
  fallback* only. Exact matching on them stays on — 20 live deals genuinely use
  free-mail addresses.

Run counters: `scanned`, `matched`, `no_match`, `self_only`, `skipped_seen`,
`appended`.

## Idempotency

Two independent guards, no shared failure mode:

1. `runtime/mail-activity-seen.jsonl` — checkpoint of `(message_id, company)`.
2. A scan of `log.csv` for `gmail:<message-id>` in the `source` column.

Either alone is one lost file (or one repo restore, which deletes gitignored
files) away from double-counting every touchpoint in the pipeline.

## Rollback

Every row this tool writes is identifiable by its `source` prefix. To undo
completely: delete rows from `log.csv` where `source` starts with `gmail:`, and
delete `runtime/mail-activity-seen.jsonl`. Nothing else was ever modified.

## Scheduling

Not scheduled yet — deliberately. Run it by hand in dry run first. When it earns a
cron slot it goes through `bin/agents/registry.ps1` + `install-cron`; remember a
registry entry is **inert** until `install-cron` re-runs, so verify with
`Get-ScheduledTask`.

## Before it runs unattended

Ultron review. The surface is small (one read-only IMAP session, one append-only
CSV writer, no LLM, no send verb anywhere) but it is the first component that
turns external email into pipeline state, and that is worth one adversarial pass.
