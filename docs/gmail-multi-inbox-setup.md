# Gmail multi-inbox for JARVIS (Option B) — setup runbook

Connect 3 **separate personal Gmail accounts** (personal, Auctus, Alt.Ego) to JARVIS via
self-hosted Gmail MCP servers, running **headless on a schedule**. One OAuth client serves
all three accounts; each account is authorized once and stores its own refresh token.

**Draft-only is structural, not a promise:** hermes-mail gets read + create-draft tools and
NO send tool. See §4. Send is unreachable even though the OAuth scope technically allows it.

---

## ⚠️ The two gotchas that silently break headless setups — read first

1. **Publish the OAuth app to PRODUCTION, not Testing.** An OAuth app left in **Testing**
   status issues refresh tokens that **expire after 7 days**. Your headless daemon will work
   for a week, then every inbox goes dark at once with an `invalid_grant` error. Apps in
   **Production** issue refresh tokens that do not auto-expire. You stay under 100 users and
   you're the only user, so you do **not** need Google's CASA verification — you'll click
   past an "unverified app" / "Google hasn't verified this app" warning during consent. That
   warning is fine for personal single-operator use. (Step 2 below.)

2. **Use a "Desktop app" OAuth client.** It supports the auth-once → store-refresh-token flow
   the MCP server needs. (Step 3.)

---

## 1. Google Cloud project + Gmail API

1. https://console.cloud.google.com → create a project (e.g. `jarvis-mail`) or reuse one.
2. APIs & Services → **Library** → search **Gmail API** → **Enable**.
   - One project + one Gmail API enablement covers all 3 accounts. (Each *account* still
     authorizes separately in Step 5 — enabling the API is per-project, consent is per-account.)

## 2. OAuth consent screen — PUBLISH TO PRODUCTION

1. APIs & Services → **OAuth consent screen**.
2. User type: **External** → Create.
3. App name `JARVIS`, your email as support + developer contact. Save.
4. **Scopes** → Add the minimal two (restricted/sensitive, that's expected):
   - `https://www.googleapis.com/auth/gmail.readonly`  — read inbound for triage
   - `https://www.googleapis.com/auth/gmail.compose`   — create drafts (no send tool wired; see §4)
5. **Publishing status → PUBLISH APP → confirm "In production".**  ← do not skip (gotcha #1).
   You can leave it unverified; you'll accept the warning at consent time.

## 3. OAuth client credentials

1. APIs & Services → **Credentials** → Create credentials → **OAuth client ID**.
2. Application type: **Desktop app**. Name it `jarvis-gmail-desktop`.
3. **Download JSON.** This is your `client_secret.json` — it's shared by all 3 accounts.
4. Put it OUTSIDE the repo at: `%LOCALAPPDATA%\jarvis\gmail\client_secret.json`
   - PowerShell: `New-Item -ItemType Directory -Force "$env:LOCALAPPDATA\jarvis\gmail" | Out-Null`
   - Never commit it. `.gitignore` already blocks `client_secret*.json` / `token*.json` as a backstop.

## 4. Scopes vs. the draft-only rule (why this is safe)

There is no Gmail scope that means "drafts but never send" — `gmail.compose` carries
`messages.send` capability. So the guardrail lives at the **tool layer**, not the scope:

- The MCP server is configured/selected to expose ONLY read + create-draft verbs — **no send,
  no trash, no delete.** (Ultron is selecting a server that supports this; pinned version TBD.)
- hermes-mail's `claude -p --allowedTools` list is frozen to those read/draft tools only
  (`mail_triage_dispatch.py`). A send verb, even if present, is not in the allowlist.
- Net: send is unreachable two ways over. Ultron verifies the chosen server has no send path
  before `.mcp.json` goes live.

## 5. Authorize each account ONCE (produces the refresh tokens)

> The exact command depends on the MCP server Ultron picks — **this section is filled in once
> the server + pinned version are chosen.** Shape will be: per account, sign in to THAT Gmail,
> approve the consent screen (accept the unverified-app warning), and the flow writes a
> `token.json` (with the long-lived refresh token) to that account's folder.

Target layout (outside the repo):

```
%LOCALAPPDATA%\jarvis\gmail\
  client_secret.json            # shared OAuth client (Step 3)
  personal\ token.json          # refresh token for personal@gmail
  auctus\   token.json          # refresh token for the Auctus gmail
  altego\   token.json          # refresh token for the Alt.Ego gmail
```

Do Step 5 three times — once signed into each account.

## 6. Wire-up (JARVIS side — done for you after Steps 1–5 + Ultron's pick)

- `.mcp.json`: three pinned instances `gmail-personal`, `gmail-auctus`, `gmail-altego`,
  each pointed at its own `token.json` via env var.
- `mail_triage_dispatch.py` + `.claude/agents/hermes-mail.md`: swap the frozen allowlist from
  `mcp__claude_ai_Gmail__*` to `mcp__gmail-<account>__*`. This is the headless fragility fix —
  no more dependence on the box staying claude.ai-logged-in.
- **Routing map** (`areas/.../inbox-routing.json` or config): inbox → purpose (personal /
  Auctus / Alt.Ego) → owning agents, plus the rule "reply from the inbox that owns the thread."
- **Token health check** (scheduled task): pings each instance, escalates a dead token to
  Slack via the agent bus before a whole inbox silently goes dark.

## 7. Verify (headless)

After wire-up: `claude -p --agent hermes-mail --allowedTools <list>` (the daemon's path) reads
all three inboxes with no browser prompt. A from-scratch test: confirm a triage run classifies
mail in each account and that attempting any send is impossible (no tool exists for it).
