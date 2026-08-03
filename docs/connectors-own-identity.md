# Connectors under YOUR identity — migration runbook

**The problem:** the `mcp__claude_ai_*` connectors (Gmail, Calendar, Drive, Supabase,
Canva, …) are bound to whichever **claude.ai account** is logged into this box — currently
a friend's (`astanwa@gmail.com`). So agents hit *his* accounts, and data leaks both ways.

**The fix (chosen):** self-hosted MCP servers in `.mcp.json`, each authed with **your own**
OAuth app / API token. Account-agnostic — it no longer matters whose Claude account is logged
in, and unlike the claude.ai connectors these **survive headless / scheduled runs and leaving
this box** (the claude.ai ones don't — see `project_headless_claude_connectors`). Same pattern
as Stripe/Calendly.

Each connector: **you** create the app/key once, **I** wire + verify the seam, **Ultron** gates
it before it backs anything live. Secrets → Windows user env vars (`setx`) so scheduled runs
inherit them; nothing tracked.

---

## Status

| Connector | Auth you create | Build status | Blocked on |
|---|---|---|---|
| **Stripe** | restricted key (`rk_…`) | ✅ wired | your key (`jarvis-mcp-calendly/SETUP.md`) |
| **Calendly** | personal access token | ✅ wired | your token (same doc) |
| **Supabase** | personal access token | ✅ wired (read-only) | your token (§Supabase below) |
| **Gmail** ×2 inboxes | Google Cloud OAuth | seam designed | your Google Cloud setup (§Google) |
| **Calendar** ×N accounts | *same Google project*, **or** an Azure app, **or** nothing at all | ✅ **built + tested** (`jarvis-mcp-calendar/`) | per-account authorize — an `.ics` account needs **no** OAuth (§Calendar) |
| **Drive** | *same Google project* | runbook ready | rides on §Google |
| **Canva** | Canva developer OAuth app | not started | your Canva app (§Canva) |
| **LinkedIn** | LinkedIn developer app | ✅ seam built (dry-run) | your app + product approval + token (`jarvis-mcp-linkedin/SETUP.md`) |
| **Instagram** | Meta app + **FB Page** | blocked | you declined Facebook (§Instagram) |

---

## Supabase — DONE, just needs your token

Wired as `@supabase/mcp-server-supabase@0.8.2` with `--read-only`. Provide a token:

1. https://supabase.com/dashboard/account/tokens → **Generate new token** (name it `jarvis-mcp`).
2. `setx SUPABASE_ACCESS_TOKEN "sbp_xxxxx"` → reopen the terminal.
3. Restart Claude Code → ask for `list_projects`; you should see *your* projects (Alt. Ego
   `oinualxjxvyyysxypdfj`, PropSignal), not the friend's.

Read-only by default. To let Stark run migrations, drop `--read-only` in `.mcp.json` (Ultron
should re-review when you do). To scope to one project, add `--project-ref=<ref>`.

---

## Google — ONE setup unblocks Gmail + Calendar + Drive

This is the highest-leverage move: a single Google Cloud project + OAuth consent screen +
Desktop client covers all three. The Gmail half is fully specced in
**`docs/gmail-multi-inbox-setup.md`** — do its Steps 1–5, then add the two scopes below so the
same consent covers Calendar + Drive.

In the **OAuth consent screen → Scopes**, alongside the three Gmail scopes, add:
- `https://www.googleapis.com/auth/calendar`  *(or `calendar.events` for tighter scope)* — read/write events
- `https://www.googleapis.com/auth/drive`  *(or `drive.readonly` if you only want reads)* — Drive files

Same Desktop OAuth client, same one-time per-account authorize. Then I wire three self-hosted
MCP servers off that one client: the pinned `@shinzolabs/gmail-mcp@1.7.4` (already chosen +
Ultron-vetted) for mail, plus a Calendar and a Drive server that **Ultron selects + pins to the
same bar** (curated/maintained source, no abandoned repos — the reason GongRzhe's Gmail server
was rejected). **Gotchas from the Gmail runbook apply to all three:** publish the app to
**Production** (Testing tokens die in 7 days), use a **Desktop** client.

> Why this is the bottleneck: every Google connector waits on this one OAuth setup. Knock it out
> and three connectors land together.

---

## Calendar — multi-account, and NOT only Google

Built and boot-tested: **`jarvis-mcp-calendar/`** — one stdio MCP server holding
**N calendar accounts at once**, across three provider types. Runbook:
`jarvis-mcp-calendar/SETUP.md`. Account registry (no secrets):
`config/calendar-accounts.json`, mirroring `config/inbox-routing.json`.

| Provider | Covers | Auth cost |
|---|---|---|
| `google` | any number of Gmail / Workspace calendars | rides on the one Google Cloud project above |
| `microsoft` | Outlook.com, M365, school/work mailbox | one Azure app registration, **no client secret** (device-code) |
| `ics` | iCloud public calendar, course schedule, published Outlook link, Calendly feed | **none — works today** |

Two things make this worth more than the claude.ai Calendar connector, beyond
identity: it is **multi-account** (that connector is single-account), and
`calendar_find_slot` answers "when am I actually free?" against the **union** of
every calendar — personal, business, and school at once — which is the question
that was never answerable before.

Posture: reads always on; **writes double-gated** (`CALENDAR_ALLOW_WRITE=1` AND
per-account `writable: true`, else a dry-run payload); **no delete/cancel verb
exists**. Ultron gates before writes are enabled.

**Google is no longer the bottleneck for calendar.** An `.ics` account gets a
real calendar into JARVIS in five minutes with no developer account of any kind;
a school Outlook account routes through Azure, not Google Cloud. The Google
project is still the bottleneck for **Gmail + Drive**.

---

## Canva — its own OAuth app

Canva connects via OAuth (the claude.ai version is bound to the friend). Self-hosting:
1. https://www.canva.com/developers → create an integration (app), scopes for design read +
   export (+ asset upload if pagani/midas will push assets).
2. OAuth redirect + client id/secret → stored outside the repo, token via env.
3. I wire the Canva MCP pinned; Ultron gates the scopes. More involved than Supabase — real OAuth
   round-trip, not a static token — so it's after the Google trio.

---

## The honest LinkedIn + Instagram reality (read this — it corrects the earlier "both semi-manual")

The ban-risk rule is about **unofficial automation** — a bot driving your logged-in web session,
or a third-party autoposter. That stays a hard NO. But the platforms' **official OAuth APIs** are
a different thing: *you* authorize *your own* app, which is compliant. Two different worlds.

**LinkedIn — a real one-tap publish IS possible (with lead time).**
- Official **Posts API** + the `w_member_social` scope lets your own app post to **your own feed**
  — text and video. This is sanctioned, not automation.
- Cost: create a LinkedIn Developer app, request the **"Share on LinkedIn" / "Sign In with
  LinkedIn"** products, and wait for approval. Video posting is a multi-step
  register-upload → upload → create-post flow (I'd build that into the MCP).
- Payoff: the reel loop's LinkedIn step upgrades from "open the pre-filled composer" to a true
  **Approve → it posts**. Worth doing; just not instant (approval gating).

**Instagram — still needs a Facebook Page, full stop.**
- The only official publish path is the **Meta Graph API**, which **requires** a Business/Creator
  IG account linked to a **Facebook Page**. You declined Facebook.
- Without a FB Page there is **no** compliant API — IG stays **semi-manual** (agent hands you the
  MP4 + caption, you post from your phone in ~15s). A free ~5-min FB Page is the only thing that
  unlocks one-tap IG. Your call; nothing else changes it.

---

## Suggested order

1. **Supabase** — `setx` your token, done today.
2. **Google trio** — one Cloud setup → Gmail + Calendar + Drive. Biggest payoff per unit effort.
3. **Canva** — its OAuth app.
4. **LinkedIn** — start the app/product approval early (it's the long pole); upgrades reel publish.
5. **Instagram** — only if you create a FB Page; else it stays the semi-manual handoff.

Every one gets the same gate: install → `tools/list` verify → Ultron audit → it goes live.
