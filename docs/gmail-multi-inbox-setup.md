# Gmail multi-inbox for JARVIS (Option B) — setup runbook

Connect 3 **separate personal Gmail accounts** (personal, Auctus, Alt.Ego) to JARVIS via
self-hosted Gmail MCP servers, running **headless on a schedule**. One OAuth client serves
all three accounts; each account is authorized once and stores its own refresh token.

**Server (Ultron-audited, verified 2026-06-21):** `@shinzolabs/gmail-mcp@1.7.4` (MIT).
npm integrity `sha512-we7F+/K+Bhhh…0dp5A==`. GongRzhe (the popular 1.1k★ default) was
REJECTED — its GitHub repo is archived/abandoned, disqualifying for unattended scheduled use.

**Draft-only changed shape vs the old setup — read this.** The claude.ai connector had NO send
verb at all (structurally impossible to send). This self-hosted server DOES ship a send verb.
So the guardrail moves to the **tool allowlist**: hermes-mail's frozen `--allowedTools` list
enumerates read + create-draft verbs by name and OMITS send/trash/delete. The omission is now
the ONLY thing between a poisoned inbound email and an auto-send — treat any allowlist edit as a
P0 review. See §4 and §6.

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
4. **Scopes** → Add the minimal three (restricted/sensitive, that's expected):
   - `https://www.googleapis.com/auth/gmail.readonly`  — read inbound for triage
   - `https://www.googleapis.com/auth/gmail.labels`    — apply/create the triage taxonomy labels
   - `https://www.googleapis.com/auth/gmail.compose`   — create drafts (no send tool wired; see §4)
   Do NOT grant `gmail.send`, `gmail.modify` (broad), or `https://mail.google.com/` (full).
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

Per account: sign in to THAT Gmail, approve consent (accept the unverified-app warning), and
the flow writes a `credentials.json` (with the long-lived refresh token) to that account's
folder. The server's binary is `gmail-mcp`; it runs a one-time interactive `auth` flow that
reads the shared OAuth client and writes the per-account token. **Verify the exact auth
invocation against the installed package's README before running** (it's a single-binary server;
the auth subcommand/flag is confirmed at install, not assumed here).

Target layout (outside the repo) — note the server uses `gcp-oauth.keys.json` +
`credentials.json` names, one isolated folder per account (no shared global token store):

```
%LOCALAPPDATA%\jarvis\gmail-mcp\
  personal\ gcp-oauth.keys.json   credentials.json   # personal@gmail
  auctus\   gcp-oauth.keys.json   credentials.json   # Auctus gmail
  altego\   gcp-oauth.keys.json   credentials.json   # Alt.Ego gmail
```

`gcp-oauth.keys.json` is a copy of the Step-3 `client_secret.json` in each folder (shared client,
isolated token). Do Step 5 three times — once signed into each account.

## 6. Wire-up (JARVIS side — I do this after Steps 1–5 + a live `tools/list` verify)

**Gate before anything lands:** install the server once, run `tools/list` against it, and
confirm (a) the exact verb prefixes per instance, (b) `create_draft` exists, (c) the send/
trash/delete verbs are present in the server but ABSENT from the allowlist. This is the one
check Ultron couldn't do without credentials and it's load-bearing.

**`.mcp.json` — three isolated, pinned instances** (verified name `@shinzolabs/gmail-mcp@1.7.4`):

```json
{
  "mcpServers": {
    "gmail-personal": {
      "command": "npx",
      "args": ["-y", "@shinzolabs/gmail-mcp@1.7.4"],
      "env": {
        "GMAIL_OAUTH_PATH": "C:\\Users\\lionelke\\AppData\\Local\\jarvis\\gmail-mcp\\personal\\gcp-oauth.keys.json",
        "GMAIL_CREDENTIALS_PATH": "C:\\Users\\lionelke\\AppData\\Local\\jarvis\\gmail-mcp\\personal\\credentials.json",
        "MCP_CONFIG_DIR": "C:\\Users\\lionelke\\AppData\\Local\\jarvis\\gmail-mcp\\personal"
      }
    },
    "gmail-auctus": { "command": "npx", "args": ["-y", "@shinzolabs/gmail-mcp@1.7.4"],
      "env": { "GMAIL_OAUTH_PATH": "...\\auctus\\gcp-oauth.keys.json",
               "GMAIL_CREDENTIALS_PATH": "...\\auctus\\credentials.json",
               "MCP_CONFIG_DIR": "...\\auctus" } },
    "gmail-altego": { "command": "npx", "args": ["-y", "@shinzolabs/gmail-mcp@1.7.4"],
      "env": { "GMAIL_OAUTH_PATH": "...\\altego\\gcp-oauth.keys.json",
               "GMAIL_CREDENTIALS_PATH": "...\\altego\\credentials.json",
               "MCP_CONFIG_DIR": "...\\altego" } }
  }
}
```

For steady-state robustness, `npm i -g @shinzolabs/gmail-mcp@1.7.4` once and point `command` at
the resolved binary instead of `npx` — removes a registry round-trip on every scheduled fire.

**Allowlist + hard-gate rewrite (the P0).** In `mail_triage_dispatch.py` + `.claude/agents/
hermes-mail.md`, swap the frozen allowlist from `mcp__claude_ai_Gmail__*` to the self-hosted
verbs, enumerated BY NAME (never a `mcp__gmail-*__*` wildcard), send absent:
```
mcp__gmail-<acct>__<search>  mcp__gmail-<acct>__<get_message>
mcp__gmail-<acct>__<list_labels>  mcp__gmail-<acct>__<create_label>
mcp__gmail-<acct>__<modify_labels>  mcp__gmail-<acct>__create_draft
```
(exact names from the `tools/list` gate above.) Then rewrite the hard-gate comment: it currently
says "no send verb exists in the Gmail MCP surface" — that becomes FALSE. New text: "send verb
EXISTS in the self-hosted surface and is deliberately omitted from the allowlist; the omission is
the only barrier to auto-send — any allowlist edit is a P0 review." Add a pre-dispatch assertion
that fails closed if any `send`/`trash`/`delete` verb appears in the hermes-mail allowlist.

**Routing map** (`config` or `areas/network/inbox-routing.json`): inbox → purpose (personal /
Auctus / Alt.Ego) → owning agents, plus "reply from the inbox that owns the thread." Built from
the three real addresses Kenneth provides — not fabricated.

**Token health check** (scheduled task): pings each instance; escalates a dead token (`invalid_
grant`) to Slack via the agent bus before an inbox silently goes dark. Matters most here because
a single expiry can take all three down at once.

**Per-account dispatch:** keep triage one-account-per-`claude -p` (sequential), not all three in
one mega-context — less inbox text in context = smaller exfil surface if an inbound is poisoned.

**Decision record:** this swap is a hard-gate change (drafts-only guarantee moves from structural
to allowlist-enforced). Append a `decisions/2026-06-DD-gmail-selfhosted-mcp.md` capturing the
three P0 conditions when committing — per the hermes-mail spec, not a quiet wire-in.

## 7. Verify (headless)

After wire-up: `claude -p --agent hermes-mail --allowedTools <list>` (the daemon's path) reads
all three inboxes with no browser prompt. A from-scratch test: confirm a triage run classifies
mail in each account and that attempting any send is impossible (no tool exists for it).
