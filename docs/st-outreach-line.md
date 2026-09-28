# The S&T outreach line — the process, end to end

**One command per stage. `status` always names the next one.** The failure this
exists to prevent is not bad drafting — it is 49 passes, 131 contacts and zero
sends, because the work fell between tools and every handoff depended on someone
remembering to run something.

```
py -3 bin/network/st_line.py status
```

Run that and it prints where every contact sits and the single next command.
That is the whole interface.

---

## The stages

| # | Command | Does | Writes |
|---|---|---|---|
| 0 | `py -3 bin/network/sheet_sync.py --import` | New names typed into the workbook become CRM contact files | `contacts/*.md` |
| 1 | `py -3 bin/network/st_line.py resolve` | Gives each contact an address tier: verified / pattern / none | `email_pattern:` |
| 2 | `py -3 bin/network/st_line.py draft` | **Reports** who is addressable and undrafted. Writing the draft is judgment work — an agent or Kenneth does it | — |
| 3 | `py -3 bin/network/st_line.py queue` | Drafted + addressed → one JSON the transport reads | `outbox/st-emails.json` |
| 4 | `py -3 bin/network/st_line.py gmail` | Creates **drafts** in `kenneth.lionel73@gmail.com` | Gmail + `gmail_draft_at:` |
| 5 | *(Kenneth reads on `/network`, approves, presses Send in Gmail)* | | |
| 6 | `python bin/network/mark_sent.py <slug>...` | Records the send **and auto-registers the outcome row** | `first_touch:` + `learning/outcomes.jsonl` |
| 7 | `python bin/network/mark_reply.py <slug>` | Records a reply or booked call | `outcomes.jsonl` |
| 8 | `py -3 bin/network/sheet_sync.py --export` | Pushes all of it back into the workbook | `S&T Networking.xlsx` |

**Stage is derived from disk, never stored.** A stored stage and a stored
`first_touch` disagree the moment one is updated alone.

## Stage 4 needs Chrome up first

The Gmail MCP connector authenticates to `astanwa@gmail.com` and cannot switch
accounts. The only path into Kenneth's real mailbox is his own logged-in Chrome:

```
"C:\Program Files\Google\Chrome\Application\chrome.exe" ^
  --user-data-dir="C:\Users\lionelke\browser-use-agent\profiles\kenneth-lionel73" ^
  --remote-debugging-port=9222 --remote-allow-origins=*
```

The drafter tells you this if the port is closed. It never sends — there is no
code path in it that clicks Send, and there must never be one.

### The save race — read this before trusting any run

**A `Save & close` click returning `ok` does NOT mean the draft persisted.** On
the first live run the receipt said 8/8 and the Drafts folder held 2. Gmail saves
asynchronously and closing the tab on a fixed timer aborts it.

Two fixes are now in `cdp_draft_batch.py` and both are load-bearing:

1. After the save click it **polls until the compose dialog is actually gone**
   instead of sleeping a fixed 6 seconds.
2. It **reconciles against the Drafts folder** at the end of every run and
   rewrites any optimistic `ok` as a failure, so resume retries it. The click is
   a proxy; the folder is the fact.

Re-running is the recovery: resume retries exactly what did not land. The 8-draft
batch converged in three runs (2 → 6 → 8). **Always read the reconcile line, not
the per-item `ok` lines.**

Reading the Drafts folder has its own trap: a background Gmail tab never renders
the list DOM, and activating a stale tab does not refresh it. You need a **fresh
tab, activated**. An unactivated read returns 0 rows on a mailbox full of drafts.

## The learning layer

`areas/network/learning/outcomes.jsonl`. One row per send, carrying the
**features** of the attempt — tier, firm, headline, template, address tier — so a
reply can be attributed to something actionable. A reply rate without features is
a number you cannot act on.

**Registration is automatic, hanging off `mark_sent.py`.** This is deliberate and
it is the whole lesson of the last outcome ledger, which sat at 0 bytes for
months: that fix made registration *possible* (a separate `register` command)
rather than *automatic*. A learning layer that depends on remembering a second
command does not learn. There is no new habit here — the row is written at the
one moment the information exists.

`py -3 bin/network/st_line.py learn` reports reply rate by tier. **It currently
prints zero and says so loudly rather than inventing a baseline.** It will score
the first real batch.

### What can and cannot be measured

Bank secure email gateways **quarantine rather than reject**: the gateway answers
`250 OK`, files the message in an admin queue, and generates no bounce. So:

- **A non-reply is uninterpretable.** Quarantine, wrong address, full inbox, or a
  no — indistinguishable. Never read silence as a signal about the message.
- **No bounce ≠ delivered.** A constructed address that didn't bounce tells you
  nothing.
- **Never instrument these emails.** Gateways rewrite and auto-click links, so
  opens and clicks are noise. **Reply rate is the only honest number in this lane**
  — which is exactly why `mark_reply.py` matters more than it looks.

## The two rules that stop the line becoming spam

1. **Unique headline per contact, enforced in code.** `queue` refuses a contact
   whose subject duplicates another in the batch. A repeated subject is the
   clearest tell of a mass mail.
2. **Never two people on the same desk on the same day.** The analysts talk to
   each other. There is **no weekly send cap** — the lane runs at volume
   (`decisions/2026-09-28-st-outreach-volume-cadence.md` supersedes the old ~2/week).
   What stays: unique subject, individually written body, and the per-person
   4–8 week gap between touches to the *same* contact.

Send **Tue / Wed / Thu, after 4:30pm ET.** Never during market hours — it is the
only timing rule with a real mechanism, and obeying it is itself a competence
signal on an S&T desk.

## What never happens here

- **Nothing is ever sent by any stage.** Kenneth presses Send, every time.
- **No constructed address is ever written into `email:`.** That field means
  retrieved from a first-party page. Patterns live in `email_pattern:` and are
  labelled hypotheses.
- **LinkedIn is never automated.** Account risk, `CLAUDE.md` §6.
- **No fabricated person, title, talking point or mutual connection.**

## Where the parts live

| Thing | Path |
|---|---|
| Line orchestrator | `bin/network/st_line.py` |
| Workbook bridge | `bin/network/sheet_sync.py` |
| Address construction | `bin/network/email_patterns.py` |
| Gmail transport | `C:\Users\lionelke\browser-use-agent\cdp_draft_batch.py` |
| Templates | `docs/ib-outreach-templates.md` |
| Research behind them | `JARVIS/wiki/raw/agents/ford/2026-09-15-banking-st-cold-email-craft.md` |
| Outcome ledger | `areas/network/learning/outcomes.jsonl` |
| Kenneth's workbook | `C:\Users\lionelke\Downloads\S&T Networking.xlsx` |
