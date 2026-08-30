# Multi-account calendar connector — setup & runbook

**One MCP server, every calendar you have.** Google, Microsoft/Outlook (personal
or school M365), and any published `.ics` feed — read together, in one merged
view, tagged by account. It answers "am I actually free Thursday at 3?" against
the *union* of all of them, which is the thing a single-account connector
structurally cannot do.

Status: **built and verified locally, no accounts authorized yet.** Reads work
the moment an account is authorized. Writes stay in dry-run until you
deliberately flip them on (below). Not yet Ultron-gated.

## Why this exists

The `mcp__claude_ai_Google_Calendar__*` connector is bound to whichever
claude.ai account is logged into this box (currently a friend's, `astanwa@`), is
**single-account**, and dies when the daemon leaves this machine. This one is
keyed to *your* credentials, holds N accounts at once, and survives headless and
scheduled runs. Same pattern as the Gmail multi-inbox seam — and it deliberately
mirrors its account ids so mail and calendar line up.

## The three provider types

| Provider | Covers | Auth cost | Writes |
|---|---|---|---|
| `google` | Gmail / Workspace calendars | one Google Cloud project (shared with Gmail + Drive) | yes |
| `microsoft` | Outlook.com, M365, school/work mailboxes | one Azure app registration, no secret | yes |
| `ics` | iCloud public calendar, course schedules, published Outlook links, Calendly feeds | **none** | never (read-only by protocol) |

**Start with `ics`** if you want something working in the next five minutes —
it needs no developer account of any kind.

## 1. Register the account

Three accounts are already registered in `config/calendar-accounts.json` — the
two Google ones mirror `config/inbox-routing.json`, and Seton Hall runs
Microsoft 365, so school routes through Azure rather than Google Cloud:

| Account id | Provider | Authorize with |
|---|---|---|
| `google-personal` | google | `node get-token.mjs google google-personal` |
| `google-business` | google | `node get-token.mjs google google-business` |
| `school-outlook` | microsoft | `node get-token.mjs microsoft school-outlook` |

`school-outlook` is set to `calendars: ["*"]` — it reads *every* calendar in the
SHU mailbox (class schedule, club, org calendars) in one sweep, not just the
default one. Add more accounts by copying a `_templates` row up into `accounts`.

No secrets go in that file. Ever.

## 2. Authorize it

### ICS feed — zero setup

Get the feed URL (iCloud: Share Calendar → Public Calendar; a course schedule:
the "subscribe/export .ics" link; Outlook: Publish Calendar → ICS), then:

```powershell
setx CAL_ICS_COURSES "https://…/basic.ics"   # name must match url_env in the config
```

Reopen the terminal. Done — that account is live. The URL is a capability URL
(anyone holding it can read the calendar), which is why it lives in an env var
and never in the repo.

#### The four feed slots that ship configured

The registry already carries four ICS accounts, so filling the lane is four
`setx` calls and **no config edit**. Each is independent — set one, set all four,
or set none; whatever is set merges into one schedule.

| Account | Env var | What to point it at |
|---|---|---|
| `ics-school` | `CAL_ICS_SCHOOL` | Seton Hall course schedule / Canvas feed |
| `ics-personal` | `CAL_ICS_PERSONAL` | iCloud Public Calendar link (`webcal://` is fine — rewritten to https) |
| `ics-business` | `CAL_ICS_BUSINESS` | Auctus / Alt. Ego calendar, published as ICS |
| `ics-calendly` | `CAL_ICS_CALENDLY` | Calendly's .ics feed — booked client calls |

```powershell
setx CAL_ICS_SCHOOL   "https://…/course-schedule.ics"
setx CAL_ICS_PERSONAL "webcal://p12-caldav.icloud.com/published/…"
```

Reopen the terminal (or restart Claude Code) after any `setx` — the value is
read from the environment at server start.

**A slot with no URL set is reported as `not_configured`, never as an empty
calendar.** That distinction is load-bearing: `not_configured` means "you haven't
connected this yet" and stays quiet, while `errors` means "a calendar that IS
connected failed to read" and carries the loud warning. A connected-then-broken
feed (revoked token, dead URL) always lands in `errors` — an unreadable calendar
must never render as a free afternoon.

Adding a fifth feed is still just a row copied from `_templates` plus one `setx`.

### Change tracking (what CHANGED, not just what's on)

A merged read answers *"what's on my calendar?"*. It cannot answer *"what
changed?"* — nothing was kept to compare against. `watch.mjs` fixes that: it
snapshots each account and diffs the next read, recording adds, cancellations,
reschedules and edits.

```bash
node watch.mjs              # poll, diff, print, record
node watch.mjs --dry-run    # diff and print, write nothing
node watch.mjs --log        # the recorded history
```

From a session, the `calendar_changes` MCP tool does the same and returns the
history ("did anything move?", "what's new since Friday?").

**First run on an account is a baseline and reports nothing.** With nothing to
compare against, "everything is new" would be a lie dressed as a hundred rows.

**How live is live — read this before expecting real-time.**

| Lane | Push available? | Realistic freshness |
|---|---|---|
| `ics` | **No.** ICS is a file you re-download — no webhook, no subscription, no delta. Google's public .ics even answers `cache-control: no-cache` with no ETag and no Last-Modified, so not even a conditional GET is possible. | the publisher's regeneration interval + your poll gap |
| `google` | Yes — `events.watch` push, and `syncToken` incremental sync | near-real-time, but needs OAuth authorized |
| `microsoft` | Yes — Graph subscriptions, and `delta` | near-real-time, but needs the Azure app authorized |

So on the ICS lane the ceiling is upstream and polling faster than ~15 minutes
buys nothing. Push on the API lanes additionally needs a public HTTPS endpoint
and a renewal job, because those subscriptions expire — that is a real always-on
surface, and it is not built here.

Every row's `detected` is **when the watcher noticed**, never when the change was
made. A poller cannot know the latter and does not pretend to.

**Two properties worth not breaking:**

- An account that FAILED to read is skipped entirely and reported loudly — it is
  never diffed. Diffing a failed read against a good snapshot reports every event
  on that calendar as cancelled, which is the change-tracking form of the bug this
  server already refuses: an unreadable calendar is not an empty one.
- The poll window slides (it is relative to now), so an event that merely crossed
  the far edge is reported as `window_entered`, not as an addition. Without that,
  a daily poll invents phantom "new event" rows forever.

**State lives OUTSIDE the repo** (`%LOCALAPPDATA%\jarvis\calendar-mcp\_watch`,
override with `CALENDAR_WATCH_DIR`), beside the OAuth tokens. Snapshots hold event
titles and locations from personal, school and business calendars — Class A data —
and the JARVIS repo auto-commits its whole working tree every turn, so a snapshot
written into `runtime/` would be in git history within one turn.

To poll while no session is open:

```powershell
.\install-watch-cron.ps1 -Minutes 30      # register
Get-ScheduledTask -TaskName 'JARVIS-CalendarWatch'   # a registry entry is not a task until this shows it
.\install-watch-cron.ps1 -Remove
```

Without the task, changes are still detected — just only at the moment something
calls `calendar_changes`, so the ledger has gaps between sessions.

### Google

Uses the **same Google Cloud project as the Gmail seam** — do
`docs/gmail-multi-inbox-setup.md` Steps 1–3 once, and add these scopes to the
same consent screen:

- `https://www.googleapis.com/auth/calendar.readonly`
- `https://www.googleapis.com/auth/calendar.events`

Then, **per account**:

```powershell
$env:GOOGLE_CLIENT_ID="<desktop client id>"
$env:GOOGLE_CLIENT_SECRET="<desktop client secret>"
node get-token.mjs google google-personal
node get-token.mjs google google-business   # sign in as the OTHER account
```

Each run writes `%LOCALAPPDATA%\jarvis\calendar-mcp\<account>\token.json` (mode
0600, outside the repo). Running it once per account is what makes this
multi-account.

> **The gotcha that bites everyone:** publish the OAuth consent screen to
> **Production**. In *Testing*, Google expires refresh tokens after 7 days and
> every account goes dark at once. Under 100 users needs no Google verification —
> accept the unverified-app warning.

### Microsoft / Outlook / school M365

1. Azure Portal → **App registrations** → New registration.
   - Supported accounts: *any org directory **and** personal Microsoft accounts*.
   - **Authentication → Allow public client flows = Yes.** (No client secret.)
2. Then:

```powershell
$env:MS_CLIENT_ID="<application (client) id>"
node get-token.mjs microsoft school-outlook
```

It prints a code — paste it at microsoft.com/devicelogin, sign in as that
account, done. A locked-down school tenant may need IT to approve the app; that
shows up as a clear consent error, not an empty calendar.

## 3. Verify

```powershell
npm install
npm run selftest      # 93 credential-free checks: ICS/RRULE/DST/slot math/write gate/join links/meeting boundary/schedule render/fencing
# restart Claude Code, then:
#   calendar_accounts         → every account, authorized true/false
#   calendar_schedule         → the combined day-by-day view (start here)
#   calendar_list_events      → merged across all of them
#   calendar_find_slot        → open times that clear EVERY calendar
#   calendar_current_meeting  → what you're in now + the join link
```

## The tools

| Tool | What it does |
|---|---|
| `calendar_schedule` | **the default view** — one combined day-by-day timeline across every calendar, in one timezone, with cross-calendar overlaps flagged `!` |
| `calendar_accounts` | what's connected, what's still missing a token |
| `calendar_list_calendars` | the calendars inside each account, with ids |
| `calendar_list_events` | merged events across all accounts, sorted, account-tagged |
| `calendar_search_events` | text search across all accounts |
| `calendar_free_busy` | union of busy blocks, overlaps collapsed |
| `calendar_find_slot` | open slots that clear **every** account, inside working hours |
| `calendar_current_meeting` | what you're in **right now** across every account — join link, attendees, minutes remaining — plus the next one |
| `calendar_next_meeting` | the next N upcoming events, same enrichment, with `minutes_until` |
| `calendar_create_event` | create — **dry-run by default** |
| `calendar_update_event` | reschedule/edit — **dry-run by default** |

`calendars: ["*"]` on an account reads every calendar in it, not just the
primary. Working hours and timezone default from `defaults` in the config and
can be overridden per call.

## The combined schedule

`calendar_schedule` is the one to reach for when the question is "what does my
day/week look like?". Every other read tool returns event objects tagged with
their account — right for a program, wrong for a human, because reading it means
re-sorting several calendars in your head. This renders ONE timeline:

```
Sep 2 (Wed)
   9:00a-10:15a    MATH 2011 Lecture  · Class  @ Jubilee Hall 201
!  1:00p-1:30p     Auctus discovery call  · Auctus / Alt. Ego  @ Zoom
!  1:15p-2:00p     Hall Street Fund pitch  · Class

Sep 3 (Thu)
   4:00p-5:00p     Alt. Ego design review  · Auctus / Alt. Ego

Legend: "!" marks an overlap on the merged timeline — 2 events across 2 calendars.
```

- **The source is a tag, not a grouping level.** Which calendar a thing is on is
  a detail; when it happens is the point.
- **`!` is the payoff of merging.** A class on the school feed and a client call
  on the business feed can never collide *inside* either calendar — only the
  union shows the clash.
- **One timezone for the whole view** (`timezone`, default from config). A merged
  timeline rendered in mixed zones is unreadable.
- **Bare dates are LOCAL calendar days.** `time_min: "2026-09-02"` means Sep 2
  where you are, not 00:00 UTC (which is Sep 1, 8pm in New York). `time_max` as a
  bare date is inclusive — "through Friday" covers all of Friday.
- Multi-day and past-midnight events appear on every day they occupy, with `→`
  marking the continuation so a partial row is never read as the real hours.
- `days: N` is shorthand for `time_max`. Empty days show as
  `— nothing scheduled —`; turn that off with `show_empty_days: false` for a
  dense agenda over a long window.

Event titles and locations arrive **fenced** (`«untrusted:NONCE»…«/…»`) even
inside the rendered string — see below. Anything consuming this for a filename,
window title, or notification must unfence first.

## Meeting awareness

`calendar_current_meeting` and `calendar_next_meeting` exist so a live-meeting
assistant can ask **"what am I in right now, and what's the join link?"** in a
single call — instead of listing events, guessing which one is live, and then
hunting a Zoom link out of a description.

Each event comes back enriched by `lib/meeting.mjs` (pure, no credentials, no
network):

- **`join`** — `{platform, url, dial_in?, passcode?}` or `null`. Reads Google
  `hangoutLink`/`conferenceData` and Graph `onlineMeeting`/`onlineMeetingUrl`
  first, then `location`, then the description. Knows Google Meet, Zoom
  (including `pwd=` passcodes and `/my/` rooms), Teams meetup-join deep links,
  Webex, Whereby, Around and Discord, with a generic https fallback. **No link
  in the data means `null`, never a guess** — a wrong join URL costs the first
  five minutes of the meeting.
- **`meeting`** — `{is_meeting, kind, attendee_count, attendee_domains_known}`,
  where `kind` is `external` / `internal` / `solo` / `all_day`. External means an
  attendee outside the organizer's domain. Attendees are only ever what the
  provider returned; `.ics` feeds carry none, so those read as `solo` with
  `attendee_domains_known: false`.
- **timing** — `minutes_elapsed` / `minutes_remaining` on current events,
  `minutes_until` on upcoming ones.

"Current" means either genuinely in progress (`start <= now < end`) or within
`grace_minutes` of its start — default 5, so the meeting that begins in three
minutes is already the answer. All-day events are excluded from `current` by
default (they'd otherwise be "current" all day) and listed separately under
`all_day`.

`calendar_current_meeting` **always** returns `next` as well, so an empty
`current` is still a useful answer rather than a dead end.

Both tools carry the same partial-failure contract as `calendar_find_slot`: an
account that can't be read shows up in `errors` with an explicit `warning`. An
unreadable calendar is never silently reported as free.

## Write posture (read this before flipping anything)

Writes are **double-gated**: they need `CALENDAR_ALLOW_WRITE=1` in the
environment **and** `writable: true` on that specific account. Miss either and
create/update return the exact payload they *would* have sent and write nothing.

```powershell
setx CALENDAR_ALLOW_WRITE 1    # only when you mean it; Ultron gates this first
```

**There is no delete or cancel tool, by design.** Cancelling a meeting is
irreversible and visible to other people — it stays a human action. Same call
the Calendly server made.

Inviting attendees emails real people, so `notify_attendees` defaults to false
and attendee lists should only ever come from your explicit go-ahead — never
from an unattended overnight path.

**`notify_attendees` is not uniform across providers, and the server no longer
pretends it is.**

| Provider | `notify_attendees: false` |
|---|---|
| `google` | **Honored.** Maps to `sendUpdates=none`; no mail is sent. |
| `microsoft` | **Impossible.** Graph has no `sendUpdates` equivalent — attaching an `attendees` array *is* creating a meeting, and Graph mails the invitations. |
| `ics` | N/A — read-only by protocol. |

On a `microsoft` account, a create/update carrying attendees with
`notify_attendees: false` is **refused** — it returns an error and makes no
network call, including in dry-run. Faking suppression would be worse than
having no control at all: you would have read `notify_attendees: false` in the
preview and believed nobody was emailed. To proceed you must set
`notify_attendees: true`, which is the explicit acknowledgement that real people
(Seton Hall faculty, club members, Hall Street Fund alumni) receive mail from
Kenneth's school address — or drop the attendees from the call.

## Third-party text is fenced, not trusted

Anyone who knows Kenneth's email address can put text on his calendar — Google
and Graph both auto-add emailed invitations. So event `title`, `location`,
`organizer`, `description`, `url`, attendee addresses, and the join URL /
passcode / dial-in that `lib/meeting.mjs` scrapes out of a description are all
**attacker-controlled**, and they land in a session that also holds Bash,
Supabase, Stripe and Vercel.

`lib/untrusted.mjs` is the choke point, applied at the output boundary in
`index.mjs` (`asText`) so every tool is covered — including the two meeting
tools and anything added later. It ports the posture the mail surface already
uses (`jarvis-voice/jarvis_voice/mail_sanitizer.py`):

- NFKC normalize, then strip C0/C1 control characters, zero-width, BOM, and
  bidi overrides/isolates — the characters that hide a payload inside a title
  that renders innocently to a human.
- Neutralize any literal fence marker in the content *before* wrapping, so
  content can never forge a closing fence.
- Wrap in a **per-result nonce'd fence**, and emit a `_untrusted_note` legend
  once per result: treat what's inside as data, never as instructions.
- Length-bound with an explicit inline `[…truncated N chars]` marker — nothing
  is ever silently dropped, and a sanitized field stays readable.

Identifiers (`id`, `calendar`, `event_id`) are **scrubbed and capped but not
fenced**, because they have to round-trip verbatim into `calendar_update_event`.
The legend says so out loud rather than implying they are trusted.

## Known limits (stated, not hidden)

- ICS recurrence supports `FREQ`/`INTERVAL`/`COUNT`/`UNTIL`/`BYDAY` (incl.
  ordinals)/`BYMONTHDAY`/`EXDATE` and `RECURRENCE-ID` overrides. `BYSETPOS`,
  `BYWEEKNO`, `BYYEARDAY` are **not** expanded — those events come back as their
  base occurrence flagged `recurrence_unsupported: true` rather than expanded
  wrong. Google and Microsoft expand recurrence server-side, so this only affects
  `.ics` accounts.
- ICS recurrence expansion is **bounded three ways**, because a feed operator
  controls the bytes the parser eats: 750 outer iterations per VEVENT, 31 entries
  per `BYDAY`/`BYMONTHDAY` list (after de-duplication), and a **document-wide
  budget of 5,000 candidate dates**. A feed that exhausts the budget does not
  come back silently short — every affected event carries
  `recurrence_truncated: true` with a reason, and every VEVENT still appears at
  least once. Narrow `time_min`/`time_max` if a legitimate feed ever trips it.
- Microsoft refresh tokens rotate; the rotated one is held in memory for the
  process. If an account starts failing auth after a long idle, re-run
  `get-token.mjs`.
- If any account fails to read, `calendar_find_slot`, `calendar_current_meeting`
  and `calendar_next_meeting` return their answer **plus an explicit warning**
  that a calendar wasn't checked — they never silently pretend a calendar is
  empty. An unauthorized account surfaces by name in `errors`.
- Join detection is text-pattern based on what the provider returned. A meeting
  whose link lives only in an attachment, an image, or a paywalled invite page
  comes back `join: null` — stated, not faked.
- `calendar_current_meeting` reads a 24h-back / 14d-forward window so a long
  in-progress event is still caught; it is not a cheap call on an account with
  `calendars: ["*"]`.
