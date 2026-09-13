# bin/sheets — the recruiting command sheet

**The sheet:** [JARVIS — Recruiting Command Sheet](https://docs.google.com/spreadsheets/d/10lXHi53unpihRyETFq7GrCbIvyLRlmluNM4dP6IxLCE/edit)
(`10lXHi53unpihRyETFq7GrCbIvyLRlmluNM4dP6IxLCE`, in Kenneth's own Drive — `kdjzck.l@gmail.com`, not the connector account.)

Every person worth connecting to, the message to send each of them, every contact
point we actually hold, and every application in the Summer 2027 / Fall 2027 /
Summer 2028 cycles — in one spreadsheet, refreshed daily.

---

## The one thing to understand

**The markdown is still the source of truth. The sheet is a projection of it.**

`areas/network/contacts/*.md`, `areas/network/alumni/*.md` and
`areas/career/roles/*.md` are what extro, pirate and hunter write, and what the
`/network` cockpit reads. This lane adds a third renderer of the same data — it
reads those files and pushes rows. **It never writes back into `areas/`.**

That direction is deliberate. The CRM spec records why: a parallel store
(`crm.json`) was made primary once, drifted from the markdown the agents were
actually writing, and was lost. Single writer per file, no lock protocol needed.

The exception, and it is the useful one: **anything you type to the RIGHT of the
generated columns is yours and survives every sync.** Add a `sent?` column, a
`reply` column, notes — the sync preserves them, matched by the stable key in
column A, not by row number. Rows reorder constantly as deadlines pass, and a
note that slides onto the wrong person is worse than no note.

If a person or role leaves the source, their notes are parked in `_Archive`
rather than deleted.

---

## Setup — one paste, one deploy, about four minutes

Do this once. After it, the sync is automatic.

### Why it works this way

The Google Sheets API needs a Google Cloud OAuth client. There isn't one on this
box — `GOOGLE_CLIENT_ID` is unset, and the connector notes record the Google trio
as blocked on Cloud. That path starts with a console project and ends with a
refresh token that can be revoked out from under a scheduled task. That is
exactly what killed the hosted Vercel MCP: an auth scope that couldn't survive
headless, found only when the cron went quiet.

An Apps Script bound to the sheet runs as its owner, needs no Cloud project, and
holds no token that expires.

### Steps

1. Open the sheet, then **Extensions → Apps Script**.
2. Delete whatever is in `Code.gs` and paste the whole of
   [`bin/sheets/apps-script/Code.gs`](apps-script/Code.gs). Save.
3. **Project Settings** (gear, left rail) → **Script properties** → **Add script
   property**:
   - Property: `SYNC_TOKEN`
   - Value: any long random string. Generate one with
     `node -e "console.log(require('crypto').randomBytes(24).toString('hex'))"`
4. **Deploy → New deployment → type: Web app.**
   - Execute as: **Me**
   - Who has access: **Anyone** — this is what lets a script POST to it. The
     token is the actual authentication; the URL alone does nothing without it.
     An unauthenticated `GET` returns only `{ok, endpoint, tokenConfigured}` —
     it will not name the spreadsheet or list tabs like "People" and "Messages",
     because the URL is the one thing that can leak and a finder should not be
     told what they have found.
   - Deploy, authorize when Google asks, and copy the **Web app URL**
     (it ends in `/exec`, not `/dev`).
5. Create `bin/sheets/.env` (gitignored):

   ```
   SHEETS_WEBAPP_URL=https://script.google.com/macros/s/AKfy.../exec
   SHEETS_SYNC_TOKEN=the-same-string-from-step-3
   ```

6. Verify, then fill the sheet:

   ```bash
   node bin/sheets/sync.mjs --check     # should print "ok":true and tokenConfigured:true
   node bin/sheets/sync.mjs             # pushes all six tabs
   ```

7. Delete the seed tab the sheet was created with. The sync makes its own.

8. Put it on the schedule:

   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File bin\sheets\install-cron.ps1
   Get-ScheduledTask -TaskName JARVIS-Sheet-Sync    # a registry entry is inert until you confirm this
   ```

   It runs **twice** — 07:15 and 12:30 — and the two times are the design.
   07:15 lands after the $0 career sweep (06:30) and before hunter's pass
   (08:00): that is the morning read, with every deadline recomputed against
   today's date. 12:30 lands after hunter (08:00) and extro (10:00) have
   filed their new roles and drafts. A single 07:15 run would push everything
   sourced today into the sheet *tomorrow*; both runs cost nothing, so there
   is no reason to choose.

Without step 5 the sync still runs — it writes the CSVs to
`areas/career/sheet-export/` and **exits 3**, saying it is not configured. A sync
that silently no-ops is how a board goes stale for a month.

---

## The tabs

| Tab | One row per | What it is for |
|---|---|---|
| **Action Queue** | application worth doing now | What to do this week, in deadline order |
| **Applications** | role file | Every posting tracked, all cycles, with its clock |
| **People** | contact | Everyone worth connecting to + every address we hold |
| **Messages** | draft | The actual text to send, and whether it may be sent |
| **Alumni** | Seton Hall alum | Pirate's Hall Street Fund pipeline |
| **Sync** | field | When it last ran, the counts, and the warnings |

### Action Queue is computed, not copied

`areas/career/state.md` records the board's worst failure, on 2026-09-07: three
roles scoring 84–86, with deadlines inside 21 days, were sourced, verified,
scored and packeted — and then left off `apply-queue.md`, because the queue was
assembled by hand from what the pass remembered writing. The page still rendered
as complete.

> A posting never found costs nothing visible. A posting found, verified, scored
> 86 and then left off the one page Kenneth reads is work already paid for and
> thrown away.

So this tab is a **query** — live AND `score >= 70`, dated rows sorted by
`closes` — and the Sync tab carries `action_queue_agrees_with_markdown`. When
that reads `NO`, the hand-written queue has dropped a role the query returns,
and the warning names it.

**Rolling qualifiers sit below the dated rows, ranked by score.** The first cut
of this tab required a dated `closes:` and therefore hid 21 live qualifying
roles — PGIM's two 2027 Sophomore Externships at 87 and 83, in Kenneth's exact
graduation window, among them. A deadline sort cannot order a role with no
deadline. That is a reason to list it separately; it is never a reason to drop
it, and dropping it would have reproduced the 09-07 failure one column over.
Their `days_left` is blank rather than zero — unknown is not urgent.

### The confidence label on an address is not decoration

Every email carries `email_confidence`:

- **`verified`** — the file states it as retrieved, published or confirmed. Send.
- **`pattern`** — the file itself flags it as inferred or a firm format. **Do not
  send.** Confirm it first.
- **`found`** — present with no stated provenance. Your call.

A person whose only address is `pattern` reads as **not reachable**, on purpose.
A pattern-matched address presented as a fact routes real outreach into a bounce,
and the failure gets blamed on the message rather than the address.

### `ready_to_send` is the cockpit's gate, not a second opinion

The Messages tab runs the same `researchRefusal` check the `/network` cockpit
enforces server-side. A draft the cockpit refuses to queue reads as blocked here,
with the same reasons. A sheet that disagrees with the cockpit about what is safe
to send is a sheet that will get something sent.

---

## Commands

```bash
node bin/sheets/sync.mjs                # push every tab
node bin/sheets/sync.mjs --dry-run      # CSVs only, push nothing
node bin/sheets/sync.mjs --check        # health-check the endpoint
node bin/sheets/sync.mjs --tab People   # push one tab
node --test bin/sheets/sheets.test.mjs  # 17 tests
```

Class C throughout: deterministic, no model, no LLM key, $0 per run, cannot be
budget-skipped. It never sends a message and never submits an application.
