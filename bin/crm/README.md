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
| `due.py` | networking due-queue — reads `contacts/*.md` back, read-only |
| `connections.py` | LinkedIn connections export -> ranked staging list |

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


---

# due.py — the networking due-queue

extro writes drafts into `areas/network/contacts/<slug>.md` under `## Draft`
headings, each with a dated send gate, an `**Evidence:**` block and sometimes a
hook-expiry condition. Nothing read them back, so a draft that came due three
weeks ago looked exactly like one gated to October.

`due.py` reads them back. It sends nothing and writes nothing into `contacts/` —
extro stays the single writer there, per CRM-SPEC.

```bash
python bin/crm/due.py                      # overdue + due today
python bin/crm/due.py --horizon 14         # plus the next two weeks
python bin/crm/due.py --channel linkedin   # one channel
python bin/crm/due.py --out queue.md       # write instead of print
```

Draft resolution follows CRM-SPEC literally, **including the ambiguity rule**:
several blockquotes and no `**Subject:**` line means the draft is blocked, not
guessed. Nothing here picks which text goes out in Kenneth's name.

A draft is blocked if it has no `**Evidence:**` block, no resolvable message, or
its contact has no `next_touch` / `planned_first_touch` date.

## Known limits

- **Variant conditionals are not evaluated.** A heading like `VARIANT B (send
  only if unsent on 2026-08-14 or later)` is prose; both variants list as
  sendable and Kenneth picks. Parsing that condition would mean guessing at
  free text, which is the failure this file exists to avoid.
- **Hook expiry is a heuristic.** It matches `slips past YYYY-MM-DD` and
  surfaces a `VERIFY FIRST` line. It never blocks — a false positive costs one
  re-read, a missed stale claim costs a credibility hit with a real person.


---

# connections.py — working the 1st-degree network

The CRM holds 121 contacts. **120 are `entry: sourced`. Zero are `entry: known`.**
extro and pirate have been sourcing strangers for months while an accepted
1st-degree network sat untouched. The schema has carried an `entry: known` path
and a `how_kenneth_knows` field since day one; nothing ever used it.

Input is LinkedIn's own data export — the file Kenneth requests and downloads
himself:

> Settings & Privacy -> Data Privacy -> Get a copy of your data -> **Connections**

Pick Connections specifically rather than the full archive; it is fast-tracked
and usually lands in ~10 minutes instead of 24 hours. This is not scraping and
not an API call, so `CLAUDE.md` section 6 is not in play — it is his data,
handed over on request.

```bash
python bin/crm/connections.py --csv ~/Downloads/Connections.csv
python bin/crm/connections.py --csv <f> --tier A        # markets seats only
python bin/crm/connections.py --csv <f> --out areas/network/connections-triage.md
```

Tiers are scored off `Position` + `Company`: **A** = an actual markets seat
(trader, PM, quant, derivatives, fixed income), **B** = finance adjacent (IB,
credit, asset management, economist, strategist), **C** = everything else.
Within a tier, Seton Hall ties sort first, then longest-dormant.

It **does not write `contacts/*.md`** — extro is the single writer there per
CRM-SPEC. It emits a staging list extro converts.

## What the export does not contain

- **No message history.** LinkedIn's Connections export carries name, profile
  URL, email (only where the person allows it), company, position and connect
  date. Nothing says whether Kenneth ever spoke to them. "Never spoken to" is an
  assumption this file states plainly rather than a fact it verified.
- **Titles are self-reported and stale.** A `Position` from a 2022 connect date
  is three years old. Tier A is a hypothesis to check on the profile, not a
  verified seat — the opposite of the regulator-verified `sourced` contacts.

## Known limits

- **Middle initials.** Dedupe drops single-letter tokens, so "Dana Peterson"
  matches the CRM's "Dana M. Peterson". Nicknames still slip through — a "Mike"
  in the export will not match a "Michael" in `contacts/`.
- **Keyword tiering misses seats the title does not name.** Tier C is explicitly
  labeled "skim this" for that reason.
