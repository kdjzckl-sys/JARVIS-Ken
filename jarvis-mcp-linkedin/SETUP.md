# LinkedIn connector — setup & runbook

Posts to **your own** LinkedIn feed via the official UGC Posts API + the
`w_member_social` scope. This is sanctioned (you authorize your own app) — NOT
browser automation. It upgrades the reel loop's LinkedIn step from "open the
pre-filled composer" to a true **Approve → it posts** (video included).

Status: **seam built, fail-safe (dry-run), NOT Ultron-cleared, no app yet.** The
long pole is LinkedIn's product approval — start it early.

## The fail-safe you should know about

This is a SEND surface. By default the server is **dry-run**: the post tools
validate and show what *would* post but publish nothing, unless
`LINKEDIN_ALLOW_POST=1` is set. So nothing reaches your feed without that flag —
and per CLAUDE.md it's only ever set for your deliberate approval, never for an
unattended/overnight path. Ultron gates this before it's wired to anything.

## 1. Create the LinkedIn app

1. https://www.linkedin.com/developers/apps → **Create app**. Associate it with a
   LinkedIn Page (a minimal one is fine; required by LinkedIn).
2. **Products** tab → request and add:
   - **Sign In with LinkedIn using OpenID Connect** (gives `openid profile` → your person URN)
   - **Share on LinkedIn** (gives `w_member_social` → posting to your feed)
   These need LinkedIn's approval — usually quick for these self-serve products,
   but it's gated, so do this first.
3. **Auth** tab → note your **Client ID** and **Client Secret**, and add an
   **Authorized redirect URL**: `http://localhost:8910/callback` (exact match —
   used only by the one-time token mint).

## 2. Mint your access token (one time, ~every 60 days)

```powershell
$env:LINKEDIN_CLIENT_ID="<client id>"
$env:LINKEDIN_CLIENT_SECRET="<client secret>"
node get-token.mjs
```
Open the printed URL, sign in as yourself, approve. The helper captures the
redirect, exchanges the code, and prints your token. Store it by PASTING it at a
prompt — never on the command line, where PSReadLine persists it to your history
file in plaintext:

```powershell
[Environment]::SetEnvironmentVariable("LINKEDIN_ACCESS_TOKEN", (Read-Host "token"), "User")
# then close + reopen the terminal, and restart Claude Code / Cursor
```

LinkedIn member tokens last ~60 days. Re-run `get-token.mjs` to refresh.

## 3. Verify

```powershell
npm install
# restart Claude Code, then call:
#   linkedin_whoami            → your person URN + name, posting_enabled:false (dry-run)
#   linkedin_create_text_post  → returns a dry_run preview (nothing posted)
```

## 4. Go live (only when you mean it)

`setx LINKEDIN_ALLOW_POST 1` flips posting on. Do this only after Ultron clears
the surface and you're ready for the reel pane's Approve action to actually
publish. Until then it stays a safe dry-run.

## Tools

- `linkedin_whoami` — your person URN (post author) + name. Read-only.
- `linkedin_create_text_post` — text post to your feed. Gated.
- `linkedin_post_video` — upload a local MP4 (a rendered reel) + post it. Gated.
  No delete/edit tool by design.

## Rate limits

150 member requests/day (LinkedIn). Far above any real posting cadence.

## Versions (pinned)

- self-hosted here; deps `@modelcontextprotocol/sdk@1.12.1`, `zod@3.23.8`
- API: UGC Posts (`/v2/ugcPosts`) + Assets registerUpload (`/v2/assets`), `X-Restli-Protocol-Version: 2.0.0`
